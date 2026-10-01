# CT 平衡 Laurent minor 容量下界独立审读

2026-10-01。审读对象为 `BROWN_CT_BALANCED_MINOR_CAPACITY_ZH.md`，SHA-256 为 `e535a85e745c300409ceb42d54dcea7cb6c930061e47457e404b821aea9da918`。本审读不修改源稿。

**结论：通过。** Laurent 系数 minor 的块三角结构、Pascal 块行列式、半径权的精确平衡、Hermitian Gram 到原 module Vandermonde 的不等式，以及严格正的 D³ 主项均正确。证明覆盖全部允许的整数参数，不依赖有限扫描。无需数学修正；下文把零阶乘边界、统一 Stirling 误差和严格正性写全。

参数沿用前稿：L∈Z、L≥2，D,J∈Z、D,J≥0，并要求 2J≥ceil(D/2)。有限 D 命题允许任意这样的 J。渐近命题固定 L，取 D→∞、J(D)/D→κ，其中 κ 是有限实数且 κ≥1/4；每个 D 仍满足上述整数约束。尤其在 κ=1/4 的边界，不能仅凭极限自动删除逐 D 约束。

## 1 所选 minor 的支撑与三角方向

令 n_j=J+j。原函数拉回为

\[
g_{i,j}(t,z)=(1+t)^{Ln_j+i}t^{-2n_j}(1+z)^{2n_j}z^{-n_j}.
\]

z 的指数支撑为 [-n_j,n_j]，最高项系数为 1。所选列对应 Laurent 单项式

\[
t^{k-h_j}z^{n_j},\qquad 0\leq j,k\leq D.
\]

不同 j 给不同 z 指数，同一 j 内不同 k 给不同 t 指数，故确有 N=(D+1)² 个互异列。函数行按 j′、列按 j 升序排列时，j′<j 意味着 n_{j′}<n_j，对应整块为零；因此是块下三角，而非依赖下方块消失的论证。

对角块的 z 系数恰为 1，其 t 系数确为

\[
C_j(i,k)=\binom{Ln_j+i}{2n_j-h_j+k}.
\]

D 奇时 D+1 为偶数，所以两种 h_j 各取一半可行，排列方式不影响以上三角性。D 偶时统一取 D/2。因此

\[
\sum_j h_j=\frac{D(D+1)}2,\qquad
\sum_{j,k}(k-h_j)
=(D+1)\left(\frac{D(D+1)}2-\sum_jh_j\right)=0.
\]

这是精确整数恒等式，没有 O(D²) 的半径残项。

## 2 Pascal 行列式的全参数计算

固定 j，置 a=Ln_j、b=2n_j-h_j。由 h_j≤2J≤2n_j 得 b≥0；由 L≥2、h_j≥0 得

\[
a-b=(L-2)n_j+h_j\geq0.
\]

令 x_i=a-b+i。对所有 i,k∈{0,…,D}，有

\[
\binom{a+i}{b+k}
=\frac{(a+i)!}{(a+i-b)!}\frac1{(b+k)!}(x_i)_{\underline{k}}.
\]

当 k>x_i 时，左侧按通常约定为零，右侧的 falling factorial 也包含零因子；因此该式不依赖任何负阶乘。行因子和列因子中出现的阶乘均非负。

多项式 (X)_{\underline{k}} 为首一 k 次多项式，故从幂基到这组多项式的列变换 determinant 为 1。连续节点 x_i=a-b+i 给

\[
\det[(x_i)_{\underline{k}}]_{i,k=0}^D
=\prod_{0\leq i<\ell\leq D}(x_\ell-x_i)
=\prod_{k=0}^D k!.
\]

提出因子后得到

\[
\det C_j
=\prod_{k=0}^D
\frac{(Ln_j+k)!\,k!}
{(2n_j-h_j+k)!\,((L-2)n_j+h_j+k)!}>0.
\]

这正是源稿式 (3)。正性来自所有因子正；整数性来自 C_j 是整数矩阵，不需要错误地断言乘积中的每一个分式均为整数。由块三角性，C_D=det C=∏_j det C_j 是正整数。D=0、J=0、L=2 等允许的边界均包含在此证明中。

## 3 Parseval 与任意圆半径

设 A 为所有 g_α 的完整 Laurent 系数矩阵，列用实际出现的整数指数对 (m,n) 标记。在 t=ρe^{iθ}、z=e^{iφ} 的圆参数下，两个归一化微分分别是 dθ/(2π)、dφ/(2π)，故此处确是质量为 1 的正 Haar 测度。Laurent 单项式正交且平方范数为 ρ^{2m}，于是辅助 Hermitian Gram 满足

\[
H=A\,\operatorname{diag}(\rho^{2m})\,A^*.
\]

展开有限 Cauchy–Binet 和得

\[
\det H
=\sum_{|S|=N}|\det A_S|^2\rho^{2\sum_{(m,n)\in S}m}.
\]

每项非负。取第 1 节的 S，其 determinant 为 C_D，t 指数和为零，因此

\[
\det H(\rho)\geq C_D^2\qquad(\rho>0).
\]

这是每个 D、每个正半径的有限等式推论，所以任意 D 依赖的半径序列 ρ_D 也适用，不需要交换极限或控制 ρ_D 的增长。

Hermitian Andréief 由有限 determinant 展开及 Fubini 直接给

\[
\det H=\frac1{N!}\int\left|\det\bigl(g_\alpha(t_\beta,z_\beta)\bigr)\right|^2d\eta^{\otimes N}.
\]

每个参数点的像均在完整 K_CT(ρ) 内，η 的总质量为 1，所以积分不超过该原 module 的 Vandermonde 最大值平方。因此

\[
t_{M_D}(K_{CT}(\rho))^2\geq N!\det H\geq N!C_D^2.
\]

N! 的方向和平方次数均正确。推前映射可以多对一，像也可以有临界点；这里无须选逆分支或除以 fiber 重数。完整像紧致，且所用函数连续，最大值存在。ρ=1 时 t=−1 仍不产生额外 pole。

此处的 H 只是估计 Vandermonde 的辅助正 Gram；原 period 的 CT 矩阵 B 仍是双线性矩阵，没有被替换成 H。非零 minor 也同时证明这些函数在每个完整 CT 像上的线性独立。

## 4 含零边界的 D³ 渐近

记 κ_D=J(D)/D、F(s)=s log s 且 F(0)=0。对每个 (j,k)，定义

\[
\begin{aligned}
A_{jk}&=Ln_j+k,& X_{jk}&=k,\\
B_{jk}&=2n_j-h_j+k,& C_{jk}&=(L-2)n_j+h_j+k.
\end{aligned}
\]

这些整数均非负、均为 O(D)，且精确满足 A_{jk}+X_{jk}=B_{jk}+C_{jk}。含 m=0 在内，一致 Stirling 估计可写成

\[
\log(m!)=m\log D+D\bigl(F(m/D)-m/D\bigr)+O(\log(D+2))
\]

对 0≤m≤CD 一致成立。故各项的 m log D 与线性项精确消去，从而

\[
\frac{\log C_D}{D^3}
=\frac1{D^2}\sum_{j,k=0}^D
\left[F(A_{jk}/D)+F(k/D)-F(B_{jk}/D)-F(C_{jk}/D)\right]
+O\left(\frac{\log(D+2)}D\right).
\]

所有 j 一致有 h_j/D=1/2+O(1/D)，且 κ_D→κ。F 在含零端点的共同紧区间上连续且一致连续，所以和式内的函数一致逼近源稿式 (6) 的连续被积函数。通常的二维 Riemann 和即给

\[
\frac{\log C_D}{D^3}\longrightarrow\mathcal C(L,\kappa).
\]

这既处理 κ=1/4、y=0 处 B/D 的零边界，也处理 k=0；不要求 F 在零处可微。h_j 的奇偶分配只造成上述一致趋零差异。

由于 DN=D(D+1)²、D³/(DN)→1，且 log N!/(DN)=O(log D/D)→0，有限 D 下界立即推出对每个正半径序列 ρ_D

\[
\liminf_{D\to\infty}\frac{2\log t_{M_D}(K_{CT}(\rho_D))}{DN}
\geq2\mathcal C(L,\kappa).
\]

无需模块嵌套，无需引用某个既有 filtration 的 transfinite-diameter 极限定理。

## 5 严格正性与一个统一显式下界

置 b=2(κ+y)−1/2、c=(L−2)(κ+y)+1/2。则 b≥0、c≥1/2，且 L(κ+y)=b+c。对 x>0，微积分直接给

\[
F(b+c+x)+F(x)-F(b+x)-F(c+x)
=\int_0^b\log\left(1+\frac c{x+u}\right)du.
\]

x=0 时按可积的广义积分连续延拓，b=0 时两侧均为零。被积量非负；若 b>0 则严格正。κ≥1/4 时 y>0 蕴含 b>0，故双积分严格正。

还可不依赖参数给出一个粗但完全显式的确认：在 y∈[1/2,1] 上 b≥1，取 u∈[0,1]，并用 x∈[0,1]、c≥1/2，有

\[
\log\left(1+\frac c{x+u}\right)\geq\log\frac54
\]

（零分母点按广义积分理解）。因此

\[
\boxed{\mathcal C(L,\kappa)\geq\tfrac12\log(5/4)>0}
\qquad(L\geq2,\ \kappa\geq1/4).
\]

这一补充量化界仅加强源稿的严格正性，不参与任何算术阈值结论。

## 6 审定范围与停止点

本审定确认的是同一个原整数单项式 module 的真实 Vandermonde 下界。它利用 R 与 V 的 Laurent 关联，不是将两个坐标 sup 相乘所得的上界。其它嵌入的集合 K_geom,σ∪K_CT(ρ) 包含 CT 像，所以容量下界随集合包含关系直接传递。

源稿对以下事项保留了正确边界：

- 指定主嵌入在原关系假设下可没有 CT 支路，不能由其它嵌入的正下界推出主嵌入非负
- 真实 fractional coefficient content 或 det(A+TB) 的更强共同 content 仍可能提供负成本
- 因而尚不能断言总 norm 阈值失败，也不能排除整个 Brown 路线
- 本证明依赖圆周 Laurent 单项式正交与精确半径权，不认证任意非圆绕零轮廓
- 该有限模块下界不说明 Γ 是全部 determinant 算术正规化的极限

源稿式 (1)–(7) 在所声明范围内全部通过。后续仍须把主嵌入真实容量、其它嵌入联合容量和同一矩阵的真实 arithmetic content 放在同一 DN 尺度结算。

## 7 审定状态版终读与冻结

2026-10-01。终版源 SHA-256 为 `67d46cd7086fd0fccb841972f1cc65a16b568b408e1e50bdf0ded65fff204ee7`。已读取终源并作逐字节验证：仅将首段“已独立审定通过，见 BROWN_CT_BALANCED_MINOR_CAPACITY_REVIEW_ZH.md”逆替换为初稿“待审”，SHA-256 即准确恢复为本审开头的 `e535a85e745c300409ceb42d54dcea7cb6c930061e47457e404b821aea9da918`。

因此仅状态和审读链接变化，数学正文逐字未改；本审通过结论与停止点全部适用于该终版，审读到此冻结。第 5 节给出的统一显式下界仍仅是本审的补充，不要求写入数学源稿；非圆轮廓的任何后续延伸不属于本次审定范围。
