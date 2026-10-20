# Lobachevsky：线路 9 的继续推导与完整研究记录

> 阅读维护：2026-10-20。来源：[逐字节原件](../README_route9.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


研究日期：2026 年 10 月 18 日。此版本包含前次交付之后继续完成的推导。

**证明状态：没有完成 Milnor 猜想 B 的无条件证明。** 本包交付一般 $N$ 的显式构造、完整积分与高度论证、可证明的障碍，以及精确有理数核验程序。文件中的“定理”均指已经给出证明的具体结论，不把原猜想或与它等价的条件列为已证结果。

本次继续推导得到两个实际的正向改进：加法对数滤波将巨大求积权的高度费用从 $R_n$ 降至 $\log R_n$；双尺度非圆分单位节点给出保留原周期的半圆部分根乘积极限。另外，全部二次幂阶数的权不对称性与素幂标签修正单位的乘法无关性已经给出完整证明。下面先列本次新增结果，后面保留前轮构造的说明。

全文的原目标始终是：对每个 $N\ge3$，令 $I_N=\{1\le a<N/2:(a,N)=1\}$，证明每个非零整数向量 $q$ 都满足 $L_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N)\ne0$。

## 本次新增 A：非零整的加法对数滤波

沿用[固定提交的体积变换报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/volume-transforms-20261013/REPORT_ZH.md)中的 $F_{p,a}(t)$、$\alpha_p(t)=\prod_aF_{p,a}(t)^{a q_a}$ 和整数偶矩权 $w_r$。令

$$
\begin{aligned}
N&\ge4,&n&=2^s,&M&=2nN,&t_r&=r/(2n),\\
A&=\sum_a a|q_a|,&S&=\sum_a aq_a,&R_n&=\sum_r|w_r|,&K&=2n.
\end{aligned}
$$


这里 $N$ 为偶数。对任意奇素数 $p>\max I_N$、$p\nmid M$，将 $p^{-1}r\bmod2n$ 折叠成 $1\le r'\le n$，已经证明

$$
\frac{\alpha_p(t_r)}{\alpha_1(t_{r'})}\in\mathcal O_L^\times,
\qquad L=\mathbb Q(\zeta_{Mp})^+.
$$


共同选取 $\varepsilon=-\operatorname{sgn}S$，$S=0$ 时取 $1$，则每个 $\xi_r=\alpha_p(t_r)^\varepsilon$ 都是代数整数。这一步放宽了原乘法整化子族的素数同余条件。

令

$$
D_K=\operatorname{lcm}(1,\ldots,K),\qquad
\ell_K(x)=\sum_{j=1}^K\frac{(-1)^{j+1}}j(x-1)^j,
\qquad
\boxed{B_{n,p}=D_K\sum_rw_r\ell_K(\xi_r)\in\mathcal O_L.}
$$


在 $L_N(q)=0$ 下，$|\log\xi_r|\le8A/(3p)$。原滤波的同号尾项还给出显式正有理数 $\kappa_n$。只要 $n\ge L_0(N,q)$、$p\ge16A$ 且

$$
p^2\ge\frac{3R_n(16A/3)^{2n+1}}{(2n+1)\kappa_n},
$$


对数截断误差至多为原非零主项的一半，得到

$$
\boxed{
\frac{D_K\kappa_n}{2}p^{1-2n}
\le |B_{n,p}|
\le\frac{16D_K A R_n}{n4^n}p^{1-2n}.
}
$$


所以这确实是同一个非零代数整数，整性、非零性与指定嵌入的小量均有完整证明。

写 $H_j=\sum_{k=1}^j1/k$，并定义

$$
\mathcal H(M,N,p)=3\log M+
\frac{2Np}{p-1}H_{(p-1)/2}
\bigl(H_{p-1}+\log M+\pi+1\bigr).
$$


共同节点的离散 Fourier 估计允许先对节点取最大值，再对全部共轭平均。因此

$$
\boxed{
h(B_{n,p})\le
\log D_K+\log R_n+(K+1)\log2+KA\mathcal H(M,N,p).
}
$$


巨大权 $R_n$ 已由原乘法构造的乘数变成对数；共同节点估计也没有漏付一个 $n$。但是实际次数仍是 $d=\varphi(M)(p-1)/2$。将这项界代入 $|N(B)|\le|B|e^{d h(B)}$ 后，显示上界仍然大于 $1$，未得到整数范数矛盾。

完整证明见 `route9_additive_filter_note.md`。`route9_weighted_trace_note.md` 进一步计算实际低高度圆分权的相对迹、精确主项、复实底域及归一化的有限处费用；减掉主项后，仍留下需控制的圆分 Fourier 模式。

## 本次新增 B：全部二次幂阶数的修正单位定理

对原乘法对象 $\Gamma_{n-1,p}$，合法相对标签 $\sigma\equiv1\pmod{2nN}$、$1\le\sigma<p$ 满足

$$
\sigma(\Gamma_{n-1,p})=
\mathcal K_{n,\sigma,p}(q)
\exp\!\left(-\frac{2NpW}{\pi\sigma}L_N(q)+\epsilon_{n,\sigma,p}\right),
$$


其中内部零点留下的准确修正是

$$
\mathcal K_{n,\sigma,p}(q)=
\prod_{a,r}\prod_{j=1}^{a(\sigma-1)/N}
\left[2\cos\!\left(\frac{2\pi pNj}{a\sigma}\right)
-2\cos\!\left(\frac{2\pi r}{2n}\right)\right]^{a q_aw_r}.
$$


所有真实符号都保留在这个单位中。令 $d_{\rm eff}=p/\sigma$，则

$$
|\epsilon_{n,\sigma,p}|
\le\frac{8A d_{\rm eff}R_n}
{n(2n-1)(4d_{\rm eff}^2)^n(1-1/(4d_{\rm eff}^2))}.
$$


这个界允许 $n,\sigma,p$ 同时变化。原关系使共轭接近修正单位；修正一般位于额外圆分域，不能默认在原范数内部约去。

现在已经证明：对全部 $n=2^s\ge4$，若 $\sigma=P^k\equiv1\pmod{2nN}$ 且素数 $P>N$，那么所有非零方向 $q$ 都有

$$
\boxed{\mathcal K_{n,\sigma,p}(q)\ne\pm1.}
$$


更强地，相应按 $a\in I_N$ 编号的单位，在模去根单位的乘法群中无关。证明包含一个全参数二进权引理：

$$
\frac{v_1}{v_{n-1}}\equiv3\pmod4,
\qquad\nu_2(v_1-v_{n-1})=s+2,
\qquad w_1\ne w_{n-1}.
$$


随后用最大活跃下标的本原导子隔离该方向，再由素幂模数上的字符正交性检测短于半周期的前缀。最大下标可以是任意奇合数。这项单位无关性尚未传递成原 Lobachevsky 数值的无关性，也未给移动标签的统一 $|\mathcal K-1|$ 下界。

完整证明见 `route9_dyadic_weights.md`、`route9_correction_primepower_note.md` 和 `route9_relative_conjugate_note.md`。

## 本次新增 C：双尺度单位节点保留原半圆周期

从半圆编码取 $R=A/B$，使 $\int_0^\pi\log|R(e^{it})|dt=-2d_N L_N(q)$。令首一无重根圆分多项式 $F_0$ 包含所需旧根，固定整数 $M_0\ge3$，构造

$$
T_{m,k}(X)=1+X^mF_0(X)(X+M_0)^k,\qquad D=m+\deg F_0+k.
$$


取 $k/m\to0$ 且 $(m+k)(M_0-1)^{-k}\to0$，例如 $m=k^2$。已经证明：每个节点 $\xi$ 及所需取值 $R(\xi)$ 都为单位；旧根附近有指数接近的实际代数根；全部根的经验分布同时趋向单位圆均匀测度。

完整恒等式 $T_{m,k}(\alpha)=1$ 还给出对数核的一致可积性，从而可以合法处理对数奇点。令

$$
W_{m,k,q}=\prod_{T_{m,k}(\xi)=0,\ \operatorname{Im}\xi>0}R(\xi),
$$


则已获得真实的周期迹

$$
\boxed{\frac1D\log|W_{m,k,q}|\longrightarrow-\frac{d_N}{\pi}L_N(q).}
$$


若所选根数为 $s$，明确的选集多项式给出

$$
[K(W_{m,k,q}):K]\le\binom Ds,
\qquad h(W_{m,k,q})=O_{N,q,F_0,M_0}(k+D).
$$


二项式是已证上界，不是实际次数的下界。原关系目前只给 $\log|W|=o(D)$，尚未给非零且足够小的 $W-1$。直接取全部根的 resultant 恒等于 $1$，会精确消掉原周期信息。

完整推导见 `route9_gated_mahler_note.md` 附录 B。同一文件的主文证明独立门函数产生指数小的连续 Mahler 差，并计算了素数网格的采样平台；双尺度节点是针对该平台的后续实际改造。

## 本次新增 D：权 −3 的全局几何修复

`route9_admissible_note.md` 保留同一个 Eisenstein 源，将核改为权 $-3$ 的 $H(2)$，逐个尖点计算相对单值滤过和全纯延拓，给出代数 de Rham 联络与固定整 monodromy。指定尖点留下的扩张为

$$
0\longrightarrow\mathbb Q(2)\longrightarrow K_q
\longrightarrow\mathbb Q(0)\longrightarrow0,
$$


其有理 Hodge 分裂恰好等价于 $L_N(q)=0$。该特定子空间的指定特殊化单射性仍未证明；笔记也核对了底域、Artin 扭曲以及形式关系和数值关系的区别。

## 本次新增 E：范围、平均高度与精确证书

对奇数 $N$，二倍分布关系给出本原 $N$ 次和本原 $2N$ 次单位根周期之间的可逆有理变换，详见 `route9_scope_bridge.md`。因此体积支线的偶数分母构造可以覆盖一般 $N$ 的范围要求，仍须逐个非零方向完成反证。

`route9_moving_height_note.md` 完整证明移动圆分初段乘积的 $O_q(\log^2p)$ 高度界，并证明其 $p$ 次根最终离开阿贝尔扩张。`route9_volume_height_transfer.md` 将这项平均机制显式迁移到仓库原来的 $Z_{n,p}$，保留增长的 $n$ 和完整数域次数。

本次精确核验程序为 `verify_route9_extension.py`，结果为 `verification_extension.json`。它使用 Python 整数和有理数，直接积分插值多项式，核验 $n=4,8,16,32$ 的全部奇节点二进赋值；并在 $\mathbb Z[X]/(\Phi_{17})$ 中给出内部修正不等于 $1$ 的精确余式。一般参数的结论依靠完整证明。`verify_gated_mahler.py` 及其 JSON 结果用于门函数常数和采样平台的数值诊断，需要 `mpmath`；这些有限计算均未被用作猜想证明。

---

## 1. 本轮固定的目标与来源

对每个整数 $N\geq3$，令

$$
I_N=\{1\leq a<N/2:(a,N)=1\},\qquad
L_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N).
$$


目标是对全部 $q\in\mathbb Z^{I_N}$ 证明 $L_N(q)=0\Rightarrow q=0$。有理关系可先统一清分母，因此整数向量已经覆盖完整目标。

本轮核对的仓库最新提交为 [c1415b65b05e3f5e670587fd0ad5226419b377ad](https://github.com/proffitteoy/Lobachevsky/commit/c1415b65b05e3f5e670587fd0ad5226419b377ad)，提交时间为 2026-10-18 03:53:09 UTC，提交说明为 10.18。该提交下的[当前证明地图](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/ACTIVE_PROOF_MAP_ZH.md)仍明确保留主猜想未证状态。

普通奇特征分解、全调节子可逆性与一般 Eisenstein/Eichler 上同调并非本轮新发现的证明机制。相关已有工作已经核对。下面保留初始试案的说明：固定有理函数的高度极限，以及规范尖点特殊化的几何解释。后续新增构造与证明见前面的 A–E 各节。

## 2. 高度路线中已完整证明的结果

构造

$$
R_q(X)=\prod_{a\in I_N}(1-X^a)^{a q_a}
=\frac{A_q(X)}{B_q(X)}.
$$


可以显式约分成互素整多项式 $A_q,B_q$，它们的常数项为 $1$、首项系数为 $\pm1$、零点全部是单位根。最大非零支撑指标的圆分因子证明 $q\mapsto R_q$ 单射。

令 $H_q(t)=\log|R_q(e^{it})|$。已经证明

$$
\int_0^{2\pi/N}H_q(t)\,dt=-2L_N(q).
$$


另一方面，Jensen 公式和 Masser 的固定有理函数定理给出

$$
\begin{aligned}
M_N(q)
&=m(YB_q-A_q)
=\frac1{4\pi}\int_0^{2\pi}|H_q(t)|\,dt,\\
h(R_q(\zeta_n))&\longrightarrow M_N(q).
\end{aligned}
$$


通过 Fourier 系数与 Möbius 反演，还得到统一下界

$$
M_N(q)\geq
\max_{a\in I_N}
\frac{a|q_a|}{4\prod_{p\mid a}(1+1/p)}
\geq\frac14\|q\|_\infty.
$$


因此，所有非零整数方向的极限高度至少为 $1/4$。原关系只给指定短弧上的带符号积分为零，没有给出上述正量消失。

完整笔记进一步证明：

- 一般“短弧带符号积分零推出正测度零”有显式反例；
- 根单位零极点类别中的零测度要求真实的除子约消；
- 固定乘法模板不能把高度统一上界为单个线性形式的绝对值；
- 将 $R_q$ 做倒数对称化后，再取归一正系数 Laurent 平均，仍然产生严格正高度极限。

进一步的完整排除定理覆盖任意一变量有理后复合。令 $e_1$ 为坐标 $1$ 处的基本向量，则

$$
q\notin\{0,e_1,-e_1\},\quad
\Phi\in\mathbb Q(T)\ \hbox{非恒定}
\quad\Longrightarrow\quad
m_{\max}(\Phi(R_q))>0.
$$


这里允许 $\Phi$ 依赖已固定的 $q$。证明先用 Jensen 公式与倒数多项式恒等式分类零最大值测度函数，得到它们只能为 $\pm X^d$；再利用 $R_q$ 在一个指定单位根处至少二阶的零点或极点，排除后复合成为非恒定单项式。两个例外 $q=\pm e_1$ 的 Lobachevsky 线性形式本身非零。对称化对象 $R_q(X)R_q(X^{-1})$ 的任意非恒定有理后复合同样具有严格正高度极限，而且无需例外。

这些结论限制了本候选的直接收尾方式；它们不反驳 Milnor 猜想。

## 3. 几何支线中已完整证明的结果

采用 Heumann–Vatsal 的权三 Eisenstein 归一化，构造

$$
E_q=\sum_{a\in I_N}q_a\phi_{3,0,a/N}.
$$


对应 cocycle 的有理部分可统一用 $D_N=24N^3$ 清整，分母不随群字长度增长。其双重原函数 $F_q''=E_q$ 经过准确的常数修正

$$
\widehat F_q=F_q+\frac{iL_N(q)}{2\pi^2}
$$


定义一族无条件存在的全纯椭圆截面。指定尖点的特殊化为

$$
u_\infty(q)=\exp\!\left(-\frac{D_N}{\pi}L_N(q)\right).
$$


所以原关系等价于该指定特殊化等于 $1$。这个等价表述本身没有证明特殊化单射性。

完整附录还证明：每个非零 $q$ 必有一个尖点常数

$$
A_c(q)=\frac13\sum_{a\in I_N}q_aB_3(\{ca/N\})\ne0.
$$


相应局部椭圆对数含有 $D_NA_c(q)\tau^2/2$，其环路增量的 $\tau$ 系数为 $D_NNA_c(q)\ne0$。可以亚纯延拓的 Tate 截面必须具有零系数，故本族非零截面无法沿全部尖点延拓成代数截面。有限覆盖、线性定标与代数截面修正均不能消掉这个障碍。

## 4. 文件与复核方式

| 文件 | 内容 |
|---|---|
| README_route9.md | 证明状态、主要结论与复核入口 |
| route9_height_note.md | 有理函数构造、积分、Masser 接口、显式高度预算及限制定理的完整证明 |
| route9_cusp_note.md | 规范 Eisenstein 定标、固定分母、椭圆截面与尖点障碍的完整证明 |
| route9_scope_bridge.md | 奇数分母到两倍偶数分母的可逆有理变换 |
| route9_additive_filter_note.md | 新的逐节点整性、加法滤波、双边非零界和完整高度 |
| route9_weighted_trace_note.md | 低高度整数权、准确相对迹、复实底域与完整主项 |
| route9_relative_conjugate_note.md | 内部零点、真实符号及允许阶数同时增长的误差 |
| route9_dyadic_weights.md | 全二次幂阶数的精确二进求积权不对称性 |
| route9_correction_primepower_note.md | 素幂相对标签下的修正单位乘法无关性 |
| route9_gated_mahler_note.md | 指数门缺陷、采样平台、双尺度单位节点及实际半圆迹 |
| route9_moving_height_note.md | 移动圆分初段乘积的对数平方高度及阿贝尔高度间隙 |
| route9_volume_height_transfer.md | 新平均高度在原体积对象上的全参数迁移 |
| route9_admissible_note.md | 权 −3 的全局可容许几何修复及指定尖点扩张 |
| verify_route9.py | 只依赖 Python 标准库的精确核验程序 |
| verification.json | 随附程序的实际运行结果 |
| verify_route9_extension.py、verification_extension.json | 新二进权及内部修正余式的精确核验与结果 |
| verify_gated_mahler.py、gated_mahler_verification.json | 门函数常数与有限采样平台的数值诊断及结果 |
| source_manifest.json | 固定仓库提交、引用来源和结果定位 |

运行：

~~~bash
python3 verify_route9.py > verification.json
~~~

上述前轮程序使用 Python 整数和 fractions.Fraction，不调用浮点超越函数，也不搜索猜想的整数关系。它核对圆分分解、Fourier–Möbius 反演、Bernoulli 尖点矩阵、twisted cocycle 群关系、固定分母、形式 Hecke 系数和规范边界公式。本次新增的精确程序可用同样方式运行；门函数数值诊断与精确程序分开记录。有限核验用于排查实现、常数和作用约定错误；一般 $N$ 的结论依靠各份笔记中的证明。

## 5. 尚未解决的确切问题

本包没有证明所有非零整数 $q$ 满足 $L_N(q)\ne0$。加法滤波已经具有整性、非零性、指定小量和完整高度式，但尚未获得全部共轭的获胜范数预算；双尺度单位采样已经保留原半圆周期，但仍缺未归一化的非零小量；几何支线已经完成权 −3 的全局修复，但尚未证明原源子空间的指定特殊化单射性。本文没有把这些缺口作为未经证明的引理使用。

所附结果未经过外部同行评审，也不主张文献首创。它们是本轮已写出推导、独立核对并附精确核验的研究记录。
