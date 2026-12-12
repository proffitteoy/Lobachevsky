# 十二分角的格点行列式

2026-12-12。本地推导，尚待外部审读。目标是证明[两个格点和](README.md)的比值无理。下文固定整数 $a>0>b$，写 $T=aT_1+bT_5$。只有实处上界使用 $T=0$。本构造与 Rodrigues 族各有自己的误差和分母。

**结果。** 在同一有理矩阵上，原周期的系数满秩。无穷多个素数阶 $d$ 上行列式 $J_d$ 非零。全素数给出 $\log\operatorname{den}J_d\le(1+o(1))d^2$，逐项统一清分母只能直接给 $(2+o(1))d^2$ 的上界。若 $T=0$，可证 $\log |J_d|\le-(3/2-o(1))d\log d$。单是保证非零的素数 $d$ 就要求至少 $2d\log d$ 的衰减，现有估计达不到。文末给出可按素数检验的进一步约消条件。

## 1. 分离两轴的矩形移位有秩障碍

把 [式 (1)](README.md) 中的 $r^{-2}s^{-2}$ 换为 $(r+12i)^{-2}(s+12j)^{-2}$，系数保持不变，得到 $R_{ij}$。在模 $12$ 单位群上令 $e,u,v,w$ 依次为主特征、$\chi_{-4}$ 的限制、$\chi_{-3}$ 的限制和 $uv$，均在非单位处延拓为零。写 $\alpha=(a+b)/2,\ \beta=(a-b)/2$。由于单位都是自己的逆，原双重和的权恰为
$$
\alpha u(r)e(s)+\beta v(r)w(s).
$$
例如先在 $rs$ 的 $1,5,7,11$ 类展开 $(a,b,-b,-a)=\alpha u+\beta v$，再乘 $u(s)$ 即得。令 $D_f(i)=\sum_{r\ge1} f(r)/(r+12i)^2$，则
$$
R_{ij}=\alpha D_u(i)D_e(j)+\beta D_v(i)D_w(j).
$$
所以任意两轴各自取线性组合以后，三阶及以上子式仍恒为零。这个结论只限制两个指标分离的移位。下面将指标改为格点范数级数中的 $i+j+1$，并把同一系数列的截断放到反对角上。

## 2. 同时保持两个周期并消去低阶系数

在交换代数 $\mathcal A=\mathbb Q[\epsilon]/(\epsilon^2-1)$ 中把 $1,5$ 两个剩余类分别记为 $1,\epsilon$。取线性泛函 $\lambda(x+y\epsilon)=ax+by$。定义
$$
c(n)=\frac{r_2(n)}{4n^2}
\begin{cases}
1& n\equiv1\pmod{12},\\
\epsilon& n\equiv5\pmod{12},\\
0&\text{其余},
\end{cases}
\qquad
F(z)=\sum_{n\ge1}c(n)z^n,\qquad \lambda F(1)=T .
$$

这里 $F$ 取幂级数坐标，作用 $\lambda$ 后令 $z=e^{-t}$ 就是[三尺度公式](README.md)中的标量函数。下面 $F,G,V$ 本身的级数在闭单位圆盘上绝对收敛，未对它们的导数作此断言。

取 $d\ge5$，设
$$
K=\lfloor\log_2 d\rfloor,\quad L=K+1,\quad X=\lfloor(2d-1)/L\rfloor .
$$
下文只需充分大的 $d$，有限计算逐例检查 $X\ge\max(L,\lfloor\sqrt{2d-1}\rfloor)$ 和 $X<d$。

令 $\gamma$ 为 $c$ 的 Dirichlet 卷积逆，存在性只需 $c(1)=1$。设
$$
B_m=\gamma(m)\quad(1\le m\le K),\qquad B_L=1-\sum_{m\le K}B_m,
\quad G(z)=\sum_{m=1}^L B_m F(z^m).
$$
于是 $G(1)=F(1)$，且 $[z^j]G=\mathbf1_{j=1}$ 对 $1\le j\le K$ 成立。定义
$$
V(z)=\frac{G(z^{L^2})-2L G(z^L)+L^2G(z)}{K^2}
=\sum_{j\ge1}v_j z^j,\qquad h_j=\lambda(v_j),\quad S_X=\sum_{j=1}^{X}h_j.
\tag{8}
$$
三个系数之和为 $K^2$，故 $\lambda V(1)=T$。并且 $v_1=L^2/K^2$，$v_2=\cdots=v_K=0$。三尺度针对格点部分和的面积主项，低阶卷积消去则针对大素数。

**增长与分母。** 设 $\|x+y\epsilon\|=|x|+|y|$。$c$ 乘性且除去 $2,3$ 后，其局部级数为
$$
\sum_{k\ge0} c(p^k)t^k=\frac{1}{(1-E_p t/p^2)(1-\chi_4(p)E_p t/p^2)} .
$$
对 $p\equiv1,5\pmod{12}$ 分别取 $E_p=1,\epsilon$。对 $p\equiv7,11$，奇次系数为零，偶次系数为 $p^{-2k}$，可取 $E_p=1$。这些等式由两平方和除数公式给出。求倒数可知 $m^2\gamma(m)$ 坐标为整数，且 $\|\gamma(m)\|\le\tau(m)/m^2$，其中 $\tau$ 为约数个数。于是 $\sum_m\|B_m\|=O(1)$。记 $D_K=\operatorname{lcm}(1,\ldots,K)$，则 $D_K^2 B_m$ 全部整，包含补偿项 $B_L$。

## 3. 同一行列式的非零性与分母

令 $R_{ij}=\mathbf1_{i+j=d-1}$ 为反序矩阵（以下不再用第一节的矩形移位记号），取
$$
A_d=(h_{i+j+1})_{0\le i,j<d}+ S_X R,\qquad J_d=\det A_d .
\tag{9}
$$
以 $S_X=T-\sum_{j>X}h_j$ 展开时，$T$ 的系数矩阵为 $R$，行列式作为 $T$ 的形式多项式首项系数为 $(-1)^{d(d-1)/2}$。这项满秩来自有意加入的同一系数列截断。它不能保证实处有二次指数衰减。

### 只有一条反对角含大素数分母

固定素数 $\ell>X$，考虑 $1\le j\le2d-1$。若 $\ell\mid j$，则 $j=k\ell$，$1\le k\le K$，$\ell>k$。所有膨胀因子都与 $\ell$ 互素，因为其素因子至多为 $L$。由 $c$ 乘性逐项得到
$$
v_{k\ell}=c(\ell)v_k=
\begin{cases}
2E_\ell L^2/(K^2\ell^2)& k=1,\ \ell\equiv1\pmod4,\\
0&\text{其余}.
\end{cases}
\tag{10}
$$
若 $\ell\nmid j$，则 $h_j$ 在 $\ell$ 处整，$S_X$ 也整。故分裂素数 $\ell$ 最多在 $i+j+1=\ell$ 上产生二次分母。这条反对角有 $m_\ell=\min(\ell,2d-\ell)$ 个位置。展开行列式后
$$
v_\ell(J_d)\ge -2m_\ell\quad(X<\ell<2d,\ \ell\equiv1\bmod4).
$$
相同范围内模 $4$ 余 $3$ 的素数以及 $\ell\ge2d$ 都不产生分母。

特别地，当 $d$ 本身为模 $4$ 余 $1$ 的充分大素数并且 $d\nmid ab$ 时，
$$
d^2 A_d\equiv \frac{2L^2}{K^2}\lambda(E_d)R\pmod d,
\qquad \boxed{v_d(J_d)=-2d}.
\tag{11}
$$
这样的阶数有无穷多个，方向 $(a,b)$ 始终固定。


### 小素数须按最后一个矩阵下标清分母

置
$$
D_*=\prod_{\ell\le X\ \mathrm{prime}}\ell^{\lfloor\log_\ell(2d-1)\rfloor}.
$$
在 $\ell\le X$ 处，$(K D_K D_*)^2$ 同时清去整个矩阵的分母。三个因子分别处理三尺度归一化、所有 $B_m$ 和各原始 $c(j)$。最后一个因子必须覆盖直至 $2d-1$ 的幂。例取 $(d,a,b)=(13,1,-2)$，$K=3,\ X=6$，实际 $v_5(J_{13})=-28$。若误把 $D_*$ 写成 $\operatorname{lcm}(1,\ldots,X)$，只会给出 $-26$ 的错误下界，漏掉了下标 $25$。

因此 $J_d$ 的分母整除
$$
\mathcal D_d=(K D_K D_*)^{2d}
\prod_{\substack{X<\ell<2d,\ \ell\ \mathrm{prime}\\\ell\equiv1\pmod4}}
\ell^{2m_\ell}.
\tag{12}
$$
由素数定理及初等素数幂计数，$\log D_*=O(X+\sqrt d\log d)$，小素数贡献为 $o(d^2)$。用模 $4$ 的等差数列素数定理分部求和，
$$
\lim_{d\to\infty}\frac{\log\mathcal D_d}{d^2}
=\int_0^2\min(x,2-x)\,dx=1.
$$
若对所有大分裂素数只用每行分母至多 $\ell^2$，同一积分换为 $\int_0^2 1\,dx=2$。此处比较的是两个上界，没有断言实际最简分母的极限。

## 4. 在零关系下的实处估计

两类格点在模 $6$ 的 $36$ 个点中各占 $8$ 个。对每个格点类，用边长为 $6$ 的正方形覆盖圆盘，仅边界带贡献 $O(\sqrt y+1)$ 误差。故
$$
\sum_{n\le y}n^2 c(n)=\frac{\pi}{18}(1+\epsilon)y+O(\sqrt y),\qquad
\sum_{n>y}c(n)=\frac{\pi}{18y}(1+\epsilon)+O(y^{-3/2})\quad(y\ge1),
$$
后一式由分部求和得到。对 $y=X/(mL^j)$，$m\le L,\ j=0,1,2$，这些估计对大 $d$ 同时适用。式 (8) 中 $1/y$ 项消失，因为 $L^2-2L\cdot L+L^2=0$。由 $\sum_m\|B_m\|=O(1)$ 得
$$
|T-S_X|\ll_{a,b}
\frac{L^{3/2}}{X^{3/2}}\frac{L^2+2L^{5/2}+L^3}{K^2}
\ll_{a,b} \frac{L^4}{d^{3/2}}.
\tag{13}
$$
这一步只给出代数阶的截断误差。不能将固定尺度的径向指数衰减代入这里。

任取 $0<\rho<1/2$。由 $r_2(n)/4\le\tau(n)\ll_\rho n^\rho$，最大膨胀尺度 $L^3$ 以及膨胀权总范数有界，
$$
|h_j|\ll_{\rho,a,b} L^6 j^{-2+\rho}.
$$
若 $T=0$，由 (13) 及平方和的积分比较，第 $i$ 行的欧氏范数不超过
$C_{\rho,a,b}L^6(i+1)^{-3/2+\rho}$。Hadamard 不等式给出
$$
\log |J_d|
\le -(3/2-\rho)\log(d!)+O_{\rho,a,b}(d\log L).
$$
沿 (11) 的非零子列先令 $d\to\infty$ 再令 $\rho\downarrow0$，得
$$
\limsup\frac{\log|J_d|}{d\log d}\le-\frac32.
\tag{14}
$$

## 5. 还差哪一项估计

若反设 $T=0$，要沿 (11) 的某条无穷子列证明
$\log\operatorname{den}J_d+\log|J_d|<0$ 才能反证。式 (12) 和 (14) 相差一个增长量级。

**只做分母约消无法使现有证书获胜。** 即使忽略其余全部素数，式 (11) 也已无条件给出
$
\log\operatorname{den}J_d\ge 2d\log d .
$
将实际最简分母乘以上面逐行相乘所得的显式上界 $U_d=(C_{\rho,a,b} L^6)^d/(d!)^{3/2-\rho}$，其对数至少为 $(1/2+\rho+o(1))d\log d$。因此不能仅靠优化 (12) 来解决差距。该限制针对这个上界，不能从中倒推真实 $|J_d|$ 的渐近量级。特别地，反对角加上截断虽然使周期系数满秩，却没有证明不同行共享的 $S_X$ 会产生比逐行估计更强的抵消。

**可直接核算的下一步。** 对 (10) 的大分裂素数 $X<\ell<2d$ 且 $\ell\nmid ab$，令
$$
I_\ell=\{0\le i<d:0\le\ell-1-i<d\}.
$$
在 $A_d$ 中只把 $I_\ell$ 的行乘 $\ell^2$。模 $\ell$ 后这些行仅在 $I_\ell$ 的列中有单位反对角项。沿这些行展开，得到
$$
v_\ell(J_d)=-2m_\ell
\quad\Longleftrightarrow\quad
\det A_d[I_\ell^c,I_\ell^c]\not\equiv0\pmod\ell .
\tag{15}
$$
空子式为 $1$。右边是原矩阵的整局部块，不需要计算 $J_d$ 的大分子。更一般地，该补块模 $\ell$ 的余秩至少给出同样多层赋值增益，原因是缩放后矩阵模 $\ell$ 的秩等于 $m_\ell$ 加补块的秩，随后用整局部 Smith 形。例如 $d<\ell\le 3d/2$ 时，令 $s=\ell-d$，补块是左上角 $s$ 阶块，没有 $S_X$。若 $2s-1\le K$，该块恰好只有左上角非零，得到 $s-1$ 层的下界。这一窄带对二次主项影响有限。

**再看平方层。** 设 $C=A_d[I_\ell^c,I_\ell^c]$，$r$ 为其模 $\ell$ 余秩。用整局部行列变换把 $C$ 写成 $\operatorname{diag}(I,\ell B)$，其中 $B$ 为 $r$ 阶，令 $r_2'$ 为 $B\bmod\ell$ 的余秩。这里的 $r_2'$ 只计算 Smith 指数至少为 $2$ 的项，与两平方表示数无关。则
$$
v_\ell(J_d)+2m_\ell\ \ge\ r+r_2'.
\tag{16}
$$
若 $r_2'=0$ 就恰为 $r$。事实上，排列 $I_\ell$ 到前面后，矩阵左上块为 $\ell^{-2}U$，其中 $U$ 在局部环上可逆。故行列式除去这个块后的 Schur 补是 $C-\ell^2 V$，其中 $V$ 整。它与 $C$ 模 $\ell^2$ 相同，Smith 指数截断到 $2$ 后不变（分别取模 $\ell,\ell^2$ 的余核长度即可）。这就证明了 (16)。若补块在有理数域已经亏秩 $s$，则 $r_2'\ge s$。这还解释了为什么仅看模素数的余秩会低估某些样本的收益。

### 一个从两层提高到四层的消去

设 $d\equiv1\pmod4$，$X<\ell<2d$ 是模 $4$ 余 $1$ 的素数，$\ell\nmid ab$。进一步要求
$$
s=\ell-d=K-1,\qquad 2\le s\le d/2,\qquad L\nmid(\ell+3).
$$
则
$$
\boxed{v_\ell(J_d)+2m_\ell\ge4.}
\tag{17}
$$
这里若只要求 $d$ 为整数，满足条件的阶数有无穷多个。取 $K\equiv5\pmod{12}$ 趋于无穷，按固定模数素数定理在 $[2^K+K,2^{K+1})$ 取模 $4$ 余 $1$ 的素数 $\ell$，再令 $d=\ell-(K-1)$。此时 $\lfloor\log_2 d\rfloor=K$，且 $3\mid L$ 而 $3\nmid(\ell+3)$。这个选法不能保证 $d$ 也为素数，所以没有证明它与式 (11) 的非零子列有无穷交。若 $J_d=0$，局部下界按 $v_\ell(0)=+\infty$ 理解。

此时 $C$ 是左上角 $s$ 阶块，按从零开始的编号，第 $1$ 行和第 $1$ 列全零，因为所用下标从 $2$ 到 $s+1=K$。将 $I_\ell$ 排到前面，记对应的左上块为 $B$，令 $R_*$ 为该块上的反序矩阵。由式 (10)，某个单位 $u$ 满足 $B=\ell^{-2}uR_*+B_0$，其中 $B_0$ 在 $\ell$ 处整。故
$$
B^{-1}\equiv\ell^2 u^{-1}R_*\pmod{\ell^4}.
$$
令 $y=(A_{1j})_{s\le j<d}$（视为列向量）。Schur 补第 $(1,1)$ 项模 $\ell^4$ 等于 $-\ell^2u^{-1}y^\mathsf T R_*y$。我们证明这个二次型恰为零。

因为 $4\mid s$，故 $L=s+2$ 为偶数。式 (8) 给出的非零 $h_n$ 必有 $n\equiv1\bmod4$ 或 $L\mid n$。前者来自 $\gamma(m)c(j)$ 中的 $mj$，因为二者的非零下标都在模 $4$ 余 $1$ 的类中。其余各项均含膨胀因子 $L$。向量 $y$ 使用下标 $n=j+2$，附加的 $S_X$ 只在 $n=d\equiv1\bmod4$ 出现。反序配对对应 $j+j'=\ell-1$，故 $n+n'=\ell+3\equiv0\bmod4$。两个奇下标之和模 $4$ 余 $2$，一奇一偶也不行。若同为偶数，和就被 $L$ 整除，同样矛盾。

所以 Schur 补第 $(1,1)$ 项被 $\ell^4$ 整除，同一行和列的其余项至少含 $\ell^2$。行列式展开中的每项都至少含四次 $\ell$，得证。

在两个测试方向的 $(d,\ell)=(37,41)$ 上都有 $K=5,L=6$，且 $6\nmid44$。式 (16) 只保证两层，式 (17) 保证四层。精算均给出 $m_{41}=33$ 和 $v_{41}(J_{37})=-62$，正好节省四层。

**如何判断后续改法。** 对任意固定 $0<\delta<1$，若有一项新实处证明能给 $\exp(-C d\log d)$ 量级的上界，那么要用它获胜，在 $[\delta d,(2-\delta)d]$ 内补块可逆的分裂素数只能有 $O_{C,\delta}(1)$ 个。因为其中每个至少要付 $2\delta d\log(\delta d)$。而 $d$ 本身的补块恒可逆。所以下一步应先检验能否改变非零性的来源或在同一带符号行列式上取得二次阶的解析收益。仅使少量补块奇异不够。

[复算脚本](verify.py)用整数 Bareiss 消元求实际行列式，独立在模 $\ell$ 下求补块余秩，再与实际分母比较。[原始结果](results.json)中 `tight_primes` 表示实际分母用足了对应上界的素数，`drops_p_nullity_gain` 逐项给出素数、余秩与实际赋值增益 $v_\ell(J_d)+2m_\ell$。`second_layer_nullity` 记录式 (16) 中的第二层余秩。样本方向只用于检验算术恒等式，未假设其对应周期为零。

**用到的标准结果。** 素数分布用固定模数的算术级数素数定理 $\sum_{p\le y,\ p\equiv1(4)}\log p\sim y/2$，两平方和公式亦可从 $\mathbb Z[i]$ 的唯一分解直接得到。分裂素数指数 $j$ 给 $j+1$ 种共轭分配，惰性素数仅允许偶指数，$2$ 的幂给唯一分配，最后乘四个单位。$\tau(n)\ll_\rho n^\rho$ 可对充分大素数使用 $j+1\le 2^j\le p^{\rho j}$，有限小素数吸收到常数。以上结果均针对本页定义的矩阵。
