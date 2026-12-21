"""把代码编号标注的转换残留 `**<#co_…COn-m>**` 还原为可读编号 `**m**`。

原 EPUB 里这是 `<a class="co"><img src="assets/m.png"/></a>`；转换时因 <a> 无文字，
被 inline() 渲染成了 `<#href>`，在 HTML/PDF 中会形成超长不可断行的乱码串。
用法：python3 tools/fix_callouts.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = json.loads((ROOT / "review/en/baseline.json").read_text(encoding="utf-8"))
PAT = re.compile(r"<#[^>]*?CO\d+-(\d+)>")


def main() -> None:
    total = 0
    for e in BASELINE["entries"]:
        for p in (ROOT / e["target_path"], ROOT / e["en_md"]):
            text = p.read_text(encoding="utf-8")
            new, n = PAT.subn(r"\1", text)
            if n:
                p.write_text(new, encoding="utf-8")
                total += n
            print(f"{e['order']:02d} {p.name:24s} 修正 {n}")
    print("合计修正标注", total, "（译文与底稿各计一次）")


if __name__ == "__main__":
    main()
