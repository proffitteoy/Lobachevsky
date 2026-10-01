# 非圆 CT 轮廓：cross-minor 与精确平衡 Laurent 畸变代价

2026-10-01。独立新稿，已独立审定通过，见 BROWN_CT_NONCIRCULAR_DISTORTION_REVIEW_ZH.md。以前一稿 BROWN_CT_BALANCED_MINOR_CAPACITY_ZH.md 的 C_D 与 C(L,κ) 为输入。本稿限固定光滑（例如实解析）Jordan 曲线 γ⊂C×，正向围0，Ω为其有界内域；D沿偶数趋∞，J/D→κ≥1/4且2J≥D/2。没有假设原 B_D 满rank。

## 0. 结果

记 c_γ=cap(γ) 为通常平面 logarithmic capacity，r_γ=crad(Ω,0) 为内部 conformal radius。完整 CT 联合像的同一 module 满足

liminf 2log t_(M_D)(K_CT(γ))/(DN)
 ≥ 2C(L,κ) − (1/4)log(c_γ/r_γ).                    (NC)

这是带明确畸变项的非圆下界。若试图仅靠选固定非圆轮廓使此 CT module 的领先容量非正，必要条件为

c_γ/r_γ ≥ exp(8C(L,κ)).                              (Necessary)

这只是必要条件，不证明满足它就改善原联合域容量；也不证明圆轮廓全局最优。r_γ与c_γ均为所选 t 平面轮廓的量，不能与原几何三角形容量混淆。

## 1. 任意绕0轮廓的精确 cross-Andréief

D偶时 h=D/2，取前稿中的 N 个 dual Laurent 函数

g_(k,j)(t,z)=t^(h−k)z^−(J+j),   0≤k,j≤D.

全体 f 的 pullback 仍记 F_α(t,z)。正向γ与单位z圆上的归一化复测度为

dω=dt/(2πit) dz/(2πiz),

总变差 m_γ=∫_γ|dt|/(2π|t|)。由于每个 integrand 是 Laurent polynomial，

∫ F_α g_β dω = C_(αβ),

恰为前稿选取的同一整数系数矩阵，det C=C_D>0，完全不依赖γ。

cross-Andréief 和总变差给

**t_f(K_CT(γ))·t_g(γ×S¹) ≥ N! C_D / m_γ^N.**          (Cross)

这里 t_g 是 dual Laurent module 的 Vandermonde 最大值。f仍含完整 V^J；没有删除 CT fibers，也没有用原双线性 B 的未知 determinant 代替 C_D。

## 2. 一变量平衡 Laurent 能量

令 u_k(t)=t^(D/2−k)，k=0,...,D。其 (D+1) 点 Vandermonde 绝对值为

|det u_k(t_i)|=∏_(i<j)|t_i−t_j| / ∏_i |t_i|^(D/2).

所以它的 log 正好是 pair kernel

K_bal(s,t)=log|s−t|−(1/2)log|s|−(1/2)log|t|

的两两和。若 T_D(γ) 为该一变量最大值，则

lim (2/D²)log T_D(γ)=sup_(μ probability on γ) E_bal(μ),

E_bal(μ)=∬log|s−t|dμ(s)dμ(t)−∫log|t|dμ(t).           (Energy)

这里不需借多变量 capacity 定理：下界由任意有限能量μ的独立抽样期望得到，上界由最大点的经验测度、截断对数核和紧性得到。γ距0正，外场连续；光滑γ上存在有限能量测度。

## 3. 能量的精确计算

取 ω₀ 为Ω中从0出发的 harmonic measure，ω∞为外部从∞出发的 harmonic measure（通常平衡测度）。令 U_μ(t)=∫log|t−s|dμ(s)。在γ上有

U_(ω₀)(t)=log|t|,   U_(ω∞)(t)=log c_γ.               (Pot)

第一式可对外部t用内部harmonic平均值性质证明，再连续延到光滑边界；第二式是平衡测度性质。若ψ:unit disk→Ω，ψ(0)=0，则 Jensen给

∫log|t|dω₀(t)=log|ψ′(0)|=log r_γ;
∫log|t|dω∞(t)=U_(ω∞)(0)=log c_γ.

置 μ_*=(ω₀+ω∞)/2，有

U_(μ_*)(t)−(1/2)log|t|=(1/2)log c_γ  （t∈γ）。

因此它是 (Energy) 的最大测度：对任意其它概率μ，ν=μ−μ_*总质量0，展开能量后线性项为0，剩下 ∬log|s−t|dν(s)dν(t)≤0。该标准符号也可由 ν 的对数势 Dirichlet 能量积分直接得出；无限负能量的μ不会改善最大值。

直接计算（交叉能量为log c_γ）得

**sup E_bal = E_bal(μ_*)=(1/4)log(c_γ/r_γ).**          (Distortion)

特别 c_γ≥r_γ；圆心0的圆两者相等。上述模型给的是平衡 Laurent module 的能量，不是原 f module 的能量。

## 4. 二变量 dual module 没有隐藏 D³ 因子

dual基是 u_k(t) 与 v_j(z)=z^−(J+j) 的张量积。对各一变量选 Fekete 点。设对应最大 Vandermonde 为 T_D(γ) 与 Z_D=(D+1)^((D+1)/2)。后者来自单位圆根的标准 Vandermonde；z^−J的模为1。

张量积点给下界

t_g≥[T_D(γ)Z_D]^(D+1).

反向，以两组 Fekete 点构造各自的 cardinal 基。替换一个节点的 determinant 比值说明每个 cardinal 函数在各自compact上绝对值≤1。它们的张量积在γ×S¹也≤1；Hadamard因此给

t_g≤N^(N/2)[T_D(γ)Z_D]^(D+1).

两个额外 log 因子都是 O(D²log D)=o(DN)。所以

**lim 2log t_g/(DN)=(1/4)log(c_γ/r_γ).**              (DualLimit)

此证明只用有限维 Fekete interpolation，不依赖未核的多变量 product capacity 公式。

## 5. 与同一原 module 的连接

将 (DualLimit)、前稿 log C_D/D³→C(L,κ)，以及固定γ下 log m_γ=O(1) 代入 (Cross)，得到 (NC)。N!项也仅O(D²logD)。因为全其它嵌入使用 K_geom,σ∪K_CT(γ)，其 Vandermonde 至少与本 CT 子域一样大。

若改用随D变化的轮廓，则 (Cross) 仍逐D成立，但 (DualLimit) 的一致性与 log m_γD=o(D) 必须另证。本稿不在这种情形直接套 (NC)。偶数D已经提供一个真实可选的增长子族；奇数D的两种h_j分块未在此稿作统一渐近断言。

## 6. 适用边界与后续真实缺口

这里没有求原主嵌入的最佳加权容量，没有求 Γ 或 determinant coefficient ideal 的实际增长，也没有证明总norm阈值不可能。结果仅把固定非圆轮廓的一个潜在收益写成必须支付的明确形变参数。

若未来能证明同一 B_D 的 det非零且有D³下界，则原CT双线性Andréief本身可给不含dual module的所有轮廓下界。当前只知较小非零minor，不能假设满rank或不存在求和消去；本文的cross-minor避免了这一缺口。

文献定位：Brown arXiv:2604.20741提供module/Vandermonde与Gram的方法背景；Levenberg–Wielonsky arXiv:2003.11607研究广义degree下的product transfinite diameter。本文没有直接套其可能不匹配的归一化，以上一变量能量及有限tensor Fekete证明给出所需常数。
