"""从原书索引生成中文索引页，并把 1977 个链接回填到中文版锚点。

用法：python3 tools/build_index.py [extract|build]
- extract：从 EPUB 的 ix01.html 提取词条与链接到 review/en/index_entries.json
- build：用 review/en/index_entries_zh.json 的中文词条生成 cn-book/back/index.md
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
X = "{http://www.w3.org/1999/xhtml}"
OUT_JSON = ROOT / "review/en/index_entries.json"
ZH_JSON = ROOT / "review/en/index_entries_zh.json"
INDEX_MD = ROOT / "cn-book/back/index.md"


def norm(s: str) -> str:
    return " ".join("".join(s).split())


def extract() -> None:
    manifest = json.loads((ROOT / "review/manifest.json").read_text(encoding="utf-8"))
    with ZipFile(ROOT / manifest["source"]["epub_path"]) as z:
        doc = ET.fromstring(z.read("OEBPS/ix01.html"))
    body = doc.find(X + "body")
    groups = []
    current = None
    for h3 in body.iter(X + "h3"):
        current = {"letter": norm(h3.itertext()), "entries": []}
        groups.append(current)
    # h3 与 li 在文档顺序中交替；按遍历 body 的顺序重建分组归属。
    groups = []
    cur = None
    for el in body.iter():
        t = el.tag.rsplit("}", 1)[-1]
        if t == "h3":
            cur = {"letter": norm(el.itertext()), "entries": []}
            groups.append(cur)
        elif t == "li" and cur is not None:
            span = el.find(f"{X}span")
            term = norm(span.itertext()) if span is not None else (el.text or "").strip()
            # 只取本词条的直接 <a>；嵌套 <ul> 的子词条链接由各自的 li 处理。
            links = [(norm(a.itertext()), a.get("href", ""))
                     for a in el.findall(f"{X}a")]
            cur["entries"].append({"term": term, "links": links})
    OUT_JSON.write_text(json.dumps(groups, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
    print("分组", len(groups), "词条", sum(len(g["entries"]) for g in groups),
          "链接", sum(len(e["links"]) for g in groups for e in g["entries"]))


def build() -> None:
    groups = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    zh = json.loads(ZH_JSON.read_text(encoding="utf-8"))
    key = lambda text: text.replace(" ", "").lower()
    zh_map = {key(k): v for k, v in zh.items()}
    assert all(v.strip() for v in zh.values()), "存在空中文词条"
    terms = [e["term"] for g in groups for e in g["entries"]]
    missing = {key(t) for t in terms} - set(zh_map)
    assert not missing, f"缺少中文词条 {len(missing)} 条: {list(missing)[:5]}"

    # 每个链接目标必须能在中文译文中找到 <a id> 锚点。
    anchors = {}
    for p in (ROOT / "cn-book").rglob("*.md"):
        if p.is_symlink():
            continue
        anchors[p.resolve()] = set(re.findall(r'<a id="([^"]+)"></a>',
                                              p.read_text(encoding="utf-8")))
    lines = ["# 索引", "",
             "> 按原书英文词条的字母顺序排列；每条后的章号为可点击的定位链接，",
             "> 同章多个位置以序号区分。", ""]
    unresolved = 0
    nlinks = 0
    for g in groups:
        lines += [f"## {g['letter']}", ""]
        for e in g["entries"]:
            term = zh_map[key(e["term"])]
            by_chapter: dict[str, list[str]] = {}
            for _, href in e["links"]:
                mm = re.fullmatch(r"ch(\d{2})\.html#(.+)", href)
                if not mm:
                    unresolved += 1
                    continue
                ch, frag = mm.groups()
                target = (ROOT / "cn-book" / f"ch{ch}.md").resolve()
                if frag not in anchors.get(target, set()):
                    unresolved += 1
                by_chapter.setdefault(ch, []).append(frag)
                nlinks += 1
            marks = []
            for ch, frags in by_chapter.items():
                if len(frags) == 1:
                    marks.append(f"[第 {int(ch)} 章](../ch{ch}.md#{frags[0]})")
                else:
                    for i, frag in enumerate(frags, 1):
                        marks.append(f"[第 {int(ch)} 章·{i}](../ch{ch}.md#{frag})")
            lines.append(f"- {term}" + (" — " + "、".join(marks) if marks else ""))
        lines.append("")
    assert unresolved == 0, f"未回填链接 {unresolved} 个"
    INDEX_MD.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print("生成", INDEX_MD.relative_to(ROOT), "词条", len(zh), "链接", nlinks)


if __name__ == "__main__":
    {"extract": extract, "build": build}[sys.argv[1] if len(sys.argv) > 1 else "extract"]()
