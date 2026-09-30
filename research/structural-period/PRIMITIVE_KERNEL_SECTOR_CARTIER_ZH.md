# 同一本原族的 kernel 扇区：有限小余式与完整 Cartier 降度

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。独立新稿，已通过独立审读，见 [PRIMITIVE_KERNEL_SECTOR_CARTIER_REVIEW_ZH.md](PRIMITIVE_KERNEL_SECTOR_CARTIER_REVIEW_ZH.md)。保持 LARGE_PRIME_PROFILE 的同一 P_n、实际 m 与 raw A。这里真正压缩一部分大素数扇区为有限固定代数测试，不宣称覆盖其补集或单层密度。

## 0. 结果

令 D=X²−4，p∤2T，p²>2m+2，h=(p−1)/2，n=ap+b（0≤b<p），δ=1_{b>h}，E=floor(2n/p)=2a+δ，H=floor(m/p)。采用已审 ShortKernel 的固定小多项式 V_E。定义

U_{a,δ}(X)=f(X)^{E+1}D(X)^{a+δ}，
V̄_{a,δ}(X)= V_E(X) mod U_{a,δ}(X)。 (SmallRem)

余式在特征零按首一除法定义，在好 p 处约化。其模 p degree 记 g，零多项式取 g=−∞。

则 Θ₀=pP_n modp 满足

**𝒟(Θ₀)=0 ⇔ g≤2H−1。** (Criterion)

成立时有精确式

**Θ₀=D^h V̄_{a,δ}(X^p)。** (KernelRep)

定义低 degree 2H 的齐次 period1 权重，其圆周值为 1+𝒟(V̄_{a,δ})；其代数余项记 A[H,V̄] (X)，使用与原对象相同的标准三角形归一化。则

**p²A_{n,a₀} ≡ (X_{a₀}²−4)^h A[H,V̄] (X_{a₀}^p) mod𝔭。** (FullDescent)

下标 a₀ 是角指标，不能与 base-p 高位 a 混同。完整方向仍须先乘 q_{a₀}ν_{a₀} 求和。

在有界 n/p 上只有有限个 (a,δ,H) 与固定 V̄。排除这有限族的固定分母和非零 leading coefficient 所含素数后，Criterion 与完整方向的非零测试都变成固定代数测试。因此此 kernel 扇区有真正有限分层。非kernel 扇区仍使用已审完整模 p² 算法；本文没有把它默认填入任何密度。

## 1. Frobenius 整除精确降低原 Hermite 模

已审 ShortKernel 是

Θ₀=Rem_{𝒯_n}[D^h V_E(X^p)]，𝒯_n=f^{2n+1}D^n。

E=0 时 V_E=0，所有结论直接成立。以下 E≥1，所以 n>h。

p∤2T 保证 f 与 D 在 F_p 中互素且都平方自由：其根来自互异的 T 次单位根，圆周端点不会与本原内点碰撞。故

𝒯_n | D^h[V(X^p)−V_E(X^p)]

当且仅当

f^{ceil((2n+1)/p)} D^{ceil((n−h)/p)} | V−V_E。

两个指数分别是 E+1 与 a+δ，得到 (SmallRem) 的小模。这是完整多项式整除，不是仅对若干根的值比较。

## 2. degree 与 𝒟 核的等价

特征 p 的多项式核为 D^h F_p[X^p]。Θ₀ 为奇多项式且 degree≤2m−1，所以若其在核中，写为 D^h V(X^p) 时 V 也奇，且

p−1+p deg V≤2m−1。

奇偶性将此等价为 deg V≤2H−1。第1节又使 V≡V_E mod U_{a,δ}。

还须排除添加 U 倍数的自由度。令 d=R+1。

- δ=0 时 deg U=2da+R，且 2n+1≤(2a+1)p。任何 deg V≥deg U 的核多项式 degree≥p−1+p(2da+R)≥deg𝒯_n
- δ=1 时 deg U=2d(a+1)，同一 degree 下界更严格大于 deg𝒯_n

而原余式 degree<deg𝒯_n，故 V 必须恰是唯一小余式 V̄。反过来，若 deg V̄≤2H−1，D^h V̄(X^p) 的 degree<2m≤deg𝒯_n，且第1节给正确同余，因此它就是 Θ₀。这证明 Criterion 与 KernelRep。

注意 Criterion 等价于 Q_n 的系数在该 p 处整，因为 pQ_n=𝒟(Θ₀) modp；但它并不自动使完整 raw A 整。

## 3. 完整弦 Cartier 恒等式

对奇多项式 P，设

Ψ_m(P)(z,w)=(z−w)(zw)^{m−1/2}P((z+w)/sqrt(zw))。

每一项都是普通齐次多项式。若 P(X_{a₀})=0，则已审弦算子在该角化为

ℬ_m(P)(X_{a₀},v)dv = Ψ_m(P)(z(v),w(v))/(Z−Z^{-1}) · (1−2v)dv/[v(1−v)]。

这里 Z=ζ^{a₀}，z(v)=1+(Z−1)v、w(v)=1+(Z^{-1}−1)v。端点插值项已经因 P(X_{a₀})=0 完整消失。

写 m=Hp+u，0≤u<p。对 P=D^h V̄(X^p)，直接齐次化给

Ψ_m(P)(z,w)=(zw)^u Ψ_H(V̄)(z^p,w^p)。

令 T_v=zw=1−(2−X_{a₀})v(1−v)。基底微分 (1−2v)dv/[v(1−v)] 等于 −dT_v/(1−T_v)。又

T_v^u dT_v/(1−T_v)−dT_v/(1−T_v)=−Σ_{j=0}^{u−1}T_v^j dT_v。

右侧在 F_p 中 exact，因为 1≤j+1≤u<p，Cartier 将其杀掉。Frobenius 乘子从 Cartier 提取后，原外系数 1/(Z−Z^{-1}) 与目标角 X_{a₀}^p 所需 1/(Z^p−Z^{-p}) 的比恰为 (Z−Z^{-1})^{p−1}=D(X_{a₀})^h。因此无根式 Cartier 算子满足

𝒦_p(ℬ_m(Θ₀)(X_{a₀},v)dv)
 =D(X_{a₀})^h ℬ_H(V̄)(X_{a₀}^p,v)dv。

V_E 在 f 的全部根为0，小模含 f，所以 V̄也在这些根为0；右侧仍是多项式微分。degree≤2H−1<p，由 p²>2m+2 保证，其积分分母均为 p 单位。故此恒等式积分后就是完整弦首层降度，而非丢掉任何边界。

## 4. 合入径向及原关系方向

低权重的圆周平均为1，且 angular primitive V̄ 在目标角消失，所以同一 period–log 分解给

A[H,V̄] (X)=−S_H(X)+∫₀¹ℬ_H(V̄)(X,v)dv

在所有目标角成立。合入已审径向 Cartier 恒等式，得到 FullDescent。

令 B_{a,δ,H}(q)=−Σ_{a₀}q_{a₀}ν_{a₀}A[H,V̄] (X_{a₀})。则完整方向满足

p²a_n(q) ≡ ν_p σ_p(B_{a,δ,H}(q)) mod𝔭。

这是有限固定代数数的合法 Frobenius，不共轭未知 period 关系。若该 B 非零，排除固定范数坏素数后所有 𝔭|p 上实际 v=-2；B=0 时仅知双层消去，单层仍需完整模p² lift。

## 5. 仍待解决的范围

对有界 n/p，原实际 s_n 最终稳定使 m=dn+s/2，从而 H 仅在有限个精确 floor 区间改变；端点按实际整数 floor 处理。不把 g 的偶然模p降阶忽略，只有排除对应有限小族的固定 leading coefficient 坏素数后才可用其特征零 degree。

Criterion 不成立时，首一余式校正不属于 𝒟 核，本文降度不可用。其完整 TopPrimitive/Boundary2 已知，但是否也能压成有限代数值仍未证明。本文没有给完整第一份分母密度，没有把 Q 的系数整性误认为 raw A 的整性，也未得到主猜想所需净量。
