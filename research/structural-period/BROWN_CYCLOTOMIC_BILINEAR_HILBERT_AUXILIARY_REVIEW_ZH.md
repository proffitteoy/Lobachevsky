# Ordinary-Hilbert bilinear auxiliary：独立复核

2026-10-01。结论：通过，正文无需修改。

被审文件：`BROWN_CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_ZH.md`。
SHA256：`5361dfbd673defd0b0f5a49f6cfe6393d8efc0dc36db7c76704d35c68070a884`。

## 1. Actual bilinear matrix、原 period 与误差

四种 row/column 配对分别给原 Ξ_q、∫(−log y)y^j=(j+1)^−2、∫Q_q y^i 和 ∫F y^(i+j)。完整原 q_aν_a 权重留在 Q_q 中，degQ_q≤d−2。故正文 (1) 的 corner、两种 cross rows、C 及 A 的零 corner 均正确，未增添其他 period。

F=Φ_M 在 [0,1] 严格正，所以 C 是正定有理矩阵。但整个 G 是非对称 bilinear pairing，正文没有据此宣称 G 正定。以 Fdy 作内积，f=−log y/F、g=Q_q/F，P 为 degree<D 的正交投影，有 Ξ_q=〈f,g〉、a_D=〈Pf,Pg〉；两种混合误差因正交性消失，得到 (2)。

f∈L²(Fdy)，但并非端点解析；这里只对解析的 g 逼近。故 Cauchy–Schwarz 给 O(ρ^−D)，不是此前 Gram 平方误差的 O(ρ^−2D)。每个 embedding 的 Qσ 仍是固定多项式，F 不变，完全相同的估计适用。本文没有证明误差对无关系的任意 q 均非零；其实际用途是在原 Ξ_q=0 时，用随后 a_D≠0 得非零辅助数。

## 2. Weighted equivariance 与 imprimitive character 因子

σ_g(ν_a)=sin(2πga/M)/sin(2πg/M)=ε(g,a)ν_((ga)^+)/ν_g。F 不变，而二次分母被送至 (ga)^+ 对应分母。C、v_f、积分 moment 运算均有理，所以同一恒等式严格传到代数 a_D(a)，给 (4)。乘 ν_g 后，其极限为独立定义的 Cl₂(2πga/M)/sin(2π/M)。

取 signed inverse 列代表只是置换和符号变化；随后是奇函数空间上的 convolution。用全部 units 写 Fourier eigenvalue 时有恰好 1/2，因为每对 ±u 贡献相同。这说明正文 λχ 前的 1/[2sin(2π/M)] 正确。

独立重推全部 imprimitive 因子：置 M=ft，χ* 为 conductor f 的 primitive odd character，E 为 p|M、p∤f 的不同素数集合。对 b|∏_(p∈E)p 作 inclusion–exclusion；令 u=bv，获得 μ(b)barχ*(b) 倍的模 M/b 全 lift sum。每个模 f 类有 t/b 个 lift，Li₂ 的 root-of-unity distribution 将其和变为 (b/t)Li₂(ζ_f^a)。因此总和准确为

(f/M)τ(barχ*)L(2,χ*)·Σ_b μ(b)b barχ*(b)
=(f/M)τ(barχ*)L(2,χ*)∏_(p∈E)(1−p barχ*(p))。

这也覆盖 M 与 f 共享素数但具有更高 prime powers 的情况：它们进入 f/M，不另加一个错误的 Euler 因子。odd parity 把 Li₂ sum 变为 i 倍 Clausen sum，得到正文 (6) 的全部常数和方向。

已核读 DLMF §27.10 的 primitive Gauss sum 分离公式及 |τ|²=f：
https://dlmf.nist.gov/27.10

L(2,χ*) 的 Euler product 绝对收敛且每项非零，其 logarithm 绝对收敛；故整体非零。每个附加因子中 |pχ*(p)|=p>1，也非零。于是所有 odd-character eigenvalues 非零，R 可逆。

## 3. Eventually Q-basis 的准确含义

有限 r×r weighted embedding matrix逐项收敛到可逆 R，故从某个 D₀(M) 起其 determinant 永不为零。所有 ν_g 非零，去掉 row weights 后仍可逆。因此 r 个代数数 a_D(a) 对 Q 线性独立，组成 K 的 Q-basis。这个 D₀ 对全部 rational q 统一，不依赖某一方向。

这里只对有限 D 的代数数应用 σ。不能把原单行 numerical relation Σq_aΞ_a=0 共轭成 r 行关系；本文明确排除了这个错误。因此 regulator determinant 的非零性没有被偷换成原 scalar period 的 Q-independence。

对非零 rational q、D≥D₀，a_D(q)≠0。若 designated Ξ_q=0，则 s=−a_D(q) 是实际非零指数小代数数。其他 embeddings 的 σ(s) 与它们各自的真实积分比较，均有界；至少一个关系嵌入给 Norm(s) 的 O(ρ^−D) 上界，不预设其他 Ξσ 为零。

## 4. 非对称 inverse row 与 exact ideal

A=[[0,v_fᵗ],[v_g,C]] 的 Schur scalar 是 s=−v_fᵗC^−1v_g。其 inverse 首行恰为 s^−1(1,−v_fᵗC^−1)，所以相关 vector 是 z_f=C^−T v_f，而不是 C^−1v_g。C 对称使 z_f=C^−1v_f，且它完全有理、与 q 无关。

相对 covolume 约定明确。沿已审 Dedekind 有限模证明，AΓ⊂O_K^(D+1) 的 quotient 由 O_K+s^−1O_K+Σs^−1(z_f)_iO_K 产生，准确得到 (8)。这保留全部 prime ideals 和共轭费用，不需要 PID，也不靠猜测共同内容。

## 5. 固定尺寸 complementary block

B 的第 j 列是相应 basis 多项式的 monomial coefficients；各列首项次数依次为 0,…,N−1、首项系数为 1，所以 B 整数 unitriangular、det B=1。H_N 的 Cauchy inverse 直接给正文整数公式，故 T=(H_NB)^−1=B^−1H_N^−1 整数。

在 H_NB 中，C 正是前 D 行、后 D 列的 minor；其互补 inverse minor 准确为 T 的前 d 行、后 d 列，即 P_D。Jacobi identity 给 detP_D=±detC/detH_N≠0。

更明确地，将 T 按行尺寸 d,D、列尺寸 D,d 分块为 [[T₁₁,P_D],[T₂₁,T₂₂]]，则

C^−1=T₂₁−T₂₂P_D^−1T₁₁。

所有 T entries 为整数，故 detP_D 清除 C^−1 的全部分母。这是全可逆矩阵的精确分块恒等式，没有声称任意压缩都保持 Smith 信息。

## 6. Log projection、两个 LCM 与固定 q 费用

取 shifted Legendre L_n(y)=P_n(2y−1)。Rodrigues 公式给 L_n∈Z[y]，其 norm 为 1/(2n+1)。对 −log y 的积分作 n 次分部积分，边界项均消失，得到 (−1)^n/[n(n+1)]。因此 degree<N 的 projection 是

1+Σ_(n=1)^(N−1)(2n+1)(−1)^n L_n/[n(n+1)]。

n、n+1 互素且都≤N，所以 n(n+1)|ℒ_N。于是 ℒ_N H_N^−1m_log 整数，乘 B^−1 后亦然。

令 w=T m_log，并按 d,D 分块。把前 d 个 basis coefficients 调为零，需要在最后 d 个 moment 方程补入 −P_D^−1w_low；所得最后 D 个系数正是

z_f=w_high−T₂₂P_D^−1w_low。

故 ℒ_N detP_D·z_f∈Z^D，准确证明 (9)，并未对 v_f 的逐项平方分母直接付两个 LCM。

v_g 的分母 i+a+1≤D+d−2<N。固定 C_q 清除 Q coefficients 后，C_qℒ_N v_g∈O_K^D。因此正文给出的整数

B₀=C_qℒ_N²|detP_D|

清除 s 和每个 (z_f)_i；B₀𝔍⊂O_K 给 −logNorm𝔍≤r logB₀。这里是在一个 fractional ideal 上乘 B₀，故固定 C_q 的总成本为 r logC_q=O_(M,q)(1)，没有额外 D 倍。这与对 D+1 维格每个坐标独立乘固定系数的旧粗界不同，不能混淆。

## 7. 完整线性高度与仍然失败的安全常数

F|y^M−1 给 monomial remainder y^n modF 对 n 周期 M；多项式除法 quotient 的系数也由固定周期 recurrence 控制。等价地，1/F=((1−y^M)/F)/(1−y^M) 的幂级数系数一致有界。因此 B^−1 entries 的界只依赖 M。

正文 Hilbert inverse 公式中的三个 binomial factors 可分别用 powers of 2 控制，给 2N·256^N。乘 B^−1 的求和仅增添 polynomial(N) 因子；固定 d×d determinant 遂满足 log|detP_D|≤dDlog256+O_M(logD)。这覆盖 inverse 引入的所有新 prime，但常数非常保守。

若 ζ 为任一 F root，|ζ|=1，且与焦点 0、1 的距离和≤3；通过该点的 Bernstein ellipse 满足 (ρ+ρ^−1)/2≤3，故 ρ_*≤3+2√2，logρ_*<2。只保留目前的两个 LCM 费用即已是 2rD，而一个关系嵌入的误差至多带来 −Dlogρ。故该明确充分证书仍为正；即使有 r 个零嵌入，2r−rlogρ 仍正。没有获得最终胜出常数。

## 8. 独立核查与最终范围

脚本：独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足）。
SHA256：`bea6b3f0213d28e4187f99c045b4c6ddbcc17867bdaed72e7ba4d9f30195ac3d`。

通过 25 个 M=3,4,5,6,8、D=1,…,5 的精确 complementary minor / inverse 分母 / one-LCM projection 检查；通过 M=5、D=1,…,4 的原 ν 权重代数 embedding determinant 检查。另用 32 个 primitive/imprimitive odd characters 的高精度有限 Fourier 核查验证 (6)，包括 conductor 3,4,5,8 及 repeated-prime lift；数值核查不替代 §2 的一般证明。

认证：本 bilinear family 的原 period、误差、eventual nonzero、固定尺寸 inverse 以及完整线性 cofactor 高度上界成立。它不依赖 fixed-sign Gram，更没有借用 Gram positivity。现有安全费用仍然失败；未证明实际 family 不可能成功，也未证明原 period 独立。
