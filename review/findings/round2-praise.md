# 第二轮 · 荐语 逐块双语精读

## 覆盖范围

清单 `order 2`（`section: front`，`spine_idref: dedication-id177`，`source_path: OEBPS/dedication01.html`，`source_anchor: id177`，`disposition: translate`；清单 note：XHTML 文件名为 dedication，实际内容为荐语），目标文件 `cn-book/front/praise.md`，英文底稿 `review/en/dedication01.en.md`。

按 `<!--eNNNN-->` 切块，两边同编号一一对应，共 10 块：`e0001`–`e0010`，逐块回英文底稿核实，覆盖 10/10 块，不复用此前任何校审结论。

检查维度：实义漏译/增译；数字、单位、否定、条件、因果；术语表符合度（含第三节「有意保留」的成对译法勿回改）；人名/机构/书名/专名与缩写；交叉引用编号；图注表题示例题文字；提示框与侧栏；全角标点与中英混排空格；翻译腔与指代。另核对 `<!--eNNNN-->` 锚点、`<a id>`、`<!--idx:ID-->`、标题层级、表格结构、链接目标、图片路径、代码块与译者注是否原样保留（只作核对，不作修订对象）。

机械核查：两文件 `<!--eNNNN-->` 各 10 个且编号与顺序完全一致；中文散文无半角标点（书名号内 `AI Agents: The Definitive Guide` 的半角冒号属英文书名逐字保留）、无 U+3000 全角空格；全角括号、引号、书名号配对齐全；未发现中文字符与英文字母/数字直接相邻（中英混排空格齐全）。本节不含数字、单位、交叉引用编号、图注表题示例题文字、提示框与侧栏、代码块、图片路径、链接目标、`<!--idx:ID-->` 与译者注，相应维度无待修对象；三处 `<a id>` 与 `#` 标题层级原样保留。

逐块判定：

- `e0001`：`# Praise for *AI Agents: The Definitive Guide*` → `# 《AI Agents: The Definitive Guide》赞誉`。斜体书名改书名号并逐字保留英文，`Praise for` 后置为「赞誉」属中文自然语序；`<a id="book-content"></a><a id="id177"></a><a id="sbo-rt-content"></a>` 三个锚点未被改动。无问题。
- `e0002`：`brilliantly`/`fragmented`/`exhaustive`/`production-ready agents` 依次作「出色地」「零散的」「详尽的」「生产就绪的 Agent」，无漏译；`Chapters on cost optimization and threat modeling deliver the definitive manual for enterprise developers building secure agents at scale` → 「关于成本优化与威胁建模的章节，为大规模构建安全 Agent 的企业开发者奉上了权威手册」，`at scale` →「大规模」、`secure` →「安全」、`definitive manual` →「权威手册」均落实；署名 `former engineer at Google and SambaNova Systems` →「曾任 Google 和 SambaNova Systems 工程师」，人名与两机构名保留英文、混排空格齐全。本块无否定、条件、数字。无问题。
- `e0003`：`an excellent, comprehensive guide for anyone wishing to deploy AI agents` →「一本出色而全面的指南，适合任何希望部署 AI Agent 的人」；`while also` 作「既…又…」，`open source frameworks, tools, and real example code you can actually use` 三项齐全（含 `you can actually use` →「真正能上手使用的」）；`*AI Agents*` →《AI Agents》、`author of *PyTorch Pocket Reference*` →「《PyTorch Pocket Reference》作者」。无硬错，一处翻译腔观察见下表轻微项。
- `e0004`：`away from the hype` →「抛开炒作」前置未漏；`engineered systems` →「工程化系统」；`architecture, orchestration, and evaluation` →「架构、编排和评估」，`orchestration` →「编排」、`evaluation` →「评估」均合术语表第一节；第三节「编排↔orchestration／协调↔coordination」属有意保留的成对译法，勿回改；`making it especially valuable for practitioners moving agent prototypes into real-world systems` 的因果与受益对象完整。无问题。
- `e0005`：`not just building demos, but actually operating them reliably in production` 的否定对照「不只是…而是…」完整，`them` 指代 agents →「让 Agent」正确，`in production` →「在生产环境中」，条件/因果无偏差；`needs more attention` 比较级 →「更需要关注」；`Cloud DevSecOps engineer and AI engineer` →「云 DevSecOps 工程师兼 AI 工程师」。无问题。
- `e0006`：`Love the book's focus on what becomes critical once agents move into real products` →「很喜欢本书聚焦于「当 Agent 进入真实产品后，什么才变得至关重要」」，`once` 的条件 →「…后」落实；`That's the gap most agent content refuses to cross` →「这正是大多数 Agent 内容拒绝跨越的鸿沟」，`That's` 回指前句作「这正是」正确，「」与全角标点合体例；`ML engineer with a plot twist` →「ML 工程师，自带剧情反转」，戏谑自称如实译出，无漏译。无问题。
- `e0007`：`The deployment and evaluation side is where things start getting real very quickly` →「一触及部署和评估，事情很快就变得实实在在」；`is one thing` … `is a completely different challenge` →「是一回事；…就完全是另一项挑战了」，对照语气完整；`users, edge cases, fallback logic, and long-running workflows all interact together` 四项齐全且 `all … together` →「全部交织在一起」；`Keeping it reliable` 的 `it` 指代 agent demo →「还能保持可靠」；人名 `Matúš Paško` 变音符保留，`AI consultant and solution architect designing enterprise AI solutions` →「AI 顾问兼解决方案架构师，负责设计企业级 AI 解决方案」全译。无问题。
- `e0008`：`Not just demos...real products` →「不只是演示……而是真实产品」，底稿半角 `...` 改全角 `……` 合体例，「而是」为中文对照所需；`the exact mindset shift the industry desperately needs right now` →「正是整个行业当下迫切需要的那种思维转变」；署名串中 `RAG systems` →「检索增强生成（RAG）系统」、`LLMs` →「大语言模型（LLM）」，合术语表第一节 `RAG`/`LLM` 首现「中文名在前、缩写括注」；`multi-agent AI` →「多智能体 AI」属复合词保留中文（第一节），不作 `多 Agent` 回改；人名 `Ali Karimian` 保留。一处增译/断句观察见下表轻微项。
- `e0009`：`I've been enjoying this book` →「我一直在愉快地读这本书」；`an excellent follow-on to books such as X and Y` →「…等书之后极出色的进阶读物」，`such as` →「等」；两个书名用《》且逐字保留；`securing agentic AI, Zenity, and founder, Resilient Cyber` →「于 Zenity 从事 agentic AI 安全工作，Resilient Cyber 创始人」，机构名 `Zenity`/`Resilient Cyber` 与 `agentic AI` 按原文形态保留（术语表未裁定 `agentic AI` 译名，不构成漂移）。无问题。
- `e0010`：`*AI Agents: The Definitive Guide* is the best book on the subject` →「《AI Agents: The Definitive Guide》是这个主题上最好的一本书」；`And Nicole's live course is an excellent follow-up` →「而 Nicole 的直播课程则是极佳的后续延伸」，`And` →「而」、`excellent` →「极佳的」；`cofounder and technical solutions architect` →「联合创始人兼技术解决方案架构师」。一处词义观察见下表轻微项。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:8 / EN e0003 | 轻微 | 翻译腔与词义偏移 | `Nicole does a fantastic job explaining high-level concepts` | `Nicole 既把高层概念讲得极为透彻` | 仅记录，不修改；若后续有润色轮次可考虑「Nicole 既把高层概念讲得极为精彩」 | `fantastic job` 强调「做得极出色」，现译「极为透彻」偏向「条理清楚、讲得深入」；`high-level concepts` 指概念的抽象层次，「高层概念」为可接受的直译但略带翻译腔（「高层」易读作组织层级）。两处均未改变实义、不影响理解，不属硬错，轻微项不批量改 |
| cn:23 / EN e0008 | 轻微 | 增译、指代与断句 | `Ali Karimian, clinical AI engineer, medical AI and clinical decision support systems, RAG systems, LLMs, and multi-agent AI architect` | `Ali Karimian，临床 AI 工程师，医学 AI 与临床决策支持系统、检索增强生成（RAG）系统、大语言模型（LLM）；同时也是多智能体 AI 架构师` | 仅记录，不修改；若求逐字对应可考虑「……及多智能体 AI 架构师」 | 英文署名串以逗号并列若干头衔/领域，末项仅 `and` 相接，无 `also`/`at the same time`；「同时也是」与分号「；」为明晰中文层次而增。底稿头衔串本身松散（末项 `architect` 是否统摄全串有歧义），现译把 `multi-agent AI architect` 解作独立头衔属合理断句，实义无漏译 |
| cn:29 / EN e0010 | 轻微 | 专名与词义 | `And Nicole's live course is an excellent follow-up.` | `而 Nicole 的直播课程则是极佳的后续延伸` | 仅记录，倾向维持现状 | `live course` 只表明实时/现场授课，英文无 `livestream`/`online` 限定；「直播课程」把范围收窄为网络直播。鉴于底稿不足以判定授课形式，且该译法符合线上直播课的常见情形，不作修订，列为轻微观察 |

## 统计

阻断 0 / 重要 0 / 轻微 3 / 合计 3

无阻断与重要项，故未对 `cn-book/front/praise.md` 作任何修订（实修 0 处）；轻微项按要求仅记录、不批量改。全部 10 块均已回英文底稿核实，锚点、`<a id>`、标题层级、书名号与全角标点、中英混排空格均未改动。

## 未决项

`e0008` 署名串末项 `and multi-agent AI architect` 中 `architect` 是仅统摄 `multi-agent AI` 还是统摄前面的 `medical AI and clinical decision support systems, RAG systems, LLMs` 一串，英文底稿本身松散、两解皆通；现译取前解（独立头衔），本轮维持现状，待体例/署名统一轮次定夺。`e0010` 的 `live course` 是否特指网络直播，底稿无更多信息可判，同上维持现状。其余无未决项。
