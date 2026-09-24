# B：全阶分母约消定理

**最新状态（2026-09-23）：原定的两项主要全阶子命题已有报告给出的证明；精细分母结构仍未完成。** 见[四线汇总](N12_RESULTS_AND_NEXT_BLOCKERS_2026-09-23.md)、[B 报告](../../experiments/results/2026-09-23-n12-B/B_DENOMINATOR_PROOFS.md)和[复现材料](../../experiments/results/2026-09-23-n12-B/README.md)。尚待独立逐式审稿及文献优先权核对。

令 $C_n=\binom{2n}{n}^2\binom{3n}{n}$。报告证明原 Hermite–Padé 分母多项式 $\mathcal Q_n$ 的整数系数最大公因数恰为 $C_n$，故本原 $Q_n=\mathcal Q_n/C_n$；令 $L_m=\operatorname{lcm}(1,\ldots,m)$，则对全部 $n\ge1$ 和 $\ell=0,1,2$，
$$
L_{3n}^{3}P_{\ell,n}(x)\in\mathbb Z[x].
$$
逐个卷积项的整性也在报告中给出。对两个指定原始部分和，报告以有限域恒等式证明大素数完整块最低约消：若 $p>\max(3,\sqrt{3n})$、$p\le n$ 且 $3(n\bmod p)<2p$，则 $v_p(D_{i,n})\le2$。因此原来条件性的
$$
\limsup_{n\to\infty}\frac{\log D_{i,n}}n
\le5-\frac{\pi}{2\sqrt3}+\frac32\log3
=5.741018750885\ldots
$$
对 $i=1,2$ 成为报告的无条件推论。有限计算是回归验证，不是这些全阶结论的证明依据。

**仍阻塞：** 高素数幂、超出最低一层的额外约消之统一分类，以及 $D_{i,n}$ 的精确指数极限。报告给出任意有限 $n,p$ 的精确局部算法和额外约消实例，但未得到闭式结构或极限。即使补齐这些，也必须显示新算术界如何实质降低 [A 的总范数成本](N12_BREAKTHROUGH_A_INTEGER_FORM.md)；分子整性和原始部分和约消本身不控制 $N(Q_n(x_i))$。