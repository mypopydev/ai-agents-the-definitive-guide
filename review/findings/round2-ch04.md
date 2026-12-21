# 第二轮 · 第 4 章 逐块双语精读

## 覆盖范围

按 `<!--eNNNN-->` 切块，英文底稿 `review/en/ch04.en.md` 与中文译文 `cn-book/ch04.md` 同编号一一对应，逐块回英文底稿核实，覆盖 e0001–e0145 共 145 块（两边块锚点集合完全一致：各 145 个，编号序列 md5 相同）。

清点核对：10 个代码块（e0021、e0054、e0074、e0078、e0085、e0099、e0102、e0105、e0108、e0110；另 e0017 为行内公式）、6 张图（e0015、e0041、e0046、e0052、e0062、e0095）、5 张表（e0010、e0023、e0032、e0044、e0093）、7 个示例题（e0073、e0077、e0084、e0098、e0101、e0104、e0107）、2 处提示框/侧栏（e0028–e0030 NOTE、e0087–e0089 WARNING）、脚注 e0139–e0145、文件末译者注。表格逐格、图注、示例编号说明（e0075、e0079、e0086）、交叉引用编号与锚点均已逐项比对。

重点数值复核全部无误：28 ÷ 4 = 7 与 ~7× 缩减（e0023）、4,096 个 token（e0044 序列长度栏、e0045）、32K → 128K 四倍（e0055）、2K → 32K（e0049）、8 位/4 位精度（e0129）、四倍内存开销（e0120）、150/600/0.3/3 美元每百万 token 与 200B（e0115）、0.956（e0111）、24 个 token（e0086）、1,024/8,192 与 1,024 → 4,096（e0044）、28 与 4 头（e0021–e0023）。术语表符合度（Agent 系统、提示词、图/表/示例 N-M、延迟、遥测/追踪/跟踪、交接、编排/协调、评估、检查点、工具调用、RAG 首现全称、ReAct/LoRA/GQA/MoE/RoPE/FlashAttention/PEFT 等）与全角标点、中英混排空格均未发现违例。

## 逐条意见

| 位置 | 严重度 | 类型 | 英文原文 | 现译 | 建议改法 | 依据 |
|---|---|---|---|---|---|---|
| cn:88 / EN e0023 | 轻微 | 倍数表达／翻译腔 | Each KV pair serves 7 query heads. ~7× reduction in KV cache memory and bandwidth during decoding. | 解码期间 KV 缓存内存与带宽约降低 7 倍。 | 解码期间 KV 缓存内存与带宽约缩减到原来的 1/7（约 7 倍降幅）。 | `~7× reduction` 指缩为约 1/7；中文「降低 7 倍」字面不合数量逻辑、易被读成减少 7 倍，属直译腔。数值 7 本身正确，且 e0022「28 个查询头仅共享 4 个键值头」与本格 28 ÷ 4 = 7 一致，不构成数值错误。 |
| cn:582 / EN e0112 | 轻微 | 实义弱化 | a single, deliberate analyst that reasons carefully over evidence, cross-checked by a modern encoder model, while everyone else remains fast and cheap | 一个审慎的分析师，仔细地基于证据推理，并由一个现代编码器模型交叉核验，而其余所有角色都保持快速而廉价。 | 仅此一位审慎的分析师，仔细地基于证据推理…… | `single` 强调全套配置中只有这一角色承担审慎推理，与 `while everyone else remains fast and cheap` 形成「一慢多快」的对照；现译以「一个」带过，弱化该对照，但未丢失实义。 |
| cn:582 / EN e0112 | 轻微 | 因果／逻辑重心 | This is an example of how to design self-auditing systems, by checking for relevance and potential hallucination in addition to prompting the model to provide the links to its resources. | 这是如何设计自审计系统的一个例子：除了要求模型给出其资源链接之外，还检查相关性与潜在的幻觉。 | 这是如何设计自审计系统的一个例子：通过检查相关性与潜在幻觉，并辅以要求模型给出资源链接。 | 英文以 `by checking for relevance and potential hallucination` 为主干、`in addition to prompting...` 为附加手段；现译「除了 B 之外，还 A」把主次倒置。两项信息均在，属重心偏移而非漏译。 |
| cn:63 / EN e0018 | 轻微 | 语气／条件 | This means every time the model generates a new token, it would have to recompute all previous attention states, because the model can attend only to tokens ≤t at step t. | 这意味着每当模型生成一个新 token，它都必须重新计算此前所有的注意力状态，因为在第 t 步模型只能关注 ≤t 的 token。 | 这意味着每当模型生成一个新 token，它就不得不重新计算此前所有的注意力状态…… | `would have to` 为假设语气，且此句是为引出 KV 缓存而设的反事实前提（紧接 `However... they can safely be reused`）；「都必须」稍绝对化，弱化「若不复用则不得不重算」的条件关系。 |
| cn:237 / EN e0059 | 轻微 | 翻译腔 | Now let's look at one architecture that changes how you can think about scale. | 现在让我们看看一种会改变你思考规模方式的架构。 | 现在让我们看看一种会改变你对规模的理解方式的架构。 | 直译 `how you can think about scale` 造成「思考规模方式」的生硬搭配；语义无误，仅行文不顺。 |
| cn:638 / EN e0124 | 轻微 | 翻译腔／搭配 | Low-Rank Adaptation (LoRA)7 and adapter modules are among the most popular methods to make fine-tuning more efficient. | 「低秩适配」（LoRA）7 与 adapter 模块是让微调更高效的最流行方法之列。 | 「低秩适配」（LoRA）7 与 adapter 模块是让微调更高效的最常用方法之一。 | `are among the most popular methods` 意为「属于最流行的方法之列」，现译「是……之列」缺少相应谓语搭配，句子不完整。脚注标记 7 照译保留正确。 |

## 统计

阻断 0 / 重要 0 / 轻微 6 / 合计 6

本轮无阻断与重要项，故未对 `cn-book/ch04.md` 作任何修订（实修 0 处）；既有译者注、锚点、`<!--idx:ID-->`、代码块、图片路径、链接目标、标题层级与表格结构均保持原样。轻微项按规程只记录，不做批量替换。

## 未决项

无实义未决项。上述 6 条轻微项均为表达/重心层面的润色建议，按本轮规程不改动正文；若后续启动统一润色轮次，可一并处理。e0115 与 e0139–e0145 中的弯引号 `“”`、以及 `ch03.md#chapter_3`／`ch05.md#chapter_5` 形式的章间链接，经查为全书通例（各章与前言均如此），不列为待修项。
