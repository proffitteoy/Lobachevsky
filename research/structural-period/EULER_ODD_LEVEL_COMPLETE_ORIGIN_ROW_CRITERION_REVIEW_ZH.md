# 奇 level 任意 word 的 OC1–OC4 完整可填准则独立审读

2026-10-01。审读 EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md，SHA256 405764e6138eaebf73c64f4e1e4aa8704aa3db3005f06f9a14c57d9e9493bcbb。**在正文规定的同一canonical对象、奇level及任意word返回范围内，必要性和充分性均通过。** 原源未改动，

本审重点是实际forcing quotient、完整target Euler period而非局部jet、常数及simple-pole例外、OC3/OC4的符号、以及由有限常数恢复整条log函数的充分性。

## 1. 原完整行与实际forcing之间没有偷换

原F是未平移的普通/2-old行，完整A₀,A₁仍含真实η-cocycle。π由实际函数L₂(Fq)定义，故πA₀=Xπ、πA₁=Sπ；所有测试在Φ忠实的实际函数空间中进行。

若取包含全部相关原坐标的共同forcing像，也仍可用level2M的普通torsion表示。直接分奇偶Fourier项给

E_(a,b)(2τ)=2[E_(a/2,b)(τ)+E_((a+1)/2,b)(τ)]；

quadratic correction两边也同为−4D_bτ²。因此ordinary/old冗余不会破坏已审的level2M equivariance。实际map e_p↦L₂(H E_p)杀掉两个生成变换的H、τH cocycle，且经过e_−p=−e_p的奇商。故(SX)^M=−Id确在所需实际forcing像上成立，而不是从free-symbol非零推出实际非零。

对给定word w=D_ge，算子等式L₄Qw=Θ²Q_hπ(w)是原指定等式沿同一word的继续；π的intertwining保持四块构造一致。这里没有把未证明的任意formal row当成原对象，也没有要求原F或Q满秩。

## 2. 从实际可填到p=0、Sk=k，再杀掉常数例外

沿用已审全参数odd-center必要性：实际可填先使完整forcing最高log²行R=0；origin logarithm给(p,k,0,0)，一次Euler period Pβ(p,k)必须为常数。target局部注入与odd中心operator恒等式给p=0、Sk=k，并由Pp恒等式得到OC1。

关键是Sk=k还不能直接推出P_(β,1)k=0。当前真实Φk在target的指数≥−1且没有log，因此它是一个analytic germ加可能的simple pole R_k/(u−1)。对analytic部分，闭target Pochhammer确为0；对pole部分，其全部贡献是非零固定支常数乘R_k(x−1)^−β。

这是完整闭period的函数等式，不是只计算首项：target小圈只取integrand在u=1的residue，u^(β−1)在1的值为1，(x−u)^−β在该圈analytic并在1取(x−1)^−β。commutator的另两段给非零monodromy因子，0<β<1使之不退化。analytic部分不能另添任意global constant。

p=0时这个period本身必须为常数。由于β严格在(0,1)，(x−1)^−β不是常数，故R_k=0；于是forcing target germ真正holomorphic，P_(β,1)k整条为0。当前odd-center条件下，Θ²先前允许的非零constant-log例外因此确被排除。

## 3. 为什么target holomorphic输入给零完整period

这个步骤不能仅说“局部analytic，所以某个global period为0”。在当前明确的Pochhammer [α_x,α₁] 中，输入若沿原corridor在target holomorphic，则α₁小圈的integrand全纯且继续作用平凡，可以缩为0。

绕moving point α_x 时，原输入函数在x处无奇点，只使kernel乘scalar e(−β)；它不会把target-holomorphic输入变成另一种target分支。因此commutator剩下的α_x正反段逐段相消。经同一corridor共轭的connector也相消，因为整条commutator返回相同输入支。

这证明P_(β,1)κ恒等为0，包括全部finite parts；不是选定一个regularization常数使其为0。source存在target simple pole时本论证不能用，所以上一节先处理residue是必要的。

## 4. 三次log确将κ的原target jump杀掉

forcing Φk target holomorphic后，f_κ=Fκ满足Legendre非齐次方程且rhs analytic。target处L₂的leading部分为t∂²_t+∂_t。对analytic rhs逐项解，递推新系数的首因子为(n+1)²≠0，所以存在analytic particular solution。

剩余齐次部分只有target analytic解及其log伙伴，故f_κ=analytic+αH_target log(1−x)。这里没有fractional项或log²；target jump Fδ因此在一维C·τH中。

独立由已审两次有限差分行计算，一般w的三次log常数为

c₃=f₂Y₁b/(3t₀)+[f₁−2d₀f₂]δ/(6t₀²)，t₀=2πi。

其中互补multiplier导数和为t₀−d₀，符号和2d₀系数正确。

原forcing的origin常数行是2f₂，所以f₂经过π下降，且其下降行被X固定。OC1给f₂Y₁b=0；Sk=k给πδ=0，继而f₂δ=0。因此c₃=ell(δ)/(6t₀²)。实际可填使c₃=0，而ell在C·τH上非零，故Fδ=0。

既然原完整F的target展开没有负幂，Fδ=0意味着f_κ单值且holomorphic。上一节的实际闭cycle论证便给P_(β,1)κ整条为0。这样消去所有E_nκ，未假设它们彼此独立或由原η自动为0。

## 5. OC2为何正确处理冗余原坐标

若πδ=0，则Fδ是Legendre二维齐次解。其origin log²系数f₂δ为0，log¹与常数分别为ell(δ)、−log16·ell(δ)+hrow(δ)。H、τH的这两条局部初值行独立，所以

Fδ=0 ⇔ πδ=0、Tc(δ)=0、Hc(δ)=0。

虽然Hc、Tc是原冗余坐标中的行，此等价在forcing已经为0时由真实homogeneous初值保证，不要求δ字面为0。必要性与充分性都不受torsion冗余关系影响。

反过来，OC2单独保证原f_κ target fixed。由原F无负target幂，f_κ target holomorphic，所以其forcing也holomorphic；特别Sk=k且没有simple pole。这正是充分性所需的更强信息，不能只用πδ=0替代完整OC2。

## 6. OC3与OC4的独立代数核验

(B₁−I)(c,d)=(0,κ)正确。P_(β,1)κ恒零后，第二target块对每个positive-log行的贡献都为0；其E_nκ也一并为0。剩下第一对(a,b)的positive-log行只使用r₁,r₂,r₃，不包含第一target的常数E_n b，因此没有遗漏另一组finite parts。

OC1还给f₂Y₁b=0。由原闭Euler乘子及差分式，二次log常数恰为

c₂=f₂a+f₁Y₁b/(2t₀)=f₂a−Tc(Y₁b)/4。

所以OC3的系数4和负号正确。

当c₂=0时，f₁Y₁b=−2t₀f₂a。第一次origin导数项2bβf₂a与target项(bβ/t₀−1/2)f₁Y₁b合并为t₀f₂a；第二次额外项2bγc₂为0。因此

c₁=f₁a+t₀f₂a+f₀Y₁b/t₀。

中间项必须是t₀f₂a；source对此明确正确。代入f₁=−2log16 f₂+ell、f₀=(log16)²f₂−log16 ell+hrow，log16项由上面的c₂关系严格相消。剩下

t₀c₁=t₀ell(a)+t₀²f₂a+hrow(Y₁b)
=π²[2Tc(a)−4f₂a+Hc(Y₁b)]。

所以OC4完全正确，且无残留digamma/trigamma或E₀。互补性与同一Pochhammer归一化不可省略，但不要求β有理。

## 7. 整条函数的充分性，而非只测三个常数

假定OC1–OC4。OC2给f_κ及其forcing target holomorphic和S-fixed；OC1给p=0。因此forcing origin logarithm的实际像为两次origin Euler作用于P_(β,1)k=0，故完整forcing返回在origin无log。

于是L₄Qw的rhs Θ²K(h)_g无log，x⁰常数也为0。Qw至多log⁴且无负幂。最高log⁴ coefficient满足homogeneous L₄，其常数由x⁰项比较为0，所以整条为0。三次log随后满足同一homogeneous方程，其常数由上述c₃式及OC1–OC2为0。再依次用OC3、OC4消去二次、一次log。

每一步使用origin ordinary analytic homogeneous L₄解由常数项唯一确定：n≥1递推的首因子为n⁴≠0。没有仅凭某个未经认证的finite jet推函数全零。所有非整数部分无log且指数非负、分母有限，所以剩余germ在有限覆盖上holomorphic。

由§§2–6的必要性与本节充分性，完整iff成立。

## 8. 原η与建设性范围

原A₀,A₁及坐标行保留其实际η_a/π²常数；本证明只通过forcing quotient消去齐次cocycle，并没有据此将它们在原行中置零。OC2–OC4仍是含原真实period的有限行，不能用未授权的其它η关系、Galois投影或数值近零替代。

本结果确将当前奇level任意word返回的未知Euler finite-part条件压为OC1–OC4，但没有求出所有word的共同解，没有产出新的固定word、稳定子分类、几何容量或算术胜出。它也不是对任意其它输入family的通用full-convolution rank定理。
