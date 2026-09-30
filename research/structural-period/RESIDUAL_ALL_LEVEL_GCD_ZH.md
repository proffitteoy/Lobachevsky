# 同一 p 的全部层：weighted p-ordering 精确模型与该修改的边界

相关：[真实半周期接口](ANTIPERIODIC_RESIDUAL_INTERFACE_ZH.md)/[审定](ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md)、[全 odd 预算](RESIDUAL_ODD_BUDGET_ZH.md)/[审定](RESIDUAL_ODD_BUDGET_REVIEW_ZH.md)、[同 p 全层优化](RESIDUAL_ALL_LEVEL_GCD_ZH.md)/[审定](RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md)。

2026-09-30。状态：已经独立逐式审读通过，见 [RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md](RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md)。对应同一个 Catalan 固定 minor A₀={0,…,S−1}。

## 0. 结论

Sun 的原预算确实先按 p^ν 分别取 min，再相加；它没有同时要求各层最小集合来自同一个 I。完整 all-level 优化是一棵 p-adic residue tree 上的凸 occupancy 问题，也可视作带外部权的 p-ordering，能给无有限扫描假设的精确算法。

不过这一层修改已经可以严格关闭：即使恢复固定 V(J)、使用 A₀ 的精确 Pascal determinant、并把所有 p^ν 完全同步优化，只要仍使用原文的粗 tail 赋值下界，其显示预算依然满足 RESIDUAL_ODD_BUDGET_ZH.md 的正下界

liminf K_opt,all / B² ≥ L(1/20)>0.20184182725。

原因不是猜测“compatibility gain 很小”，而是同一个 I_top 同时上界完整优化所得的最小能量。故无需估计 gain 本身，就能证明它不足以令该证书衰减。

这个结果不覆盖真实 tail 赋值比粗下界多出的内容，也不覆盖不同 Cauchy–Binet 项相加后的 p-adic 消去。后二者仍是真正不同的未解机制。

## 1. 一手来源与准确范围

已读 Grinberg–Petrov, *A greedoid and a matroid inspired by Bhargava's p-orderings*, [arXiv:1909.01965v5](https://arxiv.org/pdf/1909.01965)，重点 pp. 3–5 的允许负距离/任意点权的 ultra triple、Example 2.5，以及 pp. 13–16 Theorems 4.1–4.2 的 greedy 最大周长证明。该论文 §9 明确连接 Bhargava 的 p-orderings；本问题取距离 −2v_p(i−j)、点权为外部代价的相反数。

这支持 greedy 最优性，而不自动给大 B 的能量渐近。下面另给 residue-tree 的直接递推证明，并用一个全层共同测试集导出所需极限下界。

原始 Bhargava 论文元数据：[P-orderings and polynomial functions on arbitrary subsets of Dedekind rings, 1997](https://doi.org/10.1515/crll.1997.490.101)。没有把未读取的原文内容当作这里的证明依据。

## 2. 原式确实是分层独立优化

Sun pp. 9–10 定义 m_(p^ν)=min_I λ_(p^ν)(I)，随后使用
\[
\min_I\sum_{\nu}\lambda_{p^\nu}(I)\ \ge\ \sum_{\nu}\min_I\lambda_{p^\nu}(I).
\tag{2.1}
\]
因此不能把原预算描述为已经做了完整 all-level 优化。是否严格大于，依赖参数和 p；本篇不凭直觉假设 strict gain 必然存在或有 B² 规模。

对于 A₀，可直接使用精确连续 Pascal 公式，删去必为零的索引 i>U₀=2B+S−1，并把原来 Ψ_A 的 surplus 因子全部恢复。以下从一开始就用这个最强的精确 Pascal 版本。

## 3. 同一个 p 的完整外部权能量

固定奇素数 p。设 E={0,…,U₀}，并记
\[
f_p(i)=2\lfloor\log_p(2i+1)\rfloor.
\]
这里约定 log_p(1)=0。它只是 qT_(i+1) 的原粗负赋值预算：v_p(qT_(i+1))≥−f_p(i)。

定义固定常数和点权
\[
C_p=v_p(F_S)+\sum_{a=0}^{S-1}v_p((2B+a)!),
\]
\[
w_p(i)=v_p(\Pi_i)-\sum_{j=1}^Sv_p(2(i+j)+1)
-v_p(i!)-v_p((U_0-i)!)-f_p(i).
\tag{3.1}
\]
则每个非零 Cauchy–Binet 项的原粗 tail 证书可以完整写成
\[
\mathcal E_p(I)=C_p+\sum_{i\in I}w_p(i)
+2\sum_{i<i',\ i,i'\in I}v_p(i'-i),\qquad |I|=S.
\tag{3.2}
\]
固定 V(J)、两份 V(I)、Pascal 的所有阶乘和全部 p^ν 均已包含。令
\[
G_p^{\rm env}=\min_{I\subset E,\ |I|=S}\mathcal E_p(I).
\tag{3.3}
\]
这是**在原 tail-floor envelope 下的完整最优公内容下界**，不是已经算出真实 terms 的 gcd。若 qT_(i+1) 有额外正赋值，它不在 (3.1) 中。

## 4. 全层精确树递推与 weighted p-ordering

取 H 使 p^H>U₀。把 E 按模 p、p²、…、p^H 分层，每个节点是一类非空 residue class；叶是单个整数。

对于每个非根节点 v，若选择其中 k 个叶，该层的 pair 成本是
\[
2\binom{k}{2}=k(k-1).
\]
因为
\[
2\sum_{i<i'}v_p(i'-i)=
2\sum_{\nu\ge1}\sum_{r\bmod p^\nu}\binom{n_{\nu,r}(I)}2,
\]
所以树模型与 (3.2) 完全相等，跨层相容性自动由同一叶选择满足。

对叶 i，设 F_i(0)=0、F_i(1)=w_p(i)，其它 cardinality 为 +∞。对非根内部节点 v，
\[
F_v(k)=k(k-1)+\min_{\sum_c k_c=k}\sum_{c\text{ child of }v}F_c(k_c).
\tag{4.1}
\]
根节点不加 k(k−1)。最后 G_p^env=C_p+F_root(S)。

### 为什么不用穷举所有 subsets

每个 F_v 的边际差 F_v(k)−F_v(k−1) 非递减。叶显然成立。若子节点均如此，min-convolution 的边际差是所有子节点边际差序列的有序归并；再加根内成本的边际差 2(k−1)，仍非递减。因此可以从叶向上只归并有序边际序列，完整求出全部 k≤S 的精确最小值。

等价地，依次选取尚未选过、使
\[
w_p(i)+2\sum_{j\text{ already chosen}}v_p(i-j)
\tag{4.2}
\]
最小的 i，得到的每个前缀都是该固定外部权模型下、相应 cardinality 的最小能量集合。这里 w_p 依赖原定 B,S,p；不声称当 S 改变外部权后还能沿用同一个顺序。

这个结论也直接对应 Grinberg–Petrov 的 ultra triple：取 weight=−w_p、distance=−2v_p(i−j)，最小能量就是最大周长。允许负距离和负点权，所以不能错误地因 w_p 变号而拒用该定理。

这一构造是全参数精确算法和结构定理；本篇没有运行参数扫描，也没有从有限表推渐近。

## 5. 完整 all-level 优化仍不能救该显示证书

无论 (4.1) 得到哪个最小集合，固定测试集
\[
I_{\rm top}=\{2B,\ldots,2B+S-1\}
\]
都给 G_p^env≤E_p(I_top)。该测试集的 Pascal minor=1、V(I_top)=V(J)=F_S，因此对每个奇素数有精确值
\[
\mathcal E_p(I_{\rm top})=
2v_p(F_S)+\sum_{i\in I_{\rm top}}v_p(\Pi_i)
-\sum_{i\in I_{\rm top}}\sum_{j=1}^Sv_p(2(i+j)+1)
-2\sum_{i\in I_{\rm top}}\lfloor\log_p(2i+1)\rfloor.
\tag{5.1}
\]
这里同一个 I_top 已经同时用于所有层，故没有任何跨层相容性缺口。

求全部 odd primes 后，右端正是 RESIDUAL_ODD_BUDGET_ZH.md (2.3) 的右端。于是用 G_p^env 取代旧的 v_p(F_S)+Σνm_(p^ν)，所得 optimistic primitive budget 仍满足该文 (2.4)，从而
\[
\boxed{\liminf_{B\to\infty,\ S=\lfloor B/20\rfloor}
\frac{\log|m_{B,S}|-C_S\log2-\sum_{p\text{ odd}}G_p^{\rm env}\log p}{B^2}
\ge L(1/20)>0.20184182725.}
\tag{5.2}
\]
合法分母上界须取正部；与该文 (1.5) 相同，正部只会增大这个显示预算。

因此这不只是排除原来的“各层 min 单独相加”：它排除了在**同样粗 tail 赋值信息**下，通过 exact Pascal、固定 V(J)、全部 prime powers 的 nested 相容性和 weighted p-ordering 所能达到的完整 termwise envelope 优化。

## 6. 2 部的最优性也要限定模型

对 p=2，Π_i 和 Cauchy 分母均为奇数，qT_(i+1) 只用其 2 整性。此前 Cauchy determinant 证明所有项至少含

C_S=S(S−1)+2v₂(F_S)。

在 I_top，Pascal minor=1，Cauchy numerator恰为2^{S(S−1)}F_S²，因此这个粗模型的最小2-adic成本恰等于C_S。

这不证明真实 qT_(i+1) 都是2单位；它只证明，在不增加 tail 自身赋值信息时，重排/同步所有 dyadic 层不能额外提供 B² 规模的内容。不能无根据再加一份 v₂(F_S)。

## 7. 留下的两条不同道路

1. 改善真实 tail 的赋值：利用 qT_i+qT_(i+1)=q/(2i+1)²、有限部分和模 p 的结构、或者多个 i 的统一约束，证明超过 floor envelope 的 B² 规模内容。单点下界的改善和跨层兼容性是不同机制
2. 证明真实求和后的消去：即使各项最小赋值已精确知道，Cauchy–Binet 项之和还可能整体提高赋值。这不是 termwise gcd，weighted p-ordering 本身不计算这种 cancellation

本篇关闭的是只改变分层优化次序这一修改。它没有关闭真正 numerator/gcd 的全部可能，也未证明任何无理性结论。
