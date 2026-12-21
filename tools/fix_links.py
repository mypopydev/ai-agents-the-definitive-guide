"""为中文译文生成可命中的内部锚点，并把跨章 .html 链接改为 .md 链接。

用法：python3 tools/fix_links.py
幂等：重复运行不会重复追加锚点。只改链接与锚点，不动散文、代码块、图片路径与表格。
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = json.loads((ROOT / "review/en/baseline.json").read_text(encoding="utf-8"))
BLOCK_IDS = json.loads((ROOT / "review/en/block_ids.json").read_text(encoding="utf-8"))

IDX = re.compile(r"<!--idx:([^>]+)-->")
BLOCK_ID = re.compile(r"<!--e\d+ id=([^>]+)-->")
CROSS = re.compile(r"\]\(ch(\d{2})\.html#([^)]+)\)")
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
BLOCK_MARK = re.compile(r"<!--(e\d{4})(?: id=[^>]+)?-->")


def main() -> None:
    seen: dict[str, str] = {}
    conflicts: list[tuple[str, str, str]] = []
    stats = {"idx": 0, "block": 0, "cross": 0, "container": 0}
    for e in BASELINE["entries"]:
        path = ROOT / e["target_path"]
        text = path.read_text(encoding="utf-8")
        block_map = BLOCK_IDS[Path(e["en_md"]).stem]

        for ident in IDX.findall(text) + BLOCK_ID.findall(text):
            if ident in seen and seen[ident] != e["target_path"]:
                conflicts.append((ident, seen[ident], e["target_path"]))
            seen[ident] = e["target_path"]
        existing = set(ANCHOR.findall(text))

        def add_idx(m: re.Match) -> str:
            ident = m.group(1)
            if ident in existing:
                return m.group(0)
            existing.add(ident)
            stats["idx"] += 1
            return m.group(0) + f'<a id="{ident}"></a>'

        def add_block(m: re.Match) -> str:
            ident = m.group(1)
            if ident in existing:
                return m.group(0)
            existing.add(ident)
            stats["block"] += 1
            return m.group(0) + f'\n<a id="{ident}"></a>'

        text = IDX.sub(add_idx, text)
        text = BLOCK_ID.sub(add_block, text)

        # 容器 div/section 的原生 id 落到对应块锚点后，供交叉引用与索引命中。
        def add_container(m: re.Match) -> str:
            ids = [i for i in block_map.get(m.group(1), []) if i not in existing]
            if not ids:
                return m.group(0)
            existing.update(ids)
            stats["container"] += len(ids)
            return m.group(0) + "".join(f'<a id="{i}"></a>' for i in ids)

        text = BLOCK_MARK.sub(add_container, text)

        # 卷首/卷末文件在子目录中，跨章链接需回上一级。
        prefix = "" if path.parent == ROOT / "cn-book" else "../"

        def fix(m: re.Match) -> str:
            stats["cross"] += 1
            return f"]({prefix}ch{m.group(1)}.md#{m.group(2)})"

        text = CROSS.sub(fix, text)
        path.write_text(text, encoding="utf-8")
        print(f"{e['order']:02d} {path.name:24s} 已处理")

    assert not conflicts, conflicts[:5]
    print("生成索引锚点", stats["idx"], "块锚点", stats["block"],
          "容器锚点", stats["container"], "跨章链接", stats["cross"],
          "；锚点 ID 无跨文件冲突")


if __name__ == "__main__":
    main()
