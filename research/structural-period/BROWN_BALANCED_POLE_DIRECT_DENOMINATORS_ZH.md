# Balanced entries 的直接分母与实际 Γ 上界

2026-10-01。已独立审读通过。所有旧稿保持冻结。本稿在原 q、原圆分域上计算新 balanced family 的实际代数余项，不沿用旧 full-grid 素数窗口。

## 1. 定义与主结论

D 为偶数，4J≥D，K₀≥0，L≥2。令 X=1−R，W=4H_L²，n=2J+j+l，h=2K₀J，m=Ln+h，t=D−i−k。balanced entry 的完整积分为 F/X^(t+1)，其中 F=R^hW^n 为次数 2m 的齐次多项式。其实际 period coefficient 为 (−1)^t binom(m,t)binom(2n,n)（t<0 时为零）。

记 ℒ_s=lcm(1,…,s)。取正整数 A，使每个实际角 θ 的 αθ=2−ζθ−ζθ⁻¹ 都满足 A/αθ 为代数整数。A 可取各非零整数 |Norm(αθ)| 的乘积。存在仅依赖固定 M,q、原 normalization 的正整数 C，使每个实际代数 entry 满足

C A^max(1,t) ℒ_T ℒ_(2T) · Ã_(ij,kl) ∈ O_K，
T=m+max(0,−t)。                                      (1)

这里当 t<0 时 max(1,t)=1。C 不依赖 D,J,K₀；A 的指数至多 D，与 J 无关。为清楚起见使用有理整数清分母，未声称这是最小分母。

逐列可统一为

T_(i,j)=2(L+K₀)J+L(D+j)+i，
d_(i,j)=C A^max(1,D−i) ℒ_(T_(i,j)) ℒ_(2T_(i,j))。       (2)

由于 B̃ 为整矩阵，diag(d_(i,j)) O_K^N ⊂ Γ̃。因此，对固定 κ=lim J/D、固定 M,q,K₀，实际最大可积格满足

limsup D⁻³ log covol(Γ̃)
≤ [K:Q] {6(L+K₀)κ+(9L+3)/2+(log A)/2}。              (3)

这是实际 Γ̃ 的上界，方向来自具体子格包含，而非负层质量下界。

## 2. t≤0：直接多项式积分

当 t=−u<0，F X^(u−1) 是整数系数齐次分量之和，分量次数为 2d，m≤d≤m+u−1。径向 Euler–Stokes 给

(1/sinθ)∫_Δ P dxdy = [2(d+1)]⁻¹∫₀¹P(z(v),w(v))dv。

弦上的多项式次数≤2d。故分母整除 2ℒ_(m+u)ℒ_(2(m+u))。没有高 pole 降阶，也不展开回原 V moments。

## 3. t=0：简单 pole 的实际 period 与余项

在圆分扩域中 z=x+iy，w=x−iy，R=zw，W=−(z^L−w^L)²。展开 F，其单项式为整数倍 z^(m+k)w^(m−k)，k 为 L 的倍数、|k|≤Ln。k=0 的系数恰为 binom(2n,n)。

对 k≥0 写 z^(m+k)w^(m−k)=R^(m−k)z^(2k)，并用

(R^a−1)/X=−Σ_(b=0)^(a−1)R^b。

所有被减出的多项式项次数≤2m−2；由 §2，分母整除 2ℒ_mℒ_(2m)。k<0 对 w 同理。

k=0 留下唯一基本 period。k>0 的 harmonic 项可由旋转向量场 T_rot=−y∂x+x∂y 积分。使用 primitive (z^(2k)−1)ι_(T_rot)(dx∧dy)/X，因 T_rot z^(2k)=2ik z^(2k)，且 ι_(T_rot)(dx∧dy)=−dR/2，得到

(1/sinθ)∫_Δ z^(2k)/X dxdy
= −[4ik sinθ]⁻¹ ∫₀¹ (z(v)^(2k)−1)R′(v)/X(v) dv。     (4)

两条径向边严格相消，因为 exp(2ikθ)=1。两个弦端点 z^(2k)−1=0，故去掉顶点小邻域后的额外边通量趋零。X(v)=αθ v(1−v)，商为次数≤2k−2 的多项式，系数属于 αθ⁻¹ O；再乘 R′ 后次数≤2k−1。积分只增加 ℒ_(2k)，前因子 k 增加 ℒ_m。1/(4i sinθ) 与原 q normalization 全部吸入固定 C。扩域整性与 K 相交即得到 O_K 整性。

所以简单 pole 实际余项由 C A ℒ_mℒ_(2m) 清除，且只有中央单项式贡献基本 period。这一推导没有对未知实 period 作代数共轭。

## 4. 1≤t≤D：先作有效 pole 降阶

对齐次 F，径向 Euler identity 为

d(F ι_E(dx∧dy)/X^t)
=2(m+1−t)F/X^t dxdy+2t F/X^(t+1)dxdy。

记 I_t 为 normalized triangle integral，B_r=∫₀¹ F(v)/X(v)^r dv。径向边通量为零。实际 F 在圆周顶点消失阶 2n，且 2n≥D≥t，故顶点截断通量为 O(ε^(2n−t+1))，趋零。迭代得精确公式

I_t=(−1)^t binom(m,t) I_0
 + 1/2 Σ_(r=1)^t (−1)^(t−r) binom(m−r,t−r) B_r/[r binom(t,r)]。    (5)

m≥D，故全部二项式为整数。F(v) 在 v=0,1 各有至少 2n 阶零点，因此 F(v)/X(v)^r 为次数≤2m−2r 的多项式，系数属于 αθ^(−r) O。B_r 分母由 A^r ℒ_(2m−2r+1) 清除，额外系数 1/[r binom(t,r)] 等于 ∫₀¹x^(r−1)(1−x)^(t−r)dx；被积式为次数 t−1 的整数多项式，故该系数由 ℒ_t 清除。因为 t≤m，ℒ_t 整除 ℒ_m。结合 §3 得 (1)。公式 (5) 同时重得实际 period coefficient；这是有限差分已经执行之后的表示。

## 5. Γ 上界和剩余工作

对固定列 (i,j)，m≤2(L+K₀)J+L(j+D)，max(0,−t)≤i，且 t≤D−i。于是 (2) 清除整列。

logℒ_s=s+o(s)，所有 s=Θ(D)。求和得到
Σ_(i,j)3T_(i,j)=[6(L+K₀)κ+(9L+3)/2]D³+o(D³)，
Σ_(i,j)max(1,D−i)=D³/2+o(D³)，
固定 C 仅贡献 O(D²)。这证明 (3)，完整计入坏素数。

与已审 K₀=0 所有嵌入 norm 上界合并时，明确的充分数值预算为

[K:Q]{6Lκ+(9L+3)/2+(log A)/2}
 + C₀(κ,q)+([K:Q]−1)C_Hankel(κ)<0，                 (6)

此外还须满足已审 signed localization 与 η₀(κ)<1。若 (6) 成立，则有同一 Γ 的正确方向证书；本文没有证明 (6) 在所需参数上成立。即使 (6) 不成立，也只能否定此明确清分母上界证书，不能判定实际 family 失败。相较旧展开，本稿给出的新内容是直接真实 entries 的独立分母定理、坏素数成本与 κ 脱钩、逐列 Γ 上界；最小分母或实际负层净质量仍可更小。

## 6. 角端点的整除改进（同稿补充）

z−w=(ζ−ζ⁻¹)v，且 z^L−w^L=(z−w)E(v)，E 属于圆分整数多项式环。因为 E(1)=0，monic division 给 E(v)=(1−v)Ẽ(v)，Ẽ 仍整。因此

W(v)=αθ(4−αθ)v²(1−v)² Ẽ(v)²。

于是 F(v)/X(v)^r 的系数实际属于 αθ^(−max(0,r−n))O。这把 (1) 的 A 指数改进为 max(1,t−n)。尤其 J≥D/2 时 n≥2J≥D≥r，每个高-pole boundary quotient 已整；只剩简单 pole 证明中的固定 A。因此在所有 κ>1/2，以及 J≥D/2 的 κ=1/2 序列，可使用

d_(i,j)=C A ℒ_(T_(i,j))ℒ_(2T_(i,j))，
limsup D⁻³ log covol Γ̃ ≤ [K:Q]{6(L+K₀)κ+(9L+3)/2}。   (7)

此改进完全移除增长的 M-bad-prime base，没有更换 normalization 或矩阵。这里 Ẽ 不必预先证明属于实子域；在圆分扩域证明整性后，实际实余项与 K 相交即可。式 (6) 在此范围删去 (log A)/2，其他条件不变。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_DIRECT_DENOMINATORS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
