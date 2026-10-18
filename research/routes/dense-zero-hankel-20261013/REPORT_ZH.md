# 密集整数零点与全周期双极点：高矩 Hankel 族及完整费用接口

2026-10-13。本稿为本地推导与内部复核，不称外部独立审定。主猜想及 [MAIN](../../../proof/MAIN.md)、[BLOCKER](../../../proof/BLOCKER.md) 保持未证。本稿不修改原 Rodrigues 对象。

已证部分包括正确规范化、原周期身份、全部素数粗整性、大素数局部子式与 mixed-minor 下界，以及一个真正的无限非零子列。最后的参数诊断没有区间认证；没有完整净负预算，失败参数不推出全族不可能。针对性代码和证据是 [check.py](check.py)、[result.json](result.json)，最终执行范围以根代理的复核为准。

## 1. 来源、查重与改变的部分

一手来源为 Li Lai，*The linear independence of 1, ζ(3), and ζ(4)*，[arXiv:2610.06838v1](https://arxiv.org/html/2610.06838v1)，首次提交2026-10-05。本次读取§2的部分分式与Hankel定义、§4的剩余类与局部子式组织、§6的轮廓和正交多项式界；不使用重大主定理，不移用其参数和数值常数。

[已有全周期双极点](../../structural-period/BISECTOR_FULL_PERIOD_DOUBLE_POLE_ZH.md)正是下文 $A=B=1,s=2$ 的常数多项式情形，[原无限非零子列](../../structural-period/BISECTOR_DOUBLE_POLE_INTRINSIC_NONZERO_ZH.md)也已有证明。本稿改变的是 $A>sB/2$ 时的线性阶高矩空间及全部整数 $1,\ldots,Bn$ 上的密集零点；[旧 Legendre 压缩](../schur-hankel-20261009/REPORT_READABLE_ZH.md#hankel-compression)的零点在完整周期格上。

## 2. 固定对象与完整周期身份

固定偶数 $M\ge4$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$、$r=[K:\mathbb Q]$，及不随阶数变化、已清固定分母的 $0\ne q\in\mathbb Z^{I_M}$。定义

$$
U(k)=\sum_{a\in I_M}q_a\frac{\zeta_M^{ak}-\zeta_M^{-ak}}{\zeta_M-\zeta_M^{-1}},\quad
\xi_q=\sum_{k\ge1}\frac{U(k)}{k^2},\quad
H_j(N;q)=\sum_{k=1}^N\frac{U(k)}{k^j}.
$$

$U$ 是原数域的代数整数零均值周期序列。只在指定实嵌入反设 $\xi_q=0$，其他嵌入的周期保持。普通有理调和数记为 $h_N=\sum_{k=1}^N1/k$，与带源的 $H_j$ 区分。

取正整数 $A,B,C,s$，满足 $sB+2C\le2A$。置 $a=An,b=Bn,d=Cn$，定义

$$
R_n(t)=(-1)^{sb}\frac{M^{2a}(a!)^2}{(b!)^s}
\frac{\prod_{i=1}^{b}(t-i)^s}{\prod_{j=0}^{a}(t+Mj)^2}.
\tag{2.1}
$$

对 $\deg P\le2d-2$，有 $\deg(R_nP)\le-2$，故 $\mathcal L_n(P)=\sum_{k\ge1}U(k)R_n(k)P(k)$ 绝对收敛；$k\le b$ 的项精确为零。

**命题1：规范化和周期身份。** 令

$$
c_j=\binom aj^2\binom{Mj+b}{b}^s\in\mathbb Z_{>0},\quad
e_j=c_j\left[-s(h_{Mj+b}-h_{Mj})+\frac2M(h_j-h_{a-j})\right].
\tag{2.2}
$$

则 $R_n=\sum_j[c_j/(t+Mj)^2+e_j/(t+Mj)]$。令

$$
F_n(P)=-\sum_{j=0}^{a}\{c_jH_2(Mj;q)P(-Mj)
+H_1(Mj;q)[e_jP(-Mj)+c_jP'(-Mj)]\}\in K,
$$

$$
\mathcal C_n(P)=\sum_jc_jP(-Mj),\qquad
\boxed{\mathcal L_n(P)=F_n(P)+\xi_q\mathcal C_n(P).}
\tag{2.3}
$$

证明：在 $-Mj$ 取 $R_n(t)(t+Mj)^2$ 的值和导数得到 (2.2)。$R_nP$ 的双极点系数为 $c_jP(-Mj)$，单极点系数为 $e_jP(-Mj)+c_jP'(-Mj)$。完整 $M$ 倍移位分别给 $\xi_q-H_2(Mj;q)$ 和同一个收敛的一次周期减 $H_1(Mj;q)$。因 $R_nP=O(t^{-2})$，单极点系数之和为零，一次周期精确消去，得到 (2.3)。证毕。

固定代数矩阵与 factorial 规范化：

$$
\mathsf B_n=(F_n(t^{i+j}))_{0\le i,j<d},\qquad
J_n=\det\mathsf B_n/\prod_{i=0}^{d-1}(i!)^2.
\tag{2.4}
$$

采用 falling binomial 基 $p_i(t)=\binom ti=t(t-1)\cdots(t-i+1)/i!$、$p_0=1$，三角换基给 $J_n=\det(F_n(p_ip_j))$。偶数 $s$ 时 $R_n=\phi_n^2$、$\phi_n$ 有简单极点，$t^i\phi_n$ 的部分分式列矩阵 $V$ 给 $\mathsf B_n=V^{\mathsf T}A_{a+1}V$、周期系数 $V^{\mathsf T}V$；这是自然矩阵的另一有理子空间，不是改变周期。

## 3. 全部有限处的粗整性

写 $\ell_N=\operatorname{lcm}(1,\ldots,N)$。有

$$
M\ell_{\max(a,b)}e_j\in\mathbb Z,\quad
D_n=M\ell_{Ma}^2,\quad
D_nF_n(p_ip_j)\in\mathcal O_K,\quad
\boxed{D_n^dJ_n\in\mathcal O_K.}
\tag{3.1}
$$

证明：$\varepsilon^2R_n(-Mj+\varepsilon)$ 是整数常数乘整值 binomial brick 的 $s$ 次幂及 $\prod_{l\ne j}(1+\varepsilon/[M(l-j)])^{-2}$。Vandermonde 展开和 $[\varepsilon]\binom\varepsilon k=(-1)^{k-1}/k$ 给 brick 的一次导数由 $\ell_b$ 清分母；后一乘积的一次导数由 $M\ell_a$ 清分母。故第一式成立。整数点的 $p_i$ 为整数，$\ell_{d-1}p_i'$ 整；带源 $H_1,H_2$ 分别由 $\ell_{Ma},\ell_{Ma}^2$ 清分母。条件给 $b\le2a\le Ma$、$d-1\le a$，全部 LCM 都整除 $\ell_{Ma}$。代入完整 $F_n$ 得证。

这覆盖 shifted harmonic tails 的全部素数；不是只清留数。粗规范化成本为 $\log|N(D_n^d)|=2rMAC\,n^2+o(n^2)$。$p>Ma$ 全部分支均整，$p\mid M$ 也未漏掉。

## 4. 局部子式及完整 mixed-minor 界

取 $p\nmid M$、$p^2>\max(Ma+b,d)$，按极点指标 $j\equiv\rho\pmod p$ 分组，$0\le\rho\le\min(a,p-1)$。Legendre 公式给本类每个 $c_j$ 的赋值

$$
\kappa_\rho=2\lfloor a/p\rfloor-2\lfloor(a-\rho)/p\rfloor
+s\lfloor(M\rho+b)/p\rfloor-s\lfloor M\rho/p\rfloor-s\lfloor b/p\rfloor\ge0.
\tag{4.1}
$$

写 $F_n^\rho(P)=\sum_{j\equiv\rho(p)}[u_jP'(-Mj)+v_jP(-Mj)]$，其中 $u_j=-c_jH_1(Mj;q)$、$v_j=-c_jH_2(Mj;q)-e_jH_1(Mj;q)$。任一 $\mathfrak p\mid p$ 上，$v(u_j)\ge\kappa_\rho-1$、$v(v_j)\ge\kappa_\rho-2$；这里普通调和数只涉及一层，带源 $H_2$ 至多两层。

**命题2：所有局部子式。** $\mathsf B_n^\rho=(F_n^\rho(t^{i+j}))$ 的任意 $m\times m$ 子式满足

$$
v_{\mathfrak p}(\det\text{minor})\ge m^2+(\kappa_\rho-3)m,\quad
\operatorname{rank}\mathsf B_n^\rho\le r_\rho=2(1+\lfloor(a-\rho)/p\rfloor).
\tag{4.2}
$$

证明：整单位三角换基为 $(t+M\rho)^i$。节点 $j=\rho+hp$ 的取值点是 $-Mhp$，故 $(i,j)$ 元的赋值至少 $i+j+\kappa_\rho-2$；$h=0$ 时仅 $(0,0),(0,1),(1,0)$ 可非零，也满足此界。任意 $m$ 行或列的下标和至少 $m(m-1)/2$，逐项展开得到估值界。换回原基，每个子式是同阶子式的整数线性组合，界保持。每个节点贡献两个以内的秩一矩阵，节点数是 $1+\lfloor(a-\rho)/p\rfloor$，所以 rank cap 在特征零成立。证毕。

**命题3：mixed terms 合法合账。** 定义整数

$$
\beta_p(n)=\min_{\substack{\sum_\rho m_\rho=d\\0\le m_\rho\le r_\rho}}
\sum_\rho[m_\rho^2+(\kappa_\rho-3)m_\rho]
-2\sum_{i=0}^{d-1}v_p(i!).
\tag{4.3}
$$

则 $v_{\mathfrak p}(J_n)\ge\beta_p(n)$。证明：对 $\det(\sum_\rho\mathsf B_n^\rho)$ 先逐列选择各类，再按各类列作 Laplace 行分割。每个项是各类方形子式的乘积，其行集合和列集合分别形成全体下标的分割，同一类两集合大小均为 $m_\rho$。超过 rank cap 的项为零；其余项由 (4.2) 取估值之和。整数符号及求和不降低估值，再准确扣 factorial 即得。没有拿各类整块行列式替代 mixed terms。

本节一律把延拓赋值规范化为 $v_{\mathfrak p}(p)=1$；分歧素数的值群允许分数。若改用离散整数赋值，所有下界须乘分歧指数。以下有理清分母因子在全部分支的整性不受规范化选择影响。

其余 $p\le Ma$ 可用已证明粗界

$$
\beta_p^{\rm coarse}=-d\{v_p(M)+2\lfloor\log_p(Ma)\rfloor\}.
\tag{4.4}
$$

这是 binomial 基中的完整界，已经包含 factorial。固定 $p\mid M$ 总费用 $O(n\log n)$；$p\le\sqrt{\max(Ma+b,d)}$ 的总粗费用为 $O(n^{3/2}\log n)=o(n^2)$：每个素数贡献 $O(d\log n)$，其个数至多 $O(\sqrt n)$，无须素数定理。

对每个 $p\le Ma$ 取可用整数下界 $\widehat\beta_p$，同一个明确有理数 $T_n=\prod_{p\le Ma}p^{-\widehat\beta_p}$ 满足 $T_nJ_n\in\mathcal O_K$。正下界允许除去已证明的素数因子，故 $T_n$ 未必是整数；全部分支均合法。非零时完整整数范数判据是

$$
1\le |N(T_nJ_n)|=|T_n|^r\prod_\sigma|\sigma J_n|.
\tag{4.5}
$$

真正预算是 $-r\sum_p\widehat\beta_p\log p+\sum_\sigma\log A_{\sigma,n}$，所有 $A_{\sigma,n}$ 界定同一 $J_n$；本文尚未使其转负。

## 5. 本新族的无限非零子列

令 $\ell=\min\{1\le k<M/2:U(k)\ne0\}$，存在性及精确零模式继承 primitive Fourier 结构。另要求

$$
\boxed{(\ell+1)C+\ell B/M<A.}
\tag{5.1}
$$

**命题4：实际完整 Hankel 在无限子列上非零。** 取充分大素数 $p\equiv1\pmod{M(A-C)}$，排除 $N_{K/\mathbb Q}U(\ell)$ 的有限坏集合，令 $n=\ell(p-1)/[M(A-C)]$。则所有 $\mathfrak p\mid p$ 上

$$
\boxed{v_{\mathfrak p}(J_n)=-2d=-2Cn.}
\tag{5.2}
$$

证明：严格条件给 $A>(\ell+1)C$，故 $p>a,d$；结合 $b\le2a$ 和 $\ell+1\le M/2$，也有 $p>b$。它还准确给
$Ma+b=\ell(MA+B)(p-1)/[M(A-C)]<(\ell+1)(p-1)<(\ell+1)p$。取 $p>\ell+1$，有 $Ma<p^2$。因为 $p\equiv1\pmod M$，$U(hp)=U(h)$ 在 $K$ 精确成立，$h<\ell$ 的项均为零。

有 $\ell p=M(A-C)n+\ell$，所以活跃截断节点为 $j=(A-C)n+1,\ldots,An$，正好 $d$ 个。$p>a,b$ 且 $p\nmid M$ 保证 $R_n(t)(t+Mj)^2$ 在 $-Mj$ 的值和导数均 $p$ 整。活跃节点满足 $\ell p<Mj+i<(\ell+1)p$、$1\le i\le b$，故 $c_j$ 均为单位。乘 $p^2$ 后所有单极点/导数项消失，完整矩阵给

$$
p^2\mathsf B_n\equiv-\frac{U(\ell)}{\ell^2}
\sum_{j=(A-C)n+1}^{An}c_j
\bigl((-Mj)^i\bigr)_{0\le i<d}
\bigl((-Mj)^i\bigr)_{0\le i<d}^{\mathsf T}\pmod{\mathfrak p}.
$$

$d$ 个节点互异，因为 $p\nmid M$、$a<p$；方形 Vandermonde 可逆，所有权重及 $U(\ell)/\ell^2$ 为单位。首层行列式为单位；$p>d$ 使 factorial 规范化也为单位，得 (5.2)。证毕。

该固定剩余类有无限素数，可用 Dirichlet 定理，或固定模数的圆分多项式论证。此定理无条件作用于有限代数 $J_n$；$\xi_q=0$ 只用于实处和真实 $\mathcal L_n$ 对齐。单个素数的费用 $2rd\log p=O(n\log n)$ 不等于完整二次费用。例：$M=12,\ell=1,(A,B,s,C)=(3,1,2,1)$ 可取 $p\equiv1\pmod{24}$、$n=(p-1)/24$。

## 6. 实处、其它嵌入与未经认证的诊断

令 $K_q(z)=(\pi/M)\sum_{j=1}^MU(j)\cot(\pi(z-j)/M)$。在 $x_n=b+1/2$ 竖线上，其实际首个 Fourier 频率 $a_{*,\sigma}$ 给衰减 $\omega_\sigma=2\pi a_{*,\sigma}/M$。残数定理给
$\mathcal L_n(P)=-(2\pi i)^{-1}\int R_n(z)P(z)K_q(z)\,dz$；指定关系使 $J_n$ 等于这个真实泛函的归一化 Hankel，可作 Heine 展开。其他嵌入不作该等同。

定义 $h(x)=x\log x$、$h(0)=0$，及

$$
\mathcal K=\max_{0\le x\le A}
\{2[h(A)-h(x)-h(A-x)]+s[h(Mx+B)-h(Mx)-h(B)]\}.
$$

有 $\max_jc_j=\exp(\mathcal Kn+O(\log n))$。各 $\sigma H_1,\sigma H_2$ 有界，$e_j/c_j=O(\log n)$；故 $\sigma F_n$ 是支撑于 $[-Ma,0]$、系数总变差至多 $\exp(\mathcal Kn+O(\log n))$ 的一阶分布。分布版 Andréief、区间 Markov 与首一 Chebyshev 界得

$$
\limsup n^{-2}\log|\sigma J_n|
\le C\mathcal K+C^2[\log(MA/(4C))+3/2].
\tag{6.1}
$$

证明细节：Vandermonde 平方的容量主项为 $d(d-1)\log(MAn/4)$；每变量一次导数仅增 $O(n\log n)$；扣 $2\sum_{i<d}\log(i!)=d^2\log d-(3/2)d^2+O(d\log d)$ 得式。没有把其它周期设零或删去满秩周期系数。

本族 finite-product 相位是

$$
g(z)=2A\log(MA)-sB\log B-2A+sB
+s\int_0^B\log|z-u|\,du-2\int_0^A\log|z+Mu|\,du.
\tag{6.2}
$$

固定 $y$ 的 Riemann/Stirling 极限给 $n^{-1}\log|R_n(n(B+iy)+1/2)|\to g(B+iy)$，且
$g'(y)=(s+2/M)\arctan(B/y)-(2/M)\arctan((B+MA)/y)$、$g'(0+)=s\pi/2$。

若另认证全局一致 majorant 和有限乘积余项 $g(B+iy)\le c_1+\lambda|y|$、$0\le\lambda<\omega$，置 $\gamma=\omega-\lambda$，则 Heine 与 sech 权正交多项式的行列式恒等式给

$$
\limsup n^{-2}\log|J_n|\le Cc_1+C^2\log(\pi/(2\gamma)).
\tag{6.3}
$$

这里 $\omega$ 是本题真实频率，不得搬用 Lai 的衰减。本文没有认证浮点最优 $\lambda$、全局有限乘积余项或优化常数。

下表仅为本次确定参数诊断，取 $M=12,r=2$、首频1。费用积分只用一万格梯形积分 $p/n\in[.01,MA]$，误差未认证；省略区间的粗费用上界为每分支 $.02C\,n^2+o(n^2)$。

| $(A,B,s,C)$ | 主嵌入 (6.3) 诊断首项 | 一个其它嵌入 (6.1) 首项 | 每分支费用积分诊断 |
|---|---:|---:|---:|
| $(2,1,2,1)$ | $+4.2434$ | $+13.4447$ | $44.5742$ |
| $(3,1,2,1)$ | $+4.1590$ | $+15.9375$ | $67.2329$ |
| $(6,2,3,3)$ | $+46.2894$ | $+128.1208$ | $395.9594$ |
| $(2,1,1,1)$ | $+2.0004$ | $+9.6850$ | $45.2886$ |

费用须乘 $r$ 再加全部实处，没有净负候选。小例失败不否定实际更尖锐内容或全参数族。固定 $\varepsilon>0$ 后，局部费用积分可以经有限有理分段精确认证：$\kappa$ 的阈值由 $A/x,B/x,My,My+B/x$ 给出，各 $y$ 区间质量为 affine$(1/x)$；凸成本按边际 $2m+\kappa-4$ 分配 $\sum m=d/p=C/x$，每段的 $x$ 加权费用及 factorial 修正都是 $x$ 的仿射函数。本文未执行完整分段认证。

**可证明的极限证书限制。** 固定 $A,B,C,s$ 和首频1，让 $M\to\infty$，直接由 (6.2) 得
$g(B+iB)\to sB[(\log2)/2+\pi/4]>0$。任何 $\lambda<2\pi/M$ 的仿射 majorant 必须有 $c_1\ge g(B+iB)-\lambda B$，最终严格为正；$\gamma\le2\pi/M$，所以 (6.3) 的候选首项至少 $Cc_1+C^2\log(M/4)$，最终为正。这只限制固定参数、当前竖线仿射 majorant/sech 证书，不是实际行列式下界；参数随 $M$ 改变、移动 contour、equilibrium 界和新局部内容均未排除。

## 7. 准确停点

周期身份、全有限处粗整性、合法 mixed-minor 界及满足条件时的无限非零子列已经补齐；目前未得到同一 $T_nJ_n$ 的完整净负预算。周期步长把费用支持扩大到 $MAn$，源衰减却只有实际 $2\pi a_*/M$；其它嵌入必须继续收费。下一项需要本族更强的关系专属全阶实处界，或移动大素数区间实际 shifted-tail/混合子式内容，最终满足同一子列 $|T_n|^r\prod_\sigma A_{\sigma,n}\to0$。这些输入不能由有限诊断、搬用论文常数或删去其它嵌入代替。

