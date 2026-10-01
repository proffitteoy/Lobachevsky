# Shared-five diagonal forcing 障碍独立复核

结论：PASS，限最终明确的 origin-invariant 输入。2026-10-01。

源 EULER_SHARED_FIVE_DIAGONAL_FORCING_OBSTRUCTION_ZH.md
SHA256：a0da3d4891314d8797ebca5f27df44a6a81d57418b1efa239b6a1f2a3b05d6a3。

## 修正及输入范围

初稿允许任意 auxiliary coefficient vector，但 Fox-sum 与终点固定都需要 X_old u=u。审查指出该缺口后，作者已在§0明确加入此假设，并说明它来自实际 origin-holomorphic base/Kubert 输入。未改变任何矩阵公式。此审查不批准未加该假设的旧范围。

u 位于真实 V_aux⊗primitive-axis(M₀)，允许 auxiliary 部分不是 axis，但必须 X_old-fixed。5∤L、M₀≥3 为奇数、5∤M₀，M₀ 与辅助因子互素。实际 mod4 character 已由前置审查确定，不能把完整 Kubert 输入整体改写为纯 axis。

## 1. 实际参数的地方必要条件

已审 p=5 selected sector 中 ε=−1 对应 β=1/5，ε=+1 对应 β=2/5，σ=(5+ε√5)/2。J₀²=5I、J₀α₅=β₅ 与此同号选择相容。

取 π=√5，则 σ=π(π+ε)/2 的 π-adic valuation 为1。真实 primitive coefficient basis 给稳定的 integral permutation lattice；用一个 rational scalar 可将非零 rational u 变成5-adic integral 且 reduction 非零。对 Xv=v 的初始 a=v,b=k=0，σ=0 时始终保持这一状态，所以 k 与 F1 都被 σ 整除。完整 compressed recurrence 的系数属于 integral group ring；负整数 H_j、T_j 的 Laurent coefficients 也为整数。F1 不含 P 的1/N分母。

若实际 selected F1 为零，乘 π 后除实际 σ，再模 π，留下 ε(XS−I)k^[1](β₅⊗ū)=0。ε 可消去，较高 σ 次项确实消失。这个论证只取合法 integral coefficient lattice 的 reduction；没有把 formal coefficient 为零当成实际零的等价条件，也不涉及未知 period。

## 2. characteristic-5 三维子模块

χ₅(b)=b²，包括 b=0 的零延拓，因此 β₅ 在 primitive F₅² 上确为 b² coefficient function。a²,ab,b² 线性独立，pullback 保持其 Sym² 子空间。p-local C 的 fixed line 为 (a+b)²，非平凡 unipotent 在此三维空间有单一长度3的 Jordan block。

old C 阶整除 L，5∤L，故在 characteristic5 中 semisimple。tensor 的 C-fixed vectors 因此只能是 (a+b)²⊗h，且 C_old h=h。old S^L=−I 排除 eigenvalue1，而 p-local S 仅有 eigenvalue1，故全 S−I 可逆；这一点与原文一致。

p-local S 将 (a+b)² 变为 (a−b)²，因此 Q=(S−I)k^[1] 的 a²、b² coefficients 必相同，均为 S_old h−h。该结论保留完整 old tensor，不假设其为一维或纯 axis。

## 3. Fox-sum 与所有 lifts

直接以一次 A、B 更新核对 J=(X−I)²a+(X−I)(S−I)b+(S−I)k，得到 A^j:J↦X^jJ，B^j:J↦S^jJ+σ(S^j−I)(Xa−b)。此处加入的 Xv=v 假设保证 σ=0 的 a=v,b=k=0，故 J^[1]+v 恰按 finite monodromy 传播。B-block 的 k^[1] 增量是 H_j(S)g_pre v，乘 S−I 后给实际 telescoping difference。

已独立精确相乘原文六个 rational 2×2 matrices，结果逐项相符；终点为 [[1,1/4],[0,1]]=X^(−r)，固定初始向量。左端 A^r 不改变 k。因此 (4.1) 中初始−v与末端+v确实抵消。实际 S 的负中心符号在 K=N+4 为奇数及各 B^±1 处均已保留。

矩阵只依赖 r,t 的指定 congruences，r,t 的大小及正负不影响结果。1/2、1/4 在所有 odd factors 与 reduction mod5 中都可逆。

## 4. 四项支撑与实际 primitive quotient

g 第一列 (u,w) 给 g(b²)=(−wa+ub)²，故 a² coefficient 减 b² coefficient 为 w²−u²。对六项带原符号计算，mod5 结果依次为3、0、−3、0、3、−3，正好给 (5.1)。

四条 M₀ 第一列为 (−1,8)、(1,8)、(2,−6)、(−1,2)。第一条与其余的 determinant 是−16、−10、6。若两条 primitive-unit axis supports 有共同点，对应的 unit labels 迫使 M₀ 整除 determinant。M₀ 奇且5∤M₀，前两者不可能；第三者只留下 M₀=3。因此 M₀≠3 时 g₀ū 的整个 M₀ support 与另三项不相交。

各矩阵保持 primitive pairs，g₀ invertible，故非零 ū 的 g₀ 项仍非零。辅助 tensor coefficients 即使任意、有关联或并非 axis，也不能改变 M₀ 支撑分离。±odd quotient 仅按符号识别同一 line 的 unit labels，不会把两条上述不相交 supports 合并。前置 faithful primitive basis 确保这是实际 forcing coefficient 判别，不是冗余符号推断。

于是 (5.1) 非零，与 C-fixedness 所迫的两个 coefficients 相等矛盾。故实际 F1 已非零，无需使用 F2 或原 low-log period 行。

## 5. 审定结论

批准对该 selected β=1/5、2/5 输入、该 diagonal word 及所有允许 lifts 的第一 forcing 行排除，条件包括 X_old u=u 与 M₀≠3。它特别覆盖原目标3∤N范围。若 M₀ 是其它3的倍数（例如9），支撑证明本身仍成立；若 M₀=3，则本证明不处理。

coprime Kubert trace 的真实辅助因子保持，而其在 M₀ 上只作 axis unit 重标，因此适用时无需错误地将 full input 宣称为纯 axis。未排除其它 words、其它 neutral families、非primitive-axis old 输入或 M₀=3；没有新的 scalar-fixed loop、capacity 或正预算。
