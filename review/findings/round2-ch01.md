# 第二轮 · 第 1 章 逐块双语精读

## 覆盖范围

- 英文底稿 `review/en/ch01.en.md`、中文译文 `cn-book/ch01.md`，按 `<!--eNNNN-->` 切块，两边同编号一一对应，覆盖 e0001–e0151 全部 151 块（含带 id 后缀的 e0062、e0135、e0149、e0150、e0151），无跳过。必要时分段读文件，逐块回英文底稿核实。
- 结构核对：19 个代码块逐字一致、6 张图片路径一致、44 个链接目标一一对应（中文版 `.md` 后缀为全书体例）、2 张表与 13 个示例题注编号一致、12 组定义列表编号一致、交叉引用编号（图 1-1～1-6、表 1-1/1-2、示例 1-1～1-13、第 2 章与第 10 章）一致、散文数字分布完全一致（含 18°C、324、42、2023、2025、3.6、v23 等）。
- 检查维度：实义漏译/增译；数字、单位、百分比、否定、条件、因果；术语表符合度（`Agent`、`Agent 系统`、`多智能体`、`大语言模型（LLM）`、`提示词`、`检查点`、`工具调用`、`编排`/`协调`、`计划`/`规划`、`追踪`/`跟踪`，第三节「有意保留」的成对译法未回改）；FSM/HSM/guard/transition/state/superstate/substate/history/checkpoint 等状态机术语；代码前后说明文字忠实度；交叉引用编号；图注/表题/示例题文字；提示框与侧栏（e0010–e0013、e0018–e0020、e0079–e0081）；定义列表逐条；全角标点与中英混排空格；翻译腔与指代。
- 既有 `<!-- 译者注：… -->` 保留；锚点（含 id 后缀）、`<!--idx:ID-->`、`<a id>`、代码块内容、图片路径、链接目标、标题层级、表格结构均未改动。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:166 / EN e0044 | 重要 | 翻译腔与指代（实义偏差） | This nested structure helps manage complexity, keeps policies consistent, and makes the overall system easier to reason about and maintain. | 这种嵌套结构有助于管理复杂性、保持策略一致，并让整个系统更易于推理…和维护。 | 并让整个系统更易于理解…和维护。 | `reason about` 指人对系统的理解/分析把握，非本书核心术语 `reasoning`（推理）；译「推理」易被读作系统自身在推理，与全书「推理」用法冲突。已按建议用 Edit 实修 1 处。 |
| cn:8 / EN e0003 | 轻微 | 实义漏译 | …maps to tools like retrieval systems or web searches, which refine the output beyond the model's own raw ability. | 它们让输出超越模型自身的原始能力 | 让输出经精炼后超越模型自身的原始能力 | `refine`（精炼/改进）这一方式信息未译出，仅保留结果「超越」；轻微项只记录不批量改。 |
| cn:51 / EN e0017 | 轻微 | 翻译腔与语气 | And no, before you ask, the answer to everything about AI agents is not 42 | 还有，别急着问，关于 AI Agent 一切问题的答案并不是 42 | 还有，不用问，关于 AI Agent 一切问题的答案并不是 42 | `before you ask` 是插入语「在你发问之前我先说」，现译「别急着问」变成祈使，语气微偏；未改。 |
| cn:66 / EN e0022 | 轻微 | 翻译腔 | …this book is written for readers who want to go beyond curiosity | 本书面向的是那些想越过好奇心的读者 | 想不止于好奇、要动手实践的读者 | 「越过好奇心」为逐词直译，中文生硬；未改。 |
| cn:124 / EN e0035 | 轻微 | 全角标点 | …instead of a single prompt for "write a blog post," | 你不必用一条提示词来写"一篇博客文章" | 中文散文引号统一为 `“ ”`（同类另见 cn:149、163、278、290、508、831） | 术语表第四节「简体中文、全角标点」，散文用了半角 `"`；若全书统一以半角直引号作中文引号则维持现状，本轮不批量改。 |
| cn:269 / EN e0054 | 轻微 | 翻译腔 | **2** Compile with checkpointing. | 带检查点编译。 | 编译时启用检查点机制。 | `checkpointing` 指启用检查点机制的编译方式，「带检查点编译」易读作「携带检查点去编译」；未改。 |
| cn:421 / EN e0081 | 轻微 | 翻译腔 | …are explicitly tuned for coding, tool use, and powering agentic systems. | …都明确针对编码、工具使用和为 Agent 系统提供动力做了调优 | …针对编码、工具使用和驱动 Agent 系统做了调优 | 「为…提供动力」为 `powering` 的直译腔，中文技术写作惯用「驱动」；未改。 |

## 统计

阻断 0 / 重要 1 / 轻微 6 / 合计 7

## 未决项

- 中文散文半角直引号（cn:124 等 8 处）与术语表「全角标点」约定不符；若属全书统一体例则保留，需体例层裁定，本轮作为轻微项不批量改。
- 章间链接 `ch02.md#chapter_2`、`ch10.md#chapter_10` 对应英文 `ch02.html#chapter_2`、`ch10.html#chapter_10`，属中文版文件后缀体例，按「链接目标逐字保留」未动。
- `cfg_branch` 未定义系原书代码疑误，已有文末 `<!-- 译者注：… -->` 记录，按体例保留，不静默改命令或数字。
- 图内英文标签按术语表第五节裁定不重绘、不新增对照。
