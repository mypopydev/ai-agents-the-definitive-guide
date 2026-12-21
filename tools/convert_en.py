"""把 review/en/OEBPS/*.xhtml 确定性转换为带稳定块锚点的英文 Markdown 底稿。

用途：为逐项翻译提供可核验的对照基线；不做任何翻译、改写或内容删减。
用法：python3 tools/convert_en.py
"""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "review"
EN = REVIEW / "en"
XHTML = "{http://www.w3.org/1999/xhtml}"
EPUB = "{http://www.idpf.org/2007/ops}"

ASIDES = {"tip", "note", "warning", "caution", "important"}
CONTAINERS = {"html", "body", "head", "div", "section", "span", "figure",
              "thead", "tbody", "tfoot", "tr", "ul", "ol", "dl", "aside"}
INLINE_KEEP = {"em", "i", "strong", "b", "code", "sub", "sup", "small",
               "keep-together", "label", "byline", "attribution"}


def tag(el: ET.Element) -> str:
    return el.tag.rsplit("}", 1)[-1]


def attr(el: ET.Element, name: str, default: str = "") -> str:
    return el.get(name, default)


def txt(el: ET.Element) -> str:
    """元素的完整文本，包含子元素文本与尾随文本。"""
    return "".join(el.itertext())


def norm(s: str) -> str:
    return " ".join(s.replace(" ", " ").split())


class Converter:
    def __init__(self) -> None:
        self.blocks: list[str] = []
        self.n = 0
        self.codes: list[str] = []
        self.images: list[str] = []
        self.headings: list[str] = []
        self.anchors: list[str] = []
        self.idx: list[str] = []
        self.pending_ids: set[str] = set()
        self.block_ids: dict[int, list[str]] = {}

    def emit(self, body: str, *, anchor_id: str | None = None) -> None:
        self.n += 1
        suffix = f" id={anchor_id}" if anchor_id else ""
        marker = f"<!--e{self.n:04d}{suffix}-->"
        self.anchors.append(marker)
        # 容器 div/section 的原生 id 也要落到紧随其后的块上，供索引回填使用。
        ids = set(self.pending_ids)
        if anchor_id:
            ids.add(anchor_id)
        self.block_ids[self.n] = sorted(ids)
        self.pending_ids.clear()
        self.blocks.append(marker + "\n" + body.rstrip() + "\n")

    def inline(self, el: ET.Element) -> str:
        """渲染行内内容；索引锚点以紧凑注释保留。"""
        out = [el.text or ""]
        for child in el:
            t = tag(child)
            if t == "a" and attr(child, "data-type") == "indexterm":
                ident = attr(child, "id")
                if ident:
                    self.idx.append(ident)
                    out.append(f"<!--idx:{ident}-->")
            elif t == "a" and attr(child, "data-type") == "noteref":
                href = attr(child, "href")
                out.append(f"[{norm(txt(child))}]({href})")
            elif t == "a":
                href = attr(child, "href")
                label = norm(txt(child))
                if href:
                    out.append(f"[{label}]({href})" if label else f"<{href}>")
                else:
                    out.append(label)
            elif t == "img":
                src = attr(child, "src")
                self.images.append(src)
                out.append(f"![]({src})")
            elif t == "br":
                out.append("  \n")
            elif t in ("em", "i"):
                out.append(f"*{norm(txt(child))}*")
            elif t in ("strong", "b"):
                out.append(f"**{norm(txt(child))}**")
            elif t == "code":
                out.append(f"`{txt(child)}`")
            elif t in ("sup", "sub"):
                out.append(txt(child))
            elif t == "span" and attr(child, "class") == "keep-together":
                out.append(self.inline(child))
            else:
                out.append(self.inline(child))
            out.append(child.tail or "")
        return "".join(out)

    def collect(self, el: ET.Element) -> None:
        """收集特殊分支直接处理的子树内的原生 id，避免 figure/table/ul 等内部锚点丢失。"""
        for node in el.iter():
            ident = node.get("id")
            if ident:
                self.pending_ids.add(ident)

    def para(self, el: ET.Element, prefix: str = "") -> str:
        body = norm(self.inline(el)).strip()
        if prefix and body:
            body = re.sub(r"^", prefix, body, count=1)
        return body

    def walk(self, el: ET.Element, level: int = 0) -> None:
        t = tag(el)
        if t in ("head", "title", "link", "meta", "script", "style"):
            return
        if t == "a" and attr(el, "data-type") == "indexterm":
            return
        ident = attr(el, "id")
        if ident:
            self.pending_ids.add(ident)
        dtype = attr(el, "data-type") or attr(el, EPUB + "type")
        cls = attr(el, "class")

        if t == "h1":
            self.headings.append(norm(txt(el)))
            self.emit("# " + norm(self.inline(el)), anchor_id=ident)
            return
        if t == "h2":
            self.headings.append(norm(txt(el)))
            self.emit("## " + norm(self.inline(el)), anchor_id=ident)
            return
        if t == "h3":
            self.headings.append(norm(txt(el)))
            self.emit("### " + norm(self.inline(el)), anchor_id=ident)
            return
        if t == "h4":
            self.headings.append(norm(txt(el)))
            self.emit("#### " + norm(self.inline(el)), anchor_id=ident)
            return
        if t == "h5":
            self.emit("**" + norm(self.inline(el)) + "**", anchor_id=ident)
            return
        if t == "h6":
            self.emit("> **" + norm(self.inline(el)) + "**", anchor_id=ident)
            return

        if t == "p":
            self.collect(el)
            body = self.para(el)
            if body:
                self.emit(body, anchor_id=ident)
            return

        if t in ("ul", "ol"):
            self.collect(el)
            items = []
            for i, li in enumerate(el.findall(f"{XHTML}li"), 1):
                marker = "- " if t == "ul" else f"{i}. "
                inner = []
                for child in li:
                    if tag(child) == "p":
                        inner.append(self.para(child))
                    elif tag(child) in ("ul", "ol"):
                        inner.append("  " + norm(txt(child)))
                    else:
                        inner.append(self.inline(child))
                content = norm(" ".join(x for x in inner if x))
                items.append(marker + content)
            self.emit("\n".join(items), anchor_id=ident)
            return

        if t == "dl":
            self.collect(el)
            parts = []
            cur = None
            for child in el:
                if tag(child) == "dt":
                    cur = "**" + norm(self.inline(child)) + "**"
                    parts.append(cur)
                elif tag(child) == "dd":
                    for sub in child:
                        if tag(sub) == "p":
                            v = self.para(sub)
                            if v:
                                parts.append("  " + v)
                        else:
                            self.walk(sub, level + 1)
            if parts:
                self.emit("\n\n".join(parts), anchor_id=ident)
            return

        if t == "pre":
            self.collect(el)
            lang = attr(el, "data-code-language")
            # 空白与换行可能位于 <code> 的 tail 中，必须用完整 itertext 才是逐字代码。
            # <a class="co"><img src="assets/N.png"/></a> 无文字，是代码编号图元。
            code = "".join(el.itertext())
            fence = "`" * max(3, max((len(m) for m in re.findall(r"`+", code)), default=0) + 1)
            self.codes.append(code)
            self.emit(f"{fence}{lang}\n{code.rstrip()}\n{fence}", anchor_id=ident)
            return

        if t == "table":
            self.collect(el)
            caption = el.find(f"{XHTML}caption")
            rows = []
            if caption is not None:
                rows.append("**" + norm(self.inline(caption)) + "**\n")
            for tr in el.iter(f"{XHTML}tr"):
                cells = [norm(self.inline(c)).replace("|", "\\|")
                         for c in tr if tag(c) in ("th", "td")]
                if cells:
                    rows.append("| " + " | ".join(cells) + " |")
            if rows and rows[-1].startswith("|"):
                n = rows[-1].count("|") - 1
                rows.insert(1 if caption is not None else 1,
                            "| " + " | ".join(["---"] * n) + " |")
            self.emit("\n".join(rows), anchor_id=ident)
            return

        if t == "figure":
            self.collect(el)
            img = el.find(f".//{XHTML}img")
            cap = el.find(f".//{XHTML}h6")
            parts = []
            if img is not None:
                src = attr(img, "src")
                self.images.append(src)
                parts.append(f"![]({src})")
            if cap is not None:
                parts.append("> **" + norm(self.inline(cap)) + "**")
            if parts:
                self.emit("\n".join(parts), anchor_id=ident)
            return

        if t == "blockquote":
            self.collect(el)
            self.emit("> " + norm(self.inline(el)), anchor_id=ident)
            return

        if t == "div" and dtype in ASIDES:
            self.collect(el)
            self.emit(f"> **[{dtype.upper()}]**", anchor_id=ident)
            for child in el:
                ct = tag(child)
                if ct == "h1":
                    self.headings.append(norm(txt(child)))
                    self.emit("> ### " + norm(self.inline(child)))
                elif ct == "p":
                    body = self.para(child)
                    if body:
                        self.emit("> " + body)
                else:
                    self.walk(child, level + 1)
            return

        if t in CONTAINERS:
            for child in el:
                self.walk(child, level + 1)
            return

        body = self.para(el)
        if body:
            self.emit(body, anchor_id=ident)


def main() -> None:
    manifest = json.loads((REVIEW / "manifest.json").read_text(encoding="utf-8"))
    entries = [e for e in manifest["entries"] if e["disposition"] == "translate"]
    assert [e["order"] for e in entries] == [2, 3, *range(5, 19), 20, 21]
    summary = []
    block_ids: dict[str, dict[str, list[str]]] = {}
    for e in entries:
        src = EN / e["source_path"]
        doc = ET.fromstring(src.read_bytes())
        body = doc.find(f"{XHTML}body")
        c = Converter()
        c.walk(body)
        out = EN / (src.stem + ".en.md")
        text = "\n".join(c.blocks)
        out.write_text(text, encoding="utf-8")
        block_ids[out.stem] = {f"e{k:04d}": v for k, v in c.block_ids.items()}
        summary.append({
            "order": e["order"],
            "source_path": e["source_path"],
            "en_md": out.relative_to(ROOT).as_posix(),
            "target_path": e["target_path"],
            "blocks": c.n,
            "codes": len(c.codes),
            "images": len(c.images),
            "headings": len(c.headings),
            "index_anchors": len(c.idx),
        })
        print(f"{e['order']:02d} {src.name:20s} blocks={c.n:4d} code={len(c.codes):3d} "
              f"img={len(c.images):3d} head={len(c.headings):3d} idx={len(c.idx):4d}")
    (EN / "baseline.json").write_text(
        json.dumps({"source_sha256": manifest["source"]["sha256"],
                    "entries": summary}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    (EN / "block_ids.json").write_text(
        json.dumps(block_ids, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")


if __name__ == "__main__":
    main()
