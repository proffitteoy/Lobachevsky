# Full-grid Gram 的真实零块与最高 Smith 层节省

2026-10-01。新稿，已通过独立审读，见 [BROWN_CARRY_ZERO_BLOCK_SMITH_REVIEW_ZH.md](BROWN_CARRY_ZERO_BLOCK_SMITH_REVIEW_ZH.md)。固定同一 full-grid Gram 矩阵 A、B 与 fractional Γ；以独立稿 OUTER_CARRY_STACK_WINDOW 的完整 entry 零窗为输入，不改旧稿。本文给所有 L≥4 的一个移动素数窗口上的真正矩阵 rank 上界，并获得超出逐行清分母的明确 D³ 节省。它没有证明 leading rank 为 O(p)。

## 0. 结论

固定 M，L=M/gcd(M,2)≥4，r=[K:Q]；为避免与方向系数混淆，置 a=L−2≥2。D≥1、J≥0，N=(D+1)²。

考虑所有 good p∤2M，满足

\[
2a(J+D)<p\le2aJ+2(a+1)D.
\tag{0.1}
\]

设 c=p−2aJ，行权 w(i,j)=i+aj，0≤i,j≤D，定义

\[
H_D(p)=\#\{(i,j):2w(i,j)\ge c\},
\quad
A_D(p)=\#\{(i,j):w(i,j)\ge c-(a+1)D\}.
\tag{0.2}
\]

在任一 𝔭|p 的 residue field 上，有

\[
\operatorname{rank}\bigl(p^2[A;B]\bmod\mathfrak p\bigr)
\le\min\{A_D(p),2H_D(p)\}.
\tag{0.3}
\]

这里直接约化原实际矩阵，不替换未知 period，也不使用有限域 generic unit 假设。stack 的所有局部 Smith 指数≥−2，故若 Δ 的局部指数记为 d_𝔭=−Σλ_i，则

\[
d_{\mathfrak p}\le N+\min\{A_D(p),2H_D(p)\}.
\tag{0.4}
\]

相比已知 carry-row 因子在此窗口的指数 N+A_D(p)，本式是真正矩阵层的改进。

当 J/D→κ≥0 时，累积所有 (0.1) 内的 good primes，得到

\[
\boxed{\limsup\frac{\log\Delta_D}{DN}
\le C_{\rm row}(M,\kappa)-r g_L(\kappa)-\frac{r}{2(L-2)}.}
\tag{0.5}
\]

对本稿 L≥4，g_L(κ)=4κ+3。仍只为 Δ 的严格安全上界；不是精确 Smith 谱，也未使已审最粗容量证书达到负阈值。

## 1. 同一 entry 的完整 carry 输入

任一 entry 由

\[
n=2J+j+l,\quad h=i+k,\quad t=2n,\quad
m=Ln+h,\quad b=m-t=an+h
\]

决定。前置完整 Euler–Stokes 论证给：若 p≥5、p∤2M、p>max(t,b)，则整个 high-pole 代数余项至少 p^(−1) 级。

其证明保留全部 boundary：t<p 使 Euler γ 为 p 整，各 boundary 积分仅一层；p>2n 使非径向 frequency 分母为 p 单位。若 m<p，径向本来单层；若 p≤m<2p，m=t+b 的唯一 carry 令 binom(m,t) 含 p，杀掉可能的 simple-pole 第二层。故不是只引用 simple-pole Dwork 公式。

## 2. 窗口中的所有尺度

令 U=J+D≥1。由 (0.1) 与 a≥2，有

\[
p>2aU\ge4U=\max t.
\tag{2.1}
\]

最大半次数为 m_max=2LU+2D。因 p 是大于偶数 2aU 的整数，p≥2aU+1，从而

\[
p^2-(2m_{\max}+2)
\ge4a^2U^2-12U-1>0.
\tag{2.2}
\]

末式对 a≥2、U≥1 成立。因此 p≥5，所有同一 entry 的安全 LCM 在 p 处至多一层，完整 A 在此处至多双层，且 p²[A;B] 可整体约化。

原 K 在 p∤M 处不分歧，因此 p 本身是各 O_(K,𝔭) 的 uniformizer 乘单位。无需选择分裂型。

## 3. 原 leading matrix 中的零块

记行、列权分别为 w=i+aj、w'=k+al。则

\[
b=2aJ+w+w'.
\tag{3.1}
\]

若 w+w'<c，则 b<p；同时由 (2.1) 有 t<p。前置完整 carry 引理于是给

\[
p^2A_{(i,j),(k,l)}\equiv0\pmod{\mathfrak p}.
\tag{3.2}
\]

在行权 w<c/2 的所有索引之间，w+w'<c，故这一 low×low 主块为零。令高权索引数为 H_D(p)，重排同一行列基后 leading matrix 的形状为

\[
\begin{pmatrix}0&C\\C^t&E\end{pmatrix}.
\tag{3.3}
\]

它的 rank≤2H_D(p)：将矩阵分成仅支持于高权行的部分及仅支持于高权列的剩余部分，各 rank≤H_D(p)。该证明在任意域上成立，完全不涉及实正性或 principal compression 的 unit 猜测。

另外，w'≤(a+1)D，所以 w<c−(a+1)D 的整行均满足 (3.2)。非零行数至多 A_D(p)。B 为整数矩阵，其 p² 倍约化为零；把它堆叠到 A 下方不改变 leading rank。因此得到 (0.3)。

## 4. 从 leading rank 到同一 Γ 的 local bound

在 DVR 上把 S=[A;B] 写成 Smith 形式，指数 λ₁≤⋯≤λ_N。stack 满列 rank 已由原定号 Gram 证明，不需要 det A 或 det B 单独可逆。

由于 λ_i≥−2，rank(p²S mod𝔭) 精确等于 λ_i=−2 的数量，记为 r₂。其余负指数只能是 −1，所以

\[
-\sum_i\lambda_i\le2r_2+(N-r_2)=N+r_2.
\]

正 Smith 指数只会进一步降低左侧，故不需作无根据的忽略等式。代入 (0.3) 即得 (0.4)。

## 5. 与前一 carry-row 预算精确去重

同一行的最大参数为

\[
n_*=2J+j+D,\quad h_*=i+D,\quad
b_*=2aJ+w+(a+1)D.
\]

在 (0.1) 内，p>max t_*；且 p≤2m_* 对所有行都成立，因为

\[
\min_{i,j}(2m_*)-[2aJ+2(a+1)D]
=(2L+4)J+4D>0.
\]

结合 p²>2m_max，每行旧 carry-row 因子在 p 处恰为：

- b_*<p：指数 1；
- b_*≥p：指数 2。

因此旧行因子的总指数确为 N+A_D(p)。新的 (0.4) 替换掉它，而不是在已有 carry 节省上重复扣同一项。逐 𝔭 的额外可用节省为

\[
E_D(p):=A_D(p)-\min\{A_D(p),2H_D(p)\}\ge0.
\tag{5.1}
\]

对同一个 rational p，因不分歧且 Σ_(𝔭|p)f_𝔭=r，Norm 的改进恰可取 rE_D(p)log p。固定 bad primes 保持前一安全界。

## 6. 全参数计数与 PNT 累积

置

\[
y=\frac{2aJ+2(a+1)D-p}{D}\in[0,2).
\]

在单位方形中，令 u=i/D、v=j/D。格点边界误差对 y∈[0,2] 统一为 O(D)，因此

\[
\frac{A_D(p)}{D^2}=\mathcal A_a(y)+O(D^{-1}),
\quad
\frac{H_D(p)}{D^2}=\frac{y^2}{8a}+O(D^{-1}),
\tag{6.1}
\]

其中

\[
\mathcal A_a(y)=
\begin{cases}
y^2/(2a),&0\le y\le1,\\
(y-1/2)/a,&1\le y\le2.
\end{cases}
\tag{6.2}
\]

证明可把 (u,v) 换成 (1−u,1−v)。A_D 对应 u+av≤y；当 y≤1 是三角形，y≥1 时对 u∈[0,1] 积分 (y−u)/a。H_D 对应 u+av≤y/2，总在三角形区域。a≥2 保证 y≤a，不产生另一端截断。

在整个 y 区间，\(\mathcal A_a(y)-y^2/(4a)\ge0\)。所以

\[
\frac{E_D(p)}{D^2}
=\mathcal A_a(y)-\frac{y^2}{4a}+O(D^{-1}).
\]

其积分是

\[
\int_0^2\left(\mathcal A_a(y)-\frac{y^2}{4a}\right)dy
=\frac1{12a}+\frac5{12a}=\frac1{2a}.
\tag{6.3}
\]

固定 M、κ，J/D→κ 时素数窗口两端均为固定倍数 D 加 o(D)。θ(x)=x+o(x) 在 0≤x≤CD 上的统一形式及分部求和给

\[
\sum_{\substack{p\text{ 满足 }(0.1)\\p\nmid2M}}E_D(p)\log p
=\frac{D^3}{2a}+o(D^3).
\tag{6.4}
\]

O(D) 格点误差乘该窗口的 θ 质量 O(D)，只贡献 O(D²)。排除固定 bad primes 不影响极限。由于 DN=D³+O(D²)，(6.4) 与前一 row 主常数精确合并，得到 (0.5)。

## 7. 结果强度与未解处

该 rank 上界在窗口内部仍为 Θ(D²)，而 p=Θ(D)。它没有给 rank=O(p)；也没有给任何完整窗口的 mod p unit 或精确 rank。由于没有在余下块上假定非消去，所有 q、所有 residue fields 都适用。

在已审最粗 rectangle/原点 polydisc 容量证书中，这项新常数节省仍不足以变负。其显示总常数至少为

\[
\frac92rL+\frac32r-\frac{r}{2(L-2)}+\log(\pi^2/64)>0,
\quad L\ge4.
\]

真正后续问题仍是：更内侧 prime 窗口的完整 high-pole residue rank，已降单层后的 invariant factors，以及完整 CT 联合域容量。本文只为同一 Γ 增加一个已经可以全参数结算的最高层零块改进。
