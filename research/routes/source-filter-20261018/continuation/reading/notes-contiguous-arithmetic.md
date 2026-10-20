# 相邻 Cauchy 滤波器的精确逆像差与 N=12 外点整数

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-contiguous-arithmetic.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。以下是 notes-filter-arithmetic.md 的后续全阶恒等式。
始终使用同一个端点滤波器和相邻起点 $m,m+1$，没有换一个辅助家族。

## 1. 低频逆算子项为什么完全消失

沿用

$$
\rho_{m,M}=\sum_{j=0}^{M}a_{m,j}T_{m+2j}(2y-1),\qquad
P_{m,M}=\mathcal A_e^{-1}(\rho_{m,M}-1).
$$

令

$$
b_{m,j}=(-1)^m a_{m,j}
=\frac{(-1)^{M-j}(m+2j)(m+2j-M+\tfrac12)_{2M}}
 {4^M j!(M-j)!(m+j)_{M+1}},
\quad \sum_jb_{m,j}=1.
\tag{1}
$$


这里 $(u)_r$ 为上升阶乘。写

$$
S_t(y)=1+2\sum_{k=1}^tT_k(2y-1),\qquad
\mathcal A_e^{-1}(T_k(2y-1)-(-1)^k)
=2\sum_{t<k}\frac{(-1)^{k-1-t}}{2t+1}S_t.
$$

交换有限和，精确得到

$$
\boxed{
P_{m,M}=-2\sum_{t=0}^{m+2M-1}
\frac{(-1)^tS_t}{2t+1}
\sum_{\substack{0\le j\le M\\m+2j>t}}b_{m,j}.
}
\tag{2}
$$


当 $t<m$，内和恒为 $1$，与 $m,M$ 无关。因此相邻差

$$
J_{m,M}=P_{m,M}-P_{m+1,M}
$$

仅含 $S_m,\ldots,S_{m+2M}$，而没有任何 $S_0,\ldots,S_{m-1}$。
这是实际逆像中的精确消去，已经排除了给该差再支付整个低频 odd LCM 的必要。

## 2. 相邻参数的有限超几何求和证书

设 $k=m+2j$、$u=m+j$、$A=m+M+\tfrac12$，定义

$$
f_{m,j}=
-\frac{(M-j)(k+M+\tfrac12)(k+M+\tfrac32)u}
 {A\,k(k-M+\tfrac12)(u+M+1)}.
\tag{3}
$$

则有精确的部分和恒等式

$$
\boxed{
\sum_{i=0}^{j}(b_{m,i}-b_{m+1,i})
=f_{m,j}b_{m,j}\quad(0\le j\le M).
}
\tag{4}
$$


**证明。** 由 (1) 直接约上升阶乘，

$$
\frac{b_{m+1,j}}{b_{m,j}}
=\frac{k+1}{k}\frac{k+M+\tfrac12}{k-M+\tfrac12}
  \frac{u}{u+M+1},
\tag{5}
$$

$$
\frac{b_{m,j}}{b_{m,j-1}}
=-\frac{M-j+1}{j}\frac{k}{k-2}
\frac{(k+M-\tfrac32)(k+M-\tfrac12)}
 {(k-M-\tfrac32)(k-M-\tfrac12)}
\frac{u-1}{u+M}.
\tag{6}
$$

将 (3)、(5)、(6) 代入，可直接约为

$$
f_{m,j}
-f_{m,j-1}\frac{b_{m,j-1}}{b_{m,j}}
=1-\frac{b_{m+1,j}}{b_{m,j}}.
\tag{7}
$$

为把这一步的符号代数写明，清分母后的唯一恒等式是

$$
\begin{aligned}
0={}&(M-j)(k+M+\tfrac12)(k+M+\tfrac32)u\\
&+j(k-M-\tfrac12)(k-M+\tfrac12)(u+M+1)\\
&+A\bigl[k(k-M+\tfrac12)(u+M+1)
 -(k+1)(k+M+\tfrac12)u\bigr],
\end{aligned}
$$

它由 $u=m+j$、$k=m+2j$ 展开即得。
在 $j=0$ 时，(7) 省略前一项，仍然成立。
从 $j=0$ 到当前 $j$ 望远镜求和即得 (4)。
所有半整数分母均非零，故不需要排除额外整数参数。

## 3. 逆像差的全部 $2M+1$ 个系数

设

$$
\boxed{J_{m,M}(y)=\sum_{\ell=0}^{2M}\eta_\ell S_{m+\ell}(y).}
\tag{8}
$$

利用 (2)、(4)，其系数可完全写成以下两组有限乘积：

$$
\boxed{
\eta_{2j}
=\frac{(-1)^{m+M-j}
\prod_{l=1}^M((m+2j+\tfrac12)^2-l^2)}
 {4^M(m+M+\tfrac12)j!(M-j)!(m+j+1)_M},
\quad 0\le j\le M,
}
\tag{9}
$$

$$
\boxed{
\eta_{2j+1}
=\frac{(-1)^{m+M-j}
\prod_{l=1}^M((m+2j+\tfrac32)^2-l^2)}
 {4^M(m+M+\tfrac12)j!(M-j-1)!(m+j+1)_{M+1}},
\quad0\le j<M.
}
\tag{10}
$$


为核对从 (4) 到这里的归一化，偶、奇两组系数也分别等于

$$
\eta_{2j}=\frac{2(-1)^mb_{m,j}}{2k+1}
\frac{u(k+M+\tfrac12)}{Ak},\qquad
\eta_{2j+1}=-\frac{2(-1)^m f_{m,j}b_{m,j}}{2k+3}.
\tag{11}
$$

把 (1)、(3) 代入 (11)，中央因子 $k+\tfrac12$ 或 $k+\tfrac32$
分别取消，正好产生 (9)、(10) 的对称乘积。

$M=0$ 时只有 (9) 的空积项：

$$
J_{m,0}=\frac{2(-1)^m}{2m+1}S_m.
\tag{12}
$$

因此恢复了未滤波的原相邻恒等式。

## 4. 该差的完整小清整量

定义整数

$$
F_{m,M}=\binom{m+2M}{2M}\binom{2M}{M}
=\frac{(m+2M)!}{m!(M!)^2},
$$

$$
\boxed{
E_{m,M}
=2^{\max(0,2M-1)}
\operatorname{odd}\bigl((2m+2M+1)F_{m,M}\bigr).
}
\tag{13}
$$

则

$$
\boxed{E_{m,M}J_{m,M}\in\mathbb Z[y].}
\tag{14}
$$


**全部奇素数的证明。** 把 (9)、(10) 分别改写为

$$
\eta_{2j}
=\frac{(-1)^{m+M-j}}{4^MA}
\frac{\binom Mj}{\binom{m+j+M}{M}}
\binom{k-\tfrac12}{M}\binom{k+M+\tfrac12}{M},
\tag{15}
$$

$$
\eta_{2j+1}
=\frac{(-1)^{m+M-j}}{4^MA}
\frac{M\binom{M-1}{j}}
 {(M+1)\binom{m+j+M+1}{M+1}}
\binom{k+\tfrac12}{M}\binom{k+M+\tfrac32}{M}.
\tag{16}
$$

半整数二项式在每个奇素数处都整：对每个奇素数幂，分子为步长 $2$
的整数等差数列，其倍数个数至少为对应阶乘的倍数个数。
另外，严格的整数恒等式为

$$
F_{m,M}\frac{\binom Mj}{\binom{m+j+M}{M}}
=\binom{m+j}{j}\binom{m+2M}{M-j},
\tag{17}
$$

$$
F_{m,M}\frac{M\binom{M-1}{j}}
 {(M+1)\binom{m+j+M+1}{M+1}}
=\binom{m+j}{j}\binom{m+2M}{M-1-j}.
\tag{18}
$$

因此 $\operatorname{odd}((2m+2M+1)F_{m,M})$ 清整所有
$\eta_\ell$ 在全部奇素数处的分母。

**素数 $2$ 的证明。** 由 notes-filter-integrality.md，
每个实际 $P_{m,M}$ 的二进制分母指数至多 $2M-1$；
两项相减不增加该上界。$M=0$ 时两逆像本已在 $2$ 处整。
结合奇素数结论即得 (14)。这一步在单项式基中进行，不误把
较大的 $S_t$ 展开系数分母当作实际多项式分母。

当 $M/m\to\varepsilon>0$，由 Stirling 公式以及二项式的
二进制赋值至多 $O(\log(m+M))$，得到

$$
\boxed{
\lim\frac{\log E_{m,M}}m
=2\varepsilon\log2
 +(1+2\varepsilon)\log(1+2\varepsilon)
 -2\varepsilon\log\varepsilon.
}
\tag{19}
$$

因此该差的显示算术成本是

$$
2\varepsilon\log(1/\varepsilon)
+2(1+\log2)\varepsilon+O(\varepsilon^2)
$$

而没有一份来自 $O_{2m-1}$ 的常数基线成本。
若有需要，还可将 (13) 与同一个差由
$B_{m+2M+1,M}$ 清整的证书取最大公因子的较小证书。

## 5. N=12：最终归一化只需要一份 raw 清整量

令 $s=4/3$、$n=m+2M$，并写

$$
P_0=P_{m,M},\quad P_1=P_{m+1,M},\quad
v_i=P_i(s),\quad J=P_0-P_1.
$$

对 $m>M+\tfrac12$，外点全根定理保证 $v_0,v_1$ 异号，
因此 $J(s)\ne0$。实际正凸构造对应

$$
\boxed{
P=\frac{v_0P_1-v_1P_0}{v_1-v_0}
=v_0\frac{J}{J(s)}-P_0.
}
\tag{20}
$$


取

$$
B=B_{n+1,M},\quad V_0=BP_0\in\mathbb Z[y],\quad
U=\frac{E_{m,M}J}{\operatorname{content}(E_{m,M}J)}
\in\mathbb Z[y],
\tag{21}
$$

其中 content 为所有系数的正最大公因子，所以 $U$ primitive。
定义两个明确整数

$$
\boxed{
W=3^nU(4/3)\ne0,\qquad z=3^nV_0(4/3).
}
\tag{22}
$$

则

$$
\boxed{
P=\frac{zU-WV_0}{BW},\qquad
BW\,P\in\mathbb Z[y],\qquad
BW\,P/(4-3y)\in\mathbb Z[y].
}
\tag{23}
$$


**证明。** (20) 中 $J/J(s)=U/U(s)$，所以 (23) 只是通分。
整数分子在 $y=4/3$ 处为零；由 primitive 的 $4-3y$ 的 Gauss 引理，
其多项式商仍为整数系数。

这里 (13) 的清整量在比值 $J/J(s)$ 中完全消掉了；
它只帮助有效写出 primitive 多项式 $U$。
相邻差归一化的全部新素数精确地留在整数 $W$ 中。
因此不需要以原始 Cramer 上界重复支付第二份 $B$。

若 $G=zU-WV_0$，实际多项式最小 scalar 分母是

$$
H_P=\frac{B|W|}{\gcd(B|W|,\operatorname{content}(G))}.
\tag{24}
$$

最终原域辅助数为

$$
\beta(q_1,q_5)=
2(q_1+q_5)\int_0^1\frac{P(x^2)}{4-3x^2}dx+
\sqrt3(q_1-q_5)\int_0^1\frac{xP(x^2)}{4-3x^2}dx.
\tag{25}
$$

$H_PL_{2n}$ 清整两个有理系数；真实分母理想继续使用

$$
N\mathfrak d((a+b\sqrt3)/H_0)
=H_0^2/\gcd(H_0,a^2-3b^2)
$$

计算。以上各式始终是同一个相邻正凸辅助数。

## 6. 新整数 $W$ 的明确指数多项式形式

外点值具有精确式

$$
S_t(4/3)=\frac{3^{t+1}-3^{-t}}2.
$$

令 $c=\operatorname{content}(E_{m,M}J)$，由 (8) 得

$$
\boxed{
W=\frac{E_{m,M}}{2c}
\sum_{\ell=0}^{2M}\eta_\ell
\left(3^{2m+2M+\ell+1}-3^{2M-\ell}\right).
}
\tag{26}
$$

尽管右侧按有理系数书写，(22) 已证明它是整数；
全部 $\eta_\ell$ 由 (9)、(10) 的有限乘积给出。
因此这是一个 $2M+1$ 项、可直接审计的完整整数，而非未展开的大阶行列式。

$M=0$ 时 $U=(-1)^mS_m$，所以

$$
W=(-1)^m(3^{2m+1}-1)/2.
\tag{27}
$$

对 $M>0$，(26) 是该圆分型整数的明确推广。
本文尚未证明其所有新素数在最终 (25) 中有统一的抵扣；
在显示分母之外的简单素数处，准确的退款同余仍是
notes-filter-arithmetic.md 式 (30)—(32)。

相邻恒等式已经严格删除了重复支付 raw odd LCM 的成本，
并把剩余归一化归结到具体整数 (26)。
要关闭最终范数，还须对同一个 (25) 把其真实分母理想
与完整源的带符号误差作足够强的比较。

## 7. 一般 N：先取原始逆像的差，只保留一份 raw 分母

这一节使用 notes-general-filter.md 已经证明合法的同一个正凸构造。
本节始终记 $L_v=\operatorname{lcm}(1,\ldots,v)$、
$O_v=\operatorname{odd}(L_v)$；
不采用其他稿件中“奇数依次到 $2v-1$”的同名字母约定。
设原始起点为

$$
m=m+s_0<m+s_1<\cdots<m+s_h=m+\ell,
\quad s_0=0,\quad s_h=\ell.
$$

共享 $M$，设 $D=m+\ell+2M$。令

$$
F_i=P_{m+s_i,M}-P_{m,M}
=-\sum_{t=0}^{s_i-1}J_{m+t,M}\quad(1\le i\le h).
\tag{28}
$$

因此所有 $F_i$ 的 $S$-支撑都在
$[m,m+\ell+2M-1]$，不包含更低频率。

### 7.1 所有 moving 差的共同清整量

写 $w=\ell-1\ge0$，定义三个明确整数

$$
G=\frac{(m+w+2M)!}{m!(M!)^2w!},\qquad
R_w=\frac{L_{w+1}}{w+1},\qquad
A_*=\operatorname{lcm}_{0\le t\le w}(2m+2M+2t+1).
$$

其中 $G$ 为整数，$R_w$ 也是整数。令

$$
\boxed{
E_*=2^{\max(0,2M-1)}
\operatorname{odd}(G R_w A_*).
}
\tag{29}
$$

则

$$
E_*J_{m+t,M}\in\mathbb Z[y]\quad(0\le t\le w),
\qquad E_*F_i\in\mathbb Z[y]\quad(1\le i\le h).
\tag{30}
$$


**证明。** 对每个 $t$，与 (13) 的 $F_{m+t,M}$ 比较，

$$
\frac{G R_w}{F_{m+t,M}}
=\binom{m+t}{t}\binom{m+w+2M}{w-t}
\frac{R_w}{\binom wt}.
\tag{31}
$$

而

$$
(w+1)\binom wt=(t+1)\binom{w+1}{t+1}\mid L_{w+1}
$$

由 notes-filter-integrality.md 的逐素数层计数成立。
因此 $\binom wt\mid R_w$，(31) 为整数。
所以每个 (13) 的奇数部分都整除 (29)；
二进制部分则已共享同一 $2^{\max(0,2M-1)}$。
这证明 (30)，并未相乘 $\ell$ 个不同清整量。

为明确 (29) 在 moving 范围的全部成本，令 $v=w+1$、

$$
Q_*=\prod_{t=0}^{w}(2m+2M+2t+1).
$$

则

$$
A_*\mid \frac{Q_*}{\operatorname{odd}(v!)}\,O_v.
\tag{32}
$$

右侧为整数。对奇素数的每一层，长度 $v$、步长 $2$ 的区间含有的
倍数个数至少是 $\lfloor v/p^a\rfloor$；超过 $p^a>v$ 的各层，
只要 $A_*$ 有该层，就在 $Q_*$ 中至少出现一次。
这同时证明整性和 (32) 的整除。

例如以下显式上界可直接使用：

$$
\log A_*
\le v\log\frac{2e(2m+2M+2w+1)}v+\psi_o(v).
\tag{33}
$$

它由 $Q_*\le(2m+2M+2w+1)^v$、
$\operatorname{odd}(v!)\ge v!/2^v$ 及 $v!\ge(v/e)^v$ 得到。

若 $\ell=O_N(M+1)$、$M\le c_Nm$，Stirling 公式、(29)、(33) 给

$$
\boxed{
\log E_*=O_N\!\left(M\log\frac{m+M}{M+1}+M+\log(m+2)\right).
}
\tag{34}
$$

所有常数只依赖固定 $N$ 和显示带宽比例。
特别地 $M=\varepsilon m$ 时，右侧为
$O_N(\varepsilon\log(1/\varepsilon)m+\varepsilon m)+o(m)$，
没有一份 $O_{2m-1}$ 的常数基线。
因此这不是把固定 $\ell,M$ 的费用外推到 moving 范围。

### 7.2 原辅助数的精确重参数化

设固定 primitive 外点多项式 $\bar E$ 次数为 $h$。
取 $B=B_{D,M}$、$V_0=BP_{m,M}\in\mathbb Z[y]$；
令 $U_i\in\mathbb Z[y]$ 为与 $F_i$ 成比例的 primitive 整数多项式。
式 (30) 有效地给出了这些 $U_i$，并控制其高度。

选择一个共同的余式清整量 $T$，使

$$
r_0=T\,\operatorname{rem}_{\bar E}V_0\in\mathbb Z^h,\qquad
C_i=T\,\operatorname{rem}_{\bar E}U_i\in\mathbb Z^h.
$$

例如 $|\operatorname{lc}(\bar E)|^D$ 可以用作 $T$。
此处 $T$ 可随 $D$ 变化；固定的是外点多项式 $\bar E$。
令 $C=(C_1,\ldots,C_h)$。
已证明可逆的原 $h+1$ 阶仿射约束，等价于 $\delta=\det C\ne0$。
于是最终与原周期配对的同一个多项式恰为

$$
\boxed{
P=\frac1B\left(\sum_{i=1}^h U_i(C^{-1}r_0)_i-V_0\right).
}
\tag{35}
$$

因为其 $\bar E$-余式为零，而且它属于原始逆像的同一仿射空间，
唯一性保证它就是原正凸构造的负组合；没有改变原权重或误差。

由 Cramer 公式和 Gauss 引理，

$$
\boxed{
B|\delta|P,\qquad B|\delta|P/\bar E\in\mathbb Z[y].
}
\tag{36}
$$


与直接同时清整所有原始 $P_u$ 再求 $h+1$ 阶逆矩阵相比，
(35) 明确保证外点矩阵 $C$ 只由短差 $U_i$ 构成，
不再包含 $B$。完整 scalar 中只有一份 raw 清整量。
矩阵 $C$ 的全部新素数仍在 $\delta$ 中，有限处没有被遗漏。
若 $h=1$ 且相邻起点，(35) 正好是前文 (20)—(23)。
