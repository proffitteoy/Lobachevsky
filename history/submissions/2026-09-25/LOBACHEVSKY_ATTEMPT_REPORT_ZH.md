# Lobachevsky 最后定理攻坚：分模逼近、算术 holonomy 与 regulator 的实际检验

日期：2026-09-25。核对仓库：`proffitteoy/Lobachevsky@cf67b0d008a29033cf49c876e22cb09aba88ee87`。

**状态：本文没有证明 Milnor 猜想 B，也没有证明其 N=12 情形。** 本轮得到一个可替换旧逼近族的明确构造、精确分母理想公式、一条限定构造类别的全次数增长定理，以及一条 N=12 根单位 germ 的全阶非消失定理。下文逐项区分文献输入、本文推导、有限实验和未完成步骤；不主张文献优先权，推导仍需独立审稿。没有修改或推送远程仓库。

本轮新增结果主要针对 N=12，未得到一般 N 的统一收尾定理。原项目对一般 N 的结果不在本文中重新逐式认证。

## 1. 固定目标与两条入口

记 $G=L(2,\chi_{-4})$，$L_3=L(2,\chi_{-3})$，沿用仓库的 $\Lambda(\theta)=\frac12\sum_{k\ge1}\sin(2k\theta)/k^2$。仓库 `docs/N12_REDUCTION.md` 给出 [R1]：

$$
\Lambda(\pi/12)=\frac G3+\frac{3\sqrt3}{32}L_3,
\qquad
\Lambda(5\pi/12)=\frac G3-\frac{3\sqrt3}{32}L_3.
$$

因此目标是 $G/(\sqrt3L_3)\notin\mathbb Q$，不是单独证明 G 无理。共同归一化向量取为

$$
\theta=(4\Lambda(\pi/12),4\Lambda(5\pi/12))
=\left(\frac43G+\frac{3\sqrt3}{8}L_3,
       \frac43G-\frac{3\sqrt3}{8}L_3\right).
$$

仓库的另一个精确入口为 $S_1/S_2\notin\mathbb Q$，其中 $S_1=\frac56(9\sqrt3L_3-16G)$、$S_2=135(G-\frac{11}{16}\sqrt3L_3)<0$；两种比值通过有理分式线性变换对应 [R1]。本文同时尝试“有理关系下的全处高度矛盾”和“实 regulator 消失后的算术下降”。

**逻辑边界。** 仓库指定 Gram 第一最小值趋于无穷，与目标有理无关等价；这是完成接口。下文使用的具体分母高度界只是充分条件，不能把它误说成与猜想已经建立了双向等价。局部模 p 非零性、有限代数基、全 regulator 矩阵可逆，均不自动排除一个指定实评价的有理核 [R2–R3]。

## 2. 分模合成：把 N=12 的分母成本降下来

### 2.1 构造

令 $\rho=3+2\sqrt2$，定义

$$
R_d(t)=\frac{1+T_d(1-2t)}2=\sum_{j=0}^d(-1)^jw_{j,d}t^j,
\qquad A_d=R_d(-1)=\sum_{j=0}^d w_{j,d}.
$$

这里 $w_{0,d}=1$；对 $1\le j\le d$，有 $w_{j,d}=\frac{d\,4^j}{2(d+j)}\binom{d+j}{2j}\in\mathbb Z_{>0}$。另外 $0\le R_d(t)\le1$ 对 $0\le t\le1$ 成立，$A_d=(2+\rho^d+\rho^{-d})/4$。

采用两个偶分母模型 M=4 和 M=6。它们的整数周期序列分别为

$$
(u_k^{(4)})_{k\bmod4}=(0,1,0,-1),
\qquad
(u_k^{(6)})_{k\bmod6}=(0,1,1,0,-1,-1).
$$

定义两个有理数

$$
b_{4,d}=\frac1{A_d}\sum_{j=0}^d w_{j,d}
        \sum_{k=1}^{2j+1}\frac{u_k^{(4)}}{k^2},
\qquad
b_{6,d}=\frac1{A_d}\sum_{j=0}^d w_{j,d}
        \sum_{k=1}^{3j+1}\frac{u_k^{(6)}}{k^2}.
$$

它们分别趋向 G 与 $\frac32L_3$。第二个恒等式也可直接从级数验证：奇数 k 处 $u_k^{(6)}=\chi_{-3}(k)$，偶数 k 处 $u_k^{(6)}=-\chi_{-3}(k)$；偶数部分为 $\chi_{-3}(2)L_3/4=-L_3/4$，故总和为 $L_3-2(-L_3/4)=3L_3/2$。

置 $x_d=\frac43b_{4,d}$、$y_d=\frac14b_{6,d}$，合成为

$$
\widetilde b_d=(x_d+\sqrt3y_d,\ x_d-\sqrt3y_d).
\tag{2.1}
$$

这里说的是**偶分母模型 4、6 的拆分**；L3 的本原角色导子仍是 3。

### 定理 2.1：所有次数上的性质

对每个 $d\ge0$，$x_d,y_d$ 均为正有理数，$\widetilde b_{1,d},\widetilde b_{5,d}$ 构成 $\mathbb Q(\sqrt3)$ 的有理基。此外

$$
\|\widetilde b_d-\theta\|_\infty=O(\rho^{-d}),
\qquad
12A_d\operatorname{lcm}(1,\ldots,3d+1)^2\,
\widetilde b_{a,d}\in\mathbb Z[\sqrt3].
\tag{2.2}
$$

**证明。** 每个内层部分和至少为 $1-\sum_{k\ge2}k^{-2}=2-\zeta(2)>0$，因此两种正权平均都为正。若 $q_1\widetilde b_{1,d}+q_5\widetilde b_{5,d}=0$，则

$$
(q_1+q_5)x_d+\sqrt3(q_1-q_5)y_d=0.
$$

有理、无理部分分别为零，加上 $x_dy_d\ne0$，得到 $q_1=q_5=0$。这证明每阶的代数满维，并没有对极限周期施加 Galois 作用。

误差可以独立于仓库的矩阵构造证明。令 $M\in\{4,6\}$、$h=M/2$、$s_M=2\cos(2\pi/M)$，故 $s_4=0,s_6=1$。周期关系为 $u_{hj+k}^{(M)}=(-1)^ju_k^{(M)}$，尾项母函数为 $\sum_{l\ge0}u_{l+2}^{(M)}t^l=(s_M-t)/(1-s_Mt+t^2)$。用 $1/k^2=\int_0^1t^{k-1}(-\log t)\,dt$，得到精确恒等式

$$
\xi_M-b_{M,d}=\frac1{A_d}\int_0^1
 t(-\log t)R_d(t^h)\frac{s_M-t}{1-s_Mt+t^2}\,dt,
\quad \xi_4=G,\quad\xi_6=\frac32L_3.
\tag{2.3}
$$

所有换序都由绝对收敛与有限求和保证。在 M=4 时右侧严格为负，在 M=6 时严格为正。因此还得到 $b_{4,d}>G$、$b_{6,d}<3L_3/2$，对所有 d 成立。

记 $J_d^{(h)}(2)=\int_0^1t(-\log t)R_d(t^h)\,dt=\sum_{j=0}^d(-1)^jw_{j,d}/(2+hj)^2$。由分母在积分区间的正下界，得到有理误差界 $e_{4,d}=J_d^{(2)}(2)/A_d$、$e_{6,d}=4J_d^{(3)}(2)/(3A_d)$。故可取

$$
\|\widetilde b_d-\theta\|_\infty
\le\frac43e_{4,d}+\frac{\sqrt3}{4}e_{6,d}
<\frac43e_{4,d}+\frac7{16}e_{6,d}.
$$

每个 J 不超过 1/4，所以得到 (2.2) 的指数界。最后，两个部分和的最大分母指标分别为 $2d+1$ 和 $3d+1$，再计入系数 4/3 与 1/4，得到共同整数清分母因子。证毕。

### 2.2 与旧构造相比，具体改变了什么

仓库 M=12、h=6、r=2 的旧构造可以用 $A_d\operatorname{lcm}(1,\ldots,6d+2)^2$ 清分母 [R2]。新构造把这个因子换为 $12A_d\operatorname{lcm}(1,\ldots,3d+1)^2$，误差仍为 $O(\rho^{-d})$，而且不再需要等到素数次数才保证有限代数满维。

由素数定理，旧共同分母的对数增长率为 $\log\rho+12$，新共同分母为 $\log\rho+6$。这是**已证明的共同分母上界改进**。它不证明真实最小分母具有相同增长率，也不排除额外公因子消去。

## 3. 精确计算全处分母：二次数域公式

### 定理 3.1

设 $\alpha=(a+b\sqrt3)/D\ne0$，其中 $a,b\in\mathbb Z$、$D\ge1$、$\gcd(a,b,D)=1$。对分母理想 $\mathfrak d(\alpha)=\{z\in\mathbb Z[\sqrt3]:z\alpha\in\mathbb Z[\sqrt3]\}$，有

$$
N\mathfrak d(\alpha)=\frac{D^2}{\gcd(D,|a^2-3b^2|)},
\qquad
H_{\rm fin}(\alpha)=\log N\mathfrak d(\alpha).
\tag{3.1}
$$

**证明。** 乘以 $a+b\sqrt3$ 的整矩阵为 $C=\left(\begin{smallmatrix}a&3b\\b&a\end{smallmatrix}\right)$。分母理想的指数等于模 D 线性映射 C 的像的大小。C 的 Smith 第一因子为 $g=\gcd(a,b)$，第二因子绝对值为 $|a^2-3b^2|/g$。因为 $\gcd(g,D)=1$，模 D 的像大小为 $D^2/\gcd(D,|a^2-3b^2|)$。证毕。

从两个有理坐标 x、y 出发，令 D 为其最简分母的最小公倍数，a=Dx，b=Dy，即满足定理条件。此公式同时处理分裂、惯性和分歧素数，无需逐个分解巨大整数，也无需以粗共同分母替代真实分母理想。

### 3.1 范数收尾需要多强的界

若固定 $0\ne q\in\mathbb Z^2$ 是真实关系方向，则 $\alpha_d=q\cdot\widetilde b_d$ 满足 $0<|\alpha_d|\le C_q\rho^{-d}$，另一嵌入 $|\sigma\alpha_d|=O_q(1)$。非零主分式理想的范数给出

$$
1\le e^{H_{\rm fin}(\alpha_d)}|\alpha_d\,\sigma\alpha_d|
\le C'_q\exp(H_{\rm fin}(\alpha_d)-d\log\rho).
\tag{3.2}
$$

因此，沿无限子列证明 $H_{\rm fin}(\alpha_d)-d\log\rho\to-\infty$ 就可以闭合。不能由一个素数处赋值 −2 代替这一全处条件。

### 3.2 精确实验

脚本对 d=3,5,7,11,17,31,61,127,251,509，以及 q=(1,0),(1,1),(1,−1),(1,2),(2,1)，计算旧、新两族的最简二次域坐标和真实分母理想范数。下表只显示 q=(1,0) 的 $H_{\rm fin}/d$：

| d | 旧 M=12 构造 | 分模合成构造 |
|---:|---:|---:|
| 31 | 26.9562877354 | 14.6414563331 |
| 61 | 27.2960314458 | 15.4058496265 |
| 127 | 27.5013224305 | 15.3782728735 |
| 251 | 27.4638259435 | 15.3959544014 |
| 509 | 27.4909531953 | 15.4540834872 |

式 (3.2) 对应的指数阈值是 $\log\rho=1.7627471740\ldots$。q=(1,0) 本来就不是实际关系方向；这张表只用于度量构造成本，不能由它排除所有假定关系方向的特殊约消。

旧、新粗分母理想上界对应的指数分别是 $2\log\rho+24\approx27.5254943481$ 与 $2\log\rho+12\approx15.5254943481$。**上界未达到阈值，不等于已经证明所有约消方案必然失败。** 本轮证明了成本下降，尚未证明 (3.2) 所需的净收益。

## 4. Arithmetic holonomy：构造真正可代入的母函数

CDT 证明了 $1,\zeta(2),L_3$ 的有理线性无关 [C1]。这不直接处理 G 与 $\sqrt3L_3$。其 Remark 11.1.17 还明确指出，两类经典 Catalan 逼近的已知分母增长使其方法不能原样奏效，除非引入新思想；这个判断的适用范围是文中两类构造，不是所有可能的 N=12 构造。

### 定理 4.1：Chebyshev 三角变换的精确母函数

对任意形式序列 $S_j$，令 $S(t)=\sum_{j\ge0}S_jt^j$、$B_d=\sum_{j=0}^dw_{j,d}S_j$。则形式幂级数恒等式为

$$
\sum_{d\ge0}B_dz^d
=\frac{S_0}{1-z}
 +\frac{1+z}{4(1-z)}
  \left[S\!\left(\frac{4z}{(1-z)^2}\right)-S_0\right].
\tag{4.1}
$$

**证明。** 对 j=0，$\sum_{d\ge0}w_{0,d}z^d=(1-z)^{-1}$。对 j≥1，Chebyshev 母函数的系数提取得到
$\sum_{d\ge j}w_{j,d}z^d=\frac{1+z}{4(1-z)}(4z/(1-z)^2)^j$。每个 z 系数只涉及有限项，交换求和即得 (4.1)。证毕。

对一般偶分母原模型，令 $S_{a,j}=\sum_{k=1}^{hj+r}u_{ak}/k^2$，则

$$
(1-t)S_a(t)=S_{a,0}+t\sum_{l=1}^h u_{a(r+l)}F_l(t),
\qquad
F_l(t)=\sum_{j\ge0}\frac{(-t)^j}{(hj+r+l)^2},
$$

且 $F_l$ 满足显式非齐次微分方程 $(h\vartheta_t+r+l)^2F_l=1/(1+t)$。这提供了一个实际的 holonomic 系统；(4.1) 给出其有理拉回，未经最小阶化。对本轮 M=4、6 的 S 分别取 r=1，再线性合成。

现在**先去掉核的归一化分母**，研究 $B_{q,d}=A_d(q\cdot\widetilde b_d)$。其系数分母可由 $12\operatorname{lcm}(1,\ldots,3d+1)^2$ 控制，而不再含 A。假设 $q\cdot\theta=0$ 时 $B_{q,d}=O_q(1)$，因此相应母函数在指定嵌入下的 Taylor 收敛半径至少为 1。这是可精确陈述的额外收敛性。

但在另一嵌入下情况不同。令 s=q1+q5、t=q1−q5、$x_\infty=4G/3$、$y_\infty=3L_3/8$。假定关系意味着 $s x_\infty+\sqrt3t y_\infty=0$；非零 q 迫使 s,t 均非零，故共轭极限为 $s x_\infty-\sqrt3t y_\infty=2s x_\infty\ne0$。因此共轭后的 $B_{q,d}$ 仍以 $\rho^d$ 增长，收敛半径为 $\rho^{-1}$。

**本轮到达的位置：** 明确了母函数、拉回、系数分母和两个嵌入的不同收敛性。尚未证明一个考虑全部嵌入、解析延拓、函数秩与有限处分母的 CDT 不等式具有正余量，因而没有调用其结论结束证明。这里没有证明 holonomy 路线不可能成功。

CDT 后续有效逼近工作 [C2] 确实提供额外工具，但应用其中固定数域、固定 S-unit 数据的定理时，不能把不断增长的圆分域和素数阶单位族当作不变输入，也不能省略常数依赖。

## 5. Mixed motives / 超几何：得到一条全次数禁阻

Mixed-motive 文献 [M1] 提供只含 1、G 的周期积分族；新文献 [M2] 把其中一个子族识别为 Rivoal–Zudilin–Nesterenko 的 Catalan 超几何积分族。2026-09-22 的 [M3] 进一步改进了一个有效构造的有理逼近指数。以下只取所需输入，不把二维 motive 自动等同于二维实周期像。

令 $\phi=(1+\sqrt5)/2$、$\beta=\phi^{-5}$，设

$$
\psi(x,y)=\frac{xy(1-x)(1-y)}{1-xy},
\qquad d\mu=\frac{dx\,dy}{\sqrt{x(1-y)}(1-xy)},
\qquad J_n=\int_{[0,1]^2}\psi^n\,d\mu.
$$

文献给出 $J_n=u_nG-v_n$、$16^nu_n\in\mathbb Z$、$16^nL_{2n}^2v_n\in\mathbb Z$，其中 $L_m=\operatorname{lcm}(1,\ldots,m)$ [M3, (1.2)–(1.5)]。

### 定理 5.1：任意非负整数多项式滤波的下界

设 $P_d\in\mathbb Z[u]$ 的次数恰为 d，且 $P_d(u)\ge0$ 对 $u\in[0,16\beta]$ 成立。定义

$$
\mathcal L_d=L_{2d}^2\int_{[0,1]^2}P_d(16\psi)\,d\mu.
$$

则 $\mathcal L_d\in\mathbb ZG+\mathbb Z$、$\mathcal L_d>0$，并且对任何这样的多项式序列，都有

$$
\liminf_{d\to\infty}\frac{\log\mathcal L_d}{d}
\ge4+\log(4\beta)
=2.980235235821873\ldots>0.
\tag{5.1}
$$

因此，**在这一积分族中，使用上述标准清分母因子的任意非负整数多项式滤波，都不能直接产生趋零的整数线性形式。** 定理不涉及除以实际公因子后的形式，也不涉及可取正负值的滤波。

**证明。** 首先 $0\le\psi\le\beta$。令 z=√(xy)，由 x+y≥2√(xy) 得到 $\psi\le z^2(1-z)/(1+z)$。右侧在 $z=\phi^{-1}$ 取得最大值 $\phi^{-5}$，等号在 x=y=z 达到。

第二，把正测度 μ 通过 u=16ψ 推前为 ν。对任意闭区间 $I\subset(0,16\beta)$，存在 $c_I>0$ 使得 $d\nu\ge c_Idu$ 在 I 上成立：取对角线 x=y、0<x<φ⁻¹，u 沿其严格递增，且梯度非零；在这些内点的小邻域使用局部坐标变换，μ 的密度为正。对紧区间有限覆盖得到统一正下界。

第三，设 I 长度为 ℓ，$Q_d$ 是平移缩放到 I 的 d 阶 Legendre 多项式，满足 $|Q_d|\le1$，并与次数低于 d 的多项式正交。若 P_d 的首项系数为 $a_d\in\mathbb Z\setminus\{0\}$，则

$$
\int_I P_d(u)\,du
\ge\left|\int_I P_d(u)Q_d(u)\,du\right|
=\frac{|a_d|\,\ell^{d+1}}{(2d+1)\binom{2d}{d}}
\ge\frac{\ell^{d+1}}{(2d+1)\binom{2d}{d}}.
\tag{5.2}
$$

中间恒等式由 Rodrigues 公式积分分部得到；非负性用于第一个不等式。故积分至少为 $c_I\ell^{d+1}/((2d+1)\binom{2d}{d})$。

第四，由素数定理 $\log L_{2d}^2=4d+o(d)$，且 $\log\binom{2d}{d}=d\log4+o(d)$。先固定 I 取下极限，再令其长度趋向 $16\beta$，得到 (5.1)。整性则由 $P_d(16\psi)$ 展开后，$L_{2d}^216^nJ_n\in\mathbb ZG+\mathbb Z$ 对 n≤d 成立。证毕。

### 5.2 这给“大公因子”提出了数量要求

若 $\mathcal L_d=A_d'G-B_d'$ 是上述指定整系数表示，令 $g_d=\gcd(A_d',B_d')$。欲使 $\mathcal L_d/g_d\to0$，必须有 $g_d/\mathcal L_d\to\infty$。特别地，$\log g_d/d$ 的下极限不能小于式 (5.1) 中的常数。仅把整条形式统一放大再除回去不会形成有效收益；评价额外约消时应固定本原滤波或明确去掉这种共同缩放。

这个定理给出了全次数的必要算术成本，未证明足够大的真实公因子不存在。它为 Fischler–Zudilin 类大公因子策略留下入口，也准确说明什么数量级的收益才有意义。

### 5.3 实际代入 2026 年的新滤波

定理 5.1 包含 $P_{n+m}(u)=u^n(1-u)^m$、m 为偶数的情形；此时它正好给出下述标准清分母后的形式。

[M3] 使用 $\widetilde J_{n,m}=\int\psi^n(1-16\psi)^m\,d\mu$，标准清分母因子为 $D_{n,m}=16^nL_{2n+2m}^2$。取 m 偶数、m/n→α，Laplace 原理给出

$$
\lim\frac1n\log\widetilde J_{n,m}=\log M(\alpha),
\quad
M(\alpha)=\max\left\{
\frac1{16(1+\alpha)}\left(\frac\alpha{1+\alpha}\right)^\alpha,
\ \beta(16\beta-1)^\alpha\right\}.
$$

α=0 用连续约定。两项分别来自 [0,1/16] 上的内部最大值与 [1/16,β] 上的右端点。因为 m 为偶数，积分无符号抵消，推前测度在内部有正质量，在 β 的任意邻域也有正质量，故上、下界给出相同的指数极限。

标准清分母后的指数为 $E(\alpha)=\log16+4(1+\alpha)+\log M(\alpha)$。两支的一个交点经数值计算为 $\alpha_0\approx3.317657316557260$。不依赖交点计算即可严格证明 E 始终为正：保留 M 定义中的第二项，有 $E(\alpha)\ge4+\log(16\beta)+\alpha[4+\log(16\beta-1)]$，而 $16\beta>1$、$16\beta-1>1/4$。例如，$E(0)\approx4.366529596942$，$E(\alpha_0)\approx14.933866005786$。

这与 [M3] 对商 $\widetilde v/\widetilde u$ 的逼近指数改善相容：用其系数增长率评价得到约 0.52427→0.62335 的已保证下界，但已保证的下界仍小于 1。这里没有证明真实最简分母下的指数至多为这些数。改进商逼近与让标准整系数线性形式趋零，是不同的数量要求。

## 6. K3、Habiro 与 Iwasawa：直接检查实周期消失后还剩什么

Hutchinson 的结论是 cyclic quantum dilogarithm map 与 K3 Chern class 之间的恒等式 $R_\zeta=c_\zeta^2$ [K1]。Habiro 数域模块把 K3 类与根单位形式展开、Frobenius 黏合放进同一结构 [H1]。Fang–Chen 将某个例外 Iwasawa 分量的主部系数识别为带 Euler 修正的 p-adic Bloch/Coleman regulator [I1]。这些都是有用的比较定理；它们的陈述没有给出“一个指定复嵌入的实 regulator 为零，就迫使相应 p-adic regulator 为零”。

### 6.1 一个可直接计算的半移位奇 Pochhammer germ

对 h>0，令

$$
F_z(h)=\sum_{n\ge0}\log(1-ze^{-(n+1/2)h}),
\quad z_1=e^{i\pi/6},\ z_5=e^{5i\pi/6},
$$

取各项随其模趋零时趋向 0 的连续对数分支。对 $q=(q_1,q_5)\in\mathbb Q^2$，定义 $\Phi_q(h)=\sum_{a=1,5}q_a(F_{z_a}(h)-F_{\overline z_a}(h))$、$V_q=q_1\Lambda(\pi/12)+q_5\Lambda(5\pi/12)$。

Euler–Maclaurin 展开得到

$$
\Phi_q(h)=-\frac{4iV_q}{h}
+\frac{ih}{24}\{2(q_1+q_5)+\sqrt3(q_1-q_5)\}
+\frac{7ih^3}{2880}\{7(q_1+q_5)+4\sqrt3(q_1-q_5)\}
+O_q(h^5).
\tag{6.1}
$$

这里只研究这个明确写出的标准 germ，没有声称它等于任何尚未构造的、经过全阶修正的 Habiro 截面。

### 定理 6.1：每一个奇数阶正则系数都单独识别有理方向

对每个 k≥0，$h^{2k+1}$ 的系数在 $q\in\mathbb Q^2$ 上的核都为零。

**证明。** 定义 $P_0(t)=t$、$P_{k+1}(t)=\frac{1+t^2}{4}\frac d{dt}[(1+t^2)P_k'(t)]$。由归纳，P_k 只有奇次幂且系数为正有理数。它等于 $\frac{d^{2k}}{d\vartheta^{2k}}\cot(\vartheta/2)$ 在 $t=\cot(\vartheta/2)$ 下的表达式。

Euler–Maclaurin 的一般项为

$$
i\,\frac{|B_{2k+2}(1/2)|}{(2k+2)!}
 \bigl(q_1P_k(2+\sqrt3)+q_5P_k(2-\sqrt3)\bigr)h^{2k+1}.
$$

$P_k(2+\sqrt3)=a_k+b_k\sqrt3$ 中 $a_k,b_k$ 均为正有理数，另一个值是其共轭。系数为零就要求 $a_k(q_1+q_5)=b_k(q_1-q_5)=0$，故 q=0。证毕。

特别地，对非零整数 q，H=max(|q1|,|q5|)，第一项中的 $C_q=2(q_1+q_5)+\sqrt3(q_1-q_5)$ 满足 $N(C_q)=q_1^2+14q_1q_5+q_5^2\in\mathbb Z\setminus\{0\}$，且 $|\sigma C_q|\le4H$，故 $|C_q|\ge1/(4H)$。

**含义。** 假定 Vq=0 只删除 $h^{-1}$ 项；紧接着的 h 项仍非零。扣掉有限多个正则修正项之后，下一个奇数阶项仍非零。这一结论有全阶证明，不是只试算头几个 Taylor 系数。

### 定理 6.2：完整正则形式级数的收敛半径为零

固定非零有理 q。式 (6.1) 的全部正则幂级数不在任何非零圆盘收敛。

**证明。** 对 0<ϑ<π、k≥1，cot 的部分分式给出

$$
P_k(\cot(\vartheta/2))
=2(2k)!\sum_{m\in\mathbb Z}(\vartheta+2\pi m)^{-(2k+1)}
\sim2(2k)!\vartheta^{-(2k+1)}.
$$

若 q1≠0，ϑ1=π/6 对 ϑ5=5π/6 的贡献呈几何主导；若 q1=0，则使用 ϑ5。另一方面 $|B_{2k+2}(1/2)|/(2k+2)!\sim2/(2\pi)^{2k+2}$。相乘后的非零系数具有阶乘增长，其 $(2k+1)$ 次方根趋于无穷，故收敛半径为零。证毕。

这并不否定 Habiro 形式展开或 p-adic 黏合——相关结构并不要求这个复幂级数收敛 [H1]。它说明成功的反修正若存在，需要控制一个真正的全阶形式/重求和对象及其算术成本，不能直接把有限反修正或普通收敛幂级数当作桥梁。本轮没有构造出具有所需统一全处高度界的这种修正。

## 7. Hermite–Padé / Siegel lemma 的接入边界

Lai–Li [P1] 的结论是在分母趋向无穷时，为相关 Chowla–Milnor 空间提供增长的维数下界；它没有给出每个固定分母上 φ(N)/2 的满维结论。Fischler [P2] 的 Siegel lemma、改进线性无关判据和重数估计也提供非显式形式的构造工具，但不能免去对当前指定两个周期的秩与净误差的验证。

本文定理 5.1 使正滤波类的一个必要收益量明确化。下一种真正不同的尝试应允许积分的符号消去，或证明本原构造中足够大的非平凡公因子；同时保留对 $G,\sqrt3L_3$ 的有理系数对应。由 Q+QG 的形式跨到这两个周期，还需处理常数项、系数域及联合非零性，不能分别得到两条逼近后直接把比值的无理性当作结论。

本轮没有构造并验证一个满足这些要求的无限 Hermite–Padé 族。该部分是适用性审查和后续构造约束，不冒充已完成的第四条证明路线。

## 8. 额外来源审查：一篇声称 Catalan 无理性的 2026 预印本

检索发现 Zhi-Wei Sun 的 arXiv:2609.04176v1，标题为 *Catalan’s constant is irrational*。不能仅凭标题将其作为已证输入。本轮核对到 v1 第 4 页、式 (2.3) 后的一条具体中间断言不成立 [A1]。

原文取 $\Pi_i=\prod_{h=1}^B(2(i+h)+1)^2$，并把

$$
\frac{\Pi_i}{2(i+j)+1}
 \sum_{0\le k<j}\frac{(-1)^{j-1-k}}{(2(i+k)+1)^2}
$$

称为 i 的次数至多 2B−3 的多项式。当 B=2、S=1、j=1 时，此表达式是 $(2i+3)(2i+5)^2/(2i+1)^2$，在 i=−1/2 有极点，因而并非多项式。其据此断言为零的有限差分，在 a=0 时实际为

$$
\sum_{i=0}^4(-1)^i\binom4i
\frac{(2i+3)(2i+5)^2}{(2i+1)^2}
=\frac{3596288}{99225}\ne0.
$$

这个反例是对原文特定中间恒等式的反例，**不是 Catalan 无理性命题的反例，也不声称作者不存在修复方案**。因此本文不依赖该预印本的主结论。即使 G 的单独无理性由其他论证成立，也仍不直接解决本文 N=12 的两个周期比值问题。

## 9. 交付物与复现

`cheb_probe.py` 和 `split_probe.py` 只用 Python 标准库；`verify_math.py` 另需 SymPy、mpmath。运行方式见 README。全部巨大有理数和分母理想范数保存在 JSON；表格只是其对数的显示值。

验证程序检查 Chebyshev 权重、母函数变换、140 个分母理想核指数实例、Legendre 恒等式、P0 至 P10 的多项式结构、周期数值归一化、旧新误差界及上述文献反例。数值误差检查采用 100 位精度；它们是独立一致性检查，不替代正文证明和有理积分证书。

**本轮准确结论：** 分模合成实际降低了算术成本；正 Catalan 滤波的标准分母版本有全次数增长障碍；标准 N=12 Pochhammer germ 的所有正则奇数阶都不被非零有理方向消去。尚未取得式 (3.2) 所需的全处净高度上界，也未建立从单个实 regulator 消失到局部 K3 类消失的桥梁。猜想的最终状态保持未证。

## 10. 来源与定位

以下 URL 用代码形式给出，便于复制。所有文献均在 2026-09-25 查核；依赖的版本和具体位置如下。

**[R1]** 仓库 `docs/N12_REDUCTION.md`，固定提交 cf67b0d008a29033cf49c876e22cb09aba88ee87。N12 归一化、Sun–Zhou 两个级数及比值变换。`https://github.com/proffitteoy/Lobachevsky/blob/cf67b0d008a29033cf49c876e22cb09aba88ee87/docs/N12_REDUCTION.md`

**[R2]** 同提交 `history/submissions/2026-09-25/RESULTS_ZH.md`，§1 旧 Chebyshev 逼近，§2 整数基平衡与最小值等价接口。`https://github.com/proffitteoy/Lobachevsky/blob/cf67b0d008a29033cf49c876e22cb09aba88ee87/history/submissions/2026-09-25/RESULTS_ZH.md`

**[R3]** 同提交 `history/submissions/2026-09-25/FOLLOWUP_BLOCKER_AUDIT_ZH_READABLE.md`，§§1–5 全处分母缺口。`https://github.com/proffitteoy/Lobachevsky/blob/cf67b0d008a29033cf49c876e22cb09aba88ee87/history/submissions/2026-09-25/FOLLOWUP_BLOCKER_AUDIT_ZH_READABLE.md`

**[C1]** Calegari–Dimitrov–Tang, *The linear independence of 1, ζ(2), and L(2,χ−3)*, arXiv:2408.15403v2。Theorem A；§11.1，特别是 Remark 11.1.17（印刷页 163–164）；§13。`https://arxiv.org/pdf/2408.15403v2`

**[C2]** 同作者，*Arithmetic holonomy bounds and effective Diophantine approximation*, arXiv:2510.04156v1。有效化与应用的精确输入条件。`https://arxiv.org/html/2510.04156v1`

**[M1]** Eskandari–Murty–Nemoto, *Mixed motives and linear forms in the Catalan constant*, arXiv:2510.20648v3。二维 motive 与积分属于 Q+QG 的定理。`https://arxiv.org/abs/2510.20648`

**[M2]** Eskandari, *On two families of period integrals related to Catalan’s constant*, arXiv:2609.26308v1。motive 周期族与超几何族的变换。`https://arxiv.org/abs/2609.26308`

**[M3]** Eskandari, *Improved rational approximations to Catalan’s constant*, arXiv:2609.26354v1（2026-09-22）。§§1–2 的积分与分母，§§3–5 的渐近。`https://arxiv.org/html/2609.26354v1`

**[P1]** Lai–Li, *A partial result towards the Chowla–Milnor conjecture*, arXiv:2505.12687v2。注意增长参数与固定分母问题的区别。`https://arxiv.org/abs/2505.12687`

**[P2]** Fischler, *Linear independence of odd zeta values using Siegel’s lemma*, arXiv:2109.10136v3。采用修订后的秩条件与线性无关判据。`https://arxiv.org/abs/2109.10136`

**[K1]** Hutchinson, *The Chern class for K3 and the cyclic quantum dilogarithm*, arXiv:2104.14413v4。$R_\zeta=c_\zeta^2$。`https://arxiv.org/abs/2104.14413`

**[H1]** Garoufalidis–Scholze–Wheeler–Zagier, *The Habiro ring of a number field*, arXiv:2412.04241v2。Theorem 2 及根单位形式展开的定义；不能把形式黏合误认成单个实 regulator 的单射。`https://arxiv.org/html/2412.04241v2`

**[I1]** Fang–Chen, *Bloch-regulator Principal Parts of Cyclotomic Iwasawa Pseudomeasures*, arXiv:2608.29587v1。Theorem 1.1 及局部消失准则的条件。`https://arxiv.org/html/2608.29587v1`

**[A1]** Zhi-Wei Sun, *Catalan’s constant is irrational*, arXiv:2609.04176v1。本文只用于审查第 4 页中间断言；不采用主结论。`https://arxiv.org/pdf/2609.04176v1`
