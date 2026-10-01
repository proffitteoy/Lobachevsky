# 单角实际周期列的 tensor 忠实性与非分裂 trace extension

2026-10-01。独立审定稿，见 [PRIMITIVE_SINGLE_ANGLE_TENSOR_EXT_REVIEW_ZH.md](PRIMITIVE_SINGLE_ANGLE_TENSOR_EXT_REVIEW_ZH.md)。圈的 char0/Mellin 桥及 ordinary 的 Ind/good-p 两稿已分别完成独审冻结；本稿§0.1明确将同一通用桥应用于ordinary对象，随后证明joint群与指定实际周期列。本文不修改任何已冻结分母、signed 群分类或 Ext 主稿。

## 0. 范围和主结论

固定 M=2^k≥16、任一个原本原上半角 θ=2πa/M。置 R=2r≥4，d=2r+1。已审 actual degree lemma 给 deg S_n=R 最终成立，因此以下固定 s=R 确是原 family 的同一 tail，而非另加径向幂。

记 A 为同一 ordinary chord 模，rank m=2r；记 C 为同一圈偶模，rank N=r+1。以一致左模规范，其 basis 列满足

S e=C_a(n)^T e，S c=A_+(n)^T c；
S c^∨=B(n)c^∨，B=A_+^−1。

前提 G_A=GL_m、G_C=GL_N 是在 C(n) 上、常数域为 C 的 PV 群。

**主结论。**

1. A⊗C^∨ 不可约
2. 对一个原完整 triangle chord lobe B⊂[0,1]，或整个[0,1]，下列§2定义的同一几何泛函及实际列
   F_(j,k)(n)=I_j^B(n)s_k(n)，I_j^B(n)=∫_B H(v)^n v^j dv
   的 rational tail 求值是忠实的
3. 原增量 ΔJ_B=η(n)F(n) 的形式 trace extension，在这个实际周期列上没有再被 quotient 杀掉；实际增广列 (F,J_B) 也忠实
4. J_B 的最小标量 difference 模就是整个非分裂 extension。任何 rational finite-shift 算子 L 若使 LJ_B 最终为0，必有 L(1)=0

第4点关于一个固定角、一个指定完整周期列。它尚未识别原 signed-saddle 各 bad rate 群是否具有相同的完整列，也未处理不同角之间 q 组合。不能将本结论写成所有 bad 群或主猜想已解决。

## 0.1 ordinary GL 的同一对象应用

这里不把另一个finite-field GL结果直接跳成PV。将已审 CHAR0_MELLIN_BRIDGE §§1–6 的证明应用于ordinary N_a=Ind(L_a)，逐项输入为：

- INDUCED_IRREDUCIBILITY 的同一 H=κg² finite cover 给 Q系数的几何对象；在数域模型上有限spread，char0 middle extension简单
- ORDINARY_FINITE_FIELD_KATZ 给全部good-p几何convolution群GL_(e−1)，允许为每个固定M排有限坏集合
- 固定 mixed tensor 仍由同一 !→* image、dual及finite six-operation图构造，所以特化Hom维数、simple对象生成群reductivity、proper reductive群的mixed invariant反证全部不变
- 原ordinary N_a的Euler为e−1=2r；其generic Mellin已经准确识别为 d+2n dg/g 的原basis v^j dv，0≤j≤e−2
- Mellin Serre kernel/fullness和tensor桥是全部regular holonomic对象的一维论证，不使用圈的特殊节点或critical数目，因此仍适用

由此得到ordinary C(n)差分PV群GL_(2r)。κ^n的固定rank1 twist已经包含在同一H的Mellin对象内，不在最后任意扭掉 determinant。圈 GL_(r+1)则是原桥主定理本身。以上接法不为本稿引入任何未认证的原域Ore算子。

## 1. 不同尺寸 GL 的联合群含独立 derived factors

令 G 为 A⊕C 的共同 PV 群。由子范畴的 Tannakian quotient，G⊂GL_m×GL_N 的两投影都满；这不是先假设两模块独立。

记 g 为其 Lie algebra。其 derived algebra的两投影分别满射到 sl_m、sl_N；而 [g,g]⊂sl_m⊕sl_N。因此它是两个简单 Lie algebra 的 subdirect product。

这里 m=2r、N=r+1、r≥2，所以 m≠N，sl_m 与 sl_N 不同构。Lie-algebra Goursat 可作直接核验：两投影 kernels 给两边 ideals；由简单性，若 subdirect product 不是全 direct product，则两边 kernels都是0，迫两简单 Lie algebras同构，矛盾。故

[g,g]=sl_m⊕sl_N。

这已说明 G 包含连通群 SL_m×SL_N：其与该乘积的交的 identity component 具有完整同维 Lie algebra，在 connected SL_m×SL_N 中只能是整个群。此论证不要求 G 本来 connected。

事实上 G 的 unipotent radical也必为0：其两投影是 GL 中的连通 normal unipotent子群，只能平凡，而双投影 faithful。这里只作交叉核验，不用泛称两个不可约 factor就自动独立。

SL_m×SL_N 在标准 m×N 维 tensor V_A⊗V_C^∨ 上不可约，因为它是两个独立简单标准表示的 external tensor product。于是更大的 G 在此空间也不可约，得到 A⊗C^∨ 是简单 difference 模。

M=8 时 m=N=2，Goursat 允许 diagonal SL₂，此证不适用。原整数轨道 degree 也允许某个rank1 twist，不能假称它已排除该情况。

## 2. 尾序列求值是具体的 difference-module morphism

固定 B=[v₋,v₊]，定义 φ(v)=arg(1+(e^(iθ)−1)v)，它在[0,1]严格从0增至θ。令φ₋=φ(v₋)、φ₊=φ(v₊)，σ=sinθ，

R_θ(φ)=1/[cosφ+tan(θ/2)sinφ]，
F_m(q)=½∫₀^q t^m/(1−t)dt，m=dn+r。

本稿的具体几何对象是

V_(B,n)(P)=σ^(−1)∫_(φ₋)^(φ₊) W(2cosφ)^n P(2cosφ) F_(dn+r)(R_θ(φ)²)dφ，
J_B(n)=V_(B,n)(S_n)。 (2.0)

s=R的固定径向次数、1/sinθ归一及原S_n全部保留；对B=[0,1]，(2.0)就是原完整单角J_n。对真子lobe，J_B是同一三角形按两条角射线截出的部分积分，其constant quotient对应该部分积分的固定base period通道；不把它称为完整单角Λ值本身。

在该公式上作原inverse-CRT的角分部积分时，端点项含 √(4−X²)f(X)𝒬_n(P)(X)W(X)^n F_m(R_θ²)。每个内部lobe端点是f根，故有f^(2n+1)消失；原φ=0端点由√(4−X²)及W^n消失。若端点同时在unit circle，F_m仅log发散，仍被这些正次零点消掉。因此所有充分大n的内部边界项严格为0，增量限制到B后仍使用同一个η，没有另引入lobe边界period。

令 Seq(C) 为复杂数列按最终相等取商的环。C(n)通过在充分大整数处求值嵌入其中；rational function只有有限个整数 poles，故定义无歧义。shift是左移序列。以下只把 Seq(C)作为C(n)差分模的目标，不需要先声称它就是某个选定PV field。

对完整 chord lobe，端点是相邻 H=κg² 的零点。polynomial exact关系在所有充分大 n 的两端都为0，所以原 ordinary moment列满足

I^B(n+1)=C_a(n)^T I^B(n)。

对整个[0,1]同样成立：两个端点为g根，或把所有原lobes相加。圈系数始终满足 s(n+1)=B(n)s(n)。因此

F(n+1)=Q(n)F(n)，Q=C_a^T⊗B，

ev_B:A⊗C^∨→Seq(C)，e_j⊗c_k^∨↦I_j^B s_k

是明确的 C(n)-linear difference-module morphism。

它非零。I₀^B(n)>0 对每个充分大 n 成立。s(n)非零，因为 E_n 可逆且原角长列 ℓ^+非零；故 F(n)在每个充分大 n 都不是零列。有限坐标中至少一个并非最终零，从而 ev_B不是零 morphism。

第1节的不可约性迫其 kernel只能0或全模；非零排除后者。所以

ker ev_B=0。 (2.1)

这一步不把“每个固定n的非零列”当作全体 rational coefficients 的线性无关；后者真正来自已经证明的 tensor irreducibility。也不通过未认证的 meromorphic periodic constants 扩大常数域。

## 3. 形式 extension 的准确方向及 C(n) 非分裂

采用已审 POLYNOMIAL_CHORD_INCREMENT 与 INTEGER_ORBIT_EXT 的同一原域状态、同一 η(n)。定义抽象左 difference 模 E，basis为 F₁,…,F_(mN),j，规定

S F=QF，S j=j+ηF。

因而 exact sequence 的方向是

0 → A⊗C^∨ → E → 1 → 0， (3.1)

其中 quotient将 j送到1、全部 F_i送到0。对B=[0,1]，这里的1是normalized完整原period系数通道；对真子lobe，它是(2.0)对应固定base period的加法常数通道。两者均不被误称为先已存在的direct summand。

若 extension有rational section j−uF，则

u(n+1)Q(n)−u(n)=η(n)。 (3.2)

已审 INTEGER_ORBIT_EXT 在真实 polynomial chord de Rham商中证明：η的整数轨道上唯一可能pole是−1，且该点principal part确非零；Q在所有整数点holomorphic，在除−1以外的整数点可逆。最大/最小整数pole论证遂排除(3.2)。

原稿以 K(n) 写这些式子，但同一证明逐字在 C(n) 有效，而不只是“原域无解”被无理由升格。理由是：principal part非零来自固定 residual rational 1-form 的0/∞ residue矛盾，在扩常数后仍矛盾；对假想complex-coefficient u，最大/最小整数pole论证完全不变。故 E 在 C(n) 上亦非分裂。

对单lobe，增量 identity仍是同一 η：把已审 integration-by-parts限制到两个连续角零点之间，primitive边界含 fW^n𝒬，在内f根处为0，在φ=0处W^n为0；对所有充分大n足够。没有新增内部边界项。完整[0,1]则是原稿公式本身。因此实际 J_B(n)满足

J_B(n+1)−J_B(n)=η(n)F(n)。 (3.3)

## 4. 忠实 tensor 迫实际 extension 也忠实

由(3.3)得到实际求值 morphism

ev_E:E→Seq(C)，j↦J_B，F_i↦F_i(n)。

其kernel K与子模 A⊗C^∨的交由(2.1)为0。于是(3.1)的quotient map将K单射到简单模1。若K≠0，则K≅1且给(3.1)一个difference-module section，违背非分裂。因此

ker ev_E=0。 (4.1)

这正是此前 formal Ext到这个指定实际周期列之间缺失的一步。它依赖tensor irreducibility与非零列，而不是由某个积分的circle residue为0推整个闭包在kernel。

此外 η≠0，所以(S−1)j=ηF是 A⊗C^∨中的一个非零元素。该子模简单，j的cyclic差分闭包因而含整个 A⊗C^∨；再加j在quotient中的非零像，闭包就是E。

故最小标量annihilator的阶数是mN+1（允许先平移把Laurent Ore算子改为非负shift）；其对应cyclic模有一份平凡quotient。若L j=0，则应用quotient map得

L(1)=Σ_j L_j(n)=0。 (4.2)

由(4.1)，一个算子使实际 LJ_B最终零，当且仅当它在抽象E上杀掉j；所以(4.2)确是实际tail结论。

## 5. 同对象账目及尚未完成的 rate 群/方向问题

所有module matrices原本在K(n)，证明扩常数到C只用于证明不存在rational kernel和splitting。因此结论也排除K(n)上的对应kernel与算子。这里没有选择critical-root扩域里的filter，也没有新增跨域norm收益。

没有修改原weight、period coefficient1、实际最终s=R、有限处分母ideal或其它embeddings的period主项。一个杀掉J_B的算子被迫Σ系数0，因此不能同时保持normalized period系数；这只是一个特定实际周期列的结构结论，不产生新的小误差。

原signed-saddle rate群是多个Cramer缺省行及triangle lobes按同一最大phase完整合并后的对象。虽然每个term来自相关几何积分，还必须逐项验证其完整circle cofactor vector、相同η及同一normalization，并判它的tensor forcing非零，才能将本稿传给那个rate群。对不同角的q组合，ordinary模块可能有关联，单角Goursat不能直接当多角独立。本文均未作这两项升级。

所以本稿不宣称所有bad spectral群已经不可消去、不宣称任意q的Ext像非零，也不改善完整finite-place minimal norm。M8同样保留为未覆盖例外。
