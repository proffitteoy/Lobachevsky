# N=12 阻塞 B：全阶整性与素数分块约消

日期：2026-09-23。仓库基准提交：`083866755dcbbbb4349e9176fa38ba22f3182edc`。

## 0. 本轮结论与边界

本报告针对仓库 `docs/N12_BREAKTHROUGH_B_DENOMINATOR_CANCELLATION.md`，沿用原报告的两个指定级数与 Hermite–Padé 构造。

**给出了两项原先只有有限检验的性质的全阶证明：**

1. 本原归一化的 Hermite–Padé 分子满足 $L_{3n}^3P_{\ell,n}\in\mathbb Z[x]$，$\ell=0,1,2$，其中 $L_m=\operatorname{lcm}(1,\ldots,m)$。实际上逐个卷积项就具有这一整性。
2. 对两个指定部分和，若 $p>\max(3,\sqrt{3n})$、$p\le n$ 且 $3(n\bmod p)<2p$，则 $v_p(D_{i,n})\le2$。因此原报告中的条件性分母上界，对 $i=1,2$ 均成为无条件推论。

另证明原 Hermite–Padé 分母多项式的系数最大公因数恰为 $C_n$；给出任意 $n,p$ 的精确局部赋值算法，以及大素数情形的最高层约消判据。

**尚未完成：**所有额外约消的统一闭式分类、$\log D_{i,n}/n$ 的精确极限或等价渐近式。新增精确实例为 $v_{67}(D_{1,374})=1$，而最低约消规律只给出上界 2。本文不宣称 Milnor 猜想的 $N=12$ 情形已解决，也不宣称阻塞 A、C、D 随之解决。

以下“定理”指给出了全阶数学推导；附带有限计算是回归检查，不能代替证明。本轮未完成独立同行审阅和穷尽性优先权调查，不作“首次发现”声明。

## 1. 固定对象

设 $s=\sqrt3$，并定义

$$
C_k=\frac{(2k)!(3k)!}{(k!)^5}=\binom{2k}{k}^2\binom{3k}{k},\qquad
h_k=k^3C_k,\qquad F(x)=\sum_{k\ge1}\frac{x^k}{h_k}.
$$

两组参数为

$$
\begin{aligned}
x_1&=288-168s,& A_1&=7+3s,& B_1&=2+s,\\
x_2&=14310-8262s,& A_2&=81+51s,& B_2&=27+16s.
\end{aligned}
$$

写 $T_{i,n}=\sum_{k=1}^n(A_i k-B_i)x_i^k/h_k$。对 $v=u+ws\in\mathbb Q(s)$，定义 $d(v)=\operatorname{lcm}(\operatorname{den}u,\operatorname{den}w)$；记 $D_{i,n}=d(T_{i,n})$，$\Delta_{i,n}$ 为逐项分母的最小公倍数。此处的 $D$ 始终表示有理坐标共同分母，而非某一个素理想上的分母。

对 $p>3$，在 $R_p=\mathbb F_p[s]/(s^2-3)$ 中工作。$R_p$ 可能是域，也可能是两个域的直积。本文的等式全部在整个代数中成立，不要求 $p$ 分裂。由于 $N(x_1)=-1728$、$N(x_2)=-5832$，$x_i$ 在 $R_p$ 中可逆。

## 2. Hermite–Padé 分母：全阶本原归一化与逐项整性

原构造为

$$
\mathcal Q_n(x)=\sum_{j=0}^{3n}(-1)^j\binom{3n}{j}C_{n+j}\binom{n+j}{j}^3x^{3n-j}.
$$

### 定理 2.1

$\mathcal Q_n$ 的整数系数最大公因数恰为 $C_n$。因此本原归一化为 $Q_n=\mathcal Q_n/C_n$，它是首一整系数多项式。记其降幂系数为

$$
q_{n,j}=(-1)^j\binom{3n}{j}\frac{C_{n+j}}{C_n}\binom{n+j}{j}^3.
$$

对任意 $n\ge1$ 以及 $1\le k\le j\le3n$，有

$$
\boxed{\quad L_{3n}^3\frac{q_{n,j}}{k^3C_k}\in\mathbb Z.\quad}
$$

令 $P_{\ell,n}$ 为 $Q_n\theta^\ell F$ 的 $0$ 至 $3n$ 次 Taylor 截断，$\theta=x\,d/dx$。则

$$
\boxed{\quad L_{3n}^3P_{\ell,n}(x)\in\mathbb Z[x],\qquad \ell=0,1,2.\quad}
$$

### 证明：逐个素数幂比较

将系数写成阶乘比：

$$
|q_{n,j}|=\frac{(2n+2j)!(3n+3j)!(n!)^2}
{(3n-j)!(2n)!(n+j)!^2(j!)^4}.
$$

固定素数 $p$ 及 $a\ge1$，置 $m=p^a$、$u=\{n/m\}$、$v=\{j/m\}$。Legendre 公式中这一层对 $v_p(q_{n,j})$ 的贡献为

$$
f(u,v)=\lfloor2(u+v)\rfloor+\lfloor3(u+v)\rfloor
-2\lfloor u+v\rfloor-\lfloor2u\rfloor-\lfloor3u-v\rfloor.
$$

定义 $H(t)=\lfloor2t\rfloor+\lfloor3t\rfloor-2\lfloor t\rfloor$。它是非减函数：在整数处跳跃为 $2+3-2=3$，其他间断处只有正跳跃。由于 $0\le u,v<1$，

$$
f(u,v)=H(u+v)-H(u)+\lfloor3u\rfloor-\lfloor3u-v\rfloor\ge0.
$$

故每个素数赋值均非负，$q_{n,j}\in\mathbb Z$。又 $q_{n,0}=1$，而 $\mathcal Q_n$ 的首项系数为 $C_n$，所以其系数最大公因数正好是 $C_n$。

现在比较 $L_{3n}^3q_{n,j}$ 与 $h_k$。记 $g(w)=\lfloor2w\rfloor+\lfloor3w\rfloor$，$0\le w<1$。$h_k$ 在层 $m=p^a$ 上的贡献为

$$
3\mathbf1_{m\mid k}+g(\{k/m\}).
$$

当 $m\mid k$ 时此数为 3；否则它介于 0 与 3 之间。

若 $m\le3n$，$L_{3n}^3$ 在该层贡献 3，$q_{n,j}$ 的贡献非负，因此足以覆盖 $h_k$。

若 $m>3n$，则 $n<m/3$、$k\le j<m$，且 $0\le3n-j<m$。此时 $q_{n,j}$ 的层贡献简化为 $H((n+j)/m)$，$h_k$ 的贡献为 $g(k/m)$。当 $n+j<m$ 时，前者为 $g((n+j)/m)\ge g(k/m)$；当 $n+j\ge m$ 时，前者至少为 $H(1)=3\ge g(k/m)$。所有层都满足所需不等式，得到逐项整性。

最后，对 $1\le r\le3n$，

$$
[x^r]P_{\ell,n}=
\sum_{j=3n-r+1}^{3n}
q_{n,j}\frac{(r-3n+j)^\ell}{h_{r-3n+j}}.
$$

这里 $k=r-3n+j$ 总满足 $1\le k\le j$。乘 $L_{3n}^3$ 后，每一项都是整数，故系数为整数。证毕。

这一证明甚至覆盖任意非负整数 $\ell$ 的同次数 Taylor 截断；原报告的三函数同时高阶消失性质仍仅使用 $\ell=0,1,2$。两件事不应混淆。

### 对主攻线性形式的直接用途

令 $U_{i,n}=A_iP_{1,n}(x_i)-B_iP_{0,n}(x_i)$。则 $L_{3n}^3U_{i,n}\in\mathbb Z[s]$。对任意整数 $a,b$，

$$
L_{3n}^3\bigl(bU_{1,n}Q_n(x_2)-aU_{2,n}Q_n(x_1)\bigr)\in\mathbb Z[s].
$$

这给出确定的全阶清分母因子。它不消除 $Q_n(x_i)$ 的代数范数成本。

## 3. 原始部分和约消的有限域核心

对 $p>3$，置 $d=\lfloor p/3\rfloor$、$\Phi_p(u)=\sum_{j=0}^dC_ju^j$，以及

$$
Z_{i,p}=\sum_{j=0}^d(A_i j+B_i)C_jx_i^{-j}
=\bigl(A_i u\Phi_p'(u)+B_i\Phi_p(u)\bigr)_{u=x_i^{-1}}.
$$

注意这里的权重是 $A_i j+B_i$，不是原部分和中的 $A_i k-B_i$；符号变化来自反向余数 $k\equiv-j\pmod p$。

### 定理 3.1

对每个素数 $p>3$，两组参数都满足

$$
\boxed{\quad Z_{1,p}=Z_{2,p}=0\quad\hbox{于 }R_p.\quad}
$$

以下第 4—6 节给出这一恒等式的证明；第 7 节将其转回分母。

## 4. 一个可完全代数核验的 Hasse 多项式模型

设 $m=(p-1)/2$，并定义

$$
a(t)=12t-15,\quad b(t)=4t^2-28t+22,\quad
f(X,t)=X^3+a(t)X+b(t),\quad
\mathscr H_p(t)=[X^{p-1}]f(X,t)^m.
$$

### 引理 4.1

在 $\mathbb F_p[t]$ 中，$\mathscr H_p(t)=(-3)^mP_d(t)$，其中 $P_d$ 为归一化 $P_d(1)=1$ 的 Legendre 多项式。因此

$$
\boxed{\quad\Phi_p((1-t^2)/108)=\mathscr H_p(t)^2.\quad}
$$

### 证明

展开 $f^m$，若某项分别取了 $k$ 个 $X^3$、$\ell$ 个 $aX$、$h$ 个 $b$，则提取 $X^{2m}$ 要求 $k+\ell+h=m$、$3k+\ell=2m$，故 $\ell=2m-3k$、$h=2k-m$。它关于 $t$ 的次数至多 $\ell+2h=k\le\lfloor2m/3\rfloor=d$。

为了证明微分方程，给出显式证书

$$
\begin{aligned}
g(X,t)={}&\frac49X^4+\left(\frac83t-\frac{28}3\right)X^2\\
&+\left(-\frac89t^2-\frac{88}9t+\frac{136}9\right)X
+\frac83(t+1)^2.
\end{aligned}
$$

直接展开可验证以下有理多项式恒等式：

$$
g_Xf-\frac32gf_X
=(1-t^2)\left(\frac34f_t^2-\frac12ff_{tt}\right)
+tff_t-\frac29f^2.
$$

因 $m\equiv-1/2\pmod p$，它推出

$$
\bigl((1-t^2)\partial_t^2-2t\partial_t-2/9\bigr)f^m
=\partial_X(gf^{m-1})\pmod p.
$$

取 $X^{p-1}$ 系数，右侧为零，因为它等于导数前 $X^p$ 系数的 $p$ 倍。因此 $\mathscr H_p$ 满足 Legendre 型方程。$d(d+1)\equiv-2/9\pmod p$，且次数不超过 $d$ 的解空间为一维：在单项式基底上，最高次系数因子为 $-r(r+1)-2/9$；其两个模 $p$ 根为 $d$ 与 $p-1-d$，后者大于 $d$。

此外，次数至多 $3m<2p-2$ 的多项式，其 $X^{p-1}$ 系数在平移 $X\mapsto X+c$ 后保持不变。原因是 $p\le r\le3m$ 时 $\binom r{p-1}\equiv0\pmod p$。在 $t=1$，$f(X,1)=(X-2)(X+1)^2$；平移 $X=U-1$ 后得到 $U^{p-1}(U-3)^m$，故 $\mathscr H_p(1)=(-3)^m$。这确定了比例系数。

有限 Clausen 恒等式为

$$
P_d(t)^2=\sum_{j=0}^d
\frac{(-d)_j(d+1)_j(1/2)_j}{(j!)^3}(1-t^2)^j.
$$

它由经典 Clausen 公式取参数 $-d/2,(d+1)/2$，结合 Legendre 的二次超几何表示得到。模 $p$ 时 $\{-d,d+1\}=\{1/3,2/3\}$，而 $C_j/108^j=(1/2)_j(1/3)_j(2/3)_j/(j!)^3$。所有 $j!$ 均为模 $p$ 单位，且 $(-3)^{2m}=1$，故得到平方恒等式。证毕。

**一条重要的无除法形式。** 对 $t^2=1-108u$，平方恒等式的导数给出

$$
t\Phi_p'(u)=-108\mathscr H_p(t)\mathscr H_p'(t).
$$

后续利用 $A_i$ 本身含 $t$ 的因子，避免在 $t=0$ 的特殊模素数分支上非法相除。

## 5. 第一组参数：消去常数项后的对称性

取 $t_1=(7+3s)/2$。精确代数恒等式为

$$
t_1^2=1-108/x_1,\qquad b(t_1)=0,\qquad A_1=2t_1,\qquad
B_1=\frac{2(t_1^2-1)}{4t_1-5}.
$$

分母 $4t_1-5=9+6s$ 的范数为 $-27$，在所有 $p>3$ 下可逆。

若 $m$ 为奇数，展开 $[X^{2m}](X^3+aX+b)^m$ 时每项的 $b$ 指数均为奇数，故 $b=0$ 时 $\mathscr H_p=0$。

若 $m$ 为偶数，在 $b=0$ 处只有 $a^{m/2}$ 型项留下，且对 $b$ 的一阶偏导为零。因此 $\mathscr H_p'=-(a'/4a)\mathscr H_p$。两种情形统一给出

$$
\mathscr H_p(t_1)\mathscr H_p'(t_1)
=-\frac{a'(t_1)}{4a(t_1)}\mathscr H_p(t_1)^2.
$$

使用第 4 节的无除法导数公式，

$$
Z_{1,p}=
2(t_1^2-1)\mathscr H_p(t_1)\mathscr H_p'(t_1)
+B_1\mathscr H_p(t_1)^2=0.
$$

整个论证不要求 $\mathscr H_p(t_1)$ 或 $t_1$ 非零。

## 6. 第二组参数：显式二次变换及导数传递

### 6.1 二次变换的初等证明

先对一般参数定义

$$
\mathcal A_p(A,B)=[X^m](X^2+AX+B)^m.
$$

有多项式恒等式

$$
\mathcal A_p(A,B)=\mathcal A_p(-2A,A^2-4B)\pmod p.
$$

证明如下。令

$$
V_p(T)=\sum_{j=0}^{\lfloor m/2\rfloor}
\frac{m!}{(j!)^2(m-2j)!}(T/4)^j.
$$

其超几何参数模 $p$ 为 $1/4,3/4;1$，故满足 $T(1-T)V''+(1-2T)V'-3V/16=0$。次数至多 $\lfloor(p-1)/4\rfloor$ 的解空间一维，且此方程在 $T\mapsto1-T$ 下不变。又

$$
V_p(0)=1,\qquad
V_p(1)=[X^m](X+1/2)^{2m}=2^{-m}\binom{p-1}{m}=(-2)^{-m}\pmod p.
$$

因此 $V_p(T)=(-2)^mV_p(1-T)$。代入 $\mathcal A_p(A,B)=A^mV_p(4B/A^2)$ 即得结论；先在有理函数域中计算，再用多项式恒等式延拓到 $A=0$。

现在定义

$$
t(z)=\frac{z^3+3z^2-2}{2},\qquad
w(z)=\frac{3z^2+6z-1}{(z+1)^3},\qquad c=z+1,\qquad e=3-z^2.
$$

直接恒等式为

$$
\begin{aligned}
e^3+a(t)e+b(t)&=0,\\
-15e^2-4a(t)&=c^4a(w),\\
-22e^3-8a(t)e&=c^6b(w).
\end{aligned}
$$

平移 $X=U+e$，将短三次式化为 $U^3+3eU^2+(3e^2+a)U$；应用刚证明的 $\mathcal A_p$ 变换，再平移回短三次式，得到系数相同。最后用上述 $c^4,c^6$ 缩放，推出

$$
\boxed{\quad\mathscr H_p(t(z))=(z+1)^{p-1}\mathscr H_p(w(z))\quad\hbox{于 }\mathbb F_p(z).\quad}
$$

这也是标准二次同源的 Hasse 不变量变换，但这里已经给出不依赖点数定理或 CM 超同余定理的证明。

### 6.2 在两个明确参数处求值

在 $R_p[q]/(q^2-2)$ 中工作，令

$$
t_0=q/2,\qquad t_2=q(17+9s)/2,\qquad
z_a=-1-q,\qquad z_b=-1+(q-qs)/2.
$$

这一扩张是自由模，因此 $R_p$ 到扩张的自然映射单射。只需在扩张中证明所需等式。

写 $\gamma=(dc/dt)/c$、$w_t=dw/dt$。下表全部是精确代数恒等式：

| 参数 | $t$ | $w$ | $\gamma$ | $w_t$ |
|---|---|---|---|---|
| $z_a$ | $t_0$ | $-t_0$ | $-q/3$ | $1$ |
| $z_b$ | $t_0$ | $t_2$ | $(qs+2q)/3$ | $-71-41s$ |

这些代入不引入坏素数 $p>3$：$c(z_a)^2=2$、$c(z_b)^2=2-s$ 都是单位；$dt/dz=(3/2)z(z+2)$ 在两点也为单位；$-71-41s$ 的范数为 $-2$。

对变换恒等式求导，得到

$$
\mathscr H_p'(t)=-\gamma c^{p-1}\mathscr H_p(w)
+c^{p-1}w_t\mathscr H_p'(w).
$$

首先在 $z_a$ 处，使用 $\mathscr H_p(-t)=(-1)^d\mathscr H_p(t)$。设 $K=c^{p-1}(-1)^d$，则

$$
(1-K)\mathscr H_p(t_0)=0,\qquad
(1+K)\mathscr H_p'(t_0)=-\gamma K\mathscr H_p(t_0).
$$

第二式乘以 $\mathscr H_p(t_0)$，利用第一式消去 $K$，得到

$$
\mathscr H_p(t_0)\mathscr H_p'(t_0)=\frac q6\mathscr H_p(t_0)^2.
$$

这里没有除以 $\mathscr H_p(t_0)$；因此其为零的分支同样覆盖。

再在 $z_b$ 处传递导数。因为 $c$ 与 $w_t$ 可逆，上一式推出

$$
\mathscr H_p(t_2)\mathscr H_p'(t_2)
=\rho_2\mathscr H_p(t_2)^2,\qquad
\rho_2=\frac{q(109-63s)}{12}.
$$

具体计算为 $\rho_2=(q/6+(qs+2q)/3)/(-71-41s)$。

最后，原参数满足

$$
t_2^2=1-108/x_2=266+153s,\qquad A_2=3qs\,t_2,
\qquad 3qs(t_2^2-1)\rho_2+B_2=0.
$$

因此

$$
Z_{2,p}=3qs(t_2^2-1)\mathscr H_p(t_2)\mathscr H_p'(t_2)
+B_2\mathscr H_p(t_2)^2=0.
$$

没有除以 $t_2$、$A_2$ 或 $\mathscr H_p(t_2)$，故不存在需要漏掉的 $p=23$ 分支。定理 3.1 对所有 $p>3$ 证明完成。

## 7. 从有限域恒等式回到所有截断阶数

### 定理 7.1：完整块约消

设 $p>\max(3,\sqrt{3n})$。对一个包含在 $1\le k\le n$ 中的完整块，令

$$
E_m=\frac{(m!)^5}{(2m+1)!(3m+2)!}.
$$

则在 $R_p$ 中

$$
p^3\sum_{k=mp+1}^{(m+1)p}\frac{(A_i k-B_i)x_i^k}{h_k}
\equiv-\frac{E_mx_i^{(m+1)p}}6 Z_{i,p}=0.
$$

### 证明

$p^2>3n$ 保证阶乘中不出现更高的 $p^2$ 层。对 $k=mp+a$、$1\le a<p$，只有 $a\ge\lceil2p/3\rceil$ 的项在乘 $p^3$ 后可能模 $p$ 不为零；端点 $k=(m+1)p$ 也可能贡献。

若 $N=pq+r<p^2$，去掉 $N!$ 中的 $p$ 因子后，其单位部分模 $p$ 等于 $(-1)^qq!r!$。由此，当 $\lceil2p/3\rceil\le a<p$ 时，

$$
\frac{p^3}{h_{mp+a}}
\equiv-E_m\frac{(a!)^5}{a^3(2a-p)!(3a-2p)!}\pmod p.
$$

置 $a=p-j$，$1\le j\le d$。Wilson 公式给出

$$
\frac{(a!)^5}{a^3(2a-p)!(3a-2p)!}\equiv-C_j/6\pmod p.
$$

又 $A_i k-B_i\equiv-(A_i j+B_i)$，且 $x_i^k=x_i^{(m+1)p}x_i^{-j}$。端点项满足 $p^3/h_{(m+1)p}\equiv E_m/6$，正好对应 $j=0$。相加即得完整块公式。所有出现的阶乘单位性由 $3(m+1)<p$ 保证，而这又由完整块包含在截断内及 $3n<p^2$ 推出。证毕。

### 推论 7.2：原候选最低约消规律成立

写 $n=Mp+r$、$0\le r<p$。若 $3r<2p$，剩余不完整块的每一项至多有 $p^2$ 分母；完整块已经相消。因此 $p^3T_{i,n}\equiv0\pmod p$，即

$$
\boxed{p>\max(3,\sqrt{3n}),\quad p\le n,\quad3(n\bmod p)<2p
\quad\Longrightarrow\quad v_p(D_{i,n})\le2,\quad i=1,2.}
$$

原报告已知这些条件下 $v_p(\Delta_{i,n})=3$，故这确实约掉了至少一层分母。

反过来，取 $n=p$，完整块公式化为 $p^3T_{i,p}\equiv-x_i^p Z_{i,p}/12$。系数可逆，因此全体 $n$ 的最低约消命题与全体 $p>3$ 的 $Z_{i,p}=0$ 等价。此次有限域恒等式恰好填补这一逻辑缺口。

### 推论 7.3：最高层的精确判据

若 $3r\ge2p$，则

$$
p^3T_{i,n}\equiv-\frac{E_Mx_i^{(M+1)p}}6
\sum_{j=p-r}^{d}(A_i j+B_i)C_jx_i^{-j}\pmod p.
$$

这里 $E_M$ 是单位。故右侧的有限多项式值不为零，当且仅当 $v_p(D_{i,n})=3$；若它为零，只能先断言 $v_p(D_{i,n})\le2$。这一判据保留了可能的额外约消，没有把上界写成等式。

## 8. 分母指数的无条件改进

原报告已证明 $\log\Delta_{i,n}=(13/2+o(1))n$。由推论 7.2，对

$$
\frac{n}{j+2/3}<p\le\frac nj,\qquad j\ge1,
$$

中的大素数，可以至少约去一个 $p$ 因子。对固定有限个区间应用素数定理，再令区间数增大，得到节省量至少为

$$
n\sum_{j\ge1}\left(\frac1j-\frac1{j+2/3}\right)+o(n)
=n\left(\frac32+\frac{\pi}{2\sqrt3}-\frac32\log3\right)+o(n).
$$

排除 $p\le\sqrt{3n}$ 不改变线性主项。于是两个级数均满足

$$
\boxed{\quad\limsup_{n\to\infty}\frac{\log D_{i,n}}n
\le5-\frac{\pi}{2\sqrt3}+\frac32\log3
=5.741018750885\ldots,\qquad i=1,2.\quad}
$$

这项上界在原报告中以最低约消命题为前提；本文证明了前提，因此上界不再附带该条件。此处没有证明极限存在，也没有证明上界恰好取等。

## 9. 精确局部赋值、额外约消及反例边界

### 9.1 任意 $n,p$ 的精确算法

设 $e_k=v_p(h_k)$、$E=\max_{k\le n}e_k$。若 $E=0$，则 $v_p(D_{i,n})=0$。否则在模 $p^E$ 的二次代数中计算

$$
R_{i,n,p}=\sum_{k=1}^n
p^{E-e_k}(A_i k-B_i)x_i^k\bigl(h_k/p^{e_k}\bigr)^{-1}\pmod{p^E}.
$$

将其两个坐标取标准剩余 $r_0,r_1$，规定零坐标的截断赋值为 $E$，则

$$
v_p(D_{i,n})=E-\min\bigl(E,v_p(r_0),v_p(r_1)\bigr).
$$

原因是 $R$ 正好为 $p^ET_{i,n}$ 的剩余，且所有逆元的分母都是 $p$ 单位。这适用于 $p=2,3$ 和所有阶数，也适用于 $R_p$ 不为域的情形。

这是精确的局部计算公式，不是“已找到所有额外约消的闭式分类”。它的作用是独立核验分块证明、构造小型证书，并为更高层 $p$ 进展开提供可复现入口。

### 9.2 新增额外约消实例

原报告列出四个额外约消实例。本轮把精确部分和扩展到 $n\le1000$，在同一大素数范围额外找到

$$
(i,n,p)=(1,374,67),\qquad v_{67}(\Delta_{1,374})=3,\qquad v_{67}(D_{1,374})=1.
$$

短证书为

$$
67^3T_{1,374}\equiv67^2(32+45s)\pmod{67^3},
$$

即两个标准剩余为 $(143648,202005)$，模数为 $300763$。其中至少一个除以 $67^2$ 后的坐标模 $67$ 非零，故实际分母赋值恰为 1。

此例反驳“最低约消区间中总是恰好约掉一层”的加强版本。仓库原文只声称最低约消，未声称这一加强版本，所以该实例不反驳仓库的原候选命题。

目前可严格写下的修正版是：**至少约掉一层；更高层约消由继续的局部同余判定，不能忽略。**

## 10. 实际执行的验证

全部断言使用整数、`Fraction` 有理数、有限环或 SymPy 精确符号运算。浮点数仅用于显示 $\log D/n$，不参与通过/失败判断。

| 检查 | 实际范围/数量 | 结果 |
|---|---:|---|
| Hermite–Padé 系数最大公因数 $=C_n$ | $1\le n\le120$ | 全部通过 |
| $L_{3n}^3q_{n,j}/h_k$ 逐项整性 | 2,635,380 个三元组 | 全部通过 |
| 独立有理卷积的分子系数整性 | $n\le40$，7,380 个系数 | 全部通过 |
| 既有同时消失区间回归 | $n\le40$，2,460 个系数 | 全部通过 |
| 两组 $Z_{i,p}=0$ | 所有 $5\le p\le10000$，2,454 组 | 全部通过 |
| 精确部分和 | 两组各 $n\le1000$，共 2,000 个 | 已计算 |
| 大素数分母上界 | 441,386 个 $(i,n,p)$ | 全部通过 |
| 非平凡最低约消条件 | 122,434 个 $(i,n,p)$ | 全部通过 |
| 完整块/末块显式模 $p$ 公式 | $n\le400$，79,268 个 | 全部通过 |
| 任意素数局部赋值公式与有理分母交叉核验 | $n\le60$，2,786 个 | 全部通过 |
| 微分证书、二次变换及两点导数参数 | 有理/代数符号恒等式 | 差严格为零 |

大素数检查范围为 $p>\max(3,\sqrt{3n})$ 且 $p\le3n$。在上述有限范围内，额外约消共五个：原报告四个及本轮新增的 $(1,374,67)$；没有将这一有限数量外推为全体结论。

运行方式：

```bash
python -m pip install sympy
python verify_blocker_b.py --mode all
```

也可使用 `--mode symbolic`、`hp`、`modular`、`raw` 分开运行。新增额外约消的小证书由 `python verify_extra_certificate.py` 单独复现。原始输出在 `results/`；参数界限可通过命令行调整。本文统计来自实际执行的四个分模式命令，其结果分别保存在 `symbolic.json`、`hp.json`、`modular.json`、`raw.json`。

## 11. 阻塞 B 的新状态，以及没有顺带解决的事情

Hermite–Padé 分子公分母整除命题已经得到全阶证明，且本原归一化与逐项整性均更明确。两组原始部分和的最低约消规律也得到全阶证明，其证明核心是显式有限域平方恒等式及二次变换，而非对 CM 参数或数值样本的推测。因此 $5.741018750885\ldots$ 的分母指数上界可直接使用。

尚需保留的 B 子任务是精细算术：高阶素数幂、额外约消的结构分类，以及精确分母渐近。第 9 节给出的算法保证每个有限实例能精确判断；它没有替代上述结构性分类。

对主攻目标而言，本轮产物提供确定的全阶清分母和部分和算术估计，但尚未构造清分母后趋零且非零的最终整数线性形式。尤其 $Q_n(x_i)$ 的范数成本仍属于 A，目标线性形式的全阶非零性仍属于 C；本文没有借此宣称 $S_1/S_2\notin\mathbb Q$。

## 12. 来源与研究记录

[R1] 仓库阻塞 B 定义，固定提交：
https://github.com/proffitteoy/Lobachevsky/blob/083866755dcbbbb4349e9176fa38ba22f3182edc/docs/N12_BREAKTHROUGH_B_DENOMINATOR_CANCELLATION.md

[R2] 原报告的有效位置，特别是 §4、§7、§10：
https://github.com/proffitteoy/Lobachevsky/blob/083866755dcbbbb4349e9176fa38ba22f3182edc/experiments/results/2026-09-23-n12/docs/N12_RESEARCH_2026-09-23.md

[R3] Sun–Zhou, *Fast converging irrational series for L(2,(d/·))*，arXiv:2506.01865v3，2025-07-14，Theorem 1.2(b)：
https://arxiv.org/html/2506.01865v3
本轮使用仓库固定的参数；没有将该文的特殊值公式记作本轮成果。

[R4] NIST DLMF §16.12，公式 16.12.2（Clausen 公式）：
https://dlmf.nist.gov/16.12#E2
相关 Legendre 超几何表示见 §14.3。访问日期 2026-09-23。经典工具本身不计作本轮创新。

本轮通过 GitHub 连接读取仓库，未修改远程仓库。原 README 指向的根目录报告路径返回 404；实际研究使用上述嵌套目录中的完整报告。证明、代码与结果均在此独立成果包中提供。
