# 齐次化 actual 第一 Schur 层：完整 Jacobi derivative 与 Cartier 项

2026-10-01。已独立审读通过。本文计算实际 A₁，不提供另一个粗 Γ 上界。范围为已审 T=2D moving window：m=2L(J+D)=Hp−b，1≤b≤D，p>4(J+D)，p∤2M，p²>2[m+4(J+D)]+2，并假设原 pivot coefficient c_(H−1)(q) 在所选𝔭为单位。于是 H≥2，实际 −2 multiplicity 为 b(D+1)。

## 1. 原同一 saturated lift 与符号

在已审 lift Z=R^b P_(D−b)(X)⊗angular basis 中，索引0≤i,k≤D−b、0≤j,l≤D。置

n=2J+j+l，h=L(2D−j−l)，m′=Ln+h+2b=Hp+b，
t=2D−i−k，2b≤t≤2D<p，
F′=R^(h+2b)W^n。

A₁ mod𝔭=pZᵗÃZ mod𝔭 已审。记

w_t=t binom(t−1,b)，
β_n=binom(2n,n)，
γ_H=−ν_pσ_p(c_H(q))。

w_t、H 在𝔭处为单位。定义完整 boundary Cartier 数

C_r(n)=Σ_θ q_θν_θ Σ_(a=1)^(2H−1) a⁻¹
 [v^(ap−1)] {R_θ(v)^(h+2b)W_θ(v)^n/X_θ(v)^r} mod𝔭，
                                                   b+1≤r≤t。 (1)

被提取的是 actual primitive chord polynomial；因 r≤t≤2n，每个商均是 polynomial，good p 下系数整。其 degree≤2m′−2r≤2Hp−2<p²，所以 (1) 恰为 p 倍完整 boundary integral 的 reduction，不能只保留 a=1。

## 2. 主公式

令 B₁=p⁻¹ZᵗB̃Z mod𝔭。它是已审单位矩阵，且 entry 为

(B₁)_(ij,kl)=H(−1)^(b+1) β_n/w_t。                  (2)

实际第一 Schur 层严格满足

(A₁)_(ij,kl)=γ_H (B₁)_(ij,kl)
 + [2w_t]⁻¹ Σ_(r=b+1)^t binom(r−1,b) C_r(n)。        (3)

特别地，derivative 项的系数是 γ_H，而原 −2 pivots 的系数是 γ_(H−1)。两者不能混同。γ_H 可以为0；公式不额外假设它是单位。

## 3. 简单 pole anchor：不扩大原 prime window

设 A₀(F′) 为 F′/X 的实际 algebraic remainder。需证明

p²A₀(F′)≡γ_H β_n mod𝔭。                             (4)

这里不能直接把 F′/X 展开为旧 V moments 后无检查地套旧 precision bound；其 auxiliary expanded degree 比原 grid 稍大。以下直接证明避免这个问题。

在圆分扩域写 z=x+iy、w=x−iy。F′展开为整数倍 R^(m′−|k|) z^(2k)（负k换成w），k=Lr，|r|≤n<p，中央 k=0 的系数恰为β_n。由于 p∤L，所有非零 k 都是p-unit。

对 k>0，除去 R powers 后的 harmonic simple-pole integral 由旋转 Stokes 写成一个次数≤2k−1的 chord polynomial integral 除以固定单位与k。因2k≤2m′<p²，该项至多有一个p分母。

其余 polynomial moments 为 R^d z^(2k)，d+k+1≤m′。径向 Euler 给分母2(d+k+1)，boundary monomial z(v)^(d+2k)w(v)^d 的 degree≤2m′−2<p²。若 d+k+1 不是p倍数，也至多出现一个p分母。若 d+k+1≡0 modp，则

A=d+2k，B=d，A+1≡k，B+1≡−k modp，
(d/dv)[z(v)^(A+1)w(v)^(B+1)]
≡k(z′w−zw′)z(v)^A w(v)^B modp。

k与z′w−zw′=ζ−ζ⁻¹都是good-p单位。因此该 chord polynomial 是模p的精确导数，其全部 [v^(ap−1)] coefficients 为0；p倍 boundary integral reduction 为0。径向分母又至多含一个p（m′<p²），故这类非中央项的p² residue仍为0。

所以只有中央β_n R^(m′)/X贡献p² residue。对此直接应用已审原 scalar residue 的 n=0、h=m′ 情形，只需p²>2m′+2；这由原 window 因2b<4(J+D)保证。floor(m′/p)=H，得(4)。上述 harmonic decomposition 的固定 normalization 与原 q、νθ一致；未改变 q 或 primitive angles。

## 4. 有效 pole 降阶与 coefficient reduction

精确 characteristic-zero Euler 公式为

A_t=(-1)^t binom(m′,t)A₀
 +1/2 Σ_(r=1)^t (-1)^(t−r)
  [binom(m′−r,t−r)/(r binom(t,r))] Boundary_r。       (5)

period 部分满足同一递推，所以 (5) 对实际 algebraic remainders合法。所有 boundary integrals 在乘p后整。

因为 t>b，

(-1)^t binom(m′,t)/p
≡H(−1)^(b+1)/w_t。

对 r≤b，(5)的 boundary coefficient含p，故对pA_t无贡献。对 r>b，利用

binom(m′−r,t−r)/binom(t,r)=binom(m′,t)/binom(m′,r)，

并对两个binomial在整数根m′=b取一阶项，得

(-1)^(t−r)binom(m′−r,t−r)/[r binom(t,r)]
≡binom(r−1,b)/w_t。

结合(4)及完整Cartier(1)，得(2)–(3)。所有分母在p处为单位；未使用任何未知p-adic period共轭。

## 5. 可以压缩 forcing，但不能据此压缩 A₁ rank

精确截断二项式恒等式为

Σ_(r=b+1)^t binom(r−1,b)X^(−r)
=(-1)^(b+1)R^(−b−1)[1−Σ_(a=0)^b (-1)^a binom(t−b−1+a,a) R^a X^(−t+b−a)]。

因此 (3) 的 numerator boundary forcing 可改写为一个径向常数项加 b+1 个明确的 chord Gram 项（带显示的径向多项式系数）；这只是其完整值的另一种计算方法。

本 family 自身已经给出一个全参数 rank amplification 障碍。令 T_w 是逐 entry 乘w_(2D−i−k)的可逆线性算子。由(2)，

T_w(B₁)=H(−1)^(b+1)·(全1径向矩阵)⊗H_angular。

右边 rank恰为D+1，而B₁ rank为(D−b+1)(D+1)。故即使forcing只有O(D) rank，除以w_t也能在这个原同family内产生满radical rank。这不是另造有限域toy例。

在已审Jacobi基中，B₁可显式对角化且为单位；但(3)的Cartier correction没有由该对角化自动变成低rank。实际rank问题精确为上述单位derivative加原角Cartier项的rank，尚未证明它总满rank或有O(D) defect。

## 6. 一手文献检查与真实缺口

DLMF Jacobi显式公式与norm表支持已审 B 分解，但不能把 actual Cartier perturbation 也认作同一Jacobi functional。Krattenthaler, “Hankel determinants of linear combinations of moments of orthogonal polynomials, II”, https://doi.org/10.1007/s11139-021-00514-8 的设定明确要求基础orthogonal norms非零；其Christoffel-type公式还要求一个具体固定degree的moment multiplier。这里b与D一起增长，且原角boundary correction尚未识别成该种scalar multiplier。故不能套用它来证明 actual A₁ 非退化。

本稿交付的是全原window的actual first-Schur编译式、无需扩大窗口的anchor证明，以及由同一原B₁给出的准确rank-amplification障碍。它没有解决实际Cartier项的相消或给出rank conjecture证明。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_ACTUAL_FIRST_SCHUR_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
