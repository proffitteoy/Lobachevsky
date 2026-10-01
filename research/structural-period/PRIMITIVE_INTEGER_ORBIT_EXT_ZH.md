# 原 trace cocycle 的非分裂：整数轨道的实际 principal part

2026-10-01。独立续稿，已通过独立审读，见 [PRIMITIVE_INTEGER_ORBIT_EXT_REVIEW_ZH.md](PRIMITIVE_INTEGER_ORBIT_EXT_REVIEW_ZH.md)。本文处理明确的完整 algebraic de Rham 状态，不把其非分裂结论直接转给每个坏周期的 minimal quotient。后者仍有 cycle-to-module 问题。

## 0. 精确范围

取degree-saving原本原族d=R+1<L，R偶。暂要求实际弦g degree e=d，即M不为2 mod4；固定齐次次数取s=R。对全部2幂导子M=2^k≥8，§1证明原实际s_n最终就是R，所以本文状态与原辅助族的tail完全相同。

采用 PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_ZH.md 的直接多项式增量后，在ordinary chord基1,v,…,v^(d−2)上约化inverse triangle增量。把这些弦moments与圈dual系数s_n做tensor，得到列状态F_n及原域矩阵

F_(n+1)=Q(n)F_n，Q(n)=C_a(n)^T⊗B(n)，
J_(n+1)−J_n=η(n)F_n。 (0.1)

这里C_a为ordinary chord右行period的正向矩阵，B=A_+^−1；矩阵方向与已审左模/dual约定一致。

结论：此明确状态上的rational splitting方程

u(n+1)Q(n)−u(n)=η(n)，u∈K(n)^(1×N) (0.2)

没有解。证明不是泛泛的有效算法，而是η在n=−1的真实非零principal part，加上整轨道首/末pole阻碍。

这只证明完整形式relative extension非分裂；若固定周期求值或指定q组合将状态取进一步quotient，principal part仍可能被杀。本文不声称每个实际bad cyclic模块都命中这份Ext类。

## 1. 全部2幂导子的实际s最终为R

M=2^k≥8，R=2^(k−2)偶，f=2T_R(X/2)，

W(2cosφ)=16sin²φ cos²(Rφ)。

在0<φ<π/2上，最外半lobe是(0,π/(2R))。设其峰在φ_*。将φ_*平移jπ/R，1≤j≤R/2−1，进入相应内部lobe；cos²不变而sin²严格增大，故每个内lobe峰严格高于最外峰。中央峰16也严格较高。因此最小圈峰只出现在两个最外镜像lobe。

已审Angelesco极限S_*是这两个Lagrange基函数的正倍数之和。因R偶，它们最高系数都正：最左峰的Vandermonde分母符号为(−1)^R=1，最右峰也正。所以S_*最高系数非零，继而S_n最高系数最终非零，deg S_n=R。

因此对这整个无限导子族，把s固定为R只忽略有限早期项，没有改变原tail period、有限处分母对象或未知关系方向。

## 2. η的整数poles只有−1，Q在整数点holomorphic

inverse increment振幅为

a_P=−½Σ_(j=1)^d q^(R/2+j−1)P(X)/(dn+R/2+j)
−q^((R−1)/2+d) v f(X)𝒬_n(P)(X)q′/(1−q)。

原𝒬_n只有2n+1、2n+2两个分母。其余径向分母dn+R/2+j（1≤j≤d）在整数轨道仅于n=−1为0。

前置稿已直接证明振幅是degree≤3d−2的多项式：齐次次数界清掉所有q分母，v与f端点零消掉1−q。这里没有q-pole消元步骤，也不新增任何resultant分母或n-pole。

ordinary降度用

T_n^g(v^k)=g(v)(v^k)′+(2n+1)g′(v)v^k，

最高系数为d(2n+1)+k，所需0≤k≤2d−1。其整数零点也只有k=d、n=−1。因此约化后η(n)的所有整数poles仍只可能在−1，阶数有限；不预设只有simple pole。

ordinary-module稿已证C_a(n)在−1为(n+1)乘可逆解析矩阵，且其它整数点regular、可逆。圈B(n)至多在−1有simple pole，其余整数点regular、可逆。故Q=C_a^T⊗B在每个整数点holomorphic，仅−1可能不逆。

## 3. −1处的principal part在真实de Rham商中非零

写Q₁(P)=Af Z_P，Z_P奇、degree≤R−1。令ε=n+1，取未约化振幅a_P的ε^(-1)系数，再除以H。径向和只有j₀=d−R/2=(d+1)/2贡献，CRT商的residue为Q₁/2。得到明确的rational一形式

ω_P=[−P(X)/(2d qW(X))
−½ T_Z(v)(2v−1)/(1−v)]dv，

T_Z(v)=q(v)^((R−1)/2)Z_P(2x(v)/√q(v))∈K[v]。 (3.1)

半整数幂因Z奇而消去；T_Z degree≤R−1。

在v=0，qW=4σ²v² f(X)²，而X(v)=2+O(v²)。所以第一项没有v^(-1)项；第二项regular。因此

Res_(v=0)ω_P=0。 (3.2)

由于deg g=d，弦方向不是f的零线，W(X(∞))≠0。第一项在∞是O(v^(-2))，故无residue。第二项用

(2v−1)/(1−v)=−2+1/(1−v)

及T_Z(1)=Z_P(2c)，直接得到

Res_∞ω_P=−Z_P(2c)/2。 (3.3)

该functional并非零。令α=2c为原f根，取P=X²−α²。固定CRT条件给

Z_P(α)=[P′−(Af″−3Xf′)P/(Af′)] (α)/(Af′(α))²
=2α/(Af′(α))²≠0。

α≠0，因为本原角θ=π/2只对应M=4，已排除。

为什么(3.2)(3.3)证明约化η有pole，而不只是所选primitive有pole？反设ordinary余式系数在ε=0都regular，则可写

a_P(n,v)−regular low-degree polynomial=∇_n R(n,v)，
∇_n=∂_v+nH′/H，R∈K(n,v)。

若R最高ε-pole阶k≥2，最高项须满足∇_(−1)R_(−k)=0，故R_(−k)=cH。若k≥3，下一个系数除H后要求一个rational导数抵消c H′/H；其在g每个简单根处residue为2c，迫c=0，矛盾。因此R最多二重pole。

比较ε^(-1)系数并除H，必有

ω_P=d(R_(−1)/H)+c H′/H dv。 (3.4)

所以ω_P在g全部根处的residue相同，均为2c。由v=0这个g根的(3.2)得c=0；(3.4)于是是rational exact一形式，∞ residue也应为0，违背(3.3)。

因此η的−1 principal part在ordinary de Rham状态中确实非零。这个证明允许消q和ordinary降度的primitive有更高n-poles，没有从未约化振幅有pole直接跳到商中非零。

## 4. 有限pole支撑禁止rational splitting

假设(0.2)有rational行向量解u。若u在某个整数有pole，令j_max、j_min为其最大、最小整数pole。

在n=j_max，u(n+1)regular，Q又holomorphic，所以左侧pole来自−u(n)，必须对应η唯一的整数pole−1，故j_max=−1。再看n=j_min−1≤−2：u(n)regular，而u(n+1)有pole；Q在该点可逆，因此产生不能被η匹配的新pole，矛盾。

故u在所有整数点regular。但Q也regular，所以左侧在−1regular，与§3的非零principal part矛盾。因而(0.2)无解。

证明只用pole位置和Q的可逆性，不要求η为simple pole、不要求V的rank等于determinant净pole阶。它对任何rational gauge后的等价splitting问题仍有效，但若改basis应完整搬移state与cocycle，而不是分别保留便利部分。

## 5. 结果究竟到哪里

本稿给同一个primitive的明确trace accumulator扩张在完整形式state上非分裂；对M=2^k≥8还保证齐次次数确是实际tail次数。它解释了为什么“forcing自身没有target”仍不意味着原J可以分裂出一份独立、免费可保留的period通道。

但是固定triangle lobe、circle Cramer cycle以及最终有理方向q给的是这个state的实际period求值quotient。duplicate wedge cycle只令某个总residue求值为0，不等于整个原域difference闭包落在trace kernel。要证明某个实际bad序列必含target，仍要验证上述Ext principal part在那个具体quotient不被杀；要证明可分离则要验证相反的稳定核条件。

故本稿不宣布2幂族全部bad滤波被关闭，也不宣布得到有效小误差。原K下降、最终误差非零、全部嵌入period主项和完整finite-place账目保持原要求。
