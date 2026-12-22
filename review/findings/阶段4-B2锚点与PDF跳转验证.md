# 阶段 4 专项 · B2 锚点与 PDF 内部跳转验证

不发布、不改动译文与产物。范围：台账 `review/检查台账.md:36` 的 B2「`anchors.lua` 未生效：PDF 无 `\hypertarget`，1977 索引链接与内部跳转可用性未验证」，本专项给出可登记台账的明确裁定。口径：阶段 4 只核对、不修复；阶段 2 待确认动作①「修复 `image_float.lua`/`anchors.lua` 生效条件」已交阶段 5（台账 :49,:58），本阶段不实施。方法：`pdfinfo -dests` / `pdftotext -layout` / `strings` / `pypdf`（读 `/Annots`、`/A`、`/Names /Dests`）/ 日志跨行正则 / HTML 锚点与 `href` 命中；机理在 **/tmp 副本**（`/tmp/b2_check/`）用 `pandoc -t json`、`pandoc -s --to=latex --lua-filter` 生成 LaTeX 中间产物，并用 `xelatex` + `hyperref` 做 4 组最小配对实验。未在项目内重建 `dist/`、未提交 git。

## 一、口径与数量

| 项 | 实测 | 命令 / 输出片段 |
|---|---|---|
| PDF 页数 / 生成链 | 292 页，`LaTeX via pandoc` + `xdvipdfmx` | `pdfinfo dist/book.pdf` → `Pages: 292`、`Creator: LaTeX via pandoc` |
| 命名目的地 | **375** 个，全为 Pandoc/LaTeX 自动名 | `pdfinfo -dests dist/book.pdf \| wc -l` → `376`（含表头 `Page Destination Name`）；按末列 `"..."` 精确解析为 375 |
| 目的地分类 | `page.*` 292（阿拉伯 288 + 罗马 i–iv 4）、`subsection*.*` 51、`section*.*` 24、`Item.*` 5、`chapter*.*` 2、`Doc-Start` 1 | `python3` 统计 `pdfinfo -dests` 末列；与 `pypdf` 遍历 `/Names /Dests` 树得 375 完全一致 |
| 自定义目的地 | `idNNN` **0**、`jcN.M` **0**、任意含 `hypertarget` **0** | `pdfinfo -dests ... \| grep -E '"(id\|jc)'` 无输出；`/Dests` 树 `^id\d+$` 0、`^jc\d+\.\d+$` 0 |
| 链接注解 | **209** 个 `/Link`，集中在 78 页 | `pypdf` 遍历 `PdfReader('dist/book.pdf').pages` 的 `/Annots` → `{'/Link': 209}` |
| 注解动作 | `/URI` **184** + `/GoTo` **25** + `/Dest` **0** | `/A action 分类 {'/GoTo': 25, '/URI': 184}`；25 个 GoTo 全在第 3 页目录，`/D` 为 `chapter*.53`、`section*.54`–`section*.77` |
| 日志警告 | **2428** 条 `[WARNING]` = 2427 条 `Hyper reference \`X' undefined` + 1 条汇总 | `grep -c '\[WARNING\]' dist/pdf-build.log` → `2428`；唯一不含 `Hyper reference` 的行：`[WARNING] [makePDF] LaTeX Warning: There were undefined references.` |
| 警告引用 / 唯一锚点 | **2427 / 2342**（跨行正则）；单行正则为 2406 / 2322，差异是 LaTeX 断行产生的 21 条无反引号续行 | `re.findall(r"Hyper reference\s+\`([^']*)'", log)`；基线「唯一 2322」为单行口径 |
| 源稿 / HTML 锚点 | `<a id="` **3657** 个（唯一 **3623**），三份源稿一致 | `grep -o '<a id="' dist/index.html \| wc -l` → `3657`；`grep -oE '<a id="[^"]+"' ... \| sort -u \| wc -l` → `3623` |
| 片段链接 | **2427** = 索引 1977 + 内部片段 450 | `grep -oE '\]\(\.\./ch[0-9]+\.md#[^)]+\)' cn-book/back/index.md \| wc -l` → `1977`；`cn-book/` 其余 14 份文件合计 `450`；`grep -oE '\]\(#[^)]+\)' dist/book.pdf.md \| wc -l` → `2427` |

**HTML 侧命中**：`href="#` 6175 个（唯一 6089），其中 3723 个 `cbN-M` 行号锚点、25 个 Pandoc 自动 header id、2427 个源稿片段链接；**2427/2427 源稿片段目标命中 `<a id>` 集合，0 miss**。`strings dist/book.pdf | grep -c hypertarget` → `0`（另 `id425`、`jc6.2`、`chapter_1` 亦为 0，PDF 对象流压缩，以 `pypdf` 为准）。

## 二、多层实测

| 层 | 实测 | 判定 |
|---|---|---|
| 构建命令 | `tools/build_book.py:162-185` 用 `--lua-filter tools/image_float.lua`、`--lua-filter tools/anchors.lua`、`--pdf-engine=xelatex`、`-H tools/pdf_header.tex`、`-V colorlinks=true`；`pdf_header.tex` 只配 `fvextra` 折行，无 hyperref/锚点补丁 | 两个 filter 确实被传入 PDF 链；`\hypertarget` 依赖 Pandoc 默认模板加载的 `hyperref`，无额外兜底 |
| LaTeX 中间产物（/tmp 副本） | `pandoc dist/book.pdf.md -s --to=latex --lua-filter /tmp/b2_check/anchors.lua -o /tmp/b2_check/book_with.tex` → 987607 字节；`hypertarget=0`、`\hyperlink=0`、`<a id=0`、`\phantomsection=0`、`\label{=76`、`\hyperref[=2427`（唯一 2342）、`includegraphics=69` | `anchors.lua` 未产生任何 LaTeX 目标；69 图内联印证 B1 同批失效 |
| 日志 ↔ 中间产物 | 跨行正则提取的 2427 个引用与 `\hyperref[` 提取的 2427 个引用，`Counter` **双向差集均为空**；唯一锚点同为 2342 | 2427 条警告逐条对应 2427 个内部链接引用，**无第三类来源**；A 类（源码/中间产物）实证 |
| PDF 目标 | `/Names /Dests` 375 个全是自动名，`idNNN`/`jcN.M`/语义锚点 0 个 | 内部跳转目的地**完全缺失** |
| PDF 注解 | 292 页 209 个 `/Link`：184 个 URI 外链（如 `https://oreil.ly/github-ai-agents`、`mailto:support@oreilly.com`）+ 25 个目录 GoTo；指向 3623 个 `<a id>` 的 GoTo **0**；索引区物理页 285–291 **0 注解**（仅 292 页 1 个） | 目录与外链可用，索引/内部片段链接退化为纯文本 |
| PDF 文本 | `pdftotext -layout -f 289 -l 291 dist/book.pdf -` 保留「• 基于 token 的学习—第 3 章·1、第 3 章·2」「• 工具循环—第 1 章·1、第 1 章·2、第 8 章·1、第 8 章·2」等索引文字，`pdftotext -layout -f 285 -l 292 ... \| grep -oE '第 [0-9]+ 章(·[0-9]+)?' \| wc -l` → `417` 处「第 N 章」标记；`page.N`/`section*.N` 目标仍在 | 链接**文字完整**，只是不可点击；正文内容无缺损（阶段 3 已证 220/220 代码块逐字一致、无缺字） |
| HTML | 3657 个 `<a id>`（唯一 3623）、2427/2427 片段目标命中、`href="#` 6175（唯一 6089） | **HTML 侧内部跳转完整可用**，B2 不影响 HTML 交付 |
| 现有验收 | `tools/build_book.py:188-221` 的 12 项 `verify` 只查 HTML 锚点数 `>=2000`、PDF 存在/页数/中文可读/无缺字/目录/图注/无横向裁切，**无一项检查 PDF 链接注解、命名目的地或 `\hypertarget`** | 与台账 :83「现有验收未发现」一致；B2 属验收盲区，不是验收误判 |

**分档：阻断 0 / 重要 1 / 轻微 0**（本专项范围内）。B2 本身 1 项重要；与 `阶段4-内部片段链接专项.md` 的「重要-1」为同一项，其「重要-2」`break_code` 污染属同一修复批次，见四。

## 三、失效机理

**第一层（阶段 0 已判，本专项实测确认）**：`tools/anchors.lua:5` 的模式 `A = '<a%s+id="([^"]+)"></a>'`，`RawInline`/`RawBlock`（:7-22）都要求 `el.text:match('^' .. A .. '$')`，即**单条完整标签**。Pandoc 3.15 的 markdown 解析器把 `<a id="X"></a>` 拆成开/闭两个节点：

```
$ pandoc -f markdown -t json /tmp/b2_check/sample.md   # 取自 dist/book.pdf.md 开头 400 字节
RawInline ["html", "<a id=\"book-content\">"]
RawInline ["html", "</a>"]
RawInline ["html", "<a id=\"id177\">"]
RawInline ["html", "</a>"]
... 前 5 个 block 类型：Para [ ... ] / BlockQuote / BlockQuote ...
```

`dist/book.pdf.md` 中严格 `<a id="X"></a>` 共 3657 个、`</a>` 3657 个，AST 中均成 `Para` 内的成对 `RawInline('html')`；`^<a...></a>$` 对任何单节点都不成立，`RawBlock` 分支同样不触发。全量中间产物 `hypertarget=0` 即其直接结果。

**第二层（本专项新增，影响阶段 5 修复路径）**：Pandoc 3.15 把 `[文字](#X)` 输出为 **`\hyperref[X]{文字}`**，它引用 `\label{X}`；而 `anchors.lua` 设计输出的 `\hypertarget{X}{}` 定义的是 **`\hyperlink{X}{}`** 的目标。两者**不配套**。在 `/tmp/b2_check/hyp/` 用 `xelatex`+`hyperref` 各编译两遍实测：

| 实验 | LaTeX 形态 | 结果（`grep -i undefined` / `pdfinfo -dests` / `pypdf /Annots`） |
|---|---|---|
| a | 仅 `\hyperref[id425]{...}`，无目标 | `Hyper reference \`id425' ... undefined`；无 `id425` 目的地；无 `/GoTo` |
| **b** | `\hypertarget{id425}{}` + `\hyperref[id425]{...}` | **仍报 `Hyper reference \`id425' ... undefined`**；目的地新增 `"id425"`，但 `/GoTo` 注解 **0** |
| c | `\phantomsection\label{id425}` + `\hyperref[id425]{...}` | 无警告；目的地 `section*.1`；`/GoTo section*.1` **可跳转** |
| d | `\hypertarget{id425}{}` + `\hyperlink{id425}{...}` | 无警告；目的地 `id425`；`/GoTo id425` **可跳转** |

即：**仅把 `anchors.lua` 修到能输出 `\hypertarget`，仍不能恢复这 2427 条链接的跳转**，只会让 `pdfinfo -dests` 多出 3623 个命名目标而警告与死链不变。Pandoc 原生属性语法自带正确配对：`pandoc /tmp/b2_check/hyp/e_span.md -t latex` 中 `[]{#jc6.2}` → `\protect\phantomsection\label{jc6.2}{}`，`[第 6 章](#jc6.2)` → `\hyperref[jc6.2]{第 6 章}`。

**可行性探针（不写入项目）**：`/tmp/b2_check/anchors_probe.lua` 把开标签改为 `pandoc.RawInline('latex','\\protect\\phantomsection\\label{'..id..'}{}')`、吞掉 `</a>`，对全量源稿生成 `/tmp/b2_check/book_probe.tex`：`\phantomsection\label{` **3657** 个（唯一 3623）、`\hyperref[` 2427 个，引用命中 label **2426/2427**；唯一未命中为 `wait_for_interrupt_ux5cux2560ux2fallowbreak...and_prompt`，对应 `dist/book.pdf.md:2133` 被 `merge_pdf` 的 `break_code`（`tools/build_book.py:126`）插入 `` `\allowbreak{}` `` 的污染 frag（HTML 侧 `book.md` 无污染）。与 `阶段4-内部片段链接专项.md` 的「重要-2」为同一项，须同批处理。

**与 B1 的区别（同因不同果）**：`tools/image_float.lua:45-74` 的 `Blocks` 要求 `Para[Image]` + 紧随 `BlockQuote`，而 Pandoc 3.15 把无空行的图片行与图注行合并成单个 `Para [Image, SoftBreak, Str, Strong]`。两个 filter 的根因同为「Pandoc 3.15 的 AST 形态与 filter 的块/行结构假设不符」，且都在同一条 `--lua-filter` 链上（台账 :49 待确认动作①）。但后果不同：

| | B1（`image_float.lua`） | B2（`anchors.lua`） |
|---|---|---|
| 缺失产物 | `figure`/`caption*` 0，69 图内联 `\includegraphics`，图注段内文本 | `\hypertarget`/`\label` 0，2427 个 `\hyperref[` 无目标 |
| 表现 | **可见版式问题**：图注与图片并排、图片仅占版心 29.8%（阶段 2 实测升级），未致断页留白/裁切 | **交互缺失**：链接文字完整（索引「第 N 章·k」仍在），仅不可点击；目录 25 GoTo 与 184 URI 外链不受影响 |
| 影响面 | 69 张图 | 2427 条链接（1977 索引 + 450 内部片段），PDF 一层 |

## 四、裁定与交接

- **B2 判为重要、非阻断，状态由「可用性未验证」闭合为「已验证」**：PDF 层内部跳转不可用，源稿层与 HTML 层完整可用；不改动译文、不重排正文、不影响 PDF 文本内容完整性与 220 代码块复制一致性。台账 :36 的 B2 可登记为「**已核对·重要非阻断·交阶段 5**」，与 `阶段4-内部片段链接专项.md` 的「重要-1」口径一致。**不构成发布阻断**：HTML 主交付路径 2427/2427 命中，PDF 的目录、外链、正文、图注文字均可用，缺失的仅是 PDF 内部导航交互。
- **证据等级：A+B（自 B 升级）**。A 类：`tools/anchors.lua:5-22`、`tools/build_book.py:162-185` 源码，`/tmp` 全量 LaTeX 中间产物与 `xelatex` 最小实验可复现；B 类：`pypdf` 读 209 `/Annots`、375 `/Dests`、`pdfinfo -dests`、`pdftotext -layout`、2428 条日志警告、`dist/index.html` 命中实测。原 B 级「LaTeX 中间产物 + pdfimages + 页面抽检」中的推断项已被上述实测取代。
- **轻微项**：无新增。基线口径差异仅作记录——`pdfinfo -dests` 的 `wc -l` 376 含表头，精确目标 375；日志「唯一 2322」为单行正则口径，跨行正则为 2342，与中间产物 `\hyperref[` 的 2342 完全一致。二者均不改变裁定。

**交阶段 5 的裁定建议（本阶段不实施修复，与阶段 2 待确认动作①、B1 同批处理）**：

1. **修复路径（按推荐序，均只动 `tools/`，不动 `cn-book/`/译文）**：
   - ① 改 `anchors.lua` 匹配拆分后的 `RawInline`：识别 `^<a%s+id="([^"]+)">$` 输出 `\protect\phantomsection\label{X}{}`（或 `pandoc.RawInline('latex', ...)`），并吞掉配对的 `</a>`；与 `\hyperref[X]` 天然配套。/tmp 探针已验证可生成 3657 个 label、2426/2427 引用命中。
   - ② 在构建链预处理：把 `<a id="X"></a>` 归一为 Pandoc 原生 `[]{#X}` Span（或改 `merge_pdf` 输出），由 Pandoc 自己生成 `\phantomsection\label`；须确认 HTML 版（不经 `merge_pdf`）锚点不退化。
   - ③ 保留 `\hypertarget` 输出，另加 filter 把 `#X` 的 `Link` 节点改写为 `\hyperlink{X}{...}`（对应实验 d）；改动面大于①。
   - **排除**：仅修 `anchors.lua` 使其输出 `\hypertarget` 而不改引用侧——实验 b 证明警告与死链仍在，`阶段4-内部片段链接专项.md:98` 的修复建议已据此改写。
   - 同批修 `tools/build_book.py:126` 的 `break_code` 正则（或让 `merge_pdf` 跳过含 `](` 的片段），否则修复后仍残留 1 条无效跳转。修复 `image_float.lua` 时一并复核是否新增 `\phantomsection`/`\label` 与 id 冲突（该专项「轻微-1/2」）。
2. **修复后回归验证**（按台账 :60-67 四步顺序，与上一轮基线对照区分复现项/新增项）：`python3 tools/check_content.py --publish` → `python3 tools/verify_translation.py` → `python3 tools/build_book.py all` → `python3 tools/negative_tests.py <副本根>`；检查器崩溃或关键指标未测不得放行。在此之上补 4 项针对性验收：① `dist/pdf-build.log` 的 `Hyper reference` 警告归零（仅剩 0–1 条汇总）、无 `ux5cux2560…` 转义引用名；② `pdfinfo -dests` 出现 3623 个自定义命名目标、`pypdf` 出现 2427 个指向它们的 `/GoTo`（或等价命名目标），184 URI 与 25 目录 GoTo 不减；③ `dist/book.pdf.md` 的 2427 个 frag 与 `dist/book.md` 多重集完全相等；④ `pdfinfo` 页数、`pdftotext -layout` 文本与 `build_book.py verify` 12 项、`negative_tests.py` 13 负例全绿，并复测 B1 的 figure/caption 与图宽，确认两个 filter 同批生效未互相干扰。建议把「PDF 内部跳转」补进 `verify()`，以免再次落入验收盲区。
