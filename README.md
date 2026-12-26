# AI Agents: The Definitive Guide 中文翻译工程

英文书 EPUB 的中文翻译、校对与离线产物构建工程。**发布口径**：仓库本身仍不入库版权材料与 `dist/` 产物，但已按明确授权创建 GitHub Release `v1.0.0`，公开发布 `dist/book.pdf`（304 页）作为版本附件；该发布动作覆盖了工程早期「不发布」的口径，详见 `review/终检报告.md` 第八节。

## 定位与口径

- 基准：原书 EPUB（sha256 `c7c4157a…`）、`review/manifest.json` 21 项清单（18 `translate` / 2 `preserve` / 1 `regenerate`）、18 份英文底稿（2086 块锚点）、19 份中文源稿、84 张 PNG。
- **版权材料不入库、构建产物可重建**（见 `.gitignore`）：原书 `*.epub`、`review/en/OEBPS/`、`review/en/*.en.md`、`review/en/index_entries.json`、`dist/`、`*.pdf` 均被忽略；中文源稿、检查记录、构建脚本与基线数据入库。
- 当前本地产物：阶段 0–5、十六批构建链修复、复核2 C1/C3 与七项裁定修订之后，已修复目录父子结构：原书116项 + 赞誉/书名页/版本说明3项，共119项目录与书签，25侧栏只保留正文。`build_book.py verify` 41 项验收通过，独立目录测试17项及四步回归通过；`dist/book.pdf` 303 页。本轮未提交、推送或发布；已发布的 `v1.0.0` 附件仍为旧304页版本，tag与Release未更新。
- 文档入口是 `review/终检报告.md` 与 `review/检查台账.md`，而非面向外部的"项目介绍"；本文件只补一个导航入口，不替代上述两份结论文档。

## 目录结构

| 路径 | 内容 |
|---|---|
| `cn-book/` | 19 份中文源稿：卷首 4、正文 `ch01.md`–`ch12.md`、卷末 3（含重建索引） |
| `assets/` | 84 张 PNG（69 正式图、13 编号图元、封面、页脚装饰） |
| `review/manifest.json` | 21 项原文清单与 `translate`/`preserve`/`regenerate` 规则 |
| `review/en/` | 英文底稿与基线数据：`baseline.json`（2086 块 / 220 代码块 / 69 图）、`block_ids.json`、`toc_levels.json`（116 项层级）、`footnotes.json`（29 条回链）、`index_entries_zh.json`（1237 条中文词条） |
| `review/findings/` | 42 份检查报告 + 1 份覆盖 CSV（阶段 1–4 的 32 份 + 复核 00–04 的 5 份 + 复核2组 0–4 的 5 份） |
| `review/检查台账.md` | 阶段状态、阻断项 B1–B7、回归顺序 |
| `review/终检报告.md` | 交付物清单、六阶段结论、十六批修复、遗留项闭合状态、版本发布记录 |
| `review/阶段0-守卫自审.md` | 守卫覆盖与盲区自审 |
| `docs/术语表.md` | 5 节：已定译法、归一裁定、成对译法、体例约定、待定项裁定 |
| `tools/` | 19 个文件：构建、三套守卫、13 负例、9 个 Lua 过滤器、`pdf_header.tex`、`test_book_toc.py` 独立目录回归测试 |
| `dist/` | 构建产物（不入库）：`book.md`、`book.pdf.md`、`index.html`、`book.pdf`、`html-build.log`、`pdf-build.log` |

## 构建

```bash
python3 tools/build_book.py [all|html|pdf|merge|verify]
```

默认依次执行 `merge` → HTML → PDF → `verify`。`merge` 合并 19 份源稿并做锚点/标题层级/表格/链接的构建链处理；PDF 经 `pandoc + xelatex` 与 9 个 Lua 过滤器，最终跑 `verify()` 的 41 项验收（含HTML/PDF目录父子结构及侧栏标题保留）。产物写入 `dist/`（被 `.gitignore` 忽略）。

各脚本用途与用法见其文件头 docstring，例如 `tools/negative_tests.py <副本根>` 在 `cp -R` 建立的副本上注入 13 个负例并恢复现场，不修改真实项目。

## 检查与回归

**独立目录测试**：`python3 -B -m unittest discover -s tools -p 'test_*.py' -v`（17项，实际调用Pandoc和XeLaTeX；覆盖侧栏后三级节点、同名书签、负例及任意目录长度的卷首页码）。

**回归顺序（每批修订后，固定四步）**：

1. `python3 tools/check_content.py --publish`
2. `python3 tools/verify_translation.py`
3. `python3 tools/build_book.py all`
4. `python3 tools/negative_tests.py <副本根>`

与上一轮基线对照，区分**复现项**与**新增项**；检查器崩溃或关键指标未测时不得放行。

**修订流程**：沿用 TDD——先补一项会失败的验收，再实现，再全量重建，最后跑上述四步回归。意见分档 **阻断 / 重要 / 轻微**；证据等级 **A**（原始 XHTML / 底稿 / LaTeX 中间产物 / 最小实验）、**B**（产物量测 / 页面抽检）。检查报告写作范式见 `review/findings/阶段4-表专项核对.md`（口径与数量／多层核对结果／逐条分级／裁定与交接）。

## 文档索引

- 总说明与交付物清单：`review/终检报告.md`
- 阶段状态与回归顺序：`review/检查台账.md`
- 上轮复核基线与遗留项台账：`review/findings/复核-00-基线与遗留项清单.md`
- 上轮三组复核结论与修订批次建议：`review/findings/复核-04-汇总与裁定建议.md`
- 复核2 基线与 2086 块覆盖表：`review/findings/复核2-00-基线与覆盖表.md`、`review/findings/复核2-00-覆盖表.csv`
- 复核2 汇总、裁定与批次落地：`review/findings/复核2-04-汇总与裁定建议.md`
- 原文清单规则：`review/manifest.json`
- 术语与体例：`docs/术语表.md`

## 协作口径

- 版权材料与 `dist/` 产物不入库；产物可由 `tools/build_book.py` 复现。版本发布（`v1.0.0` tag 与 Release 附件）须明确授权，见终检报告第八节。
- 提交按合适粒度（实现与文档分开）；推送远端、创建 tag 与发布 Release 均需明确要求。
- 检查阶段只读边界：不擅自发布，不改动译稿、底稿、构建脚本与台账，结论先登记为 findings 与汇总，是否修订、如何修订另行裁定。
