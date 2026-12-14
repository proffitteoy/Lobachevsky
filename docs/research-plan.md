# 研究与文档维护

从[问题与系数域](problem.md)出发，先读[主证明](../proof/MAIN.md)和[待核验事项](../proof/BLOCKER.md)。当前一般分母的论证使用圆分路径、带标记扩张和固定直线判据。旧 Rodrigues 构造依靠分母理想与整数范数，两条论证的前提分开记录。

| 内容 | 维护位置 |
|---|---|
| 定义、出处与猜想 A/B 的关系 | [问题说明](problem.md) · [基本恒等式](../notes/identities.md) |
| 主线数学推导与引用位置 | [主稿 §§1–6、8](../proof/MAIN.md) · [文献核读记录](../literature/README.md#cyclotomic-fixed-line) · [BibTeX](../literature/references.bib) |
| 未核验前提及接受依据 | [待核验事项](../proof/BLOCKER.md) |
| 短状态、依赖顺序、审读方法 | [状态](../research/status.md) · [地图](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md) · [审读顺序](research-main-direction-action.md) |
| Lean 声明、输入与复核方法 | [形式化工程](../formalization/README.md) · [检查入口](../formalization/Checks.lean) |
| 十二分角与加强推论 | [十二分角](N12_CURRENT_STATE.md) · [对称幂](../research/symmetric-powers.md) |
| 旧证明、脚本、原始材料 | [分类归档](../archive/README.md) · [复算索引](../experiments/README.md) · [阶段记录](../history/README.md) |

改动主稿时保留式号和已被引用的锚点。改变某个数学前提时，同步核对相应的 Lean 声明、复核说明和当前状态。独立审读应明确版本、定理位置和实际核验范围。归档稿中的时间和“当前”均以原稿日期为准。

有来源清单、固定路径或哈希约束的材料保留原址。移动独立稿件或代码后，检查相对链接、命令示例、输入路径和结果指纹。旧状态快照停止追加。
