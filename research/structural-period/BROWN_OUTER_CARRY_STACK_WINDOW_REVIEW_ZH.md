# 外侧 carry 零窗与逐行 D³ 节省：独立审读

2026-10-01。审读源：`BROWN_OUTER_CARRY_STACK_WINDOW_ZH.md`，SHA-256

`09dc13092222e8c1b28044f14e0654f266fd210b4427279af8892c45490ddccb`。

**裁决：正文 §§0–7 的显示结论在其继承的同对象假设下通过；没有发现需修改的数学错误。** 窗口确实控制完整 high-pole 余项及完整 stack，而不只是 simple-pole 的局部项。逐行删除一份素数合法，三个 $g_L$ 及 §6 的非负性范围均正确。以下补全关键算术、Smith 方向及渐近核验。源稿保持不变；本审读不依赖有限表外推。

继承假设包括：M≥3、L=M/gcd(M,2)≥2、原实圆分域 K，原来的非零整数方向 q，以及使最终 Gram 非退化的已选整数 shift J(D)。条目清分母和 $g_L$ 的计算本身对任意非负整数 J 都成立；最大格的满秩结论则使用已冻结的 signed Gram 假设。这里没有重新声称任意未定位的 J 都令 signed Gram 定号。

## 1. 同一个 numerator、同一 Euler 展开

最终函数基为 $f_{i,j}=V^J R^iV^j$。行列相乘后

\[
h=i+k,\quad n=2J+j+l,\quad t=2n,\quad m=Ln+h,\quad b=m-t=(L-2)n+h\ge0.
\]

在 z=x+iy、w=x−iy 中，实际 numerator 是

\[
F_{h,n}=4^nR^hH_L^{2n}=(-1)^n(zw)^h(z^L-w^L)^{2n}.
\]

故系数在 Z 中，不再有额外 $4^n$ 分母。展开项的指数为

\[
r=h+L(2n-j),\quad s=h+Lj,\quad r-s=2L(n-j).
\]

对角 j=n 的系数正是 $\binom{2n}{n}$，其单项式是 $R^m$；非零频率为 $2Le$，0<|e|≤n。额外 R^h 不改变频率或各圆顶点的至少 2n 阶消失。

对次数 2m 的齐次 F，原 Euler–Stokes 递推逐次给

\[
I_t=(-1)^t\binom mt I_0+\sum_{k=1}^t\gamma_{t,k}B_k,
\qquad
\gamma_{t,k}=\frac{(-1)^{t-k}\binom{m-k}{t-k}}
 {2t\binom{t-1}{k-1}}.
\]

由 binomial-row LCM 恒等式，$2L_t\gamma_{t,k}\in\mathbb Z$。t=0 时 boundary 和为空，无须使用带 t 分母的式子。当前 t=2n 为偶数，simple-pole 项的符号为正，所以源稿 (1.1) 的系数及符号均正确。

完整 boundary 是

\[
B_k=\alpha_a^{-k}\int_0^1E_k(v)\,dv,\qquad
E_k(v)=\frac{F_{h,n}(z(v),w(v))}{v^k(1-v)^k}.
\]

在 k≤2n 时，完整端点消失保证 E_k 是次数≤2m−2k 的整系数圆分多项式；配对反射后属于原实域。这里是先对完整 F 作精确多项式除法，再积分。没有把单独发散的 monomial boundary 拆成积分。

非径向 simple-pole 配对公式只有一个频率分母及一次次数≤2m−1 的多项式积分。其反对称 Laurent numerator 已被 $Z-Z^{-1}$ 整除；不存在另漏的一份正弦分母。径向余项为

\[
-\binom{2n}{n}\sum_{j=0}^{m-1}\mu_j(X_a),\qquad
\mu_j(X)=\frac1{2j+2}\int_0^1[1-(2-X)v(1-v)]^j\,dv.
\]

后式也可独立由 simplex 参数 $(u,v)=s(1-y,y)$、Jacobian s，先积 $\int_0^1s^{2j+1}ds$ 得到。故所有分母层均有明确来源，未从 primitive Hermite 对象借用其它清分母结论。

## 2. 全部 good 素理想上的完整单层界

设 p≥5、p∤2M、p>max(t,b)。因 t,b 为非负整数，

\[
t,b\le p-1,\quad m=t+b\le2p-2,\quad 2m+2\le4p-2<p^2.
\]

p 在原圆分域及其子域未分歧，故可取 $v_{\mathfrak p}(p)=1$。每个 $\alpha_a=2-\zeta^a-\zeta^{-a}$ 及 2L 都是 good 处单位。以下估计同时对全部目标 a、全部 $\mathfrak p\mid p$ 成立。

### 2.1 完整 boundary 不产生第二层

t<p 使 2L_t 为 p 单位，故所有 γ 为 p 整。每个 E_k 的一次积分只出现不超过 2m−2k+1 的整数分母；所有这些数都小于 p²，最多带一份 p。再乘单位 $\alpha_a^{-k}$，各 $\gamma_{t,k}B_k$ 的赋值均≥−1。有限求和不会降低此下界。

### 2.2 非径向 simple-pole 不产生第二层

因 t=2n<p，有 n<p；每个非零频率 2Le 的 e 满足 0<|e|≤n<p，所以全部频率分母为 p 单位。剩下一次多项式积分的整数分母≤2m<p²，故非径向部分赋值≥−1。

### 2.3 唯一可能的径向第二层被完整外系数消去

- 若 m<p，则 j+1≤m<p，故奇素数 p 不整除任何 2j+2。μ_j 的一次积分仍最多一层，所以整个 simple-pole 余项已满足≥−1；整数 $\binom mt$ 不会恶化它
- 若 p≤m≤2p−2，则 t,b<p，二者相加恰发生一次 base-p carry。直接 Legendre 计算给
  \[
  v_p\binom mt=\lfloor m/p\rfloor-\lfloor t/p\rfloor-\lfloor b/p\rfloor=1.
  \]
  simple-pole 余项最多两层：径向外因子 2j+2 与一次积分分母各最多一层。乘上这份精确 carry p 后，整个 simple-pole 项最多一层

合并 2.1–2.3，得到源稿完整结论

\[
v_{\mathfrak p}(A_{h,n,a})\ge-1.
\]

固定整数 q 及整系数 ν_a 的方向和同样满足此界。此处没有要求 q 模 p generic，也没有使用某一 Frobenius 分裂类型。即使若干项进一步相消也只会改善结论。

源稿限定 p≥5 是有效且安全的；它使 $2m+2<p^2$ 自动成立。p=2、3 和 p|M 没有被此论证误删。

## 3. 全矩阵零窗与 Smith/covolume 方向

全部条目满足

\[
t\le4J+4D,\qquad b\le(L-2)(2J+2D)+2D.
\]

因此 p>W_D 且 p good、p≥5 时，每个 A 条目至少为 $p^{-1}$ 级；B 原来为整数。于是对完整 $S=[A;B]$，

\[
pS\in\operatorname{Mat}_{2N\times N}(\mathcal O_{K,\mathfrak p}),
\qquad p^2S\equiv0\pmod{\mathfrak p}.
\]

这里 bottom block B 也在同一个 stack 内，没有更换矩阵或 coefficient lattice。源稿对完整零矩阵的表述正确。

继承前置定号 Gram 的满列秩后，可在 DVR 上写

\[
USV=\begin{bmatrix}\operatorname{diag}(p^{\lambda_1},\ldots,p^{\lambda_N})\\0\end{bmatrix},
\quad U,V\text{ 局部幺模},\quad \lambda_1\le\cdots\le\lambda_N.
\]

因为 pS 整，全部 λ_i≥−1。对最大 simultaneous 格 $\Gamma=S^{-1}\mathcal O^{2N}$，局部基的指数为 −λ_i，故相对 covolume 的局部指数为

\[
-\sum_i\lambda_i\le N.
\]

这与原 Γ、Δ 的方向一致；若写全局有理 covolume 的 p 指数，须对各 $\mathfrak p\mid p$ 加入剩余次数 $f_{\mathfrak p}$，即 $v_p(\Delta)=-\sum_{\mathfrak p\mid p}f_{\mathfrak p}\sum_i\lambda_{\mathfrak p,i}$。good p 未分歧使其由上述界至多 rN。

一般在 λ_i≥−2 的前提下，

\[
\operatorname{rank}(p^2S\bmod\mathfrak p)=\#\{i:\lambda_i=-2\}.
\]

本窗口该数为零；因为已知 λ_i≥−1，下一矩阵的 rank 才满足

\[
\operatorname{rank}(pS\bmod\mathfrak p)=\#\{i:\lambda_i=-1\}.
\]

源稿没有把两个 rank 混为一谈。特别，零最高层本身既不证明下一 rank 为 O(p)，也不证明 Γ 的局部 covolume 为单位或 Δ 的真实净量非正。

## 4. 每行删除一份 p 的精确核验

固定行 (i,j)，使用源稿 n_*、h_*、m_*、t_*、b_*、w_*。因为 L≥2，对任意列均有

\[
t\le t_*,\quad b\le b_*,\quad m\le m_*,\quad n\le n_*.
\]

又 t_*+b_*=m_*，故 $m_*/2\le w_*\le m_*$。对被 (4.1) 删除的 good p≥5，

\[
w_*<p\le2m_*,\quad m_*\le2p-2,\quad p^2>2m_*.
\]

因此原 $L_{2m_*}^2$ 中 p 的指数恰为 2，除以该 p 后恰余 1；乘积确实为原 LCM 平方的整数约数。

每个该行条目同时满足 p>max(t,b)，已由 §2 完整证明只需一层 p，故删除安全。这里即使 p>2m 对某个较小条目、该条目其实不需 p，保留一层也只是多清而非欠清。

对未删除的素数，仍保留原安全 $2L_{2m_*}^2$ 的指数。原条目有 $2L_{2m}^2\alpha^{2n}A\in\mathcal O_K$，m≤m_* 及 n≤n_* 使其被行因子支配；bad 处 α 的 ramified 成本完整保留。故源稿 δ 确实清掉这一行的全部 A entries。

本论证按每个素数逐一完成，无须声称二参数 E_car 构成整除链。尤其不能把单 entry 的 carry 改进未经这一步就直接用于行最大值；源稿已经给出必要支配。

B 为整数，映射

\[
\mathcal O_K^N\longrightarrow\bigoplus_{i,j}\delta_{i,j}^{-1}\mathcal O_K/\mathcal O_K,
\qquad c\longmapsto Ac\bmod\mathcal O_K^N
\]

的核是原小格 Λ。目标群大小为 $\prod_{i,j}|\operatorname{Norm}\delta_{i,j}|$，因而

\[
\Delta_D\le I_D\le\prod_{i,j}|\operatorname{Norm}\delta_{i,j}|.
\]

这正确处理了 row 清分母与 column 格的不同方向。

## 5. PNT 与三个 g_L：真实证书主项

写 ψ 为 Chebyshev prime-power 函数，θ 为 prime 函数。因删除的固定例外素数只有有限个，

\[
\begin{aligned}
\log E_{\rm car}(m_*,t_*)
&=2\psi(2m_*)-\theta(2m_*)+\theta(w_*)+O_M(1)\\
&=2m_*+w_*+o(m_*)\\
&=3m_*-\min(t_*,b_*)+o(m_*).
\end{aligned}
\]

$w_*\in[m_*/2,m_*]$ 保证这里的 PNT 误差一致。在 J/D→κ<∞ 时，所有行的 m_*≤CD；等价地 $\sup_{0\le x\le CD}|\psi(x)-x|=o(D)$ 及 θ 的相同估计给 N 行总误差 o(DN)。有限固定素数及因子 2 的累计代价至多 O(N)，不改变 D³ 项。

有理整数 E 的 K-范数贡献 r log E；

\[
\operatorname{Norm}_{K/\mathbb Q}\alpha=\Phi_M(1),\qquad
\log|\operatorname{Norm}\delta|=r\log2+r\log E+2n_*\log\Phi_M(1).
\]

因此 α 的线性成本没有消失。相对已冻结的 $C_{\rm row}$，本次精确减少的是

\[
r\int_0^1\int_0^1\min\{2(2\kappa+v+1),\ (L-2)(2\kappa+v+1)+u+1\}\,du\,dv.
\]

各情形独立计算如下。

### L=2

此时 b_*=h_*，且每行 $2n_*-h_*=4J+2j+D-i\ge0$。故最小值恒为 h_*，积分为 3/2。

### L=3

令 $a=2\kappa\ge0$。最小值为 $n+h-(h-n)_+$。正部积分只在 $0\le v\le1-a$、$v+a\le u\le1$ 存在，故

\[
\int_0^1\int_0^1(u-v-a)_+\,du\,dv
=\begin{cases}
\int_0^{1-a}(1-v-a)^2/2\,dv=(1-a)^3/6,&0\le a<1,\\
0,&a\ge1.
\end{cases}
\]

所以

\[
g_3(\kappa)=2\kappa+3-(1-2\kappa)_+^3/6.
\]

正部的方向、三次幂、系数 1/6 及折点 κ=1/2 全部正确。

### L≥4

$b_*-t_*=(L-4)n_*+h_*\ge0$，最小值恒为 2n_*，积分为 4κ+3。

因此源稿 (0.3)–(0.4) 成立。更准确地，显示 row-certificate 的 log/(DN) 确有极限 $C_{\rm row}-rg_L$；真实 Δ 仅得 limsup 上界。这个区分必须保留。

## 6. 改进后指定粗证书的单调性与正下界

记 $\ell=\log\Phi_M(1)\ge0$。冻结稿给

\[
C_{\rm row}(M,\kappa)=(3rL+2\ell)(2\kappa+3/2)+9r/2,
\quad C'_{\rm row}=6rL+4\ell.
\]

- L=2：g'_2=0，所以改进后的 row 常数严格递增
- L=3：κ<1/2 时 $g'_3=2+(1-2\kappa)^2$，κ≥1/2 时 g'_3=2。因此 g'_3≤3，
  $C'_{\rm row}-rg'_3\ge15r>0$
- L≥4：g'_L=4，因此 $C'_{\rm row}-rg'_L\ge(6L-4)r>0$

$S_*\ge\pi^2/4>1$ 使主嵌入 rectangle 项 $(2\kappa+1)\log S_*−\log16$ 非减；其余指定原点 polydisc 项 $\log R_\sigma+(2\kappa+1)\log V_\sigma$ 也非减且非负，因为 R_σ≥1、V_σ≥C_L≥4。因此该显示总常数最小可在 κ=0 作下界，得到源稿 §6 的

\[
\frac92rL+\frac92r+\log(\pi^2/64)-rg_L(0).
\]

这里 $g_2(0)=3/2$、$g_3(0)=17/6$、L≥4 时 $g_L(0)=3$。去掉 log 项后的系数分别为

\[
12r\quad(L=2),\qquad91r/6\quad(L=3),\qquad(9L/2+3/2)r\quad(L\ge4).
\]

故统一下界至少 $12+\log(\pi^2/64)>0$。源稿正性及单调性结论无误。

该正下界只是这一个明确的“改进安全 row 因子 + rectangle/原点 polydisc”显示渐近证书的下界，不是实际 Δ 或真正容量的下界。它不排除更深 Smith content、真实联合几何、其它 module 或有限 D 的精细成功。源稿已正确保留此范围。

## 7. 审定与未决接口

可冻结的结果是：完整高极点外侧 carry 单层窗口；整个同一 stack 的最高层为零与 λ_i≥−1；每行逐素数删除一份 p；显示 row 上界的精确 D³ 改进 $rg_L$；指定粗渐近证书仍不能达负阈值。

仍不能据此声称：内侧完整 TopFull 的 rank 为 O(p)，外侧剩余单层 rank 为 O(p)，真实 Δ 的精确主项，或者全范数容量阈值已经为负。源稿 §7 的三个开放接口准确。

## 8. 核读来源与冻结状态

- 初审源：`BROWN_OUTER_CARRY_STACK_WINDOW_ZH.md`，上述 SHA-256
- 前置同对象格及常数：`BROWN_CT_FULL_NORM_AND_CONTENT_ZH.md`，SHA-256 `0a64166cdd92d6c9b79a70080b3bc806f1775bbb3342f9fc1ca41009ad5f8e0b`；并核对其独立总审与 `BROWN_CT_ROW_CLEARING_AUDIT_ZH.md`
- 原 paired Stokes、simplex moment、Euler 系数：`CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md` §§3–5，SHA-256 `ba5ced3c336e29b6c404553db3b4fdcff4e83eb3988c5cad6a76d3b78c6a8103`
- 大素数完整展开交叉核对：`GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md` §§1–2、5，SHA-256 `7cab34d0c87d083d40687bfc413695320b17df0619ceab2eaf72f85050976d55`
- 同一最终 monomial 基、B 的整数性及 stack 满列秩前提：`BROWN_SIGNED_TARGET_MATRIX_ZH.md` §§2–5

本审读只核验证明与计算，没有修改上述任一源文件，没有将有限计算、generic 非零假设或另一 numerator 的分母结论当成证明。


## 9. 状态修订后的冻结读回（本轮审者追加）

由本轮 `CARRY_ZERO_BLOCK_SMITH` 独立审者于 2026-10-01 完成窄读回。当前源 `BROWN_OUTER_CARRY_STACK_WINDOW_ZH.md` 的 SHA-256 为

`e8d8476854474b0339044d6567e28af8d411bf0d7dab6b92a1eb314b080db595`。

只在内存中将首句状态“2026-10-01。独立新稿，已通过独立审读，见 [BROWN_OUTER_CARRY_STACK_WINDOW_REVIEW_ZH.md](BROWN_OUTER_CARRY_STACK_WINDOW_REVIEW_ZH.md)。”复原为“2026-10-01。独立新稿，待审。”后，逐字节 SHA-256 恰为本审读开头的原冻结值

`09dc13092222e8c1b28044f14e0654f266fd210b4427279af8892c45490ddccb`。

因此此次源修订仅是这一处审定状态与链接，数学正文未变。本轮未写入源稿，也未改本审读 §§0–8 的任何内容；仅追加本节。追加前本审读 SHA-256 为 `6555bc2e99519930031c5c7160673cf299f0c9b7982424578c443e80129ba5c2`。
