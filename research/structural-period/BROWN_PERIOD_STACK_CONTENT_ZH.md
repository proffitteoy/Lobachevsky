# 整数 B 的实际有限域秩与完整 stack 的剩余正内容

2026-10-01。新稿，已通过独立审读，见 [BROWN_PERIOD_STACK_CONTENT_REVIEW_ZH.md](BROWN_PERIOD_STACK_CONTENT_REVIEW_ZH.md)。与已冻结 Brown/CT 文稿分开；本稿只研究同一 full-grid A、B 和 Γ，不更换 family。结论是实际结构判定：在一个与大 shift 相容的移动 prime 窗口，B 本身并非 fullrank，且对 c₁(q)≠0，B 的首层约束与 A 的 −2 层重合。抽掉真实负层后，B 的剩余列反而统一含 p；正 Smith 内容仍须从下一实际 Schur/Bockstein 判断。

## 0. 主要结果

原基为 f_(i,j)=V^J R^iV^j，0≤i,j≤D，N=(D+1)²。整数 period 矩阵是

\[
B_{(i,j),(k,l)}=\binom{2n}{n}\binom{Ln+h}{2n},
\quad n=2J+j+l,\quad h=i+k.
\]

固定 L≥4，a=L−2，D≥1，要求

\[
J\ge\frac{L-1}{2}D.
\tag{0.1}
\]

对所有 p∤2M 满足

\[
2a(J+D)<p\le2aJ+2(a+1)D,
\tag{0.2}
\]

B 的 actual finite-field rank ρ_B(p) 满足

\[
\rho_B(p)\le2\lfloor N/4\rfloor<N,
\quad
\rho_B(p)=\frac{y^2}{4a}D^2+O_L(D),
\quad y=\frac{2aJ+2(a+1)D-p}{D}\in[0,2).
\tag{0.3}
\]

该结论不依赖 q，也没有任何 generic 假设。若 detB≠0，则

\[
v_p(\det B)\ge N-\rho_B(p).
\tag{0.4}
\]

固定 J/D→κ 且满足 (0.1)，由 PNT 得

\[
\sum_{p\text{ 满足 }(0.2)} v_p(\det B)\log p
\ge\left(2-\frac{2}{3a}\right)D^3+o(D^3),
\tag{0.5}
\]

只在 detB≠0 的 D 上使用；若 detB=0，不能用它作有限 valuation 预算。

对同一个原方向 q，设 c₁(q)=½Σq_aν_a。所有上述 p 处有精确同余

\[
p^2A\equiv\gamma_p B\pmod{\mathfrak p},
\qquad\gamma_p=-\nu_p\sigma_p(c_1(q)).
\tag{0.6}
\]

若 c₁≠0，排除固定有限 primes 后 γ_p 为每个 𝔭|p 处的单位。写 ρ=ρ_B(p)，整个 stack 在 DVR 上由真正的整数幺模操作化为

\[
[A;B]\sim p^{-2}I_\rho\ \oplus\
\begin{bmatrix}p^{-1}A_1\\pB_1\end{bmatrix},
\qquad A_1,B_1\text{ 整}.
\tag{0.7}
\]

这把“B 能否禁止正 Smith 内容”落实到同一剩余矩阵。B 的首层并不提供独立于已抽负层的单位输出；不能据此断言剩余正内容为零，也不能反向断言一定存在巨大正内容。

## 1. B 对 fractional Γ 的一般严格约束

在任意 DVR O、uniformizer π 上，令 S=[A;B] 满列 rank，B 为整矩阵。设 S 的 Smith 指数为 λ₁≤⋯≤λ_N，row lattice 为 L_S⊂K^N。

### 1.1 只知道 B modπ 的 rank

B 的整 row module 位于 L_S∩O^N。后者在 Smith 坐标中为直和 π^(max(λ_i,0))O。因此其 reduction rank 是 #{λ_i≤0}。若 rank(B modπ)=r_B，则

\[
\#\{\lambda_i>0\}\le N-r_B.
\tag{1.1}
\]

特别 B∈GL_N(O) 时所有 λ_i≤0。单个 r_B 阶单位 minor 只界定正指数的数量，不能界定每个正指数有多大。

### 1.2 detB 非零时的总量界

若 detB≠0，则 L_B⊂L_S∩O^N⊂O^N 皆满格。比较指数得到

\[
\sum_i\max(\lambda_i,0)
\le v(\det B).
\tag{1.2}
\]

如果原 S 的所有指数≥−2，记负层数量 r₂=#{λ=−2}、r₁=#{λ=−1}，则 Γ 的局部 covolume 指数 d=−Σλ_i 满足

\[
d\ge2r_2+r_1-v(\det B)\ge2r_2-v(\det B).
\tag{1.3}
\]

所以 B 的实际 determinant profile 确实能约束完整 stack 的正内容。但是 (1.2) 的右边必须是原 B 的真实 valuation，不能由另一个 Hermitian coefficient Gram 或某个 positive real determinant 代替。

## 2. 移动窗口中的 Lucas 支撑

沿用 n,h,t=2n、m=Ln+h、b=m-t=an+h。由 (0.2)，p>4(J+D)=t_max，且 p²>2m_max+2；后一不等式已在冻结零块稿逐参数证明，最小 D=1 也包含。

大 shift 条件 (0.1) 给

\[
m\ge m_{\min}=2LJ
\ge2aJ+2(a+1)D\ge p.
\tag{2.1}
\]

另一方面

\[
b\le b_{\max}=2aJ+2(a+1)D<2p.
\tag{2.2}
\]

因为 2n<p，central binomial binom(2n,n) 为 p 单位。写 m=Hp+u、0≤u<p。Lucas 给

\[
\binom m{2n}\equiv\binom u{2n}\pmod p.
\]

若该数非零，则 u≥2n，故 floor(b/p)=H。由 m≥p 得 H≥1，由 b<2p 得 H≤1。因此

\[
B_{row,col}\not\equiv0\pmod p\Longrightarrow
\lfloor m/p\rfloor=1.
\tag{2.3}
\]

特别 b<p 的条目全零；在 b=p 边界，m=p+2n，故 B_entry≡binom(2n,n)。这没有把 carry 一概当成非零判据，只在明确边界证明 unit。

## 3. B 自己的显式单位 minor 与秩夹逼

令 w=i+aj、w_max=(a+1)D、c=p−2aJ。b=2aJ+w+w'。

- w+w'<c 的 B 块全零；
- w+w'=c 的 B entry 恰是 binom(2n,n) modp。

按行权 w 递增、列权 c−w 递减，选每个权组

\[
s_w=\min\{\mu_D(w),\mu_D(c-w)\},\quad
\mu_D(w)=\#\{(i,j):i+aj=w\}
\]

个连续 j 索引。所得方形 minor 是下块三角，每个对角块为

\[
\left[\binom{2(n_0+u+v)}{n_0+u+v}\right]_{0\le u,v<s_w}.
\]

其 determinant 的精确 factorial 公式为

\[
\prod_{v=0}^{s_w-1}
\frac{(2n_0+2v)!(2v)!}
 {(n_0+v)!(n_0+s_w+v-1)!}.
\tag{3.1}
\]

全部参数小于 p，因为 n₀+2s_w−2≤2J+2D<p/2。故这是实际 p-unit minor。归一、证明与所有 factorial 范围均见已审 ACTUAL_TOP_RANK_HANKEL §§4–6；此处不带 q scalar，因而对所有 good primes 都成立。

令 H_D=#{2w≥c}。low×low 零块给 rankB≤2H_D，而上述 minor 给 rankB≥Σs_w。同一一致格点计数得到两端均为 y²D²/(4a)+O_L(D)，即 (0.3) 的渐近式。

此外 c>2aD，故高权必满足 i+aj>aD，即 i>a(D−j)≥2(D−j)。因此

\[
H_D\le\sum_{k=0}^{\lfloor(D-1)/2\rfloor}(D-2k)
=\lfloor(D+1)^2/4\rfloor=\lfloor N/4\rfloor.
\]

所以 B 在这个窗口确实不 fullrank，而不仅是“尚未证明 fullrank”。

## 4. 非单位层的不可忽略规模

B 为整数矩阵。若 detB≠0，其 Smith 指数均非负；modp 的 nullity 恰为正指数的数量，故每个至少贡献 1，得到 (0.4)。

固定 κ，窗口宽度为 2D，y 从 2 降至 0。PNT 和统一 O(D) 误差给

\[
\sum_p(N-\rho_B(p))\log p
=D^3\int_0^2\left(1-\frac{y^2}{4a}\right)dy+o(D^3)
=\left(2-\frac2{3a}\right)D^3+o(D^3).
\]

于是 (0.5) 成立。若改用 K 的 Norm，B 的 determinant 在 Q 中，需再乘 r；不能漏记全部嵌入。

这个下界说明不能将 v(detB) 默认为 o(D³) 或只看参数 factorial 是否小于 p。但它不是正 λ(S) 的下界，因为包含更多 A 行仍可能消掉 B 的正内容。反之，也不能仅凭 (1.2) 的大上界断言 S 真有巨大正内容。

## 5. 原 A 与 B 的首层重合

真实高 pole 评价在 t<p 范围给

\[
p^2A_{row,col}
\equiv-\nu_p\binom{2n}{n}\binom m{2n}\,
\sigma_p(c_{\lfloor m/p\rfloor}(q))\pmod{\mathfrak p}.
\]

若 B entry 非零，(2.3) 强制 floor(m/p)=1；若 B entry 为零，右边也为零。于是所有 entries 同时给 (0.6)。这是对实际 A 的 algebraic residue 与实际 B 的比较，不涉及对实 period 关系的 p-adic 共轭。

当 c₁≠0，排除其固定 denominator/norm 坏 primes 后 γ_p 是单位，因此

\[
\operatorname{rank}(p^2A\bmod\mathfrak p)=\operatorname{rank}(B\bmod\mathfrak p)=\rho_B(p).
\]

(1.1) 的正指数数量界在此并不比“已有 ρ_B 个 −2 指数”多提供独立信息。c₁=0 的方向须另行分析，不能从这句话忽略 B 的约束。

## 6. 完整 stack 的同格 Schur 形式

固定上述 γ_p 为单位的 place。置 C=p²A∈Mat_N(O)，ρ=rank(C modπ)=rank(B modπ)。选 ρ 阶单位子块 C₁₁，并分块 C、B；经过行列置换即可。

用同一 integral column operation

\[
V=\begin{pmatrix}I&-C_{11}^{-1}C_{12}\\0&I\end{pmatrix}
\]

作用于整个 stack。A 的右下 Schur 块为

\[
C'=C_{22}-C_{21}C_{11}^{-1}C_{12}\in p\,Mat(O),
\]

因为 ρ 是完整 reduction rank。B 的右列块变为

\[
B'=B_2-B_1C_{11}^{-1}C_{12}\in p\,Mat(O),
\]

因为 C≡γ_pB 且该 column operation 使 C 的所有右列模 p 为零。

再用 integral A-row operations 归一 C₁₁、消掉其下方左块。原 stack 的 pivot 是 p^(−2)I_ρ。用系数 p²B₁ 的 integral row operation 消掉 B 左块，不改变右块。所有操作在原 S=[A;B] 上均是 O-幺模，不改变 Γ 的 invariant factors。

将 C'/p、B'/p 重新记为 A₁、B₁（后者不再指上式的左列块），便得到 (0.7)。因此第一个负层剥离后的真实问题是

\[
S_{\rm rem}=\begin{bmatrix}p^{-1}A_1\\pB_1\end{bmatrix}.
\]

其 −1 层由 A₁ modp 决定。继续剥离后，剩余 B 仍含 p，不能作为未经证明的单位约束。是否出现以及出现多少正 Smith 内容，必须检查实际下一 Schur/Bockstein 层；单独的 B modp 秩至此不能解决它。

## 7. 准确剩余问题

本文已证明两个 shortcut 在该大 shift 窗口不可用：B 并不 fullrank；当 c₁≠0 时，B 的 modp 信息与 A 的最高负层重合。它同时给出了真正作用于完整 Γ 的一般正指数界与同格 Schur 模型。

没有证明 detB 的全部 invariant factors 恰只有一层；没有证明剩余 A₁ 或后续 Schur 为 generic unit；没有用此处的真实 Θ(D³) B-nullity 成本宣布全路线失败。下一项能够改变完整净号的输入，须是原 S_rem 的真实 lift，或 B 的实际高阶 determinant profile与(1.2)共同给出的足够强上界。
