# 满秩负 r 基准与目标 CRT 周期的根点 parity 连接

相关：[根点 parity 连接](QUANTUM_ROOT_PARITY_CONNECTION_ZH.md)、[独立审定](QUANTUM_ROOT_PARITY_CONNECTION_REVIEW_ZH.md)。

2026-09-30。独立短补充，已通过独立审核，见 QUANTUM_ROOT_PARITY_CONNECTION_REVIEW_ZH.md；不修改已审 Smith/K 稿。

固定 p=k/2，r*=−p，τ₀=2/ℓ，ℓ>D、ℓ≡1 mod2M。Q=−1，H=e^{πiℓ/2}，H²=−1。μ 固定整数，所有 μ+a 使用同一 q companion 基点 L=1。

令 Π_x 是已审根点中央 Mℓ 特征值 λ=−x 的 rank-one CRT 投影。定义投影后的整数 descendant 序列

j_r(a)=e₁ᵗΠ_x (I_r(μ+a+jτ₀))_{0≤j<D}.

明确取与原过滤积分相同的 CRT 多项式 A_x；[局部投影](QUANTUM_LOCAL_PROJECTORS_ZH.md)第4、6节已经证明 Π_x=A_x(−Mℓ)。因此根点中央恒等式给 j_r(a)=A_x(−S₁²)I_r(μ+a)。只有当 r、μ 取原目标 r_a、m_a 且此处 a=0 时，才与旧已审 Kummer 定理的过滤积分 J_a 完全相同；不把该旧结论自动移给其它坐标。

它满足 j_r(a+2)=λj_r(a)。这是 ℓτ₀=2 及中央谱投影的实际等式，不是把 off-root 两纤维当成闭轨。

## 1. 两个 parity 情形的精确公式

由已证实际 descendant 恒等式

I_r=∏_{j=−p}^{r−1}(1+H(−1)^j S₁^n)I_{−p}，

每对相邻因子等于1+S₁^{2n}。令 p+r=2s+e，e∈{0,1}，则

若 e=0：

**j_r(a)=(1−x)^s j_{−p}(a)。**                         (Even)

若 e=1：

**j_r(a)=(1−x)^s[j_{−p}(a)+H(−1)^{r−1}λ^p j_{−p}(a+1)]。** (Odd)

这里 n=2p+1、λ^n=−x，用到了 x^k=1。未引入新的 period 或取共轭关系。

对两项向量 z_r=(j_r(0),j_r(1))ᵗ，令

T_λ=[[0,1],[λ,0]]，T_λ²=λI，
β=H(−1)^{r−1}λ^p。

则 Odd 公式为

z_r=(1−x)^s(I+βT_λ)z_{−p}，
det(I+βT_λ)=1−β²λ=1+λ^n=1−x≠0.                       (Unit)

所以两个 parity 方向整体的连接矩阵显式可逆，其系数在固定 Q(ζ_M,i) 内，与 ℓ 无关，除 H 随 ℓ mod4 变化。不能在未证明某个坐标非零前把 (Odd) 写成该坐标的非零 scalar ratio。

## 2. dual 方程给固定域 projective 约束

在基准 r*=−p，将两个多项式按 E²=λ 约化：

a(E)≡a_e(λ)+E a_o(λ)，b_{−p}(E)≡b_e(λ)+E b_o(λ)。

V=(−1)^μ。实际 dual 方程给

(a_e−Vb_e)j_{−p}(0)+(a_o−Vb_o)j_{−p}(1)=0.             (Line)

下一整数点用 −V，结合 j(2)=λj(0) 得第二式。两式矩阵确为 rank1：在二点商 E²=λ 上有 a(E)a(−E)=b(E)b(−E)=(1−x)^k≠0，a 为单位，所以两行不可能同时为零。因而这是一条固定域的 projective 解线；具体选择哪个非零坐标作归一化，仍应检验相应分母，不可凭公式外观除零。

## 3. 算术边界

Even 情形仅乘固定域非零因子 (1−x)^s。在已经按上述相同 filter、r_a、m_a 识别为原 J_a 的坐标上，此前 relation(H) 下目标周期乘积的非平凡 ℓ-Kummer 类不会仅由该固定域变换被吸收：在现有固定常数幂的 Kummer 方程中，基域乘子的 ℓ 次幂是平凡类。

Odd 情形同样只有已明确的固定域二分量变换；它本身没有给 z_{−p} 的 scalar normalization。满秩基准、完整 Smith 旗标以及可逆 parity 连接均与原目标的高次数相容，不构成新的次数下降。
