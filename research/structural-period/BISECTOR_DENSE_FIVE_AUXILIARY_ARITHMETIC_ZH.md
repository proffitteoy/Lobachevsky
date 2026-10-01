# 五个实际 dense auxiliaries：完整原 period 与大新素数排除

状态：已独立审读通过。使用临界 R_N、H_N、原 K、ν_a 与 rational q。结论是五个实际 period coefficients 生成的 ideal 在 p>5N、p∤M 处为 unit；不证明 small-prime valuation、全球 Bezout height 或原定理。

## 1. 五个完整有理函数及 Abel polynomial tails

R_N(t)=K_N (t−N)_N²(t+4N+1)_N²/(t)_(4N+1)，K_N=(4N)!/(N!)⁴∈Z。

对 j=0,…,4，取 R_[j],N(t)=(t+2N)^j R_N(t)。它的 simple-pole residues 是

a_[j],k=(2N−k)^j a_(N,k)∈Z，0≤k≤4N。

其 polynomial part P_[j],N(t) 在 Z[t] 中：原 numerator、denominator 都是 integer polynomial，denominator monic，且 K_N 为整数，故 monic long division 不产生分母。j=0 时 P=0；j≥1 时 deg P≤j−1。于是 P′ 的次数≤2，j=1 时导数为0。

取 z=ζ^a，并定义完整 canonical Abel sum

E_[j],N(z)=lim_(ρ↑1) −Σ_(k≥1)(ρz)^k R_[j],N′(k)。

partial fractions 的 double-pole部分绝对收敛；polynomial derivative 的 Abel sum 是有限线性组合 Li_0(z),Li_(−1)(z),Li_(−2)(z)，在 z≠1 合法且为代数数。精确 identity：

E_[j],N(z)=Q_[j],N(z) Li₂(z)+B_[j],N(z)，
Q_[j],N(z)=Σ_k a_[j],k z^(−k)，
B_[j],N(z)=−Σ_k a_[j],k z^(−k)Σ_(r=1)^k z^r/r² − Abel Σ_(k≥1) z^k P_[j],N′(k)。

这包含完整 harmonic tail 和全部 polynomial tail。令 c_M=Φ_M(1)，则

c_M³ L_(4N)² B_[j],N(ζ^a)∈O_(Q(ζ))，

因为 (1−ζ^a) 的各分母最高三次，c_M/(1−ζ^a) 是代数整数。没有免费的 divergent polynomial series。

## 2. 正确的实 projection，包括 odd j

令 X=z+z^−1，δ=z−z^−1，θ=z d/dz。乘 reciprocal gauge z^(2N) 后，period coefficient 精确为

z^(2N)Q_[j],N(z)=θ^j H_N(X)。

even j 时它在 K 中；odd j 时它在 δK 中。因此不能对所有 j 取同一个未调整的虚部。

定义 ℓ(x)=(x−conj x)/δ。对 even j，取实际实 auxiliary ℓ(z^(2N)E_[j],N)；对 odd j，取 ℓ(z^(2N)E_[j],N/δ)=(z^(2N)E_[j],N+conj(z^(2N)E_[j],N))/δ²。它们分别等于

W_[j],N(X) Ξ(θ_a)+A_[j],N(X)，

W_0=H，W_1=H′，
W_2=(X²−4)H″+XH′，
W_3=(X²−4)H‴+3XH″+H′，
W_4=(X²−4)²H⁽4⁾+6X(X²−4)H‴+(7X²−16)H″+XH′。

每个 W_j∈Z[X]。A_j 是上述完整 B 经相同 projection 得到的实际余项，而非另造 period。

令 M′=M/gcd(M,2)，c′=Φ_(M′)(1)，C_M=c_M³(c′)²。因为 δ=−z^−1(1−z²)，c′/δ 是代数整数，所以对所有 j、所有 embeddings，统一有

C_M L_(4N)² A_[j],N(X_a)∈O_K。

odd j 最多需要 δ²，even j 只需 δ；同一个 C_M 足够。原方向组合必须使用 Σ_a q_aν_a，先清 q 的固定 rational denominator。任意选取的实 K-coefficient combination 若要恢复同一个 Ξ_q，还须真正满足 Σ_j b_j(X_a)W_j(X_a)=同一 scalar 对全部 primitive a 成立；本稿不隐去此条件或其高度。

## 3. 所有 p>5N 的 coefficient ideal 是 unit

固定 p>5N 且 p∤M，取任一 𝔭|p，并在 residue field 中记 z=ζ^a。则 z≠0,1，δ≠0：primitive order 保持 M≥3。原 a_(N,0)=binom(5N,N)² 是 p-unit，因此 A_N(z) 作为 polynomial 的 mod𝔭 reduction 非零，次数4N<p。

有限超几何 polynomial 满足精确 differential equation

[θ³(θ−5N−1)² − z(θ−4N)³(θ+N+1)²] A_N(z)=0。 (ODE)

由相邻 coefficient ratio 可独立验证此式，末端 j=4N 的下一项由 factor θ−4N 消失。以普通 d/dz 写，最高阶 coefficient 为 z^5(1−z)，所以 z=ζ^a 是 ordinary point mod𝔭。

若 A_N 及其前四个普通 derivatives 在该点全为0，(ODE) 及其逐次 derivatives 会使其全部 derivatives 为0。只需进行至次数4N；这里4N<p，所有所需 factorial 均为 unit，故 Taylor expansion 迫使 A_N polynomial 恒零，矛盾。

由于 A_N=z^(2N)H_N(X)、dX/dz=δ/z 是 unit，前五个 A-derivatives 同时为0等价于 H,H′,…,H⁽4⁾同时为0。由§2的 triangular formulas 和 X²−4=δ² 为 unit，这又等价于 W_0,…,W_4 同时为0。因此

(W_0(X_a),W_1(X_a),…,W_4(X_a)) O_(K,𝔭)=O_(K,𝔭)。

这对每个 primitive a、每个 𝔭|p 同时成立。除去 g_N 的 primitive normalization 也不改变结论，因为 g_N|a_0 且 p∤a_0。

## 4. 达到什么，尚未达到什么

单个 H_N(X_a) 的 scalar inverse 会产生任意大的 resultant primes；上述真实五项 ideal 在所有 p>5N、p∤M 处不再有这些共同 coefficient primes，且每项仍有完整原 Li₂/Ξ period identity 和同一个 O_M(L_(4N)²) denominator clearing。

这不等于已经得到一个小的 period-one linear form。小素数处的 ideal exponents、同时 scalar isolation 的 integral coefficients、高度及各 embeddings 的误差仍需单独控制。ODE 的 mod p ordinary-point 论证不能在 degree≥p 或 p-divisible Taylor factorial 的范围里直接重复，更不能自动给 small-prime valuation。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
