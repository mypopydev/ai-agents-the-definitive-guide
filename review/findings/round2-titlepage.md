# 第二轮 · 扉页 逐块双语精读

## 覆盖范围

清单 `order 3`（`section: front`，`spine_idref: titlepage-id178`，`source_path: OEBPS/titlepage01.html`，`source_anchor: id178`，`disposition: translate`），目标文件 `cn-book/front/titlepage.md`，英文底稿 `review/en/titlepage01.en.md`。

按 `<!--eNNNN-->` 切块，两边同编号一一对应，共 3 块：`e0001`–`e0003`，逐块回英文底稿核实，覆盖 3/3 块，不复用此前校审结论。

检查维度：实义漏译/增译；书名、作者名、出版社名与作序者名是否按约定保留英文；数字与日期；全角标点与中英混排空格；有无擅自补写出版信息。另比对标题层级与 `<a id>` 锚点是否原样保留（不作修订对象）。

逐块判定：
- `e0001`：书名 `# AI Agents: The Definitive Guide` 中英逐字相同，按约定保留英文；`<a id="book-content"></a><a id="id178"></a><a id="sbo-rt-content"></a>` 三个锚点与 `#` 标题层级原样保留。无问题。
- `e0002`：`Design, Deployment, and Evaluation for Production` →「面向生产环境的设计、部署与评估」。Design/Deployment/Evaluation 三者齐全，`Evaluation` 用定译「评估」（术语表第一节），`for Production` 前置作定语「面向生产环境」属中文自然语序，未增删实义；并列用全角顿号，块内无中英混排；无数字日期。无问题。
- `e0003`：`Nicole Koenigstein Foreword by Ajit Jaokar` →「Nicole Koenigstein　Ajit Jaokar 作序」。作者名 `Nicole Koenigstein` 与作序者名 `Ajit Jaokar` 均保留英文；`Foreword by` 译「作序」并后置，施动关系由语序体现，实义无漏译；「Ajit Jaokar」与「作序」之间为半角空格，符合中英混排约定；未补写出版社、出版年、ISBN 等出版信息。仅一处空格体例观察，见下表轻微项。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:8 / EN e0003 | 轻微 | 全角标点与空格体例 | `Nicole Koenigstein Foreword by Ajit Jaokar` | `Nicole Koenigstein　Ajit Jaokar 作序`（两名字间为 U+3000 全角空格） | 仅记录，不修改；倾向维持现状。若体例要求严格统一，可改为半角空格 `Nicole Koenigstein Ajit Jaokar 作序` | 术语表第四节「中英混排时中文与英文/数字之间加一个空格」指半角空格；此处 U+3000 用于分隔两个英文专名，替代底稿 `Foreword by` 的视觉分隔，非中英混排边界，不构成实义漏译/增译。`cn-book/front/` 内全角空格仅此 1 处（孤例），但换成半角会削弱两名之间的区分、易误读为一人姓名，故不作修订，列为体例待定 |

## 统计

阻断 0 / 重要 0 / 轻微 1 / 合计 1

无阻断与重要项，故未对 `cn-book/front/titlepage.md` 作任何修订（实修 0 处）；轻微项按要求仅记录、不批量改。

## 未决项

`e0003` 两个英文专名之间 U+3000 全角空格是否需按半角空格口径统一，属体例层面定夺，本轮维持现状；其余无未决项。
