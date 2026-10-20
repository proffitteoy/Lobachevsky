# 线路⑦ 共同源：一重 LCM 的实际 moving Hankel

整理：2026-10-20。**一般 Milnor 猜想 B 仍未证明。** 本页按数学对象维护当前停点；完整推导、旧版本与验证归属分别保留。入库和有限复算不替代全阶数学审定。

从 [当前完整正文](reading/ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md) 开始阅读；[本批接入与验证边界](../../../history/docs/ten-route-intake-2026-10-20.md) 说明原件、已拉取 PR 和恢复方法。

## 当前结果与适用边界

最新总稿替代旧 `REPORT_ZH.md` 的停点。一般原关系方向给出同周期 $J=H_{3d_0}-3H_{d_0}$ 与真实完整 trace 零。移动 Padé 逆周期的极点按全部局部分支成包相消，原点 jets 保持，移动权重费用为 $o(s^2)$，并未声称有理函数在围道内部处处全纯。

实际系数 $k=(1-16x)\theta(J/F)$ 只有一重 LCM。令首活跃指标对应 $t=m_*d_0$、$s_p=tp+1$，则 $\Delta_p=\det(k_{i+j})_{0\le i,j<s_p}\ne0$，好素数各分支满足 $v_{\mathfrak p}(\Delta_p)=-s_p$。行清分母满足 $\log D_s=3s^2/(2t)+o(s^2)$。这些输入作用于同一个具体首 Hankel。

trace 零与统一绝对值围道界本身不能给容量小于一；正文提供整数 Taylor 对照。须取得实际 $J$ 专属的有符号衰减或有证明的真实约消。

## 尚未完成的命题

未证：在同一无限好素数子列上，$\sum_\sigma\log|\sigma\Delta_p|\le-(3[K:\mathbb Q]/(2t)+\varepsilon)s_p^2$。

## 完整正文与发展关系

| 文档 | 完整阅读 | 原件 |
|---|---|---|
| CONTINUATION_ADELIC_ACCELERATION_ZH.md | [全文](reading/CONTINUATION_ADELIC_ACCELERATION_ZH.md) | [原始字节](CONTINUATION_ADELIC_ACCELERATION_ZH.md) |
| CONTINUATION_MULTICUSP_GEOMETRY_ZH.md | [全文](reading/CONTINUATION_MULTICUSP_GEOMETRY_ZH.md) | [原始字节](CONTINUATION_MULTICUSP_GEOMETRY_ZH.md) |
| CONTINUATION_STATUS_ZH.md | [全文](reading/CONTINUATION_STATUS_ZH.md) | [原始字节](CONTINUATION_STATUS_ZH.md) |
| CONTINUATION_WRONSKIAN_RANK_ZH.md | [全文](reading/CONTINUATION_WRONSKIAN_RANK_ZH.md) | [原始字节](CONTINUATION_WRONSKIAN_RANK_ZH.md) |
| FINITE_CUSP_COMPLETION_ZH.md | [全文](reading/FINITE_CUSP_COMPLETION_ZH.md) | [原始字节](FINITE_CUSP_COMPLETION_ZH.md) |
| GENERAL_N_SOURCE_ZH.md | [全文](reading/GENERAL_N_SOURCE_ZH.md) | [原始字节](GENERAL_N_SOURCE_ZH.md) |
| GLOBAL_DISK_AND_WRONSKIAN_ZH.md | [全文](GLOBAL_DISK_AND_WRONSKIAN_ZH.md) | [原始字节](GLOBAL_DISK_AND_WRONSKIAN_ZH.md) |
| README.md | [全文](reading/README.md) | [原始字节](README.md) |
| REPORT_ZH.md | [全文](reading/REPORT_ZH.md) | [原始字节](REPORT_ZH.md) |
| ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md | [全文](reading/ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md) | [原始字节](ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md) |

<a id="missing-attachments"></a>

## 证据可用性

必要证明、冻结代码、结果和来源清单均已保存或按相同 SHA 复用；原有“通过／独立复核”陈述保留原归属。除下列本次范围外，其余科学程序未重跑。

本路线本次执行字节、来源映射、Markdown 与无 ZIP 恢复检查；未复跑原科学生成器、扫描、区间运输或全部验收器。

[统一来源及恢复收据](../../../history/docs/ten-route-intake-2026-10-20.json) 定位全部程序、最终结果、历史快照和重复来源；[只读校验／恢复工具](../../../history/docs/verify_ten_route_intake_20261020.py) 不执行任何研究附件。
