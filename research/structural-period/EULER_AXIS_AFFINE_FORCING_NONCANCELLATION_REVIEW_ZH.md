# Axis–affine 全 word forcing 非消去：独立复核

结论：PASS（冻结源及其具体输入范围）。2026-10-01。

源 EULER_AXIS_AFFINE_FORCING_NONCANCELLATION_ZH.md
SHA256：af08ae1ddf8de7219f147edffb5432b029d37d54c5978b57f55409883e0eaef1。

依赖实际 primitive additive forcing 基、已审 common level4p 两尺度与 affine 输入，以及 transported interface 的全 sector 证明。此审查不依赖新的外部表示论分类或有限数值实验。

## 1. 逐点 cross coefficient

采用 Hermitian inner product 对第一变量共轭。g=[[u,v],[w,z]] 作用后的 coefficient 在 (x,0) 等于原 coefficient 在 g⁻¹(x,0)=(zx,−wx)。因此当 w≠0 时

⟨A_c,gB_d⟩=Σ_(x≠0) conjugate(c_x)d_(−wx)。

反向 g⁻¹ 在同一点取 d_(wx)。两者由 d odd 逐项互为相反数，c、d 均可复值。当 w=0，两项的 affine support 都避开 axis，故也为零。无需共轭未知 period，亦无需 d 满足额外 Bernoulli 约束。

在 prime level，全部非零 pairs 都 primitive。global odd 模型可以作为完整 permutation coefficient 空间的 odd 子空间；与选取±代表的 quotient 相比，其 counting norm 仅差固定正因子。因此上述内积等式在实际 faithful primitive basis 上成立。原 distribution quotient 已由已审 primitive 基定理消除，没有把旧非primitive符号当成独立元素。

## 2. 任意同一 real row 的严格正交

若 R=Σ r_gρ(g)、r_g∈R，则 formal R*R 的 coefficients 满足 a_g=a_(g⁻¹)∈R。可由 adjoint 自伴性直接得出，也可在有限双和中交换两指标核验。将 cross coefficient 对 g 与 g⁻¹ 配对，得到整个复数 ⟨RA_c,RB_d⟩=0，而不只是其实部为零。g=g⁻¹ 的项也因 skew identity 自身为零。

正定性立即给 exact norm splitting 及零集交性质。若输入系数 c,d 为复值，该证明不变；关键是 R 的 group-ring coefficients 为实数。不能自动扩展到任意 complex group-ring operator。有限多行可以分别使用同一论证再求平方范数之和。

这不是说由所有 gA_c 与所有 hB_d 分别生成的两个 invariant submodules 正交。这里必须对两项使用同一个 row R；不同 group elements 的 cross coefficient 通常非零。

## 3. 完整实际 level4p 输入

最终 transported interface 已证明整个输入及其 cyclic module 位于 mod4 character (+1,−1)，并在 p factor 为 global odd。因此共同 mod4 向量贡献固定正 norm 因子；X=ρ([[1,−2],[0,1]])，S=−ρ([[1,0],[2,1]])。p factor 上 ρ(−I)=−I，故后者仍是 SL₂(F_p) 元素的表示，没有外加复 character 权重。

已审 exact ordinary-E distribution 给出去掉共同非零标量后的实际初始 forcing

−2A_(B_pc)+B_(D²d)。

B_p=(I−2R)^−1 作用于 odd arrays，仍保持 axis 类型；D² 是 unit relabeling，保持 full affine 类型。两项使用同一 common mod4 factor，不存在会改变 cross identity 的不同相对 phase 或未解释的尺度常数。

压缩 A/B recurrence 在初始 a=v、b=k=0 下仅用 X、S、整数幂及 real σ=4sin²(πβ)。负整数 H_j、T_j 同样是 real Laurent group-ring 元素。因而每个 word 的 a,b,k 及 origin averaging P、完整 forcing E1 rows 都是 real group-ring operators 作用于同一输入。

在此全 sector 上 Fix(S)=0，已审 E1 等价于原文 F1=(XS−I)k 与 F2=P[(S−I)b−k] 为零。故分别应用 norm splitting 给出 (2.1) 的双向等价。无需假设 β 有理，也无需扩域输入仍为有理；0<β<1 保证所需 σ 为实数。

## 4. 复合 modulus 补充及边界

对奇 N 的补充仅是具体 coefficient 模型中的引理：axis x 为 unit，affine d_b 在 nonunits 为零，则 g⁻¹(x,0) 的第二坐标仍为−wx，反向为wx。无论 w 是否可逆，同一逐点证明都成立。此补充没有自动证明其它复合 conductor 的真实原输入具有该形状。

批准结论：在已审 prime common-level4p axis+full-affine family 内，affine 参数不能消掉原本非零的 axis forcing residual；它必须独立通过同样的 forcing rows。允许复 d 不绕过这个结论。

不批准任何超出原文的推论：未证明每个 axis word residual 非零；未排除 base 已过 forcing 后的 low-log 或最后 η-row 修复；未排除复合 conductor 的 even-quadratic selection、其它 neutral families 或任意 ambient 输入；没有 scalar-fixed loop、capacity 或 CDT 收益结论。
