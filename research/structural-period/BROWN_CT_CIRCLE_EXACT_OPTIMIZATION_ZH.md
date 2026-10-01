# 圆轮廓的真实 CT 容量：统一 Gram 夹逼、全 κ minor 与精确凸优化

2026-10-01。独立新稿，已独立审定通过，见 BROWN_CT_CIRCLE_EXACT_OPTIMIZATION_REVIEW_ZH.md。对象仍为原 full-grid module f_(i,j)=R^iV^(J+j)，0≤i,j≤D，N=(D+1)^2；L≥2为整数，J≥0，以下有限结论取D≥1。本文不把真实容量再次换成两个坐标sup。

## 0. 可用结果

1. 同一 CT image 上的 Vandermonde 与一个显式正定 Hermitian Gram determinant 之间只有 O(N log D) 的 log误差，对所有半径ρ（包括随D改变）一致。
2. 该 determinant 是ρ²的正系数整数 Laurent polynomial，其最小值由唯一正代数驻点决定。这给圆轮廓真实容量优化的精确有限表示，而非 scalar Vsup 代理。
3. 一个新的平衡 Laurent minor 消除了前稿κ≥1/4限制：任何κ≥0都有显式严格正D³下界。
4. 领先最优化还等价于完整 Plücker coefficient Newton 上包络的零斜率值。尚未求该全参数包络或全 norm 严格阈值；本稿没有以有限数值扫描代替此缺口。

## 1. 显式 Gram 和对所有半径一致的夹逼

写 n_j=J+j，X=ρ²>0。在 unit Haar parametrization 上，pullback为

F_(i,j)(t,z)=(1+t)^(Ln_j+i)t^(-2n_j)(1+z)^(2n_j)z^(-n_j),
|t|=ρ，|z|=1.

记 Hermitian Gram 为 H_D(X)。直接分别做 t,z 的 Parseval，得到

H_((i,j),(k,l))(X)
=binom(2(n_j+n_l),n_j+n_l)
 ·Σ_(e∈Z) binom(Ln_j+i,e+2n_j)
                 binom(Ln_l+k,e+2n_l) X^e.              (H)

越界binomial取0，故和有限；这是原双线性period矩阵B之外的辅助正定矩阵，仅为估计相同函数的sup。

所有F支持于一个 Laurent rectangle，其 character数可取

S_D=[L(J+D)+D+1]·[2(J+D)+1].

其 t 指数范围为[−2(J+D),(L−2)(J+D)+D]，z 指数范围为[−(J+D),J+D]。完整Laurent rectangle的标准化characters在 torus 上构成正交基且每个点的总平方值为S_D。Bessel因而说明：原N维子空间的任何正交规范基在每点的平方和≤S_D。Hadamard和Andréief给

**N! det H_D(X) ≤ t_(M_D)(K_CT(ρ))² ≤ S_D^N det H_D(X).** (Sandwich)

这对每个ρ>0成立，常数不依赖ρ。若J=O(D)，左右log误差为O(NlogD)=o(DN)。特别

log inf_(ρ>0)t_(M_D)(K_CT(ρ))²
 = log min_(X>0)det H_D(X) + O(NlogD),                 (OptCapacity)

其中可把上下误差分别精确写为log N!与NlogS_D；不假设最优ρ保持在固定紧区间。

## 2. 正 Laurent polynomial、唯一代数最优点

令 C 为全部F对上述Laurent rectangle的整数系数矩阵。Cauchy–Binet给

P_D(X):=det H_D(X)
 =Σ_(E) c_E X^E，

c_E=Σ_(I: |I|=N, Σ_(e_t,e_z)∈I e_t=E) det(C_I)² ∈ Z_(≥0).    (CB)

以下两个系数严格正。沿用按角指标j选z最高指数n_j，并取每块t指数k−h_j的Pascal minor：

- h_j=0时，E_+=ND/2>0，块b=2n_j、a=Ln_j，minor非零；
- h_j=2n_j时，E_−=−N(2J+D/2)<0，块b=0，所有块det=1。

所以P_D(X)在X→0及∞均趋∞。设y=logX，则logP_D(e^y)的二阶导数是有限指数集合E的加权variance，严格为正。因此存在唯一全局最小点X_D>0，满足

Σ_E E c_E X_D^E=0.                                    (Critical)

清除负幂后是整数多项式方程，故X_D是正代数数。本结论没有给其固定次数，也没有把此有限精确算法当全参数渐近已经算完。未证明有限D的Vandermonde最优半径唯一或等于√X_D；这里只比较两种最优值在o(DN)尺度上的一致性。

## 3. 不需κ下界的平衡 minor

现在选择 h_j=j。仍有Σ_(j,k)(k−j)=0；对应Pascal块参数为

a=Ln_j，b=2J+j，a−b=(L−2)(J+j)+j，

对所有L≥2、J,j≥0都非负。故

C_D^alt=∏_(j,k=0)^D
 [(L(J+j)+k)! k! / ((2J+j+k)! ((L−2)(J+j)+j+k)!)]

是正整数，且(CB)中 c_0≥(C_D^alt)²。于是所有半径下

t_CT²≥N!(C_D^alt)²，   min_X P_D(X)≥(C_D^alt)².          (Allκ)

若固定L、J/D→κ≥0，令F(u)=u logu、F(0)=0，则

log C_D^alt/D³ → C_alt(L,κ)
=∫₀¹∫₀¹ [F(L(κ+y)+x)+F(x)
 −F(2κ+y+x)−F((L−2)κ+(L−1)y+x)] dxdy.                (Calt)

该积分严格正：令b=2κ+y、c=(L−2)κ+(L−1)y，a=b+c，则被积函数为∫₀ᵇ log(1+c/(x+u))du，y>0时b,c>0。因此

liminf_(D→∞) inf_(ρ>0) 2log t_CT/(DN) ≥2C_alt(L,κ)>0.

新的h_j=j dual基不再是非圆稿的简单张量积，所以不能把C_alt直接换进非圆稿的¼log(cap/crad)公式。

## 4. 无消去的 Newton 上包络：准确指出仍须计算的对象

令I遍历非零满阶系数minor，a_I=2log|det C_I|、E_I为其t指数和。有限函数

F_D(y)=max_I(a_I+E_I y)

满足

F_D(y)≤log P_D(e^y)≤F_D(y)+log binom(S_D,N).

当J=O(D)时，最后误差O(D²)，对y一致。因此

log min_X P_D(X)=min_y F_D(y)+O(D²).                   (Hull)

线性规划对偶又给

min_y F_D(y)
=max {Σ_I w_I a_I : w_I≥0, Σ_Iw_I=1, Σ_Iw_I E_I=0}.    (Balance)

因E有正负，有限维强对偶适用；最优解可取至多两个指数端点，或者一个E=0的minor。它是完整系数minor的零斜率上包络，不是随意挑一个minor就得到等号。整数系数C_I的求和消去已在每个det内真实保留，不能把det换成最大entry乘积。

因此圆轮廓容量的真正剩余渐近问题已转成同一显式整数系数矩阵的Plücker大小分布。平衡minor给全参数下界，但当前尚未证明它达到完整包络。

## 5. 与全 norm 的边界

以上仅解决CT支路的一个精确analytic优化表示和其正下界；其它嵌入的几何联合域会进一步增大容量。指定主嵌入在Ξ_q=0假设下没有CT支路，仍需单独计算。矩阵A/B的真实分母、最大column格Γ或更强的det polynomial coefficient content完全没有从H_D的整数系数性自动得出。

因此不能从P_D>0、X_D代数或(Allκ)推出原period有理关系不存在；真正验收仍是同对象全部嵌入与有限处净量为负。


## 6. 保留径向相关性的显式 D³ 上界：block Toeplitz

下面不以各entry的sup作Hadamard，而先保留每个角指标j的完整(D+1)维径向Gram。在ρ=1时，第j个对角block为

binom(4n_j,2n_j) · Gram_(R^i)(|1+t|^(2Ln_j)dθ/(2π)).

从R^i=(1+t)^i换到t^i是首一整三角变基，det为1。故令a=Ln_j，其block determinant精确为

binom(4n_j,2n_j)^(D+1)
 ·∏_(k=0)^D [k!(2a+k)!/(a+k)!²].                       (Block)

第二因子是Toeplitz determinant det[binom(2a,a+i−k)]。它可不引入新的Selberg假设：对Pascal矩阵binom(2a+i,a+k)作逐阶有限差分，得到该Toeplitz矩阵的转置；其det由前稿同一falling-factorial计算给出。

正定Hermitian矩阵的Fischer不等式给det H_D(1)≤各对角block determinant之积。因此令

U(L,κ)=4(κ+1/2)log2
 +∫₀¹∫₀¹ [F(2L(κ+y)+x)+F(x)−2F(L(κ+y)+x)]dxdy,

则

limsup log min_(X>0)P_D(X)/(DN)
 ≤limsup log P_D(1)/(DN)≤U(L,κ).                        (Upper)

连同(Allκ)，得到完全全参数、同一实际CT module的D³夹逼

2C_alt(L,κ) ≤liminf 2log inf_ρ t_CT/(DN)
 ≤limsup 2log inf_ρ t_CT/(DN)≤U(L,κ).

其中inf应按每个D在全部ρ>0上取，左侧与右侧均用(Sandwich)统一转换。这个上界保留每个j径向所有column的Gram消元，而不是Rsup×Vsup的矩形代替；但跨j的Schur complement仍可能在D³尺度下降，故不得把(Upper)写成等式。完整Newton包络或这些跨block条件Gram的渐近仍是未闭合的analytic任务。
