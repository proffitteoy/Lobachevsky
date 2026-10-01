# 交错 binomial tails 的实际 signed 渐近独立审读

2026-10-01。初审源 BISECTOR_ALTERNATING_BINOMIAL_TAIL_ZH.md，SHA256 6fb01254c9e57e27aca9ba0fc8ae410baa61a8b48d3bcc65c4550c6339ce5d01。解析证明及所述结论通过。唯一请求的明确化是沿用前置稿先清q固定有理分母的规范；否则对任意未清分母的有理q，显示清分母整数须另乘该固定因子。该明确化不改变任何渐近、局部消去或leading norm节约。

## 1. 同一原对象与有限处

交错tails仍为整数，c_j由相邻tail差定义，故Σc_j=1，period coefficient精确保持。符号(−1)^j不改变前置完整A step residue所需tail的p整除性，故所有good p上方素理想同时消去double-layer的结论沿用成立。

在q已经清成整数的前置规范下，原D_(n+d)清全部entries；整数线性组合没有新分母。减去各good p的一层仍是全prime合法显示格，log norm节约为h(n+d)+o(n+d)。若不改q而保留任意有理方向，须把其固定清分母因子保留在该显示整数中；这只改O(1)成本，不影响结论。

## 2. 根单位筛选与Beta积分逐项精确

N=L+3d。展开(1+αt)^(3d)，三个α³=−x的根之平均在k不为3倍数时为0，在k=3j时为(−x)^j。再用

L binom(3d,k)B(k+1,L)=binom(N,L+k)/binom(N,L)，

严格得到j=0,…,d的完整有限和。末项是(−x)^d/B，减去它恰恢复degree d−1的真实f_(n,d)。特别不是无限交错级数的无证重排或只在|δ³x|<1成立的geometric近似。

x=0时按三个根的重数或连续延拓，两边同为1。右式最终是实整数系数polynomial除B，没有引入新的算术系数域。所有L、N偏移和顶项binom(N,N)=1均核准。

## 3. 全区间domination，包括δ=2与x=0

设s=x^(1/3)≤lambda^(1/3)<1。对两个复根，|1+αt|²=1+st+s²t²≥1；d/n≤2给

(1−t)|1+αt|^(d/n)≤(1−t)(1+st+s²t²)
=1−(1−s)t−s(1−s)t²−s²t³≤e^(−(1−lambda^(1/3))t)。

该gap严格为正，原因是固定lambda<1；即使d/n=2也不退化。对负实根，1−st≥1−lambda^(1/3)>0，直接用|1−st|≤1得到相同或更强界。故整个闭区间[0,lambda]上积分被e^(−3nc t)统一支配，c=1−lambda^(1/3)>0。

乘L/3并求三个根后为O(1)，最后减去的顶项至多1/B。所得sup界不需要在x=0选解析cube-root支；这正是后面处理低端分布所需的全区间控制。常数可依赖固定lambda，不声称在lambda趋1时仍一致。

## 4. endpoint邻域的固定阶导数确可控

固定0<a<lambda后，三个α(x)在[a,lambda]可各自取解析支，所有固定阶导数有界。对x求k阶导数，被积式由有限个项组成，包含falling factorial (3d)_j、t^j、(1+αt)^(3d−j)及有界的α导数，j≤k。

两个复根的|1+αt|≥1，负实根的|1+αt|≥1−lambda^(1/3)>0，所以这些导数没有未控制的分母。除去至多固定j阶后，以上(Dom)至多乘固定常数；(3d)_j t^j≤C_k(nt)^j。

代换t=y/(3n)，所有固定阶导数均由C_k(1+y)^k e^(−c y)控制，独立于n和d/n∈[1/2,2]。因此可以逐阶微分并用dominated convergence，得到在[a,lambda]每个固定C^k范数中的收敛。积分上限3n趋无穷的尾也被同一个指数majorant控制。

极限是(1/3)Σ_(α³=−x)(1−delta α)^−1。其分母实部在复根上至少1−lambda^(1/3)>0，在负根上更大，故δ=1/2、2均合法。有限根平均恒等式给1/(1+delta³x)。顶项及其固定阶导数受poly(n)lambda^(d−k)/B控制，指数趋0。

## 5. 与真正order≤2 signed分布配对的合法性

实际bisector矩由已审有限阶分布T_q给出；已审最高端密度定理保证在lambda左邻域是正解析w(x)dx、w(lambda)>0，且没有隐藏端点delta或delta导数。其它地方仍允许signed或order2结构，不能当成全局正measure。

用固定smooth cutoff分解出最高端密度，剩余分布support在[0,a]，其中a<lambda固定。f_(n,d)是真正degree≤d−1=O(n)的polynomial，全区间sup为O(1)。Markov于是给其k阶导数O(n^(2k))，k固定；乘上x^n(x−1)后，在低support附近仍至多poly(n)a^n（需要时把a略增而保持a<lambda）。所以低端order≤2分布的贡献相对于lambda^n/n指数小。此估计在乘回B后仍相对主项指数小，因为同一B同时出现于两者。

在最高端，局部一致收敛使(x−1)f_(n,d)(x)趋于(x−1)/(1+delta³x)。固定正解析密度的endpoint Laplace给

⟨T_q,x^n(x−1)f_(n,d)⟩/J_n → (lambda−1)/(1+delta³lambda)。

分母严格正，分子严格负，不存在此principal项的signed抵消。这个论证没有仅凭pointwise limit与抽象分布交换极限：低端用了全局Markov，最高端用了实际密度及局部一致收敛。

## 6. 真实误差、正负号及全参数指数

summation by parts仍是同一对象的精确式F=J_n+B⟨T_q,x^n(x−1)f_(n,d)⟩。B指数增长，故前项J_n相对后项可忽略，得到正文完整渐近

F∼−(1−lambda)B J_n/(1+delta³lambda)。

整体sign规范后C>0，因此F最终严格为负。distinct rates保证每个固定非零原q都有该唯一最高端；证明不要求B₁(q)非零，后者只用于算术窗口的原unit首层。也不容许q随n变化。

Stirling的binomial率仍为3[(1+delta)log(1+delta)−delta logdelta]。最小允许δ=1/2，最小lambda=1/16时，净率仍为(1/2)log(3⁹/2¹⁴)>0。因此正文是精确正指数limit，而非一次数值观察、粗upper bound或有限参数扫描。

结论仅排除这个具体三步binomial-tail的交错版本。它不证明一般signed tails都失败，也不否认该family已获得真实moving-prime分母节约。两种现象在同一实际对象上同时成立，原主猜想仍未解决。

## 7. 规范明确化终版读回

作者仅在§1首句明确“先清固定有理分母，固定非零整数原方向q”。对终源精确反替换该单句后，SHA256恢复初审6fb01254c9e57e27aca9ba0fc8ae410baa61a8b48d3bcc65c4550c6339ce5d01，确认其它数学字节不变。终源SHA256为d4ee23ae88f32f86efb7bf6f470ae1d9deff1953fbe87f456154e1c59f2fd916。唯一规范明确化已完成；最终全部通过。
