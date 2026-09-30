# Euler G₂ 与 Beukers ζ₂(2) 同对象识别的独立严审

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。审定 [RESIDUAL_G2_IDENTIFICATION_ZH.md](RESIDUAL_G2_IDENTIFICATION_ZH.md)，初始 SHA256：778bb40f0b8ac0df395cf08f49c39107a538bef40ee774841dac5cd806c678ff。全文通过：同一闭盘解析唯一性确将先前独立定义的 Euler G₂ 识别为 Beukers 规范的 ζ₂(2)。已知无理性随后可以用于排除固定有理 G=G₂；没有传递为实 Catalan 无理性或 residual determinant 赋值定理。

## 1. 原文与两个实际误印

已核 Beukers [2007-01-23 作者稿](https://webspace.science.uu.nl/~beuke106/padicL.pdf) 的引言定义、Corollary4.5、Proposition5.1、Theorem7.2、Corollary7.3及Appendix，并目视核对印刷第7、9页。

第7页 Cor4.5(4)确少1/2。由引言 Θ=R(x/2)−2R(x) 及 duplication 4R(x)=R(x/2)+R(x/2+1/2)，只能得到 Θ=[R(x/2)−R(x/2+1/2)]/2。该页证明的最后一句也支持这个修正。

第9页 Prop5.1(1)陈述为−8ζ₂(2)，但证明末行把−8(H₁+H₃)写成+8ζ₂(2)。Appendix明确定义ζ₂=H₁+H₃，故陈述负号正确。它们是PDF本身的印刷不一致，不是OCR推断。Cor4.5(3)的反周期函数方程则与定义一致。

另核[ICM作者稿](https://math.uchicago.edu/~fcale/papers/ICM.pdf) §5、式(5.9)–(5.11)。该下载稿实际署名 Calegari–Dimitrov–Tang，应完整列作者；真实/2-adic连接项差异按其原式保留。

## 2. 单一 Tate disk 的解析性

写c=1+2z，z在闭单位盘。每个(c+2l)^−1的几何展开系数趋零，且Gauss范数1，属于Q₂⟨z⟩。Euler第k项范数≤2^(1−v₂(k!))→0，所以整个E在同一个Tate代数内收敛，而非只在两个mod4子盘各自解析。

有限差分rhat及shift恒等式都是有理函数恒等式。用Gauss范数估计，望远镜端项rhat_m/2^m趋零，故E(c)+E(c+2)=c^−2在整盘成立。

Beukers系数t_n=(2^(n+1)−2)B_n在Z₂中：偶n≥2时两因子的赋值1和−1相消；t₁=−1，其余所列奇数项及n=0为0。因此Θ₂(c/2)各项的Gauss范数≤2^(−n−1)，也在同一个盘收敛。形式Laurent函数方程可合法代入；移位x+1对应c+2仍在盘内，所需二项式重展开绝对收敛于同一Tate范数。

F(c)=−Θ₂(c/2)/8于是满足与E完全同一的反周期方程。

## 3. 唯一性不是局部常数猜测

H=E−F满足H(c+2)=−H(c)、H(c+4)=H(c)。固定c₀，c₀+4·2^r是无穷多个不同零点，使H−H(c₀)在同一盘内有积聚。Strassmann定理适用于Q₂⟨z⟩，迫H为整个盘上的常数；反周期再迫该常数为0。

若只知连续性，χ₄(c)乘常数正是非零反周期解，不能如此推论。正文使用整个单一Tate盘，准确排除了这种自由度。

E(1)+E(3)=1，且旧定义G₂=1−J₀、J₀=E(3)，所以本篇E(1)确为原来同一个G₂，不是新选初值。

## 4. 规范、无理性和另一条核对

Appendix的Teichmüller规范为ω(1)=1、ω(3)=−1。R₂(a/4)=−16ω(a)^−1H₂(2,a,4)，结合正确的半差公式，给Θ₂(1/2)=−8(H₁+H₃)=−8ζ₂(2)。因此G₂=−Θ₂(1/2)/8=ζ₂(2)，并非奇character的零L函数。

Beukers Theorem7.2取a=1、F=p=2、r=1，其条件为2log2+1<4log2，即1<2log2。前提满足，故Θ₂(1/2)无理；Cor7.3也直接列ζ₂(2)无理。这里已经先证明同对象识别，才引用已知无理性。

Prop4.1在x=1/2的下降括号分母为(1/2)_(n+1)²=(1/4)(3/2)_n²，故−Θ₂(1/2)/8=(1/2)Σ(n!/(3/2)_n)²。ICM的D(0)=−(1/4)Σ同一项，且B(0)=0、A(0)=1，式(5.11)给G₂=−2D(0)，所有因子吻合。该超几何级数在实处并不收敛为同一个数；原ICM实连接另有π²C项，不能据此证明实G无理。

## 5. uniform shift 的精确赋值

有限迭代式的余项为q/2乘k≥m的Euler尾。所有shift t≥0的分母仍奇，故该尾的赋值统一≥v₂(q)−1+v₂(m!)。极限是(−1)^(t+1)(a−qG₂)。

已知G₂无理保证κ=v₂(a−qG₂)为有限整数。选择m₀使上述误差下界>κ，则对全部m≥m₀及全部t≥0，非阿基米德三角律给v₂(y_m^(t))=m+κ。阈值不依t，没有以逐个shift的收敛代替统一性。

这仅是单tail完整差分。原矩阵的period系数是整个有理矩阵A；一个标量参数不意味着A秩1。多项式权和增长维数后的A⁻¹R(G₂)、Smith因子及determinant消去仍需另审。正文已经保留这一准确边界，全文通过。

最终读回：正文仅修正ICM三作者署名并更新审定状态/引用，最终 SHA256：6ea88543b2d2f1e91694c099c871fc5669f56c117f4a509f319471bc15dc8534。数学未变，全文通过并冻结。
