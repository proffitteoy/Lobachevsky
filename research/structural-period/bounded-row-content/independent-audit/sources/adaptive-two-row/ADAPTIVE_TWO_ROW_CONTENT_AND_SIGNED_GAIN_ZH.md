# 原两行 Rodrigues 组合：一个真实的次指数改进与完整 Smith 预算

2026-10-02。固定偶数 $M\ge4$、固定原整数方向 $0\ne q\in\mathbb Z^{I_M}$。本稿研究实际完整有限和，不更换为 Pell 模型，不要求所有 $q$ 共用系数或子列。**没有证明原猜想，没有取得跨过原指数高度障碍的族。**

已得到两项可复核的全阶结论：

1. 固定本原组合 $(u,v)=(4,-3)$ 保留同一个原周期，完整有符号归一化余项比第一行真实多出 $1/m$；并给出该新族的真实内容理想和全地方证书。这个收益是次指数的，算术成本可能抵消它
2. 任意方向依赖两行组合的局部 Smith 内容、全局同余格指数、零分子核与非零分子投影理想有精确公式。完全饱和 Smith 内容把输出变成一个共同分式理想中的任意一对代数数；共同各向异性单位对完整证书严格不变。局部内容与“原误差仍小”之间缺少的费用因此可明确计算，不能免费拼接

第二项仅限制**完全饱和及共同缩放这两个机制**。它不是对所有部分饱和、相对单位选择或完整有符号相消的普遍否定。

## 1. 输入和同一个原关系

沿用已审的实际有限和，写

\[
A=A_{3m,m},\quad X=A_{3m-1,m},\quad B=B_{3m,m}(q),\quad Y=B_{3m-1,m}(q),
\]
\[
H=AY-XB,\qquad b=B/A,\qquad\gamma=H/A.
\]

令 $K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，$r=[K:\mathbb Q]$，$h=M/2$。每个实嵌入分别有真实级数 $\Xi_\sigma(q)$，以及

\[
E_\sigma=A\Xi_\sigma-\sigma B,\qquad
F_\sigma=X\Xi_\sigma-\sigma Y.
\]

唯一反证假设是 $\Xi_0(q)=0$。没有把其他 $\Xi_\sigma$ 置零，也没有把它们称为一个代数周期的 Galois 共轭。

对 $u,v\in\mathcal O_K$，允许依赖固定的 $q,m$，定义

\[
z=A'=uA+vX,\quad w=B'=uB+vY,\quad R_\sigma=\sigma u\,E_\sigma+\sigma v\,F_\sigma.
\tag{1}
\]

则每个嵌入都精确满足

\[
\sigma z\,\Xi_\sigma-\sigma w=R_\sigma,
\qquad b'=w/z=b+\frac{v\gamma}{uA+vX}\quad(z\ne0).
\tag{2}
\]

因此同一个原关系确实保留。要求 $(u,v)=\mathcal O_K$ 称为全局本原；最终必须另外检查 $z\ne0,w\ne0$。$w=0$ 的代数核向量不能充当范数反证。

新 Casoratian 稿已经证明，充分大 $m$ 时 $H\ne0$，并且

\[
X/A\to1/6,\quad F_\sigma/E_\sigma\to4/3,\quad
\sigma H\sim-\tfrac76 A E_\sigma.
\tag{3}
\]

以下恒等式在任意 $H\ne0$ 的阶数成立；渐近结论使用其充分大阶数范围。

## 2. 正向构造：$(4,-3)$ 的完整有符号误差提高一阶

### 2.1 原首个非零参数对全部嵌入相同

定义

\[
k_*=\min\{r<k\le r+h:U_q(k)\ne0\},\qquad s_*=k_*/h.
\tag{4}
\]

原正弦正交性保证该集合非空。区间中唯一可能的 $h$ 倍数为 $h$，而 $U_q(h)=0$，故 $s_*>0$ 且不是整数。任何嵌入都把非零代数数送到非零数，因此 (4) 不随 $\sigma$ 改变。

原完整余项首项为

\[
E_\sigma=c_\sigma(-1)^m m^{-s_*-1/2}\log m\,(27/256)^m(1+o(1)),
\tag{5}
\]

其中

\[
c_\sigma=\frac{\sqrt{3\pi/2}\,\sigma U_q(k_*)}
{h^2 12^{s_*}\Gamma(1-s_*)}\ne0.
\]

下面必须控制完整 $1/(1+u)$，不能仅把 $T$ 偷换成 $-V'$。

### 2.2 完整 $J/V$ 的一阶一致展开

记

\[
J_{n,L}(s)=\int_0^1\frac{u^{s-1}}{1+u}K_{n,L}(u)\,du,
\qquad T_{n,L}(s)=-\partial_sJ_{n,L}(s),
\]

以及原 Mellin 乘积 $V_{n,L}(s)$。固定非整数 $s>0$，在不碰整数的小复邻域内，原分部积分恒等式给

\[
\frac{(-1)^n f_s^{(n)}(u)}{n!}
=\frac{u^{s-n-1}}{1+u}\sum_{k=0}^n
\left(\frac{u}{1+u}\right)^k p_{n-k}(s),
\quad p_j(s)=\frac{\Gamma(j+1-s)}{\Gamma(1-s)\Gamma(j+1)}.
\]

当 $k\le n/2$，Gamma 比值的逐因子展开给

\[
\frac{p_{n-k}(s)}{p_n(s)}
=1+\frac{sk}{n}+O_s((k+1)^2/n^2).
\]

$k>n/2$ 的几何尾由 $u/(1+u)\le1/2$ 指数控制；参数邻域内的 $p_j/p_n$ 仅有多项式增长。求和后，统一于 $0\le u\le1$ 有

\[
\frac1{1+u}\sum_{k=0}^n\left(\frac{u}{1+u}\right)^k
\frac{p_{n-k}(s)}{p_n(s)}
=1+\frac{su}{n}+O_s(n^{-2}).
\tag{6}
\]

将 (6) 代入分部积分后的 Beta 积分。常数项给 $V$，$u$ 的均值是 $(L+s)/(L+n+s+1)$，故

\[
\frac{J_{n,L}(s)}{V_{n,L}(s)}
=1+\frac{s(L+s)}{n(L+n+s+1)}+O_s(n^{-2}).
\tag{7}
\]

这里复参数的积分绝对值与相应 Beta 积分之比在固定邻域有界；因此余项全纯一致，Cauchy 估计允许同阶参数求导。特别地，对 $n=3m$ 和 $n=3m-1$、$L=m$，两者均为

\[
J_{n,m}(s)/V_{n,m}(s)=1+s/(12m)+O_s(m^{-2}).
\tag{8}
\]

### 2.3 一个精确的带符号核恒等式

上述相消还可直接看见。置 $n=3m,L=m$，则

\[
4K_{n,L}(u)-3K_{n-1,L}(u)
=\frac1{(n-1)!}\frac{d^{n-1}}{du^{n-1}}
\left[\frac73(1-4u)u^{n+L-1}(1-u)^{n-1}\right].
\tag{8a}
\]

证明是先把第一项的第 $n$ 次导数提出一次；括号的倍率化为
$\frac4n[(n+L)(1-u)-nu]-3=\frac73(1-4u)$。
完整积分再分部积分 $n-1$ 次。其 Beta 主权重的均值是 $(m+s)/(4m+s)$，所以
$1-4\mathbb E(u)=-3s/(4m+s)$。对 (6) 的一阶修正，$\mathbb E[u(1-4u)]=O_s(m^{-1})$，因此该修正只贡献 $O_s(m^{-2})$。这独立解释了下面的非零 $1/m$ 首项；完整的 $1/(1+u)$ 仍在 (6) 内。

### 2.4 相邻比率与不会消失的新增首项

精确地

\[
\rho_m(s)=\frac{V_{3m-1,m}(s)}{V_{3m,m}(s)}
=\frac{4m+s}{3m-s}.
\]

由 (8) 及其导数，

\[
\frac{T_{3m-1,m}(s)}{T_{3m,m}(s)}
=\rho_m(s)-\rho'_m(s)\frac{J_{3m,m}(s)}{T_{3m,m}(s)}+O_s(m^{-2}),
\]

而 $J/T=(\log m+O_s(1))^{-1}$。所以

\[
\frac{T_{3m-1,m}(s)}{T_{3m,m}(s)}
=\frac43+\frac{7s}{9m}+O_s\bigl((m\log m)^{-1}\bigr).
\tag{9}
\]

在有限个原参数上求和，首个非零项是 $s_*$，其后项比它小 $O_{M,q}(m^{-1/h})$；将 (9) 作用于整个和，得到全部嵌入上的

\[
\boxed{\frac{F_\sigma}{E_\sigma}
=\frac43+\frac{7s_*}{9m}
+O_{M,q}\bigl((m\log m)^{-1}+m^{-1-1/h}\bigr).}
\tag{10}
\]

嵌入只有有限多个，常数可统一。

现在取

\[
z_*=4A-3X,\qquad w_*=4B-3Y,\qquad b_*=w_*/z_*.
\]

$(4,-3)$ 全局本原，而且

\[
z_*\sim\tfrac72 A>0,\qquad
R_{*,\sigma}=4E_\sigma-3F_\sigma
\sim-\frac{7s_*}{3m}E_\sigma.
\]

于是

\[
\boxed{\Xi_\sigma-\sigma b_*
\sim-\frac{2s_*}{3m}(\Xi_\sigma-\sigma b).}
\tag{11}
\]

因 $s_*>0$、$c_\sigma\ne0$，这个首项不会消失。在唯一反证假设 $\Xi_0=0$ 下，$w_*\ne0$ 对充分大 $m$ 成立。这个非零证明不需要其他嵌入上的周期为零。

**(11) 是正向的实际收益，但只有一个 $\log m$ 的高度余量，不改变 $4096^{-m}$ 的指数。** 不能据此声称越过已有指数障碍。

## 3. 任意两行候选的完整预算

对非零分式理想用乘法性延伸范数 $N$，可能为正有理数。定义实际输出内容

\[
\mathfrak c(u,v)=(z,w).
\]

由于 $z\ne0$，$\mathfrak c(u,v)$ 含 $(z)$，故

\[
\boxed{\mathfrak d(w/z)=(z)\mathfrak c(u,v)^{-1},\qquad
N\mathfrak d(w/z)=\frac{|Nz|}{N\mathfrak c(u,v)}.}
\tag{12}
\]

这是全部有限素理想分支的等式，不是坐标 gcd 或共同清分母。

令 $Q=\|q\|_1$。令 $\varepsilon_m,\varepsilon'_m$ 是原 R7 积分证书乘 $Q M/(4h^2)$ 后，分别对 $n=3m,3m-1,L=m$ 及参数集合 $s=k/h$（$r<k\le r+h$、$h\nmid k$）求和得到的有理上界，因此每个嵌入有 $|E_\sigma|\le\varepsilon_m$、$|F_\sigma|\le\varepsilon'_m$。置

\[
S_\sigma=|\sigma u|\varepsilon_m+|\sigma v|\varepsilon'_m,
\qquad C_q=M\|q\|_1/2.
\]

只假设 $\Xi_0=0$，若 $w\ne0$，则

\[
1\le N\mathfrak d(w/z)|N(w/z)|
\le\boxed{\mathcal B_m(u,v):=
\frac{S_0\prod_{\sigma\ne0}(C_q|\sigma z|+S_\sigma)}
{N\mathfrak c(u,v)}}.
\tag{13}
\]

$z$ 在指定嵌入上的小量没有被免费使用：它与 (12) 中的相同因子精确约掉，系数成本仍留在 $S_0$；其他嵌入的 $z,S_\sigma$ 全部留下。若有更锋利的**完整有符号**余项上界，可直接替换 $S_\sigma$，不能用三角界的失败否定该改进。

对固定族 $(4,-3)$，(10)–(11) 给出合法的更锋利渐近界

\[
|R_{*,\sigma}|\le C_{M,q}m^{-s_*-3/2}\log m\,(27/256)^m.
\tag{14}
\]

所以一个充分条件为同一子列上

\[
\log N\mathfrak c(4,-3)
>[(r-1)\log432-\log(256/27)]m
-(s_*+1+r/2)\log m+\log\log m+O_{M,q}(1),
\tag{15}
\]

其中 $O(1)$ 须由实际证书控制成严格余量。等价的归一化预算是

\[
D(b_*)<m\log4096+(s_*+1)\log m-\log\log m-O_{M,q}(1).
\tag{16}
\]

与第一行相比，解析部分只增加 $\log m$；$\mathfrak c(4,-3)$ 与 $(A,B)$ 是不同实际理想，不能搬用第一行的约消。

更精确地，若分别用真实首项的绝对值及同一个 $C_q$ 构造渐近上界，两者预算之比为

\[
\frac{7s_*}{3m}\left(\frac72\right)^{r-1}
\frac{N(A,B)}{N(4A-3X,4B-3Y)}(1+o(1)).
\tag{17}
\]

因此“新族的净证书较好”还要求 (17) 小于 1；未证明其一般 $M,q$ 渐近。本文不将真实解析改善偷换为已经支付后的算术胜利。

## 4. 局部 Smith 结构：任意本原行可以获得多少内容

写系数到输出的矩阵

\[
\mathsf M=\begin{pmatrix}A&X\\B&Y\end{pmatrix},\qquad\det\mathsf M=H,
\]

定义两个实际分式理想

\[
\mathfrak c=(A,X,B,Y),\qquad
\boxed{\mathfrak c_{\max}=(H)\mathfrak c^{-1}.}
\tag{18}
\]

对素理想 $\mathfrak p$ 取离散赋值，记

\[
\alpha=v_\mathfrak p(\mathfrak c),\quad
\beta=v_\mathfrak p(H)-\alpha.
\]

在 DVR 中先清分母再作 Smith 分解，局部初等因子为 $\pi^\alpha,\pi^\beta$，且 $\alpha\le\beta$。对任何局部本原系数行，输出内容指数 $t$ 满足

\[
\boxed{\alpha\le t\le\beta.}\tag{19}
\]

上端在每个局部都可达到：在 Smith 坐标取第二个基向量。**这不是一个短向量或低高度结论。**

给定任意分式理想 $I$，精确系数格为

\[
\Lambda_I=\{(u,v)\in\mathcal O_K^2:\mathsf M(u,v)^t\in I\oplus I\}.
\]

若 $t=v_\mathfrak p(I)$，局部指数是

\[
[\mathcal O_{K,\mathfrak p}^2:(\Lambda_I)_\mathfrak p]
=(N\mathfrak p)^{(t-\alpha)_++(t-\beta)_+}.
\]

故全局

\[
\boxed{[\mathcal O_K^2:\Lambda_I]
=\frac{N(I\cap\mathfrak c)}{N\mathfrak c}
\frac{N(I\cap\mathfrak c_{\max})}{N\mathfrak c_{\max}}.}
\tag{20}
\]

若某处 $t>\beta$，该格在该处没有本原行；这是精确局部阻碍。若各处 $t\le\beta$，各局部可本原满足。下面另论全局，不从局部一句话跳过去。

### 4.1 同时最大内容的全局本原存在性：仅存在，不付高度

这里确可用 CRT 消除全局相容疑问，无需理想主性。

令 $S=\{\mathfrak p:\beta_\mathfrak p>\alpha_\mathfrak p\}$，它有限。每个 $\mathfrak p\in S$ 选一条达到 $\beta_\mathfrak p$ 的局部本原行，并记录它模整理想幂 $\mathfrak p^{\beta-\alpha+1}$ 的两个坐标。这里通过 $\mathcal O_K/\mathfrak p^e\simeq\mathcal O_{K,\mathfrak p}/\mathfrak p^e\mathcal O_{K,\mathfrak p}$ 取代表；不要求 $\mathfrak p$ 是主理想，也不选择一个全局素元。先由 CRT 选一个**非零** $u\in\mathcal O_K$ 符合所有第一坐标条件。非零可通过在同余类中加一个非零模理想元素确保。

再令 $S'$ 为 $(u)$ 的素因子中不在 $S$ 的有限集合。由 CRT 选择 $v$，使其在 $S$ 上符合第二坐标条件，在每个 $\mathfrak p\in S'$ 上满足 $v\equiv1\pmod{\mathfrak p}$。于是 $u,v$ 在每个素理想处不同时可除，所以 $(u,v)=\mathcal O_K$。

在 $S$ 上，系数扰动的输出赋值至少为 $(\beta-\alpha+1)+\alpha=\beta+1$，保持内容恰为 $\beta$；在 $S$ 外，两个初等因子相同，任何本原行的内容都是 $\alpha=\beta$。因此

\[
\exists\,(u,v)\in\mathcal O_K^2,\quad (u,v)=\mathcal O_K,
\quad (uA+vX,uB+vY)=\mathfrak c_{\max}.
\tag{21}
\]

(21) 不保证 $w\ne0$，也不提供适用于 (13) 的任何大小界。CRT 的模理想以及第二次补同余均须支付；不能将其叫作“免费原始向量”。

## 5. 完全饱和定理：最大内容不附送原小误差

**定理。** 对实际两行矩阵，有

\[
\boxed{\mathsf M\Lambda_{\mathfrak c_{\max}}
=\mathfrak c_{\max}\oplus\mathfrak c_{\max}.}\tag{22}
\]

证明可以完全显式。任给 $z,w\in\mathfrak c_{\max}$，取

\[
\boxed{u=(Yz-Xw)/H,\qquad v=(Aw-Bz)/H.}\tag{23}
\]

因 $A,X,B,Y\in\mathfrak c$，而 $\mathfrak c\mathfrak c_{\max}=(H)$，(23) 属 $\mathcal O_K^2$，并精确送到 $(z,w)$。反向是定义。证毕。

必须区别：**(22) 的任意输出的逆像未必全局本原；(21) 单独证明存在某些本原逆像。** 后者也不使 (22) 中每对输出都成为合法候选。

在完全饱和族中，归一化对象就是 $w/z$。若 $\mathfrak c_{\max}=\lambda\mathfrak a$，则写 $z=\lambda z_0,w=\lambda w_0$ 后，

\[
\frac wz=\frac{w_0}{z_0},\qquad
\frac{|Nz|}{N(z,w)}=\frac{|Nz_0|}{N(z_0,w_0)}.
\tag{24}
\]

整个共同理想伸缩因子严格消失。若理想不主，保留 $\mathfrak a$ 即可；不准假设生成元存在。用有限理想类代表解释时，变化的共同尺度仍被 (24) 精确消掉，不能登记一次独立的指数约消收益。

更重要的是，(23) 的完整解析费用满足每个嵌入上的精确逆式

\[
\sigma u=\frac{X R_\sigma-\sigma z\,F_\sigma}{\sigma H},\qquad
\sigma v=\frac{\sigma z\,E_\sigma-A R_\sigma}{\sigma H},
\quad R_\sigma=\sigma z\,\Xi_\sigma-\sigma w.
\tag{25}
\]

完全饱和只给 $z,w$ 的理想条件，**不证明**右侧的 $R_\sigma$ 小。若某嵌入满足

\[
|R_\sigma|\ge2|\sigma z|\,|E_\sigma|/A,
\]

则由 (25)

\[
|\sigma v|\ge\frac{A|R_\sigma|}{2|\sigma H|}
\sim\frac37\frac{|R_\sigma|}{|E_\sigma|}.
\tag{26}
\]

特别，当该残差未指数小，而 $z$ 至多次指数时，系数必须支付约 $(256/27)^m$ 的指数大小。要免除这项费用，就须给出 $w/z$ 对原 $\Xi_\sigma$ 的新的实际逼近；这不是 Smith 正规形自动提供的。

这是一条作用于**原实际矩阵**的精确约化，不是另造一个 period 反模型。它不能反过来排除对原输入证明这种新逼近，也不能排除部分饱和的特殊收益。

## 6. 部分饱和：非零分子理想和零分子核的精确拆账

只知道 (20) 的格余体积，不足以宣称找到的短向量有 $w\ne0$。下面对实际矩阵算出这个问题，不将零核忽略。

令

\[
J_A=(A,X),\quad J_B=(B,Y),\quad K_0=(H)J_B^{-1}.
\]

对输出格 $L_I=\mathsf M\Lambda_I$，其 $w=0$ 核的第一坐标理想与第二坐标投影理想分别为

\[
\boxed{K_I=K_0\cap I,}\tag{27}
\]
\[
\boxed{J_I=J_B\cap I\cap\bigl[J_B(I+K_0)J_A^{-1}\bigr].}\tag{28}
\]

证明逐局部即可。写 $a=v(J_A)$、$j=v(J_B)$、$h_0=v(H)$、$k=h_0-j\ge a$。用整系数幺模换基使输出矩阵的两列为 $(c,\pi^j)^t$、$(\pi^k,0)^t$，其中 $\min(v(c),k)=a$。第二坐标是 $\pi^j s$。它可与第一坐标同时落入 $\pi^t$，当且仅当

\[
v(s)\ge\max\{0,t-j,\min(t,k)-a\}.
\]

所以其投影指数是

\[
\boxed{v(J_I)=\max\{j,t,j+\min(t,k)-a\},}\tag{29}
\]

核指数是 $\max(k,t)$。这恰为 (27)–(28)。对应的商映射在理想模意义下满射，故

\[
\boxed{N K_I\,N J_I=|NH|\,[\mathcal O_K^2:\Lambda_I].}\tag{30}
\]

这给实际系数格在零核与非零分子方向的完整体积拆分。任何 Minkowski、LLL 或单位平衡的存在论证，都要证明所选向量离开 $w=0$ 核，并支付 (13) 的系数大小；单凭总指数不能略去这两件事。

完全饱和时 $K_I=J_I=I=\mathfrak c_{\max}$，恢复 (22)。在中间层，(28) 还保留实际 $J_A,J_B,H$ 的算术信息；本稿**没有**证明它只能提供次线性内容收益，也没有证明存在获胜选择。

## 7. 单位、同余与旧定向舍入的准确比较

### 7.1 共同单位的证书严格不变

对任意 $\lambda\in K^\times$ 同时替换 $(u,v)$ 为 $(\lambda u,\lambda v)$，则 $z,w,R_\sigma,S_\sigma$ 在各嵌入同时乘 $\sigma\lambda$，内容理想乘 $(\lambda)$。因此只要使用同次齐次的诚实余项证书，就有

\[
\boxed{\mathcal B_m(\lambda u,\lambda v)=\mathcal B_m(u,v).}\tag{31}
\]

对单位，这不改变有限理想内容；更一般的共同缩放也由范数精确约消。故“先固定一行，再用各向异性单位缩小指定嵌入”不能改善它的完整范数证书。

### 7.2 相对单位另是一项实际选择问题

仅把 $u$ 或 $v$ 乘单位会改变射影行与 $R_\sigma$，(31) 不适用，故不能据此否定它。但若同时要求某个随 $m$ 变化的局部 kernel 同余：

- 所需剩余类未必在单位群的模理想像中
- 即使在像中，可用单位位于一个同余单位子群的陪集；其对数格覆盖常数随模理想变化
- 普通 Dirichlet 单位定理的固定域覆盖常数不能原样用于这些变动同余陪集

实际选择仍可成功，但应提交具体 $u,v$，重算 (13)、(20)、(28)，或者证明相应同余单位对数格的**带成本**估计。本稿没有将同余单位当作免费的可指定剩余类。

### 7.3 与旧单位舍入的不同之处

旧定向舍入通过“乘逆单位、整基舍入、乘回单位”的**非线性舍入**产生新分子，其指定误差从 $D^{-1}$ 改成 $D^{-r}$，剩下临界内容问题。其有益之处不等于共同单位缩放本身。原关系下出现有限舍入状态，也是针对那个具体舍入过程的结论。

这里研究的是原两行的**精确线性变换**。新增内容上限由实际 $H$ 给出；(22)、(25)、(28) 是该矩阵的精确算术与费用恒等式。没有用旧 Pell 例替换原 $B,Y$，也没有由旧临界反例直接宣布当前机制失败。

## 8. 与原加权 Type-I 的衔接

已读取固定提交的原报告 `GLOBAL_FILTER_RESULTS_ZH.md` §§2–3、6–7 与 `ERROR_SLOPE_RESULTS_ZH.md` 的完整和及整数预算段。原正核 Type-I 由共同多项式 $R$ 固定端点 $P_a(1)=q_a$；低矩矩阵为 $\operatorname{diag}(J_R(v))S_M$。正规性只解有限线性系统，最后的整数行/外幂预算另算。

本次两行组合在原完整尾积分中对应

\[
K_{3m,m}(t^h)\longmapsto uK_{3m,m}(t^h)+vK_{3m-1,m}(t^h).
\tag{32}
\]

在每个嵌入分别施加 $\sigma u,\sigma v$；(1)–(2) 直接保持同一个固定 $q$ 的周期。一般代数 $u,v$ 不再属于原报告“有理、非负标量核”的限定类别，所以不能套用那一类别的正核最优性来排除它。相反，也不能直接继承正核 Type-I 的全部低矩非零结论：带符号组合须按其实际低矩检查。

$(4,-3)$ 的 (11) 来自完成两个完整积分后的真实相消，正是原工作明确留下的合法方向；没有用总变差压掉这笔收益。若继续接 Type-I 提升，其低矩及清分母必须对新核计算；本稿的指定标量范数接口本身只需 (1)、(12)–(14) 与已证明的非零首项。

原工作已认识到“实逆矩阵有界不等于高度便宜”。当前更明确地算出了两行同余格的实际指数和零核投影；它们不是新的全输入无理性原理。

## 9. 对原大素数 Casoratian 结论的接入

原 $p>T_m=4hm+r$ 的本原性是 $(A,X)=\mathcal O_{K,\mathfrak p}$，且 $B,Y$ 局部整。任取全局本原 $(u,v)$，可扩成 $\operatorname{SL}_2(\mathcal O_K)$ 的系数矩阵：因 $(u,v)=\mathcal O_K$，存在 $c,d$ 使 $ud-vc=1$。第二输出行记 $(z_2,w_2)$，则

\[
z w_2-z_2 w=H,\qquad (z,z_2)=(A,X)=\mathcal O_{K,\mathfrak p}.
\]

由与原 Casoratian 证明相同的两种局部情形，

\[
\boxed{(z,w)=(z,H),\quad
 d_\mathfrak p(w/z)=d_\mathfrak p(H/z)\quad(p>T_m).}\tag{33}
\]

这里 $z,w,z_2,w_2$ 都局部整。于是新行与其自己的 $H/z$ 大素数等分母；不能把原 $H/A$ 的分母直接搬到 $H/z$。

对 $(4,-3)$，$H/z_*\sim-E_\sigma/3$，仍在所有嵌入按 (5) 衰减。因此

\[
D(H/z_*)\ge r\log(256/27)m+r(s_*+1/2)\log m-r\log\log m-O(1).
\]

若 (16) 要成功，新族仅在 $p\le T_m$ 上的差额

\[
\Delta_*=D(H/z_*)-D(b_*)
\]

必须支付

\[
\boxed{\Delta_*\ge [r\log(256/27)-\log4096]m
+[(r-1)s_*+r/2-1]\log m
-(r-1)\log\log m-O(1).}\tag{34}
\]

$r\ge4$ 时指数缺口仍为正。新的 $1/m$ 确实只把原全阶差额中的 $\log m$ 系数减少 1。未证明 (34) 的实际局部收益存在；也未证明其不存在。

## 10. 精确复算和结论边界

`python check_two_row.py` 独立按二项权重重建 $M=12$、$q=(1,0),(1,-2),(2,-1),(1,1)$、$1\le m\le7$ 的完整 $B,Y$。使用 $\mathbb Z[\sqrt3]=\mathcal O_K$、有理矩阵 HNF/Smith 运算，不计算任何未知周期。

实际通过：28 组完整饱和理想及格等式；168 组中间模理想的指数、分子投影及核体积等式；137 组本原候选的全部分支内容包含、真实分母范数等式及共同单位证书不变性。指数公式与独立的四维整数 Smith 不变量公式交叉核验，覆盖分歧及分裂分支而不以坐标 gcd 替代。

候选包括两原行、$(4,-3)$、一个相对单位方向及小盒搜索找到的部分完全饱和本原行。小盒没有找到者不记为不存在。所有所测试三角界 (13) 都未小于 1；这一有限事实不外推为渐近障碍。特别，三角界不体现 (11) 的真实相消，不能用它否定 (11)。

本稿的 (6)–(11) 是全阶解析证明；有限测试只审计实际有限和、理想与格公式。**证明：次指数有符号改善、精确内容/格/投影公式、完全饱和约化、共同单位不变性。开放：新族净内容比较、部分饱和的短本原非零行、带同余费用的相对单位选择及原指数缺口。**

## 来源与版本

输入主线标识为 `113a3354b5a32c24ad41f1199f60ead2c9394190`。通过只读 GitHub tree 接口核对该提交存在，并从该固定提交读取原 Type-I 报告；无远程写入。

- 原完整有限和及有理证书：本地 `../actual-projection-dynamics/sources/02-algebraic-approximation.md`、`03-rodrigues-family.md`
- 新 Casoratian 及大素数等分母：本地 `../scalar-content-recurrence/SCALAR_CASORATIAN_CONTENT_RECURRENCE_ZH.md`
- 旧定向舍入：本地 `../actual-projection-dynamics/sources/UNIT_ANISOTROPIC_DIRECTIONAL_PROJECTION_ZH.md`
- [原正核 Type-I 全文](https://github.com/proffitteoy/Lobachevsky/blob/113a3354b5a32c24ad41f1199f60ead2c9394190/history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md)，原字节副本在 `sources/`
- [原误差斜率和整数预算](https://github.com/proffitteoy/Lobachevsky/blob/113a3354b5a32c24ad41f1199f60ead2c9394190/history/submissions/2026-09-24/ERROR_SLOPE_RESULTS_ZH.md)，原字节副本在 `sources/`

本稿尚待独立审查，不把原包已审状态自动转移为本稿已审状态。
