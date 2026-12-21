# 第二轮 · 第 6 章 逐块双语精读

## 覆盖范围

英文底稿 `review/en/ch06.en.md` 与中文译文 `cn-book/ch06.md` 按 `<!--eNNNN-->` 切块，两边各 143 块、编号与 id 后缀一一对应，已逐块回英文底稿核实，覆盖 e0001–e0143 全部 143 块，无跳过。清单 order 12，14 个代码块、4 张图（图 6-1~6-4）、4 张表（表 6-1~6-4，逐格核对）。

覆盖对象：13 个示例题注（示例 6-1~6-13）及各示例前后说明文字与编号释义（e0024、e0028、e0032、e0036、e0047、e0056、e0117、e0124、e0128、e0132）、4 条图注、4 张表逐格、4 组提示框／侧栏（WARNING e0050–e0052、NOTE e0062–e0064、TIP e0080–e0082、WARNING e0104–e0106、WARNING e0111–e0113，共 5 组）、系统提示词与命令所在代码块（e0088、e0119、e0123、e0127、e0131）及其前后说明文字、章末结语 e0140–e0143。

机械复核结果（均一致，不构成意见）：143 块编号集合与 id 后缀完全相同；14 个代码块围栏内逐行与英文底稿逐字相同（含 `20`/`3`/`300`/`2`/`60`、`timeout=20 * 60`、`CALL_BUDGET = 50`、`sk-prod-DEADBEEF-do-not-leak`、系统提示词 `SYSTEM` 全文、四反引号围栏 ````python）；141 个 `<!--idx:ID-->` 注释集合完全相同；26 处交叉引用目标集合与频次完全相同；4 个图片路径完全相同；示例 6-1~6-13、图 6-1~6-4、表 6-1~6-4 题注编号与正文交叉引用编号集合一致；链接目标除 `.html`→`.md` 的全书体例外完全一致。

术语表复核：`agentic systems`／`agentic system`（e0003、e0005、e0008、e0135、e0138）均作「Agent 系统」；`prompt injection`（e0004、e0107、e0135、e0142）作「提示注入」、`system prompt`（e0010、e0121）作「系统提示词」；`guardrail` 类安全术语依表作「护栏／交接／沙箱／检查点／工具调用」，本章实际出现的 `sandbox`→「沙箱」、`checkpoint`→「检查点」、`least-privilege`→「最小权限」、`allowlist`→「允许列表」、`argument gates`→「参数闸门」、`capability escalation`→「能力升级」、`defense in depth`→「纵深防御」、`deny-by-default`→「默认拒绝」、`fail fast`→「快速失败」、`blast radius`→「影响半径」、`defensible evidence`→「可辩护的证据」均符合；`MCP`（e0012）、`A2A`／Agent2Agent、`E2B`、`LangGraph`、`Monty`、`Docker`、`Firecracker`、`gVisor`、`Kubernetes`、`GCP`、`Streamlit`、`FastAPI`、`OpenRouter`、`Tavily`、`Pydantic AI`、`OWASP`、`CLI`、`MAS` 等专名按原文形态保留，符合第一节与第五节「第 6 章 e0012 归一为 `MCP`」裁定；`Listing` 式题注统一「示例 6-N」，`Figure`／`Table` 统一「图 6-N」／「表 6-N」；`latency`→「延迟」、`telemetry` 类未出现、`context`→「上下文」；`编排`／`协调`、`计划`／`规划`、`追踪`／`跟踪` 未出现需回改的漂移。提示框标记 `> **[WARNING]**`→`> **警告**`、`> **[NOTE]**`→`> **注**`、`> **[TIP]**`→`> **提示**` 符合第五节体例。

数字、单位、否定、条件、因果重点复核（均无差异）：`200 rows`→「200 行」、`first 20 points`→「前 20 个点」、`ten items`／`best three`→「十个条目」／「最佳三个」、`eight items with two tools each`／`sixteen tool calls`→「八个条目、每个两个工具」／「十六次工具调用」、`eight cities times two tools is sixteen calls`→「八个城市乘两个工具是十六次调用」、`16 tool calls`／`0 round trips`→「16 次工具调用」／「模型往返 0 次」、`Port 8010`→「端口 8010」、`microseconds rather than hundreds of milliseconds`→「以微秒计，而非数百毫秒」、`microsecond startup`→「微秒级启动」；`Reasoning mistakes are reversible. Execution isn't.`（e0037）、`not mutually exclusive`（e0041）、`it isn't a hard security boundary`（e0069）、`should not automatically inherit access`（e0108）、`should therefore never mean`（e0120）、`recoverable, but ungoverned execution isn't`（e0138）、`if the runtime isn't constrained`（e0142）等否定与条件句未见倒置或漏译；`optimizes for completion, not restraint`（e0005）、`not as a replacement ... but as an additional isolation layer`（e0075）、`as defense in depth, not as your only boundary`（e0113）等对比结构忠实。未发现漏句、增句或实义漏译增译。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:39 / EN e0011 | 轻微 | 术语／语义细节 | `The "corporate" benefit` | 「企业级」收益 | 「「公司」收益」或「「企业视角」收益」 | 原文给 `corporate` 加引号，呼应 e0005 `corporate spy`（译「企业间谍」）的公司／内部人比喻，指公司场景里的收益；本章 e0010 已把 `enterprise-grade deployments` 译「企业级部署」，此处再用「企业级」与 enterprise-grade 撞词，掩盖了引号的比喻指向。属表头措辞细节，不影响三列内容 |
| cn:45 / EN e0012 | 轻微 | 介词／因果轻微偏差 | `While LangGraph produces tool requests, A2A enforces and executes them against MCP and streams every decision as standardized events and artifacts.` | A2A 依据 MCP 对它们做强制检查与执行 | A2A 针对 MCP 对它们做强制检查与执行（或「对它们做强制检查并交由 MCP 执行」） | `against MCP` 的 MCP 是执行对象／承载方，而强制检查的依据是 `policy`（e0020 `structured governance policy`、e0031 `policy.is_tool_allowed`）；「依据 MCP」把执行对象误作检查依据，引入了原文没有的依据关系。上下文已明确策略来源，主干语义未变，故记轻微 |
| cn:45 / EN e0012 | 轻微 | 轻微增译 | `MCP increases capability density and reachable surface area.` | MCP 提高了能力密度与可达的攻击面 | MCP 提高了能力密度与可达面（或「可达的表面区域」） | 原文 `reachable surface area` 无 `attack`，译「攻击面」增出「攻击」。安全语境下「攻击面」是合理引申，属措辞层面增译，不改 |
| cn:23 / EN e0008 | 轻微 | 翻译腔／指代 | `in a different way than intended by the creators of A2A` | 以一种不同于 [Agent2Agent (A2A) 协议](https://oreil.ly/6nwok)创造者本意的方式来使用它 | 以一种不同于 [Agent2Agent (A2A) 协议](https://oreil.ly/6nwok) 的创造者本意的方式（或重排为「以 A2A 创造者本意之外的方式」） | 链接文字后直接接「创造者本意」，渲染为「Agent2Agent (A2A) 协议创造者本意」，缺结构助词而粘连；且原文用破折号补出的 `an open protocol ...` 说明被后置，长定语略欧化。链接目标与锚点不得改动，只记不改 |
| cn:508 / EN e0061 | 轻微 | 数的一致 | `for instance, if you run CLI agents` | 例如你运行 [CLI agent](https://oreil.ly/28LGE) 时 | 例如你运行 [CLI agents](https://oreil.ly/28LGE) 时 | 原文为复数 `CLI agents`，链接文字译作单数 `CLI agent`。中文无复数形态，属链接文字细节，不改 |
| cn:536 / EN e0070 | 轻微 | 中英混排空格（idx 边界） | `is an <!--idx:id956-->open source virtualization technology` | 是一项 <!--idx:id956--><a id="id956"></a>开源虚拟化技术 | 去掉「一项」后的空格，或统一 idx 边界空格体例 | 英文 idx 组插在 `an` 与 `open` 之间，译文保留了该处空格，渲染为「一项 开源虚拟化技术」，中文与中文之间不应有空格；术语表第四节体例。`<!--idx:ID-->`／`<a id>` 原位不得改动，故只记录 |
| cn:654 / EN e0097 | 轻微 | 中英混排空格（idx 边界） | `With <!--idx:jc6.41-->sequential tool calling, the model has to step through that process one call at a time.` | 用 <!--idx:jc6.41--><a id="jc6.41"></a>顺序式工具调用，模型必须一次一个调用地走完整个过程 | 去掉「用」后的空格，idx 组不动 | 同上；英文 idx 插在 `With` 与 `sequential` 之间，渲染为「用 顺序式工具调用」。属全书 idx 边界空格体例问题，宜在专门排版轮次统一处理 |
| cn:892 / EN e0134 | 轻微 | 中英混排空格（idx 边界） | `For example,<!--idx:id1003--> Pydantic AI's \`CodeModeToolset\`` | 例如，<!--idx:id1003--><a id="id1003"></a>Pydantic AI 的 `CodeModeToolset` | 若统一 idx 边界空格体例，在 idx 组与 `Pydantic AI` 之间补空格 | 英文 idx 后紧跟 ` Pydantic AI`（含前置空格），译文「例如，」后直接 `Pydantic AI`，全角标点后接英文一般不加空格；但同章 cn:536、cn:654 同类边界保留了空格，三者体例不齐。与第 2 章轮次所记 idx 边界空格问题同源，记不改 |
| cn:645 / EN e0094 | 轻微 | 缩写括注／增译 | `if two independent coding agents are working in a MAS together` | 在一个 MAS（多智能体系统）中协同工作 | 在一个 MAS 中协同工作 | 原文仅缩写 `MAS`，术语表第一节「缩写保留」、第五节曾就「译稿额外展开全称」做过归一（第 6 章 e0012 `MCP`、第 9 章）；`cn-book/ch01.md` 已有首现括注「多智能体系统（MAS）」，本章属反向重复括注且为缩写在前。属跨章缩写归一范围，只记录不回改 |
| cn:459 / EN e0052 | 轻微 | 术语一致性 | `so the attempt failed fast and resulted in a clean error` | 因此这次尝试很快失败，干净地报错 | 因此这次尝试快速失败，干净地报错 | 本章 `fail fast` 定译「快速失败」（e0041、e0059、e0074「快速失败强制」、e0141），`failed fast` 为同一术语的叙述性用法，译「很快失败」与既定译法不齐。属细节一致性，不改 |
| cn:527 / EN e0067 | 轻微 | 翻译腔 | `expose only a small HTTP surface for starting runs` | 只暴露一个很小的 HTTP 表面 | 只暴露一个很小的 HTTP 接口面（或「暴露面」） | `surface` 在安全语境指暴露面／攻击面，直译「表面」生硬；同章 e0012 `reachable surface area` 亦按「面」处理。属措辞，不改 |
| cn:878 / EN e0132 | 轻微 | 指代／语义细节 | `so the model's code can degrade gracefully instead of escalating` | 使模型的代码可以优雅降级，而不是升级 | 使模型的代码可以优雅降级，而不是能力升级 | `escalating` 呼应本章 `capability escalation`（e0012、e0024、e0028 均译「能力升级」），单译「升级」略含糊。属细节性指代，不改 |

## 统计

阻断 0 / 重要 0 / 轻微 12 / 合计 12

本轮无阻断与重要项，按「轻微项只记录不批量改」的约定，`cn-book/ch06.md` 实修 0 处；块锚点（含 id 后缀）、`<!--idx:ID-->`、`<a id>`、代码块内容、图片路径、链接目标、标题层级、表格结构均未改动，未使用脚本批量替换，未修改其他文件。

## 未决项

- 3 处 idx 边界空格（cn:536、cn:654、cn:892）与「例如，」后接英文是否补空格的体例不一致，且与第 2 章轮次所记 5 处同源；需先定全书 idx 边界空格体例（空格置于注释组之前还是之后、中文标点后接英文是否加空格），宜在专门排版轮次统一处理，本轮未改。
- cn:45 `against MCP` 译「依据 MCP」把执行对象当成了检查依据，属措辞级因果偏差（上下文已明确策略为检查依据，主干语义未变），本轮判轻微只记录；若后续按「因果／依据关系」从严复核，可升级为重要项并改为「针对 MCP」。
- cn:645 `MAS（多智能体系统）` 为缩写在前、中文全称括注的重复括注，是否随全书缩写归一一并调整，需跨章定夺；本轮只记录。
