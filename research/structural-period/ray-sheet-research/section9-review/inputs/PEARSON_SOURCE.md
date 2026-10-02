# 原实际有理族的 Pearson 残数与固定维参数转移

2026-10-01。新的本地一般推导，待独立审稿。本稿核对了 root 的未审 imaginary-shift lead，并补上其缺失的 contour sources、formal period coefficient 和 Christoffel／Geronimus 转移。只使用原指定实关系 Ξ=0；原猜想尚未解决。

## 0 本轮实际推进

对原 auxiliary family D_N(t)^6/D_J(t)，现在得到一个真正作用于 growing rational family 的有限系统。

- imaginary shift 穿过的全部 poles 给出一个明确的有限 source，由原 c(1),…,c(M−1) 加权；这些项没有被删掉
- 保留 source 时，前五个 even moments 加 2(M−1) 个 source 通道，组成维数 2M+3 的状态。N、J 分别增加1时，有明确的有理系数线性转移
- 参数锥域 J<6N+6 内，可从 (N,J)=(0,1) 沿显示的无奇异路径到达目标。原 N/h>1/2、J=N+h 的渐近区域包含在此锥域内
- 另把固定 source polynomial 乘进测试函数，可得到 falling-factorial moments 的固定宽度齐次递推。宽度与 h 无关，最高系数已明确核对
- formal X 始终保留，因此 X=0 的 actual constants 与 X=Ξ_σ 的各真实积分解都由同一系统处理。付费 d 作为测试次数保留，不需要假定未付费 Gram 正定
- 显式给出每个转移的整数 denominator certificate。该系统不自动改善已有全局 arithmetic certificate

这已超出“一个平方阶乘 seed 闭合”或“固定 h 的 Loewner 消元”：参数 N、J 的原有理族确有固定维的精确转移。它仍不等于 growing-size determinant 的固定阶线性递推，也没有给核心的所需细谱隙或负总预算。

## 1 固定对象与未审线索的验收

M≥3，原 q≠0，c(k)=Σ_a q_a sin(2πak/M)/sin(2π/M)，K=Q(ζ_M+ζ_M⁻¹)。c 为 O_K 值 M 周期奇序列，c(0)=0。记 θ_a=2πa/M，s=sin θ_1，

    H(y)=Σ_a q_a sinh((π−θ_a)y)/sinh(πy)，
    w(y)=−yH′(y)/s。

H 是偶 meromorphic 函数，w 也是偶函数。逐项利用整数倍 iπ 的 sinh 公式，严格有

    H(y+iM)=H(y)，w(y+iM)=(y+iM)w(y)/y。             (1.1)

后一式理解为 meromorphic identity，包括可去点，不是避开 poles 后的无残数 contour rule。

令

    D_n(t)=∏_{k=1}^n(t+(Mk)²)，
    a_{N,J}(t)=D_N(t)^6/D_J(t)，N≥0，J>N。

先不把 y^{2d} 吸入权，定义 Ω_{N,J}(y)=a_{N,J}(y²)w(y)。直接逐因子相消得到 root lead 的公式

    D_n((y+iM)²)/D_n(y²)
      =y(y+iM(n+1))/[(y−iMn)(y+iM)]，                (1.2)

以及

    Ω(y+iM)/Ω(y)
      = y^4(y+iM(N+1))^6(y−iMJ)
        /[(y+iM)^4(y−iMN)^6(y+iM(J+1))]。             (1.3)

n=0 的 (1.2) 两边相同的因子要约掉；它仍是合法有理恒等式。若吸入 y^{2d}，(1.3) 额外乘 ((y+iM)/y)^{2d}，正好恢复 lead 所写指数 2d−4。

已读的 primary sources 为 [DLMF 18.19.7](https://dlmf.nist.gov/18.19.E7) 和 [Bender–Delvaux–Kuijlaars 第2.1及3.3节](https://arxiv.org/html/1101.2982v2)。前者核对 MP 权的规范；后者的正权、多重正交与四项递推不直接适用于这里的 signed derivative functional。本文的转移不援引其未满足的 hypotheses。

root lead 仍作为未审输入绑定其原 SHA256，不倒写为既成证明。其它实际泛函、归一化、全地方 certificate 和已发表 square-seed 的冻结路径及 SHA256 在 PROVENANCE.json 中列出。

## 2 全部 contour poles 与 source 的精确值

### 2.1 内部整数 poles

在 y=ik，1≤k≤M−1 附近，令 z=y−ik。直接展开 numerator 和 sinh πy，得到

    H(y)=−i s c(k)/(πz)+O(1)，
    w(y)=k c(k)/(πz²)−i c(k)/(πz)+O(1)。             (2.1)

c(k)=0 时，这些 principal parts 为零；不能把所有 k 都视为真正 poles。

对在 ik 解析的 U，

    Res_{y=ik}(U(y)w(y))
      =c(k)[kU′(ik)−iU(ik)]/π。                     (2.2)

### 2.2 边界与无穷远

在0，H 偶解析、H′(0)=0、w(y)=O(y²)。由 (1.1)，H′ 在每个 iMk 也为0，因而 w 在非零 iMk 至少有一重零。a_{N,J}(y²) 在这些节点即使有 simple pole，也被该零消去。因此 Ω 在 strip 边界的0和iM都解析，包括 N=0 的情形，无需凭空加入半个 residue。

strip 内部没有来自 a_{N,J} 的 poles，因为它的节点都是 iM 的整数倍。对固定 polynomial test，所有 vertical sides 在 Re y→±∞ 时趋零：原有限 Fourier 表达给 uniform exponential decay，rational multiplier 和 polynomial test 只给固定次幂增长。这里先固定 N,J 和测试次数完成 contour identity；不把这一段误读为同时增长参数的统一渐近估计。

## 3 原系数域上的 sourced Pearson identity

为消掉不必要的 i，定义作用于 K[x] 的 even functional

    F_{N,J,X}(x^{2e})=(−1)^eℳ_X(t^e a_{N,J}(t))，
    F_{N,J,X}(x^{2e+1})=0。                         (3.1)

在真实 X=Ξ 下，它等于 (1/2)∫_R p(−iy)Ω(y)dy。以下简记 F_X。

定义两个 degree 11、整数系数 monic polynomials

    A_−(x)=x^4(x−M(N+1))^6(x+MJ)，
    A_+(x)=x^4(x+M(N+1))^6(x−MJ)，                   (3.2)

以及 r_{N,J}(x)=a_{N,J}(−x²)。在 k=1,…,M−1 处，该 rational function 及其导数均有限。

对任意 polynomial p，令

    L_{N,J}p=A_−(x)p(x)−A_+(x)p(x+M)，
    S_{N,J}(p)=Σ_{k=1}^{M−1}c(k)
           [d/dx(x r_{N,J}(x)A_−(x)p(x))]_{x=k}。   (3.3)

则完整 identity 为

    F_{N,J,X}(L_{N,J}p)=S_{N,J}(p)，                 (3.4)

且 (3.4) 是 K[X] 中的恒等式，不只在某个实际 period 值成立。

### 3.1 Contour 证明的方向和常数

在 y 坐标令 a_−(y)=y^4(y−iM(N+1))^6(y+iMJ)，a_+(y)=y^4(y+iM(N+1))^6(y−iMJ)。由 (1.3)，a_−(y+iM)Ω(y+iM)=a_+(y)Ω(y)。沿高度 M 的正向 rectangle 积分 a_−(y)p(−iy)Ω(y)，底边减顶边恰为该 difference functional。

由 (2.2)，半个全实轴积分的 source 是 Σc(k)[U(ik)+ikU′(ik)]。又 a_±(ix)=−iA_±(x)，相同的 −i 在两边约掉，严格得到 (3.3)–(3.4) 于 X=Ξ。

### 3.2 Formal period coefficient 也被精确消去

写 E=D_J/D_N、s_j=−(Mj)²、β_j=D_N(s_j)^5/E′(s_j)。则 [X]F_X 是有限 even discrete functional

    B(p)=1/2 Σ_{j=N+1}^J β_j[p(Mj)+p(−Mj)]。         (3.5)

从 (1.3) 的 rational 部分，或比较 r_{N,J} 在相邻 poles 的 residues，得对内部相邻有号节点 u、u+M：

    β_{|u/M+1|}A_−(u+M)=β_{|u/M|}A_+(u)。           (3.6)

只在两个节点都属于 ±M{N+1,…,J} 时使用此式。边界项严格为零：A_+ 在 u=MJ 和 u=−M(N+1) 为0，A_− 在 u=M(N+1) 和 u=−MJ 为0。因此有限换指标给

    B(L_{N,J}p)=0。                                 (3.7)

F_X 对 X 仿射。由已证明的真实积分 identity 及 (3.7)，常数项也等于 S，故得到完整 K[X] identity。这个推理不需要 Ξ 代数、非零或超越，更不需要其它嵌入的 Ξ_σ=0。

## 4 五个 even moments 与固定 source 通道

设

    u_e=F_X(x^{2e})，e≥0，
    v_k=c(k)r_{N,J}(k)，z_k=c(k)r′_{N,J}(k)，1≤k<M。

对任意 p，source 只需这些 2(M−1) 个通道：

    S(p)=Σ_k[(A_−p)(k)+k(A_−p)′(k)]v_k
                    +Σ_k k(A_−p)(k)z_k。            (4.1)

取 p=x^{2n}，写 P_n=L_{N,J}(x^{2n})。其最高项 degree 2n+10 的系数恰为

    κ_n=−2M(6N+6+n−J)。                             (4.2)

证明：A_− 和 A_+ 的 x^{10} 系数分别是 M(J−6N−6) 与其相反数；shift 的 x^{2n−1} 系数另贡献 −2nM。

因为 F_X 杀掉奇次幂，(3.4) 给出

    u_{n+5}=[S(x^{2n})−Σ_{e=0}^{n+4}[x^{2e}]P_n·u_e]/κ_n。 (4.3)

在锥域

    C={N≥0，J>N，J<6N+6}                            (4.4)

中，κ_n 对全部 n≥0 都非零。因此完整 moment functional 由前五个 u_0,…,u_4 和全部 source 通道唯一重建。

(4.3) 的 raw monomial 递推使用全部较低 moments，本身不是固定宽度。下面分别给真正的固定宽度 degree recurrence 和固定维 N,J transfer，避免混淆三件事。

### 4.1 最高系数的共振恰可携带原 period 模式

以下始终要求 J>N。若 J≤N，则 a_{N,J} 是 polynomial，全部 moments 都没有 X，不能使用本段的首次索引公式。

在无穷远 a_{N,J}(t)=t^{6N−J}(1+O(t⁻¹))。因此 [X]u_e 等于 (−1)^e 乘 t^e a_{N,J}(t) 的 t⁻¹ 系数。若 J≥6N+1，则首次非零恰在

    e_*=J−6N−1，[X]u_{e_*}=(−1)^{e_*}；
    [X]u_e=0，0≤e<e_*。                             (4.5)

特别 J=6N+6+n₀、n₀≥0 时，前五个 moments 和此前补矩都看不到 X，而 κ_{n₀}=0 正发生在第一次需要恢复 u_{n₀+5} 时。该奇异不是可随手约掉的伪极点，它确实容纳原 formal period 信息。

在 N<J≤6N+1，u₀ 的 X 系数也可严格证明非零。令 h=J−N、P(t)=D_N(t)^5，它等于 P 在 s_{N+1},…,s_J 上的 h−1 阶 divided difference。全部节点严格位于 P 所有根的左侧。若 h−1≤5N，则 P 的 h−1 阶导数的每个 product-rule 项都含相同数目的负因子，故各项同号且严格非零；divided-difference mean-value theorem 给同一结论。若 N=0，允许的这一情形只有 h=1，此时 P=1，divided difference 直接为1。

所以在完整 J>N 域内，首次 X 索引确为 max(0,J−6N−1)。其中 J≤6N 的非零性来自刚才的严格导数符号证明，不是仅靠无穷远次数。在 C 内，前五个 X coefficients 因而必不全为零；也可由 source 与 X 独立及 (4.3) 反证得到。

这解释了为何本稿从带一个 pole 的初始 chart 起步，也说明不能把锥域外的同一五矩截断当作无条件完备状态。

## 5 固定宽度的 falling-factorial recurrence

取固定 polynomial

    χ(x)=∏_{k=1}^{M−1}(x−k)²，deg χ=2M−2。

在 (3.4) 令 p=χf，source 的值与一阶导数都为0。故

    F_X(C_−f−C_+f(x+M))=0，
    C_−=A_−χ(x)，C_+=A_+χ(x+M)。                    (5.1)

两系数均 degree s=2M+9。以整数 monic falling-factorial basis

    ψ_n(x)=∏_{j=0}^{n−1}(x−Mj)，ψ_0=1

表示，则

    ψ_n(x+M)=ψ_n(x)+nMψ_{n−1}(x)，
    xψ_n=ψ_{n+1}+Mnψ_n。                            (5.2)

第二式说明任何固定 degree polynomial 乘子只有固定宽度。由 (5.1)–(5.2) 精确得到

    C_−ψ_n−C_+ψ_n(x+M)
       =Σ_{j=n−1}^{n+s−1} b_{n,j}(N,J,M)ψ_j，        (5.3)

n=0 时下限取0。全部 b 是 n,N,J,M 的整数 polynomial，可按 (5.2) 构造。最高系数为

    b_{n,n+s−1}=M(2J−12N−2M−10−n)。                 (5.4)

因此 moments F_X(ψ_n) 的 homogeneous recurrence 至多有 s+1=2M+10 项，真正与 h 无关。锥域 (4.4) 内，(5.4)<0：其括号小于 2−2M−n。无正 n 奇异点。

这里 polynomial χ 只是用于推出 identity，并未取代原权或原 determinant。由 monic integer basis 变换没有额外分母；若需要反推矩阵的大小，仍必须还原实际 basis 和已登记 normalization。

## 6 固定维 Christoffel 转移 N 增加1

定义状态向量

    Y_{N,J}(X)=(u_0,…,u_4,v_1,…,v_{M−1},z_1,…,z_{M−1})^T，
    dim Y=2M+3。                                   (6.1)

在 J≥N+2 时，令 b=M(N+1)，g(x)=(b²−x²)^6。原有理函数恒等式给

    F_{N+1,J,X}(p)=F_{N,J,X}(g p)。                  (6.2)

把 (4.3) 用 n=0,…,5，重建 u_5,…,u_{10}，然后计算

    u_e^{new}=Σ_{l=0}^6 binom(6,l)b^{2(6−l)}(−1)^l u_{e+l}，0≤e≤4。 (6.3)

source 通道更新为

    v_k^{new}=g(k)v_k，
    z_k^{new}=g′(k)v_k+g(k)z_k。                     (6.4)

这明确构造一个 (2M+3)×(2M+3) 的有理矩阵 T_N(N,J)，使 Y_{N+1,J}=T_N Y_{N,J}。其系数在 Q(N,J)，M 是固定整数；q、X 和未知实 period 均不进入转移矩阵。

这里仅用了有限的六次补矩，不需要先建立未付费正交多项式、证明 quasi-definiteness 或对任意 Hankel minor 作除法。

## 7 固定维 Geronimus 转移 J 增加1

设 J>N，a=M(J+1)，b=M(N+1)，g_1(x)=a²−x²。原定义严格给

    F_{N,J+1,X}(g_1p)=F_{N,J,X}(p)。                 (7.1)

先更新 source：

    v_k^{new}=v_k/(a²−k²)，
    z_k^{new}=z_k/(a²−k²)+2k v_k/(a²−k²)²。         (7.2)

令 P_0^{new}=A_−^{new}−A_+^{new}，使用新参数 (N,J+1)。它是 degree 10 的 even polynomial，且

    D:=P_0^{new}(a)=2a^5(a−b)^6≠0。                 (7.3)

这里 a−b=M(J−N)>0；初次从无 pole 的 J=N 进入 J=N+1 会令它为0，所以本构造从 (0,1) 开始，绝不在该边界偷除0。

定义整数 polynomial

    Q(x)=[P_0^{new}(x)−D]/(a²−x²)，deg Q≤8。         (7.4)

由 (7.1) 和新参数的 (3.4)，直接得到

    u_0^{new}=[S_{N,J+1}(1)−F_{N,J,X}(Q)]/D，        (7.5)
    u_e^{new}=a²u_{e−1}^{new}−u_{e−1}，1≤e≤4。       (7.6)

F_old(Q) 只用原五个 even moments；S_new 用 (7.2) 更新后的 source。于是得到同一固定维数的有理矩阵 T_J(N,J)。这一步把 Geronimus 的自由零次 moment 用实际 Pearson source 精确确定，而没有把新 pole period 当作一个独立未知量。

式 (7.1)–(7.6) 本身只要求 J>N；如要继续用五矩重建，目标也应在 (4.4) 中。

## 8 初始状态与到全部目标的无奇异路径

起点取 (N,J)=(0,1)，此时 a_{0,1}(t)=1/(t+M²)。直接 polynomial division 给

    u_e^{0,1}=M^{2e}(X−H_M)
       +(−1)^eΣ_{l=0}^{e−1}(−M²)^{e−1−l}m_l，0≤e≤4。 (8.1)

e=0 的和为空。source 为

    v_k^{0,1}=c(k)/(M²−k²)，
    z_k^{0,1}=2k c(k)/(M²−k²)²。                    (8.2)

因此初始数据全部明确位于 K[X]，只含 m_0,…,m_3、有限 H_M、c(k) 和同一个 X。

source 坐标与 X 独立，彼此也带有由同一个 c 导出的关系；状态维数 2M+3 是足够的环境维数，不是声称有 2M+3 个独立未知 periods。起点 X 方向为 (1,M²,M⁴,M⁶,M⁸,0,…,0)^T，明确非零。若从 pole-free (0,0) 开始，任何 source-only 线性转移都不能凭空重新产生 X；本稿没有这样做。

要到任意 (N,J)∈C，可先重复

    (n,n+1) →(n,n+2) →(n+1,n+2)，

即先 T_J 再 T_N，直到 (N,N+1)，再连续增加 J。所有中间点都在 C，且所需 D、κ_n 均非零。故全族固定系统不是只在少量测试参数成立。

原 J=N+h、N/h→λ>1/2 时，充分大 h 有 J<3N<6N+6。它完全落在本稿覆盖的参数锥域；小 h 可按原具体 N,J 逐一核准是否在 C，不能免费由极限替代。

两条合法路径作用于实际初始状态必然给同一个 actual functional，因为每个步骤都由原定义导出。本稿不额外断言两个转移矩阵在任意抽象向量上处处可逆或无条件 commute；source 通道本来满足实际兼容关系。

### 8.1 有理斜率上的真正参数递推

若 N_n=an+N_0、J_n=bn+J_0，a,b 为固定正整数，a<b<6a，且从足够大的 n 开始位于 C，则每轮按有限次 T_J、T_N 的合法路径给

    Y_{n+1}=T(n)Y_n，T(n)∈Mat_{2M+3}(Q(n))。         (8.3)

路径长度 a+b 与 n 无关；充分大的锥域余量保证中间点合法。各固定坐标因此满足阶至多 2M+3 的某个 scalar polynomial-coefficient recurrence，可用有限线性消元构造。这个结论覆盖原 λ=a/(b−a)>1/2 的有理斜率子族。

(8.3) 是前五矩与 source 的跨 N,J closure。它不把矩阵中随 h 增长的 row／column index 或 growing determinant 一并偷换成固定坐标。

## 9 付费次数和原 actual determinant 的精确还原

对于 h=J−N 和原付费 d，矩阵严格为

    A_{ij}=ℳ₀(t^{d+i+j}a_{N,J}(t))
           =(−1)^{d+i+j}u_{d+i+j}(X=0)，0≤i,j<h。   (9.1)

只需从状态补矩到 R=d+2h−2。d 没有被吸进 Pearson 权，因此固定参数系统维数不随 d 增长；它仍真实增加了重建次数、矩阵尺度和分析费用。不能把 paid d 当作消失。

若使用实际 D_iD_j square basis，直接用其整数 coefficients 展开即可，degree≤i+j，不加分母。若使用 Loewner basis，则仍必须保留原 Vandermonde congruence。

共同正定化只能在指定条件下对真实 G_σ 使用。在本稿代数转移过程中完全不需要其正定性；因此没有把 entrywise positivity 误写为 PSD，也没有提前删去 exact Schur correction。

状态固定维数不意味着 A 的 rank≤2M+3。例如一个单参数 moment sequence 的任意大的 Hankel matrix 也可满秩。要控制当前 core，仍需对 (9.1) 中完整 growing determinant 或其精确 Schur complement 进行相消分析。

## 10 全部转移分母的显示证书

以下给出安全 certificate，不宣称最优或已有净收益。

### 10.1 N 步

在 C 内令

    δ_N(N,J)=∏_{n=0}^5 2M(6N+6+n−J)。               (10.1)

六次补矩分别只除以 κ_n。其它 multipliers、source 系数和 (6.3) 都整。因此

    δ_N T_N ∈Mat_{2M+3}(Z)。                        (10.2)

这里依次产生的分母用乘积一次全部覆盖，不把“固定次数”错当成“没有分母”。

### 10.2 J 步

令 a=M(J+1)、b=M(N+1)，

    δ_J(N,J)=2a^5(a−b)^6 ∏_{k=1}^{M−1}(a²−k²)²。   (10.3)

它非零，且由 (7.2)–(7.6)

    δ_J T_J ∈Mat_{2M+3}(Z)。                        (10.4)

Q 的整数性由 monic up-to-sign polynomial division 保证；其 even numerator 在 ±a 都为0，没有未计入的 interpolation denominator。

### 10.3 初始、补矩与总账

可取一个固定正整数 C_0 清掉 (8.1)–(8.2) 的全部 K[X] coefficients。保守选择可由已有 H̃_M、lcm(1,…,M)² 和 ∏_{k=1}^{M−1}(M²−k²)² 的乘积组成；M,q 固定，但最后的 determinant 费用仍是其 h 次方。

沿指定路径 P 置 C_P=C_0∏_{P的N步}δ_N∏_{P的J步}δ_J。补到 R 时，再乘

    δ_deg=∏_{n=0}^{max(R−5,−1)}2M(6N+6+n−J)，        (10.5)

上限为−1时乘积为1。于是 (C_Pδ_deg)u_e∈O_K[X]，0≤e≤R；原实际 determinant 的安全 clearing 为 (C_Pδ_deg)^h。

在 M 固定、N,J,d+h=O(h) 的目标区域，显示乘积只给

    log(C_Pδ_deg)=O_M,q(h log(h+2))。

这在 determinant 层面可达 O(h²log h)，所以不能据固定状态维数就宣称 arithmetic cost 仅 O(h)。已有 actual-content 的 factorial positive content、conductor stripping、lcm 和全部嵌入账本仍必须联合使用；本稿没有证明这套粗 clearing 替换旧 certificate 会变好。

原 normalization 仍为

    Ā_{ij}=(Mh)^{−2(d+5N−h+i+j+1)}A_{ij}，
    det A=(Mh)^{2h(d+5N)}det Ā。                     (10.6)

该因子、Loewner Vandermonde、outer-block determinant 及完整 Schur correction 都未在转移中消失。

## 11 MP 文献接口的真实范围

按 DLMF 的规范，W_φ(y)=Γ(1+iy)Γ(1−iy)e^{(2φ−π)y}。由 Γ(1+iy)Γ(1−iy)=πy/sinhπy，lead 的 exact identity 正确：

    yH(y)=1/(2π)Σ_a q_a[W_{π−θ_a/2}(y)−W_{θ_a/2}(y)]。 (11.1)

这是 signed difference，且 yH 是奇函数。对 even rational f、实轴无 poles、具有足够衰减乘子，分部积分给

    1/2∫_R f(y)w(y)dy
      =1/(4πs)Σ_a q_a∫_R[f′(y)+f(y)/y]
          [W_{π−θ_a/2}(y)−W_{θ_a/2}(y)]dy。          (11.2)

若 f 在0不为零，单独拆开的 MP 项有 1/y 奇点，只能在配对或正确主值规范下处理。原 paid d≥1 时 f 含 y^{2d}，则这个0处问题消失，但 f′ 仍引入 derivative／Sobolev 型 bilinear 项与 rational modifications。

所读 multiple MP 论文第2.1节研究两个正权下的分别正交条件，并在该体系给四项递推。原对象是 finite signed sum 的 derivative functional，含 growing numerator、denominator 和一个 period correction。本文没有验证可将它识别为该论文的同一多重正交体系，因此没有挪用其 normality、实根 interlacing、recurrence coefficients 或 equilibrium conclusion。这里真正使用的是已经直接证明的 contour/source identity。

## 12 已解决的接口与尚缺的下一步

现在已有一个含原 formal X、所有 contour sources、全部 parameter poles 的有限有理 N,J 系统；它不是仅根据 periodic Pearson 猜测出来的。

目前尚缺的是把这个 exact parameter connection 与 degree 同时增长时的 determinant 或 Schur spectrum 联系起来。可能的下一项工作是对固定系统的实际解方向作渐近分解，再追踪 (9.1) 的 growing minors；也可以寻找由 (5.3) 和两个 parameter transports 共同约束的 determinant identity。但在给出这种一般论证前，不能把前五矩的 P-recursiveness 宣称为原 determinant 的固定阶闭合，更不能据此宣布所需相消发生。

全实／全部 finite-place 的旧账本保持有效。本稿不修改先前障碍的范围，也不把尚未控制的 transfer 高度视作一个新 no-go。

## 13 原创精确 QA 与封存

同目录脚本只用 Python 标准库 Fraction。它独立从 Bernoulli polynomial part 与实际 pole assignment 计算原 functional，再逐 c 的 odd residue basis 核对 sourced Pearson 的常数项和 X coefficient、五矩补全、两个固定状态转移、homogeneous falling-factorial recurrence、无奇异完整路径、paid d 的实际矩阵和 determinant 重建。另对抽象状态逐列构造整个转移矩阵，核验 (10.2)、(10.4) 的 denominator certificates，并核验 Pearson 共振处首次出现的 period coefficient。共3,171项精确断言通过。

一般定理来自本文的 contour、residue balance 和 algebraic identities；有限 QA 不代替证明，不测试未知原关系是否存在，也未使用数值 period。结果与来源 SHA256 另见 exact-checks.json、PROVENANCE.json。

未远端写入，未修改 frozen seed 或 root lead。原猜想、所需细核心谱隙和负全局预算尚未解决。
