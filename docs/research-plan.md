# 如何维护这份证明

[主稿](../proof/MAIN.md)是唯一连续的数学正文。读者从十二分角入手，沿同一个 $q$ 阅读 §§1–6。必要的假设和未证的不等式留在正文，长计算就地展开。新推导写入使用它的那一节。首页和各索引只负责定位。

| 内容 | 维护位置 |
|---|---|
| 原始命题、定义与 A/B 的等价 | [问题说明](problem.md) · [基本恒等式](../notes/identities.md) |
| 数学证明、读者算例与出处 | [主稿](../proof/MAIN.md) · [文献核读记录](../literature/README.md#cyclotomic-fixed-line) · [BibTeX](../literature/references.bib) |
| 尚待证明或独立核验的前提 | [待核验事项](../proof/BLOCKER.md) |
| 当前结论与审读顺序 | [简短状态](../research/status.md) · [审读顺序](research-main-direction-action.md) |
| 机器证明及显式前提 | [主稿与 Lean 对照](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md) · [检查入口](../formalization/Checks.lean) · [十二分角](N12_CURRENT_STATE.md) |
| 补充结果、旧证明及原始材料 | [分类归档](../archive/README.md) · [复算索引](../experiments/README.md) · [阶段记录](../history/README.md) |

改动主稿时保留式号和已被引用的锚点。改变某个数学前提时，同步核对相应的 Lean 声明、复核说明和当前状态。独立审读应明确版本、定理位置和实际核验范围。归档稿中的时间和“当前”均以原稿日期为准。

固定路径参与复算或哈希清单的实验包和历史提交保留原址。移动独立原件时保留原字节及指纹，更新相对链接和复算命令。旧稿中带日期的结论保留原来含义。
