# Ordinary tensor-Hilbert 的 saturated carry lattice 与实际 next layer

2026-10-01。已独立审读通过。本稿分析同一 bilinear matrix 的 unweighted ambient pairing，并明确写出 F(xy) 加权后的所有 boundary terms；不由 leading rank 推断 weighted Schur cost。

## 1. 一变量完整 local Smith

令 H_D=(1/(i+j+1))_(0≤i,j<D)。取 odd prime p，假设 p²>2D，且写 D=hp+s，0≤s<p，满足 p>2h+2。置 t=min(s,p−s)，ρ=D−t。

按 exponent i=r+ap（0≤r<p）重排。每个 residue r 的 carry count 为 n_r=h+1 若 r<s，否则 h（零 count 忽略）。pH_D mod p 只配对 r 与 p−1−r，对应 rectangular Hilbert block

(1/(a+b+1))_(0≤a<n_r,0≤b<n_(p−1−r))。          (1)

所有 square Hilbert minors of sizes≤h+1 在 p 下是 units。因此 rank(pH_D)=Σ_r min(n_r,n_(p−1−r))=ρ。

令 L_h(z) 为 monic shifted Legendre polynomial，满足

∫₀¹ L_h(z) z^j dz=0 (0≤j<h)，
L_h(1)=1/binom(2h,h)，L_0=1。

p>2h+2 保证其 coefficients 和 leading normalization 都 p-integral。原 polynomial lattice 中取

w_r(x)=x^r L_h(x^p)，0≤r<t。                       (2)

这些 precisely 给 pH_D 的 radical：它们位于 count h+1 的 residue block，其 partner count h；(1) 与 Legendre orthogonality 证明 annihilation。把各 residue r<t 的最高 monomial x^(r+hp) 用 w_r 替换，得到 integer-at-p unimodular basis，其余 monomials 为 complement U。

在此 basis 中

H_D=[[p⁻¹ A,B],[Bᵗ,C]]，A unimodular，B,C integral at p。  (3)

C 的 exact entries是

C_(r,s)=Σ_(a,b=0)^h l_a l_b/[p(a+b)+r+s+1]。

因为 0<r+s+1<p，

C mod p=L_h(1)² H_t mod p。                        (4)

而 actual Schur after the −1 pivots 为 C−p BᵗA⁻¹B，仍有 (4)。H_t 在 p 下是 unit（2t≤p−1）。故 H_D 的完整 Smith exponents严格为

−1 multiplicity ρ，0 multiplicity t。              (5)

这是带 saturated lift 与真实 next layer 的证明，不只由 factorial determinant 推断 rank。

## 2. Tensor 层与 actual integral basis

对上式 p-integral congruence取 tensor product，H_D⊗H_D 的完整 exponents 为

−2: ρ²；−1:2ρt；0:t²。                            (6)

tensor basis 分为 U⊗U、U⊗W、W⊗U、W⊗W。未作 Schur correction 的 W⊗W pairing 直接由 (4) 化成 L_h(1)^4 H_t⊗H_t mod p。所有 rational transformations 都已 p-integral，无隐含 nonsaturated kernel。

## 3. F(xy) 的 exact carry operator，包含全部 boundary

写 F(u)=Σ_(a=0)^d f_a u^a。若 e_i(x)、e_j(x) 是上述实际 polynomial basis 的任意 elements，定义

T_a(i,j)=∫₀¹ x^a e_i(x)e_j(x) dx。

则同一 weighted radical block严格为

C_F=Σ_(a=0)^d f_a T_a⊗T_a。                       (7)

(7) 在 characteristic zero 成立，包含每个 boundary；不存在把 Σ 与 inversion 交换。

对任意基向量 e=x^r P(x^p)，e'=x^s Q(x^p)，写 P=ΣP_b z^b、Q=ΣQ_c z^c，并把 a+r+s+1=kp+v，0≤v<p，则

T_a(e,e')=Σ_(b,c) P_b Q_c/[p(b+c+k)+v]。          (8)

若 v=0，(8) 是精确 p⁻¹ times 一个有限 carry Hilbert pairing；若 v≠0，(8) integral，且任意所需 precision 都由

1/[v+p n]=Σ_(j=0)^(N−1)(−pn)^j/v^(j+1) mod p^N   (9)

精确给出。p≈D 的固定 band 中 h bounded，故 P,Q 的 degrees bounded；所有 integer carry k 和 residue boundary 条件显式可判定。公式 (8) 也适用于 high residues，不能丢掉 k=1、2 等 crossing terms。

## 4. Interior filtration 及为什么 boundary 仍是实际问题

若 w_r=x^r L_h(x^p)，且 r+a<t，则 x^a w_r=w_(r+a) 是同一个 saturated radical lift。因此乘 x^a 在 W 的 interior span{w_r:r<t−d} 上保持 W。所有不满足该条件的 W vectors 都在最后至多 d 个 boundary coordinates 内；当 t<d 时整个 W 都是 boundary。

对 x、y 同时考虑，exceptional tensor span 位于

W_boundary⊗P_(D−1) + P_(D−1)⊗W_boundary，

dimension≤2dD。对 interior vectors，weighted pairing 的 filtrations 可从 (3) 与这个真实 multiplication invariance 推得；boundary pairing 则必须由 (8) 原样加入。

即使 h bounded，boundary size 仍 O(D)，与 original-period complement k=O(D) 同阶。因而它完全可能改变全部 k 个 combined Schur modes。不能把该 boundary 宣称为 o(k)，也不能由 (6) 对 weighted inverse 或 Λ 的 valuation 作结论。

(7)–(9) 给 actual finite carry system，(3)–(6) 给可用的 saturated unweighted lattice。还缺的是这个具体 weighted boundary 的 integral inverse/combined quotient profile，尤其同一固定 D 的 positive-density p≈D band。未获得足够的 global finite-place upper 或 lower 来比较 exterior error。

## 阅读导航

[独立审读与准确范围](BROWN_TENSOR_HILBERT_CARRY_LATTICE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
