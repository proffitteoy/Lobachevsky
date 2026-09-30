# 简单极点族按真实共同 period 系数归一化的全素数 gcd

相关：[Cartier 下一层](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md)、[素数窗口](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md)、[简单极点归一化](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md)、[高极点统一格反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md)。各稿有对应独立审定。

2026-09-30。独立短补充，已独立审核通过，见 GEOMETRIC_SIMPLE_POLE_NORMALIZATION_REVIEW_ZH.md；不是高极点的未经证明推广。

设 L=M/gcd(M,2)，m=Ln，n≥1，b_n=binom(2n,n)/4^n。原恒等式

J_{n,0}(c_a)=b_n J₀(c_a)+A_{n,0,a}

除以这个实际共同系数，令 A′_{n,a}=A_{n,0,a}/b_n。由于 b_n∼(πn)^{-1/2}，此归一化不改变已证实误差的指数率，也不改变关系方向的最终非零性。

## 1. 全素数 denominator lemma

对0≤j<n，有

**den[binom(2n,j)/(binom(2n,n)(n−j))] | L_{2n}.**      (B)

证明逐素数进行。设 e=v_p(n−j)，a=⌊log_p(2n)⌋。Kummer 定理表明：因为 j≡n modp^e、2n−j≡n modp^e，前e位的进位与 n+n 的中央进位完全相同。e位以上至多还有a−e个中央进位。所以

v_p binom(2n,j)−v_p binom(2n,n)≥−(a−e).

再减e，得到该比值赋值至少−a，恰为 (B)。e=0时同一论证给出全部中央进位最多a；没有排除2或任何小素数。

## 2. 完整几何余项的归一化整数格

非径向 z,w 项的归一化系数是 ±binom(2n,j)/binom(2n,n)，频率为2L(n−j)。由 (B)，所有 angular primitive 的系数共同分母整除2L·L_{2n}。

它们的完整弦多项式积分只再需要 L_{2m}。反对称 Laurent 式除以 Z−Z^{-1} 后为整系数 Chebyshev 多项式，不引入顶点素数。对角项则是 −Σ_{r<m}μ_r，已由 L_{2m}²清分母。因此

**2L·L_{2m}² A′_{n,a}∈O_K，对全部本原 a、全部 n。**   (Integral)

这是使用完整权重系数的 gcd；并非把4^n简单删去不记账。4^n 已在 λ_j/b_n 中精确约掉，而剩余中央 binomial 分母由 (B) 逐素数控制。

对任意整数方向 q，同一个因子清掉 a′_n(q)=−Σq_aν_a A′_{n,a}。

## 3. 外侧 prime window 与线性预算

若 m<p≤2m，则 p>2n（L≥2），中央 binomial、频率分母和2L全是p单位；径向没有p^{-2}项，完整余项最多一层p。于是可把该窗口的 L_{2m}²指数从2降为1。

对p≤√(2m)保留 (Integral) 的指数，其总 log 成本o(n)。素数定理给出明确共同分母 D′_n，满足

log D′_n≤3Ln+o(n)，

从而

**limsup (1/n)log N d(a′_n(q))≤3L[K:Q]。**           (Budget0)

2处没有指数2n的额外成本；其当前上界为 O(log n)+v₂(2L)，已经在 (B) 证明中支付。

## 4. 高极点为何不能直接照搬

对 b_{n,t}=(-1)^tbinom(m,t)b_n，精确有

γ_{t,k}/b_{n,t}=(-1)^k/[2k binom(m,k)b_n].

虽 k binom(m,k) 的共同分母倒数只需 L_m，但 B_{n,k}/b_n 的完整边界多项式和还需额外分析。本稿没有证明高极点也满足 (Integral) 或 (Budget0)，不能把其中央 gcd 直接继承。

(Budget0) 仍须与同一 a′ 的全部实嵌入合并；本稿未证明净量为负，也未声称一般独立性完成。
