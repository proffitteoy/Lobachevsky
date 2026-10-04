# 补充判定：parity-symmetrized 辅助精确删除 G 有限部，并产生非零 double-log

2026-10-04。补充 `GAUGED_PARITY_PENCIL_AND_NORM_ZH.md`；不修改该稿主体。这里使用真实完整 Euler source，结论不从 finite representative 的有限 jets 外推。**此判定关闭把该 rational-norm 候选直接沿原 target 消 log 入口推进的路线；不是全方法不可能性。**

## 1. 未筛 odd E 的全阶 target 主项与严格零有限部

设 q=e^(−t)，t↓0，记

G=Σ_(m≥1)χ₋₄(m)/m²，β₃=Σ_(m≥1)χ₋₄(m)/m³>0，

g₄(q)=Σ_(m≥1)χ₋₄(m)q^m/[m²(1+q^m)]。

χ₋₄(m) 非零时 m 为奇数，所以精确有

[g₄(q³)−g₄(−q³)]/2
 =Σ_(m≥1)χ₋₄(m)/[2m²sinh(3mt)]。                     (A1)

对 s>0，有

1/(2sinh s)=1/(2s)+O(min(s,s⁻¹))。

按 m≤1/t 与 m>1/t 分拆绝对值求和，得到

(A1)=β₃/(6t)+O(t log(1/t))。                            (A2)

因此减去 pole 后的**有限部严格为0**。这不是只检查有限个 Taylor 项：余项为趋零的、无限和可控的全阶渐近。

也可直接看清 G 如何消失。由 dominated convergence，

g₄(q³)=G/2+o(1)。

负 root 的每个非零 summand 为 −χ₋₄(m)/[m²(e^(3mt)−1)]。使用

1/(e^s−1)=1/s−1/2+O(min(s,1))

并作相同分拆，严格得到

g₄(−q³)=−β₃/(3t)+G/2+O(t log(1/t))。                 (A3)

正、负 root 的常数均为 G/2；odd projection 把它们精确相消。β₃>0 可直接由交错级数得到，不需要任何 period 假设。

## 2. 完整 Euler source：pole 非零、G 项仍严格为0

固定 p，S 为原 one-witness 被筛掉的有限素数集合，记

E₄=∏_(ℓ∈S)(1−χ₋₄(ℓ)ℓ⁻²V_ℓ)，V_ℓf(q)=f(q^ℓ)，
A₃=∏_(ℓ∈S)(1−χ₋₃(ℓ)/ℓ²)，
B₄^(3)=∏_(ℓ∈S)(1−χ₋₄(ℓ)/ℓ³)。

E₄ 的非零 divisor terms 只有奇 d，所以 odd projection 与这些 V_d 交换。对每个 d 使用 (A2) 中 t↦dt，有限相加给

O_full(q):=odd[E₄g₄(q³)]
 =β₃ B₄^(3)/(6t)+O_p(t log(1/t))。                   (A4)

其中 B₄^(3)>0，故 pole 系数非零；每个 Euler summand 的有限部本来就是0，筛后仍精确为0。

原 delayed term c_p^rep g₄(q^(3D)) 中 D 是偶数，其全部 q exponents 均为偶数，所以被 odd projection **完全删除**，不仅是渐近删除。

C-source 保持偶性。令 C_full(q)=E₃g₃(q⁴)，则

C_full(q)=A₃L/2+O_p(t log(1/t))，L=L(2,χ₋₃)>0。        (A5)

这可用 logistic 对1/2之差的界 O(min(mt,1)) 按同一方式证明。A₃>0，且原关系指定 κ=G/L>0。因此新 full source

K_full(x)=A_C(x²)[O_full(q(x))−κC_full(q(x))]            (A6)

在 bracket 中有非零 pole，而原 target 常数中的 G 系数已精确删掉；仅留下 −κA₃L/2，不能由 G=κL 清零。

本节与以下所有 target asymptotics 的量词均为：**先固定 p（从而 S、D 固定），再令 t↓0**。没有声称这些 O_p 常数对 p 一致，也没有把它们用作 p、t 的无控制对角估计。

## 3. 共同 gauge 把 pole 变为非零 double-log

沿已认证 target Fricke 坐标

Q=exp(−π²/(6t))，F=πA(Q)/(3t)，A(Q)=1+O(Q²)，
x=1/3−(4/3)Q²+O(Q⁴)。

R(1/3)=√((2/3)³·2)=4/(3√3)，且 R 在该点全纯非零。因此

A_C(x²)=F/R=√3π/(4t)·[1+O(Q²)]。                      (A7)

将 (A4)、(A5) 代入，得到明确的两项式

K_full(x(t))
 =√3π β₃B₄^(3)/(24t²)
  −√3πκA₃L/(8t)+O_p(log(1/t))。                       (A8)

首项系数严格正，独立于 κ。令 T=log Q，则等价地

K_full
 =[3√3 β₃B₄^(3)/(2π³)]T²
  +[3√3κA₃L/(4π)]T+O_p(log|T|)。                     (A9)

非零 double-log 是完整 source 的真实奇性；G=κL 无法改变首项，更无法使此 target 全纯。

### 有限 ramification 或 algebraic gauge 也不能全阶消除

x−1/3 是 Q² 乘非零 analytic unit。任意固定有限 cover x−1/3=u^M 上，log Q=(M/2)log u 加 bounded analytic term；故 (A9) 仍有非零 log²u。

任意非零 algebraic multiplicative gauge 在再取有限 cover 后为 u^r 乘非零 analytic unit。因此其乘积仍有非零 u^r log²u 首项，不能成为 Puiseux-meromorphic，更不能全纯。取有零点的 gauge 可让函数值趋0，却不会消掉 logarithmic monodromy 或使其全阶 analytic。这里讨论的是 multiplicative algebraic gauge，不宣称排除另行加入恰当非代数 counterterms 的新构造。

## 4. finite witness 与 full source：同 jets，但 target 系数不同

三项 finite representative 的 odd E 为

O_fin(q)=Σ_(m=1,p,p²)χ₋₄(m)/[2m²sinh(3mt)]。

对固定 p，它满足

O_fin(q)=P_fin/(6t)+O_p(t)，
P_fin=1+χ₋₄(p)/p³+1/p⁶>0。

finite C 的常数为 V_fin/2，其中

V_fin=1+χ₋₃(p)/p²+1/p⁴。

因此 finite 的 symmetrized 辅助同样有 double-log，但其 t⁻² 与 t⁻¹ 系数分别使用 P_fin、V_fin；full source 使用 β₃B₄^(3)、A₃L。不得把这两套 coefficients 互换。

两者的前 N jets 完全相同：原 finite/full H 的同 jets 性经 integral division by R 保留，再经 odd/even projection 保留；原 delayed repair 全为偶数次，odd projection 删除。故两者给同一个新 n×n Hankel determinant。**有限 jets 相同不使 target asymptotics 相同；本补充分别计算两者后，才得出它们均有非零 double-log。**

## 5. κ²-pencil 的一个更精确模 p 证书

沿主稿 T=B⁻¹C₁B⁻¹C₀。模𝔭下，B⁻¹C₀ 的 superdiagonal displacement 至少 (p²+1)/2，B⁻¹C₁ 至少 (p²−1)/2。所以 T 的 displacement 至少 p²，T² 至少2p²。

而矩阵大小 k=(3p²+1)/2 满足2p²>k−1，因此

T²≡0 (mod𝔭)。                                        (A10)

这强化了原来的 nilpotent 结论，仍只给 p-adic 精确证书和 det(I−κ²T)≡1，不给 archimedean 近共振下界。

## 来源与检查范围

(A1)–(A6) 的证明只用绝对收敛、明确 hyperbolic/Bernoulli 余项界和有限 Euler expansion；(A7) 使用此前认证的 target Fricke 身份，见 `../jump/REAL_CUT_JUMP_AND_SIGN_OBSTRUCTION_ZH.md` §5 及 `../../wronskian/EULER_SIEVE_TARGET_RAMIFICATION_ZH.md` §1。标准 theta transformation 的一手参考为 [DLMF 20.7(viii)](https://dlmf.nist.gov/20.7.viii)。本补充不依赖新的数值 determinant 实验。
