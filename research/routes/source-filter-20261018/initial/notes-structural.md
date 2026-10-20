# 第八线的结构核查：全阶代数观测、位移系数与一个有限传递接口

基线：`proffitteoy/Lobachevsky`，提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。本文为本次独立推导与交叉核查的工作稿。一般 Milnor–Lobachevsky 猜想尚未证明。

本文不把 regulator 的全向量单射用于其一个实坐标。第 1—4 节是可无条件证明的结论；第 5 节给出准确但尚未得到 source 实现的条件性接口。它们不能替代新加法辅助数的全共轭估计。

## 1. 一般分母的每个偶阶径向观测均忠实

固定任意 $N\ge3$，$I_N=\{a:0<a<N/2,\ (a,N)=1\}$，$r=\varphi(N)/2$，$\theta_a=\pi a/N$，$\zeta=e^{2\pi i/N}$。设 $q\in\mathbb Q^{I_N}$，并令

$$
V_q(u)=\sum_aq_aD(e^{-u+2i\theta_a}).
$$

这是 $u=0$ 附近的实解析偶函数，且 $V_q(0)=2\Xi_N(q)$。项目已有的二阶观测可以扩展到每个偶阶：

$$
\boxed{
V_q^{(2j)}(0)=\frac{(-1)^j(2j-1)}{2^{2j-1}}
\sum_aq_a\cot^{(2j-2)}\theta_a\ne0
\qquad(j\ge1, q\ne0).
}
\tag{1.1}
$$

这里 $\cot^{(h)}$ 的导数变量是角度本身。

### 1.1 导数公式

在 $u=0$ 附近选择原来的二重对数分支，定义

$$
F_q(u)=\frac1{2i}\sum_aq_a
\bigl(\operatorname{Li}_2(\zeta^ae^{-u})-
\operatorname{Li}_2(\zeta^{-a}e^{-u})\bigr).
$$

对实 $u$，Bloch–Wigner 定义直接给出 $V_q(u)=F_q(u)-uF_q'(u)$，因而 $V_q^{(k)}(0)=(1-k)F_q^{(k)}(0)$。由 $\operatorname{Li}_0(z)=z/(1-z)$，以及角度求导与径向求导间的因子 $i$，

$$
F_q^{(2j)}(0)=\frac{(-1)^{j-1}}{2^{2j-1}}
\sum_aq_a\cot^{(2j-2)}\theta_a.
$$

这证明 (1.1) 的公式部分。偶性也可由 $D(1/\overline z)=D(z)$ 得到。

### 1.2 全阶非零性的独立证明

令 $k=2j-1$。定义代数数

$$
A_{k,a}=i\cot^{(k-1)}(\pi a/N)\in F_N=\mathbb Q(\zeta).
$$

例如 $A_{1,a}=(1+\zeta^a)/(1-\zeta^a)$。一般情形对这个有理函数施加 $(2iZ\,d/dZ)^{k-1}$；因为 $k-1$ 为偶数，其前置常数属于 $\mathbb Q$，所以 $A_{k,a}\in F_N$，并且真实 Galois 作用满足 $\sigma_b(A_{k,a})=A_{k,ab}$。

若 $k\ge3$，绝对收敛的部分分式给出

$$
\cot^{(k-1)}(\pi a/N)
=(k-1)!\left(\frac N\pi\right)^k
\sum_{h\in\mathbb Z}(a+hN)^{-k}.
$$

对模 $N$ 的任意奇特征 $\chi$ 求和，得到包括非本原特征在内的精确恒等式

$$
\boxed{
\sum_{a\in(\mathbb Z/N\mathbb Z)^*}
\chi(a)\cot^{(k-1)}(\pi a/N)
=2(k-1)!\left(\frac N\pi\right)^kL(k,\chi)\ne0.
}
\tag{1.2}
$$

非零性来自 $k>1$ 时绝对收敛的 Euler 乘积。当 $k=1$ 时以对称部分分式求和得到相同公式，使用非平凡特征的 $L(1,\chi)\ne0$。

于是奇函数空间上的乘法卷积矩阵可逆。如果 $\sum_aq_a\cot^{(k-1)}\theta_a=0$，先乘 $i$，再对已属于 $F_N$ 的等式取所有 $\sigma_b$，上述矩阵强制 $q=0$。这是 Okada 余切导数定理在当前奇阶索引下的证明。Galois 操作完全没有作用于原体积关系。

原始定理来源为 Tadashige Okada, *On an extension of a theorem of S. Chowla*, Acta Arith. 38 (1981), 341–345，DOI `10.4064/aa-38-4-341-345`。完整明确的现代陈述见 Gun–Kandhil–Philippon, [Theorem 19](https://arxiv.org/pdf/2212.00366)，PDF 第 6 页。

### 1.3 可选的显式代数下界

若 $q\in\mathbb Z^{I_N}\setminus\{0\}$，$Q=\sum|q_a|$，则对奇数 $k\ge1$，令

$$
B_1=N/\pi,
\qquad
B_k=2(k-1)!\zeta(k)(N/\pi)^k\quad(k\ge3).
$$

有

$$
\left|\sum_aq_a\cot^{(k-1)}\theta_a\right|
\ge N^{-kr}(B_kQ)^{-(r-1)}.
\tag{1.3}
$$

证明如下：$(1-\zeta^a)^{-1}N$ 是代数整数；对上面的有理函数连续求导说明
$\eta=N^ki\sum_aq_a\cot^{(k-1)}\theta_a\in\mathcal O_{F_N}\setminus\{0\}$。
各共轭绝对值至多 $N^kB_kQ$。$\eta$ 属于复共轭负空间，因此绝对范数是 $r$ 个绝对值的平方之积。$|N\eta|\ge1$ 给出 (1.3)。取复杂共轭对之后的指数是 $r-1$，无需粗化到 $2r-1$。

这类代数下界只用于局部导数和非零证书。它不下界 $V_q(0)$。

## 2. 位移采样的全部首项系数：独立核对

沿用 `research/routes/volume-transforms-20261013/REPORT_ZH.md` 的 $\alpha_p(t)$、$e_a=aq_a$、$S=\sum e_a$、$A=\sum|e_a|$。对固定阶数，位移 Euler–Maclaurin 展开为

$$
\log\alpha_p(t)
=-\frac{2Np}{\pi}\Xi
+\sum_{\ell=1}^{m}c_\ell B_{2\ell}(t)p^{1-2\ell}
+O_{N,q,m}(p^{-2m-1}),
\tag{2.1}
$$

其中对所有 $\ell\ge1$，

$$
\boxed{
c_\ell=\frac{(\pi/N)^{2\ell-1}}{\ell(2\ell-1)!}
\sum_a a^{2\ell}q_a\cot^{(2\ell-2)}\theta_a\ne0.
}
\tag{2.2}
$$

系数来源是端点导数项
$2B_{2\ell}(t)\theta_a^{2\ell-1}\cot^{(2\ell-2)}\theta_a/(2\ell)!$，再乘 $e_a$。恒等式 $2/(2\ell)!=1/[\ell(2\ell-1)!]$ 给出准确常数。

两个已有阶数与 (2.2) 相容：在 $t=1/2$ 时，$c_1B_2(1/2)=-\pi C_2/(12N)$；$c_2B_4(1/2)=7\pi^3C_4/(1440N^3)$。非零性对有理系数 $a^{2\ell}q_a$ 使用第 1 节即可，不需要假定 $\Xi=0$。

如果 $q^{[\ell]}_a=a^{2\ell}q_a$，则同一系数也是加权径向观测：

$$
c_\ell=
\frac{(-1)^\ell2^{2\ell-1}(\pi/N)^{2\ell-1}}
{\ell(2\ell-1)!(2\ell-1)}
V_{q^{[\ell]}}^{(2\ell)}(0).
\tag{2.3}
$$

这里每个阶数的权方向随 $\ell$ 改变，原始假定关系仍是固定的 $q$。

若 $n$ 点权 $w_r$ 消去前 $n-1$ 个 Bernoulli 项，则

$$
\sum_rw_rB_{2n}(t_r)=E_n<0.
\tag{2.4}
$$

因为 $B_{2n}(t)$ 关于 $t-1/2$ 是首项系数一的偶多项式，低次偶矩已经全部精确，而其积分为零。因此固定 $n$ 后
$\log\Gamma_{n-1,p}\sim c_nE_np^{1-2n}$，在原关系 $\Xi=0$ 下得到非零首项。此固定阶渐近与第 3 节的统一界应当分开使用。

## 3. 系数的精确实表达及关于阶数的定量信息

对 $n\ge2$，令 $k=2n-1$、$\lambda_a=N/a>2$、$\rho_a=(\lambda_a-1)^{-1}=a/(N-a)$，并定义

$$
U_a(k)=\sum_{j\ge1}
\bigl((j\lambda_a-1)^{-k}-(j\lambda_a+1)^{-k}\bigr)>0.
$$

将 (1.2) 之前的部分分式代入 (2.2)，可直接消掉全部阶乘及 $\pi$ 次幂，得到

$$
\boxed{c_n=\frac{S-\sum_ae_aU_a(2n-1)}{n(2n-1)}.}
\tag{3.1}
$$

对奇数 $k\ge3$，设 $\delta_a=(\lambda_a-1)/(\lambda_a+1)<1$，则

$$
(1-\delta_a^3)\rho_a^k
\le U_a(k)\le\frac32\rho_a^k.
\tag{3.2}
$$

下界只保留 $j=1$；上界先删除负项，再用递减函数的积分检验：

$$
\sum_{j\ge1}(j\lambda_a-1)^{-k}
\le\rho_a^k\left(1+\frac{\lambda_a-1}{\lambda_a(k-1)}\right)
\le\frac32\rho_a^k.
$$

### 3.1 $S\ne0$ 时

置 $\rho_*=\max_{q_a\ne0}\rho_a$。一旦 $(3A/2)\rho_*^{2n-1}\le|S|/2$，就有

$$
\operatorname{sgn}c_n=\operatorname{sgn}S,
\qquad
|c_n|\ge\frac{|S|}{2n(2n-1)}.
\tag{3.3}
$$

并且 $c_n\sim S/[n(2n-1)]$。这比对导数使用通用范数高度所得的下界强得多。

### 3.2 $S=0$ 时

取最大活跃下标 $a_*$，记 $e_*=a_*q_{a_*}$，$\rho_*=\rho_{a_*}$，$d_*=1-\delta_{a_*}^3>0$。选择阶数使

$$
\frac32\sum_{a<a_*}|e_a|
\left(\frac{\rho_a}{\rho_*}\right)^{2n-1}
\le\frac{|e_*|d_*}{2}.
\tag{3.4}
$$

则

$$
\operatorname{sgn}c_n=-\operatorname{sgn}e_*,
\qquad
|c_n|\ge
\frac{|e_*|d_*\rho_*^{2n-1}}{2n(2n-1)}.
\tag{3.5}
$$

更精确地，$c_n\sim-e_*\rho_*^{2n-1}/[n(2n-1)]$。这个渐近由最近的负极点 $j=1$ 支配，其余分母严格更大。全部阈值只含固定 $N,q$ 的有理数比较，因此可有效计算。

## 4. 对增长阶仍有效的中点误差与加法辅助数核查

### 4.1 实际 $h_n$ 与 $c_n$ 的统一比较

原报告以 $u=t-1/2$ 写
$\log\alpha_p(t)=H_0+\sum_{\ell\ge1}h_\ell u^{2\ell}$，并有精确零点和

$$
h_n=\frac{S T_0(n,p)-\sum_ae_aT_a(n,p)}n,
$$

$$
T_0(n,p)=\sum_{j\ge1}\sum_{r=0}^{2p-1}
((2j-1)p+1/2+r)^{-2n},
$$

$$
T_a(n,p)=\sum_{j\ge1}\sum_{r=0}^{2p-1}
(j\lambda_ap-p+1/2+r)^{-2n}.
$$

对每个 $n\ge1,p\ge1$，有

$$
\boxed{
\left|p^{2n-1}h_n-c_n\right|
\le\frac{|S|+(3/2)A\rho_*^{2n+1}}{4p^2}.
}
\tag{4.1}
$$

证明不使用固定阶渐近。对 $f(y)=y^{-2n}$，步长 $1/p$ 的中点求积在任意区间 $[a,b]$ 上满足

$$
0\le\int_a^bf(y)\,dy-\frac1p\sum f(y_{\rm mid})
\le\frac1{8p^2}\int_a^bf''(y)\,dy.
$$

这是中点 Peano 核的直接上界。$T_0$ 对应区间 $[1,\infty)$，误差至多 $n/(4p^2)$；$T_a$ 对应不相交区间 $[j\lambda_a-1,j\lambda_a+1]$ 的并，误差至多
$nU_a(2n+1)/(4p^2)$。积分项恰为 (3.1)，再用 (3.2) 得 (4.1)。

结合第 3 节的下界，当 $n$ 超过明确阈值后，只需 $p\ge C_{N,q}n$ 即可保证

$$
|h_n|\ge\tfrac12|c_n|p^{1-2n}.
\tag{4.2}
$$

例如 $S\ne0$ 时，充分条件是
$p^2\ge n(2n-1)(|S|+3A/2)/|S|$；$S=0$ 时，可以取
$p^2\ge3A\rho_*^2n(2n-1)/(2|e_*|d_*)$。

若另有 $n\ge L_0(N,q)$，使原报告的所有 $h_\ell E_\ell$（$\ell\ge n$）严格同号，则在 $\Xi=0$ 下

$$
|\log\Gamma_{n-1,p}|\ge |h_nE_n|
\ge\tfrac12|c_nE_n|p^{1-2n}.
\tag{4.3}
$$

这里仅对首项使用 (4.1)，其余无限尾项的符号使用报告已有的统一定理，因此不存在把 $p\gg\ell$ 偷用于全部 $\ell\ge n$ 的问题。

### 4.2 节点近一与截断对数

原报告的 $|h_\ell|\le4Ap^{1-2\ell}/\ell$ 和平均恒等式给出：若 $\Xi=0$，则对全部节点，

$$
|\log\alpha_p(t)|\le\frac{4A}{3p}.
$$

当 $p\ge4A$ 时，利用 $e^x-1\le x/(1-x)$（$0\le x<1$），

$$
|\alpha_p(t)-1|
\le\frac{4A}{3p-4A}\le\frac{2A}{p}\le\frac12.
\tag{4.4}
$$

令 $\mathcal L_k=\operatorname{lcm}(1,\ldots,k)$，

$$
T_k(X)=\sum_{j=1}^k\frac{(-1)^{j+1}}j(X-1)^j,
\qquad
B_{n,p,k}=\mathcal L_k\sum_rw_rT_k(\alpha_p(t_r)).
$$

这是另一代理提出的实际加法辅助数，本稿独立核查其解析部分。对 $R_n=\sum|w_r|$，

$$
\left|\frac{B_{n,p,k}}{\mathcal L_k}-\log\Gamma_{n-1,p}\right|
\le\frac{2R_n(2A)^{k+1}}{(k+1)p^{k+1}}.
\tag{4.5}
$$

若节点本身是代数整数，则 $B_{n,p,k}$ 也是代数整数。偶 $N$、$n=2^s$、$S\le0$ 及合法素数子列上，逐节点有限处赋值确实给这个整性：节点的二进赋值括号
$2^{v_2(r)-s}[(\mathbf1_{u\mid r}+\mathbf1_{u\mid(2n-r)})/2^e-1]$ 总是非正，乘 $S\le0$ 后非负；奇素数赋值为零。

对于固定 $n,k$，$k\ge2n-1$ 足以得到

$$
B_{n,p,k}\sim\mathcal L_kc_nE_np^{1-2n}\ne0.
\tag{4.6}
$$

若阶数增长，则用 (4.3)—(4.5) 取代固定阶渐近。一个明确的充分条件是 $k\ge2n-1$，满足 (4.2)、$p\ge4A$，且

$$
p^{k+2-2n}\ge
\frac{8R_n(2A)^{k+1}}{(k+1)|c_nE_n|}.
\tag{4.7}
$$

此时 $|B_{n,p,k}|\ge\mathcal L_k|c_nE_n|p^{1-2n}/4>0$。这给出允许阶数增长的实际非零证书。另一代理在 `notes-volume.md` 中用原 $h_n$ 的更简单直接下界给出同类定理，故 (4.1) 是可用的优化输入，不是新辅助数成立的前置假设。

**尚未得到的结论：** 在其他嵌入处，$T_k(\sigma\alpha)$ 的大小可能按 $|\sigma\alpha|^k$ 增长。$\log\alpha$ 的好行为不能自动传递给整个 Taylor 多项式。仍需对这个相同的 $B_{n,p,k}$ 控制全部嵌入，并使其非零整数范数小于一。

## 5. 最小关系与有限传递：可执行的准确接口

原报告已证明：原有理关系核若在全 Galois 群下稳定，则主猜想成立；这个稳定性本身与主猜想等价。对最小支持关系直接取 Galois 共轭并不合法。

这里给一个更具体、也更明显暴露所缺结构的有限接口。令

$$
\Theta:\mathbb Q^{I_N}\longrightarrow F_N^-,
\qquad\Theta(q)=\sum_aq_ai\cot\theta_a.
$$

第 1 节说明这是 $\mathbb Q$ 线性同构。令 $K_N=\mathbb Q(\zeta+\zeta^{-1})$，$u=\zeta+\zeta^{-1}$，定义完全代数且可计算的有理矩阵

$$
T_N=\Theta^{-1}\circ (\alpha\mapsto u\alpha)\circ\Theta.
\tag{5.1}
$$

对每个非零 $q$，

$$
q,T_Nq,\ldots,T_N^{r-1}q
\quad\hbox{是 }\mathbb Q^{I_N}\hbox{ 的一组基}.
\tag{5.2}
$$

因为 $F_N^-$ 是 $K_N$ 上的一维空间，$\Theta(q)\ne0$，且 $1,u,\ldots,u^{r-1}$ 是 $K_N$ 的有理基。

因此若某个真正的 source 或算术定理能证明

$$
\Xi_N(q)=0\Longrightarrow\Xi_N(T_Nq)=0
\qquad(q\in\mathbb Q^{I_N}),
\tag{5.3}
$$

迭代至 $r-1$ 次便会使非零泛函 $\Xi_N$ 消灭一组基，立即矛盾。具体地，最小关系不需要传播到无限多个方向，但确实需要一个具有原周期保零意义的操作。这个操作尚未构造出来，(5.3) 也与主猜想等价。

有必要指出为什么普通全阶导数不能免费提供 (5.3)。每个 $q\mapsto\sum q_ai\cot^{(2j-2)}\theta_a$ 都 Galois 等变；相对于 $\Theta$ 的前后复合属于奇群代数作用。$T_N$ 一般不与 Galois 作用交换：在 $F_N^-$ 中，其交换子为

$$
[m_u,\sigma_b]=(u-\sigma_bu)\sigma_b.
$$

只要 $\sigma_b$ 在 $K_N$ 上非平凡，该交换子非零，故 $T_N$ 不会由这些等变微分转换单独产生。

例如 $N=5$，按 $I_5=(1,2)$ 排列有

$$
T_5=\frac12\begin{pmatrix}1&1\\1&-3\end{pmatrix},
\qquad T_5^2+T_5-I=0.
$$

其 Galois 生成元矩阵为 $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$，二者不交换。这里没有通过数值猜测任何周期关系。

## 6. 已核对的一手文献及不能外推的部分

- [Calegari–Dimitrov–Tang, arXiv:2408.15403](https://arxiv.org/abs/2408.15403)：证明 $1,\zeta(2),L(2,\chi_{-3})$ 的有理线性无关性。不能把这个结果改成所有奇 Dirichlet 特征的偶整数值无关性。
- [Calegari–Dimitrov–Tang, ICM 2026 稿](https://www.math.uchicago.edu/~fcale/papers/ICM.pdf)，§5.1、Theorem 5.1：有效无理性指数为 24781；同方法覆盖相关非平凡有理线性组合。§5.2 明确解释实 Catalan 周期与其 2-adic 对应物的区别，原点多出的 $\pi^2$ 周期不能删除。
- [Lai–Li, arXiv:2505.12687v2](https://arxiv.org/html/2505.12687v2)，2026-04-09：相反 parity 的 Hurwitz 值的有理秩具有 $(c-o(1))\log q$ 下界。将 Hurwitz 值变为 Lobachevsky 值的有限正弦 Fourier 变换含代数系数，一般不保持有理维数；本稿没有声称该下界已经成为原猜想的下界。
- [Gun–Kandhil–Philippon, arXiv:2212.00366](https://arxiv.org/pdf/2212.00366)，Theorem 19：用于全偶阶代数观测。这里使用的是 cot 导数的已知无关性，其 parity 与原二重对数特殊值不同。

本稿完成了新加法辅助数的首项常数独立核查、所有阶数的代数非零机制，以及可用于增长阶的统一比较。完整证明仍然要求新辅助数的全共轭净收缩，或者一个真正实现 (5.3) 的 source 算术传递定理。
