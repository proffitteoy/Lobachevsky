# 原 full-grid 最高层的实际 Hankel 单位块与二维秩

2026-10-01。新稿，已通过独立审读，见 [BROWN_ACTUAL_TOP_RANK_HANKEL_REVIEW_ZH.md](BROWN_ACTUAL_TOP_RANK_HANKEL_REVIEW_ZH.md)。沿用原 R,V full-grid 矩阵 A、B、方向 q、原域 K 与最大 fractional Γ。本文不再仅改善分母上界：给出某些移动窗口内真实 leading rank 的 D² 主项，明确何时 O(p) 压缩期待不成立。它仍不控制正 Smith 内容，不给原 Γ 的净量下界或主猜想结论。

## 0. 主要结论

固定 M≥3、L=M/gcd(M,2)、r=[K:Q]、非零整数方向 q。令

\[
\mu_j(X)=\int_{\{u,v\ge0,u+v\le1\}}(u^2+Xuv+v^2)^j\,du\,dv,
\quad S_H(X)=\sum_{j=0}^{H-1}\mu_j(X),\quad S_0=0,
\]

\[
c_H(q)=\sum_aq_a\nu_a S_H(X_a)\in K,
\quad X_a=2\cos(2\pi a/M),\quad
\nu_a=\frac{\sin(2\pi a/M)}{\sin(2\pi/M)}.
\tag{0.1}
\]

索引 a 遍原本原上半圆角。定义 h₀ 为第一个 c_H(q)≠0 的 H，则

\[
1\le h_0\le r.
\tag{0.2}
\]

这些 c_H 是真实 radial simplex moments 的方向组合；没有把它们擅自改成某个单一 sin(Hθ) coefficient，也不共轭未知实 period 关系。

设 a₀=L−2。在本文暂不需取 Γ 的 det；关注同一 stack 的 −2 Smith 层。

- 如果 h₀>a₀/2，则在整个 p>4(J+D)、p²>2m_max+2 的 good prime 范围，p²[A;B] mod𝔭 全零。
- 如果 h₀≤a₀/2（故 L≥4），取
  \[
  2a_0(J+D)<h_0p\le2a_0J+2(a_0+1)D,
  \tag{0.3}
  \]
  并要求 p²>2m_max+2。除一个仅依 M,q 的固定有限素数集合外，对每个 𝔭|p 的真实 leading rank 有
  \[
  \boxed{r_2(\mathfrak p)=\frac{y^2}{4a_0}D^2+O_{M}(D),
  \quad y=\frac{2a_0J+2(a_0+1)D-h_0p}{D}\in[0,2).}
  \tag{0.4}
  \]
  误差对整个 y 区间一致。

固定 J/D→κ≥0，(0.3) 是长度 2D/h₀ 的真实非空比例区间，其下端≥4(J+D)，所以 p>t_max 的假设没有免费继承而是明确核定。PNT 给最高层的精确总质量

\[
\boxed{\sum_{p\text{ 满足 }(0.3)}\sum_{\mathfrak p|p}
 r_2(\mathfrak p)\log N\mathfrak p
 =\frac{2r}{3a_0h_0}D^3+o(D^3).}
\tag{0.5}
\]

这里 r₂ 是 λ=−2 的数量，(0.5) 计的是“第二层”的质量；这些 invariant factors 对完整负赋值之和贡献两倍该数。但正 λ、λ=−1 和其它 prime 窗口仍未结算，不能把 (0.5) 直接变成 logΔ 的下界。

## 1. 首个方向常数确实存在

μ_j(X) 的次数为 j，其最高项来自 (Xuv)^j，因此

\[
[X^j]\mu_j(X)=\frac{(j!)^2}{(2j+2)!}\ne0.
\]

故 S_H 的次数恰为 H−1。S_1,…,S_r 与 1,X,…,X^(r−1) 间是可逆三角变换。若 c_H=0 对 H=1,…,r 全成立，则

\[
\sum_aq_a\nu_a X_a^k=0,\quad0\le k<r.
\]

X_a 是 r 个互异元素，Vandermonde 在 K 上可逆，又 ν_a≠0，迫全部 q_a=0，矛盾。这证明 (0.2)。它没有识别 h₀=r 的特殊方向，也没有将其与一般未知关系等同。

特别 c_1(q)=\frac12\sum_aq_a\nu_a。本文的最简单分支 h₀=1 正是 c₁≠0 的精确代数条件，绝不写成 generic 假设。

## 2. t<p 时原完整 high-pole 的真正首层

Gram entry 的参数仍是

\[
h=i+k,\quad n=2J+j+l,\quad t=2n,\quad
m=Ln+h,\quad b=m-t=(L-2)n+h.
\]

假设 p∤2M、p≥5、p>4(J+D)=t_max、p²>2m_max+2。完整 Euler 展开中全部 γ 为 p 整，每个完整 boundary 积分至多单层。非零 angular frequencies 为 2Le、0<|e|≤n<p，故非径向 simple-pole 项也至多单层。p^(−2) 层唯一来自径向矩和；这是对同一完整对象的消层证明，而不是把 simple-pole 公式直接当 high-pole 结论。

已审 radial Cartier 恒等式是

\[
p^2\sum_{j=0}^{m-1}\mu_j(X)
\equiv C_p(X)S_{\lfloor m/p\rfloor}(X^p)\pmod p,
\quad C_p(X)=(X^2-4)^{(p-1)/2}.
\tag{2.1}
\]

它由 simplex factorial valuation 和两个指数同时≡−1 mod p 的 residue class 提取直接得到。p²>2m+2 保证所有右端小次数分母为 p 单位。

记 σ_p 为原圆分域的 Frobenius，ν_p=sin(2πp/M)/sin(2π/M)，它在 p∤2M 时为原域单位。关系

\[
\nu_a C_p(X_a)\equiv\nu_p\sigma_p(\nu_a)\pmod{\mathfrak p}
\]

给完整方向矩阵的同余

\[
\boxed{p^2 A_{(i,j),(k,l)}
\equiv-\nu_p\binom{2n}{n}\binom m{2n}
 \sigma_p\bigl(c_{\lfloor m/p\rfloor}(q)\bigr)
\pmod{\mathfrak p}.}
\tag{2.2}
\]

符号来自 simple-pole 径向余项为负的矩和；Euler 的 (−1)^t=1。4^n 已在原 V^n 分子中吸收，因此没有额外 4^(−n) 因子。B 整数，p²B mod𝔭 为零。

写 m=Hp+u、0≤u<p。因 2n<p，Lucas 给 binom(m,2n)≡binom(u,2n)。若 u<2n，此系数为零；若 u≥2n，则

\[
\lfloor b/p\rfloor=\lfloor(m-2n)/p\rfloor=H.
\]

因而 (2.2) 得到两条非常具体的边界事实：

\[
b<h_0p\Longrightarrow p^2A\equiv0;
\tag{2.3}
\]

\[
b=h_0p\Longrightarrow
p^2A\equiv-\nu_p\sigma_p(c_{h_0})\binom{2n}{n}.
\tag{2.4}
\]

前一式同时保留 Lucas carry 与所有低 H 的精确方向消去；后一式使用 m=h₀p+2n，故 binom(m,2n)≡1。

选固定整数 d 使 dc_(h₀)∈O_K。除去整素数 2M·d 及非零 Norm(dc_(h₀)) 的素因子，则 (2.4) 的共同 scalar 在每个 𝔭|p 都是单位。此例外集合固定，不能让它随 D 或某个 moving determinant 增长。

## 3. h₀ 较大时的完整零结论与非空窗口

置 a₀=L−2。全部 entry 满足

\[
b\le b_{\max}=2a_0(J+D)+2D.
\]

若整数 h₀>a₀/2，则 2h₀≥a₀+1，从 p>4(J+D) 得

\[
h_0p>4h_0(J+D)\ge2(a_0+1)(J+D)\ge b_{\max}.
\]

所以 (2.3) 使整个最高层为零。

若 h₀≤a₀/2，则 (0.3) 给

\[
p>\frac{2a_0}{h_0}(J+D)\ge4(J+D).
\]

其长度精确为 2D/h₀，固定比例增长时具有正的 PNT 质量。另列 p²>2m_max+2 是为有限 D 保留全部层数前提；由于 p=Θ(D)、m_max=O(D)，D 充分大时自动成立。

## 4. 显式方块 minor，而非 generic rank

定义

\[
w(i,j)=i+a_0j,\quad w_{\max}=(a_0+1)D,\quad
c=h_0p-2a_0J.
\]

由 b=2a₀J+w+w'，(2.3) 表示 w+w'<c 的块全零。令

\[
\mu_D(w)=\#\{(i,j):0\le i,j\le D,\ i+a_0j=w\},
\quad s_w=\min\{\mu_D(w),\mu_D(c-w)\}.
\tag{4.1}
\]

仅保留 s_w>0 的权。按递增 w 选 s_w 行，按同一列表选权 c−w 的 s_w 列。各组内的 j 均形成连续整数区间，取其中前 s_w 个即可。

若行组为 w、列组来自另一个较大权 v>w，则列权为 c−v，故行列权和 c+w−v<c；相应块为零。选出的方形 minor 是下 block-triangular。其 w 对角块处处满足 b=h₀p，因此 (2.4) 使它等于同一个单位 scalar 乘

\[
\mathcal H_s(n_0)=\left[\binom{2(n_0+u+v)}{n_0+u+v}\right]_{0\le u,v<s},
\quad n_0=2J+j_{\min}+l_{\min}.
\tag{4.2}
\]

这些是实际原矩阵的 minors；未对 q 或有限域值作随机性假设。

## 5. 中央二项式 Hankel 的完整乘积与 p-unit

对 n₀≥0、s≥1，有精确恒等式

\[
\boxed{\det\mathcal H_s(n_0)
=\prod_{v=0}^{s-1}
\frac{(2n_0+2v)!(2v)!}
 {(n_0+v)!(n_0+s+v-1)!}.}
\tag{5.1}
\]

归一可由 Beta/Andréief 完整验证。中央二项式矩是

\[
\binom{2k}{k}=\frac1\pi\int_0^4\frac{x^k}{\sqrt{x(4-x)}}\,dx.
\]

将 s 个变量缩放 x=4t，Hankel determinant 等于

\[
\frac{4^{sn_0+s(s-1)}}{\pi^s s!}
S_s(n_0+1/2,1/2,1).
\]

Selberg 的正实收敛条件全部满足。代入其 Gamma 乘积，再用
Γ(k+1/2)=sqrt(π)(2k)!/(4^k k!)，所有 π、4 和 s! 精确消去，即为 (5.1)。这一步只用于得到显式 factorial 恒等式；有限域单位性另行逐参数检查。

在选定 minor 中，n₀+2s−2≤2J+2D=n_max。由 p>2n_max，(5.1) 的每个 factorial 参数都严格小于 p。因此 numerator、denominator 全为 p 单位，detH_s 也是 p 单位。没有用实正性推出 mod p 非零。

所有对角块为单位，block-triangular minor 也是单位。于是对每个 𝔭|p 得真正的秩下界

\[
r_2(\mathfrak p)\ge R_D(c):=\sum_w s_w.
\tag{5.2}
\]

文献核读：Krattenthaler, *Advanced Determinant Calculus*, §2.7，https://arxiv.org/abs/math/9902004；Forrester–Warnaar, *The importance of the Selberg integral*, §1.1 (1.1)–(1.2)，https://arxiv.org/abs/0710.3981 。本稿所用的具体归一与全部 p 参数检查已在上面独立展开。

## 6. 匹配上界与真实 D² 秩

与已审零块论证相同，w<c/2 的 low×low 主块为零，因此

\[
r_2(\mathfrak p)\le2H_D(c),\quad
H_D(c)=\#\{(i,j):2(i+a_0j)\ge c\}.
\tag{6.1}
\]

在 (0.3) 中，c=2(a₀+1)D−yD、0≤y<2。用缺额 d=w_max−w，反射网格给

\[
\mu_D(w)=\frac{D}{a_0}\min(d/D,1)+O_{a_0}(1),\quad0\le d\le2D,
\]

因为 a₀≥2，超出第二条边界的截断不会出现。与互补权 c−w 的缺额 yD−d 配对后，两个 multiplicity 的最小值为

\[
\frac D{a_0}\min(d/D,y-d/D)+O_{a_0}(1).
\]

求和即得

\[
R_D(c)=\frac{D^2}{a_0}\int_0^y\min(x,y-x)\,dx+O_{a_0}(D)
=\frac{y^2}{4a_0}D^2+O_{a_0}(D).
\tag{6.2}
\]

另一方面高权区域是宽度 yD/2 的角三角形，故

\[
2H_D(c)=\frac{y^2}{4a_0}D^2+O_{a_0}(D).
\tag{6.3}
\]

(5.2)、(6.1) 夹逼得到 (0.4)。这不是仅说零模式允许高秩，而是通过显式单位 minor 证明实际矩阵确有这个秩主项。

在任意固定 0<ε<1 和 ε≤y≤2−ε 子窗中，r₂=Θ(D²)=Θ(p²)，因此不存在对此对象、对此方向与这些窗口成立的统一 O(p) leading rank 界。

## 7. 精确第二层质量与边界

令 J/D→κ≥0。固定 bad primes 终将离开移动窗口。用 dp=−(D/h₀)dy、θ(x)=x+o(x) 及一致 O(D) 秩误差，得到

\[
\sum_{p\text{ 满足 }(0.3)}r_2(\mathfrak p)\log p
=\frac{D^3}{h_0}\int_0^2\frac{y^2}{4a_0}\,dy+o(D^3)
=\frac{2D^3}{3a_0h_0}+o(D^3)
\]

（各 place 的主项相同）。由 Σ_(𝔭|p)f_𝔭=r 得 (0.5)。

实际 Smith 指数可能还包括大量正值；这些正值会降低 Γ 的 covolume 指数。因此本文只钉住真实 −2 层，不能由其正主项否定最终 capacity/Γ 证书，也不能否定未知 period 独立性。

当 h₀>a₀/2 时，最高层在 t<p 范围全零，并不表示下一层或 t≥p 范围也零。真正可能改变 D³ 净号的下一接口是：同一 stack 的正 Smith 内容、完整内部 t≥p 层的 rank/连接关系，及同一模块的全嵌入联合容量。单纯期待已证明二维的层进一步压成一维，已在本文条件范围内被排除。
