# 全 band arms 的 Cauchy 正交滤波与 O(r²) 真终端

2026-10-04。只处理 p=12m+1、k=m+r、r≥1、m≥2r+1、p≠241 的原 stripe。z²=3，A=a+1，a=0 或6。下面是第一 p²-unit 消元后 p¹ 层的整消元定理；**不以低维度推出 height，也尚未证明全部 terminal 的有效 boundary p-cross 消失**。

## 1. 结论及精确范围

已证的中央 12r² 维 G_p 角在第二 radical 中。对其余 arms，再作 p-unit 整消元后，剩余维数有独立 m 的显式上界：

- A1：arm terminal ≤96r²
- A7：arm terminal ≤96r²+36r+12

包括中央角则分别加12r²。界故意宽松。它来自实际 mod p 非退化块，所以存在局部 unimodular 消元，保留原 D、E、B⁰ 的精确 Schur；不是只把任意有理代表改名。

此结论**不**给 terminal 的 determinant/Smith height 界。有限带符号中的非单位多项式、全部端点和 boundary/top 修正仍在真实 terminal 中。特别尚不能据此把旧两层 denominator credit 升成四层。

## 2. 完整 bulk pole 公式

令 w=12r，J={2r+1,…,m−1}，N=max(m−2r−1,0)。正臂 bulk 取

v_(j,b)=x^(p−a+b)y^(p−a+b−12j),  j∈J,  0≤b<w+a。

负臂交换 x,y。它们都是第一 radical 的实际 monomial；没有加入单位方向。J 外的 arm 链每侧至多2r+1条，每链第一 radical 维数≤w+a。若 J 为空，此句直接给 O(r²) 上界。

正负 bulk 在 p¹ 层互相正交。同一侧的完整 G=pD mod p 为

G_(j,b;ell,c)=−K_a[b,c]/[24(j+ell)]
  + Σ_h 1_(j+ell=m+h) Q_(12h+a−2−b−c)/[12(j+ell)],                 (2.1)

其中 Q_0=1,Q_1=−z,Q_2=1，范围外为0，
K_a[b,c]=Q_(a−1−b−c)；a0时 K_a=0，a6时它只支撑前六层。

第一项来自 high-coordinate=2p；第二项来自 low-coordinate=p。两者均保留。没有 high-coordinate=p 或3p，也没有 bulk 的 low-coordinate=2p：这些由 p≥24r+13、j≥2r+1 直接排除。正负 bulk 的单 pole 也由同一不等式排除。

第一 p²-unit 消元的修正至少 p²，不改 (2.1)。中央角的 p¹ cross 已由 GENERAL_CORNER_EFFECTIVE_PAIRING_ZH.md 证明为0。

## 3. A7 低六层的明确 Cauchy 正交滤波

固定 β0=1，并取唯一 β1,…,βr，使

Σ_(q=0)^r βq/[12(q+h)−1]=0， h=1,…,r。                         (3.1)

闭式是

βq=(−1)^q binom(r,q) · ∏_(h=1)^r[12(q+h)−1]/∏_(h=1)^r(12h−1)。 (3.2)

所有分母都是 p 单位：相关 Cauchy 方阵 q,h=1,…,r 的分母在11,…,24r−1，节点差是非零12(i−j)，其绝对值<p。Cauchy determinant 公式因此证明 (3.1) 唯一可解，且 βq 是 p 整数。令

σ=Σ_(q=0)^r βq/(12q−1)
 =−∏_(q=1)^r [12q/(12q−1)]²，                                (3.3)

亦是 p 单位；后一个等式是增添 q=h=0 后的 Cauchy determinant 商。

若 N>r，取 J0={2r+1,…,m−r−1}。对 j∈J0、0≤b≤5，换基为

f_(j,b)=Σ_(q=0)^r βq v_(j+q,b+12q)。                           (3.4)

索引严格合法：j+q∈J、b+12q≤12r+5，q≥1 的项全部在 high strip b≥6；q0项为原 low coordinate。保留全部 high strip 和 J\J0 的 low coordinates，故此换基三角、det1、p 整。

### 3.1 它与全部 high strip 的 p¹ cross 为零

high row v_(ell,c) 取6≤c≤12r+5。high-coordinate 2p 项在 q≥1 时消失；q0时 b+c≥6，也不可能 b+c+u=5。

对于 low-coordinate p 项，非零条件为

b+c+u−4=12h，j+ell=m+h。

若成立，必有1≤h≤r：最小 b+c+u−4≥2，最大≤12r+8。第 q 项的 spike 条件仍是同一个 j+ell=m+h，因为 chain 和 radial 同时平移 q、12q；其系数为

Q_u βq/[12(q+h)−1]。

完整求和恰由 (3.1) 为0。此证明对三个 u 分别成立，不漏 Q 的任何项，也不依赖 formal 无限链。

### 3.2 它自身是 unit Cauchy 加 nilpotent

用上述正交性，G(f_(j,b),f_(ell,c))=G(f_(j,b),v_(ell,c))。当 b,c≤5 时 low-p 项只有 b+c+u=4、j+ell=m，故

G_f=C_J0⊗K6 + σ J_m⊗K6′，                                  (3.5)

C_jell=−1/[24(j+ell)]，(J_m)_jell=1_(j+ell=m)，
K6[b,c]=Q_(5−b−c)， K6′[b,c]=Q_(4−b−c)。

C_J0 是 p-unit Cauchy 矩阵：所有节点差及 j+ell 都非零模p，因为1≤j,ell≤m−1、2m−2<p。K6 反三角、反对角1，且 K6′=K6 S，其中 S e_c=e_(c+1)、S e5=0。因此

G_f=(C_J0⊗K6) [I+σ(C_J0⁻¹J_m)⊗S]

为单位；第二因子 nilpotent-unipotent。无需假定 Cauchy 算子与反链算子交换。

这一次可以消去6(N−r)维；它与 high strip 的 cross 为0，所以不改变后者的 p¹ residue。尚存 low 端点6r维。

## 4. 两个 source 共用的 12r 宽 finite convolution

A1保留全部 b=0,…,12r−1。A7消 §3 后的 high strip 是 b=6,…,12r+5。两者均宽 w=12r，在 J 上的 p¹ 形式只有 low-p spike，h范围1,…,2r。

定义 w×w 多项式矩阵

M_a(T)[b,c]=Σ_(u=0)^2 Q_u ·1_(12|b+c+u+2−a)
             T^((b+c+u+2−a)/12)/(b+c+u+1−a),                  (4.1)

其中 b,c 取各自窗口。全部非零分母是12h−1，1≤h≤2r，故小于p且非零。

### 4.1 det M_a(T) 在 F_p[T] 中非零

对任一 determinant 项，总 T 次数等于

[2Σ_b b+w(2−a)+Σ_row u_row]/12。

因此最低可能次数恰来自所有 u_row=0；任何至少一个 u>0 的项若非零，次数至少再加1。这个最低项的系数就是 Q0-only 矩阵的 determinant 系数。

按 b mod12 分组，每个 residue 恰有 r 项；Q0 只配对互补 residue b+c≡a−2 mod12，故形成12个 r×r Cauchy 块（外加置换号）。每块除行列 T 单项式后，条目为1/[12(q+q′+h0)−1]，其节点差是非零12(q−q′)，分母是11,…,24r−1。所有 Cauchy determinants 都是 p 单位。因此最低项系数非零，det M_a(T)≠0。

注意这不声称整个有限 Toeplitz 矩阵为单位，也不忽略 det M 的其它系数。

### 4.2 只丢 O(r²) 个输出端点

对列链反序 i=m−ell，则 i=1,…,N；行链 j=2r+1,…,2r+N。矩阵项条件 j−i=h 正是 (4.1) 的有限卷积。

将输入编码成 w分量多项式 V(T)，支持 i=1,…,N。M_a(T)V(T) 的输出支持 j=2,…,N+2r，而实际矩阵保留 j=2r+1,…,N+2r。遗漏输出仅 j=2,…,2r 共2r−1个位置。

因 det M_a(T)非零，乘 M_a 是 F_p[T]^w 上的单射。有限矩阵的每个 kernel 向量被遗漏输出唯一确定；所以

nullity(high bulk) ≤w(2r−1)。                                  (4.2)

这是一个实际 modp rank 界。对称形式在 p≠2 时可经整 congruence 选择其全部非退化块，故 (4.2) 给真实 p-unit 消元到相应尺寸。未需在局部环中除 det M_a(T)；也没有把 formal inverse 当成原特征0 Schur lift。

## 5. 尺寸及全部 boundary/top 的保留

A1每侧至多保留
(2r+1)w +(2r−1)w =48r²。

A7若N>r，每侧至多保留
(2r+1)(w+6)+6r+(2r−1)w =48r²+18r+6。

若N≤r，原每侧arm尺寸至多(3r+1)(w+6)，对r≥1也不超过同一界。两侧相加即§1。

一切 basis 与消元同时施加在真实 p²D、p²E、p²B⁰ 上。第一消元后的一般形状是

内部 pG_exact，boundary cross pY1，顶部 R；

第二轮消 G_modp 的单位块时，保留的真实 terminal、cross、top 都按精确 Schur 更新。§§3–4没有证明保留 terminal 的 Y1_modp 为0。

**下一真正关口是 h_eff∈image(G_modp)**，其中

h_eff=pE_R modp − (pD_RU modp) A0_U⁻¹ Y0_U。

仅有内部 rank 或 finite convolution 不足以替代它；全部 B⁰ 始终在顶部 R 中，不能凭低 rank 删除。

## 6. 单一 r1 支持回归

check_arm_boundary.py 只取 r1,m5,p61,k6,z8（z²=3），两个真实 offset。直接从 moment pole 构造全部非中央第一 radical、全部 boundary、第一 unit 的实际 Y0 response，并检查完整 h_eff 的像关系：

- A1：arm维数94，rank G=70，nullity24；h_eff在G image
- A7：arm维数120，rank G=94，nullity26；h_eff在G image

中央12维另由已证角定理处理。此回归支持下一方向，但不构成全 r 的 h-image 证明，更没有计算高阶 Smith 或作prime扫描。
