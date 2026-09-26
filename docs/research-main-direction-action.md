# 主猜想 B：下一步可验收的证明义务

更新：2026-09-26。证明对象是每个 $N\ge3$ 的 $\varphi(N)/2$ 个指定 Lobachevsky 值的有理线性无关性。完整依赖链及记号见[单篇主证明稿](MAIN_CONJECTURE_PROOF_WITH_GAP.md)；早期的 $N=12$ 行动计划保留在[历史快照](../history/docs/research-main-direction-action.md)。

## 正滤波整数路线

固定 $N$ 后，从报告已给的代数向量 $b_{N,d}$ 与严格误差包络构造满秩 $Q_d\in M_r(\mathbb Z)$。必须在**同一无限递增子列**证明

$$
\frac{C_{r-2}(Q_d)}{\Delta_{r-1}(Q_d)}
\max_i\bigl(|q_{i,d}\cdot c_{N,d}|+
\varepsilon_{N,d}\|q_{i,d}\|_1\bigr)\longrightarrow0.
$$

整数行平衡报告已将这一充分条件压到指定 Gram 第一最小值 $m_d\to\infty$。该极限与目标结论等价，因此下一条引理必须使用额外的特殊算术信息独立证明它，不能引用等价式、有限 LLL 搜索或每阶正规性。旧固定余量逐点取模证书对 $N\ge7$ 已有方法内禁阻。

## 全处与调节子替代路线

若选范数反证，对每个假定的固定非零整数关系方向 $q$，旧 Chebyshev 族沿无限好素数阶需证明 $p\log\rho-H_{\mathrm{fin}}(\beta_p)\to+\infty$；新 Legendre 族由于 $\sqrt p$ 误差因子，需证明

$$
p\log\rho-H_{\mathrm{fin}}(\beta_p)-\tfrac12\log p
\longrightarrow+\infty.
$$

[一般分母新稿](../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)已给每阶分母理想的 Smith 精确公式；[公因子续稿](../history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md)算出固定双重和的逐项约消仍有正线性缺口。下一条可验收引理须对实际**求和后**额外约消 $R_p$ 证明[单篇主证明式 (19)](MAIN_CONJECTURE_PROOF_WITH_GAP.md)的净余量趋于正无穷，或提出另一种真正击败全部有限处与实误差的机制。局部模平方公式和有限记录只用于精确诊断，不承担无限量词。

若选 holonomy 法，当前 Legendre 微分闭包及解析覆盖的标准分母成本 $\tau_{\mathrm{std}}\ge7/4$ 超过可用解析预算 $C_r\le\log4$；需证明更低的真实分母成本、构造另一算术基或更强解析映射，而不能只引用已消失的平方根分支。若选调节子法，仍须证明指定一个实周期关系使标准根单位首项在无限好素数上固定幂下降，再与模幂检测相接。

较早的特殊分母技术包仍单独归档在[历史区](../history/README.md)；它不决定一般 $N$ 的验收顺序。
## 2026-09-26 新核的可验收义务

[完整和 Rodrigues 构造](MAIN_CONJECTURE_PROOF_WITH_GAP.md)对一般偶分母给出同核次数 $8^{-d}$ 误差及全阶非零首项。若采用它的范数反证，必须在假定某固定非零整数关系后，独立证明主证明式 (26) 的**完整分母理想净量** $\mathcal N_m(q)\to0$ 沿同一无限子列成立。每阶 Smith 计算和有限数值表不能代替这个极限。旧 Legendre 族另须克服 $M=8$ 局部报告给出的公共因子必要成本；该特例成本不能移作新核的定理。

新[Rodrigues 两路线续稿](../history/submissions/2026-09-26/RODRIGUES_TWO_ROUTES_READABLE.md)没有改变式 (26) 的验收义务。若走 holonomy，须为 35 次代数母函数重建满足 CDT 所有条件的有理微分空间、分母矩阵和亚纯解析映射；旧二次覆盖预算不能沿用。若走 120 阶超几何变换，须从完整和或变换后的完整周期向量证明新的全阶整性或公共因子下界，并最终使真实分母理想净量趋零。单项 $V$ 分母指数、群倍率和有限数值检查均不足以验收。
