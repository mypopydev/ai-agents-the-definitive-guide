# 第二轮 · 推荐序 逐块双语精读

## 覆盖范围

清单 `order 5`（推荐序），目标文件 `cn-book/front/foreword.md`，英文底稿 `review/en/foreword01.en.md`。先读 `docs/术语表.md`，按 `<!--eNNNN-->` 切块，两边同编号一一对应，共 15 块：`e0001`–`e0015`，逐块回英文底稿核实，覆盖 15/15 块，不复用此前校审结论。

检查维度：实义漏译/增译；数字、否定、条件、因果；术语表符合度（含第三节「有意保留」勿回改）；人名/机构名/课程名；列表项逐条译出；图注表题编号；提示框；全角标点与中英混排空格；翻译腔与指代；署名块格式。本篇无图注、表题、提示框与代码块；文末 `<!-- 译者注：… -->` 所记 "text here"、"close-looped" 两处原书疑误照译、未回改。

逐块判定：
- `e0001`：`<a id>` 三个锚点与 `#` 标题层级原样保留，`# Foreword` → `# 推荐序`。无问题。
- `e0002`：`course material`→教材、`incredibly gratifying ... finally out in the world`→令人欣慰之至／终于问世；人名 `Nicole`、机构名 `University of Oxford`、课程名 `Agentic AI workflows` 逐一核对。一处中文括注轻微项见下表，其余无问题。
- `e0003`：`in many ways`、`not only ... but ...`、`just the latest profound abstraction` 均译出，否定结构与指代无误。无问题。
- `e0004`：并列六项 `goal-driven behavior, reasoning, memory, evaluation, governance, and context` 逐项译出，`evaluation`→评估、`context`→上下文（技术语境）符合第一节；`beyond raw foundation models`、`production-grade systems`、`officially` 均译出。无问题。
- `e0005`：`This is why` 因果与引出列表的冒号均落实。无问题。
- `e0006`：六项列表逐条译出，无漏项；`agent`→Agent、`多智能体协作` 复合词保留中文；`dozens of`→数十次、`rather than`→而非、`Day-two operations` 四动词 `monitor, debug, govern, and continuously improve` 齐全；`text here` 按译者注照译。无问题。
- `e0007`：`equal partners`、`post-deployment phase`、四项 `how` 从句、`especially urgent today for the enterprise` 齐全。无问题。
- `e0008`：`Because` 因果、`not just ... but ...`、`continuously and in real time`、`sheer scale and proliferation`、「nonengineer-led」→「非工程师主导」均译出。无问题。
- `e0009`：`To survive this sprawl` 条件、`no longer` 否定、`typically via a governance layer that sits above ...`、`close-looped` 按译者注照译「闭环的系统」。无问题。
- `e0010`：三项列表逐条译出；`Telemetry`→遥测、`Evaluations`→评估符合第一节，`feedback loops`、`classic control theory`、`telemetry data` 齐全。无问题。
- `e0011`：`Because` 因果标记漏译，见下表重要项；`However`、`timeless`、`the map you need to navigate this next frontier` 均译出。
- `e0012`–`e0015`：署名块四行与英文一一对应，无合并、无增删行；`Ajit Jaokar`、`University of Oxford` 保留英文，`Course director`→课程主任、`Artificial Intelligence – AI Engineering`→人工智能——AI 工程（en dash 转中文破折号）。无问题。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:39 / EN e0011 | 重要 | 因果漏译 | `Because this landscape moves incredibly fast, tools will inevitably change.` | `这一领域演进极快，工具必然会变。`（修订前） | 改为 `由于这一领域演进极快，工具必然会变。`（本轮已用 Edit 实修） | 底稿 `Because` 明确标记因果，现译作两个并列分句，把因果关系弱化为意合，属「数字、否定、条件、因果」维度的逻辑连接词漏译。本篇 `e0005` 的 `This is why` 译「正因如此」、`e0008` 的 `Because` 译「由于」，均保留因果标记，此处处理不一致；`inevitably`→必然、`However`→然而 未受影响，故仅补因果连词，不改动其余散文 |
| cn:5 / EN e0002 | 轻微 | 增译/译名体例不一致 | `in our University of Oxford Agentic AI workflows course` | `我们在 University of Oxford（牛津大学）的「智能体 AI（agentic AI）工作流」课程中把这本书用作教材` | 仅记录，不修改；若后续体例要求统一，可去「（牛津大学）」与「（agentic AI）」两处回注 | 底稿机构名与课程修饰语均无中文括注；`e0015` 的 `University of Oxford` 保留英文不括注，同一机构在本篇有两种处理，且 `e0006` 的 `Day-two operations` 亦回注原文。括注不增减实义、不影响理解，属译名润色层面，按「轻微项只记录不批量改」维持现状；第三节「有意保留」各项及译者注两处疑误未回改 |

## 统计

阻断 0 / 重要 1 / 轻微 1 / 合计 2

阻断与重要项共 1 项，已用 `Edit` 直接修订 `cn-book/front/foreword.md` 中文散文 1 处（实修 1 处）；轻微项按要求仅记录、不批量改。锚点、`<!--idx:ID-->`、`<a id>`、代码块、图片路径、链接目标、标题层级、表格结构与既有译者注均未改动，未修改其他文件。

## 未决项

`e0002` 两处括注是否统一为无括注、与 `e0015` 机构名处理一致，属译名体例层面定夺，本轮维持现状；其余无未决项。
