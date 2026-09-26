# 当前研究状态：一般分母的主猜想

更新：2026-09-26。**Milnor 猜想 B 对所有 $N$ 的断言尚未证明。** 主阅读入口是[一般 $N$ 的连续证明稿（保留缺口）](MAIN_CONJECTURE_PROOF_WITH_GAP.md)。它按逻辑顺序接起有理约化、正滤波和有符号辅助系统、严格代数逼近、整数满维判据和条件性收尾。[一般路线状态](GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)保存各阶段细节；$N=12$ 是[另一个专题](N12_PROOF_WITH_GAP.md)。

对每个固定 $N$，已有 Chebyshev、Legendre 两族正滤波，以及有符号的完整和 Rodrigues 族；三族均给出每阶正规的代数逼近。整数行平衡把足以完成证明的误差与子式成本压到指定 Gram 第一最小值 $m_d$。最后仍须**独立**证明 $m_d\to\infty$，或直接构造同一无限子列上判据量趋零的满秩整数矩阵。$m_d$ 逃逸本身与目标有理线性无关等价，所以不能把这个等价式写成证明。

可替代的收尾是反设某个实关系后，证明全处分母理想的净预算：旧 Chebyshev 族需 $p\log\rho-H_{\mathrm{fin}}(\beta_p)\to+\infty$；新 Legendre 族还须减去 $\frac12\log p$。新报告已给任意次数数域的每阶 Smith 精确公式，并算出逐项公因子的全阶斜率；真正需要的求和后额外约消增长尚未证明。调节子路线也尚缺“指定实关系推出固定幂下降”的定理。各条路线的对象与缺口在[主证明稿](MAIN_CONJECTURE_PROOF_WITH_GAP.md)中逐一写明。

较早的特殊分母[技术攻坚报告](../history/submissions/2026-09-25/LOBACHEVSKY_ATTEMPT_REPORT_ZH.md)自述主要针对一个特殊分母，给出分模逼近、二次数域分母公式和若干方法禁阻；它不是一般 $N$ 的收尾定理。原件见[历史索引](../history/README.md)，包内有限复核见[实验索引](../experiments/README.md)。提交稿全阶推导、有限证书和外部文献的核验范围不能混同。
2026-09-25 新增的[一般分母 Legendre 报告](../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)与[公因子续稿](../history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md)已经按证明依赖顺序接入[单篇主证明](MAIN_CONJECTURE_PROOF_WITH_GAP.md)：新核修复了旧核的直接解析分支障碍，但当前标准 holonomy 分母证书费用过高；逐项可抽公因子仍不够，求和后净增益是精确未证条件。两稿均未证明主猜想。
2026-09-26 两轮新增材料已进入[单篇主证明 §6—7](MAIN_CONJECTURE_PROOF_WITH_GAP.md)：[M=8 局部报告](../experiments/results/2026-09-26-m8-local/REPORT_ZH.md)证明旧 Legendre 范数收尾需要方向无关的公共因子 $c_n/\mathscr L_n^2\to\infty$，但未由实关系推出；[Rodrigues 报告](../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)对一般偶分母给出同阶 $8^{-d}$ 的完整和误差、每阶正规性及真实分母判据，仍未证明关系假设下该判据趋零。两包在隔离副本复算；保留解包代码、结果与清单，ZIP 已退役。

[2026-09-26 两路线续稿](../history/submissions/2026-09-26/RODRIGUES_TWO_ROUTES_READABLE.md)已接入[单篇主证明 §9](MAIN_CONJECTURE_PROOF_WITH_GAP.md)。它计算 Rodrigues Mellin 矩的单项与全参数族最简分母，给出完整残差的割线解析域、归一化母函数的 35 次与亏格 6 分支，以及合法的 120 阶超几何提升和有理导数成本。单项分母节省不能当成完整周期的 CDT 分母矩阵；旧 Legendre 的二次覆盖与预算不能直接迁移；群恒等式也未使真实分母理想净量趋零。因此主猜想状态不变。
