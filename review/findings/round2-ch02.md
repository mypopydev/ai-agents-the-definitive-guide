# 第二轮 · 第 2 章 逐块双语精读

## 覆盖范围

英文底稿 `review/en/ch02.en.md` 与中文译文 `cn-book/ch02.md` 按 `<!--eNNNN-->` 切块，两边各 227 块、编号与 id 后缀一一对应，已逐块回英文底稿核实，覆盖 e0001–e0227 全部 227 块，无跳过。

覆盖对象：38 个代码块及前后说明文字、8 张图注（`> **图 2-N …**`）、4 张表（表 2-1 ~ 表 2-4，逐格核对）、3 组提示框／侧栏（TIP e0028–e0030、NOTE e0099–e0101、WARNING e0132–e0134）、脚注 e0225–e0227 与文件末尾既有译者注。

机械复核结果（均一致，不构成意见）：代码块围栏内逐行与英文底稿逐字相同；链接目标除 `.html`→`.md` 的全书体例外完全一致；示例 2-1~2-34、图 2-1~2-8、表 2-1~2-4 的题注编号与正文交叉引用编号集合一致；散文数字 token（含 `3` 分支因子、`6` 种模式、`100`/`150` recursion_limit 所在说明、`30 seconds`、`two minutes`、`800-word` 所在代码块等）无差异；未发现漏句、增句、否定／条件／因果倒置或实义漏译增译；全角标点与题注体例无违规。

术语表复核：`agentic workflow`（e0088「智能体工作流」）、`agentic setups`（e0057「智能体配置」）、`追踪`／`跟踪`、`编排`／`协调`、`计划`／`规划` 等均属第三节「有意保留的成对译法」及复合词保留范围，未回改；`criteria` 在 e0012／e0034／e0087 分别作「评价标准」／「停止标准」，后者为 `stopping criteria` 固定搭配，不硬套；`reasoning and action（推理与行动）`（e0046）按本轮判定不修；`CoT`／`ToT`／`ReAct`／`supervisor`／`hierarchical` 缩写与中文名符合第一节；文献标题保留英文符合第三节。`docs/术语表.md` 第三节各项未作回改。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:655 / EN e0112 | 轻微 | 中英混排空格 | `[Example 2-16](#b_call) runs the HTTP<!--idx:id400--> call only after approval and stores api_result.` | `[示例 2-16](#b_call) 只在批准后才执行 HTTP调用，并存入 \`api_result\`。`（`<!--idx:id400--><a id="id400"></a>` 夹在 `HTTP` 与「调用」之间，渲染后连写） | 在中英之间补一个空格，idx 组原位不动，如 `HTTP<!--idx:id400--><a id="id400"></a> 调用` | 术语表第四节「中英混排时中文与英文/数字之间加一个空格」；EN `HTTP call` 为两词。idx 回填锚点不得改动，故只补空格 |
| cn:949 / EN e0143 | 轻微 | 中英混排空格 | `…richer collaborations between human<!--idx:id411--><!--idx:id412--> and agents.` | `…演进为人与Agent 之间更丰富的协作。`（idx 组夹在「与」与 `Agent` 之间） | 保留「与 Agent」之间的空格，idx 组不动，如 `人与<!--idx:id411--><a id="id411"></a><!--idx:id412--><a id="id412"></a> Agent 之间` | 同上体例；EN `between human and agents` |
| cn:971 / EN e0150 | 轻微 | 中英混排空格 | `Each worker agent<!--idx:id422-->… then gets a clear role` | `随后每个工作 Agent都有明确角色` | `随后每个工作 Agent 都有明确角色`（空格置于 idx 组之后） | 同上体例；EN `gets a clear role` 为独立谓语，中文 `Agent` 与「都」之间应断开 |
| cn:971 / EN e0150 | 轻微 | 中英混排空格 | `A supervisor agent<!--idx:id426-->… sits on top, coordinating the specialists` | `一个监督者 Agent位于上层，协调这些专家` | `一个监督者 Agent 位于上层` | 同上体例；idx 组 `id426`/`id427` 原位不动 |
| cn:1326 / EN e0197 | 轻微 | 中英混排空格 | `Here, agents<!--idx:jc2.46-->… hand off control to one another dynamically based on their specializations.` | `这里，Agent依据各自专长动态地相互交接控制权。` | `这里，Agent 依据各自专长动态地相互交接控制权。` | 同上体例；idx 组 `jc2.46`–`jc2.51` 原位不动 |
| cn:492 / EN e0090 | 轻微 | 指代／语义细节 | `In those moments you might laugh and say to yourself, addressing the AI agent: “You’re joking, right?”` | `那种时刻你或许会笑着对 AI Agent 说：「你在开玩笑吧？」` | `那种时刻你或许会笑着心里对自己说，冲着 AI Agent 来一句：「你在开玩笑吧？」` | 英文 `say to yourself` 与 `addressing the AI agent` 并存，现译只落实后者，「自言自语／心里说」的意味丢失，属细节性实义漏译，不影响主干语义 |
| cn:59 / EN e0013 | 轻微 | 翻译腔 | `To make how you might want to implement this into your workflow more explicit, let’s look at an agent for data analysis.` | `为了更清楚地说明如何把它实现到你的工作流中，我们来看一个用于数据分析的 Agent。` | `为了更具体地说明你可能如何把它落到自己的工作流里，我们来看一个用于数据分析的 Agent。` | `how you might want to` 的情态未体现；`implement … into` 直译成「实现到……中」搭配生硬 |
| cn:5 / EN e0002 | 轻微 | 术语／缩写括注 | `…and evolve into MASs that plan, react, and reflect in real time.` | `…演化为能够实时规划、反应与反思的多智能体系统（MAS）。` | `…演化为能够实时规划、反应与反思的 MAS。`（或去掉括注径作「多智能体系统」） | 原文此处为缩写 `MASs`；`cn-book/ch01.md:27` 已有首现括注「多智能体系统（MAS）」，本章属重复括注；全书 `MAS` 18 处按缩写保留、`多智能体系统` 39 处，本章 e0037 亦保留 `MAS`。属全书缩写归一范围，本轮不回改 |
| cn:1492 / EN e0222 | 轻微 | 翻译腔 | `Interrupts, approval gates, and review steps demonstrated how guardrails make agents trustworthy in real-world settings where errors carry real consequences.` | `中断、批准门与审查步骤展示了护栏如何让 Agent 在现实场景中值得信赖——在那里，错误会带来真实后果。` | `中断、批准门与审查步骤展示了护栏如何让 Agent 在错误会带来真实后果的现实场景中值得信赖。` | `where` 引导的限制性定语从句直译成后置「在那里」是欧化语序，中文宜前置定语；`guardrails`→「护栏」符合术语表，不改 |

## 统计

阻断 0 / 重要 0 / 轻微 9 / 合计 9

本轮无阻断与重要项，按「轻微项只记录不批量改」的约定，`cn-book/ch02.md` 实修 0 处；既有译者注、锚点、`<!--idx:ID-->`、`<a id>`、代码块、图片路径、链接目标、标题层级、表格结构均未改动。

## 未决项

- 5 处中英混排空格（cn:655、949、971 ×2、1326）均因 `<!--idx:ID-->` 回填锚点恰好插在中英边界；若统一补空格，需先确认全书 idx 边界的空格体例（空格置于注释组之前还是之后），宜在专门的排版轮次统一处理，本轮未改。
- e0002 `多智能体系统（MAS）` 与第 1 章首现括注重复，是否随全书缩写归一一并调整，需跨章定夺；本轮只记录。
