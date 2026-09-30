# 统一分母与两个单层素数窗口：独立审稿

相关：[Cartier 下一层](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md)、[素数窗口](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md)、[简单极点归一化](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md)、[高极点统一格反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md)。各稿有对应独立审定。

2026-09-30。全文通过。[GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md) 的源 SHA256 为 `80a3499415e589be86b76180042021f315265a2db787ce75692b442c0008a5e4`。

## 1. 删除重复 L_t 合法

径向矩只到 \(j=m-1\)，simplex 分母所需整数至多 \(2m\)。非径向项的频差至多 \(2m\)，除去端点因子后的弦多项式积分分母也至多 \(2m\)。故简单极点项确可用 \(D_0=4^nL_{2m}^2\)。

高极点边界项需要 \(4^nL_{2m}\alpha_a^k\)，Euler 系数需要 \(2L_t\)。因为 \(t\le2n\le m\)，\(L_t\mid L_{2m}\)。对径向与边界项取共同倍数，所得 \(2\cdot4^nL_{2m}^2\alpha^t\) 足够；旧证书在此之外再乘 \(L_t\) 是重复成本。各 \(\alpha_a/\alpha\) 为整数单位，保证同一个代数整数因子同时清所有坐标。

## 2. 两个窗口确适用于完整 A

外窗 \(m<p\le2m\)、\(p\nmid2M\)：频差和 Euler 系数分母为单位；弦积分最多一个 \(p\)。径向双分母要求 \(j\equiv-1\pmod p\)，但 \(j\le m-1<p-1\)，故不存在。完整和局部赋值至少 \(-1\)。

中窗 \(n<p\le2n\)、\(t<p\)、\(p^2>2m\)、\(p\nmid2M\)：频差 \(2L(n-j)\) 仍为单位，因 \(n-j<p\)；Euler 分母也为单位。径向矩至多有两层 \(p\)，而 \(v_p\binom{2n}{n}=1\)，共同系数恰消去其中一层。外部 \(\binom mt\) 是整数，不会重新引入分母。非径向及全部边界项本来至多单层。因而结论是完整 A 的共同上界，并非只检查了中心项。

这两项也保留任意固定整数方向的完整求和，因为所有权重均为代数整数。可能存在的额外抵消只会改善这个上界。

## 3. 显式整数分母与线性成本

以旧 \(L_{2m}^2\) 为底，在两个好素数窗口将指数降至 1 是合法的。外窗已自动满足 \(p^2>2m\)；中窗显式保留 \(p>\sqrt{2m}\)。两窗不交：\(2n\le m\)，\(L=2\) 时仅边界相接。

原 LCM 主项为 \(4Ln\)。外窗节省 \(Ln+o(n)\)，中窗节省 \((2-\max(1,\kappa))n+o(n)\)。加上 \(4^n\) 得
\[
 \log D^{\mathrm{win}}_{n,t}
 \le[\log4+3L-2+\max(1,\kappa)]n+o(n).
\]
\(p\le\sqrt{2m}\) 的保守成本至多 \(O(\sqrt n\log n)=o(n)\)；固定顶点坏素数保留其旧指数，且另有的 \(4^n\) 没有遗漏。

统一清分母主理想的范数再乘 \(N_{K/\mathbf Q}(\alpha^t)=\Phi_M(1)^t\)，所以文中 (Budget) 的 \([K:\mathbf Q]\) 因子与 \(\kappa\log\Phi_M(1)\) 均正确。固定有理方向清分母只增加与 n 无关的常数，不影响极限。

最终裁决：共同分母改进和预算上界均成立。它没有证明最小分母理想已完全算出，也没有证明该上界与实嵌入误差组合后为负。没有对未知 period 关系施加非法 Galois 共轭；原 period 系数仍为已审的非零 \(b_{n,t}\)，本稿仅修改其代数余项的清分母证书。
