# 原 A、B 的两个固定次数 bulk Pearson 算子

2026-10-01。已独立审读通过；保持原 M,L,q、原 moments、原 full-grid 及 prime 窗口。本文证明实际两算子恒等式与 O(D) 边界缺损的作用范围；不从 PDE、holonomicity 或 quasi-definiteness 偷推有限域满秩。

## 1. 定义与必要的 blow-up 边界因子

令 r 为原本原上半圆角的个数，a=L−2。原 chord polynomial 为 V=Pθ(R)，deg Pθ≤a，分母仅支撑固定的 M-bad primes。置

F(R,V)=V(4R^L−V(1−R)²)，
Q(R,V)=(1−R)∏θ(V−Pθ(R))，
φ=QF。

Q 中 (1−R) 不能省略。原圆顶点在 (R,V) pushforward / blow-up 中给真实的 R=1 竖直边，其 V 取值区间不只包含 Pθ(1)。单乘 chord 因子不杀死这个面的 R-flux。

对 x=R,V 定义固定次数算子

D_x f=φ ∂_x f +(F ∂_xQ + Q∂_xF/2)f。                    (1)

**定理：** 对全部原多项式 f∈K[R,V]，原整数 period functional β 和原实际代数 functional A_q 均满足

β(D_R f)=β(D_V f)=0，
A_q(D_R f)=A_q(D_V f)=0。                               (2)

这些等式先在特征零中成立，不需要假设 Ξ_q=0，也不需要其无理性或超越性。

## 2. 实际积分的 pushforward 与 Stokes

原实坐标中 R=r₀²，V=4R^L sin²(Lϕ)/(1−R)²。每个 regular 单调角分支上

|∂V/∂ϕ|=2L sqrt(F)/(1−R)，
 dxdy/(1−R)=dR dV/[4L sqrt(F)]。

q 的方向组合只给各分支的常数权及有限的 piecewise-constant multiplicities。除分支端点外，所有域边界在下列集合内：chord 曲线 V=Pθ(R)、fold/ray 曲线 F=0，以及 blow-up 面 R=1。各分支上

∂_x(Q sqrt(F) f)= (D_x f)/sqrt(F)。                     (3)

边界 flux Q sqrt(F) f 在 chord 上由 Q=0 消失，在 F=0 上由 sqrt(F)=0 消失，在 R=1 上由 Q 的 (1−R) 因子消失。像域 R,V 有界，f、Q 有界；在 F=0 的根型分支奇点上，(3) 可先在 F≥ε 的域积分再取极限，flux 为 O(sqrt ε)。R=1 截断面的 flux 为 O(1−R)，故也趋零。内部切分边界的通量成对相消。于是对每个原 triangle 及其 q 组合，

G_q(D_x f)=0。                                         (4)

关键点是使用完整 blow-up 边界，而不是把原平面中的“一个顶点”视为变换后没有边界。

## 3. B 槽的直接二项式证明

原 functional 为

β(R^hV^n)=b(h,n)=binom(2n,n) binom(Ln+h,2n)，h,n≥0。

先证明任意多项式 g 满足

β(F∂_xg +(∂_xF/2)g)=0。                                (5)

x=V 时，取 g=R^hV^n，(5) 等价于

2(2n+1)b(h+L,n)
 −(n+1)[b(h,n+1)−2b(h+1,n+1)+b(h+2,n+1)]=0。           (6)

这是 Δ²binom(m,k)=binom(m,k−2) 及
binom(2n+2,n+1)/binom(2n,n)=2(2n+1)/(n+1)
的直接结果。

x=R 时，(5) 等价于

2(2h+L)b(h+L−1,n+1)
 −h b(h−1,n+2)+(2h+1)b(h,n+2)−(h+1)b(h+1,n+2)=0。       (7)

h=0 时删除系数为零的 h−1 项。令 M=L(n+2)+h。后面三项除去中央二项式因子，等于

−h binom(M−1,2n+2)−binom(M,2n+3)
=−[(n+2)(2h+L)/(2n+3)]binom(M−1,2n+2)。

再用 binom(2n+4,n+2)/binom(2n+2,n+1)=2(2n+3)/(n+2)，即与第一项严格抵消。

最后在 (5) 中取 g=Qf，就得到 β(D_xf)=0。因此由已审的原精确评价 G_q=β Ξ_q+A_q 及 (4)，直接得到 A_q(D_xf)=0。这里没有从一个含未知 period 的数值等式中假定两个槽可自动分离。

## 4. 原 shift 后的固定带宽 skew identities

令 A_J(f)=A_q(V^(2J)f)，B_J(f)=β(V^(2J)f)。定义

ψ_R=FQ_R+QF_R/2，
ψ_V=FQ_V+QF_V/2+2J QF/V。

F/V 为多项式，所以没有新极点。对 L=A_J 或 B_J 都有

L(φ∂_x f+ψ_xf)=0。

因此取

T_x=φ∂_x+ψ_x/2

便得到真正的双线性 skew identity

L((T_x f)g)+L(f(T_x g))=0。                              (8)

两个算子的系数次数只依赖 M，J 仅线性出现在系数里。它们对原 full-grid 的作用具有固定带宽，未更换其矩阵。

## 5. 在当前 prime 窗口合法约化：只损失 O(D) 内边界

给 R 权 1、V 权 a。可安全取

K=ar+2a+3，b₀=r+2，C₀=ar+L+1。

φ 的加权次数≤K，V-degree≤b₀，R-degree≤C₀；T_R、T_V 的加权次数增量不超过 K，V-degree 增量不超过 b₀，R-degree 增量不超过 C₀。

沿用 e=(p−1)/2、s=e−aJ，以及已审的 weighted low triangle

E=span{R^iV^j:0≤j≤D，i+aj≤s}

（本节把公共 V^J 放在 functional 中，不再写在单个基向量上）。在原 low grid 中选

L_int=span{R^iV^j:0≤i,j≤D，j≤D−b₀，i+aj≤s−K}。

从原 low 空间删除至多 (K+b₀)(D+1) 个坐标，故损失 O_M(D)。对 f∈L_int，有 T_xf∈E 且 i≤D+C₀；所以只需要固定径向宽度的辅助 rows。

对 f,g∈L_int，(T_x f)g 与 f(T_x g) 的全部单项式满足原 low 条件 b<p 和 t<p，因为两个因子都属于 E、j≤D。故其 pA_J moments 全部为整，(8) 可以先乘 p 再合法约化，不会丢掉 p×p⁻¹ 的 edge anomaly。

这与未修正的 radial eigenoperator 不同：这里已明确保留固定内边界，不能在整个 E 上无条件把算子 modp 后再作用于 pA。

## 6. 对原 B-radical 的不保持性也只由 O(D) 测试行产生

假设原 matching 饱和，Z_D 为原 B modp 的 kernel，支撑于 low。考虑 f∈Z_D∩L_int。对原 grid 中满足 i≤D−C₀、j≤D−b₀ 的测试单项式 h，T_x h 仍在原 grid，因此

B_J(T_x f,h)=−B_J(f,T_xh)=0。

所以 B_J(T_xf,·) 在原测试空间上的可能非零值只支撑固定宽度外边界；其行数≤(C₀+b₀)(D+1)。对两个算子同时加这些边界约束，可取一个子空间 Z_int⊂Z_D，其 codimension 为 O_M(D)，使

T_R Z_int、T_V Z_int

均落入固定径向宽度的扩大 low 空间对同一原 high 测试空间的 B-radical Z_D^+。这一结论使用原 B 的实际恒等式和原边界，不是说整个 Z_D 自动不变。

由此得到一个全参数、实际的“两固定带宽 skew 算子 + O(D) 边界 defect”系统，可用于检验 rectangular certificate。但它仍未证明该矩形配对满列秩。

## 7. 有限特征与文献的明确限制

M. Álvarez de Morales、L. Fernández、T. E. Pérez、M. A. Piñar，*A semiclassical perspective on multivariate orthogonal polynomials*，arXiv:math/0610153，https://arxiv.org/abs/math/0610153 ，给 Pearson、结构关系及微分关系的联系，但其 semiclassical orthogonal-functional 框架先要求 quasi-definiteness。不能倒过来用这些结构关系证明此处尚未知的有限域 quasi-definiteness。

此外特征 p 下导数杀死 R^p、V^p。微分方程控制并不等于 Hankel pairing 非退化；原 radical 也只在上述去掉 O(D) 边界的意义下受控。下一项真正需要证明的是：这两个 actual 算子加上已知 primitive boundary/edge 数据，是否排除固定宽度矩形配对的非零 kernel，或给出其 O(D) dimension 界。本文没有假定这个推论成立。

## 阅读导航

[独立审读与准确范围](BROWN_TWO_BULK_PEARSON_OPERATORS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
