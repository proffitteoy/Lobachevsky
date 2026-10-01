# Actual A₁ 的精确 boundary 求和与 pivot-coefficient 回归

2026-10-01。已独立审读通过。完全沿用 BROWN_HOMOGENIZED_ACTUAL_FIRST_SCHUR_ZH.md 的 q、原角、prime window 与实际 saturated lift。记 F=R^(h+2b)W^n、m′=Hp+b、t=2D−i−k、w_t=t binom(t−1,b)。Cart 表示该稿完整 p-boundary integral reduction（全部 [v^(ap−1)]/a，不是只取一个系数）。

## 1. 截断二项式的精确求和

恒等式

Σ_(r=b+1)^t binom(r−1,b)X^(−r)
=(-1)^(b+1)R^(−b−1)[1−Q_(t,b)(X)]，
Q_(t,b)(X)=X^(b−t) Σ_(j=0)^b binom(t−b−1+j,j)(−R/X)^j，
R=1−X，                                               (1)

可由有限负二项式和验证；等价地，它是下一节 incomplete-beta 多项式恒等式。所有乘上F后的各项均为good-p整多项式，因为R指数≥h+b−1≥0，X负指数至多t≤2n。

## 2. 原角 first piece 的准确 Cartier 值

F/R^(b+1) 的总 homogeneous degree 为2(Hp−1)。按实际 harmonic modes 展开，非中央项的 chord exponents为

A=Hp−1+k，B=Hp−1−k，k=Lr，0<|r|≤n<p。

它们非负，且A+1≡k、B+1≡−k。因为p∤L，k是单位；与前稿相同的 exact-derivative identity使其Cartier积分为0。因此只有中央binom(2n,n) R^(Hp−1)存活。

不必猜测ν或μ的归一化：直接使用实际n=0 simple-pole relation

A₀(R^(Hp))−A₀(R^(Hp−1))=−Boundary(R^(Hp−1))/(2Hp)。

两边乘p²，并用原scalar top formula，得

Cart(R^(Hp−1))=−2H(γ_H−γ_(H−1))。

故

Cart(F/R^(b+1))
=−2H(γ_H−γ_(H−1))binom(2n,n)。                       (2)

所有degree与denominator仍在前稿原window内。

## 3. 实际 A₁ 的修正分解

把(1)–(2)代回前稿actual A₁公式。利用

B₁=H(−1)^(b+1)binom(2n,n)/w_t，

γ_H−γ_(H−1) 恰被first piece抵消。因此

A₁=γ_(H−1)B₁+E，
E_(ij,kl)=(-1)^b/(2w_t)
 Cart[F R^(−b−1) Q_(t,b)(X)]。                       (3)

这里 γ_(H−1) 正是原−2 pivot的已知单位；不存在把γ_H非零作为额外假设的问题。(3)保留所有原角及实际q，未替换为generic coefficients。

把 a=b−j代入，也可写成

E_(ij,kl)=1/2 Σ_(a=0)^b
 [(-1)^a b!/(b−a)!]·[(t−a−1)!/t!]
 Cart[R^(h+2b−a−1)W^n X^(a−t)]。                    (4)

这些factorial均小于p，故是合法的有限域系数。

## 4. 具体 Jacobi incomplete-beta kernel

有完全代数的有限多项式积分恒等式

Q_(t,b)(X)/w_t
=∫₀^(1/X) u^(t−b−1)(1−u)^b du。                    (5)

此处积分是次数≤t−1的多项式的形式primitive，分母1,…,t均为p-unit；不使用有限域上的顺序或正性。

同时反转radical径向索引 i→D−b−i，则t=2b+i+k。已知unit部分的径向moment恰为

M_(i,k)=B(b+i+k,b+1)，0≤i,k≤D−b，
B₁=H(−1)^(b+1)M⊗H_angular。                         (6)

M为beta(b,b+1) Jacobi moment矩阵，其monic norm为

B(b,b+1)·d!(b)_d(b+1)_d /
[(2b+1)_(2d)(2b+d)_d]，0≤d≤D−b。

所有factorial arguments≤2D<p，所以每个norm都是unit，且Jacobi系数的相关分母也为unit。这独立确认了B₁非退化。

结合(3)与(5)，actual correction是同一Jacobi kernel的上端从1移到原chord函数1/X(v)后的完整Cartier值，外乘原F/R^(b+1)。这给出一个可直接计算的具体deformation；它不等于仅仅对B₁乘一个常数，也未自动变成固定degree的scalar Christoffel multiplier。

## 5. rank 的真实状态

(3)把已知unit pivot coefficient恢复为derivative主项，是精确相消定理。但有限域中“unit矩阵+这个具体Cartier deformation”是否非退化仍需证明。前稿同一family的rank-amplification例说明，求和前forcing的低rank不能代替这个证明。上面的Jacobi norm公式只控制M；它没有证明带chord-dependent上端的actual矩阵满足同一orthogonality，也没有提供实际A₁的rank下界。

因此目前的独立可检验缺口已缩小为：对固定原q与全部允许p，证明(3)–(5)的实际incomplete-beta/Cartier perturbation有足够小的kernel。本文不声称该缺口已关闭。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_SCHUR_JACOBI_CANCELLATION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
