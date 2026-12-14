# 十二分角 · 从两行矩阵到第一行

**2026-12-14。** $I_{12}=\{1,5\}$。令 $A=\Lambda(\pi/12)$、$B=\Lambda(5\pi/12)$。猜想 B 在这里断言 $q_1A+q_5B=0$ 只可能有平凡有理解。[主稿 §6](../proof/MAIN.md#twelve)给出条件结论。

## 哪一步已经证明

倍角公式和正性给出 $2(A-B)=\Lambda(\pi/6)>0$ 以及 $B>0$。又因 $25\equiv1\pmod{12}$，

$$
R_{12}=2\begin{pmatrix} A & B \\ B & A \end{pmatrix},
\qquad
\det R_{12}=4(A-B)(A+B)>0.
$$

这一步由 [`regulator_twelve_pos`](../formalization/Lobachevsky/Twelve.lean) 直接证明。若某个非零有理方向满足 $Aq_1+Bq_5=0$，必有 $Bq_1+Aq_5\ne0$。第二行足以让扩张的调节子非零。排除第一行的零关系还需要[同一扩张的算术实现和固定直线判据](../proof/BLOCKER.md)。`milnorAt_twelve_of_periods` 把这部分保留在 `PeriodData` 中。

## 与体积比的关系

正理想四面体与正理想八面体的[体积公式](../archive/routes/turks-head-volume.md)给出

$$
v_3=4(A-B),\qquad v_8=6(A+B).
$$

变换矩阵的行列式为 $48$，逆矩阵仍为有理矩阵，且 $v_3>0$。所以 $A,B$ 有理线性无关等价于 $v_8/v_3$ 无理。`milnorAt_twelve_iff_irrational` 检查的是用 $A,B$ 写出的比值等价式。几何体积公式与比值本身的无理性均不在这条 Lean 定理的结论中。

<a id="geometric-capping"></a>

## 独立方法与历史材料

[模 $2$ 的两个读数](../research/dyadic-splitting.md#two-primes)使用 $73$ 和 $97$ 上方的两个素理想。这里的坐标来自整类模挠后的本原化，不能直接把 $q_1,q_5$ 对 $2$ 取模。由复周期为零推出两个读数同时为零的步骤仍待证明。

[几何补面](../archive/n12/methods.md#geometric-capping)沿正向整数闭链推进，仍缺总亏损趋零的完整闭链。[格点逼近和旧算术证明](../archive/n12/README.md)各有独立的分母或分离问题。[八块闭链的代码与原表](../experiments/README.md#borromean-eight-tetrahedra)可用于复算固定正亏损的样例。
