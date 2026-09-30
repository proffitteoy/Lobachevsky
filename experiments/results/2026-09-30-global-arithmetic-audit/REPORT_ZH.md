# 完整 Rodrigues 分母的全素数分拆与最小系数域下降

日期：2026-09-30。冻结输入：`a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f`。

**主猜想未证明。** 本文给出适用于每个固定偶数 M 和非零整数方向 q 的全阶恒等式、一个必要的指数归一化约消门槛，以及合法使用多个小嵌入的方法。没有证明这些必要约消确实发生，没有找到满足 BLOCKER 的无限子列。全阶结论来自下列证明；120 个有限配置只核对实现。

## 1. 固定同一个完整和

沿用 MAIN 的 h=M/2、r=φ(M)/2、K=Q(ζ_M+ζ_M^{-1})、U_q(k)、a_{j,m}、A_m、b_m(q)。另记

\[
 B_m=A_mb_m=\sum_{k=1}^{T}U_q(k)W_{J(k),m}/k^2,
 \quad T=4hm+r,
\]
\[
 W_{j,m}=\sum_{v=j}^{3m}a_{v,m},\qquad
 J(k)=\max(0,\lceil(k-r)/h\rceil-m).
\]

本篇的 B_m 是未除以 A_m 的完整代数和，不是 BLOCKER 的命题 B。涉及非零主理想分子的公式均用于 B_m≠0 的阶数。对每个固定非零 q，原余项首项加上 b_m→ξ_q 保证所有充分大的 m 非零，故此限制不改变无限阶结论。

对 x∈K×，唯一写成互素整理想的商

\[
 (x)=\mathfrak a_x\mathfrak d_x^{-1},\qquad
 (\mathfrak a_x,\mathfrak d_x)=\mathcal O_K.
\]

这里分母理想 d_x 与主证明定义一致，而 a_x=(x)d_x。所有分歧指数和剩余次数均在这些理想内保留。

## 2. 归一化费用的精确全素数恒等式

**定理 1。** 对任意非零 x∈K 和正整数 A，定义

\[
 C(x,A)=N(\mathfrak a_x+A\mathcal O_K).
\]

则 C 是正整数且整除 A^r，并且

\[
 N\mathfrak d(x/A)=N\mathfrak d(x)\frac{A^r}{C(x,A)}.\tag{1}
\]

**证明。** 对每个素理想 P，记 t=v_P(x)、a=v_P(A)≥0。左边分母的 P 指数为 max(0,a−t)，原分母指数为 max(0,−t)。二者之差为

\[
 \max(0,a-t)-\max(0,-t)=a-\min(a,\max(t,0)).
\]

而右端公因子理想的指数恰为 min(a,max(t,0))。逐素理想相等，乘范数得结论。此证明不需要 p 不分歧，不需要 A 与原分母互素，也不漏掉 A 的大于 T 的素因子。证毕。

应用到 x=B_m，设 C_m=C(B_m,A_m)，得到

\[
 H_K(b_m)=H_K(B_m)+r\log A_m-\log C_m,\qquad H_K(x)=\log N\mathfrak d_K(x).\tag{2}
\]

“归一化分母成本”r log A_m−log C_m 总是非负；它既不是 A 与某个有理范数的 gcd，也不是分子坐标公共整数因子。分裂素数可只在部分分支约消，必须计算理想。

### 2.1 不分解 A_m 的精确算法

任取 D>0 使 V=Dx∈O_K，取真正整基下的乘法矩阵 M_V，定义

\[
 g_0=N(D\mathcal O_K+V\mathcal O_K),\quad
 g_1=N(AD\mathcal O_K+V\mathcal O_K).
\]

由逐素理想赋值或式 (1)，

\[
 C(x,A)=g_1/g_0.\tag{3}
\]

两个 g 分别是整数横拼矩阵 [D I_r | M_V]、[AD I_r | M_V] 的 HNF 指数。g_0 整除 g_1；式 (3) 与所选 D 无关。因而可以一次合并支付 A 的**全部**素因子，不需要先分解巨大整数 A，也不需要将它的素因子错截到 p≤T。

## 3. LCM 部分只需移动素数两层，且小素数部分次线性

先完全剥离归一化后，B_m 的分母整除 L_T²O_K，L_T=lcm(1,…,T)。令

\[
 \mathcal P_T=\{p>\sqrt T:p\le T,\ p\nmid M\}.
\]

对 p∈P_T，定义 p 整系数代数数

\[
 Z_{p,m}=\sum_{1\le v\le T/p}\frac{U_q(v)W_{J(pv),m}}{v^2}.
\]

因为 v<T/p<p，所显示的 v 都是 p 单位。

**定理 2。** 在 O_K/p²O_K 中，

\[
 p^2 B_m\equiv \rho_p(Z_{p,m}),\qquad
 \rho_p(x)=u_p\sigma_p(x).\tag{4}
\]

若乘以 Z_{p,m} 的整基局部 Smith 赋值为 ν_1,…,ν_r（只需模 p²），则

\[
 e_{p,m}:=v_pN\mathfrak d(B_m)=\sum_{i=1}^r(2-\min(2,\nu_i)).\tag{5}
\]

**证明。** 将 B_m 按 p|k 分开。不含 p 的项在 p²B_m 中均为 p² 的倍数。其余 k=pv，且 p²>T 排除更高幂。恒等式 U_q(pv)=u_pσ_p(U_q(v)) 将剩余和变成 (4)。u_p 是 O_K 的单位，σ_p 保留整环；乘法矩阵被整可逆变换联系，故 Smith 指数不变。再用原主证明的分母 Smith 公式，得到 (5)。证毕。

定义完整移动成本

\[
 L_m=\sum_{p\in\mathcal P_T}e_{p,m}\log p,
 \quad S_m=H_K(B_m)-L_m.
\]

则对所有充分大的 m，p|M 全在 p≤√T 中，且

\[
 0\le S_m\le 2r\sum_{p\le\sqrt T}\lfloor\log_pT\rfloor\log p
 \le 2r\lfloor\sqrt T\rfloor\log T=o(m).\tag{6}
\]

对每个有限 m，额外加入 p|M、p>√T 的有限项即可，仍是精确分拆。式 (6) 不使用素数定理。

因此得到作用于同一个全局代数数的全素数公式

\[
 \boxed{H_K(b_m)=L_m+r\log A_m-\log C_m+S_m,\quad 0\le S_m=o(m).}\tag{7}
\]

这不是只检查移动区间的下界：L_m 覆盖所有 p>√T 的 LCM 支持；C_m 包含所有归一化素数，包括小素数、分歧素数以及 p>T。它使局部有限算法的渐近任务更集中，但没有估计 L_m 或 C_m 的所需增长。

### 3.1 原归一化本身已经有指数门槛

仓库的明确公式给出

\[
 \log A_m=m\log432+O(\log m),\qquad
 \log\Delta_{M,m}=-m\log4096+O_M(\log m).
\]

后一个上下指数率已在 2026-09-27 平方约消报告 §2 证明；本轮独立解析审查进一步在 [引理 6](../../../proof/lemmas/06-sharp-rodrigues-certificate.md) 给出明确首项。这里不由单独的大 O 上界推断。对固定 M,q，式 (2) 给出

\[
 \log\mathcal N_m(q)=H_K(B_m)+r\log A_m-\log C_m
 -m\log4096+O_{M,q}(\log m).\tag{8}
\]

**推论 3。** 若原 BLOCKER 净量沿某子列趋零，则该同一子列必要地满足

\[
 \liminf\frac{\log C_m}{m}\ge r\log432-\log4096.\tag{9}
\]

更强的必要式保留 H_K(B_m)：

\[
 \liminf\frac{\log C_m-H_K(B_m)}m
 \ge r\log432-\log4096.\tag{10}
\]

因为 H_K(B_m)≥0，式 (9) 已说明：**即使假想所有截断 LCM 分母都完全消掉，r≥2 时原 A_m 归一化仍要求指数大的完整分子理想约消。** r=2 时指数至少为 3.819085009768878…；占 r log A_m 的至少 31.46685210384136…%。r=3、4 时所需比例至少分别为 54.31123473589423…%、65.73342605192067…%。这些比例是理想范数对数份额，不是素数个数。

该门槛与既有移动素数平方约消门槛同时成立，不能用其中一个替代另一个。式 (9) 在临界指数处不充分，式 (10) 也仍仅是必要条件。没有证明 C_m 次指数，故不能据此宣布所有无限子列不可能。

## 4. 多个小嵌入：最小系数域下降及费用抵消

取任一 c=U_q(k₀)≠0，定义

\[
 F_q=\mathbb Q\bigl(U_q(k)/c:1\le k\le M\bigr)\subseteq K,
 \qquad d=[K:F_q],\quad z_m=b_m/c\in F_q.\tag{11}
\]

换用另一个非零 U_q(k) 作为 c 不改变 F_q。它是所有周期系数能同时表示为固定 c 乘 F 元素的最小子域。这是纯有限代数定义。

**定理 4。** 对每个 m 有 z_m∈F_q，且

\[
 \big|H_K(b_m)-d H_{F_q}(z_m)\big|
 \le H_K(c)+H_K(c^{-1}).\tag{12}
\]

此外

\[
 N_{K/\mathbb Q}(b_m)=N_{K/\mathbb Q}(c)
 N_{F_q/\mathbb Q}(z_m)^d.\tag{13}
\]

对 F_q 的每个实嵌入 τ，定义收敛级数

\[
 \eta_\tau=\sum_{k\ge1}\tau(U_q(k)/c)/k^2.
\]

若 σ:K→R 延伸 τ，则同一系数级数满足

\[
 \xi_\sigma(q)=\sigma(c)\eta_\tau.\tag{14}
\]

所以指定 ξ_q=0 确实推出其 F_q 嵌入之上全部 d 个 K 嵌入的目标为零。

**证明。** (11) 的生成元定义直接保证所有完整有限和除以 c 落在 F_q。对 z∈F_q，有限处赋值在扩张中乘分歧指数，因此

\[
 \mathfrak d_K(z)=\mathfrak d_{F_q}(z)\mathcal O_K,
 \quad N_K\mathfrak d_K(z)=(N_F\mathfrak d_F(z))^d.
\]

这包括分歧素数。一般分母理想满足 H(xy)≤H(x)+H(y)。分别用 b=cz 及 z=c^{-1}b，得 (12)。范数塔公式给 (13)；绝对收敛及有限系数域恒等式给 (14)。没有对任何超越 Lobachevsky 值施加 Galois 自同构。证毕。

**结论边界。** 同步出现 d 个小嵌入，可以将粗糙单嵌入判据改成 d 个误差因子的判据；但完整有限处费用恰是子域费用的 d 倍、相差有界常数。取 d 次方根后，得到的仍是 F_q 中的一次小嵌入范数问题。不能既利用 K 的 d 个小嵌入，又仍按 F_q 的一次有限处成本计费。此下降可能有实际用处，但没有免费增加指数收益。

若 F_q=K，没有由系数对称性强制的重复小嵌入。除此之外可能出现的不同 τ 处偶然关系，需要独立证明；不能由指定 ξ_q=0 推断。若 F_q=Q，则指定零关系将迫使所有共轭目标为零；仓库已经证明的周期矩阵非奇异性排除非零 q 的这种情形。后一排除依赖既有群谱定理，不是本篇的新非消失证明。

## 5. 精确计算、来源与未完成任务

`verify_all_prime_split.py` 使用仓库提供的真正整基 Field、完整两层 Smith 算法，独立生成完整有限和并用 HNF 比较式 (1)、(3)、(5)、(7)。Python 3.12.14 / SymPy 1.14.0；实际 Python 完整版本在 checks.json 中记录。

有限覆盖：M=4,6,8,10,12,14,16,18,20,24,30,32；每个 M 两个固定方向；1≤m≤5；共 120 配置、3578 项精确算术断言；另 138 项系数域稳定子恒等式检查；这些检查只验证所列自同构确实固定 b_m/c，并未计算或宣称识别全部配置的最小子域 F_q。零剩余类只代表达到精度上限，没有把它解释为精确零。

结果文件保存全部参数、完整整数范数及源文件 SHA-256。M=8 两个测试方向的 m≤5 有 C_m=1；其他配置出现 3、9、25、625 等值。这些都是有限现象，不能升格为 C_m 的增长定理。

复现：

```
python verify_all_prime_split.py --repo /path/to/Lobachevsky --output fresh-checks.json
```

依赖文件的冻结提交为本文开头的 SHA。该脚本不修改仓库，不发送数据到外部。

主要输入：

- [MAIN](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/proof/MAIN.md)
- [分母理想 Smith 公式](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/proof/lemmas/05-denominator-ideal.md)
- [移动素数平方约消报告](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/experiments/results/2026-09-27-prime-square-attack/REPORT_ZH.md)
- [方向算子与完整算术报告](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/experiments/results/2026-09-26-final-arithmetic-attack/REPORT_ZH.md)
- [原完整局部算法](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/experiments/results/2026-09-30-arithmetic-integration/algorithms.py)

本篇全阶证明为本地推导，尚待独立审查，不主张文献优先权。原 BLOCKER 没有闭合。下一项真正决定性的工作，是证明 L_m−log C_m 的统一无限阶上界，或改用不承担这一归一化成本的新完整构造并重做全部解析与算术费用；只扩充这些有限检查不能完成该工作。
