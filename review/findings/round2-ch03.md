# 第二轮 · 第 3 章 逐块双语精读

## 覆盖范围

英文底稿 `review/en/ch03.en.md` 与中文译文 `cn-book/ch03.md` 按 `<!--eNNNN-->` 切块，两边各 221 块（含 `<!--e0011 id=rl_learning_modes-->` 等 11 个带 id 后缀锚点），编号与 id 后缀逐一同号对应，已逐块回英文底稿核实，覆盖 e0001–e0221 全部 221 块，无跳过。先读 `docs/术语表.md`，本轮结论不复用此前任何校审结论。

覆盖对象：22 个代码块及前后说明文字、10 张图注（图 3-1~3-10）、7 张表（表 3-1~表 3-7，47 行逐格核对）、19 个示例题注（示例 3-1~3-19）、9 行独立数学公式、TIP 提示框（e0018–e0020）、NOTE 提示框（e0111–e0113）、10 组代码标注（callout）说明、4 条脚注（e0218–e0221）与文件末尾既有 7 条 `<!-- 译者注：… -->`。

机械复核结果（均一致，不构成意见）：22 个围栏代码块内容与英文底稿逐行逐字相同（含 `training_config` 各项数值、`openai/o3`、`openai/gpt-4.1`、`gpt-4o`、`alpha, beta = 0.7, 0.3`、`for i in range(5)`、Fibonacci 打印输出等）；9 行独立公式（πθ(o∣q)、𝔻KL、wi,t、Ai、ℒGRPO、si(θ)、𝒥GSPO、UCT(s)）原样保留，MathML 压平属已知底稿转换缺陷 B5，不作译误；链接目标除 `.html`→`.md` 的全书体例外 63/63 完全一致；`<!--idx:ID-->` 序列 221/221 与英文底稿完全同序；图 3-1~3-10、表 3-1~3-7、示例 3-1~3-19 题注编号与正文交叉引用锚点集合（38 个 `#` 目标）逐项一致，`#ruler_rewward_math` 按原书疑误保留；散文数字 token 逐块比对无差异（`0` 到 `1`、`3, 3, 4, 5` 与 `24`、`five`、`0.9/0.6/0.05` 所在代码、脚注年份 2024/2025 等）；表格 47 行列数与列结构一致（含 e0056 表 3-4 分隔行 5 列、数据行 3 列的原书异常，译者注已记）；标题层级 17/17 一致；未发现漏句、增句、否定／条件／因果倒置、数字单位百分比误译或实义漏译增译。

术语表复核：`agent`/`Agent`、`提示词`、`上下文`、`评估`/`评价标准`/`评分量表`、`工具调用`、`编排`/`协调`、`计划`/`规划`、`追踪`/`跟踪`、`LLM`、`MCP` 无关项、`Listing`→`示例 N-M`、`Figure`/`Table`→`图 N-M`/`表 N-M` 均符合第一节与第四节；`RL`/`GRPO`/`GSPO`/`PPO`/`DPO`/`RLHF`/`KL`/`UCT`/`MCTS`/`AB-MCTS`/`AB-MCTS-M`/`AB-MCTS-A`/`GEN`/`CONT`/`RULER`/`ART`/`rLLM`/`MoE`/`Qwen3`/`LLM-as-judge`/`ReAct`/`TreeQuest`/`Fibonacci` 等专名与缩写按原文形态处理；第三节「有意保留的成对译法」及复合词保留范围（e0203/e0204/e0205 `agentic workflows`→「Agent 化工作流」、e0204 `multi-agent programs`→「多智能体程序」、e0085 `trace`→「追踪」、e0202/e0208 `orchestration`→「编排」、e0205/e0209/e0211 `coordination`→「协调」、e0001/e0011/e0042/e0164 `planning`→「规划」、技术语境 `context`→「上下文」）均未回改；原书疑误照译并保留 7 条译者注，未静默改命令或数字。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:214 / EN e0059 | 轻微 | 时序／条件连词 | `This design made GRPO one of the first RL methods to scale language models reliably, before GSPO refined it further.` | `这一设计使 GRPO 成为最早能可靠地规模化语言模型的 RL 方法之一，直到 GSPO 进一步打磨了它。` | `……RL 方法之一；后来 GSPO 又进一步打磨了它。` | `before` 表"在……之前／随后"的先后关系，不是"直到……为止"的终止条件；现译可读作 GRPO 的地位在 GSPO 出现时终止，属时序细节偏移，不影响主干语义。idx 组 `id497`–`id504` 原位不动；轻微项只记录不改 |
| cn:1048 / EN e0169 | 轻微 | 程度限定增译 | `This flexibility is essential for your agents, because even a single prompt can generate an infinite variety of responses.` | `因为哪怕一个提示词也能生成近乎无限的回复变化` | `因为哪怕一个提示词也能生成无限多样的回复` | `infinite variety` 是无限（夸张表述），现译增「近乎」弱化绝对程度；`variety` 作「多样的回复」更贴合。固定分支因子、`AB-MCTS` 让树按需生长等条件与因果均保留，属措辞层面 |
| cn:303 / EN e0082 | 轻微 | 并列结构／语气 | `The result is not just an agent that performs tasks, but one that develops a deeper understanding of how to improve itself both in context and when collaborating with other agents.` | `无论在上下文内，还是与其他 Agent 协作时` | `既在上下文内，也在与其他 Agent 协作时` | `both … and …` 为并列追加，「无论……还是……」带让步／任指语气，属语气增译；`not just … but …` 已由「不只是……而是……」落实；`in context` 按术语表 `context`→「上下文」处理，未回改 |
| cn:467 / EN e0103 | 轻微 | 措辞／翻译腔 | `It also accelerates convergence because partial improvements receive proportional credit.` | `它还加速了收敛，因为局部改进也能得到相应的功劳。` | `因为部分（渐进）改进也能得到成比例的奖励份额。` | `partial` 指"部分的／渐进的"，「局部」易读作空间局部；`credit` 在 RL 语境指奖励归因／功劳份额，译「功劳」偏口语。因果、收敛与「可自我纠正、可解释且高效」三项结果均保留 |
| cn:524 / EN e0119 | 轻微 | 中英混排空格 | `I omitted this part here too, but in the [notebook](https://oreil.ly/kkiQs) you’ll find this under the section “Exact Search Tool with Fractions.”` | `但在[notebook](https://oreil.ly/kkiQs)中，你可以在「Exact Search Tool with Fractions」一节下找到它。` | `但在 [notebook](https://oreil.ly/kkiQs) 中，……` | 术语表第四节「中英混排时中文与英文/数字之间加一个空格」；英文 `in the [notebook]` 前后均为独立词，渲染后呈「在notebook中」连写。链接目标与锚点不得改动，故只补空格；轻微项只记录不改 |
| cn:72 / EN e0017 | 轻微 | 措辞一致性 | `Early systems used simple, hand-crafted rules, but that approach doesn’t work well for open-ended LLM-based agents.` | `早期系统使用简单的人工规则` | `早期系统使用简单的手工设计规则` | `hand-crafted` 强调人工设计，与本章 e0059「手工设计的奖励缩放」、e0202「手工奖励」同源；「人工规则」易与「人类反馈／人工标注」混读。不属术语表已定词，仅措辞层面；`doesn’t work well` 的否定已由「并不奏效」落实 |
| cn:319 / EN e0087 | 轻微 | 交叉引用空格体例 | `You’ll start by preparing the messages for the LLM, as in [Example 3-1](#messages_init_RULER).` | `你会先为 LLM 准备好消息，如[示例 3-1](#messages_init_RULER)所示。` | 若统一体例可作 `如[示例 3-1](#messages_init_RULER) 所示` | 术语表第四节中英／数字空格；链接标签以数字结尾，其后紧接中文「所示」呈「3-1所示」连写。此形为全书通例（ch01、ch11 同形），属跨章排版体例，本轮不单独改 |

## 统计

阻断 0 / 重要 0 / 轻微 7 / 合计 7

本轮无阻断与重要项，按「轻微项只记录不批量改」的约定，`cn-book/ch03.md` 实修 0 处；既有 7 条译者注、`<!--eNNNN-->` 锚点（含 id 后缀）、`<!--idx:ID-->`、`<a id>`、代码块内容、图片路径、链接目标、标题层级、表格结构均未改动，未使用脚本批量替换，未修改其他文件。

## 未决项

- cn:524 的中英混排空格与 cn:319 一类「链接标签数字 + 中文」连写，均属全书排版体例而非本章译误；若统一补空格，需先确认全书 idx／链接边界的空格位置口径，宜在专门排版轮次处理，本轮未改。
- e0203／e0204／e0205 `agentic workflows` 在本章作「Agent 化工作流」3 处，全书他章通例为「Agent 工作流」18 处与「智能体工作流」4 处；依术语表第三节「有意保留」与复合词保留口径不回改，是否跨章统一需另行定夺，本轮只记录不改。
