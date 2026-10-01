# Schur corank 能节省多少：完整上界证书的最优大素数障碍

2026-10-01。已独立审读通过。固定已审 homogenized T=2D family、J≥D、J/D→κ≥1。本文不改变实际 q，也不假设或排除 Ξ_q=0。结论只针对“保留当前 lower-prime-band clearing 与 analytic 上界，只改善大素数 Schur 数据”的证书。

## 1. rank 方向：full rank 已是 Γ 上界的最坏情形

在 χ_h=1 的大素数处，已知 −2 multiplicity为ρ。令r₁为实际A₁的rank，δ=N−ρ−r₁。其余δ个指数属于{0,1}，设其中正指数数目为n₊，则

g_p=2ρ+r₁−n₊，0≤n₊≤δ，
N+ρ−2δ≤g_p≤N+ρ−δ。                                (1)

因此证明 δ=O(D) 只把已有 upper N+ρ 的误差压到O(D)，不能降低D³主系数。固定线性prime window含O(D/logD)个素数，Σ O(D)logp=O(D²)。欲从此处改变D³预算，必须有加权平均δ=Ω(D²)，即真正的大corank下界，而不是rank下界。

允许最大corank并把所有剩余指数都取+1时，局部理论最优值为3ρ−N；相较已有upper N+ρ，最大可能节省2(N−ρ)。χ_h=0时没有−2层，已知B的单位部分又限制正指数，理论最优值为ρ−N，相较已有upper N最多节省2N−ρ。

## 2. 所有大素数的最大正内容

沿用full-prime稿的

μ=2L(κ+1)，a₀=4(κ+1)，R(u)=min(1,dist(μ,uZ))，
A_h=∫_{max(a₀,μ/(h+1))}^{μ/h}R(u)du，
χ_h=1_{c_h(q)≠0}，h=1,…,floor((L−1)/2)。

置

Δ_L=Σ_(h=1)^floor((L−1)/2)1/h
     + {1/L 若L为偶数；0若L为奇数}。                (2)

每个内部root u=μ/h贡献一个三角缺口，面积1/h；L为偶数时u=a₀上的root只贡献右半，面积1/L。因此

∫_(a₀)^(2μ)(1−R(u))du=Δ_L。

大素数上B的非单位Smith指数恰为1，故其determinant的large-prime logarithmic rate恰为Δ_L。全det B为非零整数，各prime valuation非负，所以

C_B(κ)≥Δ_L。                                         (3)

这一步保留了large-prime正tail的全部潜在好处，没有将其默认为零。

## 3. 乐观地给每个大素数理论最优 Schur 数据

full-prime稿给大素数上界率

U_large=2μ−a₀+Σχ_hA_h。

由§1，即使让每个prime都达到最好可能的Schur情况，其净率也不能小于

L_large=−Δ_L+2Σχ_hA_h。

所以所有大素数能给的最大可能上界节省为

U_large−L_large=2μ−a₀+Δ_L−Σχ_hA_h。                 (4)

(4)同时允许未知单层全部消失及所有允许的positive tails全部出现；实际能否达到完全未假设。

现在仍支付已审lower-prime band p≤a₀D的clearing上界2r a₀，r=[K:Q]。保留已审同矩阵analytic rate C_new+(r−1)C_B，其中

C_new=(2κ−1)log S_q+log V̄−log4。

将最乐观L_large代入，得到这一证书体系可能达到的最低表达式

F_best=r[2a₀−Δ_L+2Σχ_hA_h]+C_new+(r−1)C_B。         (5)

注意(5)不是实际辅助乘积的下界：small-prime与analytic部分仍是选定的上界费用。它仅是保留这些费用时、改变large-prime Schur数据所能获得的证书下限。

## 4. F_best 对全部原 cyclotomic 参数仍为正

已审角最大值给 log S_q≥b_L:=log4−2−2logL，且V̄≥1。由(3)，

F_best≥G_L,r(κ):=8r(κ+1)+(2κ−1)b_L−log4−Δ_L。       (6)

这里用到了(r−1)C_B−rΔ_L≥−Δ_L，而不只是扔掉正tail。

原M、L对应的真实field degree满足

r≥[1+log(L/2)]/2。                                   (7)

证明：若L为奇数，则M=L或2L，r=φ(L)/2。逐prime因子有φ(L)²≥L，故2r≥√L≥1+log(L/2)；后一函数差的全局最小点为L=4，值1−log2>0。若L为偶数，则M=2L，r=φ(L)；逐prime因子给φ(L)²≥L/2，因此2r≥2√(L/2)≥1+log(L/2)。

由(7)，G的κ导数8r+2b_L≥0。另外Δ_L≤1+logL（L=2直接检查，其余由harmonic-sum bound），所以

G_L,r(1)=16r−2−2logL−Δ_L
≥5+5logL−8log2≥5−3log2>0。                           (8)

因此 F_best>0 对所有原L≥2、κ≥1成立。这个结论甚至允许全部χ_h=0；若有非零γ方向，成本只会增加。

## 5. 必须取得的实际改进量

在D³系数层面，仅改善large-prime Schur ranks，哪怕达到(4)的极限，也不能令现有充分预算为负。必须降低lower-prime-band clearing费或加强同矩阵analytic capacity，且总系数改进必须严格超过(5)。一个较弱但统一必要阈值是G_L,r(κ)，由(8)至少大于5−3log2。

这里的lower-prime band p≤4(J+D)仍包含随D增长的素数，并非只指固定conductor primes。J≥D时增长的conductor因素已经移除，所以缺口不能归咎于遗漏的M-bad常数。

本文既不排除实际family，也不否认研究A₁本身的价值；它确定了这种rank研究在当前完整certificate中的方向和最大可能收益，防止把更高rank或O(D) defect误当成可行性进展。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_SCHUR_SAVING_LIMIT_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
