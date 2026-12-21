# 第二轮 · 第 8 章 逐块双语精读

## 覆盖范围

英文底稿 `review/en/ch08.en.md` 与中文译文 `cn-book/ch08.md` 按 `<!--eNNNN-->` 切块，两边各 118 块（112 个普通锚点 + 6 个带 `id` 后缀锚点 e0017/e0035/e0072/e0101/e0102/e0109），编号集合与 id 后缀一一对应，已逐块回英文底稿核实，覆盖 e0001–e0118 全部 118 块，无跳过。清单 order 14，11 个代码块、6 张图（图 8-1~8-6）、6 张表（表 8-1~8-6，逐格核对）、11 个示例题注（示例 8-1~8-11）。

覆盖对象：11 个示例题注及各示例前后说明文字与编号释义（e0042、e0046、e0050、e0054、e0058、e0092 共 6 组 callout，连同代码块内 `co_…`／`callout_…` 锚点）、6 条图注、6 张表逐格（表 8-1 四列两行、表 8-2 两列五行、表 8-3 两列十行、表 8-4 三列八行、表 8-5 三列两行、表 8-6 两列八行）、5 组提示框／侧栏（WARNING e0012–e0014、TIP e0060–e0062、TIP e0068–e0070、TIP e0076–e0079、NOTE e0093–e0096）、e0033/e0111 两组粗体小标题清单（各 4 项与 8 项）、e0026 三条项目符号、章末结语 e0114–e0118。

机械复核结果（均一致，不构成意见）：118 块编号集合与 id 后缀完全相同；158 个 `<!--idx:ID-->` 注释集合完全相同；11 个代码块围栏内逐行与英文底稿逐字相同（含 e0053 里被压成两行的 `f"Phase 1/2 -\n        generated …"`、e0049/e0053/e0082/e0085/e0088/e0091/e0099 的标识符、字符串字面量、`temperature=0`、`"openai/gpt-4.1-mini"`、`"tool_budget": 2`、`attacks_per_vulnerability_type=1`、`SYSTEM_PROMPT` 全文、`BLOCKED::` 等转换产物）；44 处链接目标除 `ch07.html`/`ch06.html`/`ch09.html`→`.md` 的全书体例外完全一致；26 个交叉引用锚点目标集合与频次（`#stress_test_table` 2 次，其余各 1 次）完全相同；6 个图片路径完全相同；图 8-1~8-6、表 8-1~8-6、示例 8-1~8-11 题注编号与正文交叉引用编号集合一致；中英混排空格与全角标点抽查无违规（中文与半角字母/数字之间均有空格，中文语境无半角标点，代码块、锚点、链接语法内符号除外）。

术语表复核：`agent`／`agentic systems`／`agent systems` 均作「Agent」（章标题 e0001「Agent 系统的基础评估与运行观测」符合第二节章标题归一裁定）；`evaluation`→「评估」、`benchmark/benchmarking`→「基准测试／公开基准测试／自定义基准测试」、`evaluation standards`（e0079，非 `criteria`）→「评估标准」、`scoring rules`/`scoring signals`→「打分规则／打分信号」、`evaluation harness`→「评估框架」（e0022 起全书统一，见未决项）、`stress testing`/`stress dimensions`→「压力测试／压力维度」；`latency`→「延迟」（e0109、e0111）、`telemetry`→「遥测」（e0108）、`trace/tracing`→「追踪」、`tracking`→「跟踪」（e0111）、`observability`→「可观测性」；`prompt`→「提示词」、`system prompt`→「系统提示词」、`prompt injection`→「提示词注入」；`context` 技术语境→「上下文」（e0014、e0047、e0072 ASI06），比喻义 e0006「Agent 评估周期的语境」按第三节有意保留；`orchestration`→「编排」（表 8-1「不安全的工具编排」、e0115「不安全的编排」）；`MCP`（e0108、e0111）按原文缩写形态保留，无额外全称展开；`LangGraph`／`Gradio`／`OpenRouter`／`Pydantic`／`Anthropic`／`Gemini`／`Langfuse`／`LangSmith`／`OpenTelemetry`／`DeepTeam`／`NIST AI RMF`／`MITRE ATLAS`／`OWASP`／`STRIDE` 类专名按原文形态保留；`Listing` 式题注统一「示例 8-N」，`Figure`／`Table` 统一「图 8-N」／「表 8-N」；提示框标记 `> **[WARNING]**`→`> **警告**`、`> **[TIP]**`→`> **提示**`、`> **[NOTE]**`→`> **注**` 符合第五节体例；「评测」「时延」、独立「智能体系统」均无残留。

数字、单位、否定、条件、因果重点复核（均无差异）：`two evaluation tracks`（e0015、e0016、e0018、e0115）、`two phases`（e0051）、`four aspects`（e0032，对应 e0033 四项）、`hundreds of scenario variations`（e0030）、`hundreds or even thousands`（e0055）、`2026`（表 8-3 题）、`100.00% (1/1)` 八行（表 8-4）、`100.00% (3/3)` 与 `100.00% (5/5)`（表 8-5）、`ASI01`–`ASI10`（表 8-3）、`ASI 02`（e0071、e0097、e0100）、`8-1`–`8-6`／`示例 8-1`–`8-11` 编号、6 组 callout 的 `**1**`–`**7**` 序号与 e0042/e0046/e0050/e0054/e0058/e0092 释义一一对应；`doesn't stop`（e0003）、`shouldn't rely solely`（e0010）、`What they don't tell you`（e0011）、`still doesn't guarantee`／`not proof`（e0014）、`If it doesn't exist yet`（e0022）、`The goal is not to build`（e0024）、`Don't treat … as a single prompt only`（e0033）、`rarely occur`（e0036）、`isn't to fully judge`（e0047）、`not as final ground truth`（e0051）、`instead of simply returning a string`（e0089）、`not just the public words`（e0096）、`doesn't guarantee`（e0103）、`doesn't always capture`（e0111）、`can't guarantee`（e0114）等否定与条件句未见倒置或漏译；`Because of this`（e0010）、`For that reason`（e0015）、`which means`（e0014）、`Therefore`（e0055）、`so that you see`（e0086）、`This helps you ensure`（e0112）等因果／目的结构忠实；`In your pre-deployment setting, you control the variables. In production, the variables tend to control you.`（e0106）对比结构未倒置。未发现漏句、增句或实义漏译增译。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:15 / EN e0005 | 轻微 | 图注／翻译腔 | `Figure 8-1. Overview of evaluation and benchmarking agent lifecycle.` | 图 8-1 评估与基准测试 Agent 生命周期概览。 | 图 8-1 评估与基准测试的 Agent 生命周期概览。 | `evaluation and benchmarking` 为并列定语修饰 `agent lifecycle`，与 e0004 `assessment lifecycle`、e0007 三术语（公开基准测试／评估／自定义基准测试）呼应；现译「基准测试 Agent」可连读成一个名词，缺「的」生歧义。属图注措辞细节，不影响图片与图注编号，故记轻微 |
| cn:58 / EN e0016 | 轻微 | 增译 | `[Table 8-1](#early_agent_evaluation) summarizes the role of these two evaluation tracks.` | [表 8-1](#early_agent_evaluation)总结了这两条评估轨道各自的作用。 | ……总结了这两条评估轨道的作用。 | `the role` 为单数定指，「各自」为原文所无的增益；「各有不同用途」是下一块 e0018 `serve a different purpose` 才表达的语义，此处提前植入。主干语义未变，故记轻微 |
| cn:66 / EN e0017 | 轻微 | 翻译腔（表格单元格） | `Does the agent actually behave correctly in the intended workflow?` | Agent 在预期工作流中是否真的行为正确？ | Agent 在预期工作流中是否真的表现正确？（或「行为是否符合预期」） | `behave correctly` 指「表现／行为正确」，「行为正确」系逐词直译，中文生硬；本表其余单元格与表 8-2~8-6 译法均自然。问句形式与语义不变，属措辞级翻译腔 |
| cn:438 / EN e0061 | 轻微 | 侧栏题／一致性 | `> ### Erratic User Intent Switch` | > ### 用户意图的突变切换 | > ### 用户意图的反复无常切换（或「用户意图突变」） | `erratic` 意为反复无常／不稳定，紧随的 e0062 正文同词根 `erratic intent switches` 已译「反复无常的意图切换」；标题作「突变切换」与正文口径不一，且「突变」与「切换」语义叠加。属提示框小标题翻译腔与前后一致性 |
| cn:457 / EN e0067 | 轻微 | 增译 | `… or failures emerging from multi-agent interactions.` | ……或由多智能体交互引发的各种失效。 | ……或由多智能体交互引发的失效。 | `failures` 为复数泛指，中文「各种」为增益；同句并列项 `goal hijacking`、`unsafe tool usage`、`privilege abuse`、`memory poisoning` 均无同类增益词，破坏并列节奏。不影响风险清单实义 |
| cn:469 / EN e0071 | 轻微 | 增译 | `You'll work through ASI 02, which focuses on tool misuse and exploitation.` | 你将完整走一遍 ASI 02，它聚焦于工具误用与利用。 | 你将走一遍 ASI 02……（或「你将逐一走过 ASI 02」） | `work through` 为「逐步处理／走一遍」，原文无 `complete`／`entirely` 之类限定，「完整」为增译；「基础＋扩展」语义由后句 `This acts as your basis that you can extend to the other categories` 承担，与「完整」无关 |
| cn:515 / EN e0079 | 轻微 | 翻译腔 | `In addition, the framework provides built-in mappings to widely used evaluation standards such as …` | 此外，该框架提供到广泛使用的评估标准的内置映射…… | 此外，该框架内置了到广泛使用的评估标准的映射……（或「提供了与广泛使用的评估标准对应的内置映射」） | `provides … mappings to …` 逐词硬译成「提供到……的内置映射」，中文「提供到」不成语。注：`evaluation standards` 非 `criteria`，现译「评估标准」符合术语表第一节 `evaluation`→「评估」，无需改动；仅句式需顺化 |
| cn:707 / EN e0108 | 轻微 | 指代 | `[Table 8-6](#tracing_overview_table) gives you a high-level overview of what you should look for when choosing an observability platform and why it matters.` | [表 8-6](#tracing_overview_table) 从高层次概览了选择可观测性平台时应关注什么、以及它为什么重要。 | ……以及为何重要（或「以及这些信号为何重要」） | `why it matters` 的 `it` 在原文即含糊（可指选择平台这件事，也可呼应表 8-6 列名 `Why it matters` 指各信号）；「它为什么重要」把含糊指代坐实为单数「它」，读者易误指平台。属指代处理，主干信息不变 |

## 统计

阻断 0 / 重要 0 / 轻微 8 / 合计 8

本轮无阻断与重要项，按「轻微项只记录不批量改」的约定，`cn-book/ch08.md` 实修 0 处；块锚点（含 id 后缀）、`<!--idx:ID-->`、`<a id>`、代码块内容、图片路径、链接目标、标题层级、表格结构均未改动，未使用脚本批量替换，未修改其他文件。

## 未决项

- idx 边界空格体例：cn:86「一个小型 <!--idx:id1192-->评估框架」、cn:92「基于 GUI 的 <!--idx…-->评估视图」、cn:332「在这个阶段，<!--idx…--> 裁判打分」、cn:742「分布式追踪 <!--idx…-->帮你」等处，空格归属由 idx 注释在底稿中的位置决定，与第 6 章轮次所记 3 处同源；需先定全书「空格置于注释组之前还是之后」体例，宜在专门排版轮次统一处理，本轮未改。
- `evaluation harness` 全书统一译「评估框架」（本章 e0022、e0023、e0037、e0039、e0047、e0051、e0055、e0059、e0062、e0063、e0065、e0073、e0108、e0116 等 20 余处），是否改用「评估脚手架／评测框架」更贴近 harness 本义，属跨章术语定夺；本轮按现状不改，也不列为术语漂移。
- e0107 图注原文 `Iterative evaluations cycle after deployment.` 中 `evaluations` 为复数（疑原书笔误），译稿按单数「部署后的迭代式评估循环」照译，符合体例「原书疑误照译」；是否按体例在文件末尾补 `<!-- 译者注：… -->`，需与全书译者注清单（第五节裁定后 15 条）统一裁定，本轮未擅自加注。
