# Lobachevsky 主猜想：五条路线的实际尝试与一条秩一改进

日期：2026-09-28。仓库读取基线：`e696d46d57f115ff1943dc9d47fc43c606733f5d`（#024）。

**结论：本轮没有证明 Milnor 主猜想 B，也没有证明仓库原 Rodrigues 构造的 BLOCKER。** 本轮给出一般偶分母上的辅助引理、明确的新有限构造、全嵌入上界、部分素数层公式和可复算的精确实验。不主张这些一般数学原理具有文献首创性；未修改远端仓库。

最重要的新增内容，是把组合尾项的非指定共轭表示为“正区间上的有符号测度，加上负点的单个原子”。这保留一个秩一修正，避免对所有共轭逐项取绝对值产生的二次指数损失。在此基础上，可以同时保证非零子式、使用整系数移位滤波，并得到一个具体的新算术门槛。

## 1. 范围、符号与原证明停点

固定偶数 $M\ge4$，令 $h=M/2$、$r=\varphi(M)/2$、$\theta=2\pi/M$、$\zeta=e^{i\theta}$、$K=\mathbb Q(\zeta+\zeta^{-1})$。记

$$
I_M=\{a:0<a<h,\ (a,M)=1\},\qquad
u_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}}.
$$

此处 $u_k$ 为实圆分整数。下文公式中的 $u$ 均指上述数；不用它表示尾项权重。固定 $q=(q_a)_{a\in I_M}\in\mathbb Z^r\setminus\{0\}$，且不让它随逼近阶数变化。令

$$
U_q(k)=\sum_{a\in I_M}q_a u_{ak},\qquad
Q=\sum_a|q_a|,\qquad
\xi_q=\sum_{k\ge1}\frac{U_q(k)}{k^2}
=\sum_{a\in I_M}q_a\frac{2\Lambda(\pi a/M)}{\sin\theta}.
$$

由于 $a\in I_M$ 均为奇数，有 $U_q(k+h)=-U_q(k)$、$U_q(h)=0$。对每个实嵌入 $\sigma$，有安全的一致界 $|\sigma U_q(k)|\le hQ$。

仓库原主线要求在假设 $\xi_q=0$ 后，对原固定 Rodrigues 和 $b_m(q)$ 证明完整分母理想净量沿同一无限子列趋零。这一命题没有被本报告中的新构造替换。奇分母的有理可逆约化沿用仓库 `proof/lemmas/01-rational-reduction.md`；它不涉及分别按坐标作代数缩放。

本轮尝试五条路线：组合尾项与素数层；有理函数工程；周期系数同时 Padé；算术 holonomy；调节子。前三条落实到构造与精确计算；后两条落实到明确的微分系统或代数命题，以及无法直接调用外部结论的具体原因。“尝试全部五条”不表示穷尽这些理论的所有变形。

## 2. 外部文献核验与必须保留的限制

Sun 的 2026 年 Catalan 预印本给出加权尾项、有限差分、子式和素数幂估计的架构。Wachs 的核查指出其全局预算遗漏一个 $2\log 2\,B^2$ 量级贡献；现有推导不足以证明所声称的主定理。因此，本报告不使用“Catalan 常数无理”作为已证输入，也不复制原文的最终净收益常数。

Lai–Li 的更新结果针对模数增大时的维数下界；这不能直接成为固定 $M$ 的满维结论。David–Hirata-Kohno–Kawashima 的现成判据有严格的赋值大小条件，单位根参数与目标点 $1$ 不直接满足。CDT 的算术 holonomy 还要求完整的分母矩阵、解析拉回与正预算。Calegari–Garoufalidis–Zagier 的有限处调节子单射性作用于 Bloch 类模幂，不能直接从一个实周期坐标为零推出。

核验范围限于上述论证用到的定义、定理及相关段落；没有把打开论文或下载全文等同于审定全文。出处和阅读范围见第 13 节。

## 3. 组合尾项：先修复从 Catalan 到本问题的接法

### 3.1 递推与关系假设下的代数化

对 $1\le v\le h-1$、$n\ge0$ 定义

$$
T_{v,n}=\sum_{j\ge0}\frac{(-1)^j}{(v+h(n+j))^2},\qquad
V_n(q)=\sum_{v=1}^{h-1}U_q(v)T_{v,n}.
$$

直接相加得到

$$
V_n(q)+V_{n+1}(q)=R_q(n),\qquad
R_q(n)=\sum_{v=1}^{h-1}\frac{U_q(v)}{(v+hn)^2}\in K,
\qquad V_0(q)=\xi_q.
\tag{3.1}
$$

定义完全有限的代数序列

$$
v_0^0(q)=0,\qquad v_{n+1}^0(q)=R_q(n)-v_n^0(q).
\tag{3.2}
$$

设 $S_n(q)=\sum_{k=1}^{hn}U_q(k)/k^2$，则

$$
V_n(q)=(-1)^n(\xi_q-S_n(q)),\qquad
v_n^0(q)=(-1)^{n+1}S_n(q).
\tag{3.3}
$$

故在假设 $\xi_q=0$ 的指定实嵌入中，$v_n^0(q)=V_n(q)$。计算 $v_n^0$ 不需要输入任何未知周期。

这里修复了直接搬用 Catalan 尾项的关键问题：一个线性关系只使组合 $V_n(q)$ 代数化，不使各个 $T_{v,n}$ 分别成为有理数或代数数。

### 3.2 有符号矩表示

由 $\int_0^1 x^{s-1}(-\log x)\,dx=s^{-2}$ 可得

$$
V_n(q)=\int_0^1x^n w_q(x)\,dx,
\qquad
w_q(x)=\frac{-\log x}{h^2(1+x)}
\sum_{v=1}^{h-1}U_q(v)x^{v/h-1}.
\tag{3.4}
$$

这个测度一般有符号，不能直接援引正测度 Hankel 行列式的正定性。对所有实嵌入，$\|w_q^\sigma\|_1\le MQ$，且 $|\xi_\sigma(q)|\le MQ$。

### 3.3 符号变化次数最多为 $r-1$

令 $P_q(t)=\sum_{v=1}^{h-1}U_q(v)t^{v-1}$、$c_a=2\cos(a\theta)$。反周期生成函数给出

$$
\frac{P_q(t)}{1+t^h}
=\sum_{a\in I_M}\frac{q_a u_a}{1-c_at+t^2}.
$$

设 $X=t+t^{-1}>2$，则

$$
\frac{tP_q(t)}{1+t^h}
=\sum_a\frac{q_au_a}{X-c_a}
=\frac{N_q(X)}{\prod_a(X-c_a)},\qquad
\deg N_q\le r-1.
\tag{3.5}
$$

各极点 $c_a$ 不同，且 $u_a>0$。若 $N_q$ 恒为零，取各极点留数便得到 $q_a=0$，矛盾。因此 $N_q$ 非零。在 $0<t<1$ 中所有分母因子为正，$X(t)$ 严格单调，所以 $w_q$ 最多有 $r-1$ 个零点，特别最多有 $r-1$ 次符号变化。

**此结论对每个固定偶分母和每个非零实方向成立；它不依赖目标线性无关性。**

## 4. 全阶满秩：允许有限个额外行，处理有符号测度

令 $P_B\in\mathbb R[x]$ 非零且在 $(0,1)$ 非负，$n_0\ge0$。定义 $(B+r-1)\times B$ 矩阵

$$
\mathcal H_{ij}=\int_0^1x^{n_0+i+j}P_B(x)w_q(x)\,dx,
\qquad 0\le i\le B+r-2,\quad0\le j\le B-1.
\tag{4.1}
$$

**命题 4.1：** 对所有 $B\ge1$，矩阵 $\mathcal H$ 的列秩为 $B$。

**证明。** 设列关系对应非零多项式 $p(x)$，次数不超过 $B-1$。则它与 $x^i$ 的积分在 $0\le i\le B+r-2$ 全为零。取 $w_q$ 的各符号变化点，以它们为根构造次数至多 $r-1$ 的多项式 $z(x)$，并选总体符号使 $z(x)w_q(x)\ge0$。多项式 $p(x)z(x)$ 的次数至多 $B+r-2$，故列关系推出

$$
\int_0^1x^{n_0}P_B(x)p(x)^2z(x)w_q(x)\,dx=0.
$$

被积函数非负，且非零多项式的零点不会覆盖 $w_q$ 非零的开区间，因此积分严格为正，矛盾。证毕。

对于整系数 $P_B(x)=\sum_l a_lx^l$，可用有限代数序列构造矩阵

$$
\mathcal H^0_{ij}=\sum_l a_l v^0_{n_0+i+j+l}(q)\in K.
\tag{4.2}
$$

在 $\xi_q=0$ 的假设下，它等于 (4.1)，因此至少一个 $B$ 阶子式非零。选取按字典序第一个精确非零子式即可；行集允许依赖 $B,M,q$。本命题不保证每个子式非零，也不保证总能选择主子式。

这是本轮第一项全阶非零性结果。它与“在有限阶上算到满秩”有不同的证据强度。

## 5. 最重要的改进：非指定嵌入只有一个负点原子

### 5.1 必须逐个嵌入重新写序列

对实嵌入 $\sigma$，令 $\xi_\sigma=\int_0^1w_q^\sigma(x)\,dx$。由递推可得

$$
\sigma v_n^0(q)
=\int_0^1x^n w_q^\sigma(x)\,dx-(-1)^n\xi_\sigma
=\int x^n\,d\mu_\sigma(x),
\quad
\mu_\sigma=w_q^\sigma(x)\,dx-\xi_\sigma\delta_{-1}.
\tag{5.1}
$$

只有指定嵌入在关系假设下满足 $\xi_\sigma=0$。其他嵌入的周期不能删去，但它们仅产生位于 $-1$ 的单个原子。因此每个共轭矩阵与正区间矩矩阵之间的差为秩至多一。

此前试验中的权重 $v_n^0/(n+1)$ 把这一个原子变成了 $[-1,0]$ 上的均匀测度。正区间部分的密度为

$$
\nu_q(y)=\int_y^1\frac{w_q(x)}x\,dx,\qquad
\frac{V_n(q)}{n+1}=\int_0^1y^n\nu_q(y)\,dy.
$$

有 $\|\nu_q\|_1\le C$。由 $\nu_q(1)=0$、$\nu_q'=-w_q/y$ 及 Rolle 定理，$\nu_q$ 也至多有 $r-1$ 次符号变化，故第 4 节的满秩证明仍适用。然而，非指定共轭的支持成为整个 $[-1,1]$，总变差界为 $2C$。首一 Chebyshev 估计在这个区间给出 $B^B4^{B-1}2^{-B(B-1)}$ 的 Vandermonde 平方界；有限差分再引入 $2^{KB}$ 上界。本轮保留这些早期模型作对照，最终采用保持单个原子的无权尾项。

### 5.2 任意非负整数核的同一套精确上界

设 $|P_B(x)|\le S_B$ 于 $[0,1]$，$A_B=|P_B(-1)|$，$C=MQ$。选非零子式行集 $J_B$，记

$$
e_B=\sum_{i\in J_B}i-\frac{B(B-1)}2,\qquad 0\le e_B\le B(r-1).
$$

以下以 $B\ge2$ 为例。定义有理上界

$$
\mathscr A_B=
\frac{B^B}{B!}B^{e_B}4^{-(B-1)^2}(CS_B)^B,
\tag{5.2}
$$

$$
\mathscr C_B=
\mathscr A_B+
\frac{(B-1)^{B-1}}{(B-1)!}B^{e_B}
4^{B-1-(B-2)^2}(CS_B)^{B-1}CA_B.
\tag{5.3}
$$

在指定关系嵌入中，$|\gamma_B(q)|\le\mathscr A_B$；其余嵌入中，$|\sigma\gamma_B(q)|\le\mathscr C_B$。

**证明概要。** 用 Andreief 恒等式把子式写为两个广义 Vandermonde 行列式的积分。行指数相对标准指数的差给出一个次数 $e_B$ 的 Schur 多项式，在 $|x_i|\le1$ 上的模不超过 $B^{e_B}$。用首一移位 Chebyshev 多项式代替单项式，并应用 Hadamard 不等式，可得

$$
\sup_{x_i\in[0,1]}\prod_{i<j}(x_i-x_j)^2
\le B^B4^{-(B-1)^2}.
$$

展开 (5.1) 的乘积测度时，至少两个变量等于 $-1$ 的项因 Vandermonde 为零而消失。纯正区间项给出 (5.2)；恰有一个负点原子的项，除剩余 $B-1$ 个点的 Vandermonde 外，至多多出 $\prod(1+x_i)^2\le4^{B-1}$，得到 (5.3)。所有常数均作用于同一个子式，未将不同嵌入的未知周期相互混同。

对于 $x^{n_0}(1-x)^K$ 滤波，可把起始位移因子并入核，并把 (4.1) 中核外的起始指数设为零；取

$$
S_B=\left(\frac{n_0}{n_0+K}\right)^{n_0}
\left(\frac K{n_0+K}\right)^K,\qquad A_B=2^K.
$$

因此负点部分只缴纳一次 $2^K$，不会缴纳 $2^{KB}$。这一差别在 $K$ 与 $B$ 同阶时影响二次指数。

### 5.3 无滤波核的算术门槛

取 $P_B=1$、$n_0=1$。定义真实分母理想 $\mathfrak d(\gamma)$。若 $\gamma_B\ne0$，则

$$
1\le N\mathfrak d(\gamma_B)\,|N_{K/\mathbb Q}\gamma_B|
\le\mathcal N_B^{\rm atom}(q):=
N\mathfrak d(\gamma_B)\mathscr A_B\mathscr C_B^{r-1}.
\tag{5.4}
$$

对固定 $M,q$，由 $e_B=O_M(B)$ 得

$$
\log\mathcal N_B^{\rm atom}(q)
\le\log N\mathfrak d(\gamma_B)-r\log4\,B^2+O_{M,q}(B\log B).
\tag{5.5}
$$

相比把非指定共轭当作整个 $[-1,1]$ 区间测度的旧权重估计，二次衰减系数由 $(r+1)\log2$ 改为 $2r\log2$。这是解析预算的真实改进，不是主猜想证明。

## 6. 同次数更强的整数核，以及最终得到的新表达式

考虑非负整数多项式

$$
P(x)=x^2(1-x)^2(1-2x)^2.
$$

令 $t=x(1-x)\in[0,1/4]$，则 $P(x)=t^2(1-4t)$。求导得最大点 $t=1/6$，所以

$$
\max_{[0,1]}P(x)=\frac1{108},\qquad P(-1)=36.
\tag{6.1}
$$

取 $P_B=P^B$，其次数为 $6B$。同次数的常见核 $[x(1-x)]^{3B}$ 的上确界为 $64^{-B}$，负点值的绝对值为 $8^B$。新核将正区间上界改善为 $108^{-B}$；负点代价从 $8^B$ 到 $36^B$ 的增加只作用于一次原子项，是 $O(B)$ 的对数成本。

定义移位算子 $(\mathsf Ef)_n=f_{n+1}$。以 (3.2) 为输入，取

$$
\gamma_B(q)=
\det\left[(P(\mathsf E)^Bv^0(q))_{1+i+j}\right]_{
 i\in J_B,\ 0\le j\le B-1},
\quad J_B\subset\{0,\ldots,B+r-2\},\quad|J_B|=B,
\tag{6.2}
$$

其中 $J_B$ 为第一个非零子式的行集。在关系假设下，命题 4.1 保证选择存在。$P_B\ge0$ 且只有有限零点，故不会破坏该证明。

将 $S_B=108^{-B}$、$A_B=36^B$ 代入 (5.2)—(5.4)，得到

$$
\boxed{
\log\mathcal N_B^{\rm cubic}(q)
\le \log N\mathfrak d(\gamma_B(q))
-r\log432\,B^2+O_{M,q}(B\log B).
}
\tag{6.3}
$$

因此，一个明确而尚未证明的充分条件是：在每个固定可能关系方向上存在同一无限子列，使

$$
\boxed{
\limsup_{j\to\infty}
\frac{\log N\mathfrak d(\gamma_{B_j}(q))}{B_j^2}
<r\log432.
}
\tag{6.4}
$$

更精确的最终目标是 $\mathcal N_{B_j}^{\rm cubic}(q)\to0$；(6.4) 只是一个方便的充分条件。非零性、同一个有限代数对象及所有实嵌入的界已在上文给出。**完整分母理想的无限阶增长估计仍未得到。** 此条件属于新 Hankel 构造，不等同于原 Rodrigues BLOCKER。

同次数新旧核共比较 30 对有限模型，新核在 13 对中改善完整净上界，另 17 对没有改善。解析上界变强不保证分母理想变小；两者必须共同验收。

## 7. 素数层：终端移动素数的公式与尚未覆盖的部分

先取无滤波的主子式，$n_0=1$、$n_{\max}=n_0+2B-2$、$T=hn_{\max}-1$。设素数 $p$ 满足

$$
T/2<p\le T,\qquad p>n_{\max}+1,\qquad p\nmid h.
$$

有限和中至多只有 $k=p$ 一项的分母含有 $p$。记 $j_p=\lfloor p/h\rfloor$，则对 $n=n_0+i+j$，令 $\mathcal O_{K,(p)}=\mathcal O_K\otimes_\mathbb Z\mathbb Z_{(p)}$；在 $p$ 处局部化后有

$$
p^2v_n^0(q)\equiv(-1)^{n+1}U_q(p)\,\mathbf1_{n>j_p}\pmod{p\mathcal O_{K,(p)}}.
\tag{7.1}
$$

此前有权序列 $w_n^0=v_n^0/(n+1)$ 的对应式为

$$
p^2w_n^0(q)\equiv
\frac{(-1)^{n+1}U_q(p)}{n+1}\,\mathbf1_{n>j_p}
\pmod{p\mathcal O_{K,(p)}}.
\tag{7.2}
$$

这里 $U_q(p)$ 已包含反周期符号，不应再附加一次 $(-1)^{j_p}$。

更强的是，矩阵可以精确拆成一个 $p^{-2}$ 倍的奇异部分与 $p$ 整部分。奇异部分前若干行全为零，秩至多

$$
t_p=\min\bigl(B,\max(0,n_0+2B-2-j_p)\bigr).
$$

用行列式多线性展开，只有至多 $t_p$ 个奇异列的项可能非零，从而

$$
v_p\bigl(N\mathfrak d(\gamma_B)\bigr)\le2rt_p.
\tag{7.3}
$$

这是上界，不是赋值精确等式；特殊方向可能产生更多约消。对非主子式可按奇异部分非零行数给出对应界。

已用精确实圆分域算术检验 522 个素数层模型、49,344 个数域元素同余（逐一核对共 153,408 个有理坐标），全部通过。(7.1) 和 (7.2) 在所设范围内可通过乘除 $n+1$ 相互验证。

**缺口：** 这只处理一段终端移动素数。中间尺度素数、高次素数幂、$p\mid2h$、滤波后各层的共同子式以及完整理想 gcd 均须一并控制。它没有推出 (6.4)，也不能将未计入的层归入 $o(B^2)$。

## 8. 路线二：有理函数工程的一个实际适配

### 8.1 简单移位极点为何回到同一尾项框架

对有限有理系数 $c_j$，令 $R(z)=\sum_jc_j/(z+j)$。对导数作交错求和，会得到 $\sum_jc_jT_{v,j}$ 一类组合。利用 (3.1)，它们都可重写为同一个目标周期的系数与有限有理修正。因此，仅改变整数移位简单极点并求导，会产生新的尾项滤波，但不会自动形成独立的算术约消机制。

这只约束该具体子类，不能用来否定所有 Lai–Li 型有理函数、混合分数位移或多行线性形式系统。

### 8.2 一个完整可检验的族

定义

$$
b_{n,\ell}(q)=2^{-n}\sum_{j=0}^n\binom njS_{n+\ell+j}(q),
\qquad 0\le\ell\le r-1.
\tag{8.1}
$$

由 (3.3)—(3.4) 得到精确余项

$$
\xi_q-b_{n,\ell}(q)
=\frac{(-1)^{n+\ell}}{2^n}
\int_0^1x^\ell[x(1-x)]^n w_q(x)\,dx.
\tag{8.2}
$$

故每个实嵌入上的误差不超过 $MQ\,8^{-n}$。利用第 4 节同一个符号变化多项式，$r$ 个 $\ell$ 的余项不可能同时为零。关系假设下，每阶至少有一个 $b_{n,\ell}(q)\ne0$。

对同一非零代数数，完整净证书为

$$
N\mathfrak d(b_{n,\ell})\,E_n(MQ+E_n)^{r-1},\qquad E_n=MQ\,8^{-n}.
$$

本轮 294 组精确试验均未使它小于 $1$。这不排除更好的估计或不同有理函数族，但当前子类没有完成算术收尾。

还有一个必须保留的下降问题：一个在代数数域上可逆的 Fourier 或角色变换，并不保持指定实数族的 $\mathbb Q$-维数。例如 $\operatorname{diag}(1,1/\sqrt2)$ 将 $(1,\sqrt2)$ 变成 $(1,1)$。因此外部 Hurwitz-zeta 维数下界与本目标之间不能只写“由 Fourier 变换即得”。

## 9. 路线三：在 $z=1$ 上真正构造同时 Padé 系统

### 9.1 正矩系统与每阶正规性

令

$$
f_v(z)=\sum_{j\ge0}\frac{(-1)^jz^j}{(v+hj)^2}
=\int_0^1\frac{x^{v/h-1}(-\log x)}{h^2(1+zx)}\,dx,
\quad1\le v\le h-1.
$$

目标为 $f_v(1)=T_{v,0}$。固定 $n\ge1$，记 $d=h-1$、$N=dn$。寻找首一多项式 $p_N(x)=\sum_{j=0}^Nc_jx^j$，满足

$$
\sum_{j=0}^N\frac{c_j}{[v+h(k+j)]^2}=0,
\qquad1\le v\le h-1,\quad0\le k\le n-1,
\qquad c_N=1.
\tag{9.1}
$$

这给出 $N$ 个有理线性方程。

**命题 9.1：** (9.1) 对每个 $h,n$ 有唯一有理解；$p_N$ 的全部 $N$ 个零点均为 $(0,1)$ 中的单根。因此 $p_N(-1)\ne0$。

**证明。** 指数 $v/h-1+k$ 两两不同，按大小排列后，相应实幂函数构成 Chebyshev 系统。它们和普通单项式的混合矩阵关于正测度 $(-\log x)dx/h^2$ 非奇异：将其行列式写成两个广义 Vandermonde 的积分，严格符号一致，积分非零。故首一解存在且唯一。若 $p_N$ 的符号变化少于 $N$，利用相同 Chebyshev 系统的若干函数插值出与之同号变化的函数，其与 $p_N$ 的积分严格非零，与全部正交条件矛盾。次数为 $N$，故恰有 $N$ 个内部单根。证毕。

令 $Q_N(z)=(-z)^Np_N(-1/z)$，则 $Q_N(0)=1$、全部系数为正，特别 $Q_N(1)>0$。这解决了**所构造这一族**在目标点 $1$ 的分母非零问题，不需要套用外部定理的严格赋值半径条件。

### 9.2 有理逼近及显式误差

由于 $[p_N(-1)-p_N(x)]/(1+x)$ 为次数至多 $N-1$ 的多项式，下式完全由有限有理和算出：

$$
b_{v,n}=\frac1{p_N(-1)}\int_0^1
\frac{p_N(-1)-p_N(x)}{1+x}
\frac{x^{v/h-1}(-\log x)}{h^2}\,dx\in\mathbb Q.
\tag{9.2}
$$

精确误差为

$$
f_v(1)-b_{v,n}=\frac1{p_N(-1)}\int_0^1
\frac{p_N(x)}{1+x}\frac{x^{v/h-1}(-\log x)}{h^2}\,dx.
$$

取 $S_N\ge\sup_{[0,1]}|p_N|$。根位置已给出 $S_N\le1$；代码进一步以精确 Bernstein 细分改进上界。利用 $1/(1+x)$ 的 Chebyshev 展开，截断为次数 $n-1$ 的多项式，误差不超过

$$
\frac74\left(\frac3{17}\right)^n.
$$

这是由 $3-2\sqrt2<3/17$ 与 $\sqrt2/(1-(3-2\sqrt2))<7/4$ 得出的有理界。正交性消去截断多项式，因此

$$
|f_v(1)-b_{v,n}|
\le\frac7{4v^2}\left(\frac3{17}\right)^n
\frac{S_N}{|p_N(-1)|}.
\tag{9.3}
$$

组合 $b_n(q)=\sum_vU_q(v)b_{v,n}\in K$ 的所有嵌入误差由 (9.3) 同时控制。

### 9.3 辅助代数数的最终非零性

仅有 $Q_N(1)\ne0$ 还不够。这里进一步使用仓库已给出的全周期矩阵谱引理：若 $F(a)=2\Lambda(\pi a/M)$，则 $H=(F(ab))$ 满足 $\sigma_{\min}(H)\ge\pi^2/(30M)$。本族全部 $b_{v,n}$ 为有理数，故对应有限 Fourier 逼近保持代数 Galois 协变性。

由 (9.3)、$S_N\le1$、$|p_N(-1)|\ge1$ 及 $\sum v^{-2}<2$，一个明确充分条件是

$$
35Mr\left(\frac3{17}\right)^n<3.
\tag{9.4}
$$

在此条件下逼近矩阵可逆，因此对所有非零有理方向 $q$，$b_n(q)\ne0$。这使用的是代数逼近的 Galois 共轭，不把一个实周期关系传到其他嵌入。

### 9.4 实验中的分母成本

精确构造 12 个系统，逐个核对所有正交方程、$p_N(-1)\ne0$ 和系数符号；对三个方向计算了 36 个真实分母理想净证书，均未小于 $1$。另用 110 位精度检查 64 个逐余类误差，最大“真实误差／有理上界”约为 $0.003592$；该数值诊断不是一般误差证明，证明在 (9.3)。

一个具体风险来自求解和归一化所引入的额外素因子。以 $M=8,q=(1,0)$ 为例，将真实分母理想范数中所有 $p\le h(N+n)-1$ 的素因子完整除去，剩余因子的对数占总对数比例，在 $n=1,2,3$ 分别约为 57.35%、68.44%、78.45%。这些剩余素因子不来自原始矩积分的分母范围，而来自线性系统求解和归一化的商。

这些比例只描述三阶有限数据，不是二次增长定理。它说明“正规性和边界非零”已经解决后，仍有独立的算术高度问题。本族使用全部 $h-1$ 个余类；压缩到实际 $r$ 维空间的同时保留有理性与正规性，也尚未完成。

## 10. 路线四：显式微分系统已经建出，但它不自动提供 holonomy 收尾

令

$$
F_a(z)=\sum_{k\ge1}\frac{u_{ak}}{k^2}z^k
=\frac{\operatorname{Li}_2(\zeta^az)-\operatorname{Li}_2(\zeta^{-a}z)}{\zeta-\zeta^{-1}},
\qquad \vartheta=z\frac d{dz}.
$$

直接求导得到

$$
\vartheta^2F_a(z)=\frac{u_a z}{1-c_a z+z^2}.
\tag{10.1}
$$

于是 $1,F_a,\vartheta F_a$ 给出 $K(z)$ 上的 $2r+1$ 维微分闭包。其函数域线性无关可由各个不同极点的单值化增量证明：绕 $\zeta^{-a}$ 一圈，$\vartheta F_a$ 增加非零常数，$F_a$ 增加该常数乘以 $\log(z/\zeta^{-a})$；其他 $a$ 对应函数无此增量。一个有理函数系数关系因此先迫使 $F_a$ 的系数为零，再迫使 $\vartheta F_a$ 的系数为零。

但所有这些函数在 $z=1$ 都已经全纯。假设 $\sum q_aF_a(1)=0$，只给出一个普通点的线性值条件，并不自动消去某个极点或扩大解析域。并且

$$
\vartheta F_a(1)=\frac{\pi(1/2-a/M)}{\sin\theta},
$$

说明函数级线性无关与点值级线性无关必须严格分开。

因此，本轮完成的是显式微分系统和独立性核对；没有构成满足 CDT 全部条件的有理微分空间、分母矩阵、关系依赖的解析拉回和正预算。仓库原有的“$A\xi-B$ 母函数在关系假设下消去奇点”的结构仍比直接在 $F_a$ 上套定理更接近所需机制。

DHK 的现成严格赋值条件也不能单凭改变变量名称修复：单位根参数和单位评价点之间的相对大小不会因共同缩放而改变。第 9 节通过直接构造解决的是一项具体边界问题，并未宣称满足所有现成 holonomy 判据。

## 11. 路线五：调节子下降的一个等价性审计

在形式空间 $V=\mathbb Q^{I_M}$ 上令 $G=(\mathbb Z/M\mathbb Z)^\times$ 按角度乘法作用，用奇性处理负代表。记 $\ell(q)=\sum_aq_aF(a)$。

仓库群谱引理保证全部坐标组成的矩阵 $H$ 可逆。于是

$$
\boxed{
G\,\ker_{\mathbb Q}\ell\subseteq\ker_{\mathbb Q}\ell
\quad\Longleftrightarrow\quad
\ker_{\mathbb Q}\ell=\{0\}.
}
\tag{11.1}
$$

**证明。** 若核稳定，$q\in\ker\ell$ 推出 $\ell(gq)=0$ 对每个 $g$ 成立，即 $Hq=0$，故 $q=0$。反向显然。

因此，“指定实关系自动传播到全部 Galois 坐标”在这个形式空间中已经与目标无关性等价，不能作为免费补上的引理。

CGZ 的模幂调节子单射性并不提供这种传播。它要求先得到相应 Bloch 类在有限处的消失或幂下降；本轮没有从单一实周期为零推出这一输入。该路线仍可指导结构和条件性推论，但没有产生新的无条件点值结论。

## 12. 精确计算、复算范围与解释边界

### 12.1 真实分母理想范数

全部净证书使用 $\mathcal O_K=\mathbb Z[\zeta+\zeta^{-1}]$。给定非零 $b=\beta/D$，令 $A_\beta$ 为整基上乘以 $\beta$ 的整数矩阵，Smith 不变量为 $s_i$。精确计算

$$
N\mathfrak d(b)=\frac{D^r}{\prod_{i=1}^r\gcd(D,s_i)},\qquad
N_{K/\mathbb Q}(b)=\frac{\det A_\beta}{D^r}.
$$

每个模型均断言 $N\mathfrak d(b)|N(b)|$ 是正整数。没有将标量公分母 $D^r$ 冒充真实理想分母。所有阈值比较使用有理数；对数仅供显示。

### 12.2 净证书汇总

| 构造 | 精确净证书数 | 小于 1 的数量 | 最小自然对数净上界 |
|---|---:|---:|---:|
| 有理函数／beta 滤波 | 294 | 0 | 10.057410 |
| 最初的加权尾项 Hankel | 69 | 0 | 37.642926 |
| 加权尾项有限差分 | 180 | 0 | 86.971716 |
| 同时边界 Padé | 36 | 0 | 48.570406 |
| 秩一原子 Hankel 与差分 | 264 | 0 | 28.514229 |
| 同次数整数核比较 | 60 | 0 | 163.299804 |
| 合计 | 903 | 0 | — |

模数为 $M=8,10,12,16,30$，覆盖 $r=2,4$；方向为 $e_1$、$e_1-e_2$、全一向量。它们是测试方向，不是已知的真实关系方向。不同构造测试阶数不同：beta 滤波最高 $n=24$；基础 Hankel 最大 $B=8$；原子族在 $M=16$ 最大 $B=6$、$M=30$ 最大 $B=4$；同次数核比较 $B=2,3$；Padé 最高次数为 15。

另有 522 个素数层、49,344 个数域元素同余（逐一核对共 153,408 个有理坐标）、12 个 Padé 正规性系统、64 个 Padé 高精度诊断、45 个真实尾项行列式高精度诊断及 48 个秩一原子界高精度诊断。

**0 个净上界小于 1，只表示当前构造、参数和证书没有得到范数矛盾。** 它不证明全部未来阶数失败，不排除更精确的上界，不证明所有可能关系方向的分母都有某个下界，也不反驳主猜想。较小的普通浮点误差同样不代替整数范数证书。

### 12.3 实际文件

- `verify_all_routes.py`：beta、有权 Hankel、同时 Padé；实圆分域、Smith 分母理想。
- `verify_extensions.py`：有权差分、终端移动素数同余、Padé 大素因子来源审计。
- `verify_atomic_hankel.py`：秩一原子构造及无权差分。
- `verify_integer_kernels.py`：相同次数的两种整数核比较。
- `verify_analytic_checks.py`：110 位数值诊断，独立标注为非证明证据。
- `verify_atomic_analytics.py`：100 位核对新整数核的纯矩界与原子界，区分真实尾项和有限代数序列。
- 各 `*_results.json`、`moving_prime_checks.json`、`pade_constructions.json`、`analytic_diagnostics.json` 保存精确数据及诊断。

## 13. 来源与适用范围

仓库来源均固定到 #024，而不追踪未来的 `main`：

1. `proof/BLOCKER.md`：原 Rodrigues 命题的量词和净预算。
2. `proof/lemmas/01-rational-reduction.md`：奇到偶的有理可逆约化。
3. `history/submissions/2026-09-28/LOBACHEVSKY_JOINT_PROJECTION_READABLE.md` §§1–3：群谱非零性、整基与代数逼近的最终非零性。
4. `research/routes/holonomy.md`：已有解析覆盖与未完成的 CDT 输入。

仓库固定版本入口：
`https://github.com/proffitteoy/Lobachevsky/tree/e696d46d57f115ff1943dc9d47fc43c606733f5d`

外部文献：

[S] Z.-W. Sun, *Catalan’s constant is irrational*, arXiv:2609.04176v1。使用架构而不采用其主定理；核验加权尾项及残差矩阵定义。`https://arxiv.org/html/2609.04176v1`

[W] D. Wachs, *A note on a recent claimed proof of the irrationality of Catalan’s constant*, arXiv:2609.22339v1。核验摘要、秩修正与遗漏的二进项；该文没有得出 Catalan 无理性的结论。`https://arxiv.org/html/2609.22339v1`

[LL] L. Lai, J. Li, *A partial result towards the Chowla–Milnor conjecture*, arXiv:2505.12687v2。核验主定理、参数范围及有理函数构造；不把变模数的对数维数下界当成固定模数满维。`https://arxiv.org/abs/2505.12687v2`

[DHK] S. David, N. Hirata-Kohno, M. Kawashima, *Linear independence criteria for generalized polylogarithms with distinct shifts*, arXiv:2202.13931v2。核验 Theorems 2.1、2.6 的严格赋值条件及周期系数范围；PDF 定理页已查看。`https://arxiv.org/pdf/2202.13931`

[CDT] F. Calegari, V. Dimitrov, Y. Tang, *Arithmetic holonomy bounds and effective Diophantine approximation*, arXiv:2510.04156。核验 Theorem 2.1 的输入与正预算条件；PDF 定理页已查看。`https://arxiv.org/pdf/2510.04156`

[CGZ] F. Calegari, S. Garoufalidis, D. Zagier, *Bloch groups, algebraic K-theory, units, and Nahm’s conjecture*, arXiv:1712.04887v3。核验 Theorem 1.2 的模幂对象及单射条件；PDF 定理页已查看。`https://arxiv.org/pdf/1712.04887`

## 14. 本轮后的判断

有实质改变的是：组合尾项的符号变化次数、全阶满秩的附加行数、边界 Padé 的全阶正规性，以及秩一原子法对所有嵌入预算的改进。其中 (6.3) 给出一个明确的新净量表达式，值得作为后续算术研究的固定对象。

尚未改变的是：没有获得完成主猜想所需的无限阶算术不等式。最需要新增的内容，是对 (6.2) **同一个非零子式** 的全部有限处估计，达到 (6.4) 或更精确的净量趋零条件。只估计某段素数、只改善正区间上确界、只证明矩阵满秩，均不能单独跨过这个门槛。

本报告的全部非零性和误差推导属于辅助构造；原 `proof/MAIN.md` 和 `proof/BLOCKER.md` 的证明状态保持不变。
