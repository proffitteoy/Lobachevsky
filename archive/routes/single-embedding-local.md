# 在指定实嵌入检验 Lobachevsky 值的有理关系

2026-12-14 · 本地推导，待独立审读。本文不使用 OpenAI 的固定直线判据、实现兼容性引理或任何周期独立性猜想。结果限制了可能关系的支撑和系数，尚未证明[一般分母猜想 B](../../docs/problem.md)。

取 $N\ge3$，$I_N=\{a\in\mathbb Z:0<a<N/2,\ (a,N)=1\}$。将非零有理方向清分母并除以公因数，得到整数向量 $q$。以下始终计算同一个实数

$$
f(x)=2\Lambda(x/2)=-\int_0^x\log(2\sin(t/2))\,dt,\qquad
T_N(q)=\sum_{a\in I_N}q_a f(2\pi a/N).
$$

记 $S=\operatorname{supp}q$，$A=\min S$，$W=\max S-A$，$d=|S|$，$Q=\sum |q_a|$。$f(0)=f(\pi)=0$，$f''(x)=-\tfrac12\cot(x/2)<0$ 于 $(0,\pi)$，故 $f$ 在该区间为正。$d=1$ 时已经足够。以下 $d\ge2$，因而 $Q\ge d$，$W\ge1$。对数均为自然对数。

<a id="result"></a>

## 1. 随分母移动的短区间

令 $r$ 为整系数多项式 $\sum_{a\in S}q_a z^{a-A}$ 在 $z=1$ 的零点重数，允许 $r=0$。令

$$
L=8QW\binom Wr,\qquad H=L+W .
$$

**命题 1。** 若 $T_N(q)=0$，则下列三项至少有一项成立，且必有 $N\le(12H)^{QH}$。

$$
 A\le L,\qquad
 \big|A-N/6\big|\le L\ \text{且}\ r=1,\qquad
 N/2-A\le H. \tag{1}
$$

前两个位置分别来自 $f'$ 的对数奇点和零点。第三个位置处 $f$ 及其偶数阶导数趋于零。下面先证明定位，再分别处理这三个位置。常数只求显式。

**几个直接推论。**

- 固定系数模式，允许整段指标随 $N$ 平移。只有有限多个分母可能产生关系，且有显式上界。分母和位置可以同时变化。
- 固定 $\alpha,c\ge0$ 且 $2\alpha+c\log 2<1$。充分大的 $N$ 上，任意位置、$W\le c\log\log N$ 且 $Q\le(\log N)^\alpha$ 的非零方向都满足 $T_N(q)\ne0$。因为 $H\le9QW2^W$，从而 $QH\log(12H)=o(\log N)$。
- 固定 $d$ 时可以用 $H\le9QW^d$。于是 $W\le(\log N)^\beta$、$Q\le(\log N)^\alpha$、$2\alpha+d\beta<1$ 也足够。若 $A/N$ 与 $0,1/6,1/2$ 的距离均至少为固定 $\varepsilon>0$，只要 $9QW^d<\varepsilon N$，单用 (1) 就能排除关系。

这里 $r\le d-1$，因为 $r$ 是第一个使 $C_r=\sum_a q_a\binom{a-A}{r}$ 非零的下标，而次数 $0,\ldots,d-1$ 的二项式多项式在 $d$ 个不同点的取值矩阵可逆。

<a id="localization"></a>

## 2. 有限差分给出定位

写 $\delta=2\pi/N$，$x=\delta A$，$y=x+W\delta<\pi$。对 $k\ge2$ 记 $h_k(t)=(-1)^{k-1}f^{(k)}(t)$。在 $0<t<\pi$ 有

$$
 h_k(t)>0,\qquad h_k'(t)=-h_{k+1}(t),\qquad
 \frac{h_{k+1}(t)}{h_k(t)}
 \le 4(k-1)\left(\frac1t+\frac1{\pi-t}\right). \tag{2}
$$

为核对常数，从余切的配对展开出发，

$$
\frac12\cot(t/2)=\frac1t-\sum_{n\ge1}\frac{2t}{(2\pi n)^2-t^2}.
$$

此式可将 $\cot(z/2)/(2(z^2-t^2))$ 沿实部和虚部绝对值各不超过 $(2m+1)\pi$ 的正方形边界积分得到。边界上余切一致有界，积分趋零，合并 $\pm t$ 和 $2\pi n$ 的留数即得。逐阶求导后，$h_k/(k-2)!$ 为

$$
 \sum_{m\ge0}\left((t+2\pi m)^{1-k}
       +(-1)^{k-1}(2\pi(m+1)-t)^{1-k}\right).
$$

各对均为正。首对给出 $h_k(t)\ge (k-2)!\,t^{1-k}(\pi-t)/\pi$。对 $h_{k+1}$ 用绝对值，两列分母均至少为 $(2m+1)t$，故 $h_{k+1}(t)\le4(k-1)!\,t^{-k}$，得到 (2)。

**$r=0$。** 由凹性，在 $0\le s\le y-x$ 上有

$$
 -\frac{s}{\pi-x}\le\frac{f(x+s)-f(x)}{f(x)}\le\frac{s}{x}.
$$

若 $T_N=0$，则 $1\le |C_0|\le QW\max(1/A,1/(N/2-A))$，给出 (1)。

**$r=1$。** 常数项相消，$|C_1|\ge1$。二阶余项及 $h_2(x)\le1/x$ 给出

$$
 |f'(x)|\le \tfrac12 QW^2\delta h_2(x)\le QW^2/(2A).
$$

若 $A>QW^2$，则 $|f'(x)|<1/2$，故 $x>1/2$ 且 $x<2\pi/3$。在 $x$ 与 $\pi/3$ 之间有 $h_2\ge1/(2\sqrt3)>1/4$。因 $f'(\pi/3)=0$，得 $|A-N/6|\le 2QW^2/x<4QW^2$。

**$r\ge2$。** 记 $\Delta g(t)=g(t+\delta)-g(t)$。反复望远镜求和，得到

$$
 f(x+j\delta)=\sum_{k<r}\binom jk\Delta^k f(x)
 +\sum_{u=0}^{j-r}\binom{j-1-u}{r-1}\Delta^r f(x+u\delta).
$$

空和为零。最后一项把 $\Delta^r f(x+u\delta)$ 改为 $\Delta^r f(x)$ 后，主项为 $\binom jr\Delta^r f(x)$。误差至多为 $\binom j{r+1}$ 乘沿网格所需的 $|\Delta^{r+1} f|$ 最大值，因为 $\sum_u u\binom{j-1-u}{r-1}=\binom j{r+1}$。

$\Delta^r f(t)$ 等于 $f^{(r)}(t+s_1+\cdots+s_r)$ 在 $[0,\delta]^r$ 上的积分。由 (2)，其符号固定，绝对值随 $t$ 递减。对每个用到的 $t$，再积分一次得到

$$
 |\Delta^{r+1}f(t)|\le
 4(r-1)\delta\left(\frac1x+\frac1{\pi-y}\right)|\Delta^r f(x)|.
$$

因此若 $T_N=0$，消去非零的 $|\Delta^r f(x)|$ 得

$$
 1\le |C_r|\le 4(r-1)Q\binom W{r+1}
          \left(\frac1A+\frac1{N/2-A-W}\right). \tag{3}
$$

若 $r=W$，没有误差项，立即矛盾。其余情形用 $(r-1)\binom W{r+1}\le W\binom Wr$ 即得 (1)。证明中用到的整数下界是 $|C_r|\ge1$，没有对周期施加自同构。

<a id="ends"></a>

## 3. 三个位置的非零估计

对 $k\ge1$ 定义

$$
 c_k=\frac{\zeta(2k)}{k(2k+1)},\qquad
 e_k=(1-4^{-k})c_k=\frac{\sum_{m\ge1,\ m\ {\rm odd}}m^{-2k}}{k(2k+1)}.
$$

两列均严格正且递减，$c_1<1$。将 §2 的余切展开积分两次，并用 $\sin t=2\sin(t/2)\cos(t/2)$，可得

$$
 \frac{f(t)}t=1-\log t+\sum_{k\ge1}c_k(t/(2\pi))^{2k},\qquad
 \frac{f(\pi-t)}t=\log2-\sum_{k\ge1} e_k(t/\pi)^{2k},\quad 0<t<\pi. \tag{4}
$$

第二式也可从 $f(\pi-t)=\int_0^t\log(2\cos(s/2))\,ds$ 直接核对。令 $t\uparrow\pi$，有 $\sum_{k\ge1}e_k=\log2$。

**靠近 $0$。** 设 $A\le L$，则 $a\le H$。令 $M_k=\sum q_a a^{2k+1}$，$R=\prod a^{a q_a}\in\mathbb Q_{>0}$。由 (4)，

$$
 \frac{T_N}{\delta}=(1+\log(N/(2\pi)))M_0-\log R
                      +\sum_{k\ge1}c_kM_k/N^{2k}. \tag{5}
$$

若 $N>(12H)^{QH}$，尾和绝对值至多 $QH^3/(N^2-H^2)< H^{-QH}$。这里 $H\ge17$，$2\le Q\le H$。当 $M_0\ne0$ 时，$1+\log(N/(2\pi))>\log N-1>QH\log H+1$，而 $|\log R|\le QH\log H$。当 $M_0=0$ 且 $R\ne1$ 时，$R$ 的分子、分母均至多为 $H^{QH}$，故 $|\log R|\ge H^{-QH}$。两种情形都不能为零。

若 $M_0=0$ 且 $R=1$，取第一个 $M_\ell\ne0$。以 $a^2$ 为节点的 Vandermonde 矩阵给出 $\ell\le d-1$。尾项相对首个非零项的绝对值上界为

$$
 \frac{QH^{2\ell+3}}{|M_\ell|(N^2-H^2)}<1.
$$

这里使用 $c_k$ 递减及 $|M_\ell|\ge1$。

**靠近 $N/2$。** 写 $b_a=N-2a$，$B=\max b_a$，$U_k=\sum q_a b_a^{2k+1}$。设 $\ell$ 为首个使 $U_\ell\ne0$ 的下标，同样有 $\ell\le d-1$。由

$$
 \frac N\pi T_N=(\log 2)U_0-\sum_{k\ge1} e_k U_k/N^{2k}
$$

及 $\log 2>e_1>e_2>\cdots$，可得对**任意** $N$ 的充分条件

$$
 N^2>B^2+\frac{QB^{2\ell+3}}{|U_\ell|}
 \quad\Longrightarrow\quad T_N\ne0. \tag{6}
$$

事实上，除去首项后按几何级数估计，与 (5) 的最后一种情形相同。若 (1) 的第三项成立，则 $B\le2H$，所以 $N>(12H)^{QH}$ 足以保证 (6)。

**靠近 $N/6$。** 只需处理 (1) 的第二项，已知 $\sum q_a=0$。令 $x_0=\pi/3$，$v_a=6a-N$，$B_*=\max |v_a|\le6H$。展开 $f(x_0+x_0 v_a/N)$，常数项和一次项都消失。对非零 $v_a$ 用 Vandermonde 矩阵，存在首个 $k\in[2,d+1]$ 使 $\sum q_a v_a^k\ne0$。至少有一个 $v_a$ 非零，且这个整数矩的绝对值至少为 $1$。

若 $N\ge2B_*$，Taylor 余项与该首项的绝对值之比至多为

$$
 \frac{QB_*^{k+1}x_0}{(k+1)N}
 \frac{h_{k+1}(x_0/2)}{h_k(x_0)}
 \le \frac{6\cdot 2^k QB_*^{k+1}}{N}. \tag{7}
$$

最后一步使用 §2 中 $h_k$ 的上下界。若 $N>(12H)^{QH}$，右端小于 $1$。以上各处粗界均由 $H\ge17$、$d\le Q\le H$ 直接得到，至此命题 1 得证。

<a id="multiplicity"></a>

### 对系数有界的改进

多项式 $P(z)=\sum q_a z^{a-A}$ 的常数项为非零整数，因此 $\log|P(e^{it})|$ 在 $[-\pi,\pi]$ 上的平均值非负。将 $P$ 分解为一次因子即可验证，单个因子 $e^{it}-z_0$ 的平均对数为 $\log\max(1,|z_0|)$，由对数级数及单位圆上可积的对数奇点得到。

若 $r\ge1$，在 $t=0$ 作 Taylor 展开，积分余项给出

$$
 |P(e^{it})|\le Q\min\{1,(W|t|)^r/r!\}.
$$

在 $|t|\le(r!)^{1/r}/W\le1$ 上积分改进项，得到
$0\le\log Q-r(r!)^{1/r}/(\pi W)$。故

$$
 r^2\le \pi e\,W\log Q.
$$

特别地，若各 $|q_a|$ 一致有界，则 $Q=O(W+1)$，$\log H=O(\sqrt W(\log(W+2))^{3/2})$。因此即使允许整个指标区间都参与，任意位置的

$$
 W=o\left(\frac{(\log\log N)^2}{(\log\log\log N)^3}\right)
$$

也足以在充分大的 $N$ 上排除关系。这个推论只使用 $QH\log(12H)=o(\log N)$，不需要 $S$ 中各点的互素性。

<a id="measure"></a>

## 4. 固定分母的正积分检验

现在去掉 $W,Q$ 的大小限制。仍用 $b_a=N-2a$，定义与 $N,q$ 无关的正测度

$$
 d\mu(t)=\sum_{\substack{m\ge1\\m\ {\rm odd}}}(1-m\sqrt t)_+\,dt,\qquad
 d\nu(t)=\frac{d\mu(t)}{1-t},\qquad 0<t<1.
$$

逐个 $m$ 在 $(0,1/m^2)$ 积分可得 $\int t^{k-1}\,d\mu=e_k$。由正项求和，$\int d\nu=\sum e_k=\log2$。因此 (4) 的第二式对 $z=(b_a/N)^2$ 化成

$$
 \log2-\sum_{k\ge1} e_k z^k
   =\int_0^1\frac{1-z}{1-zt}\,d\nu(t).
$$

这给出指定实嵌入上的精确公式

$$
 \frac N\pi T_N(q)=\int_0^1\frac{P_q(t)}{D_S(t)}\,d\nu(t), \tag{8}
$$

$$
 D_S(t)=\prod_{a\in S}(N^2-b_a^2t),\qquad
 P_q(t)=\sum_{a\in S}q_a b_a(N^2-b_a^2)
                  \prod_{c\in S\setminus\{a\}}(N^2-b_c^2 t).
$$

**命题 2。** 若 $T_N(q)=0$，则整系数多项式 $P_q$ 在 $(0,1)$ 内必有变号零点。只要 $P_q$ 全段不变号，即使它在段内或端点有零点，仍可断定 $T_N(q)\ne0$。

事实上 $D_S>0$，$d\nu$ 在每个开子区间都有正质量。分别代入 $t=N^2/b_a^2$ 可见 $P_q$ 不恒为零。对固定指标集允许补零系数时，这个代入还证明 $q\mapsto P_q$ 是从 $\mathbb Q^S$ 到次数小于 $d$ 的有理多项式空间的同构。因此一般情形还须证明 $d\nu/D_S$ 的前 $d$ 个矩有理线性无关。单靠正性不能排除变号多项式积分为零。

### 十二分角

写 $T_1=f(\pi/6)$、$T_5=f(5\pi/6)$。此时 $b_1=10$、$b_5=2$。令 $m_{12}$ 为测度 $d\nu/((144-100t)(144-4t))$ 归一化后的均值。由 (8)，

$$
 \frac{T_1}{T_5}=\frac{11}{7}\frac{144-4m_{12}}{144-100m_{12}}. \tag{9}
$$

令 $x=b_a/12$，$z=x^2$，$Y(x)=f(\pi-\pi x)/(\pi x)$。分出 $e_k$ 中的 $m=1$ 项，剩余所有项都至少有 $m=3$。把分出的级数求和得到

$$
 Y(x)=\log(2(1-z))-2+\frac1x\log\frac{1+x}{1-x}
 -\left(\frac{u}{24}+\frac{u^2}{960}+\frac{u^3}{20160}
                -\frac z3-\frac{z^2}{10}-\frac{z^3}{21}\right)-E,\quad u=\pi^2 z.
$$

括号中前三个系数可由 $\log(2\cos(t/2))$ 在零点的展开积分得到。其余误差满足

$$
 0<E\le\frac{17}{14}\frac{(z/9)^4}{36(1-z/9)} .
$$

因为 $k\ge4$ 时 $k(2k+1)\ge36$，且 $\sum_{j\ge0}(3/(3+2j))^{2k}\le 1+\int_0^\infty(3/(3+2s))^8 ds=17/14$。

代入 $x=5/6,1/6$，用有理区间运算得到

$$
 \frac{242185}{100000} < \frac{T_1}{T_5}
     =\frac{5Y(5/6)}{Y(1/6)} <\frac{242186}{100000}. \tag{10}
$$

复算 (10) 只需以下有理数界。取 $31415926/10^7<\pi<31415927/10^7$，可用 $\pi=16\arctan(1/5)-4\arctan(1/239)$ 的各前八项和前九项夹住。对每个对数置 $w=(a-1)/(a+1)$，用

$$
 \left|\log a-2\sum_{j=0}^{49}\frac{w^{2j+1}}{2j+1}\right|
 \le\frac{2|w|^{101}}{101(1-w^2)}.
$$

分别以分子下界除以分母上界和分子上界除以分母下界，向外取整到 $10^{-8}$，端点分子为 $242185008$ 和 $242185981$。本地用 Python 3.12.0rc3 的 `fractions.Fraction` 逐项作精确分数运算，未使用浮点舍入判断符号。

例如 $50T_1-121T_5$ 的分子 $P_q$ 在 $0,1$ 两端异号，(10) 仍能判正。这个例子补充了[已有的五节点正性检验](../../research/routes/stieltjes-padic-20261018/READING_GUIDE_ZH.md)。式 (9) 是有理系数的可逆分式变换，十二分角猜想恰好还需要 $m_{12}\notin\mathbb Q$。任何一个有限区间界都不能给出无理性。

<a id="zeros"></a>

## 5. 固定指标时的零点数

**命题 3。** 对任意 $0<a_1<\cdots<a_d$ 和非零实向量 $(q_1,\ldots,q_d)$，函数

$$
 \sum_{i=1}^d q_i f(a_i x)
$$

在 $0<x<\pi/a_d$ 至多有 $d-1$ 个零点，按重数计。将 $f(a_i x)$ 全部换成 $f(\pi-a_i x)$，结论也成立。特别地，对同一组固定指标和系数，在 $N>2a_d$ 上至多有 $d-1$ 个例外分母。这里不能平移指标，也不能让系数随 $N$ 改变。

**证明。** 置 $u=e^s\in(0,\pi)$，分别令 $g(s)=f(u)/u$ 或 $g(s)=f(\pi-u)/u$。先证所有阶数的 Hankel 行列式

$$
 \det\big[g^{(i+j)}(s)\big]_{0\le i,j<n}
$$

均非零。$n=1$ 由正性成立。$n\ge2$ 时，删去首行首列的子矩阵在第一种情形正定，在第二种情形负定。由 (4)，它的二次型在去掉整体符号后是

$$
 \sum_{k\ge1}\gamma_k e^{2ks}
       \left(\sum_{i=1}^{n-1}v_i(2k)^i\right)^2,\qquad \gamma_k>0.
$$

一个非零多项式不可能在全部 $2k$ 处为零。第二种情形再用 $g>0$，全矩阵必有一个正特征值和 $n-1$ 个负特征值。

第一种情形只需证 $gg''-(g')^2<0$，这样左上二阶子矩阵给出一个负方向。写
$J(u)=-\log(2\sin(u/2))$，$p(u)=(u/2)\cot(u/2)$，$B=g-J$。由积分分部，

$$
 B=\int_0^1 p(tu)\,dt,\quad 0<p(u)\le B\le1,\qquad
 gg''-(g')^2=(B-p(u))J(u)-B p(u).
$$

这里 $p$ 递减，因 $\sin u<u$。当 $J\le0$ 时右端严格负。当 $J>0$ 时 $u<\pi/3$，且
$p(u)\ge\cos(u/2)\ge1-u^2/8$，
$J(u)\le\log(\pi/(2u))$。于是

$$
 (B-p(u))J(u)\le\frac{u^2}{8}\log(\pi/(2u))
 \le\frac{\pi^2}{64e}<\frac34\le p(u)^2\le Bp(u).
$$

这就证明了第一种情形的非退化性。

最后说明从导数矩阵到不同节点需要两步。若光滑实函数序列的每个前缀 Wronskian 都不为零，则其前 $n$ 项的任意非平凡组合至多有 $n-1$ 个零点。证明时除以首项 $v_1$，对其余各项取 $(v_j/v_1)'$。前 $k$ 项的新 Wronskian 为原前 $k+1$ 项的 Wronskian 除以 $v_1^{k+1}$，用 Rolle 定理归纳即可。

先对 $g,g',\ldots$ 应用这一事实。故在任意 $n$ 个不同点 $s+\log a_i$ 上，前 $n$ 个函数的取值矩阵可逆。其转置恰是平移族 $g(s+\log a_i)$ 的 Wronskian 矩阵，每个前缀同理。再对平移族应用一次，最后乘回 $a_i e^s$ 并置 $x=e^s$，即得命题 3。

<a id="all-scales"></a>

## 6. 一类对全部分母有效的变号系数

保留 §1 的 $P(z)=\sum_a q_a z^{a-A}$。这里用 $P$ 表示系数多项式，区别于 (8) 的积分分子 $P_q$。

**命题 4。** 若 $r\ge3$ 为奇数，且 $P(z)/(z-1)^r$ 在 $0<z<\infty$ 上不变号，则对任意 $\delta>0$、$0<x<x+W\delta<\pi$ 都有

$$
 \sum_a q_a f(x+(a-A)\delta)\ne0.
$$

符号与这个商的符号相同。取 $x=2\pi A/N$，$\delta=2\pi/N$，即得原目标的一个无系数大小限制的子族。

由 §2 配对展开的导数和 $\int_0^\infty t e^{-ct}\,dt=1/c^2$，有

$$
 f'''(y)=\int_{\mathbb R}e^{-yt}\frac{t}{1-e^{-2\pi t}}\,dt,\qquad 0<y<2\pi.
$$

具体地，在正半轴将分母倒数按 $e^{-2\pi t}$ 展开，在负半轴换元 $t\mapsto-t$ 后同理，两列正好是 $\sum_{n\in\mathbb Z}(y+2\pi n)^{-2}$。在 $x$ 处使用带积分余项的二阶 Taylor 公式。因为 $r\ge3$，前三个多项式项在求和后为零，得到

$$
 \sum_a q_a f(x+(a-A)\delta)
 =-\int_{\mathbb R}
   \frac{e^{-xt}P(e^{-\delta t})}{t^2(1-e^{-2\pi t})}\,dt. \tag{11}
$$

这里可逐项把 $f'''$ 代入积分余项，先在 $0\le s\le(a-A)\delta$ 上积分。指数函数的余项除以 $(-t)^3$ 后再求和，恰留下 (11)。零点附近被积函数为 $O(|t|^{r-3})$，两端由 $0<x\le x+W\delta<2\pi$ 指数衰减。当 $r$ 为奇数，$-(e^{-\delta t}-1)^r/(1-e^{-2\pi t})>0$ 于 $t\ne0$，结论随即成立。

例如 $P(z)=(z-1)^3(z^2-z+1)$ 对应 $(-1,4,-7,7,-4,1)$，任意符合条件的六个连续指标都给正值。还可以把 $z^2-z+1$ 换成任意在正实轴上为正的整系数多项式。若商变号，(11) 保留相消的可能。

<a id="translate"></a>

### 固定分母后平移同一组系数

令 $F(x)=\sum_a q_a f(x+(a-A)\delta)$，固定 $\delta>0$ 且 $W\delta<\pi$。设 $s=\min(r,3)$，记 $m$ 为 $P$ 在正实轴上除 $1$ 外的变号零点数。在 $0<x<\pi-W\delta$ 中，$F$ 按重数计的零点数至多为

$$
 m+((r-s)\bmod 2)+3-s\ \le\
 d-1-r+((r-s)\bmod 2)+3-s. \tag{12}
$$

特别地，当 $r=2$ 时至多 $d-2$ 个，当 $r=3$ 时至多 $d-4$ 个。只考虑 $x=2\pi A/N$ 且平移后的指标全为模 $N$ 的单位，位置数仍受此界限制。对于 $d=2$，由 $(\log f)''<0$，商 $f(x+W\delta)/f(x)$ 严格递减，直接得到至多一个位置。

为证 (12)，对 $f^{(3-s)}$ 取 $s$ 阶积分余项，$s=0$ 时直接代入 $f'''$。与 (11) 同样计算，

$$
 F^{(3-s)}(x)=\int_{\mathbb R} e^{-xt}
       \frac{tP(e^{-\delta t})}{(-t)^s(1-e^{-2\pi t})}\,dt.
$$

密度在 $0$ 附近为 $t^{r-s}$ 乘以连续非零因子。其余变号点恰对应 $P$ 在正实轴上除 $1$ 外的变号零点。$P$ 有 $d$ 项，它在正实轴上按重数至多有 $d-1$ 个零点。将最低次幂除去，再求导减少一项，由 Rolle 定理归纳即可。故 $m\le d-1-r$。

若密度有 $k$ 个变号点，则其双边 Laplace 积分至多有 $k$ 个零点，按重数计。$k=0$ 时由固定符号可知。取一个变号点 $t_0$，将积分乘以 $e^{t_0x}$ 再求导，密度多出因子 $t_0-t$，恰少一个变号点。所有求导在区间内部均有指数衰减保证，Rolle 定理给出归纳步骤。对 $F$ 再用 $3-s$ 次 Rolle 定理，得到 (12)。

## 7. 仍未覆盖的量词

命题 1 允许指标随分母一起移动，但有系数与宽度限制。命题 2 直接检验单个有理方向，在变号时可能还需额外矩估计。命题 3 控制同一方向的例外分母数，不能保证这个数为零。尤其在固定 $N$ 上，猜想要求覆盖任意大的本原整数方向。

命题 4 对所有尺度生效，但需要特定的系数矩消失与符号条件。以上推导都只取指定的实值。它们不能把一个嵌入的消失推给其他嵌入，也未给出[原 Rodrigues 完整和的分母估计](../rodrigues/BLOCKER.md)。定义和归一化见[问题说明 §1](../../docs/problem.md)，其余公式在本文内推导。
