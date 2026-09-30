# 负 r 满秩基准、descendant 的完整 Smith 因子与 regular 连接旗标

相关：[根点 Smith 与旗标](QUANTUM_ROOT_SMITH_FLAGS_ZH.md)、[独立审定](QUANTUM_ROOT_SMITH_FLAGS_REVIEW_ZH.md)。

2026-09-30。已通过[独立审核](QUANTUM_ROOT_SMITH_FLAGS_REVIEW_ZH.md)。

## 0. 本次闭合的实际缺口

固定 p=k/2，−p≤r<p（原目标范围为0<r<p），奇素数 ℓ>D、ℓ≡1 mod2M，τ₀=2/ℓ。本稿固定 μ 为原整数 m₀（也可任意固定整数），所以根点 q-state 基点 L=1；不把第6节的特征多项式用于非整数 μ。取 ε=Q/(−1)−1 为 cusp 局部坐标，Q=e^{2πi/τ}，ε 是 τ−τ₀ 的非零解析单位倍。

设 s=⌊(p+r)/2⌋。本稿证明以下全参数结论：原 D×D descendant 矩形 Y_r 的 Smith 指数为

**0（D−s次），k−s+1，k−s+3，…，k+s−1。**                (Smith)

故根点 rank Y_r=D−s，不是由 determinant 零阶猜出来。证明实际计算全部 determinantal divisors 的非零首项。

关键修复是允许合法基准 r*=−p。此前 K 公式在此仍成立，其 dual sine 积为空，因此 Y_{−p}(τ₀) 满秩。把未知基准 Y₀ 的问题化为显式有限 Darboux 矩阵，而无需先评价负 level rank-one cofactor。

所有退化支撑在 regular 中央特征值 λ=−1；目标 λ=−x 块保持单位。Smith 旗标确定了哪些 regular 链层消失，但未使满秩基准 Y_{−p} 的目标 entry 成为固定次数代数数。

## 1. r*=−p 的原积分与 K 评价仍合法

对 −p≤r<p 取 ρ=−r/k，C_r=t_c+e^{-iε_c}R，t_c=iρ/b，0<ε_c<π/2−arg b。这里 ε_c 是轮廓角，不是 cusp 坐标 ε。

分子 Φ 极点相对 t_c 为

(α+1/2)ib+(β+1/2−ρ)i/b.

ρ≤1/2，两个系数非负，第一个严格正。分母零点引起的极点相对 t_c 为

−(α+1/2)ib/n−[(β+1/2+r)/n+ρ]i/b.

第二个系数最小值为 (1/2−r/k)/n>0，故仍严格在下方。特别 r=−p、ρ=1/2 没有轮廓极点。Gaussian 二次项仍为 A、C>0，r 只改线性项；原绝对收敛、全 μ 整性及参数局部全纯性照旧。

Γ乘法中唯一公共 δ=0 位于 a=p、β=p−r。此下标在0,…,k内恰要求 −p≤r≤p；r=−p 时位于 β=k 边界，仍只取消一个因子。K 稿的 B 域证明也继续成立：δ 的第一周期系数在(−1/2,1/2)，第二系数在(−1,1)，只有删去的 δ0 会落入相应非负整格。

所有相位和残数计算代数上不变。此时 d=p+r≥0，meson 乘积为

n^k[∏_{j=1}^{p}2sin(πjτ)∏_{l=1}^{p+r}2sin(πl/τ)]^k.

对 r*=−p，第二积为空。若 ℓ>p，则 τ=2/ℓ 时第一积没有零，显示的初等指数亦非零。因此

**det Y_{−p}(μ;τ₀)≠0，对所有 μ。**                  (Base)

这里 Y_{−p} 是实际积分矩形，不是人为指定的初值矩阵。

## 2. 精确 descendant 矩阵及其有限 presentation

设 E=S₁，V=Q^μ，H²=Q，
a(E)=(1+H^{-1}E)^k，
d_j(E)=1+H Q^j E^n，
b_r(E)=H^A E^A∏_{j=r}^{r+n−1}d_j(E)/(1+HE)，
P_r=a(E)−Vb_r(E).

所有 −p≤r≤p 的 b_r 都是多项式，最高次数 D；被约去的因子属于实际 j=p。对 a≤r<p 定义

B_{a,r}(E)=∏_{j=a}^{r−1}d_j(E).

准周期与实际消极点移线给 I_r=B_{a,r}(E)I_a。由于 r<p，B_{−p,r} 不含 j=p，故它确实整除 b_{−p}。

Ore 顺序核验：EV=QVE，因此

**P_r B_{a,r}=B_{a,r}P_a.**                            (Darboux)

原 q 方程独立于整数 r，且 V(μ+jτ)=V(μ)。令 R_{a,r}(μ,τ) 为把 E^b B_{a,r}（0≤b<D）按 P_a 的递推约化为初始 D 个 E 幂的系数矩阵，列是这些系数向量。则

**Y_r(μ,τ)=Y_a(μ,τ)R_{a,r}(μ,τ).**                    (Y)

全部约化只除以递推最高项 −VQ^jH^{D+2na}，它是解析单位。R 是明确有限矩阵，没有未知积分系数。

### cokernel 不是由普通交换 resultant 猜测

以 e_j（j≥0）表示原 a 系统的移位值，关系为

E^j a(E)−VQ^j E^j b_a(E)=0.

这是自由秩 D 的解析模，因为最高系数都是单位。R 的像由全部 E^j B_{a,r} 生成；Darboux 恒等式允许只用前 D 个生成元。在 cokernel 中 B_{a,r}=0，而 b_a 被它整除（本稿只用 a=−p 或 a=0、r<p），所以所有关系化为 E^j a(E)=0。故严格有

**coker R_{a,r}≅R_an[E]/(a(E),B_{a,r}(E))，**          (Coker)

R_an=C{ε}。这个 presentation 保留了原非交换递推的 Q^j，没有把它误当普通 companion 多项式相乘。

## 3. 所有非单位因子精确局部化

改用 z=1+H^{-1}E，于是 a=z^k，E=−H(1−z)。有

d_j(E)=1−Q^{p+1+j}(1−z)^n.

在 ε=0，Q=−1。若 p+1+j 奇数，此因子在 z=0 为2，单位；若偶数，则在 z=0 有一个简单根，其余 n−1 根都离开0。

对 a=−p，j=−p,…,r−1，偶数指数恰为2,4,…,2s，s=⌊(p+r)/2⌋。对应解析根

z_t(ε)=1−(1+ε)^{-2t/n}=(2t/n)ε+O(ε²)，1≤t≤s.

在 R_an[z]/z^k 中，B_{−p,r} 等于一个可逆因子乘

f(z,ε)=∏_{t=1}^s(z−z_t(ε)).

因此 (Coker) 的非单位 Smith 因子恰是 k×k 截断乘法矩阵 M_f（乘 f，模 z^k）的因子。D×D 的 R 另外只添加单位因子。

对于原请求中的 R_{0,r}，完全同样的结论成立，但 s 替换为

s_{0,r}=⌊(p+r)/2⌋−⌊p/2⌋，

根斜率取区间 p+1,…,p+r 中各正偶数除以 n。下节只需要这些斜率严格为正，并不要求从2开始。

## 4. 全部 determinantal divisors 的首项：明确 Schur minor

记 α_t=2t/n>0。f 的 z^j 系数为

f_j(ε)=(−1)^{s−j}e_{s−j}(α)ε^{s−j}+O(ε^{s−j+1})，0≤j≤s.

以基1,z,…,z^{k−1}，M_f 的行 i、列 l 条目是 f_{i−l}，越界为0。

大小 a 的 minor，每个非零排列项的估值至少

a s−Σ行指标+Σ列指标 ≥ a(s−k+a)，

并且估值非负。

若 a≤k−s，选行 s,…,s+a−1、列0,…,a−1，矩阵三角且对角 f_s=1，给 unit minor。

若 a=k−s+t，1≤t≤s，选最后 a 行、最前 a 列。该 minor 的最低可能阶为 at，首系数除整体符号外恰为

det(e_{t−i+l}(α))_{0≤i,l<a}=s_{(a^t)}(α₁,…,α_s).     (Lead)

这是 dual Jacobi–Trudi 恒等式；分拆为 t 行、每行 a 格。它在 α_j>0 时严格为正：Schur 的半标准 tableau 展开系数非负，且以第i行填i（1≤i≤t）给一个严格正项。因此首项不消失。O(ε²) 根扰动只贡献更高阶。

故所有 determinantal divisors 的估值准确为

v_a=0（a≤k−s），
v_{k−s+t}=t(k−s+t)（1≤t≤s）。

相邻差给非单位 Smith 指数

k−s+1，k−s+3，…，k+s−1.

这计算了具体首非零 minor，并非只复核指数总和 ks。对任意正 α 的 R_{0,r} 同理。

## 5. 原 Y₀ 和所有物理 Y_r 的实际 Smith 形

(Base) 说明 Y_{−p} 是根邻域的可逆解析矩阵。由 (Y)，左乘它不改变任何 determinantal divisor。于是第4节确切决定原 Y_r 的全部 Smith 指数，得到 (Smith)。尤其

r=0：s₀=⌊p/2⌋，rank Y₀(τ₀)=D−⌊p/2⌋；
原 r：rank Y_r(τ₀)=D−⌊(p+r)/2⌋。

Σ正指数=ks 与已审 K 的零阶一致，但这里 rank 与每一个指数已有独立 minor 证据。

第4节明列的是在实际基准 Y_{−p} 下、再经 (Coker) 的可逆有限 presentation 约化后的连接 minor。它不等于声称某个预指定原始行列编号的 minor 恰有该首项。原矩形所有 a 阶 minors 的首项向量由可逆外幂变换得到，故同一最小阶至少一个分量非零；其精确非零线性组合由 Y_{−p}^{−1} 及上述有限消元给出。

Y_{−p}^{−1} 本身有实际 cofactor/K_{−p} 积分表达，K_{−p}(τ₀)≠0。这是一个真正的解析归一化连接框架；它尚不是算术上固定域的基。

## 6. 退化准确定位于 regular Jordan 旗标

在 ε=0，E²+1=2z−z²，是 z 的单位倍。因此 (Coker) 的根点 quotient 为 C[z]/z^s，中央 E² 的特征值只有−1，Jordan 长度恰 s。

根点 q 的 ℓ步 companion Mℓ 特征多项式已审为

(1+λ)^k[G(−λ)−1].

λ=−1 处 G(1)=n^n≠1，故重数恰 k。该 regular 部分是一条 k 长 Jordan 链：在 ℓ维 Floquet 的 E 对角化表示中，a_+(cq^j) 只有一个位置为0，阶 k；其它 ℓ−1 个对角系数为单位。b_+ 在此可能另有零；消元只使用上述 a_+ 单位，因此不受影响。沿断开的循环依次消元，剩下一个标量方程，其零阶恰 k。故对应 Smith 局部 presentation 只有一个长度 k 因子，不能拆成多个 Jordan 块。

(Y) 以及 ℓτ₀=2 给中央 intertwining；Y_{−p}(τ₀) 可逆，把 cokernel 的 E² 旗标送至物理 q-state 旗标。因此

**im Y_r(τ₀)=V_nonreg ⊕ (Mℓ+I)^s V_reg，**             (Flag)

其中 dim V_reg=k，dim V_nonreg=C。regular 链恰丢失 s 个 quotient 层；所有非regular 中央块都保留。

目标 λ=−x 属于 V_nonreg。每一对 descendant 因子在该块的中央值是

1+λ^n=1−x≠0.

单独剩余因子若为零也会迫使 λ^n=−1，而 G(−λ)=1 不允许此事。因此 R 的目标局部块可逆，包括全阶局部解析提升。这说明根点退化不来自目标谱线。

## 7. 算术范围与新剩余量

有限 Darboux 矩阵只依 Q,H,V；固定整数 μ 和 ℓ mod4 后，其 cusp 系数规范可在固定代数域内表达。Schur 首系数的分母只由 n 及有限、依 k,r 的正有理数控制，不随 ℓ扫描而变化。

但把实际 Y_r 左归一为此有限模型使用了 Y_{−p}^{−1}；其 entries 仍是量子周期。K_{−p} 的有限乘积只控制其 determinant，不使该满秩参考框架具有已知固定域 entries。目标 block 为单位意味着它未被 Smith 退化消去，并不使其 scalar connection 自动下降。

本次真正解决的是原 Y₀ 及全 r 的 regular Smith 指数、根点秩和消失旗标。下一算术缺口已转为满秩、无 determinant 退化的基准 r=−p 在目标 CRT 谱线上的归一化连接 entry；不能再次把未知项藏进“选择一个单位基”而不追踪它的周期性质。
