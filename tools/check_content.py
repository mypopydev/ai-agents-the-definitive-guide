"""阶段 0 补强守卫：内容级检查，覆盖负向测试证实的机械守卫盲区。

检查三类问题（现有 verify_translation.py 不覆盖）：
1. 块内容为空 —— 纯整段漏译（保留锚点与 idx 注释时守卫静默）
2. 块内残留英文散文 —— 未译块
3. 图注删除 / 图注与图片编号错配 —— 集合比较抓不到

另检查源稿路径与发布路径的结构量一致性（dist/book.md、dist/book.pdf.md）。
用法：python3 tools/check_content.py [--publish]
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = json.loads((ROOT / "review/en/baseline.json").read_text(encoding="utf-8"))
BLOCK = re.compile(r"<!--(e\d{4})(?: id=[^>]+)?-->")
FENCE = re.compile(r"(?ms)^(`{3,})(\w*)\n(.*?)\n\1$", re.M)
IMG = re.compile(r"!\[\]\(assets/aadg_(\d{2})(\d{2})\.png\)")
CAP = re.compile(r"^> \*\*图 (\d+)-(\d+) ([^\n]*)\*\*$", re.M)


def strip_marks(s: str) -> str:
    """剥离所有非散文标记，用于判定块是否还有可读内容。"""
    s = FENCE.sub("", s)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r'<a id="[^"]+"></a>', "", s)
    s = re.sub(r"!\[\]\([^)]*\)", "", s)
    s = re.sub(r"\]\([^)]*\)", "", s)
    s = re.sub(r"https?://\S+", "", s)
    s = re.sub(r"`[^`]*`", "", s)
    s = re.sub(r"[#>*|\[\]_~^-]", " ", s)
    return s.strip()


def main() -> int:
    issues: list[tuple[int, str, str]] = []
    warnings: list[tuple[int, str, str]] = []
    stats = Counter()
    for e in BASELINE["entries"]:
        order = e["order"]
        cn = (ROOT / e["target_path"]).read_text(encoding="utf-8")
        en = (ROOT / e["en_md"]).read_text(encoding="utf-8")
        parts = BLOCK.split(cn)
        # parts = [前缀, 编号, 内容, 编号, 内容, ...]
        blocks = list(zip(parts[1::2], parts[2::2]))
        assert len(blocks) == e["blocks"], (order, len(blocks), e["blocks"])
        stats["块"] += len(blocks)
        ep = BLOCK.split(en)
        en_blocks = dict(zip(ep[1::2], ep[2::2]))

        for num, body in blocks:
            clean = strip_marks(body)
            en_clean = strip_marks(en_blocks.get(num, ""))
            if not en_clean:
                stats["原本空块"] += 1
                continue  # 英文底稿该块即为空（分页/占位），不算漏译
            if not clean:
                issues.append((order, f"整段漏译 {num}", e["target_path"]))
                continue
            han = len(re.findall(r"[\u4e00-\u9fff]", clean))
            words = re.findall(r"[A-Za-z]{3,}", clean)
            # 纯英文块可能是约定保留的书名/人名/公式/文献题名，列为待精读提示，不作硬阻断。
            if han == 0 and (len(words) >= 8 or (clean == en_clean and len(clean) >= 40)):
                warnings.append((order, f"英文块 {num} ({len(words)} 词)", e["target_path"]))

        # 图注：数量、编号集合、图片文件名编号对应、图片紧跟图注
        cn_caps = CAP.findall(cn)
        en_caps = re.findall(r"> \*\*Figure (\d+)-(\d+)\.", en)
        cn_set = sorted({f"{a}-{b}" for a, b, _ in cn_caps})
        en_set = sorted({f"{a}-{b}" for a, b in en_caps})
        stats["图注"] += len(cn_caps)
        if cn_set != en_set:
            issues.append((order, f"图注编号集合与底稿不符 {cn_set} vs {en_set}", e["target_path"]))
        for a, b, text in cn_caps:
            if not text.strip():
                issues.append((order, f"图注 {a}-{b} 无说明文字", e["target_path"]))
        pairs = re.findall(r"!\[\]\(assets/aadg_(\d{2})(\d{2})\.png\)\n> \*\*图 (\d+)-(\d+)", cn)
        stats["图片图注配对"] += len(pairs)
        n_imgs = len(IMG.findall(cn))
        if len(pairs) != n_imgs:
            issues.append((order, f"图片 {n_imgs} 与图注配对 {len(pairs)} 不等", e["target_path"]))
        for nn, mm, a, b in pairs:
            if int(nn) != int(a) or int(mm) != int(b):
                issues.append((order, f"图片 aadg_{nn}{mm} 与图注 {a}-{b} 编号错配", e["target_path"]))

    # 发布路径一致性（可选，需要 dist 产物）
    if "--publish" in sys.argv:
        src_files = [ROOT / e["target_path"] for e in BASELINE["entries"]] + [
            ROOT / "cn-book/back/index.md"]
        merged = (ROOT / "dist/book.md")
        pdfmd = (ROOT / "dist/book.pdf.md")
        if merged.is_file() and pdfmd.is_file():
            a, b = merged.read_text(encoding="utf-8"), pdfmd.read_text(encoding="utf-8")
            for label, text in (("dist/book.md", a), ("dist/book.pdf.md", b)):
                imgs = len(re.findall(r"!\[\]\(", text))
                codes = len(list(FENCE.finditer(text)))
                rows = len(re.findall(r"(?m)^\| ", text))
                stats[label + " 图片"] = imgs
                stats[label + " 代码块"] = codes
                stats[label + " 表格行"] = rows
                if imgs != 69:
                    issues.append((0, f"{label} 图片 {imgs} ≠ 69", label))
                if codes != 220:
                    issues.append((0, f"{label} 代码块 {codes} ≠ 220", label))
            ca = [m.group(3) for m in FENCE.finditer(a)]
            cb = [m.group(3) for m in FENCE.finditer(b)]
            if ca != cb:
                issues.append((0, "PDF 专用源稿代码块被 MATH 替换污染", "dist/book.pdf.md"))
        else:
            issues.append((0, "缺 dist/book.md 或 dist/book.pdf.md", "dist/"))

    print("检查统计", dict(stats))
    print("阻断问题数", len(issues))
    for o, msg, f in issues[:40]:
        print(f"  {o:02d} {f}: {msg}")
    print("待精读英文块提示", len(warnings))
    for o, msg, f in warnings[:40]:
        print(f"  提示 {o:02d} {f}: {msg}")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
