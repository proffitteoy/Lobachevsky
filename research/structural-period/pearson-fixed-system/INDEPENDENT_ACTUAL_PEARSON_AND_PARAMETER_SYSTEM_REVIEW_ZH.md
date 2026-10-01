# 实际 Pearson source 与固定维参数系统的独立审稿

2026-10-01。**结论：在 J>N、五矩重建锥域 J<6N+6 及正文列出的各步条件下通过，无需修改冻结正文。** 本稿确实给出作用于原 growing rational family 的固定维参数转移，保留同一个 formal X、全部 contour sources 和显示分母。它尚未给出 growing-size determinant 的固定阶递推、实际核心细谱隙或负总预算。

冻结正文：`../lobachevsky-pearson-fixed-system/ACTUAL_PEARSON_SOURCES_AND_FIXED_PARAMETER_SYSTEM_ZH.md`，SHA256 `c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b`，21788 bytes。其 `PROVENANCE.json` SHA256 为 `a4c65e5c3da4d5c2e2f97fa7fb811f06015154c37e8c30f6b5f2ca2718b641e7`。

本审稿从原周期 functional、local Laurent 主部、signed-node period coefficient 及有理函数乘除分别复核。独立程序不用作者代码或 Bernoulli 例程，而从 step-M 三角矩方程计算实际常数与 X 系数；全部运算为整数、有理数、多项式及 Gaussian rational 运算，没有真实 period 数值或浮点特征值。

## 1 原始 imaginary shift 的验收

θ_a=2πa/M，故 sinh((π−θ_a)(y+iM)) 和 sinh(π(y+iM)) 都获得 (−1)^M 因子，严格得到 H(y+iM)=H(y)。求导并乘 −y/s 后有

    w(y+iM)=(y+iM)w(y)/y.

这是 meromorphic identity，不能直接当作无 residue 的实积分平移。

将 D_n(y²) 分解成 ∏(y−iMk)(y+iMk) 后 telescope，得正文 (1.2)。n=0 时表面的 y、y+iM 因子应约去，等式仍为1。D_N 六次与 D_J 一次相除，再乘 w 的比例，确实得到 y 与 y+iM 的四次幂，而非五次幂。若吸入 y^{2d}，才再乘 ((y+iM)/y)^{2d}。

在 x=−iy 坐标，设 r(x)=D_N(−x²)^6/D_J(−x²)，则尤其有

    A_−(x+M)r(x+M)(x+M)=x A_+(x)r(x).

本审稿独立在 Q[x] 中交叉相乘验证此式，含 N=0 端点。该有理恒等式也是后面 discrete period balance 中节点因子正确消去的来源。

## 2 Strip 内全部 Laurent 主部

在 y=ik、1≤k<M，令 z=y−ik。单个分子的常数项为

    sinh(i(π−θ_a)k)=−i(−1)^k sin(kθ_a),

分母首项为 π(−1)^k z。相加得

    H(y)=−i s c(k)/(πz)+O(1).

H′ 的二阶主部为 +i s c(k)/(πz²)，乘 −(ik+z)/s 后得到

    w(y)=k c(k)/(πz²)−i c(k)/(πz)+O(1).

因此对在 ik 解析的 U，

    Res(Uw)=c(k)[kU′(ik)−iU(ik)]/π.

两个主部的符号及 simple-pole 项都不可删。c(k)=0 时该点的主部为零，不能另造一个“普遍非零 residue”。

rational multiplier 的 poles 都在 iM 的整数倍，strip 内没有新 poles。0 处 H 偶解析，故 w=O(y²)。由周期性，H′(iM)=0；在非零 iMj 处 w 至少有一重零，而 D_N^6/D_J 至多有 simple pole，因此 Ω 在上边界 iM 也解析，包含 N=0。没有半个 residue 或未登记的缩进修正。

对固定 N,J 和固定 polynomial test，有限 Fourier 表达在垂直边上一致指数衰减；固定次数的有理及 polynomial 因子不能抵消这个衰减。因此可以先作 rectangle identity，再取左右边趋无穷。此证明只需逐固定参数成立，不能据此省略未来同时增长参数的统一估计。

## 3 Rectangle 的方向和 source 的正号

在 y 坐标取 a_−(y)p(−iy)Ω(y)，沿逆时针 rectangle 积分。底边从左到右、顶边从右到左，所以左侧是底边减去高度 M 的正向积分。利用 Pearson 比例，顶边变为 a_+(y)p(−iy+M)Ω(y)。

令 V(x)=r(x)A_−(x)p(x)。因 a_±(ix)=i¹¹A_±(x)=−iA_±(x)，局部有

    U(ik)=−iV(k)，U′(ik)=−V′(k).

由上一节，Res(Uw)=−c(k)[V(k)+kV′(k)]/π。全实轴一半的 rectangle 因子为 πi，故右侧为

    −i Σ_k c(k)[V(k)+kV′(k)].

左侧同样是 −iF_X(A_−p−A_+p(x+M))，两边约去 −i 后正好得到正文的正号 source

    F_X(Lp)=Σ_k c(k)[d(xrA_−p)/dx]_(x=k).

独立 Gaussian-rational QA 逐 monomial 检验上述 i 因子、导数链式因子和半全轴定向。它检验局部代数；strip 的解析条件由前两节的一般证明负责。

F(x^{2e})=(−1)^eℳ_X(t^e a(t)) 与 p(−iy) 的约定完全一致；奇矩为零来自原权与 a(y²) 的偶性。

## 4 从真实积分到 K[X] 的正确延伸

真实积分 identity 先只在 X=Ξ 成立。要延伸到 formal X，必须另核验 X 系数；不能靠“Ξ 是未知数”作多项式比较。

将 a(t)=P(t)/E(t)，P=D_N^5、E=D_J/D_N，在 s_j=−M²j² 的 residue 为 β_j=P(s_j)/E′(s_j)。于是

    [X]F(p)=½Σ_(j=N+1)^J β_j[p(Mj)+p(−Mj)].

因 r 在非零有号节点 u 的 residue 是 −β_|u/M|/(2u)，对第1节有理恒等式取相邻节点 residues，(x+M) 与 x 恰消去该 2u 分母，给

    β_|u/M+1| A_−(u+M)=β_|u/M| A_+(u).

只在两个节点均属于所列正负支撑时使用。正支撑两端、负支撑两端，分别由 A_+ 或 A_− 的显式零因子消去。两条支撑之间的缺口不产生未计算的跨越项。有限换指标因此严格给 [X]F(Lp)=0。

F_X 对 X 仿射。其系数已为零，所以 X=Ξ 的真实 identity 直接迫使代数常数项等于 source。这给出 K[X] identity，不要求 Ξ 代数、非零或超越。

在其它 embeddings，只对 K 中的 c、moments、sources 及转移系数施加 σ；真实 Ξ_σ 重新由相应收敛级数定义，再可代入 X=Ξ_σ。指定 Ξ=0 不能据此传播成其它 Ξ_σ=0。整个形式系统也没有给未知实数赋 p-adic 值。

## 5 五矩及 source 状态的重建

将 source 展开，所需资料恰为 v_k=c(k)r(k)、z_k=c(k)r′(k)：

    S(p)=Σ_k[(A_−p)(k)+k(A_−p)′(k)]v_k
           +Σ_k k(A_−p)(k)z_k.

所有 k=1,…,M−1 都离开 rational nodes，因此分母非零。两个 source 通道是函数值和一阶导数，不能只保留一个。

A_−、A_+ 的 degree 都为11，x¹⁰ 系数分别为 M(J−6N−6) 及其相反数。令 p=x^{2n}，最高次相消后，下一项还含 p(x+M) 的 2nM 贡献，故

    [x^{2n+10}]Lp=−2M(6N+6+n−J)=κ_n.

F 杀掉奇幂，所以 κ_n 乘 u_{n+5}，其余只含 u₀,…,u_{n+4}。在 J<6N+6 时，所有 n≥0 的 κ_n 都严格负，按次数依次重建无除零。

故前五个 even moments 加 2(M−1) 个 source 坐标给足够的环境状态维数 2M+3。它不是最小维数主张，也不是 2M+3 个独立未知 periods。sources 本来来自同一个 c，状态还受实际兼容关系约束。

这里的 raw monomial 补矩使用全部已有低矩，本身不具固定宽度。正文另外证明的 falling-factorial recurrence 与参数转移是不同的两个结论，没有把三者混为一谈。

## 6 最高系数的奇异点确实携带 period 模式

在 J>N 时，[X]ℳ_X(t^e a(t)) 等于 t^e a(t) 在无穷远 Laurent 展开的 t⁻¹ 系数。若 J≥6N+1，首个可非零索引为 e_*=J−6N−1，而且该系数恰为1。因此

    [X]u_e=0，e<e_*；[X]u_(e_*)=(−1)^(e_*).

对于 N<J≤6N+1，仅靠 a 的最高次数不足以保证 u₀ 的 X 系数非零。正文补充的 divided-difference 证明正确：Σβ_j=P[s_(N+1),…,s_J]。全部节点严格位于 P 所有根左侧。令 m=J−N−1≤5N，把 P 看作 5N 个一次因子的乘积，P^(m) 的每项都有恰好 5N−m 个负因子，系数正，故总和严格同号，符号为

    (−1)^(5N−m)=(−1)^(6N−J+1).

divided-difference mean-value theorem 除以 m! 后仍严格非零。N=0 的该范围只有 J=1，P=1，系数直接为1。

所以整个 J>N 域的首次 X 索引确为 max(0,J−6N−1)。在五矩锥域内 e_*≤4，初始五矩必看得到 X。若 J=6N+6+n₀，则 e_*=n₀+5，恰在首次需要恢复该矩时 κ_(n₀)=0；此前五矩及补矩对 X 全部不敏感。这个奇异是实际模式缺失，不能当作可约伪极点。

独立 QA 除共振点外，还系统检验 J≤6N 区域的 divided-difference 符号，避免只验证无穷远容易处理的一侧。J≤N 的 pole-free 情形没有上述 period coefficient，不能套本段索引公式。

## 7 固定宽度 degree recurrence

取 χ(x)=∏_(k=1)^(M−1)(x−k)²。令 p=χf，source 中每个值与一阶导数均为零。对应 C_−=A_−χ(x)、C_+=A_+χ(x+M)，degree s=2M+9。

ψ_n 的 identities ψ_n(x+M)=ψ_n+nMψ_(n−1)、xψ_n=ψ_(n+1)+Mnψ_n 都为精确 polynomial identities。固定 degree 的乘子因此只能向上移动固定个数的 ψ 索引。由于 C_± 同为 monic，最高项相消，范围为 n−1 至 n+s−1，n=0 时从0开始。总项数上界为 s+1=2M+10。

χ 的 x^{2M−3} 系数为 −M(M−1)，χ(x+M) 相应系数为 +M(M−1)。加上 A_± 的次高项及 ψ_n 平移贡献，最高非零系数正好为

    M(2J−12N−2M−10−n).

在 J<6N+6 内，括号小于 2−2M−n，故严格负。独立 QA 检验最高系数、低端零项、n=0 及 homogeneous identity 的常数和 X 部分。

χ 只乘在测试函数中，用于建立关系；原 weight 和 determinant 未被替换。ψ_n 与 monomial 的变基为整数 monic triangular，故没有换基分母，但这不提供 determinant 的幅度或谱隙估计。

## 8 Christoffel 参数步

N 增加1时，a_(N+1,J)(t)=(t+M²(N+1)²)^6a_(N,J)(t)，所以在 x 坐标乘 g(x)=(b²−x²)^6，b=M(N+1)。要保持 J>N，必须 J≥N+2。

新前五矩只用旧 u₀,…,u₁₀；从旧状态补 u₅,…,u₁₀ 恰需 n=0,…,5 六次 κ 除法。随后乘 g 是整数系数线性组合。sources 则按乘法及导数乘法更新为 gv、g′v+gz。

这给出固定维线性 T_N，M 固定时系数在 Q(N,J)，没有 q、X 或 Ξ 出现在转移矩阵里。所有实际信息都在输入状态中。

每一次补矩只除一个 κ_n，故六个绝对值因子的乘积

    δ_N=∏_(n=0)^5 2M(6N+6+n−J)

统一清除整个 T_N 的分母。该结论不仅在实际状态成立；独立程序逐抽象单位列构造 T_N，核验 δ_N T_N 全部为整数。过程没有对 Hankel minor 除法，也不需要未付费正交体系的存在性。

## 9 Geronimus 参数步及其不能跨越的边界

J 增加1时，g₁(x)=a²−x²、a=M(J+1)，并有 F_new(g₁p)=F_old(p)。source 更新的导数项是 +2k v/(a²−k²)²，正号不可变。

新 P₀=A_−^{new}−A_+^{new} 为 even degree-10 polynomial。a 处 A_+^{new} 为零，而 A_−^{new} 给

    D=P₀(a)=2a⁵(a−b)⁶，b=M(N+1).

由于 J>N，a−b=M(J−N)>0，D 非零。P₀ 在 ±a 都等于D，故 Q=(P₀−D)/(a²−x²) 为整数 even polynomial，degree≤8。它的整数性来自 monic up-to-sign polynomial division，不需要插值分母。

于是 F_new(P₀)=D u₀^{new}+F_old(Q)=S_new(1)，恰得正文 u₀ 更新。其余四矩由 u_e^{new}=a²u_(e−1)^{new}−u_(e−1) 得到，只用原五矩和更新 sources。

所有 source 分母由 (a²−k²)² 覆盖；再乘 D，得到

    δ_J=D∏_(k=1)^(M−1)(a²−k²)².

在当前域内各因子均正，δ_J T_J 为整数矩阵。独立 QA 同样核验全部抽象单位列，而不只核验受兼容关系限制的实际向量。

若 J=N，则 a=b，D=0。尤其从 pole-free 起点 (0,0) 进入 (0,1) 的操作不能使用这条求逆公式。正文从已有一根 pole 的 chart 起步，正确避开该边界。J 步本身可在锥域之外用于前五矩更新，但不能据此宣称锥域外五矩仍能恢复整个 functional。

## 10 起点和安全路径

在 (0,1)，a(t)=1/(t+M²)。直接 polynomial division 给

    u_e=M^{2e}(X−H_M)+(−1)^eΣ_(l=0)^(e−1)(−M²)^(e−1−l)m_l.

e=0 的求和为空。sources 为 c(k)/(M²−k²) 与 2kc(k)/(M²−k²)²。原 X 方向明确是

    (1,M²,M⁴,M⁶,M⁸,0,…,0)^T.

它没有被藏进一个假定零的 seed。若从 pole-free 数据开始，任何 X-independent 线性映射作用于零 X 向量仍为零，因此无法补回这个真实自由参数。

安全路径

    (n,n+1) → (n,n+2) → (n+1,n+2)

必须先增 J 再增 N。第一步留出新 pole，第二步满足 J≥N+2；两点均在锥域，所用 κ、D 非零。先走到 (N,N+1)，再增 J 到目标，全部中间点仍在 C。因此覆盖任意 C 中目标，而不只覆盖有限 QA 样本。

N/h→λ>1/2、J=N+h 时，充分大 h 有 h<2N，故 J<3N<6N+6；原目标区域确实被覆盖。对小 h 仍需按实际参数核准。

两条合法路径作用于实际状态一致，因为每步都等于原 functional 的乘除变换。独立 QA 也比较 N-first 与 J-first 两种合法顺序。它不证明任意抽象向量上的无条件平坦性、处处可逆性或矩阵交换律；正文没有作这些额外断言。

## 11 有理斜率参数递推的准确强度

沿 N_n=an+N₀、J_n=bn+J₀，a,b 固定正整数、a<b<6a，取充分大 n 后，先完成 b 个 J 步，再完成 a 个 N 步即可保持合法，中间锥域余量随 n 线性增长。固定长度的转移乘积 T(n) 属于 Mat_(2M+3)(Q(n))。

对任意固定坐标，将它在 n,n+1,…,n+2M+3 的取值分别写成同一个 Y_n 的 row-vector 作用。2M+4 个 rows 在 2M+3 维空间中线性相关，清分母后得到阶至多 2M+3 的 scalar polynomial-coefficient recurrence。这里不需要先假设 T(n) 可逆；有限个特定整数参数的零系数仍按所选充分大区间及原系统处理。

这是固定坐标的跨参数闭合。矩阵 entries 的次数 d+i+j 随 h 增长，growing determinant 也不是一个固定坐标，因此尚不能从这个论证直接获得其固定阶 scalar recurrence。

## 12 付费 degree 和实际矩阵

原 actual matrix 严格为

    A_ij=(−1)^(d+i+j) u_(d+i+j)(X=0).

需要补到 R=d+2h−2。d 留在测试次数中，避免让 Pearson 系统维数随 d 增长，但它真实增加补矩次数、coefficients 高度及原分析费用。它没有被免费去掉。entry 符号还意味着 det A=(−1)^(dh)det[u_(d+i+j)]，行列中的 i、j 符号乘积恰相消。

D_iD_j 基用整数 coefficients 还原即可，不添分母；Loewner 基仍保留原 Vandermonde congruence。指定 Ξ=0 只在把对应真实 Gram 识别为 A 时使用；所有 algebraic transfers 本身不依赖 positivity。其它真实 G_σ 的共同付费正定化和原 exact Schur correction 仍须按原条件保留。

固定状态维数不限制 growing Hankel matrix 的 rank。一个一维参数控制的矩序列也可以产生任意大的满秩 Hankel 矩阵，所以没有 rank≤2M+3 的推论，更没有谱隙由状态维数自动得到的结论。

## 13 总分母与 h² 预算

原 primitive 整数 q 下，已有 H̃_M 清掉 polynomial moments；lcm(1,…,M)² 清掉初始 H_M；∏_(k=1)^(M−1)(M²−k²)² 清掉初始 source 通道。乘积可作固定 C₀，同时清除初始 K[X] coefficients。若另允有理方向，再叠加其固定清分母。

沿安全路径，逐步乘 δ_N、δ_J 得 C_P；重建到 R 时还需

    δ_deg=∏_(n=0)^(max(R−5,−1))2M(6N+6+n−J).

R≤4 时是空乘积1；R=5 时正好有 κ₀ 这一项，端点正确。于是 C_Pδ_deg 清掉所有所需 entries，determinant 的安全 clearing 为其 h 次方。

M 固定、N,J,d+h=O(h) 时，路径长度和补矩次数都是 O(h)，每个 δ 因子的 log 为 O_M(log(h+2))，所以

    log(C_Pδ_deg)=O_(M,q)(h log(h+2)).

在 determinant 层面是 O(h²log h) 的保守费用。这个上界不等于最优分母，也不证明实际费用一定达到此阶；但足以否定“固定状态自动只付 O(h) 总费用”的免费推断。

原 normalization 中每个 entry 的指数为 2(d+5N−h+i+j+1)。按 permutation 求和，determinant 指数为 2h(d+5N)，与正文 (10.6) 一致。原全 finite-place certificate、positive content、conductor stripping、lcm、全部 embeddings、Vandermonde、outer determinant 和完整 Schur correction 均须联合计费。正文没有声称当前粗 transfer clearing 已优于旧证书，也没有将其高度上界转化为新 no-go。

## 14 Meixner–Pollaczek 文献接口

已只读核对 [DLMF 18.19.7](https://dlmf.nist.gov/18.19.E7) 的权规范。取 λ=1，Γ(1+iy)Γ(1−iy)=πy/sinhπy；两个 φ 分别为 π−θ_a/2、θ_a/2，差的指数正好是 ±(π−θ_a)y。因此 yH(y) 的 signed MP difference 系数确为1/(2π)。

对 even rational f，分部积分给 (1/2)∫fw=(1/(2s))∫(yf′+f)H，代入上式后正好是正文的1/(4πs)与 f′+f/y。若 f(0)≠0，配对差会抵消0处表面奇点；拆开单个 MP 项则必须保留主值或原配对规范。paid d≥1 时 y^{2d} 使0处问题消失，但 derivative bilinear 项仍在。

[Bender–Delvaux–Kuijlaars 第2.1节](https://arxiv.org/html/1101.2982v2) 定义的是两个正 MP 权下分别满足的 multiple-orthogonality 条件；第3.3节的 shift integration-by-parts 还有 strip 解析与衰减假设。原对象有 signed derivative functional、growing rational modifications 和 formal period correction，不能直接继承其 normality、interlacing 或四项递推。正文使用的是自己已证明的 sourced contour identity，没有挪用这些未核 hypotheses。

## 15 精确 QA 与最终回执

独立程序 `check_pearson_system_independent.py` 使用审稿者此前自行写的标准库 polynomial/step-M 算术 helpers，并独立实现本轮 source、K[X] 常数和 period coefficient、两个 transfer、free-state matrix denominator、falling recurrence 与安全路径；不导入或执行作者代码来生成独立答案。

检查特别覆盖 N=0、n=0、正负节点的四个支撑端点、Gaussian-rational 定向符号、全部 odd residue basis、cone 内靠近边界的状态、cone 外的真正 period resonance，以及实际 paid degree d=0、1、4 的矩阵与 determinant。一般结论由前面的证明承担，有限断言没有验证未知原关系是否存在。

独立精确 QA 共 13,281 项通过，结果见 `independent-exact-checks.json`。作者原 3,171 项 QA 单独重跑逐字节一致，结果存为 `author-qa-rerun.json`。`verify_input_integrity.py` 核验本轮 manifest、前轮 periodic seed manifest 和前轮独立审稿 manifest，共 137 项声明、117 个唯一文件通过，结果见 `input-integrity-checks.json`。`AUDIT_PROVENANCE.json` 绑定审稿、脚本、结果与全部核验输入；`SHA256SUMS` 为本目录提供逐文件校验。构建回执时再次运行全部 QA 并逐字节比较。

冻结源稿、seed、root lead 均未修改，未远端写入。父任务给出的已发表 commit 只作为父任务来源记录，不冒称为本机 git HEAD。当前已确证的进展是原 actual rational family 的固定维参数连接；下一处仍须证明的接口，是该实际解方向与次数同时增长时的完整 determinant／Schur spectrum 之间的精确或渐近关系。
