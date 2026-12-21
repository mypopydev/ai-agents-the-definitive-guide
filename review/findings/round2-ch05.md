# 第二轮 · 第 5 章 逐块双语精读

## 覆盖范围

- 英文底稿 `review/en/ch05.en.md` 与中文译文 `cn-book/ch05.md` 按 `<!--eNNNN-->` 切块，两边各 166 块、编号与 id 后缀（e0009、e0020、e0078、e0152）一一对应，已逐块回英文底稿核实，覆盖 e0001–e0166 全部 166 块，无跳过。
- 结构核对（均一致，不构成意见）：22 个代码块围栏内逐字相同；5 张图片路径及图注（图 5-1～5-5）；4 张表题（表 5-1～5-4）逐格核对；20 个示例题注（示例 5-1～5-20）文字与编号；callout 编号（e0029、e0033、e0039、e0043、e0047 ×8、e0051 ×5、e0056、e0060、e0073、e0104、e0132、e0136、e0140）；定义列表逐条（e0062、e0092、e0158）；提示框与侧栏（TIP e0075–e0077、e0088–e0090、e0099–e0101、e0148–e0150；WARNING e0082–e0084）；`<!--idx:ID-->` 202 个（集合与顺序一致）；57 个链接目标除 3 处 `.html#`→`.md#` 的全书统一转换外完全相同；散文数字与百分比 token（`p=0.98`、`v=0.9`、`0.998`、`82%`、表 5-2 的 `98.0%/99.8%/~94.1%/~99.4%/~90.4%/~99.0%/~81.7%/~98.0%`、`2025 年 12 月`、四分之一到五分之一、o1/o3、0.2 等）无差异。
- 检查维度：实义漏译/增译；数字、单位、否定、条件、因果；术语表符合度（`Agent`、`Agent 系统`、`多智能体`复合词、`大语言模型`、`提示词`、`检查点`、`工具调用`、`交接`、`编排`/`协调`、`计划`/`规划`、`追踪`、`延迟`、`上下文`、`MCP` 按原文形态、`模型上下文协议` 仅 e0087 一处；第三节「有意保留的成对译法」未回改）；契约/类型化输出/重试/幂等（英文底稿无 `idempot`）/工具调用等术语；Pydantic、Instructor、OpenRouter、FastMCP、LangGraph、OmegaConf、Composio、Docker MCP、gRPC、Tenacity、LangChain、Deep Agents、deepagents、HITL、ART/RULER、o1/o3 等专名；代码与 Prompt 前后说明文字忠实度；交叉引用编号；图注/表题/示例题文字；提示框与侧栏；表格单元格逐格；全角标点与中英混排空格；翻译腔与指代。
- 未发现漏句、增句、否定／条件／因果倒置、数字或编号错误，未发现阻断与重要项；下列 7 条均为轻微项，只记录不批量改。锚点（含 id 后缀）、`<!--idx:ID-->`、`<a id>`、代码块内容、图片路径、链接目标、标题层级、表格结构均未改动。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:123 / EN e0030 | 轻微 | 翻译腔与指代 | `[Example 5-2](#boundary_fix) demonstrates how Pydantic enforces the shape before it can propagate through your MAS.` | 演示了 Pydantic 如何在形状得以于你的 MAS 中传播之前就强制约束它 | 演示了 Pydantic 如何在形状传播进你的 MAS 之前就强制约束它 | `得以于……中传播之前` 为 `before it can propagate through` 的逐词直译，「得以」与被动兼语叠加生硬；句末「它」回指「形状」距离过远。语义无偏差，未改 |
| cn:560 / EN e0087 | 轻微 | 增译（解释性括注） | `the Linux Foundation announced the formation of the Agentic AI Foundation (AAIF)` | Linux 基金会宣布成立 Agentic AI Foundation（AAIF，智能体 AI 基金会） | 若求逐字对应可作「Agentic AI Foundation（AAIF）」 | 机构中文全称「智能体 AI 基金会」为原文所无的解释性括注，属常见增译，不构成误译；术语表第五节仅就 MCP 首现括注作裁定，此处未越界，只记录 |
| cn:560 / EN e0087 | 轻微 | 中英混排空格 | `with founding contributions of Anthropic's [Model Context Protocol (MCP)](https://oreil.ly/nyx8O) and OpenAI's [AGENTS.md](https://agents.md), among others.` | `……与 OpenAI 的 [AGENTS.md](https://agents.md)等` | `[AGENTS.md](https://agents.md) 等` | 术语表第四节「中英混排时中文与英文/数字之间加一个空格」；链接文本为英文 `AGENTS.md`，其后紧接中文「等」。同类链接后接中文者多为中文链接文本（如「本书仓库」中的），不构成通例，未改 |
| cn:572 / EN e0091 | 轻微 | 翻译腔与语义重心 | `You'll then use LangChain MCP adapters in combination with LangGraph, while still retaining the standardized low-level power of MCP tools.` | 随后你会把 LangChain MCP adapters 与 LangGraph 结合使用，同时仍保留 MCP 工具标准化的底层能力 | 同时仍保留 MCP 工具那种标准化、贴近底层的能力 | `the standardized low-level power of MCP tools` 中 `standardized` 与 `low-level` 并列修饰 `power`；现译「MCP 工具标准化的底层能力」易被读作「对 MCP 工具做标准化」的底层能力，修饰关系略偏。主干语义（保留底层能力）不误，未改 |
| cn:891 / EN e0147 | 轻微 | 词义 | `The open source project [Deep Agents](https://oreil.ly/NJmF6) from LangChain brings these principles together in a lightweight agent harness that you can extend…` | 把这些原则汇集到一个轻量的 Agent 框架里 | 把这些原则汇集到一个轻量的 Agent 运行框架／脚手架里 | `harness` 指可挂载工具与策略的运行外壳，译「框架」偏泛且与本书 `framework`（框架）用词重合；属词义精度问题，不影响理解，未改 |
| cn:971 / EN e0160 | 轻微 | 中英混排空格 | `while the notebook to run the full example can be found in the [book's repository](https://oreil.ly/github-ai-agents).` | `而运行完整示例的 notebook则可在[本书仓库](https://oreil.ly/github-ai-agents)中找到` | `notebook 则可在` | 术语表第四节中英混排空格体例；本章其余 `notebook`（cn:145、772、800、818、843、864、879）均与后文有空格或独立成词，此处为孤例，未改 |
| cn:986 / EN e0165 | 轻微 | 翻译腔与结构歧义 | `MCP gave your agents a standardized way to talk to tools, data, and applications with typed contracts` | MCP 给了你的 Agent 一种以类型化契约与工具、数据和应用对话的标准化方式 | 一种用类型化契约与工具、数据和应用对话的标准化方式 | `with typed contracts` 是「对话」的方式状语；现译「以类型化契约与……」中「与」先被读作并列连词时会产生一瞬歧义（似「类型化契约与工具、数据和应用」并列）。语义忠实，未改 |

## 统计

阻断 0 / 重要 0 / 轻微 7 / 合计 7

## 未决项

- e0087 全称形态 `[Model Context Protocol (MCP)](https://oreil.ly/nyx8O)` 现译「模型上下文协议（Model Context Protocol，MCP）」，同时含中文全称、英文全称与缩写；术语表第五节已裁定「第 5 章 1 处原文写全称，译稿相应作中文全称或括注，均忠实」，本轮维持。是否把全书此类双重括注收敛为「模型上下文协议（MCP）」，属跨章括注体例定夺，本轮未改。
- 2 处中英混排空格（cn:560 链接文本后、cn:971 `notebook` 后）与全书「链接/行内代码边界空格」体例相关，参考第 2 章未决项，宜在专门的排版轮次统一处理，本轮只记录。
