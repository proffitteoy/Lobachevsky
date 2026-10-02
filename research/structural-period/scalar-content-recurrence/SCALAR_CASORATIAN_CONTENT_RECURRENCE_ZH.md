# 原 Rodrigues 标量内容：Casoratian 递推、精确理想传递与预算差额

2026-10-02。研究对象是固定偶数 $M\ge4$、固定原整数方向 $0\ne q\in\mathbb Z^{I_M}$ 的原完整有符号有限和。本文没有证明 Milnor 猜想，也没有得到原高度判据的获胜子列。新增结论是一个实际标量的精确降维及其全阶必要预算，不是全状态共同分母估计。

输入为已经复核的 `actual-projection-dynamics` 中原有限和、Jacobi 相邻递推及完整余项。该输入包所标基线为 `94fed8a6b46f5a982b58cf709dfa53c2b9529525`；本次任务收到的当前主线标识为 `240b4ba75996e05bf32afcfe8ffc8dc0bce8b4be`。本稿只读取本地冻结内容，不声称重新核对远端版本。独立审查见同目录 `INDEPENDENT_REVIEW_ZH.md`。

## 1. 对象与两个不同阈值

沿用

\[
h=M/2,\quad r=[K:\mathbb Q]=\varphi(M)/2,\quad
s_j(q)=\sum_{k=1}^{hj+r}\frac{U_q(k)}{k^2},
\]
\[
A_{n,L}=\sum_{j=0}^n\binom nj\binom{n+L+j}{n},\qquad
B_{n,L}=\sum_{j=0}^n\binom nj\binom{n+L+j}{n}s_{L+j}(q).
\]

为减少下标，置

\[
A_m=A_{3m,m},\quad X_m=A_{3m-1,m},\qquad
B_m=B_{3m,m},\quad Y_m=B_{3m-1,m},\quad b_m=B_m/A_m.
\]

定义本文的新实际标量

\[
\boxed{H_m=A_mY_m-X_mB_m,\qquad
\gamma_m=H_m/A_m=Y_m-X_mb_m.} \tag{1}
\]

**必须区分两个阈值：**

- $P_m=4m-1$（$m\ge2$）只用于证明整数对 $(A_m,X_m)$ 在 $p>P_m$ 处本原
- $T_m=4hm+r$ 是原 $B_m$ 的完整截断上界，$T'_m=h(4m-1)+r=T_m-h$ 是 $Y_m$ 的上界；只有到 $p>T_m$，才能同时无条件使用 $B_m,Y_m$ 的局部整性

本文的“原 $b_m$ 与 $\gamma_m$ 等分母”结论用的是 $p>T_m$，**不是** $p>P_m$。$m=1$ 的本原性直接初始化；不定义 $m=0$ 的负阶相邻状态。

对素理想 $\mathfrak p$ 取归一化离散赋值 $v_{\mathfrak p}$，记

\[
d_{\mathfrak p}(z)=\max\{0,-v_{\mathfrak p}(z)\},\qquad
D(z)=\log N\mathfrak d(z)=\sum_{\mathfrak p}d_{\mathfrak p}(z)\log N\mathfrak p.
\]

这里 $D$ 仅指真实分母理想的对数，不是 Weil 高度，也不是某个共同清分母。

## 2. 已证明：对角齐次块有可望远镜相乘的行列式

原递推的 $n$ 步齐次矩阵为

\[
N(n,L)=\begin{pmatrix}(3b+c)/a&-d/a\\1&0\end{pmatrix},
\]

其中 $a,b,c,d$ 与输入稿式 (2.1) 相同。$L$ 步齐次矩阵可约为

\[
C(n,L)=\begin{pmatrix}
\frac{L^2+4Ln+L+5n^2+2n}{(L+2n)(L+n+1)}&
-\frac{n(L+n)}{(L+2n)(L+n+1)}\\
\frac n{L+2n}&-\frac{L+n}{L+2n}
\end{pmatrix}.
\]

令

\[
D_m=C(3m+3,m)N(3m+2,m)N(3m+1,m)N(3m,m).
\tag{2}
\]

直接相乘得到

\[
\boxed{\det D_m=-\frac m{m+1}.} \tag{3}
\]

可以先计算

\[
\det N(n,L)=\frac{n(n+L)(2n+L+2)}{(n+1)(n+L+1)(2n+L)},\quad
\det C(n,L)=-\frac{(n+L)(2n+L+1)}{(n+L+1)(2n+L)},
\]

再代入 (2) 即见完全约消。矩阵 $D_m$ 四个约分后的条目分母均整除

\[
21(m+1)(2m+1)(3m+1)(3m+2)(4m+1)(4m+3).
\tag{4}
\]

这并不从行列式公式单独推出；它由条目的有理恒等式约分得到，完整条目与符号恒等式复算保存在 `exact-checks.json`。

### 2.1 实际归一化整数对的局部本原性

初向量是 $(A_1,X_1)=(129,25)$。若 $m\ge2$、$p>4m-1$，则对所有 $1\le t<m$，(4) 的分母和 $\det D_t$ 都是 $p$ 单位。因此

\[
D_t\in\operatorname{GL}_2(\mathbb Z_p),\qquad
\boxed{(A_m,X_m)\mathbb Z_p=\mathbb Z_p.}\tag{5}
\]

该结论延伸到每个 $\mathcal O_{K,\mathfrak p}$，不需要假设 $p$ 分裂。

还可给出显式 Bézout 证书：取 $x_1=(98,19)^t$，并令 $x_{m+1}=D_mx_m$。因为 $129\cdot19-25\cdot98=1$，

\[
\det((A_m,X_m)^t,x_m)=\frac{(-1)^{m-1}}m.
\]

所以 $(-1)^{m-1}m(x_{m,2}A_m-x_{m,1}X_m)=1$；证书分母的素数仍位于上述小阈值内。

## 3. 已证明：完整标量 Casoratian 的一阶强迫递推

定义完全可计算的 $n$ 步强迫量

\[
g(n,L)=-\frac{2b}{ah^2}\sum_{v=1}^h U_q(r+v)W'_{n,L}((r+v)/h),
\quad W_{n,L}=(-1)^LV_{n,L}.
\tag{6}
\]

此处 $V$ 是原 Mellin 乘积，导数由有理运算计算，完整 $1/(1+u)$ 产生的强迫没有被删除。

写 $e_1=(1,0)^t$，$n=3m$，$N_j=N(n+j,m)$，$C_3=C(n+3,m)$，$g_j=g(n+j,m)$。实际对角强迫向量为

\[
f_m=C_3(N_2N_1e_1g_0+N_2e_1g_1+e_1g_2)
+e_1\frac{3m+4}{7m+8}g_3.\tag{7}
\]

因此

\[
\binom{A_{m+1}}{X_{m+1}}=D_m\binom{A_m}{X_m},\qquad
\binom{B_{m+1}}{Y_{m+1}}=D_m\binom{B_m}{Y_m}+f_m.
\]

取行列式得

\[
\boxed{H_{m+1}=-\frac m{m+1}H_m+K_m,\quad
K_m=\det\left(\binom{A_{m+1}}{X_{m+1}},f_m\right).}\tag{8}
\]

于是精确地

\[
\boxed{(-1)^m mH_m=-H_1+
\sum_{t=1}^{m-1}(-1)^{t+1}(t+1)K_t.}\tag{9}
\]

初值也由完整有限和明确给出：

\[
H_1=287s_1+798s_2-210s_3-875s_4.
\]

(8)–(9) 是固定任意 $M,q$ 的实际标量递推，不含未知周期。它没有把 $H_m$ 的素理想赋值等同于各项赋值的最小值：右侧有符号和仍须完整相加。

## 4. 已证明：所有 $p>T_m$ 的真实标量内容完全转移到 $H_m$

**定理。** 对每个 $m\ge1$、每个 $p>T_m$ 和每个 $\mathfrak p\mid p$，

\[
\boxed{(A_m,B_m)\mathcal O_{K,\mathfrak p}
=(A_m,H_m)\mathcal O_{K,\mathfrak p}.}\tag{10}
\]

证明：$B_m,Y_m$ 均局部整；(5) 保证 $A_m$、$X_m$ 至少一个是单位。若 $A_m$ 是单位，两边都是整环。否则 $X_m$ 是单位，而
$H_m=A_mY_m-X_mB_m$ 给出同一生成理想。证毕。

若 $a=v_{\mathfrak p}(A_m)$，(10) 等价于

\[
\boxed{d_{\mathfrak p}(b_m)
=a-\min\{a,v_{\mathfrak p}(H_m)\}
=d_{\mathfrak p}(\gamma_m).}\tag{11}
\]

因此它处理的是完整标量 $B_m/A_m$ 的所有大归一化素数及全部素理想分支；并非全状态内容或坐标 gcd。

设原 $B_m$ 的互素分子、分母理想为 $\mathfrak a(B_m),\mathfrak d(B_m)$，则归一化约消

\[
\mathfrak C_m=\mathfrak a(B_m)+A_m\mathcal O_K
\]

满足 $D(b_m)=D(B_m)+r\log A_m-\log N\mathfrak C_m$。在 $p>T_m$ 的部分，$\mathfrak C_m$ 正好是 $(A_m,H_m)$ 的该部分。没有把 $\gcd(A_m,NB_m)$ 当作这个理想。

### 4.1 不分解大归一化因子的精确复算

令 $A_m^{>T}$ 是从 $A_m$ 中除尽所有 $p\le T_m$ 的幂所得整数。取任一仅含这些小素数的 $d$，使 $dB_m,dH_m$ 整。则

\[
\boxed{(A_m^{>T},dB_m)=(A_m^{>T},dH_m)}\tag{12}
\]

是全局整理想的等式，可直接对两个生成矩阵作整基 HNF 核验，不必分解 $A_m^{>T}$。这也是附带检查采用的对象。

## 5. 已证明：$\gamma_m$ 的所有嵌入都小，但并非由传播原零关系得到

每个嵌入分别定义真实级数 $\Xi_\sigma(q)$。令

\[
E_{m,\sigma}=A_m\Xi_\sigma-\sigma B_m,\qquad
E'_{m,\sigma}=X_m\Xi_\sigma-\sigma Y_m.
\]

恒等式 (1) 在每个嵌入给出

\[
\sigma H_m=X_mE_{m,\sigma}-A_mE'_{m,\sigma}.\tag{13}
\]

未知周期在这个有限代数差分中消掉了；这里不假设任何 $\Xi_\sigma=0$。

原系数积分还给

\[
X_m=[z^{3m-1}](1+z)^{4m-1}(2+z)^{3m-1}.
\]

与 $A_m$ 的被积式之比是 $z/((1+z)(2+z))$；原唯一主鞍点 $z=1$ 因而给 $X_m/A_m\to1/6$。另一方面，精确 Mellin 比率

\[
\frac{V_{3m-1,m}(s)}{V_{3m,m}(s)}=\frac{4m+s}{3m-s}
\]

趋于 $4/3$。对 $s$ 微分的修正项是低阶项；结合已审的 $T=-V'+O(|V|\log m/m)$，得 $E'_{m,\sigma}/E_{m,\sigma}\to4/3$。

令 $k_*=\min\{r<k\le r+h:U_q(k)\ne0\}$，$s_*=k_*/h$。它对全部嵌入相同，因为嵌入将非零代数数仍送到非零数。原余项首项遂给

\[
\boxed{\sigma H_m\sim-\frac76 A_mE_{m,\sigma},\qquad
\sigma\gamma_m\sim-\frac76E_{m,\sigma}.}\tag{14}
\]

更明确地，

\[
\sigma\gamma_m\sim
-\frac76(-1)^m
\frac{\sqrt{3\pi/2}\,\sigma U_q(k_*)}{h^2 12^{s_*}\Gamma(1-s_*)}
 m^{-s_*-1/2}\log m\,(27/256)^m.\tag{15}
\]

首项常数非零。因此 $H_m,\gamma_m$ 对充分大 $m$ 非零，且 $H_m$ 的每个嵌入的指数增长率为 $(729/16)^m$。

由真实分母范数的整数性
$N\mathfrak d(\gamma_m)|N\gamma_m|\ge1$，严格推出

\[
\boxed{D(\gamma_m)\ge
r\log(256/27)m+r(s_*+1/2)\log m-r\log\log m-O_{M,q}(1).}\tag{16}
\]

这个全阶下界已证明。它本身不证明原猜想；$\gamma_m$ 消去了目标周期，不能把它偷换成具有同一非零目标的逼近族。

## 6. 条件性预算：原 $b_m$ 单误差证书必须支付的小素数差额

由 (11)，精确的差额

\[
\boxed{\Delta_m=D(\gamma_m)-D(b_m)
=\sum_{p\le T_m}\sum_{\mathfrak p\mid p}
\bigl(d_{\mathfrak p}(\gamma_m)-d_{\mathfrak p}(b_m)\bigr)\log N\mathfrak p}\tag{17}
\]

只在原截断内的素数上发生。若某子列要达到原指定关系、其他嵌入仅作有界估计时所用的指数预算

\[
D(b_m)\le m\log4096+o(m),\tag{18}
\]

则必须在同一子列上满足

\[
\boxed{\Delta_m\ge
\bigl[r\log(256/27)-\log4096\bigr]m+o(m).}\tag{19}
\]

当 $r\ge4$ 时，方括号为正；$r=4$ 时约为 $0.6796$。这是该原 $b_m$ 单误差证书的新必要局部差额，并非原猜想的必要条件，更不是所有辅助族的不可能性结论。如果另外证明了更多周期零嵌入或使用了不同辅助数，必须重新计算其预算。

### 6.1 差额的正部来自哪里：逐分支精确等式

由 $\gamma_m=Y_m-X_mb_m$ 且 $X_m\in\mathbb Z$，对每个有限素理想有

\[
\boxed{\bigl(d_{\mathfrak p}(\gamma_m)-d_{\mathfrak p}(b_m)\bigr)_+
=\bigl(d_{\mathfrak p}(Y_m)-d_{\mathfrak p}(b_m)\bigr)_+.}\tag{20}
\]

若 $Y_m$ 极点严格深于 $b_m$，它也严格深于 $X_mb_m$，故在差中占主导；反之差的极点不会深于 $b_m$。这证明 (20)，没有“首项大概不相消”的假设。

因此正部事实上仅支持在 $p\le T'_m$。若要满足 (19)，原相邻完整和 $Y_m$ 必须具有一笔线性规模、而原归一化 $b_m$ 已经消掉的分母成本。任何负差额还会额外增加所需正部。现在尚未证明该正部为 $o(m)$，也未证明它能达到要求。

### 6.2 已验证的真实反例：逐素理想非正性是假的

取原 $M=12,q=(1,0),m=7$。此时

\[
P_m=27,\quad T_m=170,\quad T'_m=164,\quad p=137.
\]

$137>T_m/2$，所以完整和的 $137^2$ 清分母后模 $137^2$ 只有 $k=137$ 这一项。它在两个相邻和中都出现，起始尾下标为 $J=16$，且 $U_q(137)=u_5=1$。定义原两个完整尾权重

\[
W=\sum_{j=16}^{21}\binom{21}j\binom{28+j}{21},\quad
W'=\sum_{j=16}^{20}\binom{20}j\binom{27+j}{20}.
\]

精确整数运算给

\[
A_7\equiv32,\ X_7\equiv14\pmod{137},
\]
\[
W\equiv16851=137\cdot123\pmod{137^2},\qquad
W'\equiv5864\equiv110\pmod{137}.
\]

因此在每个 $\mathfrak p\mid137$，

\[
v_{\mathfrak p}(B_7)=-1,\quad
v_{\mathfrak p}(Y_7)=-2,\quad
v_{\mathfrak p}(b_7)=-1,\quad
v_{\mathfrak p}(\gamma_7)=-2.
\]

这个素数在 $\mathbb Q(\sqrt3)$ 中惰性，$N\mathfrak p=137^2$，故该处对 $\Delta_7$ 的贡献是 $2\log137>0$。实际完整理想计算给

\[
\frac{N\mathfrak d(\gamma_7)}{N\mathfrak d(b_7)}
=\frac{18769}{192825891368302500},
\]

总差额仍为负。这个例子反驳“每个局部差额都非正”，既不反驳 (11)（137 小于170），也不证明正部能按阶数线性增长。

## 7. 严格限定的结构性障碍：可逆传递不自动给标量内容高度

(3)–(5) 控制整数二向量本原性，却不能直接控制 $(A_m,B_m)$。其原因可在**同一原传递的齐次子系统**精确展示：将强迫状态置零，取 $B_m=A_m,Y_m=X_m$，则 $H_m=0$，全部 $A_m$ 可被标量归一化消掉；另取 $B_1=98,Y_1=19$ 并按同一 $D_m$ 推进，则 $H_m=(-1)^{m-1}/m$，所有 $p>T_m$ 处的归一化内容为单位。二者使用同样传递系数和行列式结构。

这两个输入**不是原 Rodrigues 完整和**，不满足本稿实际 $W,W'$ 初值，不能作为原路线的反例。它们只证明：若论证仅使用有限维性、系数分母支持与可逆性，而丢失实际强迫与初值，则不会决定标量内容的指数级约消。

原输入已经由 (8)–(9) 把缺失信息定位到一个实际完整标量强迫和。依然需要对这个和及 (20) 的实际约消证明随阶数、随移动素数统一的估计。既没有诉诸未知周期系数的有理性定理，也没有在未检查假设的情况下套用子空间定理。

## 8. 证明、条件、测试、开放项的分界

**已证明：** (3)–(5) 本原与 Bézout 证书；(8)–(12) 实际 Casoratian 递推和全部大素数分支理想等式；(14)–(17) 无零关系假设的全嵌入渐近及真实分母下界；(20) 正局部差额等式。

**条件推论：** 若原 $b_m$ 证书有子列达到 (18)，则同一子列必须满足 (19)。没有声称这样的子列存在。

**精确测试：** `python check_scalar_content.py` 使用有理数、实圆分整基乘法矩阵和 HNF。11 个偶数 $M=4,6,\ldots,24$，31 个固定方向配置（含一维域的重复检查）、$m=1,\ldots,7$，完成217次全分支大素数理想等式、217次真实分母差支持、217次望远镜和检查；其中186次相邻对角强迫和186次标量递推对拍。另核对100阶归一化整数对的素数支持，并符号验证 (3)–(4)。有限检查仅审计实现及恒等式，不推断渐近约消密度。未近似任何未知周期。

**仍开放：** 对固定任意 $M,q$，证明 (20) 的正部是次线性，或证明足以满足 (19) 的实际正差额及同时成立的其余全素数成本。137例说明逐分支的简单符号论证行不通；它没有回答总量问题。原猜想仍未证明。
