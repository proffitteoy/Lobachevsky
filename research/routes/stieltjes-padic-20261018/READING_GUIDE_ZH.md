# 线路⑩ Stieltjes 正性与 p 进检测

整理：2026-10-20。**一般 Milnor 猜想 B 仍未证明。** 本页按数学对象维护当前停点；完整推导、旧版本与验证归属分别保留。入库和有限复算不替代全阶数学审定。

从 [当前完整正文](reading/README_ZH.md) 开始阅读；[本批接入与验证边界](../../../history/docs/ten-route-intake-2026-10-20.md) 说明原件、已拉取 PR 和恢复方法。

## 当前结果与适用边界

正文给有理分布修正的闭包分类与完备正性证书：正值当且仅当存在可枚举的有限非负 Stieltjes 分子证书。对 $Q$ 和 $-Q$ 的并行搜索至少一个终止等价于 $L(Q)\ne0$；没有证明全部非零 primitive 输入终止。N12 的明确五节点证书只给比值严格大于 $12/5$，不证明比值无理。

完整局部调节子在列明的二次幂及若干素数幂圆分塔上有 $\mathbb Q$ 单射；三次幂族有 $25^{-1}D_5:L_N\otimes\mathbb Z_5\simeq S^-$ 与三阶分母检测。$N=37,p=5$ 的首层秩为 17、维数为 18，但最小奇有理简单块为二维，故该首层退化不阻止完整有理单射。局部结论尚未从指定复周期关系获得所需整性传播。

精确有理前缀乘积有真实分子／分母二次高度下界，原固定乘法外推族不能渐近闭合；Borel、Stokes 与 median 公式也不自动给标准截面有限处整性。

## 尚未完成的命题

三次幂族尚缺 $D_\infty(\beta)=0\Rightarrow[h^3]H_\beta\in S$；一般情形仍缺正性搜索的全方向终止或合法跨实现整性桥梁。

## 完整正文与发展关系

| 文档 | 完整阅读 | 原件 |
|---|---|---|
| README_ZH.md | [全文](reading/README_ZH.md) | [原始字节](README_ZH.md) |
| route10_distribution_positive_certificates.md | [全文](reading/route10_distribution_positive_certificates.md) | [原始字节](route10_distribution_positive_certificates.md) |
| route10_finite_lift_audit.md | [全文](reading/route10_finite_lift_audit.md) | [原始字节](route10_finite_lift_audit.md) |
| route10_n37_independent_audit.md | [全文](reading/route10_n37_independent_audit.md) | [原始字节](route10_n37_independent_audit.md) |
| route10_padic_notes.md | [全文](reading/route10_padic_notes.md) | [原始字节](route10_padic_notes.md) |
| route10_rational_padic_separation.md | [全文](reading/route10_rational_padic_separation.md) | [原始字节](route10_rational_padic_separation.md) |
| route10_rational_product_bridge.md | [全文](reading/route10_rational_product_bridge.md) | [原始字节](route10_rational_product_bridge.md) |
| route10_resurgent_bridge.md | [全文](reading/route10_resurgent_bridge.md) | [原始字节](route10_resurgent_bridge.md) |
| route10_stieltjes_notes.md | [全文](reading/route10_stieltjes_notes.md) | [原始字节](route10_stieltjes_notes.md) |

<a id="missing-attachments"></a>

## 证据可用性

必要证明、冻结代码、结果和来源清单均已保存或按相同 SHA 复用；原有“通过／独立复核”陈述保留原归属。除下列本次范围外，其余科学程序未重跑。

本路线本次执行字节、来源映射、Markdown 与无 ZIP 恢复检查；未复跑原科学生成器、扫描、区间运输或全部验收器。

[统一来源及恢复收据](../../../history/docs/ten-route-intake-2026-10-20.json) 定位全部程序、最终结果、历史快照和重复来源；[只读校验／恢复工具](../../../history/docs/verify_ten_route_intake_20261020.py) 不执行任何研究附件。
