# Lobachevsky 主猜想：合流矩构造、全处分母界与无限阶障碍

日期：2026-09-30。

**状态：没有证明 Milnor 猜想 B，也没有证明原 Rodrigues 构造的 BLOCKER。** 本报告给出一个替代构造的全阶推导：显式整数多项式、同时对数矩消去、完整分母理想上界、充分大阶统一非零性；随后算出该族的一种完整证书在任意无限子列上均不能趋零。另证明固定有限种子 Laurent 接法的移动素数障碍，并核查一个镜像映射整性接法。

这些推导不依赖有限阶试验。不作所用数学原理或所得多项式族的文献首创性声明；新的部分是本轮对仓库目标的具体适配和成本核算。全阶推导仍应接受独立数学审阅。

## 1. 对象与不同构造之间的边界

沿用仓库的固定偶分母记号：

$$
M=2h\ge4,\quad r=\varphi(M)/2,\quad K=\mathbb Q(\zeta_M+\zeta_M^{-1}),
\quad I_M=\{a:0<a<h,\ (a,M)=1\}.
$$

令 $u_k=(\zeta_M^k-\zeta_M^{-k})/(\zeta_M-\zeta_M^{-1})\in\mathcal O_K$，固定 $q\in\mathbb Z^{I_M}\setminus\{0\}$，并记

$$
U_q(k)=\sum_{a\in I_M}q_au_{ak},\qquad Q=\sum_a|q_a|,
\qquad \xi_q=\sum_{k\ge1}\frac{U_q(k)}{k^2}.
$$

有 $U_q(k+h)=-U_q(k)$、$U_q(h)=0$。对任一实嵌入 $\sigma$，$|\sigma U_q(k)|\le hQ$。对相应的共轭级数采用 $|\xi_\sigma(q)|\le MQ$ 的安全界。

本报告不改动原 Rodrigues 的 $b_m$，也不把以下新族的分母证书移植给它。仓库的另一路同时 Padé 是次数 $(h-1)n$ 的**纯对数矩**系统；以下加入普通矩条件，次数变成 $2(h-1)n$，因此同样是一个不同构造。

我们使用的矩表示是

$$
\begin{aligned}
R_q(j)&=\sum_{v=1}^{h-1}\frac{U_q(v)}{(v+hj)^2},\\
w_q(x)&=\frac{-\log x}{h^2(1+x)}\sum_{v=1}^{h-1}U_q(v)x^{v/h-1},\\
\xi_q&=\int_0^1w_q(x)\,dx.
\end{aligned}
$$

来源：仓库 `proof/MAIN.md`；`experiments/results/2026-09-28-all-routes/REPORT_ZH.md` §§3、9。共轭周期仅以共轭代数系数的级数定义；不把单一实关系传播到其他周期。

## 2. 跨领域输入及实际使用位置

**随机矩阵与不相交随机路径。** Kuijlaars 的 ICM 2010 文章 §§2–3 将多重正交多项式、固定大小的 Riemann–Hilbert 系统及端点合流联系起来。这里使用的具体思想是：将对数权看成幂权对参数求导的合流极限，从而补齐可以显式求解的矩条件。本文直接证明所需恒等式与零点结论，不借用随机模型的结论替代算术估计。

**镜像对称与多参数超几何级数。** Delaygue 的 2011 预印本 §1.2 给出 Landau 阶梯函数和镜像映射整性条件。这里先用阶梯函数证明一个双参数阶乘比对全部素数都为整；§9 再检查自然的镜像映射接法，结果是更强的镜像整性条件不成立。

**离散可积系统与簇代数。** Fomin–Zelevinsky 的 Laurent 现象和 Chang–Hu–Xin 的 Hankel–Somos 表示提示用固定种子递推控制分母。§8 证明原始尾项序列有无限多个移动分母素数，从而排除一个精确定义的固定有限种子接法。

**密码学的容量方法。** Chinburg–Hemenway–Heninger–Scherr 对 Coppersmith 辅助多项式的工作提供的方法论是直接考察无限次数族的可行性，而非继续扩大搜索阶数。本文 §7 的全阶证书下限由本构造的公式独立推出，并未调用其密码学定理来证明 Lobachevsky 结论。

**行列式压缩。** Krattenthaler 的 Uvarov 型恒等式把有理改权的 Hankel 行列式商压到由零极点数决定的大小。当前相对于共同基准的修饰含分数幂；消去分数幂的变量替换会把连续矩改为稀疏矩，基准对数矩本身的算术成本也仍须计算。对数权本身并不阻止 Uvarov 恒等式适用。本文没有得到同时保存原周期和全处高度的固定维压缩，因此不将这一阅读计为完成的构造。

## 3. 全阶整数系数：不再求解逐阶矩阵逆

设 $d=h-1$、$D=2dn$，其中 $n\ge1$。定义双参数阶乘比

$$
C_h(j,n)=\frac{(h(j+n))!\,j!}{(hj)!\,(j+n)!\,(n!)^{h-1}},\qquad j,n\ge0.
\tag{3.1}
$$

### 命题 3.1

对全部 $h\ge2$、$j,n\ge0$，$C_h(j,n)$ 为正整数。

**证明。** 对任意素数 $p$，由阶乘赋值公式，

$$
v_p(C_h(j,n))=\sum_{\ell\ge1}\left[
\left\lfloor\frac{h(j+n)}{p^\ell}\right\rfloor
-\left\lfloor\frac{hj}{p^\ell}\right\rfloor
-\left\lfloor\frac{j+n}{p^\ell}\right\rfloor
+\left\lfloor\frac j{p^\ell}\right\rfloor
-(h-1)\left\lfloor\frac n{p^\ell}\right\rfloor\right].
$$

令 $x=\{j/p^\ell\}$、$y=\{n/p^\ell\}$。方括号等于

$$
\Delta_h(x,y)=\lfloor h(x+y)\rfloor-\lfloor hx\rfloor-\lfloor x+y\rfloor.
\tag{3.2}
$$

若 $x+y<1$，最后一项为零，前两项之差非负。若 $1\le x+y<2$，第一项至少为 $h$，第二项至多为 $h-1$，最后一项为 $1$，结果仍非负。因此每个素数的每层贡献非负，证明完毕。

定义整数多项式

$$
P_n(x)=\sum_{j=0}^{D}(-1)^j\binom Dj C_h(j,n)^2x^j\in\mathbb Z[x].
\tag{3.3}
$$

令 $g_n$ 为其全部系数的正最大公因子，并使用本原多项式 $\widetilde P_n=P_n/g_n$。以后涉及分母成本时允许这项本原化，不把可以整体约掉的系数公因子算成必须支付的高度。

## 4. Mellin 合流恒等式与全部阶数的正规性

记 $\alpha_v=v/h$。由阶乘分组，有

$$
C_h(j,n)=h^{hn}\prod_{v=1}^{h-1}\frac{(j+\alpha_v)_n}{n!}.
\tag{4.1}
$$

这里 $(a)_n=a(a+1)\cdots(a+n-1)$。

### 命题 4.1：精确 Mellin 恒等式

对所有 $h\ge2,n\ge1$ 和 $\Re z>0$，

$$
\int_0^1x^{z-1}P_n(x)\,dx
=\frac{h^{2hn}D!}{(n!)^{2(h-1)}}
\frac{\displaystyle\prod_{v=1}^{h-1}\prod_{k=0}^{n-1}(z-\alpha_v-k)^2}
{\displaystyle\prod_{j=0}^{D}(z+j)}.
\tag{4.2}
$$

**证明。** 左侧为 $\sum_j(-1)^j\binom DjC_h(j,n)^2/(z+j)$。右侧分子次数为 $D$，分母次数为 $D+1$，只有 $0,-1,\ldots,-D$ 这些简单极点。在 $z=-j$ 的留数，由 (4.1) 恰为 $(-1)^j\binom DjC_h(j,n)^2$。两边真分式的极点和留数完全相同，其差无极点且在无穷远趋零，故恒等。

(4.2) 的每个正零点都有二重性。因此对 $1\le v\le h-1$、$0\le k<n$，同时有

$$
\int_0^1P_n(x)x^{\alpha_v+k-1}\,dx=0,
\qquad
\int_0^1P_n(x)x^{\alpha_v+k-1}\log x\,dx=0.
\tag{4.3}
$$

这些共 $D$ 个条件，正是从纯对数矩补成合流矩的作用。普通矩消去不是额外假设，而是显式恒等式的结论。

### 命题 4.2：零点与边界非零

$P_n$ 的 $D$ 个零点全部为 $(0,1)$ 中的单根。

**证明。** 各个 $\alpha_v+k$ 不同，因为分数部分 $v/h$ 不同。作变量代换 $t=\log x$ 后，(4.3) 的测试函数成为具有不同实指数、每个指数重数二的指数多项式系统。这个系统及按指数与重数排列的每个初始子系统均为扩展完全 Chebyshev 系统。

这里可直接给出零点计数证明。对 $\sum_i e^{\lambda_it}p_i(t)$，先除以最小指数的指数函数，再求导 $\deg p_1+1$ 次，消去第一个多项式块。其余指数不同，求导在各剩余多项式空间上为可逆三角变换。反复使用 Rolle 定理并归纳，得到非零的 $s$ 维初始系统组合至多有 $s-1$ 个零点，重数计入。

若 $P_n$ 在 $(0,1)$ 中只有 $s<D$ 个符号变化，取上述系统的前 $s+1$ 个函数，解在这些点取零的 $s$ 个齐次条件。所得非零组合只在这些点有简单零点。调整整体符号后，它与 $P_n$ 的乘积非负，并在某个开区间上严格为正。其积分严格为正，与 (4.3) 的正交性矛盾。因此 $P_n$ 至少有 $D$ 个符号变化；次数为 $D$，结论成立。

记

$$
A_n=P_n(-1)>0,\qquad c_n=C_h(D,n)^2>0,
\qquad \widetilde A_n=A_n/g_n,\quad\widetilde c_n=c_n/g_n.
$$

由根位置可得

$$
\sup_{0\le x\le1}|\widetilde P_n(x)|\le\widetilde c_n,
\qquad\widetilde A_n=\widetilde c_n\prod_{i=1}^{D}(1+x_i)>\widetilde c_n.
\tag{4.4}
$$

## 5. 同一个辅助代数数：精确误差与全部有限处

因为 $\widetilde A_n-\widetilde P_n(-1)=0$，有整数多项式

$$
T_n(x)=\frac{\widetilde A_n-\widetilde P_n(x)}{1+x}
=\sum_{j=0}^{D-1}t_{n,j}x^j\in\mathbb Z[x].
$$

定义完全有限的代数数

$$
B_n(q)=\sum_{j=0}^{D-1}t_{n,j}R_q(j),
\qquad\beta_n(q)=\frac{B_n(q)}{\widetilde A_n}\in K.
\tag{5.1}
$$

它不含未知周期。代入积分得到

$$
\xi_q-\beta_n(q)=\frac1{\widetilde A_n}\int_0^1\widetilde P_n(x)w_q(x)\,dx.
\tag{5.2}
$$

### 命题 5.1：同时嵌入误差

对每个实嵌入，均有

$$
|\xi_\sigma(q)-\sigma\beta_n(q)|\le E_n(q),
\qquad
E_n(q)=\frac{7hQ}{2}\left(\frac3{17}\right)^n\frac{c_n}{A_n}.
\tag{5.3}
$$

**证明。** 对 $t=2x-1$，函数 $1/(1+x)$ 的 Chebyshev 展开为

$$
\frac1{1+x}=\frac1{\sqrt2}\left(1+2\sum_{k\ge1}(-\rho)^kT_k(t)\right),
\qquad\rho=3-2\sqrt2.
$$

截断到次数 $n-1$ 后误差至多 $\sqrt2\rho^n/(1-\rho)<(7/4)(3/17)^n$。在 (5.2) 中，(4.3) 消去这个截断多项式。再用 (4.4) 及

$$
\sum_{v=1}^{h-1}\frac{|\sigma U_q(v)|}{v^2}\le2hQ
$$

即得结论。注意 (5.3) 是上界证书，不声明实际误差具有同样的精确渐近。

### 命题 5.2：完整分母理想上界

令 $L_n=\operatorname{lcm}(1,2,\ldots,hD)$。则对所有 $n\ge1$、所有固定 $q$，

$$
L_n^2B_n(q)\in\mathcal O_K,
\qquad
\widetilde A_nL_n^2\beta_n(q)\in\mathcal O_K,
\qquad
N\mathfrak d(\beta_n(q))\le(\widetilde A_nL_n^2)^r.
\tag{5.4}
$$

**证明。** $t_{n,j}\in\mathbb Z$、$U_q(v)\in\mathcal O_K$，而 (5.1) 中所有分母均为 $(v+hj)^2$，且 $1\le v+hj<hD$。因此 $L_n^2$ 同时清除每项的全部分母，第一、二式成立。分母理想包含主理想 $(\widetilde A_nL_n^2)$，取指数得到第三式。

(5.4) 包括分歧素数、高次素数幂、随阶数移动的素数，以及 $\widetilde A_n$ 引入的全部素数。它是**完整理想的明确上界**，不将该上界冒充真实理想的精确值；完整求和后的理想公因子仍可能改进它。

## 6. 充分大阶统一非零：只对代数逼近使用 Galois 作用

### 命题 6.1

对固定 $M$，存在 $n_0(M)$，使所有 $n\ge n_0(M)$ 及所有 $q\in\mathbb Q^{I_M}\setminus\{0\}$ 都满足 $\beta_n(q)\ne0$。

**证明。** 先证明全部周期的乘法矩阵可逆。这是仓库已使用的群谱机制，下面给出不依赖目标猜想的证明。

记 $G=(\mathbb Z/M\mathbb Z)^\times$，$F(a)=\sum_{k\ge1}\sin(2\pi ak/M)/k^2$，它是 $G$ 上的奇函数。设奇字符 $\chi$ 由导子 $f\mid M$ 的本原字符 $\chi^*$ 诱导。则

$$
\sum_{a\in G}\chi(a)F(a)
=\frac{\tau(\chi^*)}{i}\frac fM
L(2,\overline{\chi^*})
\prod_{\substack{p\mid M\\p\nmid f}}(1-p\chi^*(p)).
\tag{6.1}
$$

验证 (6.1)：令 $D_0=M/f$，对额外条件 $(a,M)=1$ 中的 $p\nmid f$ 作容斥。对每个平方自由 $e$，写 $a=eb$，则模 $M/e$ 的加性和只有在 $D_0/e\mid k$ 时非零，并等于 $\chi^*(e)(D_0/e)\tau(\chi^*)\overline{\chi^*}(ke/D_0)$。对 $k^{-2}$ 求和后得到 $\mu(e)e\chi^*(e)/D_0$ 的乘积。奇性把正弦和变成加性和除以 $i$。

(6.1) 右侧非零：本原 Gauss 和非零；$L(2,\overline{\chi^*})$ 的绝对收敛 Euler 乘积非零；每个 $|p\chi^*(p)|=p>1$。因此卷积在奇字符空间上可逆。乘法矩阵与卷积只相差指标取逆，故 $(F(ab))_{a,b\in I_M}$ 可逆。

对每个 $a$，用 (5.1) 定义 $\beta_{a,n}$，即取 $q$ 为相应标准基。它具有形式 $\sum_vu_{av}b_{v,n}$，其中 $b_{v,n}\in\mathbb Q$。故对 $b\in G$ 所确定的嵌入，

$$
\sigma_b(\beta_{a,n})=\frac{\beta_{ab,n}}{u_b}.
$$

若某个有理 $q$ 满足 $\beta_n(q)=0$，其全部代数共轭给出 $\sum_aq_a\beta_{ab,n}=0$。由 (5.3)，矩阵 $(\beta_{ab,n})$ 收敛到非零公共缩放后的 $(F(ab))$，故充分大 $n$ 时可逆，推出 $q=0$。

这仅从**代数数等于零**传播其共轭。没有从指定实周期 $\xi_q=0$ 推出其余周期为零，也没有把代数 Fourier 变换当成有理线性无关性的等价变换。

## 7. 将完整预算推到无限阶：当前证书仍不能收尾

令 $\kappa=2(h-1)$，约定 $0\log0=0$，并定义

$$
\begin{aligned}
\phi_h(t)&=\kappa\log\kappa-t\log t-(\kappa-t)\log(\kappa-t)\\
&\quad+\kappa\bigl((t+1)\log(t+1)-t\log t\bigr),\quad 0\le t\le\kappa,\\
a_h&=\max_{0\le t\le\kappa}\phi_h(t),\\
\ell_h&=\kappa\bigl((\kappa+1)\log(\kappa+1)-\kappa\log\kappa\bigr),\\
s_h&=2h\log h.
\end{aligned}
\tag{7.1}
$$

最大值点唯一，位于内部，并满足 $(\kappa-t)(t+1)^\kappa=t^{\kappa+1}$。其唯一性由 $\phi_h''<0$ 得到；端点处的一阶导数分别趋于正、负无穷。特别 $a_h>\ell_h>0$。

### 命题 7.1：显式增长率

对固定 $h$，有

$$
\log A_n=(s_h+a_h)n+O_h(\log n),\qquad
\log c_n=(s_h+\ell_h)n+O_h(\log n).
\tag{7.2}
$$

**证明。** 对 $j=tn$，平衡阶乘比 (3.1) 的 Stirling 估计给出

$$
\frac1n\log C_h(j,n)
=h\log h+(h-1)\bigl((t+1)\log(t+1)-t\log t\bigr)+O_h(\log n/n),
$$

在 $0\le j\le\kappa n$ 上可取一致的对数误差。乘以二项式系数后，(3.3) 在 $x=-1$ 的各项均为正，其指数为 $s_h+\phi_h(t)$。有限和位于最大项与 $(D+1)$ 倍最大项之间，给出第一式；取 $j=D$ 得第二式。

由素数定理的 $\log\operatorname{lcm}(1,\ldots,X)=X+o(X)$ 形式，

$$
\log L_n=h\kappa n+o_h(n).
\tag{7.3}
$$

(5.4) 因此给出真正对所有阶数成立的增长控制

$$
\limsup_{n\to\infty}\frac1n\log N\mathfrak d(\beta_n(q))
\le r(s_h+a_h+2h\kappa).
\tag{7.4}
$$

(5.3) 的**误差证书**满足

$$
\lim_{n\to\infty}\frac1n\log E_n(q)
=\ell_h-a_h-\log(17/3)<0.
\tag{7.5}
$$

于是，一个仍可能通过更强完整求和约消来实现的充分条件，是同一无限子列上真实分母增长率严格小于 $a_h-\ell_h+\log(17/3)$。(7.4) 本身没有达到它。

### 命题 7.2：本原化也不能使当前 LCM 证书趋零

用已经证明的全部上界形成

$$
\mathcal C_n(q)=(\widetilde A_nL_n^2)^rE_n(q)(MQ+E_n(q))^{r-1}.
\tag{7.6}
$$

若 $\xi_q=0$，则对充分大 $n$，命题 6.1 和整数理想范数给出 $1\le\mathcal C_n(q)$。但更强地，(7.6) 自身无条件地满足

$$
\liminf_{n\to\infty}\frac1n\log\mathcal C_n(q)
\ge (r-1)a_h+\ell_h+2rh\kappa-\log(17/3)>0.
\tag{7.7}
$$

**证明。** 首项 $P_n(0)=C_h(0,n)^2$ 是正整数，故 $g_n\le P_n(0)$。Stirling 给出 $\log P_n(0)=s_hn+O_h(\log n)$。将 (7.2)–(7.5) 代入 (7.6)，得到

$$
\frac{\log\mathcal C_n(q)}n
=rs_h+(r-1)a_h+\ell_h+2rh\kappa-\log(17/3)-r\frac{\log g_n}n+o(1).
$$

使用 $\limsup n^{-1}\log g_n\le s_h$，即得下限。由于 $h\ge2$、$\kappa\ge2$、$r\ge1$，右侧严格为正。

所以这项预算在**任何**无限子列上都不会趋零。此结论排除的是 (7.6) 这套 LCM 加现有解析界的证书；不证明真实 $N\mathfrak d(\beta_n)$ 同样大，也不排除更精细的全处约消或更强实际误差估计。它避免把“已有每阶整性”误写成“已经解决净算术收尾”。

### 命题 7.3：覆盖整类整数多项式的 Chebyshev–LCM 证书障碍

前述失败并非仅因 (3.3) 这一组系数选得不好。固定 $h\ge2$、$r\ge1$。设 $P\in\mathbb Z[x]$ 非零，次数为 $D\ge n\ge1$，$A=|P(-1)|\ne0$，并取任意上界 $S\ge\sup_{[0,1]}|P|$。允许事先把 $P$ 本原化。假设沿用下列证书结构：

$$
N\mathfrak d(\beta)\le(A L_{hD}^2)^r,
\qquad E=C\left(\frac3{17}\right)^n\frac{S}{A},
\qquad\mathcal U(P,n)=(A L_{hD}^2)^rE(B+E)^{r-1},
$$

其中 $L_t=\operatorname{lcm}(1,\ldots,t)$，$C>0$、$B\ge1$ 固定。则在 $D\to\infty$ 时，无论如何选取 $n\le D$ 与 $P$，均有一致下限

$$
\liminf\frac1D\log\mathcal U(P,n)
\ge 2rh-\log(68/3)>0.
\tag{7.8}
$$

**证明。** 任意次数 $D$、首项系数 $c\ne0$ 的多项式，都满足移位 Chebyshev 极值不等式

$$
\sup_{[0,1]}|P|\ge |c|2^{1-2D}.
$$

这个不等式可由交错点证明：若 $P/c$ 的模严格小于首一移位 Chebyshev 多项式的极值，两者之差在其 $D+1$ 个交错极值点之间至少有 $D$ 个零点，但差的次数至多 $D-1$，矛盾。由于 $c$ 为非零整数，有 $S\ge2\cdot4^{-D}$。此外 $A\ge1$、$(B+E)^{r-1}\ge1$，因此

$$
\mathcal U(P,n)\ge2C\left(\frac3{17}\right)^nL_{hD}^{2r}4^{-D}.
$$

用 $n\le D$ 和 $\log L_{hD}=hD+o(D)$，得到

$$
\log\mathcal U(P,n)\ge
\bigl(2rh-\log4-\log(17/3)+o(1)\bigr)D.
$$

因为 $2rh\ge4>\log(68/3)$，证明完成。

**实际含义。** 这一障碍允许任意整数系数、任意本原化、任意次数增长与任意更精确的区间上确界计算；它仍然成立。它同时覆盖纯对数矩 Padé 与本报告合流矩族所采用的这类误差估计，只要仍用整段 $L_{hD}^2$ 充当分母证书。

因此，仅靠换整数核、加次数、消去线性系统逆矩阵中的可约公因子，或者把 $S$ 从粗上界改为真正最优上确界，都不能让**这套证书**收尾。需要降低完整求和后的实际有限处成本，或获得强于这里的解析余项机制，或更换辅助代数对象。

(7.8) 没有证明实际 $N\mathfrak d(\beta)$ 等于 LCM 上界，也没有证明实际误差接近 $E$。它是证书层面的全类不可能性结论，不能改写成“所有 Padé 方法失败”或“Milnor 猜想错误”。

### 命题 7.4：任意代数系数、系数理想约消与最优一致逼近的版本

还可以去掉“整数系数”与“采用 $3/17$ 上界”这两个限制。固定本项目的全实域 $K$、$h$ 和非零方向 $q$。设 $P(x)=\sum_{j=0}^Da_jx^j\in K[x]$，$a_D\ne0$、$A=P(-1)\ne0$，并且它满足每个余类的前 $n$ 个对数矩条件，其中 $1\le n\le D$。记系数分式理想

$$
\mathfrak I=\sum_{j=0}^{D}a_j\mathcal O_K,
\qquad \mathfrak J=(A)\mathfrak I^{-1}\subseteq\mathcal O_K.
$$

令 $S_\sigma\ge\sup_{[0,1]}|\sigma P|$，并令

$$
\varepsilon_n=\inf_{\deg R<n}\left\|\frac1{1+x}-R(x)\right\|_{\infty,[0,1]},
\qquad E_\sigma=C_\sigma\varepsilon_n\frac{S_\sigma}{|\sigma A|},
$$

其中可取固定正数 $C_\sigma=\sum_{v=1}^{h-1}|\sigma U_q(v)|/v^2>0$。$C_\sigma$ 与 $P,D,n$ 无关。允许使用全部系数的最大公共理想，形成比标量清分母更精确的上界

$$
N\mathfrak d(\beta)\le L_{hD}^{2r}N\mathfrak J
=L_{hD}^{2r}\frac{|N_{K/\mathbb Q}A|}{N\mathfrak I}.
\tag{7.9}
$$

用指定嵌入的 $E_{\sigma_0}$ 和其余嵌入的 $B_\sigma+E_\sigma$（$B_\sigma\ge|\xi_\sigma(q)|$ 固定）形成净证书 $\mathcal U_K(P,n)$。则对任意 $D\to\infty$ 的这类多项式序列，

$$
\boxed{
\liminf\frac1D\log\mathcal U_K(P,n)
\ge r\bigl(2h-\log(12+8\sqrt2)\bigr)>0.
}
\tag{7.10}
$$

**证明。** $T=(A-P)/(1+x)$ 的所有系数在 $\mathfrak I$ 中，故 $L_{hD}^2 B\in\mathfrak I$，从而 $L_{hD}^2\mathfrak J\subseteq\mathfrak d(\beta)$，得到 (7.9)。

设 $\delta=3-2\sqrt2$。$1/(1+x)$ 的第 $n$ 个移位 Chebyshev 系数为 $\sqrt2(-\delta)^n$。任何次数小于 $n$ 的多项式都无法改变这个系数，而连续函数的第 $n$ 个 Chebyshev 系数的模至多是其上确界的两倍。因此

$$
\varepsilon_n\ge\delta^n/\sqrt2.
$$

另一方面，对每个嵌入，移位 Chebyshev 极值不等式给出 $S_\sigma\ge2\cdot4^{-D}|\sigma a_D|$。由于 $a_D\in\mathfrak I$，有 $|N a_D|\ge N\mathfrak I$，故

$$
\prod_\sigma S_\sigma\ge2^r4^{-rD}N\mathfrak I.
$$

最后，在净证书中对其余嵌入使用 $B_\sigma+E_\sigma\ge E_\sigma$，得到

$$
\begin{aligned}
\mathcal U_K(P,n)
&\ge L_{hD}^{2r}\frac{|NA|}{N\mathfrak I}\prod_\sigma E_\sigma\\
&\ge 2^{r/2}\left(\prod_\sigma C_\sigma\right)
\delta^{rn}L_{hD}^{2r}4^{-rD}.
\end{aligned}
$$

代入 $n\le D$、$\log L_{hD}=hD+o(D)$，得到 (7.10)。注意 $4/\delta=12+8\sqrt2$，且 $h\ge2$ 保证正性。

这证明：换成代数系数、使用代数单位调整不同嵌入、去除非主系数理想中的公共因子、改用最优一致逼近，都不能修复**这一特定完整证书结构**。仍然可以起作用的是完整求和后额外的理想约消、超出一致范数乘积的真实积分约消，或不同的辅助对象。原 Rodrigues 的特殊余项机制并未被此命题涵盖。

## 8. 另一项无限结论：固定有限种子 Laurent 接法的障碍

尾项有限序列满足 $v_{n+1}^0+v_n^0=R_q(n)$。可以询问是否把整个序列编码为固定有限种子的 Laurent 系统，从而只保留有限个分母素数。

### 命题 8.1：无限多个移动素数

对每个固定 $M$ 和 $q\ne0$，有无限多个有理素数 $p$，对应某个 $n_p\to\infty$，使每个 $\mathfrak p\mid p$ 都满足

$$
v_{\mathfrak p}(R_q(n_p))=-2.
\tag{8.1}
$$

**证明。** 至少有 $1\le v<h$ 满足 $U_q(v)\ne0$；否则反周期性使全部离散 Fourier 系数为零，推出 $q=0$。令 $g=(v,h)$、$a=v/g$、$b=h/g$，所以 $(a,b)=1$。

由 Dirichlet 算术级数素数无穷性定理，有无限多个 $p\equiv a\pmod b$。去掉整除 $N_{K/\mathbb Q}(U_q(v))$、分歧素数及所有 $p\le h$，仍有无限多个。取 $n_p=(p-a)/b$，则

$$
v+hn_p=gp,\qquad w+hn_p=gp+(w-v)\quad(w\ne v).
$$

对 $w\ne v$，有 $0<|w-v|<p$，所以其分母在 $p$ 处为单位。唯一的极项是 $U_q(v)/(gp)^2$；其分子在每个 $\mathfrak p\mid p$ 处为单位，且 $p$ 不分歧。因此唯一极项赋值为 $-2$，其他项赋值非负，不能相消，得到 (8.1)。

特别，$N\mathfrak d(R_q(n_p))$ 含因子 $p^{2r}$。

### 推论 8.2

不存在固定有限素理想集合 $S$，使全部充分大的 $v_n^0(q)$ 都落在 $\mathcal O_K[S^{-1}]$。

否则 $R_q(n)=v_n^0+v_{n+1}^0$ 也属于该环，与 (8.1) 矛盾。

任何以固定有限个非零代数数为种子、以固定有限局部化中的元素为系数的 Laurent 多项式表示，都只可能出现有限个分母素理想。将种子本身的分子素理想也加入 $S$ 即可。因此这种表示不能覆盖上述完整尾项序列。

**范围。** 这不排除系数随 $n$ 引入新素数的递推，不排除有无限边界数据的 Toda 阵列，不排除个别子式或子列具有更强约消；也不否定 Laurent 现象定理。被排除的是把有限种子整性直接当作本项目全处分母控制的特定接法。

## 9. 镜像映射核查：整数主系数不自动带来对数伴随整性

对 $C_h(j,n)$，取向量列

$$
e=((h,h),(1,0)),\qquad
f=((h,0),(1,1),\underbrace{(0,1),\ldots,(0,1)}_{h-1}).
$$

两列不交、向量非零、向量总和相等。其 Landau 函数为 (3.2)。令 $\mathcal D$ 为单位方形中至少一个列向量与 $(x,y)$ 的内积达到 $1$ 的集合。

Delaygue 预印本 Theorem 1 的两个门槛有实质区别：$\Delta\ge0$ 给出阶乘比整性；全部相应镜像坐标的整性要求 $\Delta\ge1$ 于 $\mathcal D$。若在 $\mathcal D$ 内出现 $\Delta=0$，至少有一个镜像坐标只对有限多个素数具有全系数 $p$-整性。

现在对任意 $h\ge2$，直接取

$$
x=\frac3{2h},\qquad y=\frac1{4h}.
$$

有 $hx=3/2\ge1$，所以 $(x,y)\in\mathcal D$；但 $x+y=7/(4h)<1$，且 $\lfloor h(x+y)\rfloor=\lfloor hx\rfloor=1$，从而 $\Delta_h(x,y)=0$。将两列各重复两遍，可对 $C_h(j,n)^2$ 得到同样结论。

因此，这个自然的双变量阶乘比 building block 虽然系数全为整数，其对应镜像坐标中至少有一个并不具有几乎所有素数的全系数整性。这排除了“既然主系数整数，直接套镜像对称就得到所需对数伴随分母控制”的接法。

### 命题 9.1：可直接定位每个足够大素数的坏系数

对平方阶乘比，不仅可以检查 Delaygue 的条件，还可以独立算出坏系数的位置。定义

$$
\begin{aligned}
\mathcal F(z,w)&=\sum_{j,n\ge0}C_h(j,n)^2z^jw^n,\\
\mathcal G_2(z,w)&=2\sum_{j,n\ge0}C_h(j,n)^2
\bigl(hH_{h(j+n)}-H_{j+n}-(h-1)H_n\bigr)z^jw^n,
\end{aligned}
$$

其中 $H_0=0$，$H_m=\sum_{k=1}^m1/k$。这是重复两遍的向量列所定义的第二个标准对数伴随。由于 $C_h(j,0)=1$，第二镜像坐标除以 $w$ 后在 $w=0$ 的限制为

$$
E_h(z)=\exp\left(2(1-z)\sum_{j\ge0}(hH_{hj}-H_j)z^j\right)
=\exp\left(2h\sum_{m\ge1}\sum_{v=1}^{h-1}
\frac{z^m}{h(m-1)+v}\right).
\tag{9.1}
$$

对每个素数 $p>2h$，令 $m_p=\lceil p/h\rceil$，则

$$
v_p([z^{m_p}]E_h(z))=-1.
\tag{9.2}
$$

**证明。** $p$ 不整除 $h$，故在 $\log E_h$ 的第 $m_p$ 个系数中恰有一项为 $2h/p$，其余分母与 $p$ 互素。所有更早的对数系数也为 $p$-整。此外 $m_p<p$。指数展开的第 $m_p$ 个系数等于这一对数系数，加上较早对数系数的多项式；后者只除以 $s!$，其中 $s\le m_p<p$，因而仍为 $p$-整。唯一的负赋值为 $-1$，不能相消，证明完成。

这给出一个完整的无限阶成本后果。令 $D_N^{\mathrm{mir}}$ 为 $E_h$ 的前 $N+1$ 个系数的最小正整数公分母，则

$$
\liminf_{N\to\infty}\frac1N\log D_N^{\mathrm{mir}}\ge h.
\tag{9.3}
$$

因为每个 $2h<p\le hN$ 都由 (9.2) 贡献至少一次 $p$，取全部这些素数的乘积，再用素数定理即可。不论选择多大的固定整数 $c\ne0$，$E_h(cz)$ 也不可能具有全部整数系数：取不整除 $c$ 的大素数，(9.2) 仍然成立。

### 命题 9.2：对每个固定周期方向的全部移动素数下界

还可以把上一机制扩展到目标的任意固定方向。定义周期加权的形式级数

$$
\mathcal E_q(z)=\exp\left(2h\sum_{m\ge1}\sum_{v=1}^{h-1}
\frac{U_q(v)}{h(m-1)+v}z^m\right)=\sum_{m\ge0}e_m(q)z^m\in K[[z]].
\tag{9.4}
$$

这一定义不声称它是上述阶乘比的标准镜像坐标；它是直接使用本项目周期系数的加权变体。令

$$
\mathfrak D_N(q)=\{a\in\mathcal O_K:a e_m(q)\in\mathcal O_K\quad(0\le m\le N)\}.
$$

则对每个固定 $M$、每个固定 $q\ne0$，均有

$$
\liminf_{N\to\infty}\frac1N\log N\mathfrak D_N(q)
\ge\frac{rh}{h-1}>0.
\tag{9.5}
$$

**证明。** 排除有限多个分歧素数、$p\le2h$ 及整除任何非零 $U_q(v)$ 的范数的素数。对剩下的每个素数 $p$，乘以 $p$ 是非零模 $h$ 余类的置换。取最小的 $g_p\in\{1,\ldots,h-1\}$，使

$$
U_q([g_pp]_h)\ne0,
\qquad m_p=\lceil g_pp/h\rceil<p.
$$

这里 $[\cdot]_h$ 取 $1,\ldots,h-1$ 中的代表。在 $\log\mathcal E_q$ 的第 $m_p$ 个系数中，唯一非零的 $p$-极项为 $2hU_q([g_pp]_h)/(g_pp)$。更早出现的分母 $p,2p,\ldots,(g_p-1)p$ 所对应的 $U_q$ 全为零；所有更早的对数系数均在每个 $\mathfrak p\mid p$ 处为整。因为 $m_p<p$，指数展开不会从阶乘引入新的 $p$ 分母，故

$$
v_{\mathfrak p}(e_{m_p}(q))=-1
\qquad(\mathfrak p\mid p).
$$

并且 $m_p\le\lceil(h-1)p/h\rceil$。所以所有足够大且 $p\le hN/(h-1)$ 的素数，都在 $N\mathfrak D_N(q)$ 中贡献至少 $p^r$。把这些素数全部相乘并使用素数定理，得到 (9.5)。

因此，任何固定整数变量缩放都无法把该加权形式级数变成全系数整数级数。这一论证覆盖每个固定可能关系方向；它没有假定 $\xi_q\ne0$。

这里的形式级数均非 (5.1) 的 $\beta_n$；(9.5) 也不等于原 Rodrigues BLOCKER 的分母下界。这些结论精确限制了所定义的镜像/指数化接法，不能从其不整性推出 Milnor 猜想真假。

## 10. 当前得到什么，还没有得到什么

已给出一个面向全部偶分母、全部阶数的显式替代族，完成了整数系数、合流对数矩、所有实嵌入误差、真实分母理想的完整上界和充分大阶统一非零性。它绕过了原纯对数矩 Padé 的逐阶逆矩阵分母问题，但付出了加倍次数；并没有无成本继承旧族更低次数的估计。

进一步证明本原化后的特定 LCM 净证书在任何无限子列上都指数发散；命题 7.3 把该障碍扩展到整类整数多项式；命题 7.4 进一步允许任意代数系数、完整系数理想约消和最优一致逼近。因此这套证书结构不能证明主猜想。另两项无限结论限制了固定有限种子 Laurent 接法与自然镜像整性接法的适用范围；镜像支线还得到对每个足够大素数的精确坏系数和全系数公分母的线性指数下界。

原 Rodrigues 的 BLOCKER 保持未证。本报告没有发现足以覆盖每个固定关系方向的完整求和额外约消，也没有得到取代该收尾所需的新周期独立性定理。

## 11. 来源与阅读范围

仓库：

- `proof/MAIN.md`：https://github.com/proffitteoy/Lobachevsky/blob/main/proof/MAIN.md
- `research/status.md`：https://github.com/proffitteoy/Lobachevsky/blob/main/research/status.md
- 2026-09-28 报告 §§3、9–11：https://github.com/proffitteoy/Lobachevsky/blob/main/experiments/results/2026-09-28-all-routes/REPORT_ZH.md

外部一手材料：

1. A. B. J. Kuijlaars, *Multiple orthogonal polynomials in random matrix theory*, arXiv:1004.0846v1 (2010-04-06), §§2–3，PDF pp.4–7。阅读多重正交、RH 系统和合流路径模型；没有将其概率极限当作算术结论。https://arxiv.org/abs/1004.0846
2. E. Delaygue, *Criterion for the integrality of the Taylor coefficients of mirror maps in several variables*, arXiv:1108.4352v1 (2011-08-22), §1.2，Landau 判据及 Theorem 1，PDF pp.3–5。本文 §9 使用该定理，未独立重证其 47 页论文的全部内容。https://arxiv.org/abs/1108.4352
3. S. Fomin and A. Zelevinsky, *The Laurent phenomenon*, arXiv:math/0104241v1 (2001-04-25)，§1，特别 Theorems 1.4、1.6、1.8。https://arxiv.org/abs/math/0104241
4. X.-K. Chang, X.-B. Hu and G. Xin, *Hankel determinant solutions to several discrete integrable systems and the Laurent Property*, arXiv:1501.02879 (2015)，摘要及引言的 Hankel/Somos 接口。仅用作选路，不调用未经本报告核对的公式。https://arxiv.org/abs/1501.02879
5. T. Chinburg, B. Hemenway, N. Heninger and Z. Scherr, *Cryptographic applications of capacity theory: On the optimality of Coppersmith's method for univariate polynomials*, arXiv:1605.08065 (2016)，引言、§2 的辅助多项式问题与容量最优性说明。该文的定理没有被当作本问题的现成阻碍定理。https://arxiv.org/abs/1605.08065
6. C. Krattenthaler, *A determinant identity for moments of orthogonal polynomials that implies Uvarov's formula for the orthogonal polynomials of rationally related densities*, arXiv:2103.03969v1 (2021-03-05), Theorem 1。只核查有理改权条件及其依赖，未得到本项目的合法算术压缩。https://arxiv.org/abs/2103.03969
7. NIST DLMF §25.15，Dirichlet L-functions；用于核对绝对收敛 Euler 乘积的标准背景。https://dlmf.nist.gov/25.15

注：阶乘赋值、Stirling 公式、Chebyshev 展开、有限阿贝尔群字符正交、Dirichlet 素数无穷性定理及素数定理是本推导使用的经典基础结果。未将这些基础结果声明为本轮发现。
