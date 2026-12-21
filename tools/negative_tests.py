"""阶段 0 守卫负向测试：在检查副本上注入负例，观察两套守卫是否报警。

用法：python3 tools/negative_tests.py <副本根>
副本可用 `cp -R` 建立；脚本会逐个注入、运行守卫、恢复现场，不修改真实项目。
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

TARGET = "cn-book/ch01.md"
GUARDS = [
    ("verify_translation", ["python3", "tools/verify_translation.py"]),
    ("build_book verify", ["python3", "tools/build_book.py", "verify"]),
    ("check_content", ["python3", "tools/check_content.py", "--publish"]),
]


def run_guard(root: Path, cmd: list[str]) -> tuple[int, list[str]]:
    r = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    out = r.stdout + r.stderr
    fails = re.findall(r"FAIL\s+([^\n]+)", out)
    m = re.search(r"阻断问题数 (\d+)", out)
    if m and int(m.group(1)):
        fails.append(f"阻断问题 {m.group(1)} 项")
    if r.returncode and not fails:
        fails.append("非零退出(未解析)")
    return r.returncode, fails


def cases(text: str):
    """产出 (名称, 注入后文本)；每个负例只针对一个译文文件。"""
    # 纯漏译：保留 idx 注释与 a 标签，只删中文散文（最难被机械守卫发现）
    m = re.search(r"(<!--e0002-->\n)([^\n]+)", text)
    line = m.group(2)
    keep = "".join(re.findall(r"<!--idx:[^>]+-->|<a id=\"[^\"]+\"></a>", line))
    yield "纯整段漏译（锚点注释全留）", text[:m.start(2)] + keep + text[m.end(2):]
    yield "整段漏译（块内容置空）", re.sub(
        r"(<!--e0002-->\n)[^\n]+", r"\1", text, count=1)
    yield "块内残留英文", text.replace(
        "人类智能的一个决定性特征", "One of the defining traits of human intelligence", 1)
    yield "块锚点删除", text.replace("<!--e0002-->\n", "", 1)
    yield "图注删除", re.sub(r"> \*\*图 1-1[^\n]*\n", "", text, count=1)
    # 交换两处图注的说明文字，保留编号 → 编号集合不变，归属已错
    caps = re.findall(r"^> \*\*图 (\d+-\d+) ([^\n]*)\*\*$", text, re.M)
    swapped = text
    if len(caps) >= 2:
        a, b = caps[0], caps[1]
        swapped = swapped.replace(f"> **图 {a[0]} {a[1]}**", f"> **图 {a[0]} __SWAP_A__**", 1)
        swapped = swapped.replace(f"> **图 {b[0]} {b[1]}**", f"> **图 {b[0]} {a[1]}**", 1)
        swapped = swapped.replace(f"> **图 {a[0]} __SWAP_A__**", f"> **图 {a[0]} {b[1]}**", 1)
    yield "图注与图片错配（编号不变）", swapped
    yield "代码块改动一字", re.sub(r"(\nclass State\(TypedDict\):)", r"\1  # INJECT", text, count=1)
    yield "链接锚点破坏", text.replace("](#LLM_overview_flow)", "](#no_such_anchor)", 1)
    yield "超长代码行", re.sub(r"(```python\n)", r"\1" + "x" * 300 + "\n", text, count=1)
    yield "图片路径改为缺失", text.replace("![](assets/aadg_0101.png)", "![](assets/missing.png)", 1)
    yield "表格行删减", re.sub(r"(?m)^\| [^\n]*\n", "", text, count=1)
    yield "标题层级改变", re.sub(r"(?m)^# 第 1 章", "## 第 1 章", text, count=1)
    yield "idx 注释删除", text.replace("<!--idx:jc1.2-->", "", 1)


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    assert (root / TARGET).is_file(), root
    baseline = json.loads((root / "review/en/baseline.json").read_text(encoding="utf-8"))
    print("副本", root, "基线条目", len(baseline["entries"]))
    print("基线守卫状态：", [(n, *run_guard(root, c)) for n, c in GUARDS])
    print()

    target = root / TARGET
    original = target.read_text(encoding="utf-8")
    merged = root / "dist/book.md"
    original_merged = merged.read_text(encoding="utf-8") if merged.is_file() else None
    rows = []
    for name, injected in cases(original):
        if injected == original:
            rows.append((name, "注入无效", "", "", ""))
            continue
        target.write_text(injected, encoding="utf-8")
        results = [run_guard(root, c) for _, c in GUARDS]
        target.write_text(original, encoding="utf-8")
        # build_book.py verify 会重写 dist/book.md；每个负例后恢复，避免污染下一例
        if original_merged is not None:
            merged.write_text(original_merged, encoding="utf-8")
        alarmed = any(rc != 0 for rc, _ in results)
        cells = [f"{rc}: {','.join(fail) or '-'}" for rc, fail in results]
        rows.append((name, "报警" if alarmed else "静默", *cells,
                     "OK" if alarmed else "盲区"))

    print(f"{'负例':32s} {'结论':6s} | " + " | ".join(f"{n:36s}" for n, _ in GUARDS) + " | 判定")
    for r in rows:
        print(f"{r[0]:32s} {r[1]:6s} | " + " | ".join(f"{c:36s}" for c in r[2:5]) + f" | {r[5]}")
    print()
    print("静默项（守卫盲区）：", [r[0] for r in rows if r[1] == "静默"])

    # 检查器崩溃负例：临时移走 baseline.json
    bl = root / "review/en/baseline.json"
    bak = bl.with_suffix(".json.bak")
    bl.rename(bak)
    crash = [(n, *run_guard(root, c)) for n, c in GUARDS]
    bak.rename(bl)
    print("检查器崩溃（缺 baseline.json）：", crash)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
