# 实际 period 核：独立审稿

2026-10-01。审读 [TENSOR_ACTUAL_PERIOD_KERNEL_ZH.md](TENSOR_ACTUAL_PERIOD_KERNEL_ZH.md) 全文 §§0–6。初审正文 SHA256：316bb531bd775e3b74e69fe668c5d8e20c1f925e84bbef9d6ea0d7c29a46649a。

**结论：全文在明确的有限 Gal-invariant 微分多项式及有理算子框架内通过。** 有效有限 jet 的停止条件成立；半线性稳定没有被偷换成通常的复线性不变性；所得额外代数系数 period 关系是可填性的必要后果，并未证明这种关系不存在。本文不推出一般主猜想。

## 1. 依赖、基域和 monodromy

使用已审 [TENSOR_FORMAL_SINGLE_RELATION_ZH.md](TENSOR_FORMAL_SINGLE_RELATION_ZH.md) 的 canonical 家族：其 forcing 在 C 上独立，每个非零复线性组合的扩张不分裂，由此共同平移核是完整 V^r。这里不能换成含重复的 Norm 因子列表再声称满核。

基域 E 包含共同 forcing 曲线的函数，常数域为 C。选定固定全部 B_j 的 Levi 后，其元素也固定全部导数、Phi 的代数有理函数系数及 P。目标 cusp 的有限分歧已消除；原 B_j、齐次解、其有限阶导数和有限微分多项式均只有有限 Puiseux-log 展开。于是 N(PF)=0 当且仅当没有 log，等价于有限覆盖亚纯。这里不是对任意不规则奇点作同一断言。

N B_j=eta_j a，N 对 Phi 作用给完整方向导数 D_eta(a)；P 与 N 交换。Levi 把非零 a 送到 H，固定全部 B_j 和复常数 eta_j，故消失恰等价于 sum eta_j f_j=0。没有任何算术共轭作用于实际 eta。

## 2. 有效有限 jet 的严格终止界

每列 f_j 是有限 D-finite tensor/jet 构造的输出；乘显式 t^b 后是 L[[t]] 中的级数。逐列消元及 Ore 公左倍式给共同非零算子。清分母后可写为有限和 sum t^k I_k(Theta)；除共同最低 t 幂使 I_0 非零。即正文的 I(Theta)+t L_1(t,Theta)。

若解 u 的首项是 c t^n，其他 t L_1 项不可能贡献 t^n 项，因为 Theta 不降低次数。所以 I(n)c=0。首阶必属于 I 的非负整数根的有限集合，最大者 B 因而是完整判零界。没有非负整数根时所有 Taylor 解为零。即使该算子非最小、原点奇异或不规则，这个首项论证仍然成立；只使用被检验解已知为 Taylor 级数这一事实。

该论证同样适用于复常数线性组合的列函数，故有限矩阵的复核与完整函数核相同。矩阵系数在 L，所以其复核确为 C tensor_L S_L。可通过精确数域根计算或有效根界后精确枚举整数求 B；观察 jet 秩暂时不变不是替代品。

## 3. 半线性稳定的矩阵约定

已审约定为 sigma(B)=R_sigma^T B，R_sigma 是作用在系数列上的有理正交 signed-permutation。Phi 的完整半线性不变性意味着

sigma(D_v(H)Phi(B))=D_{R_sigma sigma(v)}(H)Phi(B)。

H 的有理 Taylor 系数及 P 的有理性使此式可逐系数合法使用。因此 S_L 在 v -> R_sigma sigma(v) 下稳定。对双线性正交空间，因 R_sigma^T R_sigma=1，有

(R_sigma sigma(w))^T(R_sigma sigma(v))=sigma(w^T v)。

所以 R_P 的稳定性也是同一半线性作用。这里正交性是实质依据；一般非正交表示应使用逆转置，不能省去这一约定。

## 4. 全核与代数性

S_P=C^r 时，Levi 将 H 送至 V 的所有非零向量，得到全部平移 Lie 导数均杀 PF。连通向量群 U 因而固定 PF；固定 B_j 的 Levi 本来就固定 PF，因此 PF 属于 PV^G=E，代数于 C(t)。

Phi 的完整半线性不变性保证 F 的原点 Laurent 系数在 Q，P 也有理，故该代数性下降至 Q(t)。具体可将某个 C(t) 代数关系清成有限个 t^i(PF)^j 的复线性关系；这些列的 Laurent 系数全为有理数，有限列矩阵秩在有限行实现，所以其非零复核包含非零有理向量。于是得到 Q(t) 上的关系。

反向若 PF 代数于 Q(t)，则在共同 PV/E 中为代数元素。G=V^r semidirect SL2 连通，有限轨道必为单点，所以 PF 被 G 固定，全部平移导数为零，S_P=C^r。没有从代数性推出输出为零。

## 5. 实际额外关系的量词

非代数使 R_P 非零；可填使每个 w 属于 R_P 都满足真实数值关系 w dot eta=0。假如 R_P 包含于 Cq，则它恰是该直线。q 有理、R_sigma 有理及半线性稳定一起迫使 Qq 是有理不变直线。

canonical odd regular 表示的这种直线对应 odd quadratic 字符；已审 Gauss/distribution 评价中所有因子非零，所以其 eta_q 不为零，与原关系假设矛盾。因此可从 L 定义的 R_P 选取不与 q 成比例的代数系数 w。

这是从“具体 PF 非代数且实际可填”推出新增关系；不是从原单关系直接共轭，也不是宣称新增关系不可能。r=2 时两条独立线性关系才迫 eta=0，再由全字符检测排除；r>2 不可沿用该结论。每个 Fourier 乘数非零也不自动排除一般半线性稳定的 proper S_P。

## 6. 保留的算术成本

S_P 的有效计算不承担真实分母、全部地方、CDT 独立行数或新增数值关系的证明。H_D 是相应输入的显示上界，并非实际最小分母下界。全文 §§0–6 没有把这一核判据解释为新的独立性定理。

最终读回（2026-10-01）：正文仅更新审定状态与审稿链接，数学未变。最终正文 SHA256：d63a03fcf3ea1d2e16b9a4f444d1fc6659a024f1ac3da7b6a8eee3333a501389。全文通过并冻结。
