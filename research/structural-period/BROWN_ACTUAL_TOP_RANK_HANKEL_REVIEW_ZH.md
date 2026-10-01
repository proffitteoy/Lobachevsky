# 原 full-grid 实际 Hankel 单位块与二维最高秩：独立审读

2026-10-01。审读源：`BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md`，SHA-256

`ef04be9400af35f3f649553f770c560887384f13c61e66d3a3cbe64c82c1932e`。

**裁决：源稿 §§0–7 通过。** 本稿确实从原完整 high-pole 矩阵构造实际单位 minor，获得真实最高层秩的二维主项；不再只是零模式允许的秩上界。首个方向常数的存在、完整 Euler boundary 的消层、符号与 `4^n` 归一、互补权重分组、Hankel 阶乘乘积、逐参数单位性、统一秩夹逼及第二层 PNT 常数均成立。没有发现需改动数学正文的错误。本审读未改源稿。

量词沿用原最终单项式基 `V^J R^i V^j`、原实圆分域 K、固定非零整数方向 q。有限矩阵及秩结论对整数 D≥1、J≥0 成立；若写同一 stack 的 N 个有限 Smith 指数及最大 fractional 格，则继承已审 signed Gram 中选定 J(D) 所保证的满列秩。渐近 PNT 结论要求固定 M、q 及 J/D→κ<∞。没有共轭未知 period 关系。

## 1. 首个真实方向常数：Vandermonde 证明没有偷换对象

令 I_M 为本原上半圆索引集。其大小为 r=φ(M)/2=[K:Q]，X_a=ζ_M^a+ζ_M^{-a} 是 K 中 r 个互异元素，ν_a≠0。

由 simplex beta 积分直接得

\[
[X^j]\mu_j(X)=\int_\Delta u^jv^j\,du\,dv
=\frac{(j!)^2}{(2j+2)!}\ne0.
\]

所以 S_1,…,S_r 是次数分别为 0,…,r−1、首项均非零的一组多项式基。若 c_H(q)=0 对 1≤H≤r 全成立，可逆三角变换给

\[
\sum_{a\in I_M}q_a\nu_aX_a^k=0,\qquad0\le k<r.
\]

系数矩阵的 Vandermonde 行列式为各 X_a 差的乘积，在 K 上非零。因此每个 q_aν_a=0，进而 q=0，矛盾。这严格证明 1≤h₀≤r。

这里使用的是完整径向矩的 prefix S_H，不是把 c_H 认成某个单一 sin(Hθ) 系数。前置稿的 Chebyshev/字符 kernel 分类不必用于本证明。特别 μ_0=1/2，故 c_1=(1/2)Σq_aν_a；h₀=1 有准确代数条件，不是未经证明的 generic 条件。

## 2. 原完整 high-pole 的首层与归一化

原 entry 的齐次分子是

\[
F=4^nR^hH_L^{2n}=(-1)^n(zw)^h(z^L-w^L)^{2n},
\quad m=Ln+h,\quad t=2n.
\]

其径向项恰为 binom(2n,n)R^m。因此 normalized simple-pole 代数余项的径向部分是

\[
-\binom{2n}{n}\sum_{j=0}^{m-1}\mu_j(X_a).
\]

这一次直接使用原 V^n 的分子：原 H_L^{2n} 中的 4^(−n) 已被乘回，不能再补一个 4^(−n)。原 signed Gram 定义 A_q=Σq_aν_aα_a，因此此处保持负号；它与前置几何稿定义辅助数 −Σq_aν_aA_{n,t,a} 时的符号正好相反，不可混用。

现在假设 p≥5、p∤2M、p>4(J+D)=2n_max 及 p²>2m_max+2：

- 非径向频率为 2Le，0<|e|≤n<p，故 p∤2Le。乘 R^h 不改变这些频率
- 非径向弦积分和所有完整 boundary 都是一维多项式积分，次数界低于 p²；它们最多只带一个 p 分母
- Euler 系数可写为
  \[
  \gamma_{t,k}=\frac{(-1)^{t-k}}{2k}
  \frac{\binom{m-k}{t-k}}{\binom tk}.
  \]
  因 1≤k≤t<p，显示分母全是 p 单位，所以 γ 在 p 处整
- 顶点因子 2−X_a 在 p∤M 时是局部单位；边界的多项式除法先作用于完整 F，保留其端点消失

因此原 `TopFull` 的全部 boundary 对 p² 层为零，非径向 simple-pole 部分也为零。该结论确实依赖 t<p；不能从本稿推广到 t≥p。

### 2.1 Cartier 输入的参数与符号

对 A+B+2<p²，simplex factorial ratio 的最低赋值为 −2；双层只可能在 A≡B≡−1 mod p。Wilson 分块给

\[
p^2\frac{(ip-1)!(jp-1)!}{((i+j)p)!}
\equiv\frac{(i-1)!(j-1)!}{(i+j)!}\pmod p.
\]

在 Q_X^{Hp−1}=Q_X^{p−1}(Q_{X^p}(u^p,v^p))^{H−1} 中，Q_X^{p−1} 唯一合适的残余指数是 (p−1,p−1)，系数为 C_p(X)=(X²−4)^((p−1)/2)。所以完整求和确为

\[
p^2\sum_{j=0}^{m-1}\mu_j(X)
\equiv C_p(X)S_{\lfloor m/p\rfloor}(X^p)\pmod p.
\]

若 H=⌊m/p⌋，则 2H<p，右端小次数 factorial 分母为 p 单位。故源稿的模 p 公式在其全部有限参数条件下有定义。

由

\[
\nu_aC_p(X_a)\equiv\nu_p\sigma_p(\nu_a),
\]

且 t=2n 为偶数，最终得到原实际矩阵的准确式

\[
T_{(i,j),(k,l)}:=p^2A_{(i,j),(k,l)}\bmod\mathfrak p
=-\nu_p\binom{2n}{n}\binom m{2n}
\sigma_p(c_{\lfloor m/p\rfloor}(q)).
\]

ν_p 是 p∤2M 处的单位。这里 σ_p 只作用于明确的代数数；没有作用于未知实 period 等式。B 的 entries 为整数，故 p²B mod𝔭 全零。

## 3. 最早方向阈值、严格边界及窗口

写 m=Hp+u，0≤u<p。因 t=2n<p，Lucas 给 binom(m,t)≡binom(u,t)。

- 若 u<t，leading entry 为零
- 若 u≥t，b=m−t=Hp+(u−t)，因此 ⌊b/p⌋=H

若 b<h₀p，第二种情形只有 H<h₀，故 c_H=0；两种情形合起来证明完整真零区 b<h₀p。若 b=h₀p，则 m=h₀p+t，Lucas 给 binom(m,t)≡1，所以边界值恰为

\[
T=-\nu_p\sigma_p(c_{h_0})\binom{2n}{n}.
\]

取固定整数 d 清 c_{h₀} 的分母，并排除 2M、d、Norm(dc_{h₀}) 的素因子，则共同 scalar 在每个 𝔭|p 都为单位。该例外集合仅依 M、q，与 D、J 及 moving determinant 无关；没有排除不断增长的余子式素因子。

记 a=L−2≥0、U=J+D。全部 entry 的 b≤2aU+2D。若整数 h₀>a/2，则 2h₀≥a+1，进而

\[
h_0p>4h_0U\ge2(a+1)U\ge2aU+2D.
\]

故整个 t<p good-prime 范围的最高层为零；L=2、3 的小 a 情形也被此推导覆盖。

若 h₀≤a/2，则 a≥2；窗口

\[
\frac{2a(J+D)}{h_0}<p\le
\frac{2aJ+2(a+1)D}{h_0}
\]

长度严格为 2D/h₀，且下端至少为 4(J+D)。这正是 h₀>1 时仍须单独验证的非空比例窗口条件；不是从 h₀=1 的旧窗口直接除以 h₀ 后仍默认 t<p。这里“非空”指实区间非空，有限小 D 并未保证其中必有素数；普通 PNT 保证渐近正质量。源稿另保留 p²>2m_max+2，故没有漏掉有限 D 的层数限制。

## 4. 真正的块三角 minor

设 w=i+aj，W=(a+1)D，c=h₀p−2aJ。于是 b=2aJ+w+w′。按递增行权 w 列出所有 s_w=min(μ_D(w),μ_D(c−w))>0 的组，每组取 s_w 个行；对应列组取权 c−w 的 s_w 个列。

映射 w↦c−w 为单射，故没有重复使用列。固定权重的允许 j 集合由

\[
\max\!\left(0,\left\lceil\frac{w-D}{a}\right\rceil\right)
\le j\le
\min\!\left(D,\left\lfloor\frac wa\right\rfloor\right)
\]

给出，是连续整数区间。分别取前 s_w 个 j 和 l，确为原矩阵现成行、列，不需任何非幺模变换。

若列组对应权参数 v>w，该列的实际权为 c−v，所以行列权之和为 c+w−v<c。该块为真零；因此按此顺序所得 minor 下块三角。

对角块全部满足 b=h₀p。设两组首个 j、l 为 j_min、l_min，则 n=2J+j_min+l_min+u+v=n₀+u+v。故该块精确等于同一个单位 scalar 乘

\[
\mathcal H_s(n_0)=
\left[\binom{2(n_0+u+v)}{n_0+u+v}\right]_{0\le u,v<s}.
\]

其余下三角块可含任何更高 c_H，均不影响此 minor 的行列式。特别不需要对 H>h₀ 的方向常数假定非零。

## 5. Hankel 乘积归一及每个 factorial 参数的单位性

中央二项式的准确矩表示是

\[
\binom{2k}{k}=\frac1\pi\int_0^4
\frac{x^k}{\sqrt{x(4-x)}}\,dx.
\]

Andréief 恒等式及 x_i=4t_i 给

\[
\det\mathcal H_s(n_0)
=\frac{4^{sn_0+s(s-1)}}{\pi^s s!}
S_s(n_0+\tfrac12,\tfrac12,1).
\]

此 Selberg 归一与 Forrester–Warnaar §1.1 式 (1.1)–(1.2) 一致。α=n₀+1/2>0、β=1/2>0、γ=1，满足其收敛域。代入后，第 v 个 Gamma 因子为

\[
\frac{\Gamma(n_0+v+1/2)\Gamma(v+1/2)(v+1)!}
{(n_0+s+v-1)!}
=\frac{\pi(v+1)}{4^{n_0+2v}}
\frac{(2n_0+2v)!(2v)!}
{(n_0+v)!(n_0+s+v-1)!}.
\]

乘积中的 π^s、∏(v+1)=s! 及
4^{Σ(n₀+2v)}=4^{sn₀+s(s−1)} 精确消掉外部因子。因此

\[
\det\mathcal H_s(n_0)
=\prod_{v=0}^{s-1}
\frac{(2n_0+2v)!(2v)!}
{(n_0+v)!(n_0+s+v-1)!}.
\]

源稿 (5.1) 无漏掉的 2、4、π 或 s! 因子。Krattenthaler §2.7 是 Hankel/矩及正交多项式方法的背景入口；本具体移位中央二项式公式由上面的 Selberg 推导独立确定，不假托该节已直接列出相同式子。

由于两组末项 j、l 都≤D，n₀+2s−2≤n_max=2J+2D。四种 factorial 参数分别满足

\[
\begin{aligned}
2n_0+2v&\le2(n_0+s-1)\le2n_{\max}<p,\\
2v&\le2s-2\le n_{\max}<p,\\
n_0+v&\le n_{\max}<p,\\
n_0+s+v-1&\le n_0+2s-2\le n_{\max}<p.
\end{aligned}
\]

全部非负；包括 n₀=0、s=1 时的 0!。分子、分母逐项都是 p 单位，所以 det𝓗_s(n₀) 是 p 单位。这里没有从实正性推出 mod p 非零，也不需知道行列式全部素因子。

块三角行列式因此为单位，严格得到

\[
r_2(\mathfrak p)=\operatorname{rank}(p^2[A;B]\bmod\mathfrak p)
\ge R_D(c)=\sum_w s_w.
\]

## 6. 统一二维主项：下界与上界确实匹配

窗口内令 δ=2W−c=yD，0≤δ<2D，δ 为整数。用缺额 d=W−w，反射网格给 μ_D(w)=μ_D(d)。对于 0≤d≤2D，a≥2 保证 d/a≤D，故

\[
\mu_D(d)=\frac1a\min(d,D)+O_a(1)
\]

统一成立，包括没有格点的短权重间隙。互补权的缺额是 δ−d，仅 0≤d≤δ 有贡献。因 δ≤2D，min(d,δ−d)≤D，遂有

\[
s_w=\frac1a\min(d,\delta-d)+O_a(1).
\]

因此也可不用连续近似而直接算出

\[
R_D(c)=\frac1a\sum_{d=0}^{\delta}\min(d,\delta-d)+O_a(D)
=\frac1a\left\lfloor\frac{\delta^2}{4}\right\rfloor+O_a(D)
=\frac{y^2D^2}{4a}+O_a(D).
\]

另一方面 low×low 块 w<c/2 全零，故任意域上 rank≤2H_D(c)，H_D=#{w≥c/2}。反射后 H_D=#{d≤δ/2}，此处 d≤D，因此

\[
H_D(c)=\sum_{d=0}^{\lfloor\delta/2\rfloor}
\left(\frac da+O_a(1)\right)
=\frac{\delta^2}{8a}+O_a(D).
\]

上下界夹逼给

\[
r_2(\mathfrak p)=\frac{y^2}{4a}D^2+O_a(D),
\]

误差对全部 y∈[0,2) 及全部 𝔭|p 一致；不依赖 J 或未知有限域消去。源稿的 O_M(D) 表述有效。y=0 附近只有一致渐近式，不能声称那里也统一 Θ(D²)；固定 ε≤y≤2−ε 时才有真实 Θ(D²)=Θ(p²)。源稿已保留这一边界。

## 7. 第二层质量、Smith 解释及准确停点

记

\[
T_D=2aJ/D+2(a+1),\quad
F(y)=y^2/(4a).
\]

素数窗口为 D(T_D−2)/h₀<p≤DT_D/h₀，y=T_D−h₀p/D。J/D→κ 时两端皆在固定正倍数 D 的尺度内。普通 PNT 的 θ(x)=x+o(x) 在 [0,CD] 上一致为 o(D)，对 F 作 Stieltjes 分部求和得到

\[
\sum_{p\text{ 在窗口}}F(T_D-h_0p/D)\log p
=\frac D{h_0}\int_0^2F(y)\,dy+o(D)
=\frac{2D}{3ah_0}+o(D).
\]

统一 O(D) 秩误差乘窗口内 O(D) 的 θ 质量，仅为 O(D²)。固定坏素数最终离开窗口；额外 p² 条件亦最终自动成立。因 p 未分歧，Σ_(𝔭|p)f_𝔭=r，且各 place 的秩主项相同，准确写成

\[
\sum_{p\text{ 在窗口}}\sum_{\mathfrak p\mid p}
r_2(\mathfrak p)\log N\mathfrak p
=\frac{2r}{3ah_0}D^3+o(D^3).
\]

无需假定每个有限 D、p 的各 place 秩完全相等；统一误差已足够。也无需分裂素数密度定理或短区间 PNT。

完整矩阵在此处至多双层，所以 Smith 的 r₂ 恰是 λ=−2 的个数。上述质量只计这一个“第二层”；相同 invariant factors 对完整负赋值和的贡献为两倍。原 fractional Γ 的指数却是 −Σλ_i，可能有正 λ_i 抵消。因此此真实 D³ 正质量既不是 logΔ 的下界，也不是主猜想或容量路线的否定。

本次可冻结的新增结论是：h₀≤(L−2)/2 时，指定比例窗口内原完整 leading matrix 有显式单位 minor、真实二维秩主项，以及精确第二层质量；h₀>(L−2)/2 时，整个安全 t<p 范围的最高层为零。正 Smith 内容、λ=−1、t≥p 的完整 boundary/内部窗口及全嵌入联合容量仍未决。

## 8. 核读来源与源状态

- 审读目标：`BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md`，上述 SHA-256 已实际核验
- 原归一、simplex moments 与 Euler–Stokes：`CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md` §§3–5
- 已审 Cartier 及原完整方向映射：`GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md` §§2–4
- 完整 `TopFull` 及 t≥p 边界：`GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md` §§1、3、5
- 同一原 signed Gram、整数 B 和最终基：`BROWN_SIGNED_TARGET_MATRIX_ZH.md` §§2、4
- 同一 stack 的 Smith/零块接口：`BROWN_CARRY_ZERO_BLOCK_SMITH_ZH.md` 及其独立审读
- C. Krattenthaler, *Advanced Determinant Calculus*, §2.7：<https://arxiv.org/abs/math/9902004>；指定节全文已核读
- P. J. Forrester–S. O. Warnaar, *The importance of the Selberg integral*, §1.1 式 (1.1)–(1.2)：<https://arxiv.org/abs/0710.3981>；指定公式全文已核读

本次没有修改数学源稿，没有运行外部脚本或有限参数扫描，没有用数值样本代替全参数证明。

## 9. 审定状态版的独立最终读回

2026-10-01。再次实际读取作者更新后的源稿，终源 SHA-256 为

`aaaf9e03f3fcd495f1480ac1725c39e9845bf6a5772f50f9193049afff593727`。

仅将首句“2026-10-01。新稿，已通过独立审读，见 [BROWN_ACTUAL_TOP_RANK_HANKEL_REVIEW_ZH.md](BROWN_ACTUAL_TOP_RANK_HANKEL_REVIEW_ZH.md)。”精确反替换为“2026-10-01。新稿，待独立审读。”，所得完整字节串 SHA-256 恰为本次审读输入

`ef04be9400af35f3f649553f770c560887384f13c61e66d3a3cbe64c82c1932e`。

因此数学内容逐字未变，仅首句状态及审读链接更新。本节只记录最终状态读回，不增加数学结论；作者源稿未由审读者改写。
