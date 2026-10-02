# 原 Rodrigues 标量 Casoratian 与分母差：独立审查

2026-10-02。审查对象是同一个完整 Rodrigues 有限和，保留原截断的 `+r`。本审查不假定任何指定周期关系，也不把实周期当作可施加 Galois 自同构的代数数。来源为[实际递推稿 §§1–2](../actual-projection-dynamics/ACTUAL_RODRIGUES_UNIT_RETURN_AND_RECURRENCE_ZH.md)、[原 Mellin 余项](../actual-projection-dynamics/sources/03-rodrigues-family.md)及[原算术接口](../actual-projection-dynamics/sources/rodrigues-arithmetic.md)。

## 1. 齐次块、符号与大素数内容

记
\[
A=A_{3m,m},\quad X=A_{3m-1,m},\quad
B=B_{3m,m},\quad Y=B_{3m-1,m},\quad
H=AY-XB,\quad b=B/A,\quad \gamma=H/A=Y-Xb.
\]
由三次原 $n$ 步及一次原 $L$ 步独立重建齐次块 $D(m)$，符号运算确认
\[
\det D(m)=-\frac m{m+1}.
\]
其约分后各条目的分母整除
\[
21(m+1)(2m+1)(3m+1)(3m+2)(4m+1)(4m+3).
\]
故对 $m\ge2$、$p>4m-1$，从 $t=1$ 到 $m-1$ 的所有传递矩阵均在 $\mathrm{GL}_2(\mathbb Z_p)$ 中；初值 $(A_{3,1},A_{2,1})=(129,25)$ 互素，推出 $(A,X)$ 在这些素数处本原。$m=1$ 直接成立；不可把含 $A_{-1,0}$ 的 $m=0$ 状态用于初始化。

更明确地，取 $x_1=(98,19)^t$，按同一齐次块传递，则
\[
\det\bigl((A,X)^t,x_m\bigr)=\frac{(-1)^{m-1}}m,
\]
给出这些局部环中的显式 Bézout 证书。

若 $f_m=(B_{3m+3,m+1},B_{3m+2,m+1})^t-D(m)(B,Y)^t$，则正确的 Casoratian 式及望远镜符号为
\[
H_{m+1}=-\frac m{m+1}H_m+det(a_{m+1},f_m),
\]
\[
(-1)^m mH_m=-H_1+
\sum_{t=1}^{m-1}(-1)^{t+1}(t+1)\det(a_{t+1},f_t).
\]
初值是 $H_1=287s_1+798s_2-210s_3-875s_4$。

在 $p>T_m=4hm+r$ 处，$B,Y$ 均整，且 $(A,X)$ 本原。因此逐素理想分支严格有
\[
(A,B)=(A,H),\qquad
\mathfrak d(b)_{\mathfrak p}=\mathfrak d(\gamma)_{\mathfrak p}.
\]
这是全部这些大素数归一化约消的精确识别，不是其大小估计。

## 2. 解析首项与分母预算

系数积分中 $X/A$ 的乘子为 $z/((1+z)(2+z))$，在共同鞍点 $z=1$ 取值 $1/6$。同时
\[
\frac{V_{3m-1,m}(s)}{V_{3m,m}(s)}
=\frac{4m+s}{3m-s}\longrightarrow\frac43.
\]
对此比率取 $s$ 导数仅引入低阶项；继承的 $T=-V'+O(|V|\log m/m)$ 在相邻参数处同样适用。

在每个实嵌入分别定义其实际周期 $\Xi_\sigma$，置
$E_\sigma=A\Xi_\sigma-\sigma B$、
$E_{\sigma,\mathrm{prev}}=X\Xi_\sigma-\sigma Y$。
周期项在有限恒等式
$\sigma H=XE_\sigma-AE_{\sigma,\mathrm{prev}}$
中相消，故
\[
\sigma\gamma\sim-\frac76E_\sigma
\sim c_\sigma(-1)^m m^{-s_*-1/2}\log m
\left(\frac{27}{256}\right)^m,\qquad c_\sigma\ne0.
\]
首个非零代数系数 $U_q(k_*)$ 在任何嵌入下均非零，所以所有嵌入使用同一 $s_*=k_*/h$。由此 $H,\gamma$ 最终非零。

写 $H_{\rm den}(z)=\log N\mathfrak d(z)$。非零分子理想范数至少为一，给出较精确的下界
\[
H_{\rm den}(\gamma_m)\ge
r\log(256/27)m+r(s_*+1/2)\log m
-r\log\log m-O_{M,q}(1).
\]
因此，若某子列满足原单误差预算
$H_{\rm den}(b_m)\le\log4096\,m+o(m)$，则该子列必须满足
\[
H_{\rm den}(\gamma_m)-H_{\rm den}(b_m)
\ge\bigl[r\log(256/27)-\log4096\bigr]m+o(m).
\]
此差只支撑于 $p\le T_m$；线性系数在 $r\ge4$ 时为正。结论是必要补偿条件，不是原预算不可能成立的证明，也没有假设所有周期同时为零。

## 3. 正分母超额的逐分支恒等式

对任意素理想令
$d_{\mathfrak p}(z)=\max(0,-v_{\mathfrak p}(z))$，约定 $d_{\mathfrak p}(0)=0$。
因为 $X$ 是整数，恒等式 $\gamma=Y-Xb$ 直接给出
\[
\boxed{
\bigl(d_{\mathfrak p}(\gamma)-d_{\mathfrak p}(b)\bigr)_+
=\bigl(d_{\mathfrak p}(Y)-d_{\mathfrak p}(b)\bigr)_+.
}
\]
证明分两种情况：若 $d_{\mathfrak p}(Y)>d_{\mathfrak p}(b)$，则 $Y$ 的极点严格强于 $Xb$，所以 $d_{\mathfrak p}(\gamma)=d_{\mathfrak p}(Y)$；否则 $\gamma$ 的极点不强于 $b$。此恒等式不需要 $(A,X)$ 本原，也不限制素数大小。

因此正超额完全由 $Y$ 中未被 $b$ 保留的分母层刻画，且支撑于
$p\le T_{\rm prev}=h(4m-1)+r$。总差仍可能有负贡献；不能把正部分之和直接等同于总差。

## 4. 逐分支非正断言的实际反例

取原序列
\[
M=12,\quad q=(1,0),\quad m=7,\quad p=137.
\]
此时 $K=\mathbb Q(\sqrt3)$、$h=6,r=2$，$T=170$、$T_{\rm prev}=164$。唯一被 $137$ 整除的求和下标是 $k=137$，其尾段从
$J=\lceil(137-2)/6\rceil-7=16$ 开始，且 $U_q(137)=u_5=1$。

直接以整数二项式求和独立计算得到
\[
A\equiv32\pmod{137},\qquad X\equiv14\pmod{137},
\]
\[
\sum_{j=16}^{21}\binom{21}j\binom{28+j}{21}
\equiv16851=137\cdot123\pmod{137^2},
\]
\[
W_{\rm prev}:=\sum_{j=16}^{20}\binom{20}j\binom{27+j}{20}
\equiv5864\pmod{137^2},\qquad
W_{\rm prev}\equiv110\pmod{137}.
\]
完整和乘 $137^2$ 后，其余下标的项模 $137^2$ 均为零。故
\[
v_{\mathfrak p}(B)=-1,\quad
v_{\mathfrak p}(Y)=-2,\quad
v_{\mathfrak p}(b)=-1,\quad
v_{\mathfrak p}(\gamma)=-2.
\]
另外 $3^{68}\equiv-1\pmod{137}$，所以 $137$ 在 $K$ 中惰性，唯一分支的剩余次数为二。于是
\[
v_{137}\!\left(\frac{N\mathfrak d(\gamma)}{N\mathfrak d(b)}\right)=2.
\]
这也用原有限和的有理数对 $(1,\sqrt3)$ 独立复算：$B,Y,\gamma$ 的两坐标赋值依次为 $(-1,0),(-2,0),(-2,0)$。

**审查结论：**正部分恒等式成立；逐分支分母超额总是非正的断言被同一原序列的精确实例否定。该单阶反例不决定总差的次线性、线性增长、上密度或任何无限子列性质。一般主缺口仍未闭合。
