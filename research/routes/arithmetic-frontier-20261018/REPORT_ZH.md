# 半周期整体导数族：完整局部界、无限非零与平方证书障碍

2026-10-18。本稿为本地数学推导。主猜想未证明；不修改 MAIN 或 BLOCKER。
对象来自[既存半周期整体导数族](../dense-budget-20261015/REPORT_ZH.md#2-半周期导数族消去一次周期的合法变化)，没有把旧自然矩阵改名。
本次补齐这族的全部有限处界和一个真实无限非零子列，并证明其平方情形的一套完整证书无法靠调参获胜。
最后给出直接半周期 Gram 压缩的精确容量限制。以下障碍均有限定对象；没有给实际行列式的实下界。

## 1. 固定对象及真正使用的关系

固定偶数 $M\ge4$、$L=M/2$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$、$r=[K:\mathbb Q]$，以及固定非零整数 primitive 方向 $q$。
令 $U(k)$、$\xi_q=\sum_{k\ge1}U(k)/k^2$ 沿用 MAIN，故 $U(k+L)=-U(k)$。
记 $H_2(t)=\sum_{k=1}^tU(k)/k^2$。仅在指定实嵌入反设 $\xi_q=0$。

取固定正整数 $A,B,C,s$，要求

$$
A\ge sB+2C,\qquad a=An,\quad b=Bn,\quad d=Cn.
\tag{1.1}
$$

使用原已存构造

$$
f_n(t)=(-1)^{sb}\frac{L^a a!}{(b!)^s}
\frac{\prod_{i=1}^b(t-i)^s}{\prod_{j=0}^a(t+Lj)},
\qquad w_j=\binom aj\binom{Lj+b}{b}^{s}.
\tag{1.2}
$$

对 $\deg P\le2d-2$，完整导数而非 $f_n'P$ 给出

$$
\sum_{k\ge1}U(k)(f_nP)'(k)
=F_n(P)-\xi_q\mathcal C_n(P),
\quad F_n(P)=\sum_{j=0}^aw_jH_2(Lj)P(-Lj),
\quad\mathcal C_n(P)=\sum_{j=0}^aw_jP(-Lj).
\tag{1.3}
$$

令 $\mathsf B_n=(F_n(t^{i+j}))_{0\le i,j<d}$，
$J_n=\det\mathsf B_n/\prod_{i<d}(i!)^2$。
这等于 falling-binomial 基 $p_i(t)=\binom ti$ 中的完整行列式。
周期系数矩阵 $(\mathcal C_n(p_ip_j))$ 正定：它是正权节点 $-Lj$ 上的 Gram 矩阵，节点数 $a+1\ge d$。
所以没有杀掉原周期。

下面的有限处结论及无限非零结论均不使用 $\xi_q=0$。
关系只在指定实处把 $F_n$ 与 (1.3) 左侧对齐；其他嵌入保留各自原周期。

## 2. 全素数费用与 rank-one 精确展开

由 $\ell_{La}=\operatorname{lcm}(1,\ldots,La)$ 及整数点的整值多项式性质，

$$
\ell_{La}^{2}F_n(p_ip_j)\in\mathcal O_K,
\qquad \ell_{La}^{2d}J_n\in\mathcal O_K.
\tag{2.1}
$$

它涵盖全部分歧素数；$p>La$ 的各处均整。以下加强 (2.1)，而不遗漏其余素数。

因为 $H_2(0)=0$，Cauchy–Binet 给出无需周期假设的精确式

$$
J_n=\frac1{\prod_{i<d}(i!)^2}
\sum_{1\le j_1<\cdots<j_d\le a}
\prod_{\mu=1}^d[w_{j_\mu}H_2(Lj_\mu)]
\prod_{\mu<\nu}L^2(j_\nu-j_\mu)^2.
\tag{2.2}
$$

固定 $p\nmid L$，要求 $p^2>La+b$。所有赋值规范化为 $v_{\mathfrak p}(p)=1$。
按正节点 $1\le j\le a$ 的 $j\bmod p$ 分组。对出现的剩余类 $\rho\in\{0,\ldots,p-1\}$，令

$$
\begin{split}
\kappa_\rho={}&\lfloor a/p\rfloor-\lfloor(a-\rho)/p\rfloor\\
&+s\bigl(\lfloor(L\rho+b)/p\rfloor-\lfloor L\rho/p\rfloor-\lfloor b/p\rfloor\bigr),\\
r_\rho={}&\#\{1\le j\le a:j\equiv\rho\pmod p\}.
\end{split}
\tag{2.3}
$$

Legendre 公式给 $v_p(w_j)=\kappa_\rho$；两组 floor 差分别是 $0$ 或 $1$，故 $0\le\kappa_\rho\le s+1$。
所有 $H_2(Lj)$ 的赋值至少为 $-2$。
同类中选 $m_\rho$ 个节点时，Vandermonde 平方至少贡献 $m_\rho(m_\rho-1)$ 个 $p$。
故 (2.2) 的每一项都受下式控制，求和不会降低赋值：

$$
\boxed{
v_{\mathfrak p}(J_n)\ge\beta_p=
\min_{\substack{\sum_\rho m_\rho=d\\0\le m_\rho\le r_\rho}}
\sum_\rho[m_\rho^2+(\kappa_\rho-3)m_\rho]
-2\sum_{i<d}v_p(i!).}
\tag{2.4}
$$

这是全部 mixed terms 的界。相对于全周期双极点族，rank cap 是每节点一维，且 $\binom aj$ 在 $\kappa$ 中只出现一次。
特别地，不能照搬旧族每节点二维的容量。

定义粗界 $\beta_p^{\rm coarse}=-2d\lfloor\log_p(La)\rfloor$。
当 (2.4) 适用时取 $\widehat\beta_p=\max(\beta_p,\beta_p^{\rm coarse})$，否则取粗界。
于是同一个明确有理数

$$
T_n=\prod_{p\le La}p^{-\widehat\beta_p}
\quad\text{满足}\quad T_nJ_n\in\mathcal O_K.
\tag{2.5}
$$

正的下界允许除去已证公因子，故 $T_n$ 不必是整数。
固定 $p\mid L$ 及 $p\le\sqrt{La+b}$ 的粗费用合计为 $O(n^{3/2}\log n)=o(n^2)$。
这里保留了所有有限处，并按同一 $J_n$ 作 factorial 规范化。

## 3. 一个真实无限非零子列

令 $\ell=\min\{1\le k<L:U(k)\ne0\}$。非零 primitive 方向保证它存在。
除 (1.1) 外假设

$$
(\ell+1)C+\ell B/L<A.
\tag{3.1}
$$

**定理 1。** 对所有充分大的素数 $p\equiv1\pmod{M(A-C)}$，排除 $U(\ell)$ 的固定非零范数所涉及的有限素数，令

$$
n=\frac{\ell(p-1)}{L(A-C)}.
\tag{3.2}
$$

则 $n$ 是正整数，并且每个 $\mathfrak p\mid p$ 满足

$$
v_{\mathfrak p}(J_n)=-2d.
\tag{3.3}
$$

**证明。** (3.1) 蕴含 $A>(\ell+1)C$。因 $L\ge\ell+1$，有 $L(A-C)>\ell A$，故 $p>a\ge b,d$。
同一不等式还给
$La+b=\ell(LA+B)(p-1)/(L(A-C))<(\ell+1)(p-1)$。
所以 $La<p^2$；$p\equiv1\pmod M$ 给 $U(hp)=U(h)$。

由 $\ell p=L(A-C)n+\ell$，恰有 $d$ 个节点的截断包含首个活跃倍数 $\ell p$，即
$j=(A-C)n+1,\ldots,An$。其他节点在乘 $p^2$ 后为零。
活跃节点满足 $Lj>\ell p$ 且 $Lj+b<(\ell+1)p$。
因 $p>a,b$，$\binom aj$ 为单位；区间 $(Lj,Lj+b]$ 没有 $p$ 倍数，故 $w_j$ 均为单位。
于是

$$
p^2\mathsf B_n\equiv\frac{U(\ell)}{\ell^2}
\sum_{j=(A-C)n+1}^{An}w_j
\bigl((-Lj)^i\bigr)_{i<d}\bigl((-Lj)^i\bigr)_{i<d}^{\mathsf T}
\pmod{\mathfrak p}.
\tag{3.4}
$$

这是恰好 $d$ 个互异节点的方形 Vandermonde Gram，全部权重为单位，因而行列式为单位。
$p>d$ 使 factorial 规范化不变，得到 (3.3)。Dirichlet 定理给该固定剩余类无限素数。证毕。

例如 $M=12,(A,B,C,s)=(4,1,1,2),\ell=1$，可取 $p\equiv1\pmod{36}$、$n=(p-1)/18$。
最小示例 $p=37,n=2$ 的实际完整矩阵精确复算见 [check.py](check.py)。
这是非零子列；单个素数贡献仍只有 $O(n\log n)$，不能代替完整二次费用。

## 4. 平方情形的完整证书不可能靠调参获胜

现在固定 $s=2$，故 $A\ge2B+2C$。本节只排除 (2.5) 的整数化与下述仿射轮廓／sech 实界的组合。
定义该证书每嵌入的清除费用 $E_n=\log T_n=-\sum_{p\le La}\widehat\beta_p\log p$。

**定理 2。** 对全部这些固定参数，

$$
\liminf_{n\to\infty}\frac{E_n}{n^2}\ge(M-3)AC.
\tag{4.1}
$$

**证明。** 对 $p\nmid L,p^2>La+b$：

1. 若 $p\le a$，写 $d=hp+v$、$0\le v<p$。给 $v$ 个类分配 $h+1$ 个节点，其余分配 $h$。
   该分配满足 rank cap：令 $k=\lfloor a/p\rfloor\ge1$，所有正节点类至少有 $k$ 个节点；
   $d\le a/2$ 保证需要的 $h+1\le k$（$k=1$ 时 $h=0$；$k\ge2$ 时直接由 $d\le a/2$ 得到）。
   因 $\kappa_\rho\le3$，代入优化式、扣去 $2\sum_{i<d}v_p(i!)=ph(h-1)+2hv$，得
   $\beta_p\le ph^2+(2h+1)v-ph(h-1)-2hv=d$。
2. 若 $a<p\le La$，所有正节点属于不同类，$p>b,d$，故 $\kappa_j\in\{0,2\}$。
   $\kappa_j=2$ 只能发生在 $Lj<hp\le Lj+b$。因 $p>a$、$b<a$，可能的倍数至多 $h=1,\ldots,L$。
   每个倍数排除至多 $\lfloor b/L\rfloor+1$ 个节点，故至少 $a-b-L$ 个节点满足 $\kappa_j=0$。
   对充分大 $n$，$a-b-d\ge a/2\ge L$，所以至少有 $d$ 个这样的节点。
   选它们各一次给 $\beta_p\le-2d$；由 $m_\rho\le1,\kappa_\rho\ge0$ 得反向不等式，故 $\beta_p=-2d$。

粗界不破坏第一种上界；第二种粗界也恰为 $-2d$。
小素数及固定坏素数使用粗界，费用非负，删去相应有限／平方根区间只产生 $o(n^2)$。
以 $\vartheta(x)=x+o(x)$ 得

$$
E_n\ge2d[\vartheta(La)-\vartheta(a)]-d\vartheta(a)+o(n^2)
=(2L-3)ACn^2+o(n^2).
$$

证毕。该结论是特定 $T_n$ 的成本下界，不是真实分母理想的下界。

### 4.1 同一泛函的实处证书

令 $\mathcal K$ 为正权 $w_j$ 的 Stirling 指数：

$$
\mathcal K=\max_{0\le x\le A}
\{h(A)-h(x)-h(A-x)+s[h(Lx+B)-h(Lx)-h(B)]\},
\quad h(x)=x\log x, h(0)=0.
\tag{4.2}
$$

每个非指定嵌入保留有限代数矩 $F_n$。由于 $H_2$ 一致有界，它是支撑于 $[-La,0]=[-LAn,0]$ 的有限带符号节点测度，
总变差至多 $\exp(\mathcal Kn+O(\log n))$。
在该区间取首一 Chebyshev 多项式，将行列式改写到首一多项式基并逐元界定，可得

$$
\limsup n^{-2}\log|\sigma J_n|
\le C\mathcal K+C^2[\log(LA/(4C))+3/2].
\tag{4.3}
$$

细节是 $i$ 次首一 Chebyshev 范数至多 $2(La/4)^i$；行列式展开至多多一个 $d!$，
故未规范化的容量项是 $d(d-1)\log(La/4)$。
再扣 $2\sum_{i<d}\log(i!)=d^2\log d-(3/2)d^2+O(d\log d)$ 即得。
$\mathcal K\ge0$ 且 $LA/(4C)\ge L/2\ge1$，因此 (4.3) 的证书系数非负。

指定嵌入中，在竖线 $x_n=b+1/2$ 上，周期余切核
$K_q(z)=(\pi/M)\sum_{j=1}^MU(j)\cot(\pi(z-j)/M)$
满足 $|K'_q(x_n+iy)|\le C_qe^{-\omega|y|}$，其中真实首频给 $0<\omega=2\pi a_*/M<\pi$。
$s=2$ 保证 $k\le b$ 处 $(f_nP)'(k)=0$。
留数积分后沿竖线分部积分，把导数从 $f_nP$ 移到 $K_q$，因此主嵌入仍是同一多项式 $P$ 的 Hankel 泛函，没有额外的 $P'$ 矩。

有限乘积相位为

$$
g(z)=A\log(LA)-sB\log B-A+sB
+s\int_0^B\log|z-u|\,du-\int_0^A\log|z+Lu|\,du.
\tag{4.4}
$$

采用与既有 dense 族相同的证书类：任何全局有效且有限乘积余项已认证的
$g(B+iy)\le c_1+\lambda|y|$，$0\le\lambda<\omega$，$\gamma=\omega-\lambda$，
通过 Heine／sech 权给候选二次上界

$$
Cc_1+C^2\log\frac{\pi}{2\gamma}.
\tag{4.5}
$$

本节不声称每一组候选 $c_1,\lambda$ 都满足全局有限乘积认证。
以下结论对所有满足认证的这类证书成立，故无需用未经认证的数值优化填补证明。
直接代入实端点，令 $f(t)=(1+t)\log(1+t)-t\log t$，有

$$
g(B)=-A f(B/(LA)),\qquad
c_1\ge-Af(1/M),\qquad \gamma<\pi.
\tag{4.6}
$$

这里用 $B\le A/2$ 以及 $f$ 递增。又 $C\le A/2$，所以 (4.5) 至少为
$-AC[f(1/M)+\tfrac12\log2]$。

**定理 3。** 把 (2.5)、(4.3)、(4.5) 合成同一整数范数证书，其二次系数至少为

$$
\boxed{AC\{r(M-3)-f(1/M)-\tfrac12\log2\}>0.}
\tag{4.7}
$$

故该证书在任何合法平方参数、真实首频或无限非零子列上都不能趋零。
严格正性只需最小情形 $M=4,r=1$：函数
$\delta_M=M-3-f(1/M)-\tfrac12\log2$ 随 $M$ 增加，且
$4\delta_4=4-\log(3125/64)>0$。
例如 $e^4>\sum_{k=0}^7 4^k/k!>3125/64$ 是完全有理的严格证书。

这关闭了“减半极点步长，同时照用当前局部与仿射轮廓证书”的平方族方案。
更强实际局部内容、不同实处估计或 $s\ne2$ 未被此定理排除。

## 5. 直接半周期 Gram 的一次周期与容量限制

另考察半格自然解析矩阵
$\mathcal G_{ij}=\sum_{k\ge1}U(k)/[(k+Li)(k+Lj)]$，$0\le i,j<m$。
一次周期是明确的 Fourier 值

$$
\eta_q=\sum_{k\ge1}\frac{U(k)}k
=\frac\pi{\sin(2\pi/M)}\sum_{a\in I_M}q_a(1/2-a/M).
\tag{5.1}
$$

它是代数数乘 $\pi$，不能统称为未知对数周期。
有限部分分式给
$\mathcal G=\mathcal A+\xi_qD+\eta_qC$，其中 $\mathcal A\in M_m(K)$、
$D=\operatorname{diag}((-1)^i)$，

$$
C_{ii}=0,\qquad C_{ij}=\frac{(-1)^i-(-1)^j}{L(j-i)}\quad(i\ne j).
\tag{5.2}
$$

按偶下标、奇下标排列，$C=\left(\begin{smallmatrix}0&X\\X^T&0\end{smallmatrix}\right)$，
$X_{uv}=2/[L(2v+1-2u)]$ 是满列秩 Cauchy 矩阵。
若 $e=\lceil m/2\rceil,o=\lfloor m/2\rfloor$，其惯性为 $(o,o,e-o)$。
所以任何满足 $V^TCV=0$ 的实子空间维数至多 $e$：除去 radical 后是惯性 $(o,o)$ 的非退化型，等距零子空间至多 $o$ 维。

特别地，若 $\eta_q\ne0$，在 $\xi_q=0$ 下要求代数系数压缩 $V^T\mathcal GV$ 的全部条目属于代数数，就必有 $V^TCV=0$，因为非零代数数乘 $\pi$ 不可能代数。
因此要获得 $d$ 维这样的 Gram 压缩，至少须用 $m\ge2d-1$ 个连续半格位置，最大截断
$L(m-1)\ge M(d-1)$，恰回到原全格 $d$ 维矩阵的 cutoff。
这不是所有压缩费用相同的证明，而是不能免费同时将步长减半并保持容量的精确限制。

对于 $N=12$，用旧记号 $a=q_1+q_5,b=q_1-q_5$（仅本段）得
$\eta_q=\pi(3a+2b)/6$。
可能的非零 $\xi_q=0$ 方向必有 $\eta_q\ne0$：若 $\eta_q=0$，则 $b=-3a/2$、$a\ne0$，而

$$
\xi_q/a=\tfrac43G-\tfrac{9\sqrt3}{16}L(2,\chi_{-3})
>\tfrac{32}{27}-\tfrac98=\tfrac{13}{216}>0,
$$

其中使用交错级数 $G>8/9$、$0<L(2,\chi_{-3})<1$、$\sqrt3<2$。
故上述容量限制确实覆盖 N12 的全部可能关系方向。

## 6. 对主目标的含义及核验范围

原 [N12 自然矩阵分母下界](../n12-full-certificate-20261013/REPORT_ZH.md) 的全部有限处定理只用固定方向 $a\ne0$；本稿并未从实关系制造额外有限处消去。
本次得到的是半周期导数候选的实际全地方接口、真正无限非零，以及对其平方证书的一般排除。
它使下一步不能再停留在“半周期步长较短所以可能净赢”的判断；需要超出当前局部 lower bound 或仿射轮廓的实质输入。

[验收程序](check.py)核对整体导数的有限部分分式、实际 $p=37,n=2$ 全矩阵及两个剩余分支、Cauchy–Binet 恒等式、一个完全有理正余量及半格 Cauchy 系数公式。
有限检验不承担 §§2–5 的一般量词；这些量词由上述证明承担。
