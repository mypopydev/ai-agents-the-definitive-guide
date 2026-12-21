# 第二轮 · 第 12 章 逐块双语精读

## 覆盖范围

按 `<!--eNNNN-->` 切块，英文底稿 `review/en/ch12.en.md` 与中文译文 `cn-book/ch12.md` 同编号一一对应，**e0001–e0145 共 145 块全部逐块回英文底稿核实，无跳过**（清单 order 18）。两边锚点序列（145 处，含 7 处 `id=` 后缀：`layered_agent_threat_model_overview`、`cia_agent_mapping`、`risk_examples`、`layer_threat_mapping`、`attack_selection`、`scanner_outcomes`、`id1724`）经比对完全一致；`<!--idx:ID-->` 190 处序列一致。

清单项复核：11 个代码块逐字比对（含标识符、语言标记、字符串字面量与尾随空格，0 处不一致）；5 张图（`assets/aadg_1201.png`–`aadg_1205.png` 及图 12-1 至图 12-5 图注）；6 张表（表 12-1 至表 12-6，逐格核对表题、表头与全部单元格，行列结构一致）；示例题 `示例 12-1` 至 `示例 12-11` 共 11 条编号与题注文字逐一比对；10 组编号注释共 43 条 callout 说明逐条比对；7 个提示框/注框（`[WARNING]`×1→`警告`、`[NOTE]`×2→`注`、`[TIP]`×4→`提示`）与 7 个 `> ###` 侧栏标题；脚注 1（e0145，`LlamaFirewall1` 引用与之呼应）；交叉引用编号（图 12-1~12-5、表 12-1~12-6、示例 12-1~12-11、章节链接 `ch06`/`ch08`/`ch10`、25 处内部锚点）编号与链接目标逐项核对，`.html`→`.md` 为本地化既定体例。

重点维度复核结论：数字（`$2,000`→`2000 美元`、`400` 条、`five-day`→`五日`、`2025`）、单位、否定（`no attacker is needed`、`Rate limits aren't exceeded`、`isn't limited to`、`doesn't have to come from the user` 等）、条件（`only when`/`only probes…when`）、因果（`which is why`/`Therefore`）逐句核对无偏差；实义漏译/增译逐块排查无实质偏差；安全术语（攻击面、信任边界/边界、保护目标、CIA、过度授权/权限过大/过宽的权限、威胁建模、护栏、HITL、STRIDE 类框架名、NIST、OWASP Top 10 for Agentic Applications）与 `docs/术语表.md` 相符；`AI Agent` 章标题（e0001）与 `Agent 系统` 归一（e0006、e0011、e0033、e0055 等全部 `agentic systems`／`agent systems` 形态）符合口径，`多智能体` 复合词按术语表保留；`LLM`／`RAG`／`CIA`／`HITL` 缩写、`untrusted`／`developer`／`tool`／`allow`／`block` 等代码标识符按体例保留；代码前后说明文字（11 处示例前导语、43 条 callout、4 个实操工作流 bullet）忠实；图注、表题、示例题文字忠实；全角标点与中英混排空格经全文扫描，无半角标点混入、无缺空格处。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:5 / EN e0002 | 轻微 | 翻译腔／并列结构 | extend classical threat modeling to nondeterministic, agentic systems | 把经典威胁建模扩展到非确定性的、Agent 系统上 | 把经典威胁建模扩展到非确定性的 Agent 系统 | 原文 `nondeterministic, agentic` 是两个并列形容词共同修饰 `systems`；现译用顿号把「非确定性的」与名词短语「Agent 系统」并列，读来像两个并列项。`Agent 系统` 本身符合术语表第二节归一裁定，实义无误，仅记录 |
| cn:105 / EN e0029 | 轻微 | 翻译腔／用词 | Direct access to external systems and data creates the highest impact surface. | 对外部系统与数据的直接访问构成了影响最大的面。 | 对外部系统与数据的直接访问构成了影响面最大的一层。 | `surface` 在本章一律以「面」构词（风险面、攻击面、暴露面、经过认证的面）；「影响最大的面」把「面」单独作宾语，指代略悬空。实义无误，仅记录 |
| cn:277 / EN e0069 | 轻微 | 术语归一口径 | `> ### Reference Harness for Agentic Security Workflows` | `> ### 智能体式安全工作流的参考框架` | `> ### Agent 式安全工作流的参考框架` | 术语表第一节定 `agent` 普通名词统一 `Agent`、第二节定 `agentic systems`／`agent systems` 统一 `Agent 系统`；本章其余 `agentic`／`agent` 形容词性用法（e0079「Agent 失准」、e0080「Agent 对齐检查」、e0011「Agent 系统」）均作 `Agent`，「智能体式」是孤例意译，`OWASP Top 10 for Agentic Applications`（e0067）又保留英文。术语表未裁定 `Agentic` 单独作形容词的形态，故仅记录并列入未决项 |
| cn:338 / EN e0082 | 轻微 | 轻微增译 | Run the DeepTeam harness against your real system prompt to get a bypass baseline. | 针对你的真实系统提示词运行 DeepTeam 框架，得到一条绕过率基线。 | 针对你的真实系统提示词运行 DeepTeam 框架，得到一条绕过基线。 | 原文作 `a bypass baseline`，无 `rate`；「率」为呼应 e0103 `bypass-rate harness`→「绕过率框架」的语境化补足，属原文所无的轻微增字。实义无误，仅记录 |
| cn:399 / EN e0093 | 轻微 | 翻译腔 | It also adds a cost-aware semantic scoring and explicit observability for semantic usage. | 它还加入了具备成本意识的语义打分，以及对语义用量的显式可观测性。 | 它还加入了具备成本意识的语义打分，以及对语义用量的明确可观测性支持。 | `explicit observability` 为「明确的可观测性」，`显式可观测性` 是与 `explicit` 逐字对译的生硬搭配；同块「具备成本意识的语义打分」为通顺译法，语域不齐。实义无误，仅记录 |
| cn:764 / EN e0125 | 轻微 | 翻译腔／并列指代 | `**Example 12-9. Apply the scanner to user and tool-mediated content**` | `**示例 12-9 把扫描器应用于用户与工具中介的内容**` | `**示例 12-9 把扫描器应用于用户内容与工具中介内容**` | `tool-mediated` 逐字作「工具中介的」；现译「用户与工具中介的内容」把「用户」与「工具中介的」并列作定语，易读成「用户内容＋工具中介内容」以外的结构。e0124 正文已把 `user input`／`tool and assistant content` 译明，题注实义无误，仅记录 |

## 统计

阻断 0 / 重要 0 / 轻微 6 / 合计 6

本轮无阻断与重要项，故 `cn-book/ch12.md` 未作 Edit 修订（实修 0 处）；6 条轻微项按要求只记录、不批量改。锚点（含 7 处 `id=` 后缀）、`<!--idx:ID-->`、`<a id>`、代码块内容（含尾随空格）、图片路径、链接目标、标题层级、表格结构均未改动，未修改其他文件。

## 未决项

1. e0069 侧栏标题 `Agentic Security Workflows` 现译「智能体式安全工作流」。`docs/术语表.md` 只裁定了 `agentic systems`／`agent systems`→`Agent 系统` 与 `多智能体` 复合词保留，未裁定 `Agentic` 单独作形容词修饰其他名词时的形态（本章另一处 `OWASP Top 10 for Agentic Applications` 保留英文）。是否统一为「Agent 式」需术语表补裁，本轮不改。
2. `harness` 在本章均译「框架」（e0063/e0082 DeepTeam、e0103「绕过率框架」、e0070「参考框架」），`baseline` 在 e0082 作「绕过率基线」、e0066 作「基线」。术语表未裁定这两个词，`bypass baseline` 与 `bypass-rate harness` 的「率」字是否统一待定；本轮不改动。
