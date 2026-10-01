# 异常 Pearson–Cauchy 与中心 Cartier 的独立审读

2026-10-01。结论：下列冻结数学文本通过；审读发现的一个实际 Schur 范围缺口已在冻结前修正。通过范围是同一原 family 的全参数恒等式、正确条件下的 actual A₁ 压缩以及 observability；不是 growing-D 秩定理或正 Smith 内容结论。

## 1. 审读对象与来源指纹

- `BROWN_ANOMALOUS_PEARSON_CAUCHY_ZH.md`：`8cf62d512343f5f9ee0d8df19417c8ba154f563b1b6bedbf0725e79783762241`
- `BROWN_CENTERED_CARTIER_PRIMITIVE_ANGLES_ZH.md`：`c51e92a499b86333e08e12ba3fb47848a98c48344e6a9026851a877779144d25`
- 异常 Pearson 独立恒等式证书（源指纹）：`fe51cbff4b1290b1fc5a7f74822bfa728b7344a91442b3a535708e793a92dd8d`
- 中心 Cartier 独立恒等式证书（源指纹）：`169fa29a02041d31a18ec1bfcbc518bf1ddd835e1742269d6aa85cb1497e2977`
- 编译前件 Pearson／carry 前稿（未整体审定，原文件仅作来源指纹）：`9a02380743b46a0748427bad95ebd35d08c9380a43a19c69b9cb9807d9164229`

核对同对象的已审来源：

- `BROWN_SIGNED_TARGET_MATRIX_ZH.md`：`32dcb253e3eb0742b6fe22140a2ef89a54205aaf04423e54477667aa74f9b2ca`，原 R=x²+y²、V=4H_L²/(1−R)²、L=M/gcd(M,2)、本原上半圆角、原 qν 组合及 β。
- `BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md`：`cc1e9a56f926570e7c4fc8a839150dba1c30b4bc854541f2f23a5d3007a19420`，完整 p²A 首层、b=p 真正边界值、中央二项式 Hankel factorial 公式。
- `BROWN_PERIOD_STACK_CONTENT_ZH.md`：`703faa62533cce15c0aa6ec82fab292e2e4c6d80d9a87bf30a79c9cac657a14d`，同一 prime 窗口、大 shift、p²A≡γ_pB 及 joint stack Schur。
- `BROWN_RADICAL_LIFT_ZH.md`：`7b90d711a10d61d0196f4809a72bc6dd441812f50dd2408bc219941ced92575e`，饱和 low radical 与单位补块。

这里“原 family”严格指以上已审 Brown 框架下构造的 signed full-grid family；不是声称 Brown 原论文直接给出了其有限域秩结论。

## 2. 唯一须修正的数学范围

初读异常稿 §5 只写 matching 饱和，遗漏 γ_p 为单位。若 γ_p=0，则 C=p²A 的整个 reduction 为零；B 的 radical Z 不能被当作 C 的完整 kernel，压缩的秩也不能直接称为全部 r₁。

作者接受并修正：现 §5 在公式 (5) 前明确加入 γ_p 单位，之后明确排除 γ_p=0 时的完整 first-Schur 解读。审读重新读取修正后的上述 SHA-256 文本。实际 moment 公式 (1)–(4) 不需要 γ_p 单位；条件只影响将 Z 压缩认定为整个实际第一剩余层。

中心 Cartier 稿沿用其 §1 所指 growing 稿的 actual Schur 条件；其“加上 γ_pK′₀ 后限制到 Z 得 A₁”应且只能在相同 γ_p 单位和饱和条件下理解。不能单独从其简写撤销这些前提。

## 3. 辅助 E 与全部窗口检查

写 N_j=J+j。原窗口与 p 奇给 aD≤s≤(a+1)D−1，因此 d_j=s−aj≥0。E 包含原 low 指标，但不把 E 当作原整数格。

任意 E 乘积有 h≤d_j+d_l=p−1−an，故 b≤p−1。大 shift 给 Ln≥2LJ≥p；又 m=b+2n≤p−1+2n<2p−1。所有这些辅助 moments 在同一完整 high-pole 首层适用范围内，pA 可约化。越界一次的 m=p+2n<2p 也合法，未利用原 grid 范围之外未控制的高极点。p>2a(J+D)≥10D 确保 p≥11，故此扩大空间所需 p²>2m+2 亦直接成立。

ψ 的各 j 块按 R 次数递增为对角元 1 的三角变基，整数可逆。特征零直接微分给

Tψ=(e−LN_j−i)ψ+(p/2)(R−1)ψ。

因此“模 p 保持 E”不是可在 pA 中删去误差的理由。

## 4. 完整 p-adic edge anomaly 的符号与系数

由原 scalar Pearson 逐单项式得到 A(Tf,g)+A(f,Tg)=−H_q(fg)/2。代入上述特征零式，先乘 p 后，两个 p/2 项准确合成

(λ_u+λ_v)pA(ψ_u,ψ_v)+p²A((R−1)ψ_uψ_v)=−pH_q(ψ_uψ_v)/2。

ψ_uψ_v 的 R 最高次为 d_j+d_l，系数 ε_uε_v。乘 R−1 后唯一 b=p 项的系数仍为 ε_uε_v，其余项 b<p，p²A reduction 为零。已审真正边界值为 γ_p binom(2n,n)，因此异常项恰为 +γ_p ε_uε_v binom(2n,n)。没有少一半、额外 4 因子，亦没有错把 p·pA 在边界约化为零。

这证明实际 (2)，而不是给齐次解任意补常数。

## 5. 非共振和通道分解

λ_u+λ_v=p−1−[L(2J+j+l)+i+k]。方括号在 [p,2p−2] 内，所以该和在 [−p+1,−1] 内。每个 Sylvester 分母均为单位，包括 L=4 与最小 D；没有遗漏共振窗。由此逐项唯一解为源 (3)。

每个 b_(θ,u) 次数≤d_j+a(J+j)=e。中心 Cartier 把 pH 的 pairing 写成 [x^e] 系数，故反对角通道 Gram 正确。edge 是大小 D+1、起点 n₀=2J 的中央二项式 Hankel；其 factorial 参数最大不超过 4J+4D=t_max<p，γ_p 单位时确实可逆。总通道数为 r(e+1)+D+1，固定 J/D 时 O(D)。逐项除以 λ_u+λ_v 不保 rank，正文正确保留此区别。

## 6. Actual A₁ 而非替代 Gram

在 γ_p 单位且匹配饱和时，Z 是 C reduction 的完整饱和 kernel 基，并支撑在原 low。将 Z 补成局部整数幺模基，C 的交叉块含 p，kernel 主块等于 pZᵗUZ。单位补块的 Schur 修正从 p² 开始，除 p 再模 p 后消失。因此 (T_low Z)ᵗU_E(T_low Z) 正是实际第一剩余 −1 层，rank 给 r₁。原 B 剩余输出仍含 p，不额外提供该层单位行。这个论证既未替换原 Γ，也未推断残余零空间的 λ=0 或正 λ。

## 7. Observability 的独立核查

同一特征值等价于整数 k=i+Lj 相同，因为 0≤k≤s+2D<p，无额外模 p 碰撞。对固定 k，ψ 的实际边界限制等于共同非零有理因子乘

[Pθ(R)(1−R)²/R^L]^j。

端点展开给 Pθ(1)=4L²sin²θ/αθ²。窗口使 p>L；本原角及 p∤2M 使 sin²θ、αθ 在该处为单位。因此 Pθ 非零，Yθ 非零且在 R=1 为零，故非恒定。有限常数域上的非恒定有理函数是超越元，不同 Yθ^j 在常数域上线性独立。Wθ 保存整个 degree≤e 多项式，于是对每个 Λ-eigenspace 单射。不同特征值的 Vandermonde 进一步给观测矩阵满列 rank。

这不推出 U_E 或 Z 压缩非退化。正文 F₇ 例可直接核查：det Q=−1≠0，λ 和为 2、3、4，解 U 为全 1 矩阵而 rank=1。它仅为逻辑反例，没有冒充 actual primitive family 的反例。

## 8. 中心 Cartier、本原角与文献界限

对 degree≤2p−2 多项式，平移中会影响 [v^(p−1)] 的高次二项式系数 binom(j,p−1) 在 p≤j≤2p−2 时皆为零。平移到 v−1/2，再取偶次数，即得 αθ^e[x^e]f(βθ+x)。全证明在任意剩余域成立，不把 αθ^e 偷换成 Legendre 符号。

所有 low 被提取多项式的 R-degree≤p−s≤p−1，所以 degree 条件合法。原 forcing 的截断二项式和与 growing 稿 (4.2) 一致，未删去 γ_pK′₀。

真正 L=4 强制 M=8，本原上半圆角为 π/4、3π/4。两者 ζ⁴=−1，直接原弦展开确给 Pθ(R)=4(R−ρ)²、ρ=3±2√2。不能用 M=4 的 π/2 弦配 L=4 来代表此 family。两份附证书均实际运行通过；其有限检查仅作独立恒等式的 sanity check，未被用作全参数 rank 证据。

核读 Helmke–Fuhrmann 原文 https://math.bgu.ac.il/~paf/bezoutians.pdf：§2 Theorem 2.1 是任意域的 cyclic scalar polynomial model 及 gcd/kernel 结论；§3 Theorem 3.2 是 Bezoutian 与 p(S_q) 的矩阵识别。当前 Λ 有重复谱、Z 一般不为 Λ 不变子空间，尚无合适 matrix-valued 模型识别。正文不将该 scalar 定理套用为当前 determinant 证明，文献范围判断正确。

## 9. 审定结论

上述冻结文本的实质进展是：原 moments 的完整异常 Pearson–Cauchy 表达、原弦中心 Cartier 表达、条件明确的 actual A₁ 压缩和每个本原角的 observability。仍缺全参数切向有限域独立性、actual compression 的 rank profile 及后续 Schur。没有得到新的 full-stack 正 Smith 内容定理或主猜想结论。

## 10. 前置依赖的明确补充

2026-10-01。没有整体审定 Pearson／carry 前稿（未整体审定，原文件仅作来源指纹）。本轮实际使用的Pearson完整边界、顶点极限、弦多项式整性、low/edge carry、完整有限和、饱和radical和actual A₁识别，已在独立补充 `BROWN_VERIFIED_PEARSON_A1_PREREQUISITES_ZH.md` 逐项完整证明，SHA-256 `ce6b779ea2337dc33eb9ec40ff1be6f51583608f89ed4bdf56a6cd13b46afb43`。该补充仅依赖已审原family、完整首层与Hankel事实，关闭本轮实际前置依赖；不提升未使用的前稿其它断言。
