# 整数行能量基线：独立审稿

相关：[整数行能量基线](EISENSTEIN_ENERGY_BASELINE_ZH.md)、[显式树模板](EISENSTEIN_EXPLICIT_TREE_TEMPLATE_ZH.md)、[对数积分成本比较](EISENSTEIN_LOG_INTEGRATION_COMPARISON_ZH.md)。各稿有对应独立审定。

2026-09-30。经补全系数域及同图共轭依据，全文通过。[EISENSTEIN_ENERGY_BASELINE_ZH.md](EISENSTEIN_ENERGY_BASELINE_ZH.md) 最终源 SHA256：`e1625cdc885ad51b1b25a26597d34b5cf96a3e9f00b9541922b2f6c5312750bc`。

## 1. 理论不等式及其条件

必须是同一合法模板上的 \(u\) 条实际存在、holonomic、独立且整数系数的行，才能以零分母成本应用 CDT 得到 \(E\ge uS\)。完整系统的其余行不能替代这个输入，未知 period 关系也不能被共轭来制造它。数域版本则须使用相同的全部地方数据及归一化。

若 \(m>u\)、\(\tau=\beta(1-u^2/m^2)\)，则
\[
 m(S-\tau)>E\ge uS
 \quad\Longrightarrow\quad
 S>\beta(1+u/m).
\]
追加指定积分成本 \(\sigma\ge0\) 后，必要阈值增加 \(m\sigma/(m-u)\)。常数和不等式方向均正确。该结论是对给定证书的必要条件，并非下界表明所有优化都不可能。

## 2. 自然代数基的系数域缺口已补齐

初稿仅给 \(\mathcal O_K[[t]]\)、\(K(t)\) 独立的 \(\beta_i\)，不足以直接套 \(\mathbf Q[[t]]\) 表述的 CDT。修订稿现给出了所需的全部输入：

- \(N=4M\)，系数 Galois 作用把循环惯性群 \(\langle T^2\rangle\) 共轭为 \(\langle T^{2d}\rangle=\langle T^2\rangle\)，因为 \(d\) 为模 \(N\) 单位。具体取逆的 GL₂ 约定不会改变这项子群等式。
- 所有系数共轭仍为 \(\Gamma(N)\) 模函数，普通 Taylor 性及仅 cusp 极点性质保留。
- 必须取 \(J=2M\)，使 \(ST^{2J}S^{-1}\in\Gamma(N)\)；仅有 \(T^2\) 惯性固定性，或仅取最小 \(\operatorname{lcm}(M,2)\)，均不能推出第二生成元固定该基。

因此全部 \(\beta_i^\sigma\) 在同一薄群模板亚纯。取 \(\mathcal O_K\) 的整数基 \(\kappa_l\)，有限集合 \(\operatorname{Tr}(\kappa_l\beta_i)\) 的 \(\mathbf Q(t)\) 张成空间正是半线性 Galois 下降空间，维数 \(d_0\)：原 \(\kappa_l\beta_i\) 张成整个扩域，迹投影满射到固定子空间。可抽出 \(d_0\) 条独立函数，每条系数均为整数，因为 \(\operatorname{Tr}_{K/\mathbf Q}\mathcal O_K\subset\mathbf Z\)。

这给出直接使用原有理版 CDT 的证明，无需假定一项未定位的数域推广。其结果为 \(E\ge d_0S\)，只针对无条件存在的代数子系统；对 B 的未知 period 关系没有作任何共轭。

## 3. 指数计数与正预算范围

模曲线次数
\[
 d_0=\frac83M^2\prod_{p\mid4M}(1-p^{-2})
 >\frac{16M^2}{\pi^2}
\]
正确：\(\Gamma(N)\) 在 \(\mathrm{PSL}_2(\mathbf Z)\) 的指数除以 \([\mathrm{PSL}_2(\mathbf Z):\Gamma(2)]=6\)，再除惯性阶 \(N/2\)。有限 Euler 乘积严格大于 \(1/\zeta(2)\)。

当 \(m_0\ge2\)，\(d_0+1\) 行显示证书的 \(\tau<2/(m_0d_0)<\pi^2/(8m_0M^2)\)，确被薄模板的 \(S_J>\pi^2/(16M^2)\) 所超过。因此单图的正分母预算是真结果。但完整能量仍要求约 \(2/m_0\) 的必要阈值；现有仅为 \(M^{-2}\) 尺度的下界不能证明满足它，也不能反向证明实际 S 未达到它。

\(2d_0\)、\(3d_0\) 行的成本 \(3/(4m_0)\)、\(8/(9m_0)\)，以及必要阈值 \(3/(2m_0)\)、\(4/(3m_0)\) 均正确。长积分链的指定成本也没有趋零。

实际应用统一取 \(\phi_J(\rho z)\)、\(\rho<1\)，使闭盘邻域和有限能量满足原定理；足够接近 1 仍保持严格正预算。未证明边界能量极限前，不把 \(\rho=1\) 的记号解释成已证明有限能量。完整数域 B 系统还须单独核其他嵌入的填点与能量。
