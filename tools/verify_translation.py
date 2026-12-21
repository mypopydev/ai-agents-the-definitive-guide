"""对十八项译文做结构与代码一致性核验（不检查中文行文质量）。

用法：python3 tools/verify_translation.py
"""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
X = "{http://www.w3.org/1999/xhtml}"
FENCE = re.compile(r"(?ms)^(`{3,})(\w*)\n(.*?)\n\1$")


def main() -> int:
    manifest = json.loads((ROOT / "review/manifest.json").read_text(encoding="utf-8"))
    baseline = json.loads((ROOT / "review/en/baseline.json").read_text(encoding="utf-8"))
    orders = [e["order"] for e in manifest["entries"] if e["disposition"] == "translate"]
    assert [e["order"] for e in baseline["entries"]] == orders
    assert baseline["source_sha256"] == manifest["source"]["sha256"]

    passed = Counter()
    issues: list[tuple[int, str, str]] = []
    for e in baseline["entries"]:
        order = e["order"]
        en = (ROOT / e["en_md"]).read_text(encoding="utf-8")
        cn = (ROOT / e["target_path"]).read_text(encoding="utf-8")
        doc = ET.fromstring((ROOT / "review/en" / e["source_path"]).read_bytes())

        checks = {}
        orig = ["".join(p.itertext()) for p in doc.iter(X + "pre")]
        eblocks = [x.group(3) for x in FENCE.finditer(en)]
        checks["底稿代码逐字"] = (
            len(orig) == len(eblocks)
            and all(o.rstrip() == g.rstrip() for o, g in zip(orig, eblocks))
        )

        ae = re.findall(r"<!--e\d+[^>]*-->", en)
        ac = re.findall(r"<!--e\d+[^>]*-->", cn)
        checks["块锚点"] = ae == ac and len(ae) == e["blocks"]

        ce = [x.group(0) for x in FENCE.finditer(en)]
        cc = [x.group(0) for x in FENCE.finditer(cn)]
        checks["代码块"] = ce == cc and len(ce) == e["codes"]

        checks["图片路径"] = (
            re.findall(r"!\[\]\(([^)]+)\)", en) == re.findall(r"!\[\]\(([^)]+)\)", cn)
        )
        checks["索引锚点"] = (
            re.findall(r"<!--idx:([^>]+)-->", en)
            == re.findall(r"<!--idx:([^>]+)-->", cn)
        )

        fe, te, ee = (re.findall(p, en) for p in
                      (r"Figure (\d+-\d+)", r"Table (\d+-\d+)", r"Example (\d+-\d+)"))
        fc, tc, ec = (re.findall(p, cn) for p in
                      (r"图 (\d+-\d+)", r"表 (\d+-\d+)", r"示例 (\d+-\d+)"))
        checks["图表编号"] = (sorted(set(fe)) == sorted(set(fc))
                             and sorted(set(te)) == sorted(set(tc))
                             and sorted(set(ee)) == sorted(set(ec)))

        checks["标题层级"] = (
            Counter(re.findall(r"(?m)^(#{1,4}) ", en))
            == Counter(re.findall(r"(?m)^(#{1,4}) ", cn))
        )
        # 中文版跨章链接由 .html 改为 .md，卷首/卷末多一层 ../；比较时归一。
        norm_link = lambda u: u.replace("../", "").replace(".html#", ".md#")
        checks["链接目标"] = (
            sorted(norm_link(u) for u in re.findall(r"\]\(([^)]+)\)", en))
            == sorted(norm_link(u) for u in re.findall(r"\]\(([^)]+)\)", cn))
        )
        rows_en = len(re.findall(r"(?m)^\| ", en))
        rows_cn = len(re.findall(r"(?m)^\| ", cn))
        checks["表格行数"] = rows_en == rows_cn
        checks["中文正文"] = bool(re.search(r"[\u4e00-\u9fff]", cn)) and len(cn) > 100

        # 内部片段链接必须能在目标文件找到 <a id="..."></a> 锚点。
        all_anchors = {
            (e2["target_path"], a)
            for e2 in baseline["entries"]
            for a in re.findall(r'<a id="([^"]+)"></a>',
                                (ROOT / e2["target_path"]).read_text(encoding="utf-8"))
        }
        unresolved = []
        for u in re.findall(r"\]\(([^)]*#[^)]+)\)", cn):
            if u.startswith("http"):
                continue
            rel, frag = u.split("#", 1)
            if rel.endswith(".md"):
                target = ((ROOT / e["target_path"]).parent / rel).resolve()
                rel_path = target.relative_to(ROOT).as_posix()
            else:
                rel_path = e["target_path"]
            if (rel_path, frag) not in all_anchors:
                unresolved.append(u)
        checks["内部链接命中"] = not unresolved

        for key, ok in checks.items():
            passed[key] += int(ok)
            if not ok:
                issues.append((order, key, e["target_path"]))
        status = "OK" if all(checks.values()) else "FAIL " + ",".join(
            k for k, v in checks.items() if not v)
        print(f"{order:02d} {Path(e['target_path']).name:24s} "
              f"块{e['blocks']:4d} 码{len(ce):3d} 图{e['images']:2d} "
              f"表格行{rows_en:3d} 字符{len(cn):6d}  {status}")

    print("---")
    print("通过项（满分 18）：", dict(passed))
    print("问题：", issues)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
