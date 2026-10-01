# 本原三角形 relative extension 的精确偶块：同对象分解与弦 forcing

2026-09-30。独立续稿，已通过独立审读，见 [PRIMITIVE_RELATIVE_EVEN_REVIEW_ZH.md](PRIMITIVE_RELATIVE_EVEN_REVIEW_ZH.md)。以下各式取固定 M≠4，R=2r≥2，d=2r+1，原实圆分域 K；沿用同一本原 Hermite 权重和最终固定偶齐次次数 s。本文没有完成实际坏模块对所有 M 的目标因子包含分类。

## 0. 实质结论与保留边界

1. 原圈矩阵按 X↦−X 精确分成物理偶块及冗余奇块。两块 determinant 都有全 n 的 Dixon–Anderson 闭式；奇块只乘一个 shift 比率在 Q(n) 的标量。
2. **原完整坏谱群与偶模型坏谱群一一对应**：其 moment 序列相差同一个非零超几何奇 determinant，真实率 λ 不变。原 K 的全部固定阶精确滤波的可分离性也不变。因此反射降 rank 本身不会创造之前不存在的合法谱分离。
3. 同一个三角形 moment 行满足显式非齐次传递 V_(n+1)=V_n A_+(n)+C_n。C_n 的 n 依赖完全落在同一弦相位 H(v)^n；振幅在 K(n,v)，没有额外正弦扩域。这把 relative extension 从抽象 holonomic 包装压到有限维圈连接加一维有理弦积分。
4. 偶 determinant 的固定平方根常数未必在原 K；只能把其有理 τ_+ 比率用于原域滤波。M=3 就提供反例。整数端点的接触项也不能随降 rank 丢掉。

上述是同对象结构定理，不把零 residue 当成没有同构子商，也不把 period 系数存活当成最终误差非零。有限处分母仍用原完整代数余项，不能拿独立弦分块的分母替代。

## 1. 反射矩阵的精确拆分

写 f(X)=f̂(X²)，f̂ 首一 degree r，正根平方为

0=b₀<b₁<⋯<b_r<b_(r+1)=4。

令 B=∏b_j=|f̂(0)|>0，C=∏(4−b_j)=f̂(4)>0，Δ̂=∏_(i<j)(b_j−b_i)²>0，空积取1。全部在 Q。

记 Ŵ(u)=(4−u)f̂(u)²。定义

E_n(i,k)=∫_(b_i)^(b_(i+1)) u^(k−1/2)(4−u)^(n−1/2)f̂(u)^(2n)du，0≤i,k≤r；

O_n(i,k)=∫_(b_i)^(b_(i+1)) u^k(4−u)^(n−1/2)f̂(u)^(2n)du，1≤i≤r，0≤k<r。

原 X 圈矩阵的中央行不变；其它镜像行取和、差，再把偶列、奇列各排在一起。偶中央行由 u=X² 得 E_n(0,·)；一对外行的和为 E_n(i,·)，差为 O_n(i,·)。行变换绝对 determinant 为2^r。按保持正 determinant 的定向，

D_n=2^(−r)D_n^+D_n^−，D_n^+=det E_n>0，D_n^−=det O_n>0。 (1.1)

圈右端 ℓ 同样变为 (ℓ^+,0)，其中 ℓ_i^+=∫_(b_i)^(b_(i+1))du/√(u(4−u))，总和 π。因此 S_n(X)=Ŝ_n(X²)，且其 r+1 个系数精确解 E_n s_n^+=ℓ^+。这不是渐近近似。

圈 exact 算子 T_n(Q)=AfQ'+[(n+1/2)A'f+(2n+1)Af']Q，A=4−X²，交换奇偶性。因此已审圈传递 A(n) 按偶、奇列精确 block diagonal；物理块 A_+(n) 的大小为 r+1，并满足 E_(n+1)=E_n A_+(n)，s_(n+1)^+=A_+(n)^(−1)s_n^+。

## 2. 两个 determinant 的全 n 闭式

使用已自足证明的 Dixon–Anderson 公式。偶块节点为0,b₁,…,b_r,4，参数依次为1/2、r个2n+1、n+1/2。配对得到

D_n^+=π√(BCΔ̂) τ_n^+，

τ_n^+=((2n)!)^(r+1) B^(2n)C^(3n)Δ̂^(2n) / [n!(dn+r)!]。 (2.1)

具体地，0与4给4^n，0与内部点给B^(2n+1/2)，4与内部点给C^(3n+1/2)，内部点对给Δ̂^(2n+1/2)。Γ(1/2)Γ(n+1/2)中的4^(−n)恰消4^n。

奇块节点为 b₁,…,b_r,4，参数为r个2n+1、n+1/2。其总和dn+r+1/2。故

D_n^−=√(CΔ̂) τ_n^−，

τ_n^−=((2n)!)^(r+1)4^(2rn+r)(dn+r)! C^(3n)Δ̂^(2n) / [n!(2dn+2r)!]。 (2.2)

这些式子对所有整数 n≥0 成立。由 disc(f)=4^r B Δ̂²、f(2)=C，可逐因子核对 (1.1) 正好恢复旧完整 D_n 公式。

尤其

r_+(n)=τ_(n+1)^+/τ_n^+
=B²C³Δ̂²[(2n+1)(2n+2)]^(r+1) / [(n+1)∏_(j=1)^d(dn+r+j)] ∈ Q(n)。 (2.3)

τ_- 的比率也在 Q(n)，或由旧 r(n)/r_+(n) 直接得出。

注意 √(BCΔ̂) 未必属于 K。例如 M=3，f=X²−1，r=1，B=1，C=3，K=Q，故该常数是√3。旧完整 determinant 的原 K 平方根结论不因此失效；它在乘回奇块后成立。实际固定 shift 只用 τ_+、τ_- 的有理比率，故无需扩域，更不能把新平方根的共轭当成原 K 嵌入。

## 3. 物理偶 target 与反射不改变可分离性

中央圈峰为 M₀=W(0)=4B²。其余 r 个正半轴峰记 M₁,…,M_r；镜像峰重复。令

P_+=M₀∏_(j=1)^rM_j=4^(r+1)B²C³Δ̂²/d^d，
P_−=∏_(j=1)^rM_j，P=P_+P_−。 (3.1)

这些等式也由 (2.3) 及奇块 shift 比率在无穷远的极限得到。正偶 determinant 有中央 u=0 边界平方根峰，其余 r 个非退化内部峰；不能把中央边界当作相位零点。

归一 moments 为

u_n^+=r! τ_n^+/P_+^n
=∏_(a∈a_+)(a)_n/∏_(b∈b_+)(b)_n，

a_+=(1/2 重复 r+1 次，1 重复 r−1 次)，
b_+=((r+1+j)/d)_(0≤j≤2r,j≠r)。 (3.2)

两列表长度R=2r，所有交叉差 a−b 非整数。依已读 Beukers–Heckman 不可约准则，偶 target density 的最小算子是绝对不可约的 rank R 超几何算子

H_+=∏_(a∈a_+)(ϑ+1−a)−(t/P_+)∏_(b∈b_+)(ϑ+2−b)，ϑ=t∂_t。 (3.3)

它在正端点的指数为(r−1)/2。r 奇时为整数，任意其它微分 annihilator 的 Mellin 转换可能有接触项；不能机械照搬旧完整模型的非整数端点等价。正面滤波认证可直接保留全部 distribution 边界；负面完备判定可退回旧完整模型。

现固定同一个原始 triangle 线性组合 J_n，并定义 N_n=D_nJ_n、N_n^+=D_n^+J_n。由 (1.1)，

N_n=2^(−r)D_n^−N_n^+。 (3.4)

这是全部 n 的精确等式，固定 s 延伸也成立。偶 Cramer 块仍有单一正端点 E_+，其密度在(0,E_+)解析；奇 determinant 有单一正端点 P_- 的正密度。因此右侧的 measure 是 multiplicative convolution，群端点为 E=P_- E_+，并保持 λ=E/P=E_+/P_+。

为什么该对应可逐完整指数群而非仅对总和使用：两侧 measure 相等，由紧支撑 moment 唯一性。有限个不同正端点的解析群分解具有唯一性；在最大两个端点之间只剩最大群，若总密度为零，最大群的解析性迫使其全区间为零，再递降。因此同端点内部已合并后的群恰按 E=P_-E_+ 对应。奇 determinant 非零，所以群的精确消失也等价。

对任意 L=Σp_j(n)S^j∈K(n)⟨S⟩，置

G_−(L)=Σp_j(n)[τ_(n+j)^−/τ_n^−]S^j。

该映射是可逆的 Ore gauge 自同构，且

L(τ_- u)=τ_-G_−(L)u。 (3.5)

所以完整坏群存在原 K 固定阶 annihilator 保留 τ，当且仅当偶坏群存在原 K 固定阶 annihilator 保留 τ_+。最终误差是否非零也完全对应。这是本对象的全 M 等价，不依赖最小方程算法。

结论：反射把目标 rank 从2R降到R，降低实际计算成本，但**不会凭空改变可分离性的答案**。若偶计算只给非最小算子或漏端点接触项，不能声称推翻完整模型的判据。

## 4. 同一 triangle 的显式非齐次圈连接

固定原本原角 θ=2πa/M∈(0,π)，gcd(a,M)=1，因而 f(2cosθ)=0；c=cosθ∈K，σ=sinθ>0，b=1−c。弦用

x(v)=1−bv，y(v)=σv，q(v)=x²+y²=1−2bv(1−v)，0≤v≤1。

沿弦 X(v)=2x(v)/√q(v)，W(X)=(4−X²)f(X)²，

H(v)=q(v)^dW(X(v))∈K[v]。 (4.1)

令 m=dn+s/2，

F_m(z)=½∫₀^z t^m/(1−t)dt=−½log(1−z)−½Σ_(j=1)^m z^j/j。

定义物理偶 triangle 行

V_n(k)=σ^(−1)∫₀^θ W(2cosφ)^n(2cosφ)^(2k)F_m(R_θ(φ)²)dφ，0≤k≤r。 (4.2)

它同原径向积分完全相同。对 S_n 的实际系数列，V_n s_n^+=J_n，未改变原 period 系数和齐次次数。

在圈降度中写

WX^(2k)=Σ_(l=0)^r A^+_(lk)(n)X^(2l)+T_n(Q_k)，Q_k∈Q(n)[X] 为奇多项式。 (4.3)

那么

V_(n+1)=V_n A_+(n)+C_n， (4.4)

其中 C_n(k)=∫₀¹H(v)^n c_k(n,v)dv，且显式

c_k(n,v)=q^((s−1)/2) v f(X)Q_k(X) q'(v)/(1−q)
−½Σ_(j=1)^d q^(s/2+j−1)W(X)X^(2k)/(m+j)。 (4.5)

所有 X、q 在本式均按 v 代入。由于 f 偶、Q_k 奇、s 偶，半整数幂成对消去，故 c_k(n,v)∈K(n,v)。没有额外 σ 或平方根扩域。

证明：F_(m+d)−F_m=−½Σ_(j=1)^d z^(m+j)/(m+j)。另一方面

d/dφ[√A f Q_k W^n]=−T_n(Q_k)W^n。

角分部积分给 ∫T_n(Q_k)W^nF_m dφ=∫√A fQ_kW^n (dF_m/dφ)dφ。两端边界为零：φ=0 有√A零，φ=θ有f零；对数发散只为 log 距离，仍被这些零消掉。再用 dφ/dv=σ/q、dF_m/dφ=q^m(dq/dφ)/[2(1−q)]、√A=2σv/√q，便得第一项。F 的有限差给第二项。由此符号、1/2 和归一化均确定。

对 n≥1 一切端点绝对可积；n=0 也可由直接端点估计成立。分母 q 在[0,1]正，1−q只在两端为零，已被相应因子抵消或由 H^n 保证可积。

## 5. relative extension 与目标系数的实际位置

由 s_(n+1)^+=A_+^(−1)s_n^+，(4.4) 给

J_(n+1)−J_n=C_n A_+(n)^(−1)s_n^+。 (5.1)

右侧是明确的弦 moment 行与原圈 dual 解的 pairing。这说明原 period 常项位于非齐次系统的 homogeneous-circle 部分；S−1 消去该常项。不能只找到右侧小或可消就忘记积分回去时的 period 系数。

局部弦 moment 可通过一维有理 twisted exact 算子

∇_n R=R'+n(H'/H)R

降度，从而把 (4.4) 写成原 K(n) 的有限 block triangular 系统。这里这是显式构造入口，不把任意过大的系统因子当成具体坏块最小模块。系数 poles q(v)=0 的复点也必须保留；不能只看真实 lobe 临界值。

圆周 pole 的偶 Cramer residue 继续逐行判别。若一段角 arc 经 u=X² 单次遍历第 k 个偶区间，则 dφ=du/[2√(u(4−u))]，缺省行 i 的 residue 为 −δ_(ik)D_+/(4σ)。跨中央 lobe 的两个半段给两倍。每个 λ≥1 实块仍 off-diagonal，完整 residue 为零；但这只定位在 residue kernel，尚不排除 kernel 内另有同构 target constituent。

对整个原角 θ，moment 条件及 P_n 的端点零给 ∫₀^θQ_n(2cosφ)dφ=θ，所以未归一 scalar triangle 的 circle residue 是 −θ/2，normalized J 的 residue 是 −θ/(2σ)，乘 D_+ 后同样乘 D_+。对于多个角的有理关系方向，这一 residue 必须保留其真实线性组合，可能相消；不能把单角非零升级成所有方向非零。

## 6. 对完整算术与下一步的严格约束

(4.4) 不是一个新猜测的辅助数，而是原族的恒等式；(3.5) 是固定阶的原 K(n) gauge。故认证滤波最终归一成 Σc_j(n)J_(n+j)、Σc_j=1 后，才继承原 2T L_(2m)² 或精细大素数格，固定 shift 只多 O(log n) 高度。

不得单独把 C_n 的每项弦积分作为原 algebraic remainder 清分母；q 的复 poles、圆 exact reduction、不同弦边界项间可能有必要抵消。指定嵌入的原关系不能共轭；其它嵌入仍保留 period 主项。

本稿把待判结构缩为：实际弦 forcing 与偶圈 dual 的 extension，是否在对应坏 cyclic 子模块中生成 rank R 的明确 target。反射 gauge 已证明不改变答案；尚未证明所有 M 的 off-diagonal 子模块都包含或都避开 target。下一项实际推进应计算或结构性控制这个明确 extension 类，而非再以 rank 降低本身宣称净收益。

## 来源与依赖

Dixon–Anderson 的自足公式与 Rains 原文定位、Beukers–Heckman 非整差不可约准则已在冻结的 PRIMITIVE_DIXON_ANDERSON_ZH.md 和 PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md 完整列出。本文的 reflection、原域平方根反例、精确 forcing 和原 K gauge 对应直接逐式推导，不把经典 contiguity 的一般存在性说成新发现。
