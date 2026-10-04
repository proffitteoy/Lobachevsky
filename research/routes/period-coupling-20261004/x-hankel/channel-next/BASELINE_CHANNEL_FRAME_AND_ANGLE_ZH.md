# 实际 baseline 的稳定滑动框架与唯一剩余的角度共振

2026-10-03。新的证明稿。适用于本包真实的

H_*(x)=F(x)[q(x)^3/(1+q(x)^3)−κq(x)^4/(1+q(x)^4)]，10/9<κ<4/3，

及 κ→−κ 的共轭；不改旧稿，不宣称证明最终负预算。

## 0. 新结论先行

在原固定通道归约中，记 e_j=(Λ(t^iφ_j))_{0≤i<D}，E_n=[e_{n−D},…,e_{n−1}]。

**本稿证明：** 存在固定 C，使每个 D×2D 滑动框架

W_m=[e_m,…,e_{m+2D−1}]

满足 (m+2)^(−C)≤σ_min(W_m)≤||W_m||≤(m+2)^C。这里 σ_min 指 D 个非零奇异值中最小者。

这个结果比“E_n entries 至多 polynomial”强：附近整个通道框架不能一起退化，其某个 D-column minor 必有 polynomial 下界。证明不用大 Hankel 扫描、κ 的算术性质、strong asymptotics 或未认证的 sign-root 数值。

更重要的是，该 polynomial 框架下界可通过已有 exp(−c√p) whole-cut perturbation 传给实际 moving family，并可在最后 D 列精确放入原 Schur channel C_p。于是原 determinant 的唯一未控部分可以写成一个明确的 Grassmannian 角度乘积，而不再含任何可能一起变小的通道振幅。

**没有证明：** 特定最后 D 列 E_n 或 C_p 自身有下界。稳定框架不妨碍某个指定 minor 为零。尤其不能用邻近 order 的非零 determinant 替代 n=3p²+1 的原见证或其 p⁴ 反对角算术证书。

## 1. 固定输入

沿用 spectrum/BASELINE_GERONIMUS_FINITE_CHANNEL_ZH.md：

- E=[−3,3]，t²Λ=ν，Λ(t^j)=c_j，c₀=c₁=c₂=0,c₃=1
- P 是全部 sign changes 的固定实 polynomial，η=Pν 为有限正测度
- S=t²P=Σ_{i=0}^D s_i t^i，s_D≠0，SΛ=η
- S 的所有根均属于 E，包括重复根 0
- η 有全支撑及 power lower envelope，故 η-orthonormal φ_j 满足 ||φ_j||∞≤C(j+2)^A

所有 D、P、η、常数都分别对两个实嵌入固定；不声称它们在 κ 上有效或一致。原报告的定性存在性足够用于以下定理。

写 M=η(E)>0，并采用 Jacobi normalization

tφ_j=a_{j+1}φ_{j+1}+b_jφ_j+a_jφ_{j−1}, a_j>0, φ₀=M^(−1/2), a₀=0。

由于乘 t 在 L²(η) 的 norm≤3，a_j≤3，|b_j|≤3。

## 2. 精确 companion recurrence：不是渐近模型

令 T 为以下 D×D companion 矩阵：

(Tv)_i=v_{i+1} (0≤i<D−1)，
(Tv)_{D−1}=−Σ_{i=0}^{D−1}(s_i/s_D)v_i。

因此 S(T)=0，T 的全部 eigenvalues 位于 [−3,3]，其最小多项式正是 S/s_D。

由 SΛ=η，逐行计算得到

a_{j+1}e_{j+1}+b_je_j+a_je_{j−1}
 =Te_j+s_D^(−1)η(φ_j)u_last。                                      (1)

η(φ_j)=0 对 j≥1，所以从 j=1 起这是精确的齐次 2D 阶递推。j=0 的 forcing 是固定的 √M/s_D，不能丢掉。

对 moving Λ_p，相同式子的最后项为 s_D^(−1)Λ_p(Sφ_j)u_last。j≥1 时 forcing 恰为

s_D^(−1)∫P(t)φ_j(t)d(ν_p−ν)(t) ·u_last，                         (2)

其在 j=O(n) 时至多 polynomial(n)·exp(−c√p)。这明确保留 moving source，而不把它当成另一套固定 Jacobi coefficients。

## 3. 为什么整个 fundamental solution 及其 inverse 只有 polynomial 费用

定义第二类 polynomial

q_j(z)=∫[φ_j(z)−φ_j(t)]/(z−t)dη(t)。                              (3)

这是 degree≤j−1 的 polynomial，而不是支撑内未经解释的 singular integral；q₀=0，q₁=√M/a₁。直接把三项递推代入 (3)，得 q_j 对 j≥1 服从同一递推。

所有 (1) 的解都可唯一写成

e_j=φ_j(T)u+q_j(T)v                                             (4)

其中 u,v∈R^D 由 e₀,e₁ 固定。

由 real mean-value theorem 及 Markov inequality，

||q_j||∞≤M||φ_j′||∞≤C(j+2)^(A+2)。

再对 φ_j,q_j 作固定次数导数，仍只有 polynomial 增长。将 T 放进其固定 Jordan form 后，f(T) 只读取 f 在 S 各根的有限阶导数，因此

||φ_j(T)||+||q_j(T)||≤C(j+2)^C。                                  (5)

此处 **T 的根都在实际支撑内** 是关键；换成支撑外根会产生指数增长，不能直接照抄本结论。

标量离散 Wronskian 精确为

a_j[φ_j(z)q_{j−1}(z)−φ_{j−1}(z)q_j(z)]=−1。

证明：j=1 直接成立，递推使左侧与 j 无关。故 commuting matrix blocks

U_j(T)=[[φ_j(T),q_j(T)],[a_jφ_{j−1}(T),a_jq_{j−1}(T)]]

满足显式 inverse

U_j(T)^(−1)=[[-a_jq_{j−1}(T),q_j(T)],
              [ a_jφ_{j−1}(T),−φ_j(T)]]。

于是 ||U_j||+||U_j^(−1)||≤C(j+2)^C。这里没有相乘 n 个粗 transfer bounds 导致 exp(Cn)，也没有暗用 Rakhmanov rate。

## 4. 稳定 D×2D 滑动框架定理

### 4.1 初始框架 W₀ 满行秩

若 r∈R^D 满足 rᵀe_j=0 (0≤j<2D)，置 R(t)=Σ_{i=0}^{D−1}r_i t^i。由于 φ₀,…,φ_{2D−1} 构成 degree<2D 的全部 polynomial space，Λ(Rf)=0 对所有 degree f<2D 成立。

取 f=SR，degree(SR)≤2D−1，得到

0=Λ(SR²)=∫R²dη。

η 全支撑，故 R=0。因此 σ_min(W₀)>0，是一个固定常数。

### 4.2 从任何短窗口恢复初始框架，费用 polynomial

令 c=m+D−1，窗口是 e_m,…,e_{m+2D−1}。对 0≤k<D，用齐次递推反复展开 T^ke_c、T^ke_{c+1}，只涉及这个窗口。展开系数由 a_j,b_j 的固定上界控制，故

|rᵀT^ke_c|+|rᵀT^ke_{c+1}|≤C_D||rᵀW_m||。                      (6)

当 m=0 时最左端仅生成 e₀，不对 e₀ 再用齐次递推，因而不会误丢 j=0 forcing。

用 U_{c+1}^(−1) 从 (e_{c+1},a_{c+1}e_c) 恢复 (u,v)。每个 inverse block 都可模 S 化成 degree<D 的 polynomial in T。由于最小多项式为 S/s_D，这个固定维 coefficient-to-matrix 映射可逆；(5) 因而也给这些 reduced coefficients 的 polynomial 上界。

将它们与 (6) 合用，再用 (4) 恢复固定的 e₀,…,e_{2D−1}，得到

||rᵀW₀||≤C(m+2)^C||rᵀW_m||。

结合 W₀ 满行秩即得

σ_min(W_m)≥c(m+2)^(−C)。                                         (Frame)

上界由 (4)–(5) 得到。证明完毕。

### 4.3 精确含义

由 Cauchy–Binet，

Σ_{J⊂{0,…,2D−1}, |J|=D} det(W_m[:,J])²=det(W_mW_mᵀ)。

因此每个窗口至少有一个 D-column minor 的绝对值≥c(m+2)^(−C)。不保证它是 consecutive columns，更不保证它恰为 E_n。

这和已有第三类 Chebyshev 的严格共振反例完全兼容：原 principal Hankel 可奇异，而整个滑动框架仍保持 polynomial condition number。

## 5. 原 moving determinant 的精确角度归约

取同一个实际尺寸 n=3p²+1，充分大时 n≥2D。令 m=n−2D。moving raw columns 是 e_{j,p}=(Λ_p(t^iφ_j))_{i<D}。其最后 D 列组成 E_{n,p}。

已有 whole-cut TV theorem 及固定维 Markov bounds 给

||[e_{m,p},…,e_{n−1,p}]−W_m||≤exp(−c√p)，

允许降低正 c 以吸收 polynomial factors。

原 exact Schur channel 满足

C_p=E_{n,p}−(F_n+δ₁₂)(I+δ₂₂)^(−1)δ₂₁，

故 C_p−E_{n,p}=O(exp(−c√p))。定义

𝓦_p=[e_{n−2D,p},…,e_{n−D−1,p}, C_p]。                            (7)

这是 D×2D 框架，**最后 D 列就是同一个 actual Schur channel**。由 (Frame) 和 Weyl inequality，

n^(−C)≤σ_min(𝓦_p)≤||𝓦_p||≤n^C。                                 (8)

所有 raw entries 的 moment degree≤n+D−2≤2n−2=N；而 C_p 由原 n×n matrix 的精确变换得到。因此本段只读取原允许的 jets，full source 与 finite representative 给出的 𝓦_p 完全相同。

定义 volume 与单个 normalized minor

V_p=√det(𝓦_p𝓦_pᵀ)，  ζ_p=det C_p/V_p。                          (9)

则 log V_p=O(log n)，|ζ_p|≤1，且

Π_p=𝓦_pᵀ(𝓦_p𝓦_pᵀ)^(−1)𝓦_p

是 row space 的 orthogonal projector，其最后 D×D principal block 满足

det((Π_p)₂₂)=ζ_p²。                                               (10)

等价地，|ζ_p| 是此 D-dimensional row space 与“最后 D 个坐标”的 coordinate D-plane 之间各 principal-angle cosines 的乘积。这是精确恒等式，不是 heuristic phase 描述。

分别对 σ=± 使用 (9)，旧稿真实容量账本变成

log|Δ_p^+Δ_p^-|=2n²log(3/2)+log|ζ_{p,+}ζ_{p,−}|+O(nlog n)。       (11)

因此任何抵消 +2n²log(3/2) 的机制，都必须在这两个 **指定坐标投影的角度乘积** 中；周围所有振幅的共同指数塌缩已由 (8) 排除。

## 6. 精确 next lemma 与必要的 near-resonance 尺度

令 baseline W=W_{n−2D}、Q=(WWᵀ)^(−1/2)W，并记其最后 D 列为 Q₂。定义

g_{n,σ}=σ_min(Q₂)∈[0,1]。

这个量是一个明确、固定维、当前 modular baseline 的对象。它可用 §2–§3 的 φ_j(T),q_j(T) 精确表达；不是任意 signed-weight 的 generalized conjecture。

**足够闭合相对传递的 next lemma：** 对两个实际 κ-embeddings，沿 n=3p²+1 证明

g_{n,σ}≥exp(−b√p)，其中 b>0 小于实际 perturbation exponent，

或更强而简单的 g_{n,σ}≥n^(−B)。

由于框架已 polynomial-conditioned，orthogonal projector/normalized frame 的 perturbation 仍是 O(exp(−c√p))；可降 c 取 0<b<c。此下界将传给 (7)，并给 log|det C_{p,σ}|≥−O(√p+log n)，从而不能产生 −cn² 级抵消。

反过来，若 (11) 所需的 quadratic cancellation 真发生，则至少一个 σ 的 |ζ_{p,σ}|≤exp(−n²log(3/2)+O(nlog n))。其最小 principal-angle cosine ≤|ζ_{p,σ}|^(1/D_σ)。由同一稳定性，这迫使对应 baseline g_{n,σ}=O(exp(−c√p))。

**所以 moving source 的必要条件已从模糊的“通道可能小”收紧为：某个实际 baseline row plane 必须在稀疏 prime orders 上，以 exp(−c n^(1/4)) 尺度逼近这个指定的 singular-projection locus。** 当前尚无该近共振的排除或强迫证明。

κ 的代数性只控制 κ；不使 T 的 sign-change roots、Szegő phases 或 cusp connection constants 自动代数。不能据此使用代数相位下界。

## 7. 另一个严格短窗口结论：exact zero gaps，但没有数值下界

写 Δ_k=det(Λ(t^{i+j}))_{0≤i,j<k}，Δ₀=1。若 Δ_k≠0，令 p_k 为 monic、对 degree<k 正交的 polynomial，并置 b_j=Λ(t^jp_k²)。

因为 Σ_{j=0}^D s_jb_j=η(p_k²)>0，第一个非零 b_m 的 index 满足 m≤D。

由 p_k monic 和归纳，b₀=…=b_{m−1}=0 意味着 Λ(p_kt^r)=0 对所有 r<k+m。于是把 degree<k+m+1 的 basis 写成

1,t,…,t^(k−1), p_k,tp_k,…,t^mp_k，

它的 Gram matrix block diagonal；右下 block 为 (b_{i+j})_{0≤i,j≤m}，反对角上皆为 b_m、之前全零。故

Δ_{k+ℓ}=0 (1≤ℓ≤m)，
Δ_{k+m+1}=(-1)^[m(m+1)/2] Δ_k b_m^(m+1)≠0。                     (12)

因此 normal-index gaps≤D+1，即连续 exact zeros 最多 D 个。初始 c₀=c₁=c₂=0,c₃=1 还直接给 Δ₄=1。

这是 baseline 的全阶结论。对 moving source，固定 p 下只要 degrees≤n+O(D)，有

Λ_p(Sf²)=∫f²dη+∫P f²d(ν_p−ν)>0

（power lower envelope 压过 exp(−c√p)），同样的有限范围 gap argument 可用。它只能保证到邻近 order 的下一 normal index，不能保证原 n，也不提供 b_m 的下界。若要改换 order，必须重新给出相应非零算术见证及清分母账本；本稿未做该替换。

## 8. 为什么常见 strong-asymptotic / Nevanlinna 引用还不够

### 8.1 当前对象不属于 fixed-negative-index moment problem

两个 embedding 的真实 ν density 均在某个开区间严格负，也均在某个开区间严格正。对任意 K，在负区间取 K 个 disjoint bump functions，再以 polynomials 在 L²(|ν|) 中逼近，可得到一个 K-dimensional polynomial subspace，使 ∫f²dν 严格负。原 functional 在 t·f 上满足 Λ((tf)²)=∫f²dν。因此原 Hankel negative index 随 n 无界；正指数同理。

有限个 sign changes 不等于有限个 negative squares。SΛ=η 是 polynomial definitizability，不允许把 Λ 直接当成某个固定-index generalized Nevanlinna moment functional。

### 8.2 Fisher–Hartwig 的实际核对

Deift–Its–Krasovsky (2011) 的 Hankel Theorem 1.20 要求严格 |Re β_j|<1/2；本对象的真实 sign flip 对应临界 β=±1/2。其 Remark 1.22 确实讨论边界情形，需合并多个 FH representations，并保留 O(1) correction，不能说该文完全不处理临界值。

此外，该定理的 regular background 需满足 smoothness 条件。本对象 cusp 的 δ^α(logδ)^ℓ 及 reciprocal-log 修正，未被现有稿证明可在抽走有限 pure powers 后留下该类 smooth background。不能仅以“有限变号”直接套定理。即使另证了合用的多项振荡 asymptotic，仍须对当前稀疏 n 及同一指定 normalized minor 控制相消；leading sum 的非零性不能假定。

## 9. 一手文献与证明边界

- NIST DLMF §18.2(iv)、§18.2(vi)：三项递推与 Christoffel–Darboux 标准框架。https://dlmf.nist.gov/18.2 。本稿 (3) 与 Wronskian normalization 在文内独立推导，不依赖 convention 猜测
- P. Deift, A. Its, I. Krasovsky, *Asymptotics of Toeplitz, Hankel, and Toeplitz+Hankel determinants with Fisher–Hartwig singularities*, Ann. Math.174 (2011),1243–1299，Theorem1.20、Remark1.22、Theorem1.13。出版原文：https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p12-p.pdf
- 本稿 (Frame)、(7)–(12) 是从本包已证 baseline 正化、实支撑根与 polynomial envelope 独立推导，不声称是上列文献的直接 corollary

真正还缺的是 §6 的 **当前 modular frame 特定坐标投影、沿 prime orders 的近共振定理**。没有把有限 D、邻近 mixed minor、任意 n 的 limsup 或 fixed-index Nevanlinna 假设冒充这项缺口的解决。
