# 新有理坐标上的低 type 单位与算术窗口独立性

2026-10-03。正向构造：给出 type 1/3、1/5 的两条显式 log auxiliaries，并用全素数分母窗口而非尚待求出的 trace PV 群证明与原三次 trace 的混乘独立性。还没有合法解析 maps 或正 S/E 预算。

沿已审参数，D(v)=v⁴−2v³+2v²+2v+1，u=v/D(v)。T(v)=Tr₀H(u(v))，H=V−ρ√3U4。

## 1. 两个无需新增有限坏值的有理单位

定义

P3(v)=D(v)(1−v)²(1+v²)，
P5(v)=(D(v)−3v)/[(1−v)(1+v²)²]。

直接多项式恒等式给

P3∈1−4v³+v⁴Z[v]，
D−3v=(1−v)(1+v²)²+v⁵，
P5=1+v⁵/[(1−v)(1+v²)²]∈1+v⁵Z[[v]]。

故 L3=logP3、L5=logP5 满足全素数上界

d_floor(n/3)[v^n]L3∈Z，
d_floor(n/5)[v^n]L5∈Z。

证明用 log(1+Z)=Σ_{k≥1}(−1)^{k−1}Z^k/k；若 ord Z≥r，n 次项只取用 k≤n/r。这里没有忽略2-adic或固定常数的指数费用。

P3的有限零点仅在 D=0、v=1、v=±i；P5的有限零极点仅在 D−3v=0、v=1、v=±i。它们分别落在既有保守坏值 u=∞、1/4、1/3 的 preimages 中。v=∞ 也可能是 divisor 支点，但 CDT 的 holomorphic φ_v:D→C 本来就不达到∞。

如果后续打算填某个上述 finite lift，需重新核该点的 log 可能是新增障碍；本结论仅说明在已排除全部这些 lifts 的 conservative protocol 中没有新增 puncture。

## 2. 两个 logs 代数独立

D 和 D−3v 没有共同根，且均不在 v=1、±i 为零。沿 D 某一简单零点绕行只平移 L3，沿 D−3v 的某一简单零点绕行只平移 L5。因此 additive monodromy 包含两条独立平移，Zariski 稠密于 Ga²。

若存在 C(v) 上多项式关系，继续这些环路并把平移整数视为多项式变量，即迫使关系为零。因此 L3,L5 在 C(v) 上代数独立。这也可从两个 divisor 独立及对应 logarithm PV 群 Ga² 得到。

## 3. 算术窗口 Hensel 引理

设 f_1,...,f_s,T∈K[[v]]，K 为数域。假定存在实数 a>1，使得对所有充分大有理素数 p，以及每个 𝔭|p：

- 每个 f_i 的次数 <ap 的系数在 O_{K,𝔭} 中；
- T 的第 p 次系数不在 O_{K,𝔭} 中。

那么 T 在 K(v,f_1,...,f_s) 上超越。

证明。若 T 代数，清分母后有非零 P(v,f_1,...,f_s,Y)∈K[v,f_1,...,f_s][Y]，P(T)=0，且 P_Y(T)≠0。令 s0=ord_v P_Y(T)，d=[v^{s0}]P_Y(T)≠0。选择固定整数 N>s0，令 T0 为 T 的 <N 截断，T=T0+v^N Z。

Taylor 展开给 ord P_Y(T0)=s0、ord P(T0)≥N+s0，且 j≥2 项在代入 v^N Z 后至少有阶 jN>N+s0。故

Q(v,Z)=v^{−N−s0}P(v,f_1,...,f_s,T0+v^N Z)

为 K[[v]][Z] 中的多项式，且 Q_Z(0,Z(0))=d。其系数在次数 <ap−N−s0 范围 p-整，只需排除 P、T0 的有限固定分母素数；再排除 d 的有限零/极素数，d 就是各 𝔭 的单位。

逐系数的形式隐函数递推每次仅除以 d，得到 Z 的次数 <ap−N−s0 系数 p-整。因而 T 的次数 <ap−s0 系数 p-整。当 p 足够大时 p<ap−s0，与 T 第 p 项非整矛盾。这里 N,s0,d 都在 p 之前固定；没有让假定关系的系数依赖 p。

此引理也可用任意固定 bounded shift 的窗口来表述。若原 f_i 有代数关系，证明仍有效，因为只需要假定 T 有一个可分最小多项式，并把其系数作为已嵌入 K[[v]] 的函数来处理。

## 4. 应用到新 trace：三函数代数独立

SHARP_TRACE_DENOMINATOR_ZH.md 已证明对所有充分大的 p，T(u) 在次数 <p 时 p-整，且

p²[u^p]T(u)≡3/a_{p−1}(E)≠0 (mod 𝔭)。

u(v)=v+v²Z[[v]] 及其逆都整，因此该首次坏系数的位置和两层 p 分母保持：p²[v^p]T(v)仍为单位。

L3、L5 的次数 <3p 及 <5p 系数分别 p-整，故第3节引理可取 a=3，推出 T 超越于 K(v,L3,L5)。结合第2节，T,L3,L5 在 K(v) 上代数独立。

三者系数均在 K。任一 C(v) 上固定次数的代数关系，清分母后是有限个 K[[v]] germs 的 C-线性关系；其系数矩阵的秩由有限行决定，常数扩张不改变秩，所以若有这样的关系，必已有 K 上非零关系。因此三者也在 C(v) 上代数独立。

于是任意有限集合的不同 monomials T^i L3^j L5^k 严格线性独立于 C(v)。这个结论不需要知道尚未确定的 full trace PV 群，也没有使用未审定的 cusp period cancellation。

## 5. 全素数 grouped denominator profiles

已审 T 有两列(1,1)的 type；L3,L5 各有单列1/3、1/5。对于 monomial T^i L3^j L5^k，逐 q=p^a 层考虑卷积：一个 T 因子花至少 q 的 index 可贡献两层，L3 因子花至少3q贡献一层，L5 因子花至少5q贡献一层。

将层数的最小累计 index 阈值排成

1,1,2,2,...,i,i；
i+3,i+6,...,i+3j；
i+3j+5,i+3j+10,...,i+3j+5k。

取这些正阈值的倒数为 denominator array 行（空段删去）。因为 T 的二层 bundle 比任一 log 因子便宜，按此顺序购买层数确给逐层最小成本；奇数层可能一次买到两层，这只使相同阈值重复。对所有 a 求和即给有效 LCM product 上界。

这是可直接输入 CDT (8.0.2) transport 优化的严格候选族。固定 ρ 分母的有限整体缩放不影响渐近费用。该构造没有声称这些 profiles 逐 monomial 最优。

## 6. 尚需完成的部分

所有 monomials 为 holonomic（代数替换、有限 trace、乘法闭包）。但具体 maps 必须同时使 T 的真实 analytic branch 和两个 logs 单值全纯；finite S4 resolvent 本身不足以保证前者。还要估计双嵌入平均 S 与 Bost–Charles energy E，并与精确 τ 费用比较。

这一节提供的是新可用的函数族、独立性及算术阵列。没有将固定有限项算例或必要门槛写成原 Milnor 猜想的证明。

## 7. 原十五行的更初等替代证明（经另一研究线独立审读）

第3节引理的同一证明允许首次坏次数为floor(c p)，只要整性窗口为次数<ap且 a>c：最后比较 cp<ap−s0 即可，其余固定shift和Hensel步骤不变。

回到原 x 坐标。C4/E3 的 H 在次数<3p时 p-整，而其 x^{3p} 项恰有两层p分母；这是 SHARP_TRACE_DENOMINATOR_ZH.md 第2节在取 trace 之前已经证明的事实。另一方面 r,s 的所有系数都整；logP4、logP6 的次数<4p、<6p系数分别 p-整。因此一般化引理取 c=3、a=4，给

H 在 K(x,r,s,logP4,logP6) 上超越。

已审两单位 divisor 的独立性给 logP4、logP6 在 K(x,r,s) 上代数独立；特别 logP6 与 H 在该代数基域上代数独立。再利用 1,r,s,rs 是 K(x) 基，立即得到原十五行

β(logP6)^j，β∈{1,r,s,rs}，0≤j≤2；H(logP6)^j，0≤j≤2

线性无关。

这一证明仅用全素数递推、整性窗口、形式Hensel及divisor独立，避免原审定中PV半直积/perfect/Goursat的抽象群论。它是第二条独立证明，不改变原 fifteen 费用证书或任何解析map要求。另一研究线已逐项审定窗口证明的量词：N>s0固定、首项导数d固定、仅排除有限固定坏素数，均正确。
