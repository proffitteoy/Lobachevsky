# 真实自伴 Jacobi 族：饱和 eigenlattice、共振反射与 plus 联合因子

2026-10-04。新族，不修改旧 Chebyshev 辅助数或其预算。本稿只处理 α=1/6、p=6n+1、N=2k、n=2N−r、0≤r<k 的高 prime 带；p>18k+6。所有局部基与 factor 都针对新实际 correction 格，绝不移植旧格的 Smith 结论。

## 1. PDE 和真实 measure

置 v=X−Y、t=XY、z=v/(1−t)，定义

Lα=(1−t−v²)∂vv−2vt∂vt+t(1−t)∂tt−(α+2)v∂v+[α−(α+2)t]∂t。

对任意整数 M≥0 及 0≤j≤floor(M/2)，令 m=M−2j，

P_(M,j)=(1−t)^(2j) Legendre_(2j)(z) P_m^(4j+1,α−1)(2t−1)。

精确有 (Lα+M(M+α+1))P_(M,j)=0。证明：Duffy 分离后的角方程是 Legendre 方程，径向是参数 (4j+1,α−1) 的 Jacobi 方程；也可用下面完全等价的 XY identity 逐项核验：

(X+Y)Lα=D_X+D_Y，
D_X=X(1−X²)∂XX+[α−(α+2)X²]∂X。

保普通 (v,t) 次数部分是 −E(E+α+1)。在特征零中，所有低次数的 eigenvalue 不等于 λ_M=M(M+α+1)，所以任意 even-v 最高齐次项唯一延拓，eigenspace 维数 floor(M/2)+1；上述 P 是一组有理基。

真实 dxdy=(1/36)t^(α−1)dXdY，且 dXdY=dt dv/(X+Y)。因此

(X+Y)dxdy=(1/36)t^(α−1)(1−t)dt dz。

正交范数恰为

∫_[0,1]² (X+Y)P_(M,j)² dxdy
= 1/[18(4j+1)] · Γ(m+4j+2)Γ(m+α)
 /[(2M+α+1)m! Γ(m+4j+α+1)]。

这个量在 M,j 上只有多项式增长/衰减。不能直接除 X+Y 获得真实 dxdy 的一致权比较。这里有无需外部渐近定理的具体核界：任意 degree≤M 的 Q(t)，由 shifted Legendre 核 sup Q²≤(M+1)²∫Q²，取 δ=1/[2(M+1)²]、舍去 [1−δ,1]，得

sup Q²≤4(M+1)^4∫(1−t)Q²dt≤4(M+1)^4∫t^(α−1)(1−t)Q²dt。

再用 z∈[−1,1] 的 Legendre 核 (M+1)²/2。P 在 t,z 各自 degree≤M，因此

sup_[0,1]² P²≤72(M+1)^6∫(X+Y)P²dxdy。

这足以合法回到任意有界真实 rho dxdy，且没有在 t=0 或 X+Y=0 作失效的逐点权比较。

## 2. 真正 Mellin 自伴性

对有限 Laurent 多项式设 T_n(Y^b)=1/(b−n)，只在所有所需分母非零时使用。令 a=Y(1−Y²)、bα=α−(α+2)Y²。相对于 T_n 的 Green 边界项来自 bα(1)−a′(1)=−2−(−2)=0，故没有旧族的 f(1)g(1) 缺陷。

更直接地，对单项式 f=Y^u、g=Y^v，

T_n((Dαf)g−fDαg)
=(u−v)(α+n)[1/(u+v−n−1)−1/(u+v−n+1)]。

故 α≡−n (mod p) 时 Dα 以及 Dα+λY 在合法 T_n 配对上精确自伴。该恒等式也明确了特征零缺陷是 α+n=p/6，不能把 mod-p 自伴擅自提升为全 p-adic 自伴。

## 3. raw 分离 Jacobi 基是全局 p-unit；旧自由 G0 坐标仍非 unit

令 R_p=Z_(p)。P_(M,j) 的系数分母仅来自 2、6 和不超过 M 的阶乘，因此在目标带内全属 R_p。

在 Y=0 有

P_(M,j)(X,0)=(-1)^m (α)_m/m! · Legendre_(2j)(X)。

当 M=N 或 N−2 时，m≤M<n<p，所以每个 (α)_m/m! 都是 p-unit；Legendre 首系数

l_j=2^(−2j) binom(4j,2j)

也为 p-unit（4j≤2N<p）。取 Y=0 后 X^(0),X²,... 的系数，得到 p-unit 三角 minor。因此

E_M∩R_p[X,Y]=⊕_j R_p P_(M,j)。

这是 raw 分离 Jacobi 基给出的完整饱和 eigenlattice 等式，不仅是逐列 p-primitive；不能将其表述为旧自由 G0 canonical 坐标是 unit。证明只用 Y=0 的 unit minor：任意整系数 eigenvector 的 raw 分离基坐标由这一 minor 的逆恢复为 R_p 数。

全局整化也不需引入阶乘大小的费用。因为 α∈Z_ℓ 对每个 ℓ≥5 成立，广义 binomial 的 ℓ-adic 整性说明 Jacobi 只含 2、3 分母。直接由二项展开，v2 分母≤2m+2j≤2M，v3 分母≤m+v3(m!)≤2M，故 6^(2M)P_(M,j) 全整。每列整化量的 log=O(M)，不是 O(MlogM)；但这一二次总费用仍须计入新族的完整预算。

相反，X^M 顶 strip 的变换行列式含 radial top 系数

binom(2M+α,M−2j)。

M=N 时模 p 等于 binom(r,N−2j)。因此 r+1 首次 strip resonance 不表示 eigenlattice 丢失基，而表示“自由 G0”不是合法单位坐标。

## 4. 共振的精确 Jacobi 反射

设 D=N−r−1，m=N−2j。若 m≥r+1，令 m′=m−r−1=D−2j≥0，则

P_(N,j) ≡ c_j P_(D,j) (mod p)，
c_j=binom(n,m)/binom(n,m′) ∈ F_p^×。                 (1)

其中右边仍用同一个 α mod p；D 可以为奇数，径向 m′ 不必为偶。

证明用 t=0 的终止超几何展开

P_m^(a,α−1)(2t−1)
=(-1)^m (α)_m/m! · Σ_l (-m)_l(m+a+α)_l/[(α)_l l!] t^l。

a=4j+1，α=−n 时第二上参数恰为 −m′；换 m 与 m′ 后两上参数互换。所有分母均 unit，且两个常数项分别是 binom(n,m)、binom(n,m′)，得到 (1)。这证明全部高于 m′ 的径向系数消失，远强于仅观察首系数。

低列恰为 0≤j≤floor(D/2)，其数

L_+=floor((N−r−1)/2)+1=k−floor(r/2)。              (2)

其模 p 张成整个 degree-D even-v eigenspace；其余 floor(r/2)+1 列保留 degree N。原基的模 p 独立性由 §3 的 unit minor 保证。

对 minus 基底 M=N−2，不能复制 (1) 的 r：正确 resonance 参数是 r−4。仅当 r≥4 且 m=M−2j≥r−3 时，降阶为 D_−=N−r+1。乘回 X²−Y² 后每变量次数只降至 N−r+3，而非 N−r−1。下面的 plus 零strip因子不能因此无条件套到 minus。

## 5. 实际 correction 格也 p-saturated

在模 1+XY 的整数商环中，取真实原边界代表 B(P)，plus 为 b0+Σb_j(X^(2j)+Y^(2j))。取余与除首一 1+XY 都在 R_p 中进行。令 g=B(P)−P。

设 Aλ=D_X+D_Y+λ(X+Y)，λ=N(N+α+1)。因 AλP=0，Aλg=AλB。写 F(X)=Σ_(j≥1)b_jX^(2j)，则

[∂Y Aλg](X,0)=λF(X)+λb0+2(1+α)b1。             (3)

目标带内 λ≡N(r−N+1)≠0。若 g 整，(3) 先恢复所有 b_j (j≥1)，再恢复 b0 为 R_p 数，继而 P=B−g 整。结合 §3，全部 plus correction 组成其有理 span 的完整饱和 R_p 基；同时 (3) 证明 correction 映射注入。

minus 必须先用真实边界：B(A1P)=A1H，A1=X²−Y²，
H=Σc_j H_j，H_j=(X^(2j+2)−Y^(2j+2))/(X²−Y²)。

首一 A1 的整除保持整性。置 ψ=g/A1=H−P、h(X)=H(X,0)=Σc_jX^(2j)、λ=(N−2)(N−1+α)。精确有

[∂Y Aλψ](X,0)=λh(X)+2(1+α)(h(X)−h(0))/X²。       (4)

右侧按降幂三角，所有对角为 unit λ。故从整数 ψ 恢复整数 H 与 P，minus 同样饱和、注入。k=1 的 M=0 minus correction 是零，须单独删除。p>2 时交换 X/Y 的 ± 投影用 1/2，为单位操作，所以两个 sector 的直和也是完整饱和。

## 6. 新族 plus 的实际联合共同因子

这里不仅是 degree/drop 或 raw residue 的必要条件。取所有 §4 低 plus 列，实际 g_j=B(P_j)−P_j=(1+XY)q_j。由 (1) 及真实边界取余整性，模 p 的 g_j 每变量次数≤D=N−r−1；首一除法给 q_j 每变量次数≤N−r−2。因此

[X^(N−1−a)]q_j ≡0，0≤a≤r。                     (5)

(5) 是实际 quotient 的零strip，而不是不合法把原 G0 当单位初值。

原 moment 在该 p 带的唯一 p-pole 每个变量出现在指数 n。对 D，其相关核为 (1+t)(w_++w_-t)q_iq_j；X^n strip 是

Σ_(d=0)^2 w_d Y^d Σ_(a+b=r+d−2) q_(i,a)q_(j,b)。

当 i,j 都是本低集合，每项的 a,b≤r，故整个 X^n strip 在 R_p[Y] 中被 p² 整除；Y^n 对称同理。因此双极点除 p² 和单极点除 p 后都整，得

D_LL∈R_p，D_HL∈p^(−1)R_p，D_HH∈p^(−2)R_p。

所有原边界 E_L∈R_p：对应 residue 只读取 (5) 的 strips，并且 E 本来没有双极点。尤其不能把 D_HL 宣称整；它确实可以含来自 double-pole/p 的一阶 lift。

给新族系数作任意仅含低 prime 的全局整化后，沿用原同阶 c_j 与 ell_k 清 moment。目标 p 上 v_p(ell_k)=2。写

Z=det diag(c_boundary,ell_k I)·[B0 E^T;E D]，U=det(ell_k D)。

则严格有

p^(2L_+) | U，且 p^(2L_+) | Z，
从而 p^(2L_+) | gcd(Z,C_k U)。                      (6)

U 的证明：从 ell_kD 的每条低行和低列各提出 p，所得矩阵由上面的 valuation blocks 可知整。

Z 的证明不能直接从完整低列提出 p，因为未清 p 的原边界行仍可含 E_L 的 unit。正确做法是先从 L_+ 条低内部行各除 p，再保留全部 active boundary 行与全部内部行形成 residue Q。其余非active boundary 行至多补足其本来条数。Q 的这些低列全部为零：active top 为 pE_L，高底为 p²D_HL，低底为 pD_LL。故 Q 至少有 L_+ 个零列，完整矩阵再欠秩至少 L_+，给 (6)。低行到高列的 lift K 全部保留，但不会填回零低列。

这是新族实际整数 block 的一项真联合因子，不涉及假设 H0、R 或 K 可逆，也没有把低高 leakage 丢掉。它不自动包含其他 sector 或其他 p 类的因子；重复证书只能取已证总指数最大值。本文尚未给新族全素数完整二次预算，更没有证明 N12 独立性。

## 7. 边界与解析指数接口

设 V_(M,j)=|P_m^(4j+1,α−1)(−3)|。由 Jacobi 对称公式，m=N−2j 为偶时 V=P_m^(α−1,4j+1)(3)>0。令 λ_j=l_j V，边界归一化以最高 X^(2j) 系数为1。

Legendre 的 Joukowski 展开为

2^(2j)Legendre_(2j)((X+X^(−1))/2)
=2^(−2j)Σ_(a=0)^(2j) binom(2a,a)binom(4j−2a,2j−a)X^(2j−2a)。

系数全正；其总和为4^j。除以 l_j 后的真实 symmetric boundary 绝对值≤4^j/l_j=16^j/binom(4j,2j)=O(sqrt(j+1))。minus 先乘 A1 再取真实 boundary，绝对值≤两倍上述值。归一化边界至原 B 的矩阵仍是三角，det 绝对值2^k。

V 的 Jacobi 正和相对于旧整数参数 (0,4j) 仅有固定参数平移，逐项 Gamma 比为 (M+1) 的固定幂上下界。因此全 j 的 logV 总和与旧 saddle 相差 O(klog(k+1))。log l_j=(2j)log2+O(log(j+1))，故全部两个 sector 的 Σlogλ_j 仍为 (4log2+π)k²+O(klogk)。结合 §1 固定权核比较，CJ=8log2+2π 保留。

这里仅确认新 trial 的解析接口。低 prime 的全局整化、真实 detD 全部 numerator primes、所有高 lifts 仍须完整计费；(6) 本身不足以给正预算。

## 8. 与其他 sector 的同时计费及检查范围

本 plus 证书可以与另行证明的 minus 第一 pole 层同时使用，因为实际 D 的两 sector 交叉严格为0，原 x/y boundary 的 ± 变换在 p>2 为 unit。若已有该新族 minus 精确低物理系数核维数 ν_− 的独立证明，则相同 block 中的总因子为 p^(2L_++ν_−)；不能再叠加同一 plus 的旧式 ν_+。

本稿不把“旧族 canonical 换基 unit”用于这个步骤：若新族的精确高物理系数映射定义在自由 R_p 列格上，其 kernel 自动 saturated（quotient 是自由模块中的 image，故 torsion-free），因而可延成 GL_s(R_p) 基。这可以合法建立精确低空间的第一层，完全不要求旧 G0 坐标在 p 上为 unit；具体 ν_− 仍由该新族的高物理支撑定理负责。

固定 proof check 只用 k=3,r=2,p=61、core3，约1.90秒，无 prime/rank/determinant 扫描。逐项核验四个新 plus PDE/Y0 身份、两条完整反射、实际 quotient 的前3 strips、真实 q=(1,−2) 密度下全部 low-low 与 low-high moment 的 p-adic valuation、全部 low E，以及 plus/minus 边界恢复 identity。结果见 SELFADJOINT_RESONANCE_CHECKS.json。四个 low-high entries 的 valuation 恰为−1，直接证实不能删掉 lift K；low-low 和 low E 全部 integral。

## 9. 最小 2/3 共同分母（仍须付费，未排 odd content）

可将 §3 的统一 6^(2M) 改为逐列的最小 2/3 共同分母

c_(M,j)=2^(2j−s2(j)+m+v2(m!)) · 3^(m+v3(m!))，m=M−2j。

Legendre_(2j) 的第 v^(2j−2s) 项的 2-adic valuation 是 −2j+s2(s)+s2(j−s)≥−2j+s2(j)，且 s=0,j 达等号，所以其精确共同分母是 2^(2j−s2(j))。齐次化不改变该 2-content。

径向 Jacobi 的二项展开由整数 binom(m+4j+1,·) 与 binom(m+α−1,a)（a≤m）组成。后者在 2、3 的分母 valuation 分别是 a+v2(a!)、a+v3(a!)，随 a 不降；常数项 (−1)^m(α)_m/m! 恰达 a=m 的最大值。因此径向最小 2/3 共同分母为 2^(m+v2(m!))3^(m+v3(m!))。Gauss content 乘法给以上 c，但不排除整化后的 odd numerator content；不能称 c_(M,j)P_(M,j) 已经全 prime primitive。例如令 J(t)=P_2^(5,−5/6)(2t−1)，则 72J(t)=7−602t+2107t²=7(1−86t+301t²)，仍有 odd content 7。本文没有将这类 content 或 whole-wedge index 免费扣入任何预算；上述最小 2/3 共同分母及其安全费用上界不受影响。

Z[v²,t]→Z[X,Y] 的对称偶次 invariant 环是整数同构，所以不存在变坐标后隐藏的 content 差别。由 v2(m!)=m−s2(m)、v3(m!)=(m−s3(m))/2，并对 M=2k 与 M=2k−2 的两个 sector 求和，

Σ_all log c_(M,j)=(6log2+3log3)k²+O(klog(k+1))。

因此若其他 Arch/Hadamard 接口可与旧 whole-wedge 主率比较，显式整数列整化在完整数域 norm 分母 upper 中的安全附加费为

4Σlog c=(24log2+12log3)k²+O(klogk)=8log(24sqrt3)k²+O(klogk)。

这约为29.81888k²，并不被 §6 在 p≡1 mod6 的新因子自动取消。不能仅报告新因子收益而略去这个新增费用，也不能据此宣称新族完整 upper 优于旧318.111548。
