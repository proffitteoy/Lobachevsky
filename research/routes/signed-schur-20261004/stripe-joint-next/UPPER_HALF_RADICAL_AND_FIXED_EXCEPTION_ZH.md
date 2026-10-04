# 上半段素数的真实第二 radical：闭式逆、p=12k+13 的固定例外及低轴配对

2026-10-04。独立新稿；不改冻结材料。这里的 D、E、B^0、T=B^0−EᵀD⁻¹E 均为原实际 stripe 对象。没有把 source 内部 determinant 的新素数删掉，没有从领先 rank 宣称最终 valuation。全阶固定例外外无条件结论是下面 §4 的正 offset 结论；负 offset 的剩余单位性仍有一个明确算术障碍，§6 给其 Cauchy 闭式，不把它宣称成已解决。

## 1. 一般上半段：第一单位块及其完整逆

设 M 偶、L=Mk、A=a+1，p∤M，p>L+A+2，p<2L。设局部环不分歧，z、Q(t)=1−zt+t² 都整。写

n=p−L−A−2>0，V={x^u y^v:0≤u,v≤L，u−v≡0 mod M}。

第一单位空间 U 是 V 中 min(u,v)≥n 的单项式。其补空间 R 是 min(u,v)<n 的两条臂。对链 j、−j 写 d=M|j|、m=L−d，径向 r,s 从 n 至 m。p²D mod p 在这对链上的块为

K_rs=1_(r+s=m+n+2)−z 1_(r+s=m+n+1)+1_(r+s=m+n)。

所有非对链块为零。每个非空块按反序呈三角形，反对角为1，因此 U 上的整个形式是单位。R 的所有行列在 p²D mod p 为零。

令 α_0=0、α_1=1、α_(r+2)=zα_(r+1)−α_r。其逆不是一个未知大矩阵，而是

(K⁻¹)_rs=α_(m+n+1−r−s)，若 r+s≤m+n；否则为0。                 (1)

证明：乘 K 等于对 α 做 Q recurrence；仅反对角留下 α_1。注意这里越过截断后取0，不是把 α 延伸至负下标。

## 2. 第二层是两臂形式；中心全在 radical

消掉 U 后，R 的下一层 pG mod p 直接等于 pD_RR mod p。因为 U–R cross 在 p²D 中含 p，第一次 Schur correction 至少含 p²，不影响这一层。

把 R 写成中心 C={u<n,v<n}，低 x 臂 X={u<n≤v}，低 y 臂 Y={v<n≤u}。C 的所有第二层配对为零，X–Y 的第二层配对也为零。这来自低指数加任意指数及 Q 的最高位移2仍严格小于 p−A。

在 X 上写 monomial x^r y^(r+Mj)，j>0，

max(0,n−Mj)≤r≤min(n−1,L−Mj)。

则第二层是显式 Cauchy–coefficient 形式

G[(j,r),(ℓ,s)]=−1/[M(j+ℓ)] · [t^(p−A−M(j+ℓ))] Q(t)t^(r+s) mod p。       (2)

Y 上完全相同。分母 M(j+ℓ) 是单位，因为 j+ℓ≤2k<p。公式是原 moment 的一阶 pole coefficient：发生 y-pole 后，x 分母变成 p−M(j+ℓ)。

实际边界列 y^(Mℓ) 在 X 上的下一层 cross 是

h[(j,r),ℓ]=−1/[M(j+ℓ)] · 1_(r=p−A−M(j+ℓ))。                         (3)

边界常数及另一方向按同样公式解释，越界指标取0。单纯给出 (2) 的 rank 并不够，必须继续同时处理 (3)。

## 3. M12、p=L+13 的全阶层分解

以下 k≥2，p=12k+13 为素数，z=±√3。这里 p≡1 mod12，p 在 Q(√3) 分裂；以下结论对两个 prime 及两个 source 都适用。α 有12周期。

### 3.1 A=1：第二 radical 固定为十个中心单项式

n=10。每条臂的 r=0 层有 j=1,…,k；r=1,…,9 层有 j=1,…,k−1。

- r=s=0 的 G 是 J_k，J_k 表示反序单位阵；条件 j+ℓ=k+1
- r,s∈{1,…,9} 的 G 是 (1/13) J_(k−1)⊗K_9，其中 K_9[r,s]=Q_(12−r−s)
- 两部分互不配对；K_9 的反对角 r+s=10 为1，故单位

因此第二单位空间 R1 的维数是20k−18；余下 R0 恰为 1,t,…,t^9。

中心单项式与整个 V 的 D entries 都没有 p-pole，所以其第一层 cross S=pD_R0U mod p=0。因此第二有效内部形式就是固定矩阵

H10[r,s]=1/(1+r+s)²−z/(2+r+s)²+1/(3+r+s)²，0≤r,s≤9。                 (4)

第二单位臂的 cross 不能省略：(3) 仅落在 r=0 轴上，且 G⁻¹h 恰把每个非中心边界轴送回它自己的轴坐标。故消去该层后的最终 R0-cross 是

E_R0,B − D_R0,axes · inclusion_axes，                               (5)

其中常数边界列没有减项。(5) 而非未消第二层的 E_R0,B 才是正确最终 cross。

### 3.2 A=7：第二 radical 是轴加三个中心项

n=4。r=1,2,3 的两臂是 (1/13)J_(k−1)⊗K_3；K_3[r,s]=Q_(6−r−s)，反对角 r+s=4 为1。r=0 的两臂完全在 radical。于是第二单位空间维数6(k−1)，余下

R0={1,x^12,…,x^(12k),y^12,…,y^(12k),t,t²,t³}，dim R0=2k+4。        (6)

(3) 在整个 R 上为零：需要径向指数≡6 mod12，而这里径向指数只有0,1,2,3。

第一单位块的实际修正也精确消失。记 S=pD_R0U mod p、Y=pE_U mod p，则

S K⁻¹Sᵀ=0，S K⁻¹Y=0。                                             (7)

中心 t^r，r≤3 的 S 原本为零。对轴 y^(12j)，每个可出现的 U-chain 上，S 的非零径向指标是 12h+6−s，s=0,1,2，系数为 Q_s 乘以一个与 s 无关的单位分母。三个位移始终同时在范围内：截断端点之间留有6的间隔，而 s≤2。

代入 (1)，S K⁻¹Sᵀ 中 α 的下标是12h−7+s+t。如果 h≤0，四个最大位移仍让下标小于1，全部被截断为0；如果 h≥1，最小下标至少5，全部保留，完整 Q recurrence 使 s 求和为0。S K⁻¹Y 的下标为12h−7+s，同理。x 轴及交轴的计算完全一致。

因此第二有效 H 和 cross 的 residue 就是原始 D、E 在 (6) 上的限制，无隐藏第一层修正。第二单位臂不会改变这两个 residue：其与 R0 的 cross 含 p²，而边界 cross 也含 p²。

## 4. 固定455-bit整数给正 offset 的全阶例外证书

对 (4) 在 Q(√3) 中做精确分数消元，得到 det H10=(a+b√3)/c。完整 a,b,c 见 FIXED_CENTRAL_TEN_DETERMINANT.json；其 norm numerator 为

N=67855561800270547764395137173639523886332036942913959129554169576223086225891720716216848003629845667063144605753642750983278257266681049。

c 只含小于37的素数。因而对所有 k≥2，p=12k+13 素且 p∤N，H10 在两个局部环都为单位。这是一个固定有限例外整数，不随 k 增长；没有假定例外素数不存在。严格保留的例外集合是

{p≥37 : p≡1 mod12，p|N}。                                           (8)

没有完成 N 的全分解，不能把部分 trial factors 当成全部例外集合。N,a,b,c 的精确整数证书足以逐个判断给定 p 是否例外。

在 (8) 以外，D 有完整单位 Jordan 分层：

- −2 档：12k²−18k+9 维
- −1 档：20k−18 维
- 0 档：10维

这是三轮实际单位块消元的结论，而非由第一次 rank 猜测。最终所有边界 response D⁻¹E 整，且

pT mod p = diag(0,R_k,R_k)，
(R_k)_jℓ=−1_(j+ℓ=k+1)+1_(j+ℓ≥k+2)/[12(j+ℓ)]。                   (9)

证明：U 上的 response 含 p；R1 上唯一 order-0 response 是 (5) 已明确的轴 inclusion；R0 上由单位 H10 得到整解。EᵀD⁻¹E 的一阶 residue 因而是 diag(0,J_k,J_k)。

必须另外保留实际 B^0。同向轴边界相乘的指数可达2L，不能误用 L 作有限和上界。B^0 的同向轴 residue 为 1_(j+ℓ≥k+2)/[12(j+ℓ)]，来自有限 harmonic 和中的唯一 r=p 项及 α_p=1；其常数行、异向轴块 residue 都为0。两者相减才是 (9)。

因此常数边界行 T 整，其余2k行至多有一阶 pole。逐行清整给

ν_p(det T)≥−2k。                                                   (10)

不宣称等号。这里的界来自已完成的 response 与每行整性，不能用 residue rank 单独替代。

### 4.1 再闭合实际 scalar：固定11×11 border 给精确 valuation

常数边界列 E(·,1) 原本整，因为每个指数≤L且其分母≤L+1<p。消第一单位块后，该列的 U response 含 p²；消第二单位臂后，该列的 R1 response 含 p。最终中心常数列就是固定向量

v_r=(r+1)^−2，0≤r≤9。

B^0_00=0，所以实际 T_00 满足

T_00 mod p = τ(z):=−vᵀH10(z)⁻¹v。                                (10c)

两嵌入中的 H10 都正定，v非零，因此 τ(z) 都严格负，绝不是恒零。令 F11=[[0,vᵀ],[v,H10]]，则 τ=detF11/detH10。

FIXED_CENTRAL_ELEVEN_BORDER.json 给 detF11 的完整精确分数；其 norm numerator 是

N11=900944114426410334616813607590872988316954525160298851612900762842790219112789310739796970490063102478742469015219364385663908148397224781648037。

其 denominator 同样只含小于37的素数。于是对所有 k≥2、p=12k+13 素且 p∤N·N11，两个局部环中 H10 和 τ 都是单位。R_k 的反对角为−1、其前方全零，所以轴块 pT_axes 为单位；轴块 T_axes 的逆含 p。常数行、列都整，因此最后的真实1×1 Schur scalar 为 T00+O(p)，是单位。严格得到

ν_p(det T_(A1,z))=−2k， z=±√3，p∤N·N11。                         (10d)

这是完整原 Schur scalar 的等式。除去的不是随 k 生长的参考 primes，而是全部明确保留在固定整数 N·N11 内的有限例外；本稿不对这些例外宣称估值。求固定 norm 的脚本只计算一次10×10及其11×11 border，不扫描 k、p 或 q。

## 5. 负 offset 的准确条件性结论

令 H7(k,z) 为 D 在 (6) 上的原始限制。若其 mod p 可逆，则同样的三轮真实消元给 D⁻¹E 整，且 EᵀD⁻¹E 本身整：U 上 response 含 p，R1 上也含 p，R0 上 response 整；E 的一阶 poles 只在 U。

但实际 T 仍有 B^0 的 simple poles。a=6、ε=−1 给同向轴 residue

(pB^0)_jℓ=−1_(j+ℓ≥k+1)/[12(j+ℓ)]。

因为12(k+1)=p−1，这正等于 −R_k。因此

pT_(A7) mod p = −diag(0,R_k,R_k)。                                (10a)

两个已完成单位层的 source 有真正共同配对：不论 z=√3 还是 −√3，A1 residue 都是同一个 R_k，A7 都是其负值。在两源的相应 H 都单位时，实际 signed 加权和满足

p Σ_i |q_i|T_i mod p = (q_1+q_5) diag(0,R_k,R_k)。                 (10b)

特别地 q_1+q_5≡0 mod p 时整个实际加权 Schur 矩阵整。这不把 ξ_q=0 替换成 q_1+q_5=0，也不暗中假定 H7 总单位。无论 q 的 residue 如何，常数边界行整，逐行清整仍给 det 的分母至多 p^(2k)。

若 H7 mod p 奇异，本稿不推断更深 Smith 档、最终 T 赋值或共同 determinant 抵扣；此时必须继续精确 p-adic 层。§6 写出其 determinant 的 Cauchy 闭式以供继续证明，不能替代上述缺失步骤。

## 6. H7 的 Cauchy 颜色公式与固定尺寸 border

按 x轴 j=1..k、y轴 j=1..k、中心 r=0..3 排序。写 q=(1,−z,1)，Dq=diag(q)。定义

C_jℓ=Σ_(s=0..2) q_s/[(7+s)(7+12(j+ℓ)+s)]，
R_js=1/(7+12j+s)， P=R Dq Rᵀ，
V_jr=Σ_s q_s/[(7+r+s)(7+12j+r+s)]，
Z_rr′=Σ_s q_s/(7+r+r′+s)²。

那么真实第二 residue 是

H7=[[C,P,V],[P,C,V],[Vᵀ,Vᵀ,Z]]。                                  (11)

交换 x、y 分解给

det H7=det(C−P)·det([[C+P,2V],[Vᵀ,Z]])。                          (12)

这不是把 signed sources 的共享边界拆开；它只是同一 source 内实际低轴空间的恒等换基。

令 Δ=det C，U=Rᵀadj(C)R，W=Rᵀadj(C)V，J=Vᵀadj(C)V。C 在两个实嵌入都正定：它是 y^(12j) 的一维 Gram，权为 y^6(1/7−zy/8+y²/9)>0。因此 Δ≠0，以下为 K 中恒等式：

det H7 = det(ΔI3−Dq U) · det([[ΔI3+Dq U,2Dq W],[−Wᵀ,ΔZ−2J]]) / Δ^8。 (13)

推导仅用 rank-3 determinant lemma 和一次7×7 border；所有 k 维 inverse 已改写为 adjugate。

Δ 和 adj(C) 的每一个 minor 都有不含未知 matrix inverse 的全阶公式。取等长行列子集 I=(i1,…,im)、J=(j1,…,jm)。对颜色 σ∈{0,1,2}^m 置

x_a=12i_a+7+σ_a，y_b=12j_b，c_s=q_s/(7+s)。

则

det C[I,J]=Σ_σ (∏_a c_(σ_a)) ·
 [∏_(a<b)(x_b−x_a) ∏_(a<b)(y_b−y_a)]/[∏_(a,b)(x_a+y_b)]。          (14)

每一个 Cauchy 单项在 p=12k+13 处均为单位：节点差绝对值小于 p 且非零；分母小于2p，而其模12为7、8、9，不可能等于 p。重要的是：单项单位不蕴含总和单位；(14) 仍可能发生算术抵消。

(13) 中 Δ 的素因子绝不能删去。若 p|Δ，不能在 residue field 里直接除 Δ；应在特征0使用精确有理恒等式或保留全部 adjugate minors，再判断原 H7。这里 (13) 是原 H7 determinant 的闭式，尚不是 H7 总单位的证明，也不控制 H7 奇异时真实更深层的 valuation。

## 7. 一个固定 k2,p37 证书；不是扫描

check_upper_half_radical.py 只取 M12,k2,p37，两个预定嵌入 z=15、22，以及 A1,A7。它直接检查 (1)、两层精确配对、(7)、最终 cross 和 H 的单位性；并非仅检查矩阵 rank 后宣称实际 Schur 赋值。

- A1：U=21、R1=22、R0=10；H10 单位，response 整，pT 为 (9)
- A7：U=39、R1=6、R0=8；H7 单位，response 整，EᵀD⁻¹E 整，pT 为 (10a)

两嵌入完全一致。因此这个固定 k2,p37 上，任意真实 M12 mixed-sign 两源组合的一阶 residue 为 (10b)，其常数边界行整，其余行至多一阶 pole；det 的本地分母至多37^(2k)=37^4。若 q_1+q_5≡0 mod37，则实际加权 Schur 矩阵整。没有 q 扫描，也不宣称一般方向的界 sharp。

材料：UPPER_HALF_RADICAL_FIXED_CHECK.json、FIXED_CENTRAL_TEN_DETERMINANT.json、FIXED_CENTRAL_ELEVEN_BORDER.json、FIXED_CENTRAL_T00.json、check_upper_half_radical.py、compute_fixed_central_ten_det.py。
