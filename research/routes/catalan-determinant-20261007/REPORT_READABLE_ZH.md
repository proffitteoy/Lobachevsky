# Catalan 行列式方法向 Milnor–Lobachevsky N=12 的移植

> 维护说明（2026-10-07）：完整阅读副本保留全部提交正文，只补说明、稳定锚点与数学分隔符规范。原件为 [REPORT_ZH.md](REPORT_ZH.md)。原稿中的“已读取”和“上一条回复”表示提交者来源审读及提交过程，不自动代表维护者本机复算或当前排序；维护者正文、程序与选定一手来源核对见[统一接入记录](../../../history/docs/general-three-intake-2026-10-07.md)，指纹及实际执行见[统一收据](../general-regulator-20261007/INTAKE_REPLAY.json)。主猜想及 N12 完整无关性仍未证明；当前对象见[证明地图](../../structural-period/ACTIVE_PROOF_MAP_ZH.md)。


日期：2026-10-07。

**结论：本轮没有证明 N=12 猜想，也没有闭合原 Rodrigues 的 BLOCKER 或原 transport 的 CDT 预算。** 本轮构造了一个不同于旧辅助数的新行列式族，完成了原关系的精确对齐、十二个固定基块的全有理方向非零证书、素数尺度压缩和无限子列非零性，并给出了作用于同一对象的完整有限处上界与实处上界。现有两项上界不够形成整数矛盾。

以下是本轮推导和本地复核结果，未经外部独立审定，不声明文献优先权。有限程序检查与证明中的全阶论证分别列出。

## 1. 接入边界与来源

已经阅读原仓库的 README、AGENT、docs/problem.md、research/status.md、proof/MAIN.md、proof/BLOCKER.md，以及实际 B 配对报告。原主链仍使用固定的 Rodrigues 完整和；本稿没有把新行列式的结论记到旧辅助数上，也没有把它记作原 source 的一般 B 配对非零定理。

直接借鉴的是 OpenAI Catalan 手稿 `nonvanishing.tex` 中“先清 p² 层、按剩余类分块、将增长的矩阵压缩为固定基块”的论证组织。手稿原来的行、核和三块 48×48 证书没有原样复用；下面的矩阵恒等式和十二块 2×2 证书重新推导。本文不以“Catalan 常数已经被证明无理”为前提。

原问题不加入常数 1。特别是 N=4 的 Milnor 目标只是一个数非零，不能把 Catalan 的无理性与那个目标等同。

本次读到的源文件 Git blob SHA：

| 文件 | SHA |
|---|---|
| Lobachevsky/docs/problem.md | ce2c3bfbb6d18ce60565ed77769ff31c15de5109 |
| Lobachevsky/proof/MAIN.md | dd9c4dbd1954a7a1de4d0688f89410a25227da6f |
| Lobachevsky/proof/BLOCKER.md | c77ef3c1a3fab4be08c9d46fdcc504a10fe7c51b |
| Lobachevsky/research/status.md | 3823b5f4989fa8a46cf4fe456bd72288fa4946c8 |
| openai/math/.../nonvanishing.tex | 0fc7c72efd7643026c914a5b77987005765544fb |

来源入口：

- [项目目标](https://github.com/proffitteoy/Lobachevsky/blob/main/docs/problem.md)
- [原主证明](https://github.com/proffitteoy/Lobachevsky/blob/main/proof/MAIN.md)
- [原缺口](https://github.com/proffitteoy/Lobachevsky/blob/main/proof/BLOCKER.md)
- [Catalan 手稿的矩与行](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex)
- [Catalan 手稿的非零性](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/nonvanishing.tex)
- [素数定理的标准形式，NIST DLMF §27.12](https://dlmf.nist.gov/27.12)

## 2. 固定目标、系数域与周期权

固定非零整数方向 q=(q₁,q₅)，令

$$
a=q_1+q_5,\qquad b=q_1-q_5,\qquad K=\mathbb Q(\sqrt3),
\qquad
\xi_q=4\{q_1\Lambda(\pi/12)+q_5\Lambda(5\pi/12)\}.
$$

这与仓库 N=12 的共同归一化一致，因为 sin(π/6)=1/2。定义 12 周期的代数整数序列

$$
U_q(k)=2q_1\sin(k\pi/6)+2q_5\sin(5k\pi/6).
$$

其一个周期 k=1,…,12 为

$$
a,\ \sqrt3b,\ 2a,\ \sqrt3b,\ a,\ 0,
-a,\ -\sqrt3b,\ -2a,\ -\sqrt3b,\ -a,\ 0.
$$

于是

$$
\xi_q=\sum_{k\ge1}\frac{U_q(k)}{k^2},\qquad
S_d(m;q)=\sum_{k=1}^{m}\frac{U_q(k)}{k^d}\in K\quad(d=1,2),
\qquad S_d(0;q)=0.
$$

此后所有 q 固定，不允许随行列式阶数或素数变化。

## 3. 首先排除一个容易误用的构造

直接使用移位尾和 H_m=∑_{k≥1}U_q(k)/(k+12m)² 时，H_m=ξ_q−S₂(12m;q)。因此其 Hankel 矩阵中的周期系数矩阵是全 1 矩阵，秩只有 1。将它写成“大行列式”并不自动获得全秩的周期消去机制。

这项秩计算只诊断该直接构造，不是所有 Hankel 方法的不可能性定理。本轮改用两个独立分母索引，使周期系数成为单位矩阵。

<a id="aligned-family"></a>

## 4. 精确移植一：只保留原关系，周期系数满秩

对 r,s=0,…,n−1 定义代数矩阵 Aₙ(q)：

$$
(A_n(q))_{rs}=
\begin{cases}
-S_2(12r;q),&r=s,\\[3pt]
\dfrac{S_1(12s;q)-S_1(12r;q)}{12(s-r)},&r\ne s.
\end{cases}
\qquad \Delta_n(q)=\det A_n(q)\in K.
\tag{4.1}
$$

**命题 4.1。** 定义实矩阵

$$
(M_n(q))_{rs}=\sum_{k\ge1}
\frac{U_q(k)}{(k+12r)(k+12s)}.
$$

则有精确恒等式

$$
\boxed{M_n(q)=A_n(q)+\xi_q I_n.}
\tag{4.2}
$$

证明：对角线用 12 周期性移位。非对角线对两个分母作部分分式，并分别移位。两个收敛的一次分母级数之差使共同常数消去，只剩 S₁ 的有限差；这给出 (4.1)。一次分母级数的收敛来自 U 的零均值周期性，原二次分母级数绝对收敛。

特别地，**仅在指定实嵌入中假设 ξ_q=0，就有 Aₙ=Mₙ**。不要求每个 Lobachevsky 值分别属于 K，也没有将实周期关系作 Galois 共轭。

这里甚至不出现 π²、π 或对数附加周期；十二步移位精确消掉了一次分母共同常数。

### 4.1 同一矩阵的积分核

生成函数是

$$
W_q(t)=\sum_{k\ge1}U_q(k)t^{k-1}
=\frac{a(1+t^2)+\sqrt3bt}{1-t^2+t^4}.
\tag{4.3}
$$

所以

$$
(M_n(q))_{rs}=\int_0^1\int_0^1
x^{12r}y^{12s}W_q(xy)\,dx\,dy.
\tag{4.4}
$$

交换求和和积分可先对部分和进行，亦可使用绝对可积级数，因为 ∑|U_q(k)|/k² 收敛。分母在 [0,1] 上至少为 3/4，故核连续有界。

<a id="residue-blocks"></a>

## 5. 精确移植二：2p×2p 压缩成十二个 2×2 基块

固定素数 p>23，p≡1 (mod 12)，令 n=2p。在 K 中取任一 p 上方素理想 𝔭，采用 v_𝔭(p)=1 的规范。

对 v=0,…,11 定义固定矩阵

$$
B_v(q)=
\begin{pmatrix}
-S_2(v;q)&\{S_1(12+v;q)-S_1(v;q)\}/12\\
\{S_1(12+v;q)-S_1(v;q)\}/12&-S_2(12+v;q)
\end{pmatrix}.
\tag{5.1}
$$

这些矩阵只需要 k≤23 的有限有理运算。

**命题 5.1（剩余类压缩）。** 按顺序 (i,p+i)，i=0,…,p−1 同时排列行列，则

$$
p^2 A_{2p}(q)\bmod\mathfrak p
=\bigoplus_{i=0}^{p-1} B_{\lfloor12i/p\rfloor}(q)\bmod\mathfrak p.
\tag{5.2}
$$

证明分三步。

写 r=pr₀+i，s=ps₀+j，r₀,s₀∈{0,1}，0≤i,j<p。所有调和和的截断 k≤24p−12<p²，故分母只含一层 p；平方分母最多两层。

对角线乘 p² 后，只有 k=pℓ 的项存活。由 p≡1 (mod 12)，U_q(pℓ)=U_q(ℓ)，并且

$$
\left\lfloor\frac{12r}{p}\right\rfloor=12r_0+\left\lfloor\frac{12i}{p}\right\rfloor.
$$

这给出基块的两个对角元。

若 i≠j，则 s−r 不被 p 整除；S₁ 的每项至多含 p⁻¹，乘 p² 后非对角元为零。若 i=j、r₀≠s₀，则 s−r=p(s₀−r₀)，一次分母和中的 k=pℓ 项恰好留下 (5.1) 的非对角元。全部计算均在先清 p² 层后进行，没有对非整元素直接取模。

令 k₀=(p−1)/12。floor(12i/p)=0 出现 k₀+1 次，其余 11 个值各出现 k₀ 次。因此同时排列行列不改变行列式，得到

$$
\boxed{
 p^{4p}\Delta_{2p}(q)
 \equiv\det B_0(q)
 \left(\prod_{v=0}^{11}\det B_v(q)\right)^{(p-1)/12}
 \pmod{\mathfrak p}.
}
\tag{5.3}
$$

这是真正的全尺度公式；检查几个 p 不构成它的证明，证明是上述有限分母层与剩余类计算。

<a id="nonvanishing"></a>

## 6. 十二个基块对所有非零有理方向均非零

写

$$
S_2(v)=A_0a+\sqrt3B_0b,\quad
S_2(12+v)=A_1a+\sqrt3B_1b,
\quad
\frac{S_1(12+v)-S_1(v)}{12}=Ca+\sqrt3Db.
$$

这些 A₀、B₀、A₁、B₁、C、D 全是显式有理数；这里的标量 B₀、B₁ 与矩阵符号只在本段局部使用。于是

$$
\det B_v(q)=\alpha_v a^2+\beta_v\sqrt3ab+3\gamma_v b^2,
$$

$$
\alpha_v=A_0A_1-C^2,\quad
\beta_v=A_0B_1+A_1B_0-2CD,\quad
\gamma_v=B_0B_1-D^2.
\tag{6.1}
$$

`results/BASE_BLOCK_CERTIFICATE.md` 给出了全部 36 个精确分数。标准库 Fraction 独立计算得到如下精确符号表：

| v | αᵥ | βᵥ | γᵥ |
|---|---:|---:|---:|
| 0 | − | − | − |
| 1 | + | + | − |
| 2,…,11 | + | + | + |

例如 v=0：

$$
\det B_0(q)=
-\frac{1493284}{108056025}a^2
-\frac{611}{59400}\sqrt3ab
-\frac{147}{25600}b^2.
$$

**命题 6.1。** 对每个非零 (a,b)∈ℚ²，所有 det Bᵥ(q) 均非零。

证明：若 ab≠0，则 √3 的系数 βᵥab 是非零有理数，无法与有理部分 αᵥa²+3γᵥb² 相消。若 a=0 或 b=0，则 γᵥ或 αᵥ非零给出结论。此处使用的是系数分解与全部 36 个有理数非零，不是对 q 的有限高度搜索。

### 6.1 全阶非零性定理

**定理 6.2。** 对每个固定 q∈ℤ²\{0}，存在一个可计算的非零整数 E(q)，使每个满足 p>23、p≡1 (mod 12)、p∤E(q) 的素数，以及每个 p 上方素理想 𝔭，都有

$$
\boxed{v_{\mathfrak p}(\Delta_{2p}(q))=-4p.}
\tag{6.2}
$$

特别地，Δ₂ₚ(q)≠0，且这样的 p 有无限多个。结论不需要先假设 ξ_q=0。

证明：取 E(q) 为十二个非零有理数 N_{K/ℚ}(det Bᵥ(q)) 的分子之积即可；基块的有理分母只涉及不大于 23 的素数。排除 E(q) 的素因子后，(5.3) 右端在两个素理想处都是单位。因此 p^{4p}Δ₂ₚ 是局部单位，得到 (6.2)。

这里 p≡1 (mod 12) 时 p 在 K 中分裂。例如取模 p 阶为 12 的元素 z，则 (z+z⁻¹)²=3，直接给出 √3 的两个模 p 值。

所需素数的无限性也可作初等论证：若只剩有限个，取 m 为 6 与已列全部素数的倍数。任何 Φ₁₂(m)=m⁴−m²+1 的素因子 ℓ 不整除 m，也不等于 2、3；m 在模 ℓ 下的阶为 12，所以 ℓ≡1 (mod 12)，且 ℓ 不在已列集合。这给出矛盾。因而无需为非零性定理额外引入算术级数素数定理。

<a id="archimedean-bound"></a>

## 7. 同一辅助数的实处上界

令

$$
C_q=\frac83(|a|+|b|)>0.
$$

由 (4.3)，在 [0,1] 上 |W_q|≤C_q；将 √3 换成 −√3 后同样成立。

定义 Hilbert 型 Gram 矩阵

$$
H_n=\left(\frac1{12(r+s)+1}\right)_{0\le r,s<n}.
$$

**命题 7.1。** 在指定实嵌入中的关系假设 ξ_q=0 下，

$$
|\Delta_n(q)|\le C_q^n\det H_n.
\tag{7.1}
$$

证明：在 L²[0,1] 上令 T 为核 W_q(xy) 的积分算子，则 ||T||≤C_q。设 fᵣ(x)=x^{12r}，F 为以这些向量为列的映射，便有 Hₙ=F*F、Mₙ=F*TF。写 F=VHₙ^{1/2}，其中 V 是等距嵌入，则 det Mₙ=det Hₙ·det(V*TV)，后者绝对值至多 C_qⁿ det Hₙ。再用 Aₙ=Mₙ。

另一个嵌入记为 σ。在那里重新用 σU_q 定义收敛周期 ξ_σ和核 W_σ，则有 σAₙ=M_σ−ξ_σI；这是系数恒等式，不是假定 ξ_σ=0。|M_σ,rs|≤C_q、|ξ_σ|≤C_q，Hadamard 不等式给出

$$
|\det\sigma A_n|\le(2C_q\sqrt n)^n.
$$

因此

$$
|N_{K/\mathbb Q}\Delta_n|
\le(2C_q^2)^n n^{n/2}\det H_n
\quad(\xi_q=0).
\tag{7.2}
$$

n=2p 时右端是显式有理数。没有未经收费地共轭原关系。

Cauchy 行列式公式给

$$
\det H_n=
\frac{\prod_{0\le r<s<n}[12(s-r)]^2}
{\prod_{0\le r,s<n}[12(r+s)+1]}.
\tag{7.3}
$$

用阶乘的 Stirling 估计或直接对这些对数求和，有

$$
\log\det H_n=-(\log4)n^2+O(n\log n).
$$

故 (7.2) 的对数上界为 −(log 4)n²+O_q(n log n)。这是已经证明的上界，尚未声称它是该积分行列式的最优衰减率。

<a id="complete-budget"></a>

## 8. 全部有限处：确实收费，但当前上界太宽

取 Tₙ=12(n−1)，d_T=lcm(1,…,T)。因为每个分母 k 及 12(s−r) 都不超过 T，先有 d_T²Aₙ 整。下面改善这个粗估计，而且保留所有素数。

对每个素数 ℓ≤T，定义

$$
b_\ell(n)=
\begin{cases}
2\max\{0,n-\lceil\ell/12\rceil\},&\ell>n,\ \ell^2>T,\\
2n\lfloor\log_\ell T\rfloor,&\mathrm{otherwise}.
\end{cases}
\qquad D_n=\prod_{\ell\le T}\ell^{b_\ell(n)}.
\tag{8.1}
$$

**命题 8.1。** DₙΔₙ∈𝒪_K，所以完整分母理想满足

$$
N\mathfrak d(\Delta_n)\le D_n^2.
\tag{8.2}
$$

证明：第二种情形直接继承 d_T²Aₙ 的清分母界。第一种情形中 ℓ>n，故非对角分母 12(s−r) 不含 ℓ；又 ℓ²>T，故 S₁ 最坏只有一层，S₂ 最坏两层。把 12r≥ℓ 的行与对应列各乘一次 ℓ 即可使全部元素局部整：低—低区原本整，低—高区至多一层，高—高区至多两层。高指标共 n−ceil(ℓ/12) 个，从而给出第一项。对所有素数合并即得 (8.2)。

由素数定理及分部求和，

$$
\begin{aligned}
\log D_n
&=2n\vartheta(n)+2\sum_{n<\ell\le12n}
\left(n-\frac\ell{12}\right)\log\ell+o(n^2)\\
&=\left(2+\frac{121}{12}\right)n^2+o(n^2)
=\frac{145}{12}n^2+o(n^2).
\end{aligned}
$$

小于等于 √T 的素数幂修正与取整项只有 o(n²) 贡献。这里用到的是通常的素数定理，不涉及某个未证零点猜想。因此

$$
\log N\mathfrak d(\Delta_n)\le\frac{145}{6}n^2+o(n^2).
\tag{8.3}
$$

### 8.1 当前整数判据与没有闭合的地方

对非零代数数 Δₙ，仍用真实分母理想：

$$
1\le N\mathfrak d(\Delta_n)\,|N_{K/\mathbb Q}\Delta_n|.
$$

将已经证明的 (7.2) 与 (8.2) 放到同一个 n=2p 上，得到一个明确但不足的上界

$$
N\mathfrak d(\Delta_n)\,|N\Delta_n|
\le D_n^2(2C_q^2)^n n^{n/2}\det H_n.
\tag{8.4}
$$

这个已知证书的二次系数是

$$
\frac{145}{6}-\log4
\approx22.780372305546777>0.
\tag{8.5}
$$

因此该证书不能推出最终小于 1。必须区分：**一个太大的上界，既不证明真实净量很大，也不证明这个新族不可能成功。** 当前尚无充分的全素数约消或更强能量上界来改变这个结论。

定理 6.2 只负责选定素数 p 处的精确赋值和全阶非零性。该素数对分母范数的贡献是 8p log p，属于 O(n log n)，不能取代遍及 ℓ≤12(n−1) 的全体有限处账本。

在本新族上，最后的确切工作是：覆盖每个固定可能关系 q 的同一无穷子列，证明真实分母范数与适用于该 q 的实处衰减之和趋于 −∞。本稿给出具体对象和有效上界，尚未得到这种净负性。不能据此更改旧 BLOCKER 的状态。

<a id="cutoff-kernel"></a>

## 9. 更贴近原 Catalan 核的第二个精确接点

除了上述已经完成非零性分析的周期对齐矩阵，本轮还核对了一个直接扩展原 Catalan 积分域的恒等式。令

$$
J(c)=\int_{\{c\le|t|\le1\}}\int_0^1
\frac{|t|}{\sqrt{1-t^2}}\frac1{1-ts}\,ds\,dt,
\qquad 0\le c<1.
$$

先积掉 s，再令 t=cos(2v)，便得

$$
J(c)=-4\int_0^{\frac12\arccos c}\log\tan v\,dv.
$$

记 G=Cl₂(π/2)，C=Cl₂(π/3)，则精确地

$$
J(0)=4G,\qquad J(1/2)=\frac{10}{3}C.
\tag{9.1}
$$

使用二倍、三倍分布关系，也有

$$
\Lambda(\pi/12)=\frac G3+\frac C8,\qquad
\Lambda(5\pi/12)=\frac G3-\frac C8.
\tag{9.2}
$$

因此 (a/3)J(0)+(3b/20)J(1/2)=ξ_q。这说明原 Catalan 的对称积分核可以直接承载 N=12 的两个目标周期，无需把目标换成不相干的特殊值。

但原证书不能直接照搬。截断核的第二个边界初值变为

$$
J_{01}(c)=-2\int_0^{\sqrt{1-c^2}}\frac{\log u}{1-u^2}\,du.
$$

令 A=√(1−c²)，则

$$
J_{01}(c)=\operatorname{Li}_2(A)-\operatorname{Li}_2(-A)
-\log A\log\frac{1+A}{1-A}.
\tag{9.3}
$$

c=0 时回到 π²/4；c=1/2 时 A=√3/2，产生一个未被原 ξ_q=0 控制的边界量。这里只称其为未控制的量，不断言它与其他周期独立。截断矩的递推还含来自 t=1/2 的边界项。

所以，“保持原 48×48 证书，只替换 G”为这条组合的做法不成立。仍需推导新的 Taylor-contact 消去和同一新矩阵的能量证书。式 (9.1)—(9.3) 已推导；这种更贴近原行设计的完整移植未完成，也未被用作本稿任何已证命题的前提。

<a id="finite-evidence"></a>

## 10. 已运行的检查与证据边界

运行环境由 `results/verification.json` 记录。本次实际运行：

- 十二基块的 36 个有理系数及其精确符号全部核对。
- p=37、61，q=(1,0)、(0,1)、(1,−1)、(2,−5)，两个 √3 模 p 分支：共 162,880 项完整矩阵模素数等式核对，另做 16 次直接模素数消元与基块乘积对照。
- n=2、4、6，q=(1,−1)、(2,−5)：六组精确行列式、真实分母理想范数、非零整数范数以及全素数上界实现检查。它们只是小规模实现核验，不用于外推无穷阶收益；这些展示实例的条件证书均未小于 1。
- 可选 mpmath 80 位核验检查 M=A+ξI 和截断核恒等式。它们仅为数值健全性检查，没有严格区间误差界。

**有限例外确实出现。** 例如 p=37 或 61 的某些 q=(1,0)/(0,1) 素理想分支，基块乘积模 p 为零。程序如实保留这些零；它们由定理中的 E(q) 排除，不能把“充分大且不整除 E(q)”改写成“每个 p≡1”。

标准库核验不依赖 mpmath 或 SymPy：

```bash
python transplant.py
```

加入可选数值健全性检查：

```bash
python transplant.py --numeric
```

## 11. 交付与接入建议

本轮交付包含本报告、标准库精确程序、十二块有理证书及实际运行 JSON。建议作为 `research/routes/catalan-determinant-20261007/` 的候选方法接入；补丁仅新增此目录，不替换 MAIN、不修改 BLOCKER，也没有修改远端仓库。正式接入时仍应按照原仓库约定补充方法索引与状态链接。

本轮最实质的成果是：**N=12 的原关系进入了满秩周期系数矩阵，并且该新族的无穷子列非零性已经有明确的有限算术证书。** 最后的全处净预算仍未攻破；本稿没有将局部非零性称为猜想证明。
