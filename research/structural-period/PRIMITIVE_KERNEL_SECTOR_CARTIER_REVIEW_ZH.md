# 本原族 kernel 扇区完整 Cartier 降度：独立审定

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。全文 §§0–5 数学通过。对象是已审 LARGE_PRIME_PROFILE 中同一 P_n、实际 degree 2m 和完整 raw A；结论仅覆盖 Criterion 成立的 kernel 扇区。

## 1. 小模指数与平方自由性

p∤2T 时，T 次单位根在特征 p 中互异。将 ζ、ζ^{-1} 配成 X=ζ+ζ^{-1}，除 ±1 外配对无碰撞；所以 f_M 在当前 p 处平方自由，并与 D=X²−4 互素。

Frobenius 将 V(X^p)−V_E(X^p) 中每个根的重数放大 p 倍。因此 f^{2n+1}D^n 整除 D^h[V(X^p)−V_E(X^p)] 等价于小变量中的

f^{ceil((2n+1)/p)}D^{ceil((n−h)/p)} | V−V_E。

n=ap+b、h=(p−1)/2 时，两个 ceiling 恰为 2a+δ+1 和 a+δ，其中 δ=1_{b>h}。这包括 b=h 的边界：第一 ceiling 为2a+1，第二为a。E=0 时输入零，单独处理正确。

## 2. Criterion 与唯一性，不能只比较点值

已审核空间为 D^h F_p[X^p]。若 Θ₀ 属于核且非零，Θ₀ 为奇多项式迫 V 为奇；degree 条件为 p−1+p deg V≤2m−1。写 deg V=2j−1，该条件恰为 j≤floor(m/p)=H。因此等价门槛是 deg V≤2H−1，没有把 floor(m/p) 改成粗上界。

还须利用原余式的严格 degree 限制，而不能任取同余类代表。记 d=R+1、deg𝒯_n=2dn+R。

δ=0 时，若 deg V≥deg U=2da+R，则对应核多项式 degree 与 deg𝒯_n 的差至少

d(p−1−2b)≥0。

δ=1 时，同一差至少

2d(p−b)+p−1−R>0。

两者都违反原余式 degree<deg𝒯_n。故 V 必须是唯一小余式 V̄。反向若其 degree≤2H−1，则 D^hV̄(X^p) degree≤2m−1<deg𝒯_n，且满足同一整除同余，因此确等于 Θ₀。

由 pQ_n=p+D(pP_n)，模 p 后是 D(Θ₀)，而已知 Q_n 至多有一个系数 p 分母。因此 Criterion 也确等价于 Q_n 的系数 p-整；此处没有推断 raw A 整。

## 3. 齐次式、无根式 Cartier 和符号

对 P 的单项 X^{2j+1}，Ψ_m(P) 对应 (z−w)(z+w)^{2j+1}(zw)^{m−j−1}，是普通齐次多项式，未引入实际根式。代入 P=D^hV̄(X^p) 并用 (z+w)^p=z^p+w^p、(z−w)^p=z^p−w^p，精确得到

Ψ_m(P)=(zw)^u Ψ_H(V̄)(z^p,w^p)，m=Hp+u。

端点插值项在完整角值 P(X_a)=0 后相消，不能逐频率删掉。V_E 在 f 根上为0，小模含 f，故 V̄ 也在所有目标角为0，降度后的弦式仍是完整多项式。

令 α=2−X_a、T_v=1−αv(1−v)，则 ω=(1−2v)dv/[v(1−v)]=−dT_v/(1−T_v)。差 T_v^uω−ω=Σ_{j=0}^{u−1}T_v^j dT_v 是 exact；因 u<p，每个 primitive 的分母 j+1 为单位。无根式 Cartier 将所有 exact 微分杀掉，并对 f(v^p)ω 满足 K_p(f(v^p)ω)=f(v)K_p(ω)。

此外 ω=(1/v−1/(1−v))dv，直接展开可见 K_p(ω)=ω。目标 Frobenius 角所需外因子为1/(Z^p−Z^{-p})，原因子为1/(Z−Z^{-1})，比值恰是

(Z^p−Z^{-p})/(Z−Z^{-1})=(Z−Z^{-1})^{p−1}=D(X_a)^h。

因此正文外部 D^h 的正号和常数均正确。这里使用无根式算子，常数不取 p 次根；没有把此规范与经典半线性 Cartier 混用。

## 4. 从微分恒等式回到完整首层

对原弦多项式 B(v)dv，K_p 的积分等于 Σ_e B_{ep−1}/e，即已审大素数 profile 的首层泛函。降度后 degree≤2H−1，且 2H<p（来自 p²>2m+2），所有积分分母均为 p 单位。

合入径向 −D(X_a)^h S_H(X_a^p) 后，得到 D(X_a)^h A[H,V̄] (X_a^p)，核准 FullDescent。完整方向的 ν 恒等式给

ν_aD(X_a)^h=ν_pσ_p(ν_a) mod𝔭，

所以正文 ν_pσ_p(B_{a,δ,H}(q)) 确是完整方向和。σ_p 只作用于已明确的代数数，没有共轭未知的 period 关系。

## 5. 有限分层及保留范围

有界 n/p 给有限 E、(a,δ,H)；V_E 与小余式都在固定数域内，只有有限固定分母和最高系数需要排除。非零完整 B 的范数再提供有限坏素数集。偶然模 p 降阶必须先排除，正文保留了这一条件。

这些结论只把 kernel 扇区压缩为固定代数测试。补集、首层消失后的模 p² lift、完整第一份分母密度和全嵌入净量都未关闭。不能把系数整性当完整积分整性，也不能移植旧 H_L^{2n} 族密度。

数学审读版本 SHA256：167e435f0caa6b4bcb2c769ef11e7a88d71f629cc7bef9db798fce127af7785d。

最终读回：正文仅更新审定状态和审稿链接，公式与证明未改。最终正文 SHA256：96a6de090a700ae886fea786d495b1dde831e7a1839d10be6b540c218a2d3157。全文通过并冻结。
