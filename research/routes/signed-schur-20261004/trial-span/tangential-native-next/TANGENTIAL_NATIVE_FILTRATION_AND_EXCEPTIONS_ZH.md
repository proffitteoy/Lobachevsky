# Tangential-native 新内部族：全阶独立性、次数格与 matched 两层因子

2026-10-04。独立验证稿；不改冻结稿。本稿研究真正的新 anti correction `δg_j`，不是把旧 `(X²−Y²)P_(N−2,j)` 当作免费改基。本稿不声称已经付清新辅助数的 Arch、所有小素数、边界行和 detD numerator primes。

## 0. 结论与真实例外

置 `α=1/6, N=2k, t=XY, v=X−Y, s=X+Y, R=1+XY`，`δ=X∂X−Y∂Y`。设

`P_j=(1−t)^(2j) Legendre_(2j)(v/(1−t)) P_(N−2j)^(4j+1,α−1)(2t−1)`，`0≤j≤k`，

`g_j=B(P_j)−P_j=Rq_j`。

对每个 `k≥2`：

1. `ker(δ | span_Q{g_0,…,g_k})=Q g_0`。所以 `δg_1,…,δg_k` 严格独立；与 plus 的 `g_0,…,g_k` 合起来是 `2k+1` 维真实内部族
2. `Bδ=δB`，anti 边界 `δB(P_j)` 严格独立。若 `B(P_j)=λ_jβ_j` 且 `β_j=S_j+lower`，则 `δβ_j=2j A_j+lower`，其中 `S_j=X^(2j)+Y^(2j), A_j=X^(2j)−Y^(2j)`
3. 新 anti 有旧 minus 第一层证明所需的全部 physical-degree **下界空间**，因而可在新原始自由列格中重新认证原第一层；不需要旧 canonical 坐标为 p-unit
4. matched 带 `p=6n+1, n=2N−r, 0≤r<k` 的 plus 低列数是 `L=k−floor(r/2)`，anti 低列是 `j=1,…,L−1`。两 sector 合起来的实际 full-block 两层共同因子是 `p^(4L−2)`

两个例外必须明确：

- `k=1` 时两个 plus corrections 都 radial，全部 `δg_j` 为零。特别 `g_1=(1+t)(t+3)/2`
- actual anti correction 格的 matched-p ambient 饱和性，对 `k≥3` 成立；对 `k=2,r=1,p=43` 失败：`δq_1≡0 mod43`，两条 anti 的 mod43 rank 只有1。该有限例外不破坏原始列格上的共同因子证书，也不影响渐近主率

## 1. 真正边界与 δ 的交换

边界代表 `B` 逐个把混合单项式 `X^aY^b` 的 `(XY)^min(a,b)` 换为 `(-1)^min(a,b)`，剩下常数或单边幂。由于

`δ(X^aY^b)=(a−b)X^aY^b`，

而这个差在取余后不变，逐项有

`B(δP)=δB(P)`。

也可用 `δR=0` 及边界代表空间在 δ 下稳定证明。因此

`δg_j=B(δP_j)−δP_j=R δq_j`。

这里没有更换边界代表、没有乘回一个不同 R，也没有假设 δP_j 仍为原 Lα 的 eigenvector。后一个说法一般不成立。

更具体地，令 `z=v/(1−t), m=N−2j`，Legendre微分恒等式给

`δP_j=(2j+1)/2 · (X+Y)(1−t)^(2j−1) · Jacobi_(2j−1)^(1,1)(z) · Jacobi_m^(4j+1,α−1)(2t−1)`。

因此它确实是一个由Jacobi(1,1)角多项式构成的新族；δ不增加physical总次数，且其通常最高的纯radial项被消去。这条恒等式不能解释为旧Lα的同特征值eigenbasis，也不能把新的correction空间与旧minus空间等同。

在特征零中 `ker δ=Q[t]`。在有限特征 p 中，若每变量次数 `<p`，同样成立，因为非 radial 单项式的非零差 `a−b` 都是 p-unit。本族所有 g_j 每变量次数≤N，而目标带 p>N。

## 2. radial kernel 的全阶证明

记

`Lα=(1−t−v²)∂vv−2vt∂vt+t(1−t)∂tt−(α+2)v∂v+[α−(α+2)t]∂t`，

`λ=λ_N=N(N+α+1)`，

`Aλ=s(Lα+λ)=D_X+D_Y+λs`，

`D_X=X(1−X²)∂XX+[α−(α+2)X²]∂X`。

取任意 `P∈span_Q{P_0,…,P_k}`，令 `B=B(P)`，`g=B−P`。假设 `δg=0`，故 `g=f(t)`。由 `AλP=0` 得

`AλB=Aλf=sH(t)`，

`H=t(1−t)f″+[α−(α+2)t]f′+λf`。

写 `B=b0+F(X)+F(Y)`，`F(X)=Σ_(j≥1)b_jX^(2j)`。直接求混合导数，全部单边 D 项消失：

`∂XY AλB=λ(F′(X)+F′(Y))`，

`∂XY[sH(t)]=s[2H′(t)+tH″(t)]`。

所以

`λ Σ_(j≥1)2j b_j (X^(2j−1)+Y^(2j−1))/(X+Y)`
`=2H′(t)+tH″(t)`。                                      (1)

商 `(X^(2j−1)+Y^(2j−1))/(X+Y)` 是 `(v²,t)` 多项式，其最高 v² 次为 `j−1`，首系数1。若最大的非零 b_j 出现在 j≥2，(1) 左边的最高 v² 项不可能被较低 j 抵消，右边却 radial。因为 λ和2j非零，必有

`B=b0+b1(X²+Y²)=b0+b1(v²+2t)`。

现在直接比较 `(Lα+λ)B=H(t)` 的 v² 系数：

`b1[λ−2α−6]=0`，

`λ_N−2α−6=(N−2)(N+α+3)`。                             (2)

对 `k≥2`，(2) 的第二因子非零，故 b1=0。于是 B 为常数，P 也是 radial。

最后不用再求任何径向 ODE。在 Y=0 上

`P_j(X,0)=u_j Legendre_(2j)(X)`，

`u_j=(-1)^(N−2j)(α)_(N−2j)/(N−2j)! ≠0`。

这些多项式的次数严格为 `0,2,…,2k`。若 P radial，则 P(X,0)为常数，从最高次往下消元，所有 j≥1 的系数都为零。因此 P∈QP_0，g∈Qg_0。

反向 `g_0` radial，且非零，因为非零常数不能满足 λ_N≠0 的 eigen-equation。因此 kernel 恰为一维。若任意线性组合 g_j 等于0，上面的论证也迫该组合只含 g_0，继而系数为0，所以 plus corrections 自身也独立。

交换 X、Y 时 plus 对称，δg_j 反对称。特征零下两 sector 交为0，合族严格独立。

### k=1 不可略去

`P_1=[3v²−(1−t)²]/2`，`B(P_1)=3(X²+Y²)/2+1`，故

`g_1=(1+t)(t+3)/2`。

它确实 radial。`g_0` 也 radial，而且两条 g 的 Q-rank 为2。此时 kernel 维数是2，不能用删掉 j=0 的方式获得一条 anti correction。

## 3. 边界独立、整性与次数

按实际边界 normalizer 写 `B(P_j)=λ_jβ_j`，其中 λ_j≠0、`β_j=S_j+Σ_(i<j)a_iS_i`（允许常数项）。则

`B(δP_j)=λ_jδβ_j`，

`δβ_j=2j A_j+Σ_(1≤i<j)2i a_i A_i`。

因此 `j=1,…,k` 的 anti 边界为三角独立族。取 `δβ_j/(2j)` 可得到首系数1的有理边界规范化，但不能把除2j当成所有 prime 上免费的整格操作。实际整数列应继续使用 raw `δg_j` 及其已经证明合法的整化量。

每个 P_j、B(P_j)、g_j 每变量次数≤N；首项系数为1的 R 除法给 `deg_X q_j,deg_Y q_j≤N−1`。δ逐项只乘以整数 a−b，所以不增任一变量次数，也不增 physical 总次数。

对 p>3，raw P_j 的系数 p-integral，B、除 R 和 δ 都保持整性。因此 raw anti correction 和 quotient 全在 Z_(p)[X,Y]。任何已清 plus 的2/3列整数尺度也清对应 anti；δ不引入新的分母。但这只是安全整化上界，不是 primitive/content 的结论。

## 4. 全阶 physical-degree filtration：原第一层可在新族重建

这一步补足“δ不增degree”单独还不够给完整维数的缺口。

在普通 `(v,t)` 次数下，令 `E=v∂v+t∂t`，有

`Lα=−E(E+α+1)+L_lower`，

`L_lower=(1−t)∂vv+t∂tt+α∂t`。

对 N≥0，任意 even-v 的普通 degree-N 齐次项 H_N 有唯一的 degree≤N eigen-extension，因为对每个 d<N，`λ_N−d(d+α+1)≠0`。其最高齐次项空间的基是

`v^(2a)t^(N−2a), a=0,…,k`。

把 physical 总次数定义为代入 `v=X−Y,t=XY` 后的 XY 总次数，即 v 权1、t 权2。`L_lower` 的各项均不增加这个加权次数：`−t∂vv` 保持，其余项下降2。

同时，每个顶层单项式代入XY后每变量次数≤N，而 L_lower 的各项也不增加 v幂次加t幂次，所以全部extension每变量次数≤N。

因此，若 H_N 只用 a≥h 的项，则其唯一 extension P 满足

`deg_phys P≤2N−2h`。

这样的 P 构成 `k−h+1` 维空间，`0≤h≤k`。因为 B(P) 仅含最高 degree N 的纯 X/Y 幂，而 `2N−2h≥N`，所以对应 quotient q 满足

`deg_phys q≤2N−2h−2=4k−2h−2`。                     (3)

记这些真实 plus quotients 的像为 V_h。由 correction 注入，`dim_Q V_h=k−h+1`。

径向 q_0 的次数恰是 `2N−2=4k−2`：P_0 为 degree-N 的 t 多项式且首系数非零。因此对 h≥1，`V_h∩Qq_0=0`。第2节的 kernel 结论说明 δ 在每个 V_h 上注入。设 `a=h−1`，就得到新 anti 内的真实子空间

`δV_(a+1)`，

`dim_Q δV_(a+1)=k−a`，

`deg_phys δV_(a+1)≤4k−2a−4`，`0≤a≤k−1`。           (4)

(4) 正是原 minus 第一 pole 层所需的空间维数和次数上界；无需证明这是新 anti 的精确最大 filtration，也无需声称其等于旧 minus correction 空间。

在每个相关 prime，直接在新 raw anti 自由列格 Z_(p)^k 上定义“高 physical 系数”整映射。其 kernel 为直和项，因为 quotient 等于自由模中的 image，故无 torsion。取该 kernel 的合法 GL_k(Z_(p)) 基后，原 degree/no-double-pole 论证逐项适用。

具体取 `a=max(0,r−1)`，得到

`ν_−≥k−max(0,r−1)`。

加上未改 plus 的 `ν_+=k−r`，原第一层所需指数全部得到。这个论证对原第一层证明涉及的所有高 prime 类合法；它不依赖 matched-p 反射，不要求 ambient 饱和，更不要求旧 canonical G0 坐标为 p-unit。若新族还有更大的 degree kernel，那是额外收益，本稿未计。

## 5. matched 高 prime 的实际 anti 格

令 `p=6n+1, n=2N−r, 0≤r<k`，在 Z_(p) 上工作。Y=0 的 Legendre 三角 minor 是 unit：m≤N<n使 `(α)_m/m!` 为unit，且 `4j≤2N<p` 使 Legendre 首系数为unit。

### 5.1 k≥3 的实际 correction 饱和性

把第2节的证明原样模p执行。所有非 radial 单项式差都是unit；λ_N模p为

`N(r−N+1)`，

为unit。另一关键系数为

`λ_N−2α−6 ≡ (N−2)(r−N+3) modp`。

对 k≥3，两个因子都非零且绝对值小于p。因此若 `Σ_(j≥1)c_jδg_j≡0 modp`，radial-kernel 证明迫其 plus 预像 P 为radial；Y=0 的 unit Legendre minor再迫所有 c_j=0。

所以 raw anti corrections 的系数矩阵有一个 p-unit k×k minor。其自由列格等于其有理 span 与整系数多项式格的交，亦即 actual anti correction 格在该处 ambient saturated。乘除首项系数1的 R 不改变这个结论。

这不是把 δP_j误称为同一自伴 operator 的 eigenbasis，而是通过 plus 预像恢复系数。

### 5.2 必须保留的 k=2,p=43 例外

当 k=2、r=1 时，p=43、D=N−r−1=2，关键系数消失。低列反射到 degree2 的 plus族，而 degree2 corrections 全 radial。因此 `δg_1≡0 mod43`，实际 anti格不饱和。固定精确检查给 Q-rank=2、mod43 rank=1。

这不使原始列格不自由：两列在 Q 上仍独立。第4节的 DVR-kernel 论证，以及下面直接在固定原始列上的整除论证都照常成立。不应为消去这个例外而偷偷 primitive-除43，然后继续沿用未变的 determinant。

## 6. matched 反射与两层共同因子

令

`D=N−r−1`，`L=floor(D/2)+1=k−floor(r/2)`。

已有 Jacobi 终止超几何恒等式给所有 `0≤j≤L−1`：

`P_(N,j)≡c_jP_(D,j) modp`，

`c_j=binom(n,N−2j)/binom(n,D−2j)∈F_p^×`。

B、除 R 和 δ 都是 p-integral操作且相互兼容，故

`q_(N,j)≡c_jq_(D,j) modp`，

`δq_(N,j)≡c_jδq_(D,j) modp`。                       (5)

右边每变量次数≤`D−1=N−r−2`。所以新的 anti 低列可取 `j=1,…,L−1`，共L−1条。j=0必须删除，因为它的δ不是独立内部列，而是恒为0。

### 保留全部 lift 的 moment 估值

对任一低 plus 或 anti quotient f，取(5)右边的 p-integral lift `f_bar`，则

`f=f_bar+p h`，

`deg_X,Y f_bar≤N−r−2`，`deg_X,Y h≤N−1`。

原真实 E 核为 `boundary × W1 × f`，`deg_X,Y boundary≤N`，`deg_X,Y W1≤1`。因此 bar项每变量次数≤`2N−r−1=n−1`，无该prime的pole；p h项最多single pole，被p支付，故 `E_L` 整。

原真实 D 核为 `R W1 f_i f_j`，`deg_X,Y(RW1)≤2`：

- bar×bar每变量次数≤`2N−2r−2<n`
- bar×h每变量次数≤`2N−r−1=n−1`
- p²h×h最多double pole，被p²支付

所以

`D_LL∈Z_(p)`，`D_LH∈p^(−1)Z_(p)`，`D_HH∈p^(−2)Z_(p)`。  (6)

这里完全保留了 low-high 的一阶 lift；没有宣称 D_LH 整。plus/anti交叉为0，因为原共同密度及实际域交换对称。

沿用原完整 boundary-row clearers、`v_p(ell)=2` 及已证的 active-boundary rank证书，(6)对任何一个低列给两条共同p层：一个来自低底行，另一个来自完整 residue block 欠秩。所有原顶部与高列都保留。

同时使用 L 条plus低列和 L−1条anti低列，总低列数 `l=2L−1`，因此对**这个新族自己的**实际

`Z=det(diag(c_boundary,ell I)[B0 E^T;E D])`，

`U=det(ell D)`，

严格得到

`p^(4L−2) | Z`，`p^(4L−2) | U`，

从而 `p^(4L−2) | gcd(Z,C_k U)`。                   (7)

在k=2,p=43处低anti列本身多一个p，并不会破坏(6)(7)。这里无需其modp非零，更无需将它primitive化。

(7)与第4节同prime的第一层证书有重叠，不能重复相加。应取同一full block中已证明的总指数，或再证明确实互不重复的额外层。

## 7. 固定检查与未覆盖事项

文件 `check_tangential_native.py` 仅执行三组事先指定的小例子，不做 prime/rank/determinant 扫描。结果在 `TANGENTIAL_NATIVE_FIXED_CHECKS.json`：

- k=1：plus correction Q-rank=2，δ correction rank=0；g1公式完全一致
- k=2,p=43：anti quotient Q-rank=2、mod43 rank=1，首anti quotient全被43整除
- k=3,r=2,p=61：anti quotient Q-rank及mod61 rank均为3；低anti j=1每变量degree恰为2=N−r−2；完整 Jacobi反射、Bδ=δB及δg=Rδq全部通过

全阶结论来自上面的代数证明，检查只用于核符号和发现真实小阶例外。

本稿尚未给新anti真实 Gram determinant 的反向 Arch 下界、全局2/3 primitive content、所有 detD 新 numerator primes或最终二次预算。δ的正向 Markov范数界只付多项式并不自动提供反向 whole-wedge 控制。因此这些结果足以成立新内部族和全prime第一层/matched两层接口，但不足以把旧辅助数预算直接减去新局部因子。
