# 线路⑥研究——原 Source 的谱隔离与有效有限导子下降

## C. 原 Source 的谱隔离与有效有限导子下降

2026-10-18。本轮独立推导工作稿。固定仓库输入为 `proffitteoy/Lobachevsky` 提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。本文不修改原源、原方向或原 Taylor 规范。

**数学状态。** 第 2–4、6 节是从仓库已建立的统一 source 重构恒等式出发得到的一般代数推论。第 5 节是一个完整的条件定理：只要有一个固定 universal 探针被严格认证非恒零，它就将“全部隔离探针的盲区”下降到有限多个导子。该非恒零输入目前尚未认证。本文没有证明 Milnor 猜想，没有构造同时消去全部坏点的整数词，也没有给出 CDT 负预算。

### 1. 输入及归一化

固定 $M\ge3$、$s=\lfloor(M-1)/2\rfloor$、$K_M=\mathbb Q(\zeta_M+\zeta_M^{-1})$。令 $B_0$ 为原点 monodromy，$T=T_{16}$，$E=(I-T)/2$，保持原匹配路径。使用 source 重构稿的实际 $\mathcal W=\pi^{-1}(\mathcal C)$、$N=\ker\pi$ 及 $T|_N=I$。

记 $\Delta=(B_0^{2M}-I)^{10}$、$\Omega=\Delta(I-T)$、$C_M=4(2M)^{10}$，并定义

$$
\begin{aligned}
\alpha_r&=2-\zeta_M^r-\zeta_M^{-r},& \mu_r&=C_M\alpha_r^5,\qquad 1\le r\le s,\\
F_M(X)&=\prod_{r=1}^{s}(X-\mu_r),& D_M&=F_M(0)^2.
\end{aligned}
$$

$\mu_r$ 为互异的非零代数整数。仓库已证明 $F_M(\Omega)^2\mathcal W\subseteq N$ 及 $\Omega N=0$。原方向的源权为 $c_q(r)=\sum_{a\in I_M}q_a\sin(2\pi ar/M)/\sin(2\pi/M)$，其中 $c_q(M-r)=-c_q(r)$，偶数 $M$ 的中心权为零。

为避免下降公式混入归一化因子，本文定义原始体积和 $\mathcal V_M(q)=\sum_{a\in I_M}q_a\Lambda(\pi a/M)$。MAIN 的归一化周期为 $\xi_M(q)=2\mathcal V_M(q)/\sin(2\pi/M)$；二者零关系相同。

### 2. 完整源逆像上至多 M 阶的谱恒等式

**命题 1。** 在同一 $\mathcal W$ 上，$\Omega F_M(\Omega)^2=0$。因此 $\Omega$ 的一个消去多项式为 $A_M(X)=XF_M(X)^2$，其次数为 $2s+1\le M$。

**证明。** 对 $v\in\mathcal W$，先由重构恒等式得 $F_M(\Omega)^2v\in N$，再由 $\Omega N=0$ 得结论。$\pi\Omega$ 在 $\mathcal C$ 中作用为已知的参数一阶 jet 块，故 $\Omega$ 保持 $\mathcal W$。整个论证不要求 $\mathcal W$ 对全部 monodromy 不变。$\square$

这个次数控制的是新算子 $\Omega$，不代替原点 $B_0$ 的 145 阶 universal 递推，也不将完整系统的维数宣称为至多 $M$。

### 3. 每个反射源对的精确隔离

对 $1\le r\le s$，置

$$
\begin{aligned}
Q_r(X)&=X\prod_{j\ne r}(X-\mu_j)^2, & a_r&=Q_r(\mu_r)\ne0,\\
e_r(X)&=\frac{Q_r(X)}{a_r}\left(1-\frac{Q_r'(\mu_r)}{a_r}(X-\mu_r)\right),
& e_0(X)&=\frac{F_M(X)^2}{D_M}.
\end{aligned}
$$

**命题 2。** 令 $\Pi_r=e_r(\Omega)$、$\Pi_0=e_0(\Omega)$。这些是在 $\mathcal W$ 上定义的互补投影；$\Pi_r\Pi_j=0$ 对 $r\ne j$ 成立，且 $\sum_{r=0}^{s}\Pi_r=I$。每个 $r\ge1$ 满足 $\Pi_rN=0$，并在源商中精确保留 $r$ 与 $M-r$ 两个位置的 value/parameter-derivative 通道，杀掉其余全部位置。

**证明。** 直接计算得到 $e_r(0)=0$；在 $\mu_r$ 处，$e_r(\mu_r)=1$、$e_r'(\mu_r)=0$；在所有 $\mu_j$、$j\ne r$ 处，$e_r$ 与其导数都为零。$e_0(0)=1$，而 $e_0$ 在每个 $\mu_j$ 都至少二重为零。

因此 $e_r^2-e_r$、$e_re_j$ 以及 $\sum e_r-1$ 均被 $A_M(X)=XF_M(X)^2$ 整除。代入命题 1 即得全部投影恒等式。在每个源 jet 块 $\mu_jI+J_j$ 上有 $J_j^2=0$，故 $e_r(\mu_jI+J_j)=e_r(\mu_j)I+e_r'(\mu_j)J_j$。这说明参数导数的非对角通道也被准确保留或消去。$\Pi_rN=0$ 来自 $e_r(0)=0$。$\square$

**唯一性说明。** $\pi$ 在 $\operatorname{im}\Pi_r$ 上单射：若 $v\in\operatorname{im}\Pi_r\cap N$，则同时有 $\Pi_rv=v$ 和 $\Pi_rv=0$。因此隔离后的提升由其源对唯一决定，不能再添加任意齐次周期来改变它。

这只是基点群代数中的精确源对隔离。$\Pi_r$ 未被证明与全部 monodromy 交换，也没有因此取得原点 Taylor 性。

#### 3.1 全部有限处的明确表示

系数属于 $K_M$，并且 $a_r^2e_r(X)\in\mathcal O_{K_M}[X]$。若只需非零检测，可以直接使用不含除法的多项式

$$
J_r(X)=Q_r(X)\bigl(a_r-Q_r'(\mu_r)(X-\mu_r)\bigr)=a_r^2e_r(X).
$$

它的次数至多 $2s$，在第 $r$ 个源对上作用为非零标量 $a_r^2$，在其他源与 $N$ 上作用为零。

若使用归一化投影 $e_r$，不能沿用原全源投影“分母仅含 $2M$ 的素因子”的结论。例如 $M=12$ 中有特征值 $C_M$ 与 $32C_M$，它们模任意 $31$ 上素理想同余。任何系数在该素理想处整的多项式在这两点的值仍同余，因此不可能分别取值 $1$ 和 $0$。隔离这两块的归一化多项式必须支付 $31$ 处的分母。使用 $J_r$ 可以清掉这个系数分母，但其代数系数大小、所有共轭及换叶后的实际 Taylor 算术仍须另行计入。

### 4. 跨源相消的消除及实际配对公式

固定一个 saddle $i$ 和一个整数 $k$。使用仓库 probe 稿同一 universal 规范
$K_{i,k}(\xi)=\widehat\ell_{i,2}(B_0^{2k}EV_2^\xi)$；其原源对的权为 $+1/2,-1/2$。原固定 $d$ 使用已有 canonical crosswalk，不改变其算术参数。

**命题 3。** 对任意原 $M,q,d$ 和 $1\le r\le s$，有

$$
\begin{aligned}
\widehat\ell_{i,d}(B_0^{2k}E\Pi_rv_a(q))
&=2c_q(r)K_{i,k}(r/M),\\
\widehat\ell_{i,d}(B_0^{2k}EJ_r(\Omega)v_a(q))
&=2a_r^2c_q(r)K_{i,k}(r/M).
\end{aligned}
$$

**证明。** 命题 2 保留的实际源恰为原 $r,M-r$ 对，权分别为 $c_q(r),-c_q(r)$。原 universal 对的权为 $+1/2,-1/2$，故两者的源向量相差标量 $2c_q(r)$。任意两个相同源的完整提升之差属于 $N$，并被 $E$ 杀掉；再施加同一个 $B_0^{2k}$ 和同一实际 saddle 行仍保持等式。第二式乘以 $a_r^2$ 即得。等价地，可在原 probe 的完整合成式中保留两项，并使用 $K_{i,k}(1-\xi)=-K_{i,k}(\xi)$。$\square$

因此，证明某个实际 $K_{i,k}(r/M)\ne0$ 以后，相应隔离探针为零就精确推出 $c_q(r)=0$。这个推论不再含来自其他源位置的相消，也不使用目标零关系的 Galois 稳定性。

### 5. 一个固定非零探针将全部盲区下降到有限导子

本节增加一个尚未完成的输入：存在固定 $(i,k)$，使实际 $K=K_{i,k}$ 被严格证明不恒为零。仓库的非区间 $M=3$ 数值诊断不足以满足这一输入。

已建立的有限 Fourier 定理说明 $K$ 是整个、奇、$1$ 周期的三角多项式。令
$\mathscr Z=\{x\in\mathbb Q\cap(0,1/2):K(x)=0\}$。因为 $K$ 非零，$\mathscr Z$ 是有限集。令 $L_*$ 为其中各约分分母的最小公倍数；空集时令 $L_*=1$。

**定理 4（有限导子盲区下降）。** 固定任意 $M\ge3$ 与 $0\ne q\in\mathbb Q^{I_M}$。若命题 3 的全部 $r=1,\ldots,s$ 隔离探针均为零，置 $L=\gcd(M,L_*)$。则：

1. $L\ge3$ 且 $\operatorname{rad}(M)=\operatorname{rad}(L)$；
2. 存在唯一非零 $q_L\in\mathbb Q^{I_L}$，使原 $q$ 的奇延拓是 $q_L$ 奇延拓的 $L$ 周期提升；
3. 原体积和与归一化周期分别满足

$$
\mathcal V_M(q)=\frac LM\mathcal V_L(q_L),\qquad
\xi_M(q)=\frac LM\frac{\sin(2\pi/L)}{\sin(2\pi/M)}\xi_L(q_L).
$$

**证明。** 将 $q$ 延拓成 $\mathbb Z/M\mathbb Z$ 上的奇函数 $Q$：在 $I_M$ 上取 $q_a$，在其负元上取 $-q_a$，在所有非单位处取零。定义采用正号的离散 Fourier 变换
$\widehat Q(r)=\sum_{a\bmod M}Q(a)\zeta_M^{ar}$。则 $\widehat Q(r)=2i\sin(2\pi/M)c_q(r)$。

由命题 3，$\widehat Q(r)\ne0$ 只能发生在 $r/M$ 或 $1-r/M$ 属于 $\mathscr Z$ 的位置；$r=0$ 和偶数 $M$ 的中心位置由奇性自动为零。因此，每个非零 Fourier 频率的约分分母都同时整除 $M$ 和 $L_*$，从而整除 $L$。

Fourier 反演逐项给出 $Q(a+L)=Q(a)$。令 $Q_L$ 为这个 $L$ 周期函数在 $\mathbb Z/L\mathbb Z$ 上的限制。

若存在素数 $p\mid M$ 而 $p\nmid L$，对任意 $b\bmod L$，中国剩余定理给出整数 $a$ 满足 $a\equiv b\pmod L$、$a\equiv0\pmod p$。由于 $p\mid M$，有 $Q(a)=0$；由 $L$ 周期性，$Q_L(b)=0$。这将强迫整个 $Q$ 为零，矛盾。因此 $\operatorname{rad}(M)=\operatorname{rad}(L)$。

若 $\gcd(b,L)>1$，则其一个素因子也整除 $M$，故 $Q_L(b)=0$。$Q_L$ 保持奇性且非零，因此 $L\ge3$，并唯一对应一个非零有理向量 $q_L\in\mathbb Q^{I_L}$。

写 $M=hL$。由 Lobachevsky 的分布恒等式及奇性，严格有

$$
\begin{aligned}
2\mathcal V_M(q)
&=\sum_{b\bmod L}Q_L(b)\sum_{j=0}^{h-1}
\Lambda\left(\frac{\pi(b+jL)}{M}\right)\\
&=\frac1h\sum_{b\bmod L}Q_L(b)\Lambda\left(\frac{\pi b}{L}\right)
=\frac2h\mathcal V_L(q_L).
\end{aligned}
$$

代入 $\xi_M=2\mathcal V_M/\sin(2\pi/M)$ 得第二个下降式。证明只对显式代数 Fourier 系数使用有限 Fourier 反演，没有对任何未知周期关系作 Galois 共轭。$\square$

**推论。** 在“一个固定实际 $K$ 非恒零”之外，若再独立证明每个 $L\mid L_*$、$L\ge3$ 的原猜想 B，则每个非零可能关系方向 $q$ 至少有一条隔离探针非零。这里有限个 $L$ 仍各含全部有理方向；有限高度搜索不能代替它们的无关性证明。

这个推论解决的是条件性的全方向检测覆盖。它本身没有将“某次继续出现非零 saddle 行”变成原周期矛盾。

#### 5.1 为什么该结论越过固定 Fourier 截止的简单盲区

固定 $K$ 自身仍只有有限频率，直接合成 $\sum_r c_q(r)K(r/M)$ 可以发生跨 $r$ 相消。本文采用随 $M$ 和 $r$ 变化的实际谱隔离 $J_r(\Omega)$ 后再测量，因此测量族与路径长度随 $M$ 增长。它没有声称一个固定有限的原探针目录已经检测全部分母。

#### 5.2 原方向有理性给出的有效有限导子表

还可以免去对未知连接系数多项式的全部有理零点识别。设上述非零 $K$ 的最高正弦频率为 $n\ge1$。则可写成 $K(x)=\sin(2\pi x)P(\cos(2\pi x))$，其中 $P\in\mathbb C[X]$ 非零，次数至多 $n-1$。

**引理 4.1（代数源权协变）。** 对 $u\in(\mathbb Z/M\mathbb Z)^\times$，令 $\sigma_u(\zeta_M)=\zeta_M^u$，并记 $u_u=(\zeta_M^u-\zeta_M^{-u})/(\zeta_M-\zeta_M^{-1})\ne0$。因为原 $q$ 有理，严格有

$$
c_q(ur)=u_u\,\sigma_u(c_q(r)).
$$

**证明。** 将 $c_q(r)$ 写成 $\sum_aq_a(\zeta_M^{ar}-\zeta_M^{-ar})/(\zeta_M-\zeta_M^{-1})$，对这个有限代数表达式施加 $\sigma_u$ 后乘以 $u_u$ 即得。这里只变换已知代数源权，没有对 $\mathcal V_M(q)$ 或其零关系施加 Galois 作用。$\square$

若某个非零 Fourier 频率具有约分导子 $D=M/\gcd(r,M)$，则约化映射 $(\mathbb Z/M\mathbb Z)^\times\to(\mathbb Z/D\mathbb Z)^\times$ 的满射性与引理说明，所有约分导子为 $D$ 的源权都非零。若全部隔离探针为零，就必须有 $K(a/D)=0$ 对每个 $a\in I_D$ 成立。对应的 $\cos(2\pi a/D)$ 彼此不同，因此

$$
\frac{\varphi(D)}2\le\deg P\le n-1.
$$

这给一个只依赖最高频率的有效有限集合 $\mathscr D_n=\{D\ge3:\varphi(D)\le2n-2\}$，以及 $L_n=\operatorname{lcm}\mathscr D_n$，空集时取 $1$。对 $D=\prod p^a$，有
$\varphi(D)^2/D=\prod_{p^a\parallel D}p^{a-2}(p-1)^2\ge1/2$：奇素数的每个因子至少 $1$，唯一可能小于 $1$ 的因子来自 $2^1$，等于 $1/2$。故 $D\in\mathscr D_n$ 必满足 $D\le8(n-1)^2$。

**有效版本。** 定理 4 中可用 $L_n$ 代替由未知零点定义的 $L_*$：所有隔离探针的盲区下降到 $L=\gcd(M,L_n)$，且原体积和与归一化周期保持同一精确下降式。给定一个严格最高频率上界也足够，不要求它最小。仍需先严格证明实际 $K\not\equiv0$；零函数没有可用的有限 $n$。

因此，只要某个固定非零实际探针及其有限频率界得到认证，一般分母检测的剩余问题就可归约到一个明确有限的导子表。有限表中的每个导子仍有全部有理方向；它们不由数值搜索自动解决。

在一般奇三角多项式的 $n=1$ 情形，$\mathscr D_1$ 为空，$L_1=1$；定理 4 将非零盲向量降到模 $1$ 的非零奇函数，这是不可能的。因此该情形直接检测全部非零原方向。

#### 5.3 实际探针的两矩条件进一步缩小有限表

仓库 source-global-connection §7 已证明 $[\xi]H_d=[\xi^3]H_d=0$ 是实际 scalar 芽的恒等式。固定路径 $B_0^{2k}$ 与参数系数提取交换，故每个本文使用的 $K_{i,k}$ 仍满足 $K_{i,k}'(0)=K_{i,k}'''(0)=0$。因此实际探针具有更强的形式

$$
K_{i,k}(x)=\sin(2\pi x)(1-\cos(2\pi x))^2P_{i,k}(\cos(2\pi x)).
$$

若它非零且最高频率为 $n$，则 $n\ge3$、$\deg P_{i,k}\le n-3$。区间 $(0,1/2)$ 内前两个因子都不为零，因而 §5.2 的有效表可进一步替换为 $\{D\ge3:\varphi(D)\le2n-6\}$，且其中 $D\le8(n-3)^2$。若某个最高频率为 $3$ 的实际探针被严格认证非零，其全部内部有理零点集为空，所有原方向的源检测随即成立。

现有材料没有给出任何实际非零探针的完整 Fourier 截止；局部 source 的指数型界不能用来假定 $n=3$。本节保留这一输入边界。

#### 5.4 最高频率不超过 4 时，全部可能零周期方向均可检测

**推论 4.2。** 假定某个固定实际 universal 探针 $K_{i,k}$ 已经严格认证不恒为零，且其最高正弦频率不超过 $4$。则对每个原分母 $M\ge3$，以及每个满足 $q\in\mathbb Q^{I_M}\setminus\{0\}$、$\mathcal V_M(q)=0$ 的可能关系方向，至少存在一个 $r$，使命题 3 的实际隔离配对非零。

该推论排除的是**零周期的检测盲区**。最高频率为 $4$ 时，不声称所有周期非零的 $q$ 也都被检测。实际非零探针与其全局截止仍是未完成的前提。

**证明。** 反设全部隔离配对都为零。由 §5.3 的两矩条件，可以写成
$K(x)=\sin(2\pi x)(1-\cos(2\pi x))^2P(\cos(2\pi x))$，其中 $P$ 非零且次数至多 $1$。

若 $P$ 为非零常数，$K$ 在 $(0,1/2)$ 没有零点，命题 3 使所有 $c_q(r)$ 为零，有限 Fourier 反演强迫 $q=0$，矛盾。这也覆盖实际最高频率为 $3$ 的情形；更低频率与实际非零性及两矩条件不相容。

若 $P$ 为一次多项式，由引理 4.1，任何承载非零原源权的约分导子 $D$ 都使 $K$ 在全部 primitive 半角 $a/D$ 上为零。因此 $\varphi(D)/2\le1$，只能有 $D\in\{3,4,6\}$。这三个导子的唯一 primitive 半角所对应的余弦分别为 $-1/2,0,1/2$。一次非零多项式至多在其中一个点取零，故可能承载非零 Fourier 支撑的导子至多为某一个 $D_0\in\{3,4,6\}$。

若这样的 $D_0$ 不存在，全部 Fourier 系数为零，仍得到 $q=0$。否则 $q\ne0$ 保证有非零频率，因而 $D_0\mid M$；所有非零频率的阶都等于 $D_0$。沿定理 4 的 Fourier 反演及单位支撑证明，原奇延拓具有周期 $D_0$，并下降成唯一非零 $q_{D_0}\in\mathbb Q^{I_{D_0}}$。于是

$$
\mathcal V_M(q)=\frac{D_0}{M}\mathcal V_{D_0}(q_{D_0}).
$$

对 $D_0=3,4,6$，$I_{D_0}=\{1\}$ 且 $\Lambda(\pi/D_0)>0$，所以右侧是非零有理数乘以正数，不可能为零。这与 $\mathcal V_M(q)=0$ 矛盾。$\square$

**粗最小公倍数的范围检查。** 仅使用 §5.3 的有效表会得到 $L_n=\operatorname{lcm}(3,4,6)=12$；仅凭 radical 条件不能排除下降到 $L=12$。上述证明通过一次多项式的实际零点限制，避免把三个互不相同的潜在导子合并成真实盲区。

即使保留粗下降 $L=12$，也不需要证明完整的模 $12$ 猜想：原 Fourier 支撑不含导子 $12$，故对下降后的 $q_L=(q_1,q_5)$ 有 $c_{q_L}(1)=q_1+q_5=0$。二倍分布给出

$$
\Lambda(\pi/12)-\Lambda(5\pi/12)=\tfrac12\Lambda(\pi/6)>0,
$$

从而非零下降方向的周期和为 $q_1\Lambda(\pi/6)/2\ne0$。这一补充只处理已被 Fourier 支撑限制的模 $12$ 盲方向，没有把它扩大为完整模 $12$ 无关性证明。

推论 4.2 完成的是上述前提下的全关系方向源检测。将该检测接成共同好叶、精确整数消去词和 CDT 负预算，仍承担第 6–8 节列出的全部责任。

### 6. 非零群代数测量能提取什么整数词

**命题 5（有限支持提取）。** 若命题 3 某个隔离配对非零，则存在一个由实际 $B_0^{\pm1},T$ 构成的群词 $w$，满足 $\widehat\ell_{i,d}(\rho(w)v_a(q))\ne0$，且可取词长不超过 $2|k|+1+2s(20M+1)$。

**证明。** $(B_0^{2M}-I)^{10}$ 是有限群代数组合，每个支持词长度至多 $20M$；因此 $\Omega$ 的支持词长度至多 $20M+1$。$J_r$ 次数至多 $2s$。将
$B_0^{2k}(I-T)J_r(\Omega)$ 展开，得到有限个实际群词，长度满足所示上界。其 saddle 测量是命题 3 第二式的两倍，故非零。如果每一个支持词的测量都为零，有限线性组合也为零，矛盾。$\square$

这里得到的 $w$ 是路径意义上真实合法的整数 continuation word；没有使用分数次 monodromy。若需实际选择出 $w$，仍须评价支持中的实际行，而存在性证明没有免费给出连接系数。

**该命题不保证原点合法或共同好叶。** 要让继续后的状态在原点给出单值芽，还须证明 $B_0\rho(w)v_a=\rho(w)v_a$，并另外排除负幂。要同时删除指定几个 saddle，还须证明它们的实际行在同一个 $\rho(w)v_a$ 上全为零。非零提取仅给一条行非零。

特别，在反设 $\xi_M(q)=0$、从而 $\ell_B(v_a)=0$ 时，取 $i=B$ 所得到的非零词说明该词重新产生 B 坏点。这个结论与原反设相容，不构成矛盾。已知 commutator 接法仍要求同一个整数解决全部剩余行的精确相容方程。

### 7. 全词齐次盲区仍被保留

每个 $\Pi_r$、$r\ge1$ 消去 $N$，故也消去完整齐次周期模块 $H\subseteq N$；上述所有测量都包含 $E$。因此它们仍消去 $v_b$，而原直接周期行满足 $\ell_B(v_b)\ne0$。

谱隔离和有限导子下降可以改进原规范 $q$ 的检测，但不能通过线性组合恢复一个在 $v_b$ 上非零的周期行。本文没有改变旧全词盲区定理的对象或量词。

### 8. 本轮能够交付及尚缺的确切输入

能够交付的新增结构是：$\Omega$ 的完整消去多项式；保留参数 jet 的源对 Hermite 投影与整系数缩放；无跨源相消的实际配对式；固定非零探针下的有限导子盲区下降；以及带显式长度界的支持词提取。

尚缺三个层次：第一，严格认证至少一个实际 universal 探针 $K$ 非恒零，并识别或控制其有限有理零点；第二，把被检测的源方向接到同时消去所需坏点、保持原点条件的整数路径；第三，在实际同一函数包上核对系数域、全部有限处、所有嵌入及 CDT 净预算。92 维 ambient 种子运输若完成，也须先说明它提供的是哪一个层次的输入。

### 来源

- [原规范 source 的统一有理重构与周期敏感投影，§§2–6](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/source-retraction-20261004/PROOF_ZH.md)：本文第 1–3 节所继承的实际 $\Omega$、源 jet 和 $T|_N=I$。
- [原点双绕行探针，§§1–2、7](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)：实际 canonical 探针、有限 Fourier 性和原方向合成。
- [Source 的实际全局连接，§§3、7](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md)：scalar 的一次、三次参数系数恒零及实际探针的两矩条件。
- [原周期行与 source 盲区，§§2–5](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/target-observability-20261003/ACTUAL_PERIOD_ROW_AND_SOURCE_BLINDNESS_ZH.md)：原周期行、全词齐次盲区与整数相容条件。
- [问题与归一化，§1](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/problem.md)：本文有限导子下降所用的 Lobachevsky 分布恒等式。
- [MAIN，§1](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/proof/MAIN.md)：原共同 $\sin(2\pi/M)$ 归一化。

正文的一般证明承担全部模数与全部方向的量词；附带有限精确检查只核验公式实现，不认证任何全局连接值。


