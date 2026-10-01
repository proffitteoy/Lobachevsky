# Full-grid 真零块与最高 Smith 层节省：独立审读

2026-10-01。审读源：`BROWN_CARRY_ZERO_BLOCK_SMITH_ZH.md`，SHA-256

`754679772eb552e82a8d3e4aab1f407e8b8b2db21cf50f152fea611aa2cabc2f`。

**裁决：源稿 §§0–7 的数学结论，在明确继承的同对象、满列秩假设下通过。** 移动窗口确实给原实际矩阵的 low×low 零块；rank≤min(A_D,2H_D) 不依赖任何主压缩块为单位的假设。它给同一最大 fractional 格 Γ 的真正局部改进，与已有 carry-row 预算可逐素数精确去重。额外 D³ 常数为 r/[2(L−2)]，统一格点误差、移动端点及 PNT 使用均正确。未发现需要更改数学正文的错误；源稿保持不变。

量词须按前置稿理解：固定 M、原实圆分域 K、非零整数方向 q、最终基 V^J R^iV^j，以及使 signed Gram 定号的已选整数 shift J(D)。条目零块和有限计数对任意整数 D≥1、J≥0 都成立；把 Γ 作为满 fractional 格并写其 N 个有限 Smith 指数，则使用已继承的 stack 满列秩。这里不额外声称任意未经定位的 J 都使 signed Gram 定号。渐近式限于固定 M、q 与 J/D→κ<∞。

## 1. 输入仍是完整 high-pole 余项

在最终单项式基下，同一 entry 的参数仍为

\[
h=i+k,\quad n=2J+j+l,\quad t=2n,\quad m=Ln+h,\quad b=m-t=(L-2)n+h.
\]

分子为

\[
4^nR^hH_L^{2n}=(-1)^n(zw)^h(z^L-w^L)^{2n}.
\]

没有另引分母归一化，没有改变方向 q，也没有换成 primitive 权重。前置 `OUTER_CARRY_STACK_WINDOW` 已审定的输入是：对 p≥5、p∤2M，若 p>max(t,b)，则完整代数余项在每个 𝔭|p 处赋值≥−1。输入涵盖全部 Euler boundary，不只是 simple-pole 的径向项。

其关键机制与本稿使用一致：t<p 使 Euler 系数 p 整；非零频率 2Le 的 0<|e|≤n<p 使频率分母为单位；完整 boundary 只有一次多项式积分。当 p≤m=t+b<2p 时，t,b<p 给外系数 binom(m,t) 恰一份 p，抵消 simple-pole 可能的第二层。若 m<p，径向外分母本来为单位。方向组合的整数 q、ν_a∈O_K 只会保持或提高赋值，不需另加 p∤q 的条件。

## 2. 移动窗口同时保证最大 degree 的安全性

置 a=L−2≥2、U=J+D≥1，窗口为

\[
2aU<p\le2aU+2D.
\]

因此

\[
p>2aU\ge4U=t_{\max},\qquad p\ge2aU+1\ge5.
\]

实际最大半次数是 m_max=2(a+2)U+2D。因 D≤U，

\[
\begin{aligned}
p^2-(2m_{\max}+2)
&\ge(2aU+1)^2-4(a+2)U-4D-2\\
&\ge4a^2U^2-12U-1\\
&\ge16U^2-12U-1\\
&=3+(U-1)(16U+4)\ge3.
\end{aligned}
\]

所以源稿 (2.2) 对最小允许参数也严格成立，不需要遗漏一个小 D 例外。

同对象的安全式 2L_(2m)^2 α^(2n)A_entry∈O_K 中，p 处的 α 和 2 都是单位，而 p²>2m_max 使每个 LCM 最多含一份 p。因此整个实际 A 至多双层，p²[A;B] 在该 DVR 上为整矩阵。B 是原整数矩阵；并未对任何未知 period 作模 p 约化。原 K 在 p∤M 处不分歧，故各 𝔭|p 处可用 p 作 uniformizer，并取 v_𝔭(p)=1。

## 3. 原矩阵中的实际零块与两个 rank 上界

令 c=p−2aJ，w=i+aj，w′=k+al。于是

\[
b=2aJ+w+w′.
\]

若 w+w′<c，则 b<p；同时全矩阵已满足 t<p。完整 carry 输入遂给

\[
p^2A_{(i,j),(k,l)}\equiv0\pmod{\mathfrak p}.
\]

将索引分成低权集合 w<c/2 与高权集合 w≥c/2，后者的大小正是 H_D(p)。两个低权索引之和严格小于 c，故同步重排行列后的实际矩阵为

\[
T:=p^2A\bmod\mathfrak p=
\begin{pmatrix}0&C\\C^t&E\end{pmatrix}.
\]

把 T 写成

\[
\begin{pmatrix}0&0\\C^t&E\end{pmatrix}
+\begin{pmatrix}0&C\\0&0\end{pmatrix},
\]

前一矩阵仅有 H_D 个可能非零的行，后一矩阵仅有 H_D 个可能非零的列。因此在任意 residue field 上都有 rank(T)≤2H_D。即使不使用对称性，按相同索引分割的零 low×low 块也足够证明这个界。它完全没有把某个 principal compression 假定为可逆。

另因 w′≤(a+1)D，所有 w<c−(a+1)D 的行均为零，故 rank(T)≤A_D。边界等号保留在 A_D 内是正确的：该处不满足要求的严格不等式，不能直接判为零行。

底部 p²B mod𝔭 为零，所以堆叠后 rank 不变。于是对于同一整个 stack S=[A;B]，

\[
\operatorname{rank}(p^2S\bmod\mathfrak p)
\le\min\{A_D(p),2H_D(p)\}.
\]

没有引入 q 的 generic 非消去、split-prime 条件或 finite-field unit 假设；特殊方向产生额外相消只会改善该界。

## 4. 同一 Γ 的 Smith 指数与 covolume 方向

原 stack 的满列秩来自已冻结的定号 Gram：Ac=Bc=0 蕴含 Gc=0，从而 c=0。无需另假定 A 或 B 单独可逆。

在 O_(K,𝔭) 上，局部幺模变换给

\[
USV=\begin{bmatrix}\operatorname{diag}(p^{\lambda_1},\ldots,p^{\lambda_N})\\0\end{bmatrix},
\quad\lambda_1\le\cdots\le\lambda_N.
\]

因 p²S 为整矩阵，所有 λ_i≥−2；局部幺模变换在 residue field 上仍可逆，所以

\[
r_2:=\operatorname{rank}(p^2S\bmod\mathfrak p)
=\#\{i:\lambda_i=-2\}.
\]

最大 simultaneous 格 Γ=S^(-1)O^(2N) 的局部基相对于 O^N 的指数是 −λ_i，故 d_𝔭=−Σ_iλ_i。其余 N−r₂ 个指数至少为 −1，因此

\[
d_{\mathfrak p}\le2r_2+(N-r_2)=N+r_2
\le N+\min\{A_D,2H_D\}.
\]

这一方向正确，且确实允许 Γ 大于 O^N、Δ<1。正 Smith 指数使 d_𝔭 更小；不能把上述不等式改成等式，也不能把 d_𝔭 换成只累计负指数的另一个格。源稿没有犯这两种错误。

## 5. 逐素数替换 carry-row 预算，未重复扣款

固定行 (i,j)，原 carry-row 因子使用

\[
n_*=2J+j+D,\quad h_*=i+D,\quad
m_*=Ln_*+h_*,\quad t_*=2n_*,\quad
b_*=2aJ+w+(a+1)D.
\]

首先 t_*≤4U<p。其次

\[
\min_{i,j}2m_*-[2aJ+2(a+1)D]
=(2L+4)J+4D>0.
\]

故窗口中的每个 p 对每一行都满足 p≤2m_*，而 p²>2m_max≥2m_*。原 LCM 平方的指数恰为 2；carry-row 因子是否删去一份 p，仅由 max(t_*,b_*)<p 决定。已知 t_*<p，所以精确剩余指数为

- b_*<p：1
- b_*≥p：2

后者的行数正好是 A_D(p)，因此每个 𝔭|p 处旧行预算为 N+A_D(p)，不是近似值。

这里可作局部替换，而不只是从一个全局实数不等式机械相减。因为局部同样有 Γ⊃Λ=Γ∩O^N；行清分母映射的有限 image 群给 Λ 的局部 index 上界，再给 d_𝔭≤Σ_rows v_𝔭(δ_row)。所以在每一个 place 上都有旧预算，窗口内可换成第 4 节的新预算，窗口外保持原预算。

定义

\[
E_D(p)=A_D(p)-\min\{A_D(p),2H_D(p)\}
=\max\{A_D(p)-2H_D(p),0\}.
\]

对有理素数 p，Norm 指数是 Σ_(𝔭|p)f_𝔭d_𝔭。因 p 未分歧且 Σf_𝔭=r，所有 place 合计可以安全削去恰 rE_D(p) 份 p 的旧预算。记 P_car,D 为前置稿的实际 carry-row 范数乘积，则有限 D 的严格上界是

\[
\Delta_D\le P_{\rm car,D}
\prod_{\substack{2a(J+D)<p\le2aJ+2(a+1)D\\p\nmid2M}}
p^{-rE_D(p)}.
\]

这是本稿额外节省与前置 rg_L 去重的明确接口。固定坏素数及 α 的 ramified 成本完整保留。这里的“恰”指可替换的显示预算差，不是声称真实 Δ 的局部指数恰达上界。

## 6. 统一格点计数及非负截断

置 y=[2aJ+2(a+1)D−p]/D∈[0,2)。对索引作反射 (i,j)↦(D−i,D−j)，则

\[
A_D(p)=\#\{(i,j)\in\{0,\ldots,D\}^2:i+aj\le yD\},
\]

\[
H_D(p)=\#\{(i,j)\in\{0,\ldots,D\}^2:i+aj\le yD/2\}.
\]

单位方形内的直线截域边界长度对 y∈[0,2] 一致有界；边界相交的小方格只有 O_a(D) 个。因此两项计数均为 D² 倍面积加 O_a(D)，包含全部阈值等号和 y=0、1、2 的边界情形。

因 a≥2，y≤2≤a，不发生 v=1 一端的面积截断。面积分别为

\[
\mathcal A_a(y)=
\begin{cases}
y^2/(2a),&0\le y\le1,\\
(y-1/2)/a,&1\le y\le2,
\end{cases}
\qquad
\mathcal H_a(y)=y^2/(8a).
\]

令

\[
F_a(y)=\mathcal A_a(y)-2\mathcal H_a(y)
=\begin{cases}
y^2/(4a),&0\le y\le1,\\
(-y^2+4y-2)/(4a),&1\le y\le2.
\end{cases}
\]

它在整个区间连续且非负；第二段分子为 2−(y−2)²≥1。有限格点层面不可直接假定 A_D≥2H_D，但 x↦max(x,0) 为 1-Lipschitz，故上节精确截断给

\[
E_D(p)=D^2F_a(y)+O_a(D)
\]

一致成立。源稿对这个细节的渐近处理有效，没有把连续非负性偷换成未经证明的有限计数不等式。

两段积分为

\[
\int_0^1F_a(y)dy=\frac1{12a},\qquad
\int_1^2F_a(y)dy=\frac5{12a},
\qquad
\int_0^2F_a(y)dy=\frac1{2a}.
\]

## 7. 移动窗口的 PNT 累积与最终常数

设 T_D=2aJ/D+2(a+1)→T=2aκ+2(a+1)。窗口为 D(T_D−2)<p≤DT_D，且其全部端点处于 [0,CD] 内。PNT 的 θ(x)=x+o(x) 蕴含

\[
\sup_{0\le x\le CD}|\theta(x)-x|=o(D).
\]

F_a 在 [0,2] 的上界和总变差固定。因此对移动端点作 Stieltjes 分部求和，误差仍一致为 o(D)，得到

\[
\sum_{D(T_D-2)<p\le DT_D}
F_a(T_D-p/D)\log p
=D\int_0^2F_a(y)dy+o(D).
\]

此处只使用普通 PNT 在固定倍数 D 的尺度，不需要短区间素数定理，也不需要对 J−κD 的速度作更强假设。固定 M 时窗口下端≥2aD→∞，排除 p|2M 最终甚至不再删除任何窗口素数。

乘 D² 后，格点误差累计至多

\[
O_a(D)\,[\theta(DT_D)-\theta(D(T_D-2))]=O_{a,\kappa}(D^2).
\]

故

\[
\sum_{p\text{ 在窗口且 good}}E_D(p)\log p
=\frac{D^3}{2a}+o(D^3).
\]

前置显示行预算满足 log P_car,D/(DN)→C_row(M,κ)−r(4κ+3)，而 DN=D³+O(D²)。与第 5 节逐素数乘积界合并，严格得到

\[
\limsup\frac{\log\Delta_D}{DN}
\le C_{\rm row}(M,\kappa)-r(4\kappa+3)
-\frac{r}{2(L-2)}.
\]

额外系数与 κ 无关是合理的：κ 只平移这个宽度 2D 的素数窗口，反射后的角区计数函数及普通 PNT 的一阶质量不变。该结论是同一 Δ 的上界，不是其真实 D³ 主项的等式。

## 8. 粗容量证书及结论范围

写 ℓ=log Φ_M(1)≥0。前置常数

\[
C_{\rm row}=(3rL+2\ell)(2\kappa+3/2)+9r/2
\]

在扣除 r(4κ+3)+r/[2(L−2)] 后，关于 κ 的导数为 (6L−4)r+4ℓ>0。指定主嵌入 rectangle 项也非减，指定其它嵌入原点 polydisc 项非减且非负。因此同一显示粗证书仍至少为

\[
\frac92rL+\frac32r-\frac{r}{2(L-2)}
+\log(\pi^2/64)>0.
\]

例如其前三项对 L≥4 至少为 77r/4，已足以严格盖过固定负对数项；无需任何参数扫描。源稿关于这个特定粗证书仍未过负阈值的判定正确。它不是实际 Δ 或真实联合域容量的下界，也没有证明其它证书或有限 D 不可能成功。

当 y 位于远离 0 的固定缩放子区间时，所给 rank 上界本身是 Θ(D²)，而 p=Θ(D)。这不证明实际 rank 是 Θ(D²)，也不排除实际 rank=O(p)；仅说明本稿尚未给出整个正比例宽度窗口上的 O(p) 估计。靠近 y=0 的窄端区另有更小上界，不应误写成那里也一致为 Θ(D²)。

本次可冻结的是：全实际矩阵最高层真零块、rank≤min(A_D,2H_D)、同一 fractional Γ 的局部 Smith 上界、与 carry-row 精确去重，以及额外 r/[2(L−2)] 的 D³ 安全节省。仍未解决内侧完整 high-pole residue rank、单层 invariant factors、精确 Smith 净量或真实 CT 联合域容量。

## 9. 核读与源状态

- 本次初审源：`BROWN_CARRY_ZERO_BLOCK_SMITH_ZH.md`，SHA-256 `754679772eb552e82a8d3e4aab1f407e8b8b2db21cf50f152fea611aa2cabc2f`
- 前置完整 carry 输入：`BROWN_OUTER_CARRY_STACK_WINDOW_ZH.md`，当前状态修订版 SHA-256 `e8d8476854474b0339044d6567e28af8d411bf0d7dab6b92a1eb314b080db595`；已独立逐字节确认仅首句状态与链接变化，复原该句即得原数学审定源 `09dc13092222e8c1b28044f14e0654f266fd210b4427279af8892c45490ddccb`
- 前置独立审读：`BROWN_OUTER_CARRY_STACK_WINDOW_REVIEW_ZH.md`；末尾 §9 已追加状态冻结读回，追加后 SHA-256 `365d0c52a76cbba75622141290455fb5ce50a38b4e6e00e457a68fff9319b25c`
- 原最大格与常数：`BROWN_CT_FULL_NORM_AND_CONTENT_ZH.md`，SHA-256 `0a64166cdd92d6c9b79a70080b3bc806f1775bbb3342f9fc1ca41009ad5f8e0b`；同时核读 `BROWN_CT_ROW_CLEARING_AUDIT_ZH.md`
- 原最终基、整数 B 与定号前提：`BROWN_SIGNED_TARGET_MATRIX_ZH.md`，SHA-256 `e7fc38f855c6835a1454e94dcd341d374a962337b8832095496565110454cd2f`

本审读没有修改任一数学源稿，没有运行有限参数扫描或以数值样本代替全参数证明。前置审读的唯一改动为已获明确要求的末尾状态读回追加。

## 10. 审定状态版的另一次独立窄读回

2026-10-01。另由 `ACTUAL_TOP_RANK_HANKEL` 的独立审读者实际读回本稿源文件；当前 `BROWN_CARRY_ZERO_BLOCK_SMITH_ZH.md` 的 SHA-256 为

`4b961363c63be2bf15fcc635f96e07a84f2add6bfff3f418ecdd9d7739fc2e69`。

仅将首句“2026-10-01。新稿，已通过独立审读，见 [BROWN_CARRY_ZERO_BLOCK_SMITH_REVIEW_ZH.md](BROWN_CARRY_ZERO_BLOCK_SMITH_REVIEW_ZH.md)。”精确反替换为“2026-10-01。新稿，待独立审读。”，所得完整字节串 SHA-256 恰为原审定输入

`754679772eb552e82a8d3e4aab1f407e8b8b2db21cf50f152fea611aa2cabc2f`。

据此确认数学内容逐字未变，仅首句审定状态及链接更新。本次只在本审读末尾追加此独立状态读回，未改源稿或本审读既有数学正文。
