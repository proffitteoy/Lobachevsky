# 真实 Catalan tail 的比例大素数赋值：额外内容的位置限制

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。状态：已经独立逐式审读通过，见 [RESIDUAL_TRUE_TAIL_LARGE_PRIMES_REVIEW_ZH.md](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_REVIEW_ZH.md)。这里始终在反设 G=a/q、a,q互素正整数下工作，q固定。只讨论真实 Cauchy–Binet 项的公赋值，不讨论求和后的额外 p-adic 消去。

## 0. 结论

对每个固定 ε>0、全部充分大的 B，若 i≤U₀=2B+S−1、S≤B/20、p≥εB 为奇素数且 p≤2i+1，则

v_p(qT_(i+1))=−2。

因此，原来的 tail-floor 下界在比例大素数的所有真实极点处都是精确的，不存在额外单点赋值可回收。对 p>4B，还能用相邻 tail 递推选择一个全项最优集合，得到真实 termwise gcd 的外侧精确式。

于是任何相对于 I_top 全层测试账本的正 B² 规模额外 termwise 内容，必须集中在 p=o(B) 的区域，或来自其它尚未控制的机制。**不能因此声称 p=o(B) 的总贡献就是 o(B²)**；小素数上的集中质量仍可能很大。求和后的消去另不在此结论内。

## 1. 全参数极点赋值引理

固定 ε>0。取整数 K_ε≥5/ε，令
\[
D_\varepsilon=\prod_{1\le l\le K_\varepsilon,\ l\text{ odd}}l.
\]
当 B 足够大，使 p≥εB 保证 p∤q、p>D_ε²、p²>2U₀+1 时，结论适用于所有相关 i,p。

由真实尾恒等式
\[
qT_{i+1}=(-1)^{i+1}\left(a-q\sum_{k=0}^{i}\frac{(-1)^k}{(2k+1)^2}\right).
\tag{1.1}
\]
若 p≤2i+1，而 p²>2i+1，则乘 p² 后模 p，所有 p 不整除 2k+1 的项消失，只剩 2k+1=lp、l奇数。它们的符号满足
\[
(-1)^{(lp-1)/2}=(-1)^{(p-1)/2}(-1)^{(l-1)/2}.
\]
因此
\[
p^2qT_{i+1}\equiv
(-1)^{i+(p-1)/2}q
\sum_{1\le l\le(2i+1)/p,\ l\text{ odd}}
\frac{(-1)^{(l-1)/2}}{l^2}\pmod p.
\tag{1.2}
\]
上界 (2i+1)/p≤K_ε。有限交错和 A_L=1−1/3²+1/5²−… 是严格正有理数，且不超过1；其分母整除D_ε²，故 A_LD_ε² 是介于1和D_ε²之间的正整数。p>D_ε²保证它非零mod p。于是 p²qT_(i+1) 是p单位，精确得到
\[
\boxed{v_p(qT_{i+1})=-2.}
\tag{1.3}
\]
这是所有充分大 B 的证明；显式阈值虽很粗，却不需要查看或猜测任何参数表。

## 2. I_top 在全部比例极点区间取等

取 I_top={2B,…,2B+S−1}。对 εB≤p≤4B（B充分大），每个 i∈I_top 都满足 p≤2i+1。因此 (1.3) 同时应用，真实每项的 tail 赋值恰等于原 floor envelope 的−2。

又 p²>2U₀+1，所以 tail 没有更高 p 次层。Pascal/Cauchy/Π 的所有赋值仍按精确整数表达式计算，不受本 lemma 近似。

令 g_p^term=min_I v_p(Ξ_I) 是真实非零 Cauchy–Binet 项的最小赋值。则本区间有
\[
g_p^{\rm term}\le v_p(\Xi_{I_{\rm top}})
=\mathcal E_p(I_{\rm top}),
\tag{2.1}
\]
其中 E_p 是 RESIDUAL_ALL_LEVEL_GCD_ZH.md (5.1) 的完整粗模型测试值。这里只使用一个真实项上界最小值，没有声称 I_top 就是最小集合。

## 3. p>4B 的真实外侧 termwise 最小值

设 p>4B 为奇素数，B充分大使 p∤q。因为 p>U₀，全部 Pascal 阶乘和 V(I) 均是p单位。令
\[
h=(p-1)/2,\qquad n_p=\max(0,U_0-h+1).
\]
对 i≥h，p≤2i+1；其 Π 和 Cauchy 分母里没有p的倍数：相应奇数介于p和3p之间且不等于p。由 §1（例如取ε=4），真实 tail 赋值为−2。

对 i<h，tail 的有限部分和分母是p单位，所以 v_p(qT_(i+1))≥0。若 Π 或 Cauchy 分母中出现p，由S≤B，Cauchy的一次p因子由Π中同一个因子的平方覆盖，净代价≥0。因此每个项至少有
\[
v_p(\Xi_I)\ge-2\min(S,n_p).
\tag{3.1}
\]

### 这个下界可以由同一个项达到

选取 min(S,n_p) 个高端 i≥h。其每点代价是−2。若还缺点，在
\[
0\le i\le\min(U_0,h-B-1)
\]
内补齐：这里全部 Π 和 Cauchy 分母均小于p，故p整单位。这个低端区间至少有 B 个点。

相邻递推
\[
qT_{i+1}+qT_{i+2}=\frac q{(2i+3)^2}
\tag{3.2}
\]
右端在相应低端配对中是p单位，且两尾都p整。因此每个相邻 pair 至少含一个p单位 tail。低端至少提供⌊B/2⌋≥S个可用点。任取足够多点补齐后，由p>U₀，所有新 Vandermonde 和 Pascal 因子仍是p单位。

于是
\[
\boxed{g_p^{\rm term}=-2\min(S,n_p),\qquad p>4B,}
\tag{3.3}
\]
包括 p>2U₀+1 时 g_p^term=0。此式是最小项的精确赋值；总和的赋值可以更大，本篇没有把二者等同。

## 4. 对可回收内容的准确限制

结合 §§2–3，对每个固定ε>0和充分大B，所有p≥εB都满足
\[
g_p^{\rm term}\le\mathcal E_p(I_{\rm top}).
\tag{4.1}
\]
p>4B时，原粗模型本身对每个I已满足(3.1)，故其I_top值不小于(3.3)。

因此如果真实 termwise gcd 相对全层 I_top 测试账本增加了正二次主量，这个增加不能来自任何固定比例区间p≥εB；它必须集中到随着B增大而相对变小的素数。极限顺序必须保留：先固定ε，后B→∞；没有给可交换ε→0的统一可积界。

另外，v_p(Σ_IΞ_I)−min_Iv_p(Ξ_I) 的求和消去完全可能发生在比例大素数区间，§1的单点非消去不排除它。这是下一种机制，不能拿本报告关闭。
