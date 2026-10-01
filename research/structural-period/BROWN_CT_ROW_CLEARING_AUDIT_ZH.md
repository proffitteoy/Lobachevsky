# CT 续稿 §§5–7：row-clearing 与粗证书的独立审查

2026-10-01。审查对象为冻结稿 `BROWN_CT_FULL_NORM_AND_CONTENT_ZH.md`，SHA256：

`bde99aaeda078ee273035f8721950b73ba6381fdbaab30d874c532230a039f0c`。

**裁决：§§5–7 的全参数主张通过。** 以下补全 EntryClear、外侧单层、逐素数 row 支配和主项计算中压缩掉的证明。未更改源稿；不以有限扫描作证明。此裁决不独立审定 §§1–4，也不证明真实 Smith 净量或负阈值。

## 1. 同一 full-grid numerator 与 EntryClear

直接核读 `CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md` §§3–5 的矩公式、paired Stokes 公式及 Euler 展开，以及 `CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md` §1 的最小频率替换。这里使用 full-grid 原证明，不移植 primitive 权重的系数格。

对本条 entry，置

\[
F=4^nR^iH_L^{2n}=(-1)^n(zw)^i(z^L-w^L)^{2n},\qquad m=Ln+i,\quad t=2n.
\]

因此 F 的 z,w 系数确为整数，旧界的 4^n 系数分母已经**精确消去**。额外 (zw)^i 只提高总次数至 2m，不改变非零频率 2Lh（0<|h|≤n）、旋转不变性或圆顶点的至少 2n 阶消失。故 log 消去、高极点可积性及完整边界多项式除法均保留。

简单极点的非径向 paired 公式只有一个频率分母（整除 L_(2m)）及一次次数≤2m−1 的多项式积分（分母整除 L_(2m)）。对角项是整数 binom(2n,n) 乘 R^m；代数余项只含 μ_j，0≤j≤m−1，故原文 (3.6) 同样由 L_(2m)^2 清除。这里无须旧通用表述中多加的「+2」。

设 η_a=2−ζ_M^a−ζ_M^(−a)，避免把顶点元素与余项 α_a(i,n) 混淆。高极点的精确展开是

\[
J_t=(-1)^t\binom mtJ_0+\sum_{k=1}^t\gamma_{t,k}B_{k,a},\qquad
\gamma_{t,k}=\frac{(-1)^{t-k}\binom{m-k}{t-k}}{2t\binom{t-1}{k-1}}.
\]

原 binomial-row LCM 恒等式给 2L_t γ_(t,k)∈Z。完整边界 numerator 除 v^k(1−v)^k 后仍为整系数实圆分多项式，次数≤2m−2k；积分分母整除 L_(2m−2k+1)，故

\[
L_{2m}\eta_a^kB_{k,a}\in\mathcal O_K.
\]

关键是 J_0 的乘数 binom(m,t) 本来是整数；**不能给简单极点项再机械乘一次 L_t**。只有 boundary 和需要 2L_t，而 t≤2n≤m 使 L_t|L_(2m)。再用 η_a/α 为单位及 k≤t，得到

\[
2L_{2m}^{\,2}\alpha^{2n}\alpha_a(i,n)\in\mathcal O_K.
\]

这正是 EntryClear。n=0 时无 boundary 和；m=0 可按 L_0=1 理解，余项为零。固定整数 q 与 ν_a∈O_K 的方向组合不增加共同清分母因子。

## 2. 外侧素数窗口确实最多一层

取 m<p≤2m，p∤2M。以下是在全部目标角、全部 𝔭|p 上的同一证明。

1. 系数已为整数。每个非零 angular frequency 是 2Lh，0<|h|≤n<p，且 p∤2L，所以它是 p 单位。乘 R^i 不改变此事实。一次弦积分的分母正整数≤2m<2p，故最多贡献一次 p。
2. 径向矩具有精确表示
   \[
   \mu_j(X_a)=\frac1{2j+2}\int_0^1[1-\eta_av(1-v)]^j\,dv,\quad 0\le j<m.
   \]
   2j+2 是≤2m<2p 的正偶数，故不被奇数 p 整除。剩下的一次积分最多一层 p；不存在两层同时出现。
3. t≤m<p，故 2L_t 为 p 单位，Euler 系数 p 整。η_a 的范数只可能支撑于 M 的素因子，所以 η_a 在此窗口也是单位。各完整 boundary 积分仍最多一次 p。

因此同一代数余项满足 pα_a(i,n)∈O_K⊗Z_(p)。而此窗口中 v_p(L_(2m))=1，从 EntryClear 的两层中删去一层是合法的：

\[
E(m)=\frac{L_{2m}^{\,2}}{\prod_{m<p\le2m,\ p\nmid2M}p},\qquad
2E(m)\alpha^{2n}\alpha_a(i,n)\in\mathcal O_K.
\]

坏素数没有删层，尤其没有删除 α 的 ramified 线性成本。PNT 给

\[
\log E(m)=2\psi(2m)-\theta(2m)+\theta(m)+O_M(1)=3m+o(m).
\]

这是所选安全整数 E(m) 的等式主项，并非实际分母理想的等式主项。

## 3. Row 支配及精确 D³ 系数

事实上 E(m) 比源稿所需更强：它随整数 m 构成整除链。若 p|2M，其指数是 2⌊log_p(2m)⌋；若 p∤2M，则 p 为奇数，其指数为

\[
v_p(E(m))=\begin{cases}
0,&2m<p,\\
1,&p\le2m<2p,\\
2\lfloor\log_p(2m)\rfloor,&2m\ge2p.
\end{cases}
\]

每种情形均随 m 不减。源稿说「不需要整除链」是允许较弱论证，并非断言链不存在。

对任一固定行 (i,j)，任意列 (k,l) 都有

\[
n=2J+j+l\le n_*=2J+j+D,\qquad
m=Ln+i+k\le m_*=Ln_*+i+D.
\]

故 E(m)|E(m_*)，α^(2n_*)/α^(2n)∈O_K，δ_(i,j)=2E(m_*)α^(2n_*) 的确清该行所有 A entries。

为把 row 分母转成 lattice 上界，可用映射

\[
\mathcal O_K^N\longrightarrow\bigoplus_{(i,j)}\delta_{(i,j)}^{-1}\mathcal O_K/\mathcal O_K,
\qquad c\longmapsto Ac\bmod\mathcal O_K^N.
\]

因 B 为整数矩阵，其核恰是 Λ_D；目标群的大小为 ∏Norm(δ_(i,j))，所以 I_D≤该乘积。此推导甚至不需要另借 A 的对称性。与 Γ_D⊃Λ_D 合用即得 Δ_D≤I_D。

精确求和是

\[
\sum n_*=N(2J+3D/2),\qquad
\sum m_*=L\sum n_*+3DN/2.
\]

固定 M、q 及有限 κ，J/D→κ 时，所有 m_*≤CD；若 e(m)=log E(m)−3m=o(m)，则 sup_(0≤m≤CD)|e(m)|=o(D)，所以 N 行总误差为 o(DN)。于是对**显示 row certificate 本身**有真正的极限

\[
\frac{\log\prod\operatorname{Norm}\delta_{(i,j)}}{DN}
\longrightarrow (3rL+2\log\Phi_M(1))(2\kappa+3/2)+\frac92r.
\]

因 DN=D³+O(D²)，这是精确 D³ 主系数；对于真实 Δ_D，仍只能写源稿的 limsup 上界。

## 4. 轮廓界及粗证书失败的准确范围

§6 的圆轮廓给 sup|V|=4(1+ρ)^L/ρ²。L>2 时唯一最小点是 ρ=2/(L−2)，值 C_L=L^L/(L−2)^(L−2)。对任何固定合法轮廓 γ，CT 恒等式与其固定总变差给

\[
\binom{Ln}{2n}\le m_\gamma\bigl(\sup_\gamma|(1+t)^L/t^2|\bigr)^n.
\]

Stirling 的 n 次根极限为 C_L/4；取 CT 的 z=1 fiber，得到 sup|V|≥C_L。L=2 时同理给下界4，并由 ρ→∞ 逼近；此时 R 发散必须保留。这里只核单个 sup 的最优下界，不把它当真正二维 module 容量。

§7 的 rectangle 界也保留了 V^J：用两变量 monic Chebyshev 三角换基、再用 Hadamard，有

\[
\limsup\frac{2\log t_{M_D}([0,1]\times[0,S_*])}{DN}
\le(2\kappa+1)\log S_*-\log16.
\]

两个 monic 区间容量分别是 1/4 与 S_*/4，且 ∑i=∑j=ND/2；V^J 贡献 2κ log S_*，故常数和 shift 均正确。

full-grid 角满足 Lθ_*∈πZ 且 0<θ_*<π，故 θ_*≤π−π/L。顶点弦向极限给

\[
S_*\ge L^2\cot^2(\theta_*/2)\ge L^2\tan^2(\pi/(2L))\ge\pi^2/4>1.
\]

其余原点中心 polydisc 显示常数为 log R_σ+(2κ+1)log V_σ≥0，因为其包含完整 CT image 时可取 R_σ≥1、V_σ≥C_L≥4。因此所写安全 row 上界与这些简单包围域上界的合计常数至少

\[
\frac92rL+\frac92r+\log(\pi^2/64)>0\qquad(L\ge2,r\ge1).
\]

**结论仅为这套显示上界无法验证负的渐近阈值。** 它没有证明某个有限 D 绝无更精确证书，没有给真实 Δ_D 的增长下界，也没有排除优化中心、真实联合域容量、Smith content 或不同 module。

## 5. 核读来源及不变性

- `CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md` §§3–5，SHA256 `ba5ced3c336e29b6c404553db3b4fdcff4e83eb3988c5cad6a76d3b78c6a8103`
- `CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md` §§1–2，SHA256 `562eb14268e8a493099e0b34373a32a07972a753c3c6ca31d55b3d5d6e701e1f`
- `BROWN_SIGNED_TARGET_MATRIX_ZH.md` §§2–5，SHA256 `e7fc38f855c6835a1454e94dcd341d374a962337b8832095496565110454cd2f`
- 辅助交叉核对：`PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md` §§5–6 与 `PRIMITIVE_OUTER_FIRST_LAYER_ZH.md` §2；只借其明确写出的径向矩表示，不把 primitive 格移植到 full-grid 对象
- 一手论文核读：EMN arXiv:2510.20648v3，已核原文 §§8–9；其四分之一旋转对象并不直接提供一般 M 的结论，本审查的一般 M 推导来自上列直接 Stokes/Euler 恒等式

审查未运行任何外部脚本，未用有限回归替代全参数证明，且源稿指纹保持不变。
