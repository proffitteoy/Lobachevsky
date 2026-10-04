# 保持 R 的切向导数：单密度、双反射 sector 的真实新族

2026-10-04。本文构造一个不同于旧 plus/minus 的实际内部空间。它只使用原 α=1/6 密度，不引入 α=5/6 的第二密度。通过 δ=X∂X−Y∂Y，旧 minus 反射后多出的四阶 degree 障碍被移除。两 sector 在同一 matched prime 类上同时取得真实两层因子。当前完整安全上界是 335.9304278563 k²，尚未优于已审旧族 318.1115480588，更未达到 CJ。本文不把新族的局部因子用于旧辅助数。

## 1. 构造与原周期

固定 k≥2，N=2k，α=1/6，X=x^6，Y=y^6，t=XY，R=1+t，δ=X∂X−Y∂Y。原生 plus trial 为

P_j=(1−t)^(2j) Legendre_(2j)((X−Y)/(1−t))
    · Jacobi_(N−2j)^(4j+1,α−1)(2t−1),  0≤j≤k。

记其模 R 的真实 symmetric boundary 代表为 B_j=λ_j β_j，β_0=1，β_j 对 S_j=X^(2j)+Y^(2j) 为首项1的三角基。令 g_j=B_j−P_j∈R Q[X,Y]。

新内部列取

(g_0,…,g_k; δg_1,…,δg_k)。                                      (1)

δR=0，所以 δg_j=R δ(g_j/R)。其 boundary 为 δB_j；写

β_j^−=δβ_j/(2j)， μ_j=2j λ_j，

则 β_j^− 对 A_j=X^(2j)−Y^(2j) 为首项1的三角基，δg_j=μ_jβ_j^−−δP_j。全部 (1) 的每变量次数≤N，其除 R 后的次数≤N−1。

仍用原交换对称、两实嵌入全正的 N12 signed density ρ_q。因此 symmetric 与 antisymmetric 两 sector 在真实 Gram 中严格正交；完整 boundary 是同一个 2k+1 维原 period boundary。所有 cross 和 internal moments 因 R 整除而是代数数。boundary 的唯一非代数部分仍为 ξ_q J；没有新增一阶 period，也没有改动目标关系。

## 2. 独立性及小阶例外

这里不能仅凭 δβ_j 独立就断言 δg_j 独立。设 plus correction span 中 g=B−P 且 δg=0，则 g 是 t 的多项式。令

A_α=D_(α,X)+D_(α,Y)+λ_N(X+Y)，
D_(α,X)=X(1−X²)∂²+[α−(α+2)X²]∂，
λ_N=N(N+α+1)。

A_αP=0，故 A_αB=A_αg=(X+Y)H(t)。写 B=b_0+F(X)+F(Y)，F 偶且 F(0)=0。对上式作 ∂XY，有

λ_N(F′(X)+F′(Y))=(X+Y)(2H′(t)+tH″(t))。

比较最高 (X−Y)² 次数，迫 F 只有二次项。再把 B=b_0+b_1(X²+Y²) 代回 A_αB 比较，得到

b_1(λ_N−2α−6)=0，
λ_N−2α−6=(N−2)(N+α+3)。

k≥2 时此数非零，所以 b_1=0；P 随即是 radial eigenpolynomial，恰为 P_0 的倍数。因此 δ 在 plus correction span 的核恰是 Qg_0，(1) 全部独立。

k=1 不能包含在此定理内：g_1=R(t+3)/2 是 radial，δg_1=0。渐近族直接取 k≥2。

模 p 的 ambient saturation 不是本节无条件推论。尤其 k=2,r=1,p=43 时 λ_N−2α−6≡0，δg_1 可在模 p 退化。后面的原始自由列格共同因子不要求 ambient saturation，故这一有限例外不影响结论。

## 3. 解析衰减与完整 wedge 上界

已审 native plus 的 sup 范数至多 poly(k)。Markov 不等式给 δP_j 的 sup 也至多 poly(k)。归一化 μ_j 与 λ_j 只差 2j，故两 sector 的全部 normalizer 满足

Σ log λ_j + Σ_(j=1)^k log μ_j=(CJ/2)k²+O(k log k)，
CJ=8log2+2π。

因此 ξ_q=0 时，真实 Schur determinant b_δ 指定嵌入满足

log b_δ≤−CJ k²+O_q(k log k)。                                    (2)

其他实嵌入继续由真实正 Gram/Schur 比较控制。boundary 换基相对原 B 的 determinant 仍是 2^k 的绝对值；新 anti 三角基没有指数规模的额外 determinant。

完整 raw 内部 wedge 上界也保留。若 β_j=Σ_l≤j a_lj S_l，则 β_j^−=Σ_l≤j (l/j)a_lj A_l；其逆三角系数相对 plus 只多 ≤k 的因子。已审 Legendre/Cauchy tail 比较因此仍使所有归一化 error 列在完整 boundary Gram 逆范数下仅为 poly(k)。于是

log|Norm det D_raw,δ|≤(2CJ−8log2)k²+O_q(k log k)。                 (3)

这里 (3) 只主张上界；不借用旧 minus 的逆恢复等式来断言新族已经有相同的精确率。

## 4. 全局整化与第一层 F

给 g_j 和 δg_j 使用同一个 plus 列 clearer

c_j=2^(2j)·6^(N−2j)·2^v2((N−2j)!)·3^v3((N−2j)!)。

δ 在整数单项式基中作用为整数对角，所以 c_j δg_j 整；不增加任何新的素数分母。plus 用 j=0..k，anti 用 j=1..k，因此

Σ m=2k²， Σ angular(2j)=2k(k+1)，
Σ log c_j=2log(24√3)k²+O(k log k)。                              (4)

原 top clearer C_k 和 bottom ell_k 逐项适用：每变量 degree 未升高，density 未改变。完整同一辅助数仍严格写成

b_δ=Z_δ/[C_k det(ell_k D_int,δ)]，
log C_k=60k²+o(k²)， s log ell_k=96k²+o(k²)。                    (5)

把 (3)(4)(5) 合并，未经高带约消的全素数上界是

[312+2CJ−8log2+8log(24√3)]k²+o_q(k²)。                           (6)

第一层 F 在新族重新证明。令 n=floor(p/6)、r=4k−n，处于 18k+O(1)<p≤24k+O(1) 的高带。plus 的 canonical 精确 low physical 子空间 h≥r+1 维数为 k−r；δ 的核只有 radial h=0，所以其像在 anti 中仍有维数 k−r，且 δ 不增加 physical degree。二者均无 double-pole pairing。

在每个 DVR 上以 high physical coefficient 的 kernel 选自由直和基，得到原完整 Z_δ 和 U_δ 的因子 p^(2(k−r))。与旧第一层指数仅差 O(1)/prime，故仍有 log F_δ=6k²+o(k²)，Norm 省 12k²。这里只使用 raw 自由列格的 kernel，不要求 canonical 坐标或 ambient correction 格模 p 饱和。

## 5. 同一 matched 半类上两个 sector 的真实两层约消

当 p≡1 mod6，n=(p−1)/6，r=4k−n，置

D=N−r−1， L=k−floor(r/2)。

已审 Jacobi 反射对原始 j=0..L−1 给 P_j mod p 每变量 degree≤D。真实 boundary 取余保持此界，所以 f_j=g_j/R mod p 每变量 degree≤D−1=N−r−2。

由于 δR=0 且 δ 不增每变量次数，anti 原始列 δf_j，j=1..L−1，满足完全相同的零 strip 条件。因此有 L 条 plus 低列和 L−1 条 anti 低列。

对这些实际列，在两个 sector 内分别成立

D_LL∈O_p， D_LH∈p^−1 O_p， E_L∈O_p。

这里 low-high 的 single-pole lift 全部保留。原完整清整 block 的低行提出 p 后，保留全部 active top 与所有 internal 行；相应低列在 residue 中全零。于是每条 low 列再给一层共同 p 因子。因此

p^(2L) 作用于 plus， p^(2L−2) 作用于 anti，
p^(4L−2) | gcd(Z_δ,C_k U_δ)。                                  (7)

两 sector 的真实 D 正交，故可在同一个 full block 合并；(7) 不是两个不同辅助数的因子相乘。无需 H0 或原 top residue 可逆。

相对于第4节的第一层 2(k−r)，新增指数为

(4L−2)−2(k−r)=2k+2(r mod2)−2。

只在 p≡1 mod6 的半类 prime 上使用。模6 PNT 给新增 rational log factor 6k²+o(k²)，其 Norm 收益为12k²。

## 6. 当前全素数预算及准确范围

由 (6) 减去第一层 Norm12 和新增 Norm12，得到

logNorm den(b_δ)
≤[288+2CJ−8log2+8log(24√3)]k²+o_q(k²)
=335.9304278562947… k²+o_q(k²)。                                (8)

(8) 保留全部小素数、2/3、所有 detD 新 numerator primes 和完整 top。它说明可以在原单密度内同时修复两 sector 的反射 degree；不声称已经解决真正 regular lower border 的共同约消。

原 native scalar 与 whole-wedge 因子没有在 (8) 中自动搬来：anti 已变成 δg，任何额外扣除必须在这套新实际格中重证。即使这些改进可转移，也不能据此删除 (5) 的 moment integer lattice 费用。
