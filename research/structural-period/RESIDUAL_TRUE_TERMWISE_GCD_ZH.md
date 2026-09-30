# 真实 termwise gcd 的全素数上界：好前缀块避零与剩余求和消去

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。状态：已经独立逐式审读通过，见 [RESIDUAL_TRUE_TERMWISE_GCD_REVIEW_ZH.md](RESIDUAL_TRUE_TERMWISE_GCD_REVIEW_ZH.md)。此篇不再只用 tail-floor envelope，而处理反设 G=a/q 下真实 Cauchy–Binet 项的 gcd。a,q 固定、互素；始终是同一个 A₀={0,…,S−1}，S=⌊B/20⌋。

## 0. 主结论与精确边界

设 q^S m_(B,S)=Σ_IΞ_I 为同一实际 Cauchy–Binet 展开，g_p=min_Iv_p(Ξ_I)，Γ_B=∏_p p^{g_p} 为所有项生成的正有理 gcd。则 Z_B=q^Sm_(B,S)/Γ_B 是非零整数。

本篇给出候选全参数证明
\[
\boxed{\liminf_{B\to\infty}\frac{\log|Z_B|}{B^2}
\ge L(1/20)-\frac{\log2}{400}>0.2001.}
\tag{0.1}
\]
这里 L 是已独审 RESIDUAL_ODD_BUDGET_ZH.md 中严格介于0.20184182725与0.20184182726之间的常数。因而，即使知道所有真实 terms 的最佳 gcd，而不利用最终求和之后的新消去，也不能使此展开的 primitive 整数趋零。

该结论不界定 v_p(Σ_IΞ_I)−min_Iv_p(Ξ_I)；最后这项 p-adic 求和消去仍可能给 B² 规模内容。更不因此推出 G 有理或否定其它构造。

小素数没有被直接丢成 o(B²)：下面对每个 p≤B 显式构造避开高赋值的完整 residue blocks，保持 Vandermonde 的全部层最低值，然后先固定ε、后取B→∞，最后ε→0。

## 1. 真实项及固定测试账本

记 U₀=2B+S−1、X=2U₀+1。非零 terms 只需 I⊂{0,…,U₀}、|I|=S。对奇素数 p，由精确 Pascal–Cauchy 公式，
\[
v_p(\Xi_I)=C_p+2v_p(V(I))+\sum_{i\in I}b_p(i)
+\sum_{i\in I}v_p(qT_{i+1}),
\tag{1.1}
\]
\[
C_p=v_p(F_S)+\sum_{a=0}^{S-1}v_p((2B+a)!),
\]
\[
b_p(i)=v_p(\Pi_i)-\sum_{j=1}^Sv_p(2(i+j)+1)
-v_p(i!)-v_p((U_0-i)!).
\tag{1.2}
\]
I_top={2B,…,2B+S−1}。用粗 tail-floor 代替其真实 tail，记
\[
E_p^{\rm top}=C_p+2v_p(F_S)+\sum_{i\in I_{\rm top}}b_p(i)
-2\sum_{i\in I_{\rm top}}\lfloor\log_p(2i+1)\rfloor.
\tag{1.3}
\]
这个值等于 RESIDUAL_ODD_BUDGET_ZH.md (2.3) 中的逐素数测试量；本篇将证明真实 g_p 在全部奇素数上的和不超过其主二次量。

## 2. 好前缀块：真实 tail 的单位层

固定奇素数 p。对奇数 1≤m≤p−2，定义
\[
A_m=\sum_{1\le l\le m,\ l\text{ odd}}\frac{(-1)^{(l-1)/2}}{l^2}\in\mathbb Z_{(p)}.
\]
A₁=1，而相邻 odd m 有
\[
A_{m+2}-A_m=\frac{(-1)^{(m+1)/2}}{(m+2)^2}\in\mathbb Z_{(p)}^\times.
\tag{2.1}
\]
故连续两个 odd 前缀不可能都为零mod p。前 J 个 odd 前缀中至少 J/2 个是p单位，称为“好前缀”。

若 k≥1、m为好odd前缀，则整个整数区间
\[
I_{m,k}=\left\{\frac{mp^k-1}2,\ldots,\frac{(m+2)p^k-3}2\right\}
\tag{2.2}
\]
有恰好 p^k 个点，且对每个 i∈I_(m,k)，2i+1介于mp^k和(m+2)p^k之间，不超过2i+1的最高p幂为p^k。剥去所有含p^k的分母后，最高层的有限和恰是A_m，因为floor((2i+1)/p^k)为m或m+1，而m+1为偶数。

设 s_p=v_p(q)。若2k>s_p，则
\[
\boxed{v_p(qT_{i+1})=s_p-2k\quad(i\in I_{m,k}).}
\tag{2.3}
\]
证明：由 qT_(i+1)=±(a−qΣ_{l≤2i+1,odd}χ₄(l)/l²)，最高层是
qχ₄(p)^k p^(−2k)A_m，赋值s_p−2k；其余分母层赋值至少s_p−2k+2，而a的赋值非负。当2k>s_p时最高层不会与a相消。

每个块 I_(m,k) 是一个完整的 mod p^k residue block。不同odd m对应的块起点模p^k相同，块平移量是((m−1)/2)p^k。

## 3. 对每个 p≤B 都有足够多的好块

设 e=⌊log_pX⌋、z=X/p^e∈[1,p)。由于X≥4B+1，当p≤B且e=1时，z>4。

### 情形一：z≥4

取k=e。所有odd m=1,3,…,2J−1，其中J=⌊(z−1)/2⌋，对应的完整块均位于{0,…,U₀}。好块至少J/2个，总容量至少
\[
\frac J2p^e\ge\frac{z-3}{4}p^e\ge\frac X{16}.
\tag{3.1}
\]

### 情形二：z<4

此时e≥2，取k=e−1。取全部odd m≤p−2，完整块均位于2i+1<p^e≤X的范围。好块总容量至少
\[
\frac{p-1}{4}p^{e-1}\ge\frac{p^e}6>\frac X{24}.
\tag{3.2}
\]

因此总能取k∈{e−1,e}、k≥1，使好块并集容量至少X/24>B/6>S。对于有限个p|q，B充分大后还同时保证2k>s_p；其它素数自动满足。

## 4. 避零同时保持全部 Vandermonde 层最小

设选出的好块有J′个，每块长度p^k。它们提供每个mod p^k residue恰J′个点。可从中选S点，使每个mod p^k类占位为⌊S/p^k⌋或⌈S/p^k⌉，额外点的residue取一个连续循环区间。于是对每个ν≤k，mod p^ν的占位均衡。

这些块的平移指标属于{0,…,(p−3)/2}。同一mod p^k residue在不同块中的两点，其差是p^k乘一个非零、绝对值<p的整数；因此赋值恰k，没有ν>k层碰撞。又S≤J′p^k<p^(k+1)，F_S在更高层也没有内容。

所以构造出的同一个集合I_p同时满足
\[
\boxed{v_p(V(I_p))=v_p(F_S),\qquad
v_p(qT_{i+1})=s_p-2k\quad\text{对全部 }i\in I_p.}
\tag{4.1}
\]
这一步没有将每个层的最小值用不同的集合拼合。它也没有假设“有限个解析零点”，而是直接用明确的单位前缀块。

## 5. 外部权变化的统一、可求和上界

对任意i,i′∈{0,…,U₀}，令L_p=⌊log_p(7B)⌋。有
\[
\boxed{|b_p(i)-b_p(i')|\le4L_p.}
\tag{5.1}
\]
原因：逐p^ν层，N_B计数仅在floor(B/p^ν)和ceil(B/p^ν)之间变化，所以Π的二次贡献变化≤2；N_S变化≤1；floor(i/p^ν)+floor((U₀−i)/p^ν)变化≤1。全部因子≤7B，超过L_p的层均为零。

I_p与I_top的两份Vandermonde赋值相同。I_top上每个最高层指数e_i≤e，而构造的k≥e−1，所以从(1.1)、(4.1)、(5.1)得到对每个奇p≤B的统一上界
\[
\boxed{g_p\le E_p^{\rm top}+4SL_p+S(s_p+2).}
\tag{5.2}
\]
仅要求B大到处理有限的p|q；q固定。

## 6. 比例大素数不需要这笔误差

固定ε>0。RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md §§1–3的初等最高极点证明给出：对全部充分大B，
\[
\boxed{g_p\le E_p^{\rm top}\qquad(p\ge\varepsilon B).}
\tag{6.1}
\]
简要复核：εB≤p≤4B时I_top中每点最高极点的有限交错和只有O_ε(1)项，是非零正有理数；大p不能整除其分子，因此每个真实tail赋值恰−2。p>4B时row factorial和Vandermonde均p单位，选高端极点点后，在低端用相邻tail和为p单位补齐，得到真实最小值−2min(S,max(0,U₀−(p−1)/2+1))。总和的赋值不在此结论内。

## 7. 小素数的完整求和：先ε后B，再ε→0

先固定0<ε<1，对p≤εB使用(5.2)，对其余素数用(6.1)。于是
\[
\sum_{p\text{ odd}}g_p\log p\le
\sum_{p\text{ odd}}E_p^{\rm top}\log p
+4S\sum_{p\le\varepsilon B}L_p\log p
+2S\vartheta(\varepsilon B)+S\log q.
\tag{7.1}
\]
其中θ(x)=Σ_{p≤x}logp。全部高次prime powers满足
\[
\sum_{p\le\varepsilon B}L_p\log p
\le\vartheta(\varepsilon B)+O(\sqrt B\log B),
\tag{7.2}
\]
因为ν≥2的总权可由Σ_{ν≥2}θ((7B)^(1/ν))控制。故
\[
\limsup\frac{\sum_{p\text{ odd}}(g_p-E_p^{\rm top})\log p}{B^2}
\le6\rho\varepsilon,
\quad\rho=1/20.
\]
ε任意，最终得到
\[
\boxed{\sum_{p\text{ odd}}g_p\log p
\le\sum_{p\text{ odd}}E_p^{\rm top}\log p+o(B^2).}
\tag{7.3}
\]
这才是经验证的uniform小p控制；没有从“每个固定p的误差小”直接交换无限求和与极限。

配合已审Selberg主项及BUDGET的(2.4)，对于原dyadic primitive normalization，真实全部odd termwise内容仍满足
\[
\liminf\frac{\log|m_{B,S}|-C_S\log2-\sum_{p\text{ odd}}g_p\log p}{B^2}
\ge L(1/20)>0.20184182725.
\tag{7.4}
\]

## 8. 即使优化真实 dyadic termwise 内容，仍严格为正

对p=2，所有tail均2整，故g₂≥C_S。若q偶，a奇，(1.1)中每个qT都是2单位；I_top给g₂=C_S。

若q奇，相邻tail的和是2单位，因此tail单位/非单位的奇偶状态交替。可在{0,…,U₀}的最后2S个点中选出S个unit-tail点，形成步长2的等差集合I₂。写K=S(S−1)/2，则
\[
v_2(V(I_2))=K+v_2(F_S).
\]
其Pascal minor的精确赋值由Legendre公式给
\[
v_2(\mathrm{Pascal}(I_2))=
 v_2(F_S)+\sum_{i\in I_2}[s_2(i)+s_2(U_0-i)]
-\sum_{a=0}^{S-1}s_2(2B+a)
\le v_2(F_S)+O(S\log B).
\]
因此
\[
\boxed{g_2-C_S\le K+v_2(F_S)+O(S\log B)
\le S^2+O(S\log B).}
\tag{8.1}
\]
这界的是一个真实项的赋值，因此上界方向正确；没有从“所有项至少含C_S”反推其最大可剥内容。

结合(7.4)，
\[
\liminf\frac{\log|m_{B,S}|-\sum_pg_p\log p}{B^2}
\ge L(1/20)-\frac{\log2}{400}>0.2001.
\tag{8.2}
\]
固定q的Slogq是O(B)，加入后即为(0.1)。精确常数区间证书见verify_true_gcd_constant.py。

## 9. 这一结论到底关闭了什么

Γ_B是真实各项的最大共同有理因子；先清分母再取整数gcd与这个定义等价。因此(0.1)排除了对同一展开仅靠“所有terms都共同含有”的因子得到衰减整数，不论这些因子来自外部权、所有p-adic层的相容性、真实tail numerator还是2部。

它没有界定最终相加后的新的gcd。若要在同一determinant机制继续取得整数矛盾，必须研究Σ_IΞ_I的额外p-adic消去，或更换辅助数、矩阵/归一化机制。该剩余困难与termwise gcd已严格分开。
