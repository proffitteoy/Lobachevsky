# 完整 joint Schur 的 top-s 两层分母上界

2026-10-04。与正在证明的带内 Y₀∈im A₀ 定理接合。此处是完整顶部、两个 source 共同使用的矩阵定理；不要求顶部可逆，也不要求最后 radical 单位。

## 1. DVR 定理

设 O 是 DVR，uniformizer π，A∈Mat_d(O) 在分式域可逆，其 Smith 指数为 h₁≥…≥h_d≥0。设 C∈Mat_s(O)、X∈Mat_(s×d)(O)、Y∈Mat_(d×s)(O)，整数 a,b≥0，并令

b_aux=π^(−bs) det(C−π^(2a)X A⁻¹Y)。

则

max(0,−ν(b_aux)) ≤ bs+Σ_(j=1)^(min(s,d)) max(h_j−2a,0)。       (1)

尤其只能付**全部 source 合并以后最大的 s 个**剩余 Smith 档，不必付 d 个方向的总正质量，也不应分别对每个 source 各取 s。

### 证明

用 O 上左右单位矩阵把 A 化成 diag(π^h_j)，把相应变换吸收到 X、Y。这些矩阵仍整。

展开 det(C+UV)。每个项由 C 的一个 complementary minor、U 的 t 阶 minor、V 的 t 阶 minor 组成，0≤t≤s；C 不必可逆。对 U=−X diag(π^(2a−h_j))，其任一 t 阶 minor 使用至多 t 个不同 Smith 列，负 valuation 不超过对应 max(h_j−2a,0) 之和。所有 complementary minors 与 Y minors 都整。

所有项的 valuation 因而至少为最大的 min(s,d) 个正数之和的负值；求和只可能提高 valuation。最后乘 π^(−bs) 即得 (1)。没有使用 detC、C⁻¹ 或任何 period-row 压缩假设。

该一般矩阵 bound 是 sharp：把选中 t 个负档直接作为一个对角子块，令 C 在其补块为单位、在该 t 块为零，X,Y 选相应坐标，便得到等号。所以进一步改进必须用实际配对，而不能仅凭尺寸或 Smith 数据。

## 2. 从真实 boundary image 到两个 p 因子

在本研究的 unramified p 处，令 A_i=p²D_i、Y_i=p²E_i、C=p²Σ_i w_iB_i⁰。假设所有矩阵整、w_i整，并已证明 Y_i modp∈im(A_i modp)。由于 A_i 对称，选择整 Z_i 使

Y_i−A_iZ_i=pY_i′。

在完整 bordered matrix 中同时执行对应的 boundary 行列变换。顶部变成

C′=C−Σ_i w_i(Z_iᵀY_i+Y_iᵀZ_i−Z_iᵀA_iZ_i)，

仍在 O 内；上下 cross 都含 p。因此同一个原始 Schur 矩阵满足

p²Σ_iw_iT_i=C′−p² X A⁻¹Y，

其中 A=⊕_i A_i，Y=stack(Y_i′)，X=[w_i(Y_i′)ᵀ]。

不用开平方 w_i，也不把各 source 的边界拆成独立辅助数。所有原顶部 B_i⁰ 均在 C′ 中保留。应用 (1)（a1、b2）得到

vden_𝔭(b_q) ≤ 2s+Σ_(j=1)^s max(h_j^joint−2,0)。                   (2)

这里 h^joint 是所有实际 p²D_i 的 Smith 指数合并降序，不是低层任意 lift 的 Smith 指数。它包含两源内全部真实的 numerator/reference 素数效应。

## 3. 与两维 basecase 的区别

在 p=12k+1 basecase，第二单位层消元后又证明一次 cross 消失，剩余内部写成 p²Ĥ，cross 是 p²J。于是那里的有效指数是 Ĥ 自身的 ĥ_j，得到额外上界

2s+Σ_j max(ĥ_j−2,0)。

不可把 ĥ_j 与 (2) 的整体 h_j 混为一谈：整体剩余档是 2+ĥ_j。basecase 因实际额外 cross 消失，又比只用第一次 image 条件多获得两层。

## 4. 全素数拼接及当前未证部分

在任一已完整核验上述 image 条件的素数带，对原全素数 denominator 理想 I₀=C_top·Fitt₀(V_vis)，把对应素理想指数替成

min{ν_𝔭(I₀), 2s+Σ_(j=1)^s max(h_j^joint−2,0)}。

在所有其它素理想原样保留 I₀，包括小素数、ramified primes、reference/new primes。由逐 DVR 整性，这给合法的全素数 upper，没有以一个素数带代替全球费用。

本文没有给最大 s 个剩余 Smith 档的数值二次率上界，也没有宣布预算超过 CJ。它使剩余待证量严格从全部内部正质量，缩成了完整共同边界最多能使用的 s 个最高档；进一步的实际约消仍须使用 C′、X、Y 的真实结构。
