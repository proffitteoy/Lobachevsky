# p² trace 障碍的小素数补充：独立复核

2026-10-01。结论：PASS，源稿无需修改。本补充单独审定，不改主文的冻结内容。

审查源：`EULER_EXCHANGE_P_SQUARE_SMALL_PRIME_EXTENSION_ZH.md`

源 SHA256：`38afa38f4bc89d6fcf05d8a3ec80bf838c5ef98f5641ce03177a0454ecc23ecc`

所接主文 SHA256：`3fe41b64acf6aeaa01be4f08626c512b7801eb4e89a241354d7a0f2d9c65735f`

主文独审文件：`EULER_EXCHANGE_P_SQUARE_TRACE_ALL_PARAMETER_OBSTRUCTION_REVIEW_ZH.md`，SHA256 `1a3d1217bd568e3a3af483b98f67854459a02eac332cde0de663587d4f2b0ad0`。

## 1. 小素数处完整必要行仍成立

主文局部平均、互素 tensor 固定空间与完整二次行只使用 p 为奇数。特别 S⁻¹、S⁻² 的下坐标为 −2、−4，在 p=3、5 仍非零；故 PK=0、PV=−v 没有改变。另一个被投影杀掉的向量模 p 为 (−3,−1)，其下坐标对所有 p 都非零。

因此修正后的必要行仍严格为

[(r−2)+σr(r+1)]v+2σDv=0。

小素数只影响随后 P S^(−s)K 的中间简化。

## 2. 同时投影消除额外项

S^(−s−1)v、S^(−s−2)v 的下坐标分别为 −3a、−5a。输入的 M-axis 标签 a 为 M-unit，所以通过 M-axis 投影分别要求 M|3、M|5；通过 p-local infinity fiber 则要求 p|3、p|5。由 p∤M，合起来分别等价于 pM|3、pM|5，均不可能，因为 pM≥15。

这一步不能仅检查某一个因子，但源稿恰好检查了同时通过两个因子的条件。因此 (I⊗A_M)P S^(−s)K=0 对 p=3、5 仍成立。V 中 −v 的项在 S^(−s) 后下坐标为 −1，直接被 p 投影杀掉。

主文 surviving congruence、R_(−4) 与 Q_r 的精确 M-axis 公式完全保留。

## 3. 全 weighted cycle 引理

按递增权重排序后，正负 r 都得到权重 w₀+jL，其中 w₀>0、L=pM；负 r 只将 p-cycle 的方向反转。对 n=qp+h，前 h 个周期位置含 q+1 项，其余含 q 项。直接求两个等差级数得到源稿 A_j、B_j 公式。

q≥1 时，两组各自严格递增，且 A₀−B_(p−1)=w₀+qL>0，故全部 p 个合并权重不同。q=0、h≥2 时，至少两个严格不同的正权重与至少一个零权重共存。两种情况都不可能“除一个基点外所有权重相等”。因此 centered vector 的和不与 t∞ 成比例。

主文的计数 h∈{(p−1)/2,(p+1)/2} 在这里继续成立：L≥15，故剩余长度中的 (L+1)/2 与 (L−3)/2 都严格在 0 与 L 之间。p=5 的 h 为 2 或 3，已经全部覆盖；p=3 仅剩 q=0、h=1。

## 4. p=3、单点支撑边界

3∤M 且 M 为奇数≥3，故 M≥5、N=9M≥45。任何额外完整 N 长度区间贡献三个 surviving indices，所以 n=1 只能出现在源稿所列最短正或负 lift 区间。若其中某个最短 lift 的 parity 不满足偶数要求，只会删去该情况，不会增加例外。

若唯一点为原基点 ∞，p² 条件与 M-axis 条件合起来恰是 N | (8ℓ+5)。因为 N 和 8ℓ+5 均为奇数，商 k 必为奇数。区间界于是给：正 r 时 k=−1 或 −3，负 r 时 k=1 或 3。源稿没有遗漏 k=0 或偶数 k；它们已被奇性排除。

四种情况下加减 N/3 所得 index 都保持 surviving congruence mod pM，且与原 index 不同。逐个核算其位于区间的条件：

- 正 r、k=−1：减 N/3 的下界恰为 N≥27；
- 正 r、k=−3：加 N/3 后仍在区间，N≥45 足够；
- 负 r、k=1：加 N/3 的上界恰为 N≥21；
- 负 r、k=3：减 N/3 的下界恰为 N≥39。

本题 N≥45 全部满足，故唯一点不能是 ∞。若唯一点为其他 y，p=3 的 t_y 与 t∞ 线性独立：三个 centered vectors 仅有其总和为零这一条关系，任意两个不成比例。

因此单点边界也没有解。该证明处理所有允许 signed lifts，不以具体 conductor 检查代替一般论证。

## 5. 审定结论与范围

结合主文，任意奇 prime p∤M、奇 M≥3、N=p²M、指定偶 r、s，以及任意 σ≠0，合法 trace 的 top-new 输入 t∞⊗v_M(d) 若通过完整 F1、F2，就必须 d=0。对复系数 d 同样成立。

这只排除已审指定 p² Kubert 修正的有效非零输入。若把它加在 pM old 输入上，new 投影迫修正为零；旧输入本身是否可填仍未解决。结论不扩展为任意 ambient new 向量无核，不处理其他 neutral 族或 words，也不产生新的 scalar 固定环、容量或 CDT 收益。

本次未修改主文、补充源稿或 GitHub 内容。补充源哈希在审查结束时核对。
