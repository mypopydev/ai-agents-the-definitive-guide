"""把译文合并为可离线阅读的 HTML 与可复现 PDF。

用法：python3 tools/build_book.py [--target html|pdf|merge|verify]
默认依次执行 merge、html、pdf、verify。构建产物写入 dist/（.gitignore 忽略）。
"""

from __future__ import annotations

from html.parser import HTMLParser
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
TOOLS = ROOT / "tools"
MANIFEST = json.loads((ROOT / "review/manifest.json").read_text(encoding="utf-8"))
TOC_LEVELS = json.loads((ROOT / "review/en/toc_levels.json").read_text(encoding="utf-8"))["levels"]
TITLE = "AI Agents: The Definitive Guide"
SUBTITLE = "中文版"
AUTHOR = "Nicole Koenigstein"

COMMENT = re.compile(r"<!--.*?-->", re.S)
CROSS = re.compile(r"\]\(\.\./ch\d{2}\.md#([^)]+)\)|\]\(ch\d{2}\.md#([^)]+)\)")
ANCHOR_LINE = re.compile(r'(?:<a\s+id="[^"]+"></a>\s*)+')
HEADING = re.compile(r"#{1,6}\s")
SEP_LINE = re.compile(r"^\|\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|\s*$")
PIPE_ROW = re.compile(r"^\|.*\|\s*$")

# Pandoc 的 LaTeX 模板加载 unicode-math，正文里裸写的 Unicode 数学符号会被
# 当作 math-active 字符并触发 "Missing $ inserted"；lmroman 又缺这些字形。
# 只在 PDF 专用源稿（非代码块部分）换成 LaTeX 命令，HTML 源稿保留原字符。
MATH = {
    "π": r"\ensuremath{\pi}", "θ": r"\ensuremath{\theta}",
    "ε": r"\ensuremath{\epsilon}", "τ": r"\ensuremath{\tau}",
    "β": r"\ensuremath{\beta}", "ϕ": r"\ensuremath{\phi}",
    "∣": r"\ensuremath{\mid}", "∑": r"\ensuremath{\sum}",
    "∏": r"\ensuremath{\prod}", "∪": r"\ensuremath{\cup}",
    "∈": r"\ensuremath{\in}", "↔": r"\ensuremath{\leftrightarrow}",
    "⊤": r"\ensuremath{\top}", "≤": r"\ensuremath{\leq}",
    "⊆": r"\ensuremath{\subseteq}", "≥": r"\ensuremath{\geq}",
    "⇒": r"\ensuremath{\Rightarrow}", "ℓ": r"\ensuremath{\ell}",
    "ℱ": r"\ensuremath{\mathcal{F}}", "ℒ": r"\ensuremath{\mathcal{L}}",
    "𝒥": r"\ensuremath{\mathcal{J}}", "𝔻": r"\ensuremath{\mathbb{D}}",
    "𝔼": r"\ensuremath{\mathbb{E}}", "✓": r"\ensuremath{\checkmark}",
    "✗": r"\ensuremath{\times}", "\u2060": "",
}
FENCE = re.compile(r"(?ms)^(`{3,})\w*\n.*?\n\1$", re.M)


def merged_sources() -> list[Path]:
    out = []
    for e in MANIFEST["entries"]:
        if e["disposition"] == "translate":
            out.append(ROOT / e["target_path"])
        elif e["disposition"] == "regenerate":
            out.append(ROOT / e["target_path"])
    for p in out:
        assert p.is_file(), f"缺文件 {p}"
    return out


def split_anchor_heading(text: str) -> str:
    """仅在「锚点行 + 紧随的标题行」之间补一个空行。

    译稿章首为 `<a id="..."></a>` 行紧接 `# 第 N 章 ...`，无空行时 pandoc 3.15
    会把二者合成一个 Para，使 `#` 成为字面字符而非 Header，目录与 PDF 书签
    因此只收录索引部分；锚点行紧接 `> ` 引用行同理，会让 `>` 变成字面文本、
    引用块不成块（aside 因此漏加框）。只改这两种相邻关系；图片行与图注行
    仍保持无空行，以免破坏 image_float.lua 依赖的合并形态。
    """
    lines = text.split("\n")
    out = []
    for i, line in enumerate(lines):
        out.append(line)
        if (i + 1 < len(lines) and ANCHOR_LINE.fullmatch(line)
                and (HEADING.match(lines[i + 1]) or lines[i + 1].startswith("> "))):
            out.append("")
    return "\n".join(out)


def pipe_columns(line: str) -> int:
    """列数 = 未转义管道数 - 1；`\\|` 是单元格内容，不算分隔符。"""
    return len(re.findall(r"(?<!\\)\|", line)) - 1


def fix_table_separator(text: str) -> str:
    """把 pipe table 分隔行移到表头之后，并按表头列数重建。

    `convert_en.py` 把 `| --- | --- |` 插在表头之前，pandoc 因此不识别为表格，
    62 张表退化为竖线纯文本、分隔行变成 em dash。列数按表头行而非末行计算，
    避免末行的转义管道导致表 3-4 分隔行列数错配。
    """
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if (SEP_LINE.match(line) and i + 1 < len(lines)
                and PIPE_ROW.match(lines[i + 1]) and not SEP_LINE.match(lines[i + 1])):
            header = lines[i + 1]
            n = max(1, pipe_columns(header))
            out.append(header)
            out.append("| " + " | ".join(["---"] * n) + " |")
            i += 2
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def merge_callouts(text: str) -> str:
    """把编号标注行与紧随的缩进说明段落合并为同一段落。

    原书 `<dl class="calloutlist">` 的 `<dt>`（12×12 编号小图）与 `<dd>`（说明）
    并排；`convert_en.py` 把 `dl` 当容器后，编号被 `fix_callouts.py` 还原成独立
    的 `**N**` 段落、说明成为另一个缩进段落。这里还原二者的同行关系，不动锚点
    行与代码块。
    """
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if (re.fullmatch(r"\*\*\d+\*\*", line.strip())
                and i + 2 < len(lines) and lines[i + 1].strip() == ""
                and lines[i + 2].startswith("  ") and lines[i + 2].strip()):
            out.append(line.strip() + " " + lines[i + 2].strip())
            i += 3
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def dedupe_aside_labels(text: str) -> str:
    """去掉相邻重复的旁注标签行。

    原书 `<div data-type="tip">` 的 `<h6>Tip</h6>` 已是框内标签；`convert_en.py`
    又按 dtype 合成一个 `**[TIP]**`，中文把二者都译成「提示」，于是出现两行
    `> **提示**`。仅当相同的标签行之间只隔空行时删掉后一行；其余 51 个带
    `> ### 小标题` 的 aside 与锚点行都不动。
    """
    label = re.compile(r"^> \*\*(提示|注|警告|注意|重要|小心)\*\*$")
    lines = text.split("\n")
    drop = set()
    for i, line in enumerate(lines):
        if not label.match(line):
            continue
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and lines[j] == line:
            drop.add(j)
    return "\n".join(l for i, l in enumerate(lines) if i not in drop)


def remap_headings(text: str) -> str:
    """按原书 EPUB 目录层级重映射合并源稿的标题级别。

    `convert_en.py` 把原书 `<h1>`（章标题与章内 sect1 同标签）一律转成 `#`、
    `<h2>` 转成 `##`；层级实际由 `toc01.html` 的 `<ol>` 嵌套表达。这里据
    `review/en/toc_levels.json` 把顶层项设为 `#`、sect1 设为 `##`、sect2 设为
    `###`，其余标题整体降一级以保持相对层级；代码块内的行不动。
    """
    lines = text.split("\n")
    fenced = set()
    for m in FENCE.finditer(text):
        start = text[:m.start()].count("\n")
        for i in range(start, start + m.group(0).count("\n") + 1):
            fenced.add(i)
    anchors = {}
    for i, line in enumerate(lines):
        if i in fenced:
            continue
        for m in re.finditer(r'<a id="([^"]+)"></a>', line):
            anchors.setdefault(m.group(1), i)
    target = {}
    for frag, lv in TOC_LEVELS.items():
        i = anchors.get(frag)
        if i is None:
            continue
        for j in range(i, min(len(lines), i + 8)):
            if j not in fenced and re.match(r"^#{1,6}\s", lines[j]):
                target[j] = lv
                break
    extra = set()
    for frag in ('id177', 'id178', 'colophon'):
        i = anchors.get(frag)
        if i is not None:
            for j in range(i, min(len(lines), i + 8)):
                if j not in fenced and re.match(r'^#{1,6}\s', lines[j]):
                    extra.add(j)
                    break
    out = []
    for i, line in enumerate(lines):
        if i in fenced:
            out.append(line)
            continue
        m = re.match(r"^(#{1,6})(\s+.*)$", line)
        if m:
            lv = target.get(i, min(6, len(m.group(1)) + 1))
            is_index = line == '# 索引'
            if is_index:  # 中文索引 regenerate 后未保留 id183 锚点
                lv = 1
            line = "#" * lv + m.group(2)
            if (lv <= 3 and i not in target and i not in extra and not is_index
                    and not re.fullmatch(r'#{1,6} [A-Z]', line)):
                line += ' {.book-sidebar}'
        out.append(line)
    return "\n".join(out)


def merge() -> Path:
    DIST.mkdir(exist_ok=True)
    parts = []
    for p in merged_sources():
        text = p.read_text(encoding="utf-8")
        text = COMMENT.sub("", text)
        text = CROSS.sub(lambda m: "](#" + (m.group(1) or m.group(2)) + ")", text)
        text = fix_table_separator(split_anchor_heading(text))
        parts.append(text.strip())
    out = DIST / "book.md"
    merged = "\n\n".join(parts) + "\n"
    out.write_text(remap_headings(merge_callouts(dedupe_aside_labels(merged))), encoding="utf-8")
    print("合并", len(parts), "个源稿 ->", out.relative_to(ROOT), len(out.read_text(encoding="utf-8")), "字符")
    return out


def break_code(s: str) -> str:
    """把超长行内代码拆成多段，段间给 LaTeX 一个可断行点。"""
    pieces = re.split(r"(?<=[_.-])", s)
    groups, cur = [], ""
    for p in pieces:
        if cur and len(cur) + len(p) > 35:
            groups.append(cur)
            cur = p
        else:
            cur += p
    if cur:
        groups.append(cur)
    return "".join(f"`{g}`" + (r"\allowbreak{}" if i < len(groups) - 1 else "")
                   for i, g in enumerate(groups))


def break_long_code(chunk: str) -> str:
    r"""只给真正的长行内代码 token 加断行点。

    旧写法 `([^`\n]{50,})` 从任意反引号起配 ≥50 字符：短代码不匹配时，
    闭合反引号与下一个开启反引号之间的散文（含 ](#...) 链接 frag）会被误当
    代码拆段并插入 `\allowbreak{}`。改为成对扫描反引号，且跳过含空白、
    ]( 链接语法或 < HTML 标签的散文 token。
    """
    def repl(m: re.Match[str]) -> str:
        s = m.group(1)
        if len(s) >= 50 and not re.search(r"\s|]\(|<", s):
            return break_code(s)
        return m.group(0)
    return re.sub(r"`([^`\n]+)`", repl, chunk)


def add_breakpoints(para: str, gap: int = 45) -> str:
    r"""只在一串 LaTeX 命令之后的安全位置插入 \allowbreak{}，不进命令名或参数。"""
    out, depth, since, cmd = [], 0, 0, False
    for i, ch in enumerate(para):
        out.append(ch)
        if cmd and not ch.isalpha():
            cmd = False
        if ch == "\\":
            cmd = True
        if ch == "{":
            depth += 1
        elif ch == "}" and depth:
            depth -= 1
        if ch.isspace():
            since = 0
        else:
            since += 1
        nxt = para[i + 1] if i + 1 < len(para) else ""
        if (depth == 0 and not cmd and since >= gap and ch in "}),=("
                and nxt and not nxt.isspace() and nxt not in "}\\"):
            out.append(r"\allowbreak{}")
            since = 0
    return "".join(out)


def merge_pdf(src: Path) -> Path:
    text = src.read_text(encoding="utf-8")
    parts, last, out = [], 0, []
    for m in FENCE.finditer(text):
        parts.append((text[last:m.start()], True))
        parts.append((m.group(0), False))
        last = m.end()
    parts.append((text[last:], True))
    for chunk, editable in parts:
        if editable:
            for ch, rep in MATH.items():
                chunk = chunk.replace(ch, rep)
            chunk = break_long_code(chunk)
            paras = []
            for para in chunk.split("\n\n"):
                if ("](" not in para and r"\ensuremath" in para
                        and not re.search(r"\s", para.strip())):
                    para = add_breakpoints(para)
                paras.append(para)
            chunk = "\n\n".join(paras)
        out.append(chunk)
    dst = DIST / "book.pdf.md"
    dst.write_text("".join(out), encoding="utf-8")
    print("PDF 专用源稿", dst.relative_to(ROOT))
    return dst


def run(cmd: list[str], log: Path) -> None:
    print("运行", " ".join(cmd[:8]), "…")
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    log.write_text(r.stdout + "\n--- stderr ---\n" + r.stderr, encoding="utf-8")
    if r.returncode != 0:
        print(r.stdout[-3000:])
        print(r.stderr[-3000:])
        raise SystemExit(f"命令失败: {cmd[0]}，日志 {log}")
    print("  完成，日志", log.relative_to(ROOT))


def build_html(src: Path) -> None:
    run([
        "pandoc", str(src), "-o", str(DIST / "index.html"),
        "--standalone", "--embed-resources", "--toc", "--toc-depth=3",
        "--lua-filter", str(TOOLS / "index_toc.lua"),
        "--metadata", f"title={TITLE}", "--metadata", f"subtitle={SUBTITLE}",
        "--metadata", f"author={AUTHOR}",
        "--resource-path=.:cn-book",
    ], DIST / "html-build.log")


def build_pdf(src: Path) -> None:
    run([
        "pandoc", str(merge_pdf(src)), "-o", str(DIST / "book.pdf"),
        "--pdf-engine=xelatex", "--toc", "--toc-depth=3",
        "-H", str(TOOLS / "pdf_header.tex"),
        "--lua-filter", str(TOOLS / "image_float.lua"),
        "--lua-filter", str(TOOLS / "example_title.lua"),
        "--lua-filter", str(TOOLS / "aside_box.lua"),
        "--lua-filter", str(TOOLS / "page_numbering.lua"),
        "--lua-filter", str(TOOLS / "footnotes.lua"),
        "--lua-filter", str(TOOLS / "index_toc.lua"),
        "--lua-filter", str(TOOLS / "index_columns.lua"),
        "--lua-filter", str(TOOLS / "table_needspace.lua"),
        "--lua-filter", str(TOOLS / "anchors.lua"),
        "-V", "documentclass=ctexbook",
        "-V", "classoption=fontset=macold,openany",
        "-V", "CJKmainfont=Songti SC",
        "-V", "papersize=a4",
        "-V", "geometry:margin=2.3cm",
        "-V", "fontsize=11pt",
        "-V", "linestretch=1.15",
        "-V", f"title={TITLE}",
        "-V", f"subtitle={SUBTITLE}",
        "-V", f"author={AUTHOR}",
        "-V", "titlepage=true",
        "-V", "colorlinks=true",
        "-V", "linkcolor=black",
        "-V", "toccolor=black",
        "--syntax-highlighting=tango",
        "--resource-path=.:cn-book",
    ], DIST / "pdf-build.log")


def inline_text(inlines: list[dict]) -> str:
    parts = []
    for item in inlines:
        kind, value = item['t'], item.get('c')
        if kind == 'Str':
            parts.append(value)
        elif kind in ('Space', 'SoftBreak', 'LineBreak'):
            parts.append(' ')
        elif kind in ('Code', 'Math'):
            parts.append(value[1])
        elif kind in ('Link', 'Image', 'Span'):
            parts.append(inline_text(value[1]))
        elif kind in ('Strong', 'Emph', 'Strikeout', 'SmallCaps', 'Superscript', 'Subscript'):
            parts.append(inline_text(value))
        elif kind == 'Quoted':
            parts.append(('“' if value[0]['t'] == 'DoubleQuote' else '‘')
                         + inline_text(value[1])
                         + ('”' if value[0]['t'] == 'DoubleQuote' else '’'))
    return ''.join(parts)


def expected_toc(markdown: str, levels: dict | None = None) -> tuple[list, list]:
    """按原始 frag 身份与层级生成目录，侧栏不参与父级栈。"""
    levels = TOC_LEVELS if levels is None else levels
    blocks = json.loads(subprocess.check_output(
        ['pandoc', '-f', 'markdown', '-t', 'json'], input=markdown, text=True))['blocks']
    entries, sidebars, pending, seen, seen_extras = [], [], [], [], []
    extras = {'id177', 'id178', 'colophon'}
    for block in blocks:
        kind, value = block['t'], block.get('c')
        if kind == 'Header':
            level, attr, inlines = value
            title = inline_text(inlines)
            native = next((i for i in pending if i in levels), None)
            if title == '索引':
                native = 'id183'
            extra = next((i for i in pending if i in extras), None)
            node = {'id': attr[0], 'title': title, 'level': level}
            if native or extra:
                node['level'] = levels.get(native, level)
                entries.append(node)
                if native in levels:
                    seen.append(native)
                if extra:
                    seen_extras.append(extra)
            elif level <= 3 and not re.fullmatch('[A-Z]', title):
                sidebars.append(node)
            pending = []
        elif kind in ('Para', 'Plain') and not inline_text(value).strip():
            pending.extend(frag for item in value if item['t'] == 'RawInline'
                           for frag in re.findall(r'<a id="([^"]+)">', item['c'][1]))
        elif kind == 'RawBlock' and value[0] == 'html':
            pending.extend(re.findall(r'<a id="([^"]+)">', value[1]))
        else:
            pending = []
    if seen != list(levels) or len(seen_extras) != 3 or set(seen_extras) != extras:
        raise ValueError('目录原始锚点或额外入口缺失、重复或顺序不符')
    stack = []
    for i, node in enumerate(entries):
        while stack and entries[stack[-1]]['level'] >= node['level']:
            stack.pop()
        node['parent'] = stack[-1] if stack else None
        node['depth'] = len(stack) + 1
        stack.append(i)
    return entries, sidebars


class TocHTML(HTMLParser):
    """同时读取目录的真实父节点与正文标题，避免同名标题覆盖目录身份。"""

    def __init__(self):
        super().__init__()
        self.toc, self.headings = [], {}
        self.in_toc, self.depth, self.stack = False, 0, []
        self.link, self.heading = None, None
        self.data = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'nav' and attrs.get('id') == 'TOC':
            self.in_toc = True
        elif self.in_toc and tag in ('ul', 'ol'):
            self.depth += 1
        elif self.in_toc and tag == 'a':
            self.link = attrs.get('href', '').removeprefix('#')
            self.data = []
        elif not self.in_toc and re.fullmatch('h[1-6]', tag):
            self.heading = (attrs.get('id'), int(tag[1]))
            self.data = []

    def handle_data(self, data):
        if self.link is not None or self.heading is not None:
            self.data.append(data)

    def handle_endtag(self, tag):
        if self.in_toc and tag == 'a' and self.link is not None:
            while self.stack and self.toc[self.stack[-1]]['depth'] >= self.depth:
                self.stack.pop()
            node = {'id': self.link, 'title': ' '.join(''.join(self.data).split()),
                    'depth': self.depth, 'parent': self.stack[-1] if self.stack else None}
            self.stack.append(len(self.toc))
            self.toc.append(node)
            self.link = None
        elif self.in_toc and tag in ('ul', 'ol'):
            self.depth -= 1
        elif tag == 'nav':
            self.in_toc = False
        elif self.heading is not None and tag == 'h' + str(self.heading[1]):
            self.headings[self.heading[0]] = (self.heading[1], ' '.join(''.join(self.data).split()))
            self.heading = None


def same_toc_tree(expected: list, actual: list, *, compare_ids: bool = True) -> bool:
    if len(expected) != len(actual):
        return False
    for want, got in zip(expected, actual):
        if (compare_ids and want['id'] != got['id']
                or re.sub(r'\s+', '', want['title']) != re.sub(r'\s+', '', got['title'])
                or want['depth'] != got['depth'] or want['parent'] != got['parent']):
            return False
    if not compare_ids:
        pages = [node['page'] for node in actual]
        if pages != sorted(pages) or any(page < 0 for page in pages):
            return False
        for node in actual:
            if ('target_text' in node and re.sub(r'\s+', '', node['title']).casefold()
                    not in re.sub(r'\s+', '', node['target_text']).casefold()):
                return False
    return True


def pdf_toc(reader, page_texts: list | None = None) -> list:
    nodes = []

    def walk(items, depth=1, parent=None):
        last = None
        for item in items:
            if isinstance(item, list):
                walk(item, depth + 1, last)
            else:
                last = len(nodes)
                page = reader.get_destination_page_number(item)
                node = {'title': str(item.title), 'depth': depth, 'parent': parent, 'page': page}
                if page_texts is not None:
                    node['target_text'] = page_texts[page] if 0 <= page < len(page_texts) else ''
                nodes.append(node)
    walk(reader.outline)
    return nodes


def verify() -> None:
    html = (DIST / "index.html").read_text(encoding="utf-8")
    pdf = DIST / "book.pdf"
    checks = {}
    checks["HTML 单文件"] = html.count("<html") == 1
    checks["HTML 无 CDN/外链脚本"] = not re.search(
        r'<(?:script|link)[^>]+(?:src|href)="https?://', html)
    checks["HTML 图片内嵌"] = html.count('src="data:image/png;base64,') == 69
    checks["HTML 目录"] = 'id="TOC"' in html or 'class="TOC"' in html
    checks["HTML 锚点"] = html.count('<a id="') >= 2000
    checks["PDF 存在"] = pdf.is_file() and pdf.stat().st_size > 100000

    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    checks["PDF 页数合理"] = pages > 100
    text = subprocess.check_output(["pdftotext", str(pdf), "-"], text=True)
    checks["PDF 中文可读"] = len(re.findall(r"[\u4e00-\u9fff]", text)) > 100000
    log = (DIST / "pdf-build.log").read_text(encoding="utf-8")
    missing = [m for m in re.findall(r"Missing character: There is no .+? \((U\+[0-9A-F]+)\)", log)
               if m != "U+2060"]
    checks["PDF 无缺字"] = (not missing and "\ufffd" not in text and "□" not in text)
    checks["PDF 目录"] = "目录" in text[:20000]
    checks["PDF 图注"] = len(re.findall(r"图\s*\d+-\d+", text)) >= 60
    # 用 bbox 量每词右边界，检查超过版心的横向裁切（A4 = 595.28pt）。
    bbox = subprocess.check_output(["pdftotext", "-bbox", str(pdf), "-"], text=True)
    xs = [float(v) for v in re.findall(r'xMax="([\d.]+)"', bbox)]
    checks["PDF 无横向裁切"] = not [x for x in xs if x > 595.28 - 15]
    # anchors.lua 生效后 \phantomsection\label 生成 section*.N 目标；image_float.lua
    # 生效后 figure 生成 figure.0.N 目标。两项同时覆盖阶段 4 的 PDF 跳转验收盲区。
    dests = subprocess.check_output(["pdfinfo", "-dests", str(pdf)], text=True)
    checks["PDF 内部跳转"] = (
        not re.search(r"Hyper reference\s+`", log)
        and len(re.findall(r'"section\*\.\d+"', dests)) >= 3600
    )
    checks["PDF 图浮动"] = len(re.findall(r'"figure\.[^"]+"', dests)) >= 60
    # 目录/书签必须覆盖 12 章，防止「锚点行吞掉标题」导致目录只剩索引。
    from pypdf import PdfReader

    def outline_walk(items, d=0):
        for it in items:
            if isinstance(it, list):
                yield from outline_walk(it, d + 1)
            else:
                yield d, str(it.title)

    chapters, depths, titles = set(), {}, []
    for d, title in outline_walk(PdfReader(str(pdf)).outline):
        depths[d] = depths.get(d, 0) + 1
        titles.append(title)
        m = re.search(r"第\s*(\d+)\s*章", title)
        if m:
            chapters.add(int(m.group(1)))
    checks["PDF 书签按章"] = chapters.issuperset(set(range(1, 13)))
    # 原书目录为 3 级（顶层 16 / sect1 58 / sect2 42），章不应与节并列。
    checks["PDF 目录按章分层"] = depths.get(0, 0) <= 20 and depths.get(2, 0) >= 30
    # 原书目录只有一条 "Index"（toc01.html）；ix01.html 的 <h3>A</h3> 是索引
    # 内部分组标题，不该进书签/目录，但正文分组与双栏应保留。
    checks["PDF 书签无索引字母"] = not [t for t in titles if re.fullmatch(r"[A-Z]", t)]
    nav = re.search(r'<nav id="TOC".*?</nav>', html, re.S)
    checks["HTML 目录无索引字母项"] = not (nav and re.findall(
        r'<a [^>]*>\s*([A-Z])\s*</a>', nav.group(0)))
    # 62 张表必须真正渲染为表格，而不是竖线纯文本 + em dash 分隔行。
    checks["HTML 真表格"] = html.count("<table") >= 60
    checks["PDF 表格分隔行已消除"] = "—| —|" not in text
    # book 类 openright 会在每个 \chapter 前插入只有页眉页码的空白左页。
    page_texts = text.split("\f")[:-1]
    # 含图注的稀疏页是浮动图页，不是只有页眉页码的空白左页。
    blankish = sum(1 for p in page_texts
                   if 0 < len(p.strip()) < 50 and not re.search(r"图\s*\d+-\d+", p))
    checks["PDF 无空白左页"] = blankish <= 5
    # 图片有效宽度（px ÷ x-ppi × 72）应接近版心，而不是仅约 30%。
    imgs = subprocess.check_output(["pdfimages", "-list", str(pdf)], text=True)
    widths = []
    for row in imgs.splitlines()[2:]:
        f = row.split()
        if len(f) > 12 and f[12].isdigit() and float(f[12]) > 0:
            widths.append(float(f[3]) / float(f[12]) * 72)
    checks["PDF 图片占版心"] = bool(widths) and sum(widths) / len(widths) >= 250
    # 原书 calloutlist 的 dt/dd 并排；不应出现「编号单独成行、说明另起一段」。
    book_md = (DIST / "book.md").read_text(encoding="utf-8")
    checks["编号说明同行"] = not re.search(r"(?m)^\*\*\d+\*\*$", book_md)
    checks["索引分组标题保留"] = len(re.findall(r"(?m)^#{2,6} [A-Z]$", book_md)) == 24
    # 原书 aside 的 <h6> 标签与 convert_en.py 合成的类型标签是同一个东西，
    # 中文把二者译成同一个词后合并产物不应残留相邻重复标签。
    aside_label = re.compile(r"^> \*\*(提示|注|警告|注意|重要|小心)\*\*$")
    dup_labels, prev = 0, None
    for line in book_md.split("\n"):
        m = aside_label.match(line)
        if m:
            dup_labels += prev == m.group(1)
            prev = m.group(1)
        elif line.strip():
            prev = None
    checks["旁注标签不重复"] = dup_labels == 0
    # 前言「本书的排版约定」三个 aside 相邻；每个应各成一个 mdframed 框。
    aside_probe = ("> **提示**\n\n> 此元素表示提示或建议。\n\n"
                   "> **注**\n\n> 此元素表示一般性注释。\n\n"
                   "> **警告**\n\n> 此元素表示警告或注意事项。\n")
    aside_tex = subprocess.check_output(
        ["pandoc", "--lua-filter", str(TOOLS / "aside_box.lua"), "-t", "latex", "-"],
        input=aside_probe, text=True)
    checks["连续旁注各自成框"] = (aside_tex.count(r"\begin{mdframed}") == 3
                              and aside_tex.count(r"\vspace{8pt}") == 2)
    # 示例/表题签应比正文小一档（\small 约 10pt，正文 11pt）。
    caption = re.search(
        r'<word xMin="[\d.]+" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">'
        r'用内存检查点编译并配置一个</word>', bbox)
    checks["示例题签小字号"] = bool(caption) and float(caption.group(2)) - float(caption.group(1)) <= 9.9
    # aside 三段被拆成独立 quote 环境后标签与小标题间距过大；成框后应收紧。
    aside_page = next((p for p in bbox.split("<page ") if "敏感操作与数据留存" in p), "")
    warn = re.search(r'<word xMin="[\d.]+" yMin="([\d.]+)"[^>]*>警告</word>', aside_page)
    aside = re.search(r'<word xMin="[\d.]+" yMin="([\d.]+)"[^>]*>敏感操作与数据留存</word>', aside_page)
    checks["警示块成组"] = bool(warn and aside) and float(aside.group(1)) - float(warn.group(1)) <= 30
    # 锚点行紧贴 `> ` 会让 > 变成字面文本、引用块不成块（aside 因此漏加框）。
    checks["引用块前锚点独立"] = not re.search(
        r'(?m)^(?:<a id="[^"]+"></a>[ \t]*)+\n> ', book_md)
    # 卷首（目录/赞誉/推荐序/前言/致谢）用小写罗马，正文第 1 章起阿拉伯从 1 开始。
    toc_text = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "2", "-l", "6", str(pdf), "-"], text=True)
    ch1 = re.search(r"第 1 章[^\n]*?(\d+)\s*$", toc_text, re.M)
    front = re.search(r"推荐序[^\n]*?([ivx]+|\d+)\s*$", toc_text, re.M)
    checks["页码分卷首正文"] = (bool(ch1) and ch1.group(1) == "1"
                            and bool(front) and bool(re.fullmatch(r"[ivx]+", front.group(1))))
    checks["PDF 目录无索引字母项"] = not re.findall(r"(?m)^\s{4,}([A-Z])\s+\.\s", toc_text)
    # 章末脚注编号应成为可点回正文的上标回链（全书 29 处）。
    go_to = 0
    for page in PdfReader(str(pdf)).pages:
        for a in (page.get("/Annots") or []):
            o = a.get_object()
            act = o.get("/A")
            if act and act.get("/S") == "/GoTo":
                go_to += 1
    checks["章末脚注上标回链"] = go_to >= 2650
    # 索引部分应为双栏：同一行并排出现两个词条项目符号。
    layout = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
    checks["索引双栏"] = sum(1 for l in layout.splitlines() if l.count("•") >= 2) >= 20
    # 图注与表标题应为更小字号的楷体（原书体例的中文实现）。
    fonts = subprocess.check_output(["pdffonts", str(pdf)], text=True)
    checks["图注表题楷体"] = "Kaiti" in fonts
    cap = re.search(
        r'<word xMin="[\d.]+" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">'
        r'[^<]*架构：单靠大语言模型[^<]*</word>', bbox)
    checks["图注小字号"] = bool(cap) and float(cap.group(2)) - float(cap.group(1)) < 10.4
    # 旁注/提示框（原书 div.tip 等）整体应比正文小一号（CSS font-size:90%）。
    aside = re.search(
        r'<word xMin="[\d.]+" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">'
        r'[^<]*配置——由较小的模型[^<]*</word>', bbox)
    checks["旁注框小字号"] = bool(aside) and float(aside.group(2)) - float(aside.group(1)) < 10.2
    # 纵向纸面外文本（组 3 G3-01）：pdftohtml 坐标为 px，纸高 841.89pt × 1.4998。
    xml = subprocess.check_output(
        ["pdftohtml", "-xml", "-i", "-stdout", str(pdf)], text=True,
        stderr=subprocess.DEVNULL)
    paper_px = 841.89 * 1.4998
    off_page = sum(1 for v in re.findall(r'<text[^>]*top="([\d.]+)"', xml) if float(v) > paper_px)
    checks["PDF 无纸面外文本"] = off_page == 0

    expected, sidebars = expected_toc(book_md)
    parsed = TocHTML()
    parsed.feed(html)
    outline = pdf_toc(PdfReader(str(pdf)), page_texts)
    checks["HTML 目录父子结构"] = len(expected) == 119 and same_toc_tree(expected, parsed.toc)
    checks["PDF 书签父子结构"] = (
        len(expected) == 119 and same_toc_tree(expected, outline, compare_ids=False)
        and all(0 <= node['page'] < pages for node in outline))
    checks["HTML 侧栏标题保留"] = len(sidebars) == 25 and all(
        parsed.headings.get(node['id']) == (node['level'], node['title']) for node in sidebars)
    compact = re.sub(r'\s+', '', text)
    checks["PDF 侧栏标题保留"] = len(sidebars) == 25 and all(
        re.sub(r'\s+', '', node['title']) in compact for node in sidebars)

    for k, v in checks.items():
        print(f"  {'OK  ' if v else 'FAIL'} {k}")
    print("PDF 页数", pages, "HTML 字节", (DIST / "index.html").stat().st_size,
          "PDF 字节", pdf.stat().st_size)
    if not all(checks.values()):
        raise SystemExit("验收未通过")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    src = merge()
    if what in ("all", "html"):
        build_html(src)
    if what in ("all", "pdf"):
        build_pdf(src)
    if what in ("all", "verify"):
        verify()
