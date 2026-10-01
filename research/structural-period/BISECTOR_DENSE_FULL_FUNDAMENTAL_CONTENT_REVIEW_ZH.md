# 完整 fundamental matrix 与全素数 content：独立复核

结论：PASS（冻结版本及明确范围）。2026-10-01。

源 BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_ZH.md SHA256：c72fadbc241c2d182401e4fa2a3c115c77d87418d7991b578b04bc98413bc3bc。
支持脚本 check_dense_full_fundamental.py SHA256：6cb0410e449e745abb2b4c99e60033204fc7eb8531170773b06fe78cb712fcfd。
脚本导入已审 check_dense_five_state_transfer.py，SHA256 ebb6f8eed5029b92457850a72a531b8a3a6adc7e9965660a4615dc3fd79f8a65。

## 1. 完整 simple-pole state

partial fraction 的 simple-pole 求和给 Q Li₁ 与所写负 harmonic tail，integer polynomial part 的 Abel 求和为正号。degree≤3，故只需 Li_0,…,Li_−3，分母至多 (1−z)^4。此处 Li₁ proper series 在 z≠1 的 Dirichlet/Abel 意义合法，不能删去有限 tail 或 polynomial part。

实际 Shift certificate 对不微分的 functional 给 (ρ^−1−1)Σ(ρz)^k S(k)−zS(1)。前置零启动证明中的两个初始 S 都有 double zero，其后亦保持；因此这里确有 S(1)=0，而非仅由一般 S′(1)=0 作错误推断。所有中间 rational functions 的 polynomial parts 有固定有限次数，Abel 极限存在。故 SAME 实际24步 moment matrix 传递 F、Q、完整 C；无需引入另一 angular Casoratian。

实 gauge S 与既审 parity 使 transfer 在 K 中，因此 C、B 的共轭列也由同一实 matrix 传递。Y_N 的四个代数余项列仅由 finite harmonic sums 与 rational polynomial tails 定义；对这些代数数取共轭合法。没有对原未知 Ξ 关系取共轭，也没有加入 Li₁ 的未知关系。

## 2. 全部初始坐标和 determinant

N=0 时 R_j=t^(j−1)。simple state 的 C 为 (0,Li_0,Li_−1,Li_−2,Li_−3)，double derivative 的 B 为 (0,0,−Li_0,−2Li_−1,−3Li_−2)。逐项施加 S、Re、ℓ 得到原文全部五行，包括 odd-coordinate 的 δ 符号。

已独立精确展开初始5×5 determinant，结果为 1/[V⁴(4−V)²]。M≥3 的 primitive angle 使0<V<4，因此实际 Y_0 可逆。transfer product 的 determinant 给 W_N⁴，W_0=1，遂得到全部 N 的 FundDet。不是凭五个抽象解的存在猜 determinant。

## 3. 所有列、product 与 inverse 的分母

W 列在 Z[X] 中。C 的 harmonic 分母由 L_(4N) 清除，B 的由其平方清除；polynomial tails 的 (1−z)^4、odd normalization/projection 至多 δ²、Re 的2全部被固定 C_M=2Φ_M(1)^4 Φ_(M/gcd(M,2))(1)^2 清除。固定 q 分母另清。所有 embeddings 使用同一个整数。

Y_N Y_0^−1 的 forward entries 因此由固定整数乘 L² 清除。inverse 的每个 cofactor 最多包含两列 L 和两列 L²，故 L⁶ 足够；再除 FundDet 给 W_N⁴ L⁶ 的 clearing，V⁴(4−V)² 为整数而非新增分母。前后乘固定 Y_0 不影响 N 方向的指数。

审查期间修正了 residue-bound 的一句理由：两个 off-center binomial factors 本身一增一减，其乘积才是对称 log-concave；再乘 binom(4N,j)，最大在2N。显示上界与 rate 不变。polynomial tails 的系数也受同一 residue bound 乘 N 的固定幂控制：对 proper R=Σa_k/(t+k)，乘 degree≤4 polynomial 后的商系数是有限个 Σa_k(−k)^r，r 有固定上界。因此未遗漏一个可能具有更大指数的 long-division 系数。

得到 α=2w 的 Y_N 与 forward-product 粗界；四阶 cofactors 除 W_N⁴ 给 inverse rate4w。这里是实际 entry bound，不是单凭 determinant 平衡推断。

## 4. Integral ideal 的方向与 primitive normalization

列清除后的 Z_N integral。对选定的第0、4列作 Laplace 展开，detZ_N 属于其二阶 minors ideal J_N。因此 (detZ_N)⊂J_N，即 J_N divides(detZ_N)。乘 algebraic integer V⁴(4−V)² 后得到所写更大的 principal integer ideal bound，方向正确。

非固定 prime 处 J_N valuation=e·2ℓ_p+d_𝔭。与 principal bound 比较，得到 −2eℓ_p≤d_𝔭≤4e v_p(W_N)+4eℓ_p；固定 primes 的 C_M、V、4−V 常数须保留。balanced factorial 的 valuation 每个 p-power 层有界，故 v_p(W_N)=O(log_p N)。L_(4N) 的 log rate 为4，得到4w+24。

R_N/g_N 的 integer residues 写成同一 monic denominator 后，其 proper numerator 为 integer polynomial；乘 centered moments 后继续 monic division，所以同一 clearing 对五列共同 primitive normalization 成立。det 因此除 g_N⁵，pair minors 除 g_N²。重新对 integral barZ 展开，得到 PrimitiveBound。右端 rational number 等于 integral det(barZ) 乘 V⁴(4−V)²，故在 O_K∩Q=Z；这是合法 integral principal ideal，未把一个任意有理分式当成整数。

独立按已审 γ=π−4π/√3−2log2+6log3 核算：
4w−5γ+24=39.362644645846623…；2w−γ=9.3189841742358457…。norm 界的 h 因子与五列共同 normalization 一致。它是 ideal norm 的上界，不是精确 content rate 或 Bezout height。

## 5. 同一个原 q 的 scalar 检查

inverse 的第0、4行分别 dual 于 W 和 D，故所写 b_N 对实际 real auxiliary 的作用精确为 Ξ(θ_a)+1/(V_a W_N⁴)。所有列及 rows 都按原实 embeddings 相容定义，求和必须保留同一 q_aν_a。得到 Ξ_q+S₀(q)/W_N⁴，没有投影或重新选择原关系。

非零 S₀(q) 使用前置已审 cotangent-independence 结论；它是固定代数数。只有在指定原假设 Ξ_q=0 后，才识别辅助量为此代数数除 W_N⁴，并对这个代数数取 norm。实际 denominator ideal 的 norm 为 W_N^(4h) 乘有正上下界的固定因子；其 numerator 的固定 primes 只能带来固定 valuation 的抵消。乘全部 embeddings 的绝对值，清分母后的非零 norm 因此保持固定正上下界，不能趋零。这里没有遗漏指数 saving，也没有用未知 period 的其它 embeddings。

## 6. 可运行检查与范围

已运行支持脚本，N=0,…,4 的实际 C/B 完整代数列与 FundDet 均 PASS。脚本直接 monic division 保留 polynomial tails，并以 z→1/z 实现形式共轭；z=2 仅用于 rational identity 检查。一般 transfer、实下降及 integral ideal 论证均已单独核验，未用这些有限点代替证明。

批准真实五列 fundamental matrix、所示全素数共同 minor ideal 上界、actual product/inverse 粗界和 neutral 同-q norm 测试。尚未得到 sharp scalar/cofactor denominator、全域优良 scalar isolation、赢的 norm balance 或原无限定理。
