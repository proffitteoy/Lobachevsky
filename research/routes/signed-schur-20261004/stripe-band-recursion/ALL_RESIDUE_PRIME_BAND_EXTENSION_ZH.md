# 全剩余类素数带：真实 image、分母上界及有效角

2026-10-04。接 FROBENIUS_BAND_TWO_LAYER_CANCELLATION_ZH.md 与相邻目录 GENERAL_CORNER_EFFECTIVE_PAIRING_ZH.md。本文将同一个实际 stripe 辅助数的局部上界扩展到整个带，不只 p≡1 mod12。原文件及旧冻结快照不改。

## 1. 全带条件与实际结论

L=12k，s=2k+1，A∈{1,7}，Q_z(t)=1−zt+t²，z=±√3。取任意素数

p>3，p≠241，(2L+9)/3<p≤L+1，R=L−p。             (P*)

所以 p>2R+9，R≥−1。对 K=Q(√3) 的每个 𝔭|p，p 都是 uniformizer；p≡1,11 mod12 时分裂，p≡5,7 mod12 时惯性。以下矩阵在各自 residue field F_(p^f) 上计算，未要求 z∈Fp。

设 h_(i,j) 为全部 source 的原矩阵 p²D_i 的 Smith 指数。各矩阵均整，故 h≥0。将 max(h_(i,j)−2,0) 全部合并，P_s 为其中最大的至多 s 项之和。则同一个实际齐次 Schur 辅助数满足

v_𝔭 den_K(b_q)≤2s+P_s。                          (1)

它保留所有新 numerator primes，未假定顶部 residue 可逆，未要求 q 落在任何额外 generic 集合。与旧完整分母理想逐素理想取 min，其余所有素理想原样保留。

## 2. 第一单位层：所有剩余类均适用

chain j 的 d=12|j|，长度 n_j=L−d+1=p+R−d+1。leading 对链形式仍是

A₀[u,v]=Σ_(b=0)^2 Q_b [δ_(u+v+b=p−d−A)+(1/4)δ_(u+v+b=2p−d−A)]。 (2)

原 moment 分母小于3p，所以没有第三 spike，也没有单个分母被 p² 整除。不同于对链的两个分母之差为非零12倍数，绝对值小于12p，不能同时被p整除。因此其它链间 leading 配对为零。

若 d≤R+1，则 n_j≥p。令 c=1/4，g=t^p−c。因 c∈Fp，即使 residue field 是 Fp²，仍有 g=(t−c)^p。代数 F_(p^f)[t]/g 上的最高系数 pairing 完美；乘以 t^(d+A−1)Q_z(t) 仍完美，因为 t 与 Q_z 在该局部代数中均为单位。后者由 Q_z(c)=(17−4z)/16 且 Norm(17−4z)=241 保证。

因此前 p 个 monomials 构成单位空间，radical 为 g t^a，0≤a≤R−d。这些中央 radical 总和为

G_p V_R，G_p=4t^p−1，
V_R=span{x^U y^V:0≤U,V≤R，U−V≡0 mod12}。          (3)

R=−1 时空间为空。

若 d>R+1，则 n_j<p。head 末项 c₁=p−d−A，tail 首项 t₀=p−R−A−2；取与0,…,n_j−1的交集。head、tail 分别为第一/第二 spike 的反三角单位块，其反对角为1与1/4。其间 gap 为

t₀−c₁=d−R−2。

写 p=12m+e，e∈{1,5,7,11}，k=m+r。非中央第一个 d 处，此 gap 的下界依次为11,3,5,9。故两块不仅不交，且 degree2 的 Q 不产生两块之间的 leading cross。中间所有 coordinate 均在 radical。

## 3. 全部原边界的 image 及完整 Schur 证明

leading cross 仍为 Y₀[u]=δ_(u=p−d−A)。第二 spike 超过 chain 末端。在中央链，g t^a 的两个 coordinate 分别处于≤R−d与≥p；Y₀ 的指标严格介于其间，所以 Y₀ 灭整个中央 radical。在非中央链，Y₀ 仅位于 head 末项，或为零。因此

Y₀∈im A₀                                              (4)

对所有原边界、所有 source 同时成立。

消完整 leading 单位块后，剩余内部块为 pG，两侧 cross 均含p，顶部保持整。因此 scaled top 写成 C−p XG⁻¹Y，C,X,Y整。Smith 化和 Cauchy–Binet 展开 s 阶 determinant 时只能同时选择至多s个内部方向，每个方向的净负赋值不超过 max(h−2,0)。除去最初整体的 p²，得到 (1)。这一步和 p≡1 版完全相同，不使用任何显式 first-top 数值。

特别地，不把 p≡1 稿中的中央数值 −ε/Q_z(1/4) 原样迁移。惯性情形 Q_z(c)^p=Q_(−z)(c)，逆系数会出现 Frobenius 共轭，而 (4) 与 (1) 对此不敏感。

## 4. 全带有效低角

对 f=(U,V)、h=(U′,V′)∈V_R，置 a_u=U+U′+A+u、b_u=V+V′+A+u。条件(P*)保证 0<a_u,b_u<p。

GENERAL_CORNER_EFFECTIVE_PAIRING 的同一响应公式有效：输入 chain 首指数(C,D)，δ=U−V+C−D，

x_f=[J(V−C)−J(U−D)]/δ，
J(a)=e_a (a≥0)，4e_(p+a) (a<0)。                 (5)

δ=0 时原 double-pole精确取消；非零 δ 为12倍数且 |δ|<2p，不可能等于±p，故为单位。两 spike 支撑、范围外删除及原边界抵消的证明只用 p>2R+9，不用 p≡1。

整个角属于第二 radical，下一原 boundary cross 含 p²。完整第一单位 Schur 修正后的整层为

H_(R,A,e)[f,h]=Σ_(u=0)^2 Q_u ρ^(e)_(a_u)/(a_u b_u) modp，
ρ^(e)_N=9−8·1_(N≡0 mod12)−2·1_(N≡e mod12)，e=p mod12。 (6)

原因：high-high 两次命中 d=N，仍给8·1_(12|N)；low-low 两次命中 d=p−N，改给2·1_(N≡e mod12)。所有混项仍因0<a_u,b_u<p而消失。这是实际有效层，非任意有理 lift；其它 deep p²互耦完整保留。

对于 p=12m+e、k=m+r，其角维数为

(13−e)r²+(e−1)(r−1)²，

其中 e1,r0 的空角单独理解为0。它并不是所有剩余类都等于12r²。

## 5. 整数滤波和四种二次余式

将每对原 basis (f,t^p f) 中 f 替换为4t^pf−f、保留高项，是 det−1 的整 involution。低、高范围不交，因此全内部换基为 Z-unimodular，所有 source 与实际边界同时变换，b_q 严格不变。

在特征0的 Q_z 商中，G_p 的余式依 e=1,5,7,11 依次为

4t−1，4t−4z−1，−4t−1，−4t+4z−1。

其乘法矩阵 determinant 为17−4σ_e(z)，数域 norm 恒241。除241外，这个实际两通道余式是单位。商多项式的各嵌入系数绝对值≤8：先将 t^p−t^e 写成 t^e(t¹²−1) 的等距几何和，degree10的商块互不重叠，剩余 t^e 的低次商亦不重叠。因此不增加 field、level 或指数系数高度。此滤波只用于内部，不被当作外部 period-preserving 变换。

## 6. 费用范围

按全部素理想的 residue degree 加权，Norm意义的 p 对数权总是2logp，无论分裂还是惯性。全(P*)带的加权 θ 质量为8k+o(k)，因此 (1) 的显示基项2s在整个带合计为

32k²+o(k²)。

此前8k²只属于 p≡1 mod12 子带，不能沿用为全带费用。这里32k²是这条 upper 中的显示基项，不是已证 actual denominator 下界；P_s、带外素数与原理想 min 仍必须合算。当前没有低于 C_J 的总分母证明。
