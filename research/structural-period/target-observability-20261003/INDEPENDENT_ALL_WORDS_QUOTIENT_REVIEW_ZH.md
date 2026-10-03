# 全字词半投影观测与原周期泛函：独立代数复核

2026-10-03。复核结论：以下全字词盲性命题成立，但必须保留原代数Taylor规范化的边界；它不是对原允许有理q的反例。

## 1. 不变齐次子模与半投影

令V为完整有源连接在同一固定普通基点的解空间，在公开完整核心实现中，H为所有source、source常数及source驱动的Euler链坐标为零的完整齐次moment子空间。若另加入由moment驱动的scalar-restoration inverse-Euler坐标，则这些坐标属于H的齐次扩张，不能强制它们为零；必须保留完整source-free子模。公开连接是上三角扩张，无moment到source反馈，故对所有闭路γ，ρ(γ)H=H。

齐次moment连接及必要的source-free scalar-restoration Euler扩张均在1/16普通。因此任何经固定stem返回基点的16局部单绕T16在H上恒等。设E=(I−T16)/2，则E|H=0。

这两条是结构恒等式，不需要有限维数统计、有限样本、T0轨道截断或原周期为零的假设。

## 2. 全部内外字词都不恢复被删除的lift

对任意两个基点闭路字词u,w及任意固定线性行ell_i，定义

D_(i,u,w)(v)=ell_i ρ(u) E ρ(w) v。

若h∈H，则ρ(w)h∈H，故Eρ(w)h=0，从而D_(i,u,w)(h)=0。这证明每个D都唯一地通过商映射V→V/H分解。

所以不仅有限字词目录，而是全部字词、包含任意T0绕行、任意长度的整个观测族，都满足

D_(i,u,w)(a+t b)=D_(i,u,w)(a)，b∈H，t∈C。

由这些观测值构成的任何进一步函数也对该平移不变。外层ρ(u)不能恢复E已经删除的信息，内层ρ(w)不能把H中的信息推出H。

## 3. 原周期泛函确实变化

在公开原始目标分解g=a+Ξ_id(q)b中，b∈H。对固定B stem，已知原g在B普通、b有非零B坏分量，且规范scalar restoration不消灭该模式。因此ell_B(b)≠0并有

0=ell_B(g)=ell_B(a)+Ξ_id(q)ell_B(b)，
Ξ_id(q)=−ell_B(a)/ell_B(b)。

定义线性泛函P(v)=−ell_B(v)/ell_B(b)。则对每个t∈C，

P(a+t b)=P(a)−t。

所有半投影字词观测在该仿射线恒定，而P在该线上非恒定，且唯一的P=0点对应t=P(a)。因而P及“P=0”这一判定不能作为仅依赖该完整观测族的函数，在整个仿射lift族上定义。

## 4. 不可扩大为原算术问题的否定

原a不是任意lift：它由指定的实际代数Taylor系数、边界和原q唯一固定。任意复t的a+t b未必仍属于这些允许对象。故第3节不构成原猜想的反例，也不排除利用以下额外数据的证明：原Taylor规范化、实际整数词约束、所有嵌入、真实分母理想、或直接ell_B(a)。

即使a,b的Taylor系数均在固定数域K中，t∈K的平移保持K系数，也仍改变原指定规范化；“系数属于K”比“等于原构造规定的系数”弱。不能用这一事实抹去规范化。

若仅要求在该K仿射lift族中选出B普通translate，唯一参数是t=P(a)=Ξ。它属于K当且仅当Ξ属于K；因此该选择已经含有待证明的算术内容，不能把它作为免费的解析规范选择。

## 5. 与有限Fourier盲区的互补

全字词命题对全部字词成立，但比较的是同一商类的不同lift，必须保留第4节的原对象限制。另文的固定有限Fourier目录命题比较的是原指定实际有理方向，给出明确维数无界的有理盲区，但其路径目录必须固定有限，不能据此声称所有随M增长的字词仍有共同cutoff。

两种量词不同，应分别使用；不能把它们拼成未经证明的更强“不可能定理”。

## 来源边界

来源固定为公开提交a6de667a7dd06689197857a694dc3715f52d077e：

- global-transport-20261002/lobachevsky-exact-coupling-20261002/LOCAL_TO_GLOBAL_GAP.md §§1,4：g=a+Ξb与半投影边界
- global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md §§6–8：实际完整三角扩张、齐次子模及scalar restoration范围
- global-transport-20261002/lobachevsky-actual-saddle-transport-20261002/ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md §8.2：restored(hhat_B)=−M^(2d)u_B^(d−2)t²/2+O(t³)，系数非零

本复核接受这些已公开原目标输入，不重新把历史ray解析引理升级为新证书；新结论是上述完全展开的线性代数推论。
