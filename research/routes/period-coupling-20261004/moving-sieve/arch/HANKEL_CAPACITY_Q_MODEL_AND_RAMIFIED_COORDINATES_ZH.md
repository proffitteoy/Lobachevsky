# moving Hankel 的合法固定 cut、负的 q-Hankel 上界与整数分歧坐标费用

2026-10-03。独立研究稿；不修改既有冻结包。本文不证明原周期猜想。

## 结果先行

1. 对既有实际非零 x-Hankel，原 inverse cut E=[−3,3] 上的合法 contour 方法给每个嵌入 log|Δ_N|≤s² log(3/2)+o(s²)。原关系没有消掉指定 target 的全部分支，所以不能删除 cut 的端点3。
2. 一个新的实际辅助数是直接对 h_N 的 q 系数取同尺寸 Hankel。它保持同一个 p⁴ 反对角非零性及完整 O(N^{3/2}) 分母，并且每个嵌入严格有 log|Δ_N^q|≤−(1/2+o(1))s log s=−(1/4+o(1))N log N。该负界来自有理低秩近似，不使用原关系，仍不足以胜过分母。
3. 整数平方根坐标 x=u/(1+u+u²) 的继承 cut 容量仍恰为3/2，并非平方根消去就自动降容量。
4. 任意阶整数分歧坐标 f_m(u)=u/[3u+(1−u)^m] 确实存在。其自然 inverse cut 是连通 m 臂树 K_m，且 log cap K_m=log m+O(log log m)。m=2DP 时，这一几何项的规模变为 s² log cap K_m=N³/12+o(N³)。这不是实际 determinant 下界，也不是其他 cuts 不可能改进的结论。

## 1. 固定 x cut 的证明接口

沿基点的主分支令

Ω=C\((−∞,−1/3]∪[1/3,∞))，E=[−3,3]。

所需全局事实是原 modular inverse q(x) 在 Ω 单值全纯、|q(x)|<1，q(0)=0；F 同一分支在 Ω 全纯。该事实来自原 Hauptmodul 的覆盖，而不是从 target 上的分歧覆盖全纯性推出来的。原坐标可写

x(τ)=η(2τ)²η(12τ)⁴/[η(4τ)⁴η(6τ)²]。

它在 X_0(12) 只有一个一阶 pole（denominator-4 cusp）和一个一阶 zero（∞ cusp），故为 degree-one Hauptmodul；其六 cusp 值为0,±1/3,±1,∞。把除基点以外的这些点置于所删实 rays，沿 Ω 的 lift 给上述 q 分支。环绕0的 parabolic monodromy 是 τ↦τ+1，取 exp(2πiτ) 后消失。

在任一固定 compact Ω 内，所有 σ(H_N) 一致有界：这是把 compact 经真正合法的 q(x) 分支映到一个固定 |q|≤R<1，然后才使用 Lambert 源估计。无需跨 target 或访问其他 sheets。

令 G_N(z)=H_N(1/z)/z。在 E 外的固定光滑 Jordan contour Γ 上，所有嵌入有统一有界 variation 的复测度

dμ_N(z)=G_N(z) dz/(2πi)，c_n=∮Γ z^n dμ_N(z)。

Heine 恒等式是

Δ_N=1/s! ∮_{Γ^s} ∏_{i<j}(z_i−z_j)² ∏_j dμ_N(z_j)。

于是 |Δ_N|≤M_Γ^s/s! · d_s(Γ)^{s(s−1)}，其中 d_s 是 s-point transfinite diameter。固定 Γ 后令 s→∞，再令 Γ 缩到 E，得

limsup_N log|σΔ_N|/s²≤log cap E=log(3/2)。

这给的是正二次上界。不能从此推得 Δ 实际按这个速率增长，也不能忽略 complex signed measure 的抵消。等价的 monic-Chebyshev 行列变换会得到同一 cap(E) 常数，Christoffel kernel 本身不会免费改变 support。

### 为什么原关系不把 target 从 support 删除

原关系下，H_0/A=C_0+Σ r_n Q^n，且 r_1=1−8ρ/3≠0，而 x−1/3=−(4/3)Q²+…；因此 x=1/3 仍是平方根 branchpoint。moving p 源还保留 primitive 2p 局部特征，delayed source 保留 primitive 2D 特征。它们在有限覆盖参数中全纯，不在 x 中单值全纯。

一个非有理函数的无限 Hankel 矩阵不可能有限秩：有限秩强迫 Taylor 系数满足常系数线性递推，从而生成函数有理。显式非整数局部指数已经排除这里的有理性。因此“源只有 O(N/logN) 个”不推出 Hankel rank O(N/logN)。这不排除定量低秩近似，下一节正是合法近似。

## 2. 新的 q-Hankel：真正负的 N log N 上界

沿原参数 N=6p²、Z=2p²、a=3p²、s=a+1，定义

b_n=[q^n]h_N(q)，Δ_N^q=det(b_{i+j})_{0≤i,j<s}。

只使用 n≤N 的 jets。delayed repair 首阶>N，前缀筛恒等式使

b_n=Σ_{3m|n,,P⁺(m)≤√Z} χ₋₄(m)(−1)^{n/(3m)−1}/m²
 −κ Σ_{4m|n,,P⁺(m)≤√Z} χ₋₃(m)(−1)^{n/(4m)−1}/m²。

n=0 时两和取0。坏素数2、3已在小素数集合中。

既有首层 p⁴ 证明直接适用于 b_n：p⁴b_n 在 p 处整，n<a 时模p为0，n=a 时模p为1。因此

Δ_N^q≠0，v_𝔭(Δ_N^q)=−4s 对所有𝔭|p。

若 Bκ∈O_K，L_N=∏_{ℓ≤√Z} ℓ^{floor(log_ℓ Z)}，则 (B L_N²)^s Δ_N^q 是非零代数整数。完整 norm 分母仍为 O(N^{3/2})。

### 低秩分拆

取 M=floor(√s/log s)。对充分大 s，M<√Z。取有理函数

R_M(q)=Σ_{m≤M} χ₋₄(m)q^{3m}/[m²(1+q^{3m})]
 −κ Σ_{m≤M} χ₋₃(m)q^{4m}/[m²(1+q^{4m})]。

有理函数 q^d/(1+q^d) 的无限 Hankel rank 至多 d+1；把全部常数 polynomial parts 合并后，可用

rank Hankel(R_M)≤1+Σ_{m≤M}(3m+4m)=O(M²)=O(s/log²s)=:r_s=o(s)。

这是一个真正的有限 rank 有理块，并未把整个 Lambert 源误认为低秩。

余矩阵 E=A−Hankel(R_M) 中每个 entry（仅 n≤N）满足

|e_n|≤C_σ τ(n)/M²≤s^{−1+o(1)}。

最后一步用标准 divisor bound max_{n≤N}τ(n)=N^{o(1)}。于是 ||E||_F≤s^{o(1)}。全矩阵 A 的所有 entry 一致有界（用 Σm⁻²），故 ||A||_2≤C_σ s。

设奇异值按递减排列。rank-r_s perturbation inequality 给

σ_{r_s+j}(A)≤σ_j(E)，1≤j≤s−r_s。

对余下乘积用平方和的 AM–GM：

|det A|≤(C_σ s)^{r_s}
 [||E||_F/√(s−r_s)]^{s−r_s}。

取对数即

log|σΔ_N^q|≤−(1/2+o(1))s log s
 =−(1/4+o(1))N log N。

两个实嵌入相加的上界为 −(1/2+o(1))N log N。全部推理不依赖 G=κL；因此它尚未利用真正的周期假设。分母下界 −O(N^{3/2}) 比该负上界更低，仍相容。

这一替代对象把固定 x-capacity 的正 N² 项彻底去掉，代价没有隐藏在坐标分母中：此处直接定义 q-Hankel，q/x 与 F 的整数三角转换只用于保持算术首层，并未声称两份 determinant 相等。下一步若继续，明确需要改进这份实际 q-Hankel 的完整分母，或得到 period-dependent 的更强 singular-value 衰减。

## 3. 平方根整数坐标：精确 capacity 不变

取 x=u/(1+u+u²)，在基点的逆为 u=(1−x−√((1+x)(1−3x)))/(2x)。两边 Taylor 均为整数、线性项1。令 v=1/u、z=1/x，则

z=v+1+1/v。

原 cut E=[−3,3] 对主 infinity sheet 的 filled inverse compact 恰为

K=闭单位盘 ∪ [−2−√3,−1]。

Joukowski 映射 z(v) 把 C\K 双全纯映到 C\E，且 z=v+1+O(1/v)。因此 infinity 处 derivative 为1，Green 函数比较给

cap K=cap E=3/2。

这是一条精确、没有任何非整数缩放的费用等式。原 H_0 的条件平方根确实在 u=1 消失，但 moving p 源在那里仍有 p 分歧，因此不能只凭坐标名字或局部展开去删掉 K 的边界。更优的另外 cut 必须另证全部 monodromy 条件；本文没有证明所有 admissible cuts 的容量下界。

## 4. 任意阶整数分歧坐标及其自然 cut 的容量

定义

f_m(u)=u/[3u+(1−u)^m]，m≥4。

分母常数项1，所以 f_m∈u+u² Z[[u]]，形式反函数也在 x+x² Z[[x]]。并且

f_m(u)−1/3=−(1−u)^m/[3(3u+(1−u)^m)]。

u=1 恰有 m 阶分歧，f'_m(0)=1；[u²]f_m=m−3。这确实允许 m=2DP 清掉指定 target 的全部有限分歧。

逆变量下令

R_m(v)=1/f_m(1/v)=3+(v−1)^m/v^{m−1}。

自然 compact K_m=R_m^{-1}([−3,3])，即 (v−1)^m/v^{m−1}∈[−6,0]。R_m 的有限 critical points 为 v=1（重数m−1）及 v=−(m−1)（简单），对应值3及

3−A_m，A_m=m^m/(m−1)^{m−1}>6。

对 t∈(0,6]，方程 (v−1)^m+t v^{m−1}=0 的 m 个根均简单，能沿 t 连续延伸到 t=0 的共同点1。因此 K_m 是 m 条弧只在1处相交的连通 compact（没有第二 critical value 进入这个区间）。

### 可直接验证的容量下上界

当 m 足够大，置 r=2log m/m。考察 u=r e^{iθ}，θ 从0增到 θ_0=4π/(mr)=2π/log m。连续函数

Φ(θ)=m arg(1−r e^{iθ})−θ

从0变到小于−π（用 arg(1−re^{iθ})=−arctan[r sinθ/(1−r cosθ)] 及小角下界）。故有某个0<θ<θ_0使 Φ=−π。

与此同时 θ_0→0，r→0，故一致地

|(1−u)^m/u|≤exp(−(3/4)mr)/r
 =1/[2√m log m]<6。

于是 v=1/u∈K_m 且 |v|=m/(2log m)。K_m 还含1。对连通 compact 使用 cap K≥diam(K)/4（投影到直径方向得到长度为 diameter 的实区间；投影不增 transfinite diameter），得到

cap K_m≥m/(8log m)−1/4。

另一方面，若 |v|≥2m，则

|(v−1)^m/v^{m−1}|≥|v|(1−1/|v|)^m≥m>6，

因此 K_m⊂{|v|<2m}，cap K_m≤2m。综上

log cap K_m=log m+O(log log m)。

取真正的 m_N=2D∏_{√Z<ℓ≤Z}ℓ，有 log m_N=N/3+o(N)。故自然 inverse compact 的容量几何项为

s² log cap K_{m_N}=N³/12+o(N³)。

必须严格限定这句话的范围：这是该具体 inherited compact 的容量费用；moving contour 的 norm、误差一致性还需支付。它既不是实际 determinant 的正下界，也不能排除经过新的 monodromy 论证选择其他 cuts 或利用强抵消。

### 精确 coefficient 身份与固定尺寸的 determinant 多项式

对 k≥1、n≥k，直接二项展开给

[u^n] f_m(u)^k
 =Σ_{j=0}^{n−k}(−3)^j binom(k+j−1,j)
   binom(m(k+j)+n−k−j−1,n−k−j)。

这是 m 的 degree n−k 多项式，最高项为 k^{n−k}m^{n−k}/(n−k)!。

更一般，固定 H(x)=h_r x^r+…，h_r≠0。在 s≥r+1 时，det([u^{i+j}]H(f_m(u))) 是 m 的恰 degree

D_s=s(s−1−r)

多项式；其最高 coefficient 为

h_r^s r^{D_s} (−1)^{s(s−1)/2}
 ·∏_{j=0}^{s−1} j!/(s+j−1−r)!。

证明是抽取每个 matrix entry 的最高 m 次项，再用 falling-factorial Vandermonde 计算 det(1/(i+j−r)!)；负 factorial 的倒数定义为0。对当前 H_N，r=3,h_3=1，故 degree=s(s−4)。

这固定尺寸的精确事实说明分歧坐标确实能在 Hankel 中制造大量大系数；但不能把“固定 s，m→∞”的渐近式直接用于 s~N、m~exp(N/3) 的对角极限。所需 remainder 的一致界尚未证明。

## 5. 结论与没有声称的事

已有 x-Hankel 的 arithmetic 非零性完全保留。此稿提供了合法固定 cut 的 arch 接口、真正负的 q-Hankel 界，以及两个整数坐标的明确几何费用。原关系只在一份嵌入上给 target log cancellation，不能用它代替另一嵌入的解析控制。

最有具体后续价值的新对象是 Δ_N^q：其非零性、全部分母和负 arch 界已经同时明确，剩余差距缩到 N log N 与 N^{3/2}。不过不含 period 的 bound 本身不可能单独给原关系矛盾；需要一个确实用到 target connection 的机制。本文没有把“support 仍有 branchpoints”升级成全局 Stahl capacity 下界。

## 文献核对

本文所用 contour/Hankel 上界在文内直接证明；相关 primary 文献是 Ch. Pommerenke 的 “Hankel determinants and meromorphic functions”, Mathematika：
https://www.cambridge.org/core/journals/mathematika/article/abs/hankel-determinants-and-meromorphic-functions/BB8CE531D361958137AADBD4F6130B78

相关 Pólya–Goluzin determinant 公式亦见 Len Bos 的原作者讲稿：
https://www.dipmatematica.unito.it/html/allegati/mwannum/bosp.pdf

原 modular/Lambert 与 Fricke 数据来自同日冻结工作包的精确身份；这里不修改其归一化。
