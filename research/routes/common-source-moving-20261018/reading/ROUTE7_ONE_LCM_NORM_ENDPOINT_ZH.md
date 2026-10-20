# 路线七续推：一重 LCM、实际非零 Hankel 与完整整数范数终点

> 阅读维护：2026-10-20。来源：[逐字节原件](../ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。仓库基线：`c1415b65b05e3f5e670587fd0ad5226419b377ad`。

**原猜想状态：Milnor 猜想 B 尚未证明。** 本稿记录这次继续研究中取得的一个具体推进：针对任意原有理关系方向，构造了实际非零的一重 LCM Hankel；在关系假设下，移动 Padé 极点能够在真实围道内按完整局部分支相消，且移动权重没有二次指数费用。尚未得到的是同一行列式所需的严格负全共轭增长率。下面把已经证明的部分和未证明的不等式逐项分开。

详细证明分别位于 `CONTINUATION_ADELIC_ACCELERATION_ZH.md` §§13–15、`CONTINUATION_WRONSKIAN_RANK_ZH.md` 的正向 trace 续节，以及 `CONTINUATION_MULTICUSP_GEOMETRY_ZH.md` §§7.7–7.11。旧 `REPORT_ZH.md` 是前一阶段记录；当前阅读应从本稿开始。

## 1. 原目标与全部 N 的输入

原目标是：对每个 N≥3 和每个非零整数向量 c=(c_a)_{a∈I_N}，证明

$$
\mathcal L_N(c)=\sum_{a\in I_N}c_a\Lambda(\pi a/N)\ne0,
\qquad I_N=\{1\le a<N/2:(a,N)=1\}.
$$


对奇数 N，可以先用可逆的有理分布变换搬到偶数 2N。这一步没有假设目标无关性。为明确可逆性，在模 N 的单位群奇函数空间记

$$
P(a)=\Lambda(\pi a/N),\qquad
Q(a)=\Lambda(\pi b(a)/(2N)),
$$


其中 b(a) 是模 2N 中与 a 同余的唯一奇数类。二倍分布恒等式给

$$
P(a)-2P(2^{-1}a)=2Q(a).
$$


令 T 为 a↦2^{-1}a 的有符号置换。T 具有有限阶，故 I−2T 可逆：若 T^h=I，则

$$
(I-2T)^{-1}=
\frac{I+2T+\cdots+2^{h-1}T^{h-1}}{1-2^h}.
$$


所以非零有理关系通过转置逆算子变成非零有理关系，清掉固定分母后得到非零整数向量。下文的 N 指这一转换后的偶数分母。对于本来为偶数的 N，不作转换。

置

$$
K=\mathbb Q(\zeta_N+\zeta_N^{-1}),\qquad
U(m)=\sum_{a\in I_N}c_a
\frac{\zeta_N^{am}-\zeta_N^{-am}}
     {\zeta_N-\zeta_N^{-1}},
\qquad
\xi=\sum_{m\ge1}\frac{U(m)}{m^2}
=\frac{2\mathcal L_N(c)}{\sin(2\pi/N)}.
$$


U 是非零的奇 N 周期代数整数序列。其首个非零指标 m_* 满足 m_*≤φ(N)/2。由于偶 N 的 primitive 频率均为奇数，U(m+N/2)=−U(m)。这些事实已在一般共同源稿中证明。

## 2. 使用同一原关系的双周期对象

采用已经固定的归一化

$$
g(q)=\sum_{m\ge1}\frac{U(m)}{m^2}\frac{q^m}{1+q^m},
\qquad q=e^{2\pi i\tau},
\qquad x=\lambda(2\tau)/16,
\qquad F=\theta_3(2\tau)^2
=\sum_{n\ge0}\binom{2n}{n}^2x^n.
$$


有 x=q+O(q²)、q(x)∈xZ[[x]]、F^{±1}∈Z[[x]]，并且

$$
D_qx=x(1-16x)F^2,\qquad D_q=q\frac d{dq},\qquad
\theta=x\frac d{dx}.
$$


取

$$
d_0=\begin{cases}1,&4\mid N,\\2,&N\equiv2\pmod4,\end{cases}
\qquad M=6Nd_0,\qquad e=M/4,\qquad t=m_*d_0,
$$


并定义 H_d=Fg(q^d) 与

$$
J=H_{3d_0}-3H_{d_0}.
$$


J 不为零，因为其 q^t 项为 −3U(m_*)/m_*²。两个 g(q^d) 的目标周期相同，故该组合保留 −2ξ；其目标展开的常数 Tate 项因 A_{0,d}=dA_{0,1} 而精确相消。

目标点的完整分支恒等式为

$$
\boxed{
\sum_{j=0}^{e-1}J(U_4^j\tau)
=-e\xi\bigl(F+2(e-1)\tau F\bigr),
\qquad U_4=\begin{pmatrix}1&0\\4&1\end{pmatrix}.}
$$


这条恒等式本身无条件成立。它来自变换后权三源的有限 Fourier 平均：奇频率使两个 Eisenstein 部分的存活项逐项相消，剩下的只有已经明确的齐次多项式部分。没有用有限 Taylor 前缀代替全局恒等式。

假设原关系 ξ=0，则 J 在真实共同圆盘 X_M 上全纯，且上述完整局部 trace 为零。这里 X_M 是由 〈T,U_M〉 的商填入原点与目标 cusp 后得到的圆盘；x 在原点只有一个简单零，在目标点 x−1/16 具有零阶 e。

## 3. 移动 Padé 的极点确实能消去，并保留原点系数

F 是 [0,16] 上一个正概率测度的矩母函数。其 s 阶 Jacobi 压缩给 Gauss–Padé 有理函数 F_s，令 R_s=F_s^{-1}。已证明

$$
R_s\in\mathbb Q(x),\qquad
R_s=F^{-1}+O(x^{2s}).
$$


R_s 的 s−1 个有限极点均简单，位于 (1/16,∞)。更关键的是，Schur 补给精确表达

$$
R_s(x)=1-4x-x^2\langle v_s,(I-xA_s)^{-1}v_s\rangle,
\qquad \|v_s\|^2=20\quad(s\ge2),
$$


其中 A_s 为实对称矩阵，谱位于 (0,16)。这使控制费用取决于 resolvent 与极点的距离，避免把所有单根距离粗乘。

围道的构造是实际的。在目标点取坐标 v，使 x−1/16=v^e；收入完整的小 v 圆盘，再沿 τ 的正虚轴用一条窄走廊连接原点小盘。走廊保持在 Re x<1/16。适当平滑后得到固定 Jordan 域 Ω，其边界 Γ 不经过任何 Padé 极点。

Ω 内的每个 Padé 极点要么完全没有原像，要么恰有目标圆盘内全部 e 个局部分支。完整 trace 为零，所以这些极点的总留数逐个 Taylor 指标精确相消；原点仍只有指定的一个 x=0 点。因此

$$
[x^n](R_sJ)=\frac1{2\pi i}\oint_\Gamma
R_s(x)J\,\frac{dx}{x^{n+1}}.
$$


这没有宣称 R_sJ 在整个圆盘全纯。其内部确实有极点；使用的是已经证明的总留数相消。

令

$$
k=(1-16x)\theta(J/F),\qquad
k_s=(1-16x)\theta(R_sJ).
$$


前因子清掉目标分歧点的导数极点；普通 Padé 极点虽然升为二阶，完整 trace 的导数仍为零，全部极点包的留数继续相消。故

$$
\boxed{
[x^n]k_s=\frac1{2\pi i}\oint_\Gamma k_s\,\frac{dx}{x^{n+1}},
\qquad [x^n]k_s=[x^n]k\quad(0\le n\le2s-2).}
$$


同一 Γ 可以用于全部充分大的 s。对几乎处处的横截值 b，Borel–Cantelli 给 dist(b,Pole(R_s))≥exp(−√s)。结合谱质量 20 的 Schur 公式，得到 Γ 上 R_s、R_s′ 均至多 exp(O(√s))。于是 s 重 Heine 积分中移动权重的总费用为 O(s^{3/2})=o(s²)。

这是这次推进的实质之一：有理移动逆周期的真实极点已支付，保留下来的实际系数没有 Taylor 截断逆周期所产生的正二次权重费用。

## 4. 实际辅助数只有一重 LCM，而且在无限阶严格非零

同一个系数函数满足

$$
\boxed{
k=F^{-2}D_q\bigl(g(q^{3d_0})-3g(q^{d_0})\bigr)
=\sum_{n\ge0}k_nx^n.}
$$


Lambert 导数只含一重 m 分母；整数坐标变换与整数单位 F^{-2} 保持这一控制。令 L_j=lcm(1,…,j)、L_0=1，则所有有限处统一由

$$
C L_{\lfloor n/t\rfloor}k_n\in\mathcal O_K,
\qquad C=\prod_{p\mid N}p^{\lceil\log_p m_*\rceil}
$$


支付。移动 R_s 的其他素数不另计，因为实际矩阵只使用已经与 k 完全相同的有限 jets。

以下好素数可取 $p>\max(3,m_*)$，且 $p\nmid N\,N_{K/\mathbb Q}(U(m_*))$。这样的 p 在 K 中不分歧，本文采用 $v_{\mathfrak p}(p)=1$ 的归一化。对全部充分大的这些 p，以及每个 𝔭|p，实际 x 系数有

$$
p k_{tp}\equiv
-\frac{3d_0U(pm_*)}{m_*}\pmod{\mathfrak p}\ne0.
$$


U(pm_*) 是 U(m_*) 的 Galois 共轭乘圆分单位；排除固定有限素数后，右端在全部 𝔭 上为单位。在 n<tp 的窗口尚无 p 分母，到 n=2tp 又尚无 p² 指标。因此，把对应首 Hankel 矩阵乘 p 后，在模 𝔭 下第一条非零反对角线完全可见。

取

$$
s_p=tp+1,\qquad
\boxed{\Delta_p=\det(k_{i+j})_{0\le i,j<s_p}.}
$$


反对角线三角化证明

$$
\boxed{\Delta_p\ne0,\qquad
v_{\mathfrak p}(\Delta_p)=-s_p\quad(\mathfrak p\mid p).}
$$


这是具体阶数 s_p=tp+1 的实际行列式。这里不依赖从某个无限秩论证中抽取一个未定位的非零子式。

## 5. 全部有限处的行清分母与完整范数门槛

对任意 s，按第 i 行的最大指标 i+s−1 清分母，取

$$
D_s=C^s\prod_{i=0}^{s-1}
L_{\lfloor(i+s-1)/t\rfloor}.
$$


则 D_s det(k_{i+j})∈O_K。由 log L_n=n+o(n)，

$$
\boxed{\log D_s=\frac{3}{2t}s^2+o(s^2).}
$$


记 d_K=[K:Q]。因此，只要在同一无限好素数子列上证明某个 ε>0 满足

$$
\boxed{
\sum_{\sigma:K\hookrightarrow\mathbb C}
\log|\sigma(\Delta_p)|
\le-\left(\frac{3d_K}{2t}+\varepsilon\right)s_p^2,
}\tag{A}
$$


便有

$$
0<|N_{K/\mathbb Q}(D_{s_p}\Delta_p)|
\le\exp(-\varepsilon s_p^2+o(s_p^2))<1,
$$


与非零整数范数矛盾。此处已经清楚列出同一个辅助数、同一组素数、同一个系数域和全部嵌入。

**(A) 目前没有被证明。** 上面的推导证明的是该明确不等式足以收尾，不是它必然成立。

其余嵌入已有粗上界：对任意 ρ<1/16，在原点分支使用 Cauchy 与 Hadamard 得

$$
|\sigma(\Delta_p)|
\le s_p^{s_p/2}C_{\sigma,\rho}^{s_p}
\rho^{-s_p(s_p-1)},
\qquad
\limsup_{p\to\infty}\frac{\log|\sigma(\Delta_p)|}{s_p^2}
\le\log16.
$$


故一个只在指定嵌入取得新衰减的充分门槛是

$$
\boxed{
\liminf_{p\to\infty}\frac{\log|\Delta_p|}{s_p^2}
<-(d_K-1)\log16-\frac{3d_K}{2t}.}
$$


例如 N=12、m_*=1 时，d_K=2、d_0=t=1，指定嵌入必须越过 −(3+log16)≈−5.772589 的二次指数率，若其他嵌入仅用上述粗界。若能证明同一 Δ_p 的真实共同理想约消或更好的联合共轭估计，门槛可以降低；本稿没有把这种约消当成已经存在。

## 6. 已证明的迹消去为何还不是最终衰减

对 K_Γ={1/x(P):P∈Γ}，当前绝对值 Heine 估计只给

$$
\limsup_{p\to\infty}s_p^{-2}\log|\Delta_p|
\le\log\operatorname{cap}(K_\Gamma).
$$


这个界无法自动给负率。在当前 8|M 的圆盘上，a=√(1−16x) 是整数 Taylor 的代数函数，在目标点全纯，U_4 使其反号；因为 e 为偶数，它也满足相同的完整 trace 零。与此同时 a/F∈Z[[x]] 且非有理：若为有理，F 便为代数，与它的非零对数局部项矛盾。

同一移动 Padé 围道法适用于 a。因此，若只凭 trace 零与统一权重界就得到 cap(K_Γ)<1，则 a/F 的整数首 Hankel 最终全为零，Kronecker 判据又迫使它为有理，矛盾。故必须取得实际 J 所专属的带符号积分估计，或给同一实际辅助数增加有证明的算术抵扣。这里限制的是这种统一估计方法；没有证明路线七整体不可能。

## 7. 同期完成的其他结果与审查范围

这次继续研究还完成了以下相互配合的结论，其完整证明在三份续稿中：

- 全 N 的 Eichler 类注入与联合平移核；外 Wronskian 的准确相对微分阶数接口，以及允许 dilation pair-sum 碰撞的有限模形式判定。
- 现有完整 PV 场内、旧共同圆盘上固定 holonomic 有理函数的分类；实际 x 坐标的位移素数见证排除用固定 n 次幂免费代替两列 LCM。CDT 的两个径向修正也按真实较小整数源秩重新核算。
- 固定外 Wronskian 的完整前缀分母精确增长率，以及线性素数阶的实际非零三 LCM Hankel。
- 对 4|N 且 N 含奇因子的全部原方向，显式整数 neutral 投影在同等级消掉 Tate slope，保留原周期并保持非零；theta gauge 后得到真正较大的 G_N 共同圆盘。
- 完整多尖点分支和留数审查；同等级纯二幂 distribution-only 修复的准确限制；Taylor 逆周期移动截断的完整绝对积分正二次费用。

原仓库已经有 N=12 的若干 rank 与完整 Tate cocycle 结果；本次报告注明了这些旧结果的来源。有限 Fraction 与模素数核验用于排查公式、符号和坐标错误，一般量词仍由正文证明承担。本包没有声称通过形式化证明系统或外部审稿。

## 8. 最终证明状态

原目标始终是全部 N、全部非零原有理方向的无关性。本次已把一条新的路线七移动构造推进到实际的单层分母、无限阶非零、合法关系专属围道及明确的全共轭范数终点；**原猜想仍未完成，准确未证项是 (A) 或其他足以替代它的收尾定理。**

外部标准结果的定位：CDT 算术 holonomy 的定义与径向费用见 https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf §§7–8；本稿新辅助数最终使用初等整数范数。Kronecker 首 Hankel 判据可核对 Bell–Nguyen–Zannier, *D-finiteness, rationality, and height II*, Corollary 2.3，https://arxiv.org/pdf/2205.02145 。归一化与其他原始来源见 `SOURCE_PROVENANCE.json`。
