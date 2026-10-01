# 全部2幂导子的弦多项式：dyadic不可复合与固定lobe moment忠实性

2026-10-01。独立续稿，已通过独立审读，见 [PRIMITIVE_CHORD_MONODROMY_REVIEW_ZH.md](PRIMITIVE_CHORD_MONODROMY_REVIEW_ZH.md)。主对象是实际弦多项式，不是有限参数扫描。本文尚不处理与圈dual tensor后的全部周期核；§6单独处理ordinary单lobe的有理n系数关系。

## 0. 对象

M=4R=2^k，k≥3，R=2^(k−2)。取任一本原角θ=2πa/M∈(0,π)，ζ=exp(iθ)，a奇。除去非零常数后的同一弦多项式为

g(v)=v Re(1+(ζ−1)v)^R，deg g=R+1=:e。 (0.1)

它与前稿H=κg²只差固定非零尺度，全部根实且简单；θ弦方向非f零线，所以degree不降。令L=Q(ζ)、K=L^+，所有g系数在K。

## 1. dyadic reduction的全部系数预算

在L唯一的2-adic素点取π=1−ζ，规范v_π(π)=1，则v_π(2)=φ(M)=2R。令c=ζ−1。直接有

Re(c^j)=c^j[1+(−1)^jζ^(−j)]/2。 (1.1)

设R=2^s。对0<j<R，写j=2^t u、u奇、t<s。二项式行的精确valuation为v₂ binom(R,j)=s−t；而

v_π[1+(−1)^jζ^(−j)]=2^t。

j奇时这就是1−ζ^(−j)的一阶；j偶时把plus写为1−ζ^(2R−j)，其指数2-adic阶仍t。于是第j个系数的valuation是

j+2^t+2R(s−t−1)>0。 (1.2)

常数j=0为1。j=R时二项式为1，括号1+ζ^(−R)=1±i的valuation为R，故Re(c^R)的valuation为R+R−2R=0。它是unit。

因此把g除以其leading unit正规化为首一G，系数全整，余数域F₂上恰为

Ḡ(v)=v^(R+1)+v=v(v+1)^R。 (1.3)

这对每一本原a成立：ζ换任一本原M根仍给同一valuation，所有residue units都为1。没有只检查a=1。

## 2. characteristic2不可复合，及characteristic0整化下降

先证F(v)=v^(R+1)+v在F̄₂[v]不可写h∘k，其中a=deg h>1、b=deg k>1。因R+1奇，a、b均奇，故h′有degree a−1>0。取h′的任一根β。由

F′=(v+1)^R=h′(k(v))k′(v)

知k(v)−β的全部根只能为v=1。因此k(v)−β=C(v−1)^b。令v=1+y，则F(1+y)=y^R+y^(R+1)必须为y^b的多项式，要求b同时整除R和R+1，矛盾。

再证char0的任一复分解都会整化后约化成上述禁用分解。将G=h∘k正规化为h、k首一、k(0)=0。若deg h=a（奇），k的全部正次项系数就是G(v)^(1/a)在v=∞展开的polynomial part的正次项；常项被k(0)=0固定。

因为1/a∈Z₂，所有binom(1/a,j)都2-adic整（可由Z₂中逼近1/a的非负整数及整数二项式连续性证明）。G首一且整，故k系数在原局部整数环；这些系数本就由G的有理运算唯一决定，因而也在原数域。再逐最高次减去h的各项k^j，首一除法给h系数也整。

约化保持两个degree a、b，得到F̄₂上的非平凡复合，矛盾。因此

**g在C[v]不可复合，对全部M=2^k≥8和全部本原角成立。** (2.1)

## 3. 更强的2-transitive monodromy

special polynomial F(v)=v^(R+1)+v定义degree R+1的可分覆盖F(v)=t。t=0纤维有一个simple根0和一个R重根1；局部写v=1+y，则

t=y^R(1+y)。

这是degree R的完全ramified可分局部扩张：导数为y^R并非零有理函数。其Galois闭包的inertia在这个R根cluster上传递，固定另一个unramified根。整个覆盖连通，global monodromy在R+1根上传递；包含一个固定一点且传递作用于其余点的子群，因此global monodromy是2-transitive。

该special geometric group嵌入char0的geometric monodromy：可先扩大有限常数域，使char0 splitting field的常数已分离，再取2-adic Gauss valuation，其residue变量t仍超越。G(v)−t的discriminant约化并非零，因为F′=(v+1)^R与F−t的resultant为非零常数乘t^R。所以该splitting在此valuation处是finite étale；henselian未分歧提升把residue splitting group实现为decomposition subgroup。扩大residue常数为代数闭包只取其中的geometric subgroup，仍嵌入char0 geometric group。

因此g的char0 monodromy至少包含上述2-transitive子群，故自身2-transitive。这里没有把仅arithmetic常数群误称geometric monodromy。

## 4. 单个真实lobe上的固定振幅moment核为零

取g任意两个相邻实根a₀<b₀，g在其间符号固定。设P∈C[v]、degP≤e−2，并假设

∫_(a₀)^(b₀) g(v)^(2n)P(v)dv=0，所有n≥0。 (4.1)

把有限signed measure P(v)dv按g²推前到紧区间，全部moments为0，故该measure为0。因g在该lobe符号固定，g↦g²在其值域上一一，故按g推前也为0，于是全部g的整数次moments都为0。

可直接用一手文献 Pakovich, On the polynomial moment problem（Math. Res. Lett.10 (2003)，arXiv:math/0205134，Theorem1）：g不可复合时，(4.1)迫使∫P为g的多项式。degree∫P≤e−1，故只能常数，即P=0。

另有§3给出的自足交叉核验。g在lobe内部有唯一非退化峰/谷，两个逆分支v_±(t)的pushforward density为

P(v_+(t))/g′(v_+(t))−P(v_-(t))/g′(v_-(t))。

其为0迫使两个分支函数相等；2-transitivity把该有序对搬到任意有序对，因此所有e个分支函数相等。简单分式恒等式

Σ_(g(v_i)=t)P(v_i)/g′(v_i)=0（degP≤e−2）

又迫其共同值为0，故P=0。该论证不依赖有限jet样本。

## 5. g→g²不必不可约：纯coset周期是循环向量

取s平面去掉0、g的critical values及其负值，并令t=s²；得到一个étale二重覆盖。g的degree e permutation局部系统分成常数线与reduced标准部分V。§3的2-transitivity说明V（及其dual）不可约，rank e−1；多删有限普通点不改变其不可约性。

把V沿s²推前，得到Ind(V)，rank2(e−1)。它未必不可约。选择一个真实lobe，其g值符号固定；在H=g²的一点t>0上，对应的零维周期是在一个√t coset中的两个g逆分支之差，另一个coset分量为0。这个向量非零。

index2子群先在该纯coset上作用。V不可约，故该向量的轨道张成整个第一份V；再用交换两sheet的loop得到另一份。因此该特定周期在Ind(V)中是循环向量，即使Ind(V)本身分裂。这里论证对象是完整周期向量，不是只看P=1的单个density函数。

## 6. 单lobe的ordinary差分求值忠实性

由§5，沿该周期对Ind(V)的period求值没有非零D-module核：这里section严格指C(t)上的有理de Rham截面，不是任意代数扩域中的截面。若其period germ为0，沿所有loop延拓仍为0；循环周期张成整个dual fiber，迫使section为0。有限映射的直接像取middle extension，没有点支撑子模，所以在普通开集为0已足够。

具体规范如下。置H=g²、t=H(v)，以dt/t写有理截面

a_j(v)=H(v)v^j/H′(v)=g(v)v^j/[2g′(v)]，0≤j≤e−2。

在每个g=±√t的coset内，Σv_i^j/g′(v_i)=0，故a_j的trace为0，确落在Ind(V)而非遗漏的常数部分。若实际density写ρ_j(t)dt，则a_j=tρ_j。因而moment参数n在a_j规范对应−Θ，在ρ_j规范对应−(Θ+1)，Θ=t∂_t；两种写法一致，不能漏这个+1。

ordinary H=g²差分模正是这一D-module的Mellin局部化。有限g直接像的常数线，以及平方推前后产生的两个rank1常数/Kummer部分，在C[n]上都是torsion，被C(n)局部化杀掉；剩余正是Ind(V)。源端generic Mellin的同一Aomoto复形为d+2n dg/g，polynomial basis v^j dv（0≤j≤e−2）的exact quotient就是已审ordinary chord基。此识别使用Loeser–Sabbah §1.2–1.3，不用density differential rank冒充difference rank。

若原lobe的e−1个moments有rational n关系

Σ_(j=0)^(e−2) p_j(n) ∫_(a₀)^(b₀) H(v)^n v^j dv=0（全部充分大n），

先清n分母，按上述dt规范用n↔−(Θ+1)把它解释为紧支撑density的differential组合。moment尾部全零迫该distribution支撑于t=0，所以在G_m上其period germ为0。§5的周期循环性迫对应C(t)有理D-module截面为0；middle extension没有隐藏点子模。Mellin局部化后，原ordinary cohomology class也为0。基1,…,v^(e−2)独立，故全部p_j为0。

因此对本全部2幂导子、每个真实lobe，ordinary moment行在C(n)上的求值是忠实的。这个结论比§4固定振幅强，但它依赖整个周期向量和同一Mellin对象的识别，不能由非零polynomial的单点值推出。

## 7. 仍未处理circle-dual tensor与原bad群

§6不自动证明ordinary周期与指定圈dual解的乘积求值仍忠实：tensor可能有额外代数关系，joint difference-Galois作用也未证明是两个群的直积。

它也不处理不同a、不同lobe同E群之间的线性组合，或原radial Ext在特定bad cyclic quotient上的像。不能只因Ind(V)有一个循环周期，就宣称原primitive的整个tensor周期也循环。

因此本稿为实际lobe quotient提供一个全无限族忠实性定理，保留真正剩余的tensor/relative问题，不把它升级成原period独立性或全部bad滤波成功/失败。
