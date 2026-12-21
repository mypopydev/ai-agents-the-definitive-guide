# 第二轮 · 第 9 章 逐块双语精读

## 覆盖范围

按 `<!--eNNNN-->` 切块，英文底稿 `review/en/ch09.en.md` 与中文译文 `cn-book/ch09.md` 同编号一一对应，**e0001–e0137 共 137 块全部逐块回英文底稿核实，无跳过**。两边锚点序列经比对完全一致。

清单项复核：21 个代码块（逐字比对，含标识符、语言标记与字符串字面量，0 处不一致）、2 张图（`assets/aadg_0901.png`、`assets/aadg_0902.png` 及图 9-1／图 9-2 图注）、5 张表（表 9-1 至表 9-5，逐格核对表题、表头与全部单元格）。

其余结构项：`<!--idx:ID-->` 109 处序列一致；`<!--eNNNN id=…-->` 后缀 8 处一致；`<a id>` 与链接目标 49 处一致（`.html`→`.md` 为本地化既定体例）；示例题 `示例 9-1` 至 `示例 9-20` 共 20 条编号与题注文字逐一比对；8 组编号注释（1–8 的 callout 说明）逐条比对；警告提示框与侧栏（e0020–e0022）；脚注 1–3（e0135–e0137）；交叉引用编号 31 处（表/图/示例/章节/文献链接）编号与链接目标逐项核对；全角标点与中英混排空格经全文扫描，除脚注标记「论文1」（对应原文 `paper1`）外无缺空格或半角标点混入。

重点维度复核结论：数字、单位、否定、条件、因果无偏差；评估术语（基准测试、评分量表、评价标准、轨迹、评委、RULER、DeepEval 等）与 `docs/术语表.md` 相符；`多轮 MCP 指标`（e0046）已是归一形态，未回改全称；代码前后说明文字忠实；图注、表题、示例题文字忠实；提示框与侧栏完整；`agentic systems` 统一作 `Agent 系统`，`Agent`／`LLM`／`MCP` 形态符合术语表。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:152 / EN e0027 | 轻微 | 翻译腔／语域 | so the next step prevents the later filtering logic from becoming cluttered with repeated format checks | 因此下一步可避免后续过滤逻辑被重复的格式检查弄得一团乱 | 因此下一步可避免后续过滤逻辑因重复的格式检查而变得杂乱 | `cluttered` 为「堆满、杂乱」义，「弄得一团乱」偏口语，与本书技术散文语域不合；实义无误，按要求仅记录不批量改 |
| cn:870 / EN e0114 | 轻微 | 增译／指代 | or lose track of context after several interactions | 或在多次交互后丢失上下文线索 | 或在多次交互后跟丢上下文 | `lose track of` 表「失去对……的跟踪」，「线索」为原文所无；术语表第三节列 `追踪`↔trace/tracing ／ `跟踪`↔track/tracking 成对译法。实义无误，仅记录 |
| cn:954 / EN e0129 | 轻微 | 翻译腔／语气弱化 | This gives you a stronger basis for model selection, system changes, and release decisions than isolated spot checks ever could. | 相较孤立的抽查所能给出的依据，这为模型选择、系统改动和发布决策提供了更坚实的基础。 | 这为模型选择、系统改动和发布决策提供了远比孤立的抽查更坚实的基础。 | `ever could` 的强调语气（抽查从来给不出这种依据）未译出；`basis` 原文仅一处，现译拆作「依据」「基础」两处，属轻微增译并重组了比较结构。实义无误，仅记录 |

## 统计

阻断 0 / 重要 0 / 轻微 3 / 合计 3

本轮无阻断与重要项，故 `cn-book/ch09.md` 未作 Edit 修订（实修 0 处）；3 条轻微项按要求只记录、不批量改。锚点、`<!--idx:ID-->`、`<a id>`、代码块、图片路径、链接目标、标题层级、表格结构均未改动。

## 未决项

1. e0059 原文 `You can decide whether you want to push scores back into your tracing platform` 与同块后文 `Pushing traces back can be useful` 指代不一，疑为原书笔误（应为 pushing scores back）。现译分别作「把分数回写」「把轨迹回写」，属术语表「原书疑误照译」，且未加 `<!-- 译者注：… -->`。是否补译者注请定夺；本轮不改动。
2. e0056 `the explanation becomes part of your audit trail` 现译「解释会成为审计轨迹的一部分」。`audit trail` 的标准译法「审计轨迹」与本章 `轨迹`（trace/trajectory）的评估术语同形，是否需区分（如「审计跟踪」）待定；术语表未裁定该词，本轮不改。
