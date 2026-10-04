# 整个正密度带的低角 effective pairing：显式逆响应与固定周期矩

2026-10-04。固定 p=12m+1、k=m+r、m≥2r+1、r≥1，p≠241，L=12k。使用原 source Q=1−zt+t²，z=±√3，offset A1或7。令 R=12r−1，低角 V_r⁻ 的两个变量次数≤R，差为12倍数。

以下闭合的是消 leading unit 后以及其后 p-unit 消元后的**p²系数**与 boundary p-cross。它不是整个 p-adic Schur 的特征0等式；更深 radical 和其互耦始终保留。

## 1. 结论

用 G_p=4t^p−1，t=xy，把低角 f∈V_r⁻ 放入原内部空间。对任意低角 monomials f=x^U y^V、h=x^U′ y^V′，定义

a_u=U+U′+A+u，b_u=V+V′+A+u，Q_u=(1,−z,1)。

则消完整第一 p²-unit 块以后，整个12r²维低角：

1. 与所有第一 radical 的 p¹ 配对为零，因此属于第二 radical
2. 对全部原 boundary 的有效 p¹ cross 为零
3. 其有效整层为明确矩阵

H_(r,A)[f,h]=Σ_(u=0)^2 Q_u ρ_(a_u)/(a_u b_u) modp，
ρ_N=9−8·1_(N≡0 mod12)−2·1_(N≡1 mod12)。           (1)

矩阵右端只依赖 r,A,z，与 m,p 无关。它保留了全部第一单位块的 Schur 修正，不能与未修正的9D_lower混淆。

随后消其它 radical 的 p-unit 块，不改变 (1) 的 modp 值，也不重新产生 p¹ boundary cross。若 (1) 在某 p 处为单位，可以继续整消整个角；若奇异，仍需真实更深 p-adic lift，不能凭任意有理 representative 推其 Smith 指数。

## 2. 全链上的稀疏逆响应

沿用已证 Frobenius-band 的第一单位空间。输入 chain ℓ 的首指数为 (C,D)=(12ℓ_+,12(−ℓ)_+)；d=C+D=12|ℓ|。对于低 monomial f=(U,V)，置

δ=U−V+C−D。

若 δ=0，两基本分母总相等，G_p 的 double-pole 项精确相消，故 F_f:=pD(G_pf,U_unit) modp 在该 chain 为零。

若 δ≠0，则 δ 是 p 单位。令

J(a)=e_a（a≥0），J(a)=4e_(p+a)（a<0）。

在相反 chain −ℓ 上定义

x_(ℓ;f)=[J(V−C)−J(U−D)]/δ，                       (2)

并删去范围外或第一 radical 的 coordinate 项。若 chain 中含 Frobenius kernel，单位代表取径向0,…,p−1，(2) 本来就在此范围。

则对**整条原 chain 的所有行**都有

A₀x_f=F_f，                                       (3)

其中 A₀ 是 p²D 的 leading form。因而 F_f 不仅能在 unit 行上求解，它在全部 first-radical 行上亦为零。

### 逐项证明

原 single-pole 的两个位置为

s=p−A−U−C−u，s=p−A−V−D−u，

其单位分母分别为 p−δ、p+δ，故 residue 系数为 −Q_u/δ、+Q_u/δ。

leading 对链 form 的两个 spike 位于 s+a=p−d−A−u 与 s+a=2p−d−A−u，第二系数1/4。对 a≥0，e_a 只产生所需第一 spike，另一个越过 chain末端；因为 a≤R 且 p≥24r+13，其越界量至少13−A>0。对 a<0，4e_(p+a) 借第二 spike 精确产生所需项，另一个的指标为−d−A−a−u<0，因为 a≥−d。

若 canonical index 出界，所需 spike 也出界。非中央 coordinate 位于 head/tail 以外时本来是 leading 零列，删去不改 (3)。这证明 (2)(3)，包括 cutoff附近可能的截断。

由 (3)，低角对其它第一 radical 的 p¹ cross 为零。这是全阶像关系，不是 rank 推测。

## 3. 全部 boundary cross 的精确抵消

考虑正 boundary x^(12j)。其 leading Y₀ 在相反 chain 的径向 c=p−12j−A。原 pE(G_pf,B) 只有 U+12j+A=p 时非零，值为1/(V+A)。此时 δ=U−V+12j≡−(V+A)，而 (2) 在 c=U 上的系数恰为−1/δ=1/(V+A)。另一个 J 项不能在 c 上出现。

所以原始 p-cross 与第一单位 Schur 修正完全相消。负 boundary 交换 x,y，给同样结论；常数 boundary 两侧都为零。因此

p E_effective(G_p V_r⁻,B) modp=0。                (4)

真实下一 cross 至少含 p²。这里使用了原 boundary 的具体位置，不用未知 period relation。

## 4. 两个响应的完整自配对

第一单位 Schur 修正为 x_fᵀA₀x_h。对正 ℓ，d=12ℓ，设

N₁=U+V′+A+u，N₂=V+U′+A+u。

(2) 的 low/high 混项都为零：其待取 coefficient 位于 p+a_u 或 p+b_u，而 0<a_u,b_u<p，故既不是 p 也不是2p。两个可能非零项只有

- low-low：d=p−N₁，贡献 Q_u/(a_u b_u)
- high-high：d=N₂，贡献 4Q_u/(a_u b_u)

负 ℓ 交换 N₁,N₂。分母的化简是逐项精确模 p 运算：low-low 的两个 δ 之积为−a_u b_u，high-high 同样为−a_u b_u，且响应乘积前面都有负号。

所有 a_u,b_u,N₁,N₂ 都在 (0,p) 内。所需 d 一旦是12倍数就自动落入原 chain 范围；δ=0 的排除情形不可能与这些非零 spike 同时发生。又因 f,h 都在 stripe，

N₁≡N₂≡a_u≡b_u mod12。

故正负 ℓ 的全部和恰为

x_fᵀA₀x_h=Σ_u Q_u [8·1_(12|a_u)+2·1_(a_u≡1mod12)]/(a_u b_u)。 (5)

原始 D(G_pf,G_ph) 的整 reduction 为9D(f,h)。减去 (5) 即得 (1)。没有未知单位矩阵逆，也没有将两 source 的 shared boundary 分拆。

## 5. 后续单位层和剩余真实对象

在第一 Schur 后，角 self 为 p²H_(r,A)+O(p³)，角对其余 radical 的 cross 至少 p²，角对 boundary 也至少 p²。若其余 radical 在 p¹ 层有单位块，消去它只给角 self 增加 O(p³)，故不改 (1)；边界 cross 仍至少 p²。

这并未消掉其它 deep radical 的 p²互耦。若 H_(r,A) 单位，整个角可作为 p²-unit block继续消元、不添 band upper中的正 Smith费用；但它会按真实 Schur 公式修正其余 deep block。若 H_(r,A) 奇异，更高 lift仍必须从原矩阵计算。

r1时 (1) 已由 FIXED_WIDTH_CORNER_FULL_PAIRING_ZH.md 的两个固定十二阶 determinant 证明，在明确有限 norm 例外以外为单位。任意 r 的总单位性、determinant height及新 numerator primes 尚无全阶结论。

## 6. 精确支持回归

check_general_corner_pairing.py 仅取 m5,r2,p61,k7，并选六个低角 monomials，涵盖中心、正负非中心链和低角端点。两offset共7488条原 moment断言全部通过，验证 (3)、(4)、(5)。每个稀疏响应最多14项；没有构造603阶全Gram或其逆，没有prime扫描，运行不足1秒。

全r证明来自 §§2–4 的两个 pole、canonical response和四个 spike 求和，回归只负责检查跨chain与端点索引。
