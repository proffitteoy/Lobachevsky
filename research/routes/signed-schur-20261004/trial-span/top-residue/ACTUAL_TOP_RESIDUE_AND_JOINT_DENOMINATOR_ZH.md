# 同一 N12 trial block 的完整顶部 residue 与真正分母联合证书

2026-10-04。本文只研究 `../INTEGER_JACOBI_COMMON_INTERIOR_ZH.md` 已定义的同一个 `b=Z/(C_k U)`，`U=det(ell_k D)`。原全部边界、实际 E、实际 detD 的新分子素数与两个嵌入均保留。没有 prime/rank 扫描。本稿中的 rank 表达式是全阶证书，不是声称已解出该 rank。

## 1. 结论先行

在 `18k+6<p≤24k+5`，令

`p=6n+epsilon`，`epsilon∈{1,5}`，`r=4k−n`，`chi=(−1)^n=(−1)^r`。

1. 原有限 harmonic 定义精确给出：顶部原 mixed x/y 块和常数行 p-integral；同轴 `pB0` 是两个完全相同的截断 Cauchy/Hankel 块，公式见(3)
2. 原 `c_j` 只对一段顶部行乘 p。`p≡7 (mod12)` 时，恰有额外两行被过度清除；这直接给 `p²|Z,C_k`，无需它整除 U。这只贡献 `O(k)` 的对数费用
3. 高/低 canonical 内部换基为 p-unit 后，用最高 `r+1` 条 X-strip 就能呈现完整有用 residue `Q`，不需要生成原大有理矩阵或求任何 inverse Gram。H0 可以奇异
4. 若 `delta_top=nullity(Q)`，则严格同时有

   `p^(nu+delta_top) | Z`，`p^(nu+delta_top) | C_k U`。       (1)

   后一整除针对真正分母；不要求额外部分全除 U。这比只保留底行的证书更完整
5. 当真正顶部 Hankel 块可逆时，它的逆只需长度 `floor(r/2)+1` 的形式幂级数 reciprocal。给出全 r 的明确边界 Schur 更新(15)，将“原顶部是否真的造成低层退化”化为一个可直接审定的有限配对

尚未证明(15)在正长度素数带上有统一线性亏秩，故本稿没有新的二次预算改善。端点 r0 的更新可完全化为 Cauchy 对角因子，证明在那里顶部不会凭空产生额外低层 radical。

## 2. 必须从原有限 harmonic 取 residue

沿用冻结 checker 的定义

`alpha_j(z)=sin(j theta)/sin(theta)`，`z=2cos(theta)`，
`H_N^(a)(z)=sum_(j=1)^N alpha_j(z)/j^a`，

`finite(A,B,s,z)=−eta_s H_(A+s)^(2)(z)`，A=B；
`finite(A,B,s,z)=eta_s[H_(B+s)^(1)(z)−H_(A+s)^(1)(z)]/(B−A)`，A≠B；

其中 `s=0,6`，`eta_0=1, eta_6=−1`。实际 B0 等于未移位源的 `w_+ finite(...,0,z_+)` 加移位源的 `w_- finite(...,6,z_-)`，`z_-=-z_+`。

对当前 p，每个 harmonic 上限小于2p。并且

`alpha_p(sqrt3)=alpha_p(−sqrt3)=chi`。                       (2)

这是正弦的12周期恒等式，或原三项递推的有限周期恒等式：p模12为1、5时取1，为7、11时取−1。它不依赖选择哪个源为未移位源。

原边界写 `b0=1, b_(x,j)=X^(2j), b_(y,j)=Y^(2j)`。对 i,j≥1，代入 `A=12(i+j), B=0`，得到精确 residue

`R_ij := p B0(b_(x,i),b_(x,j)) mod p`
`       = chi/[12(i+j)] * (w_+ 1_{2(i+j)>n} − w_- 1_{2(i+j)≥n})`。 (3)

y/y 块相同。分母 `12(i+j)` 是 p-unit，因为 p>3，且 `12(i+j)<2p`。x/y 的两个 harmonic 上限均≤12k+6<p；若其外部分母非零，则绝对值≤12k<p；若相等则使用 H^(2)，其范围仍小于p。因此

`p B0(b_(x,i),b_(y,j))=0`，`p B0(1,b)=0`。                (4)

(3)完全包含两个 source 的不同 harmonic 截断，不能简单把它们在末条反对角合并成 `w_+−w_-`。

## 3. 原行清除系数的精确 support

冻结系数是

`c_j=e_k D_(12k+12j+7)`，`e_k=lcm(D_(12k+7),12D_(2k))`。

当前带内 e_k 为 p-unit，且 `v_p(c_j)`只可能为0或1。令 `t_j=v_p(c_j)`，则

`t_j=1 iff j≥k−floor((r+1_{epsilon=1})/2)`。              (5)

真正可能有 B0 或 E pole 的顶部仅为

`J_*={k−floor(r/2),...,k}`，每个 x/y 方向各一份。          (6)

这个 E 支持也由下一节的原 moment 公式直接推出，不依赖 finite B0 的近似。

比较(5)(6)：只在 epsilon=1 且 r奇，即 `p≡7 mod12` 时，原 c 还对每个方向各清除一条 p-integral 完整顶部行。该行包括全部实际 E 都整，所以直接得到一个来自 Z 与 C_k 的共同 `p²`。所有带内这样的 p 相乘，对数至多 `2 sum_(p≤24k+5) log p=O(k)`，不改变二次率。

以下 T 取(5)中的全部已清除顶部，而非仅 J_*，令 `b=|T|`；额外两行在下文 Q 中自动成为零行及零列。常数行不属于T。

## 4. 用最高 r+1 条 strip 呈现全部相关 residue

使用 `../second-pole-layer/ACTUAL_SECOND_POLE_INTERFACE_ZH.md` 中已证明合法的 canonical p-unit 内部基。高空间 H、低空间 L 的维数分别为

`a=(r+1)+max(0,r−1)`，`nu=(2k+1)−a`，k≥2。

所有实际内部函数写 `g=R f`，f每变量次数≤`m=2k−1`。定义

`q_s(f;Y)=[X^(m−s)]f(X,Y)`，s≥0，负下标置0；
`A(t)=w_++w_-t`，`w0=w_+，w1=w_++w_-，w2=w_-`；

`Pi(f,g;Y)=sum_(d=0)^2 w_d Y^d sum_(u+v=r+d−2) q_u(f)q_v(g)`。 (7)

内和仅取u,v≥0；最大下标r。原双极点块精确为

`H0(f,g)=[Y^n] Pi(f,g)`，f,g∈H。                         (8)

它来自 `[X^nY^n](1+t)A(t)fg`，绝不假设非退化。

当至少f∈L时，相关高物理系数精确为0，故 Pi不含Y^n。令

`T_n(F)=sum_b [Y^b]F/(b−n)`。

同sector的原单极点为

`pD(f,g) mod p=(1/3)T_n(Pi(f,g))`；异sector则为0。        (9)

因此(9)同时生成 K=pD_LH 与 C=pD_LL。

对于**任意**实际内部f，包括H和L，原全部E的 residue 为

`E_j(f):=pE(f,X^(2j))`
`       =(1/6)T_n(w_+q_(2j−2k+r−1)(f)+w_-Yq_(2j−2k+r)(f))`。 (10)

j0即常数边界的 residue为0。Y-boundary对plus等于(10)，对minus等于其负数。(10)中的多项式次数<n，所有分母是p-unit。(10)不是仅限于低f的公式，因为所有E本来都没有double pole。它说明j小于(6)左端时整条E residue为0。

证明仅用 `W1=R rho=sum_(v=0)^4 u^v A_v(t)` 与 `W2=(1+t)W1` 的原 moment 分母。只有 `v=epsilon−1` 能产生分母p，其t系数分别是A、(1+t)A。对E，未乘边界的那一个变量次数严格小于n；对低D，两个p分母的系数精确为0，于是单pole是两条X=n/Y=n coefficient strip的Cauchy和。这些都是原dxdy，不是替代权。

## 5. 完整顶部与底部拼接，不求逆H0

在原清整矩阵中除去行清除量的p-unit部分，作合法内部canonical congruence，按boundary、H、L排列。再从nu条低底行各除一个p，所得M'仍p-integral。

定义

`R_T=pB0_TT mod p`，`F=pE_HT mod p`，`e=pE_LT mod p`。

M'中选取T顶部、高底部、低底部的行，在其余boundary列均为0；保留T、H、L列后，精确是

`Q = [ R_T   F^T   e^T
        0     H0    0
        e      K    C ]`。                               (11)

M'其余顶部行仍全部保留且可以任意，故

`rank(M' mod p)≤(s−b)+rank Q`。

令 `delta_top=b+a+nu−rank Q`，便得

`v_p(Z)≥nu+delta_top`。                                  (12)

这里整除是在O_K中同时对两个places/两个嵌入成立；Q全部entries在F_p，p>3不分歧，可提升同一有理局部行消元。

对真实U，在同样先除nu个p后，residue是

`V_U=[H0 0; K C]`，令`delta_U=a+nu−rank V_U`。

于是 `v_p(U)≥nu+delta_U`。由于VU是Q的子矩阵，

`delta_top≤b+delta_U`，而`v_p(C_k)=b`。

因此(12)和真正分母得到同时整除

`p^(nu+delta_top)|Z`，`p^(nu+delta_top)|C_k U`。            (13)

这就是(1)。无需把每个新增p硬分配给U。对于不同p取乘积，保留未处理的全部C_k与U因子，仍是同一准确b的合法分母表示。不能把既有F、terminal H以及(13)的总指数重复相加；在每个p应使用已证总指数的最大值，或另证独立因子。

(11)也是实际高H0奇异时的正确目标。只看C，甚至只看[e|C]，都不完整；另一方面没有理由把奇异H0的亏秩直接与low/top亏秩相加。

## 6. 全r的顶部Hankel逆与实际Schur配对

先去掉(5)的至多两条纯过清除行；真正顶部每方向有 `t+1` 条，`t=floor(r/2)`。按deficit d=k−j=0,...,t排序，单方向R为

`R_(d,e)=h_(d+e)`，`h_m=0 (m>t)`，

`h_m=chi(w_+−w_-)/[12(2k−m)]`，m<t；
`h_t=chi(w_+−w_-)/[12(2k−t)]`，r奇；
`h_t=−chi w_-/[12(2k−t)]`，r偶。                         (14)

特别地，末反对角h_t的系数都是p-unit分母。r偶时只需p∤w_-；r奇时只需p∤(w_+−w_-)。若w_+=w_-，r奇时整个R=0，必须保留(11)，不能用下式消元。

设 `B(z)=sum_(j=0)^t h_(t−j) z^j`，`beta_j=[z^j]1/B(z)`。当h_t为unit时，

`(R^−1)_(d,e)=beta_(d+e−t)`，负下标beta置0。

证明：R乘反序矩阵是上三角Toeplitz，取形式幂级数reciprocal就是它的逆。只用beta_0,...,beta_t，故没有隐藏无限尾项。

对于相同sector，令 `u_d(f)=E_(k−d)(f)`；两个x/y顶部的联合消元给真正low-low更新

`C_tilde(f,g)=C(f,g)−2 sum_(d,e=0)^t u_d(f) beta_(d+e−t) u_e(g)`。 (15)

不同sector的更新仍为0，因为x/y交叉贡献正负相消。(15)保留每条真实top E，绝不以B0单独的rank冒充完整块的rank。

如果先只消R，完整(11)还剩

`[ H0                      0
   K−e R_T^−1 F^T    C−e R_T^−1 e^T ]`。                (16)

所以即使R可逆，H0奇异时仍不能只看(15)。若H0也可逆，才有

`nullity Q=nullity C_tilde`（另加纯过清除两行如适用）。

这给出全r低成本的精确待证对象，尚未给出其统一rank公式。

## 7. r0的解析校准：Cauchy更新无额外非terminal radical

只作为全阶公式的审计，不作端点prime扫描。此时n=4k，p=24k+epsilon，t=0，真正顶部每方向仅j=k。由(3)

`R=w_-/epsilon mod p`。

若p∤w_-，plus的非terminal低节点取a=h，1≤h≤k−1；minus取a=h+1，0≤h≤k−2，同样a=1,...,k−1。冻结真实公式给

`C_ab=−w_-/[6(a+b)]`，`u_a=w_-/[12(k+a)]`。

因此用epsilon≡−24k modp，(15)精确化为

`C_tilde_ab=−w_-/6 * [(k−a)/(k+a)] * [(k−b)/(k+b)] /(a+b)`。 (17)

所有a节点及其差、和，和k±a的非零整数，绝对值都小于p。Cauchy determinant公式说明每个非terminal sector块均p-unit。两个terminal的C、e和K都为0，正是已证明的两个额外整行，不是顶部制造的新radical。

此外H0只有plus h0一维，最高系数给H0=w_-，也为p-unit。因此在上述unit假设下，完整Q的nullity恰为2。这里仅校准本层证书，**不排除**完整p-adic block更高lift有额外整除。

若p|w_-，不使用该可逆结论；(11)(13)仍无条件有效。固定q下这种异常prime只有有限多个。

## 8. 费用界线与后续数学问题

本稿无条件提供原p≡7 mod12的过清除因子，以及更强的完整联合证书(13)。过清除收益只有O(k)。尚未在r与k成比例的prime段上证明delta_top有新线性下界，因而不能声称新的二次预算下降。

真正下一问题是：用canonical strips与(14)(15)，在全r上分析边界更新后的low配对，同时保留(16)里的高奇异耦合。各个固定小阶的rank，单独C的零行，或只看H0的反对角，都不能替代这一全阶证明。

## 9. 可选的全r统一Laurent核与真实P视角

以下仅整理同一个已证配对，不额外声称亏秩。对底层实际函数psi、phi（boundary或g=Rf），定义在X无穷远作形式展开

`L_X(psi,phi;Y)=[X^n] { A(XY)/(1+XY) * psi(X,Y)phi(X,Y) }`，

并对调X、Y定义L_Y。这里A/(1+t)=w_-+(w_+−w_-)/(1+t)，其无穷远展开只需有限多个负幂即可取出X^n；允许输出有限Laurent多项式。把T_n同样扩展到有限Laurent多项式。在boundary/boundary、boundary/任意g、低g/任意g这些当前所需情形中，相关double coefficient精确为0，并有统一原单pole配对

`J_p(psi,phi)=(1/6)[T_n L_X(psi,phi)+T_n L_Y(psi,phi)]`。 (18)

证明可逐类核对：

- g/g时R²消去一个分母，L_X就是(7)，恢复真实(9)
- boundary/g时消去R，恢复真实(10)
- 同轴boundary X^(2i)、X^(2j)时，令M=2(i+j)。M<n给0；M=n给w_-；M>n给`(w_+−w_-)(−1)^(M−n−1)Y^(n−M)`。施T_n后正是(3)。mixed/constant情形为0

因此(18)确是原finite/moment配对的共同表达，不引入新density或period。

当真正R_T可逆时，对低向量取Schur更新后的配对，只取决于它在boundary商空间中的类。原canonical `g_i=B(P_i)−P_i` 的B系数均p-integral，且非active boundary在(18)中是radical。故

`J_p^Schur(g_i,g_j)=J_p^Schur(P_i,P_j)`。                 (19)

这是残差配对层上的普通Schur不变性；**不**把原不同c_j/ell行格下的混列假装成整幺模换基，也不修改原分母对象U。H0奇异时(19)仍只陈述low-low更新，完整耦合仍须保留(16)。

对plus canonical P，有一个生成全部所需最高X-strips的全阶递推。令N=2k、lambda=N(N+1)，

`P(X,Y)=sum_(d=0)^N X^(N−d) P_d(Y)`，
`A_Y=Y(1−Y²) d²/dY²+(1−2Y²)d/dY`。

canonical最高项给 `P_0(Y)=Y^(N−2h)`。原PDE `(A_X+A_Y+lambda(X+Y))P=0` 逐系数给

`d(2N−d+1) P_d = −(A_Y+lambda Y)P_(d−1)−(N−d+2)²P_(d−2)`，d≥1， (20)

负下标置0。所有所需d≤r+1的非零分母因子均≤4k<p。原minus先在K=k−1使用(20)，再乘X²−Y²，最后取实际B(P)与R商；不能省略minus边界修正。

(18)–(20)把全r问题压成有限Laurent/Cauchy配对与一维微分递推。包含真实boundary差商、minus乘法和全r shifted-Cauchy系数的完整一维实现，以 `../second-pole-layer/FINITE_STRIP_CAUCHY_RECURRENCE_ZH.md` 为权威增补。本稿的(20)只记录与P视角的连接，不另立重复接口。它们可以帮助证明(15)的精确rank，但本稿尚未完成该rank定理。

## 10. 固定proof checks

`check_actual_top_residue.py` 仅在core3检查固定k2的三个有明确分工的prime：p43验证奇n与原c额外两行，p47验证奇n但无过清除，p53验证偶n末条反对角。每例逐项将全部25个原finite B0 entries与(3)(4)比较，并将全部25个真实E entries与(10)比较；也验证p43两条额外顶部整行包括全部E。

另对三个形式h变量直接乘矩阵验证Hankel reciprocal方向，以及以形式k,a,b验证(17)的有理恒等式。全程无prime搜索、无rank计算、无determinant计算。并在同一个p43 fixture核了15个low/全部内部的统一Laurent核与原D moments恒等式。全部通过，约1.04秒。结果为 `ACTUAL_TOP_RESIDUE_CHECKS.json`。这些固定检查只校验实现与符号，全部全阶结论来自上述证明。

### 10.1 等价的预先去过清除写法

若希望权威core只含真正pole顶部，令 `gamma=2*1_{p≡7 mod12}`。先在完整矩阵的gamma条纯过清除顶部各除p，同时令 `C_k^*=C_k/p^gamma`、`Z^*=Z/p^gamma`，U完全不改。再令T只取(6)、`b_*=2(floor(r/2)+1)`，用相同(11)构造Q_*。

于是无条件

`p^(nu+nullity Q_*) | Z^*, C_k^* U`，

等价于

`p^(gamma+nu+nullity Q_*) | Z, C_k U`。

这里Q_*规模为 `b_*+(2k+1)≤3k+2`，所有place的residue仍为同一F_p矩阵。这与主文保留额外零行的Q完全等价；预先提出的gamma不能再重复算入nullity Q_*。
