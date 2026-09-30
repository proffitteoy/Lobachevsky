# 同一素数全部层优化与预算下界的独立审定

相关：[真实半周期接口](ANTIPERIODIC_RESIDUAL_INTERFACE_ZH.md)/[审定](ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md)、[全 odd 预算](RESIDUAL_ODD_BUDGET_ZH.md)/[审定](RESIDUAL_ODD_BUDGET_REVIEW_ZH.md)、[同 p 全层优化](RESIDUAL_ALL_LEVEL_GCD_ZH.md)/[审定](RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md)。

2026-09-30。审定 [RESIDUAL_ALL_LEVEL_GCD_ZH.md](RESIDUAL_ALL_LEVEL_GCD_ZH.md)。全文通过。结果只覆盖原粗 tail-floor 信息下的完整 termwise envelope，不覆盖真实 tail 额外赋值和最终求和消去。

## 1. 模型与文献

Sun 原式确为 Σ_ν min_I λ_(p^ν)，一般小于等于 min_IΣ_νλ_(p^ν)。正文没有把二者视为相等，也没有预设差值的规模。

核读 Grinberg–Petrov [arXiv:1909.01965v5](https://arxiv.org/pdf/1909.01965v5) 的 ultra triple 定义、p-adic 例子及 Theorems4.1–4.2：允许任意实点权、负距离，perimeter 是点权及两两距离之和。因此取权−w_p、距离−2v_p(i−j)准确对应最小外部权能量。v_p 的非阿基米德三角不等式翻号后正好给该 ultra 条件。原 Bhargava 论文只列元数据，不被冒充已读证明来源。

正文采用 A₀ 的精确 Pascal determinant，删去必为零的 i>U₀，恢复 surplus 内容；C_p 中含 V(J)，pair 项含两份 V(I)，阶乘和奇线性因子全部匹配原 Cauchy–Binet。qT 的唯一输入是−2floor(log_p(2i+1))，故 G_p^env 是该 envelope 的最优内容，而非真实各项 gcd。

## 2. 树递推与 greedy 的全参数依据

每一对不同叶的 v_p 距离等于其共享非根 residue 节点的数量，所以所有节点的 k(k−1) 成本总和恰为两份 pair valuation。取 p^H>U₀ 后叶均单点，叶层自身不再产生 pair 成本，递推(4.1)无重复计数。

叶边际序列只有一个有限项 w_p(i)，允许为负。若子节点边际非递减，固定总数的最小卷积由合并所有子边际并取最小前 k 项给出；由于各序列已排序，每个序列的被选项自动为前缀。再加 k(k−1) 的边际2(k−1)，仍保持非递减。

递归同时给可嵌套的最优叶集。在当前叶集上新增 i 的实际成本是 w_p(i)+2Σv_p(i−j)，等于沿其路径的全部边际。选最小新增成本就是上述子边际归并的下一项，因此每个前缀均最优。这直接证明正文 greedy 结论，不依赖穷举或有限扫描；同一固定 B,S,p 的 w_p 必须保留，不能改变 S 后仍声称原序列最优。

## 3. 同一个 I_top 控制完整优化

对每个 p，G_p^env≤E_p(I_top) 是最小值的定义。I_top 的 Pascal minor=1，V(I_top)=V(J)=F_S，故精确(5.1)包含2v_p(F_S)，并无额外行阶乘项；所有 prime-power 层已在同一个集合中同步满足。

求全部奇素数后，测试值正好是已审 BUDGET(2.3) 的右端。与旧多3行模型不同，精确 Pascal 已吸收其 surplus correction，不需要重新猜测 δ 的符号。由测试上界得到负号后的乐观预算下界，因此正文(5.2)保留已审 L(1/20)>0.20184182725。

这一步不需要估计 compatibility gain，更不要求它是小量；即使精确求出了整个 nested 优化，最小能量仍不能超过该共同测试值。合法正部预算与 optimistic 的差仍为 Σ[G_p^env−A_p]_+logp≥0。

所以这个结论确比逐层独立 min 的失败更强，但没有变成真实最小分母的下界。所有 sums 有限，p 大于全部阶乘/奇因子阈值后能量为零，不存在未求和的 prime 区间。

## 4. dyadic 层与余下机制

p=2 时 Π 和 Cauchy 分母是单位，粗模型只使用 qT 的2整性。Cauchy 两 Vandermonde 对任意集合给至少 C_S=S(S−1)+2v₂(F_S)，Pascal 整数性不会降低它；I_top 的 Pascal 值1和 V(I)=F_S使该模型下界准确达到。

这不说明真实 qT 都是2单位。它只证明当前信息不能再凭同步排序给第三份 v₂(F_S)。真实 tail 的联合约束，以及 Cauchy–Binet 项相加后的消去，是不同的额外输入，本文保持开放。

结论：exact Pascal、固定 V(J)、同 p 全部 prime powers、residue-tree 相容性及 weighted p-ordering，在保留相同粗 tail 赋值时仍不能使该显示证书趋负。无限参数算法与此范围内的预算失败均通过。

最终读回：正文仅更新审定状态及审稿链接，最终 SHA256：ccf57d7d9486c297e97f294cb57cc10932045bc73606f23ed9217868c65577b0。数学未变，全文通过并冻结。
