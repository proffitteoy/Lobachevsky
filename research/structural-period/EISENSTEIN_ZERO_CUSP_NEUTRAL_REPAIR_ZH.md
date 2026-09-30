# 同时保留 mixed γ 核并填入最近两个 zero cusps

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。新自足构造，已通过独立审定。输入为已审 [EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)。本稿保留原 η 系数为1；不假设其它 period 方向为零。它构造实际额外正则分支，不宣称已经获得大于 e 的容量或完整 CDT 预算。

## 0. 全参数结果

对每个 M≥3 及原有理方向 c，使用同一 Bertrand 素数 M<d<2M，可在已有 mixed neutral 空间中再加入显式有理组合，使最终 G† 同时满足：

- 原 period 仍为 η_c，系数严格为1；
- 同一 blind γ 的完整 rational cocycle 为零；
- 在 η_c=0 下，B†=A_theta G† 于 −1/2 和 +1/2 两个 zero cusps 经有限覆盖后全纯；
- q 首项非零，目标1/16的 primitive指数仍为1/(nL)，系数非零。

因此这两条奇相位 zero-cusp 分支不能被群内 κ 偶数的条件排除。Taylor字段、显示分母率和安全level仍与 mixed稿相同。实际商曲面与全部地方/能量仍须另建。

## 1. 半平移的精确恒等式

沿用 F_w、G_w=F_w−2F_w(2τ)，η_w=iD(w)。按 m 的奇偶拆分，绝对收敛给
\[
 \boxed{G_w(\tau+1/2)=-F_w(\tau)
 +\tfrac12F_{w^2}(2\tau)-\tfrac12F_{w^2}(4\tau).}
\]
令
\(A_w=2\pi^2B_3(x)/3\)、w=e(x)，取已审 S 展开
\(F_w(\varepsilon)=-A_w/\varepsilon-\eta_w+C_w\varepsilon-\varepsilon R_w(-1/\varepsilon)\)。于是
\[
 G_w(1/2+\varepsilon)=\frac{P(w)}\varepsilon+\eta_w
 -(C_w+C_{w^2})\varepsilon+\varepsilon\cdot(\text{收敛 cusp 级数}),
\]
\[
 \boxed{P(w)=A_w-A_{w^2}/8.}
\]
两个 w² 的 η 常数精确相消，不需要 η_{w²}=0。对于0<x<1/2，
\[
 \boxed{P(e(x))/\pi^2=x/4-x^2/2.}
\]
平凡 root 对应零函数，另作零定义；本稿所用非零小指标都在上述开区间内。

设 U=ST²S⁻¹，U∞=−1/2。局部参数满足
\(U z+1/2=1/[2(1-2z)]\)。A_theta 的变换只带明确 weight因子及 vanishing theta分支，故 P(w)/ε 对应 t·log²t，η_w 对应 t·logt。有限覆盖不能消除非零 log项。若总 P 与总 η 同时为0，余下项是有限 Puiseux幂级数，B 在该 cusp 全纯。

## 2. 奇数 dilation 的极点作用

保持 mixed 记号
\[
 N=4M,\quad L=2Nd,\quad H=2d^2,\quad n=d^2,\quad C=LH.
\]
n 是奇数。对 U_j=G_{w_j}(nτ)−G_{w_j}(τ)，在 τ=1/2+ε 有 nτ≡1/2+nε mod Z，因此
\[
 P(U_j)=(1/n-1)P(w_j),\qquad \eta(U_j)=0.
\]
对小指标 V_j=U_{j+1}−2U_j+U_{j−1}，只要 (j+1)/L<1/2，二阶差分给
\[
 \boxed{P(V_j)=\pi^2h,\quad h=(1-1/n)/L^2>0.}
\]
所有本稿使用的 j≤11 都满足该条件。

记原方向的有理数 p_c=P(G_c)/π²。保持已审 γ 消去系数 λ₁、λ₂，先取
\[
 \lambda_0=-\lambda_1-\lambda_2-p_c/h.
\]
则 \(\widehat G=G_c+\lambda_1V_{j_1}+\lambda_2V_{j_2}+\lambda_0V_1\) 同时满足 Qγ=0、P=0，且 η仍等于原η_c。这个 λ₀不能再任意取大，故还须下面的自由方向确保最终两项非零。

## 3. 第三列的全参数延伸

令 s=N mod d，t_k=kN mod d，j_k=⌊kN/d⌋。对 k=1,2,3，mixed稿的三角 DFT 证明原样成立：k<2d、t_k≠0，两个临界位置仍分别位于2dt_k两侧。特别第三列为
\[
 \operatorname{col}(V_{j_3})=-\frac4C v_3,
\quad v_3=(3,H-2dt_3-3)^T.
\]
记原两列去掉 −4/C 后为
\[
 v_1=(1,H-2ds-1)^T,\quad
 v_2=(H-2,2dt_2+2)^T.
\]
以下恒等式既保留完整两坐标，也保留新的 pole 条件。

## 4. j₁=2 时的自由修复方向

取
\[
 \mu_1=\det(v_2,v_3),\quad
 \mu_2=\det(v_3,v_1),\quad
 \mu_3=\det(v_1,v_2),
\]
\[
 \boxed{W=\sum_{k=1}^3\mu_kV_{j_k}
 -(\mu_1+\mu_2+\mu_3)V_1.}
\]
二维 determinant 恒等式给 Σμ_kv_k=0，且全部 V 的 pole相同，所以
\(Q_\gamma(W)=0\)、\(P(W)=0\)、\(\eta(W)=0\)。

W 的 U₁ 系数为 w₁=3μ₁+2μ₂+2μ₃，因为 j₁=2，另外两个 j至少4。令
\(u=\lfloor2s/d\rfloor\)、\(v=\lfloor3s/d\rfloor\)，直接展开得到
\[
 \boxed{w_1/H=H(1+3v)-14ds-5+7u-8v.}
\]
此数对全部参数非零：

- u=0 时右侧为奇数；
- u=1,v=1 时为 \(2[d(4d-7s)-3]\)，d≥5为素数，不整除3；
- u=1,v=2 时为 \(14[d(d-s)-1]>0\)。

所以自由方向的 primitive root₁ 系数严格非零，不是 generic 断言。

## 5. j₁=3 时的更短方向

此时3d<N。三角和中 j=2 仍位于未跨界区间，故 V₂ 与 V₁ 一样都在 γ 核中。取
\[
 W=V_2-V_1.
\]
二者 pole 相同，故 P(W)=0，且 U₁ 系数为3。它同样保持原period并提供非零primitive修正。

## 6. q 首项非零与有限选择

把 W 写成 Σ a_jU_j。两种构造均有 a₁≠0，且最高指标 K≤j₃+1≤12。因为 n>1，其 q首项为
\[
 -\sum_{j=1}^K a_j(\zeta_L^j-\zeta_L^{-j}).
\]
这对应一个非零 Laurent多项式；乘以 z^K 后得到次数至多2K≤24的非零有理多项式。而
\[\varphi(L)=\varphi(8M)(d-1)\ge32.\]
故它不可能在 ζ_L 消失。这一步明确比较的是2K，不是最高正指数K。

因此 \(G^\dagger=\widehat G+\rho W\) 的 q首项和共同root-order nL中 ζ_{nL}^1 的系数，都是ρ的非恒零仿射函数。最多两个ρ值不合要求，从ρ∈{0,1,2}中用精确代数零测试选择一个即可。

最终原η系数仍为1；Qγ=0与P=0均保留。root₁系数乘n，目标primitive Puiseux项非零，故精确J仍为nL。非零q首项也保留显示共同分母率1，不可冒称得到纯dilation的1/n率。

## 7. ±1/2 同时正则与实际 t 参数

所有 G 项及 A_theta 均有τ周期1，故 B†(τ+1)=B†(τ)。正则性从−1/2传到+1/2无须任何新的period关系。更精确地，在 PSL₂ 中
\(TU=U^{-1}T^{-1}\)，而
\[
 t(T\tau)=\frac{t(\tau)}{16t(\tau)-1}=-t+O(t^2).
\]
所以局部 t 坐标只差一个解析单位，有限 Puiseux正则性被保留。

还可独立核对反射：所有有理混合系数使 B†/i 的 q及t Taylor系数为实数，故 B†(−\barτ)=−\overline{B†(τ)}，且 t(−\barτ)=\overline{t(τ)}。两 cusp确为共轭位置，仍没有新增η方向假设。

选择足够大的安全principal宽度，例如4nL，两个共轭于T^{4nL}的parabolic在这两条无log局部分支上固定B†；局部恒等再由上半平面解析延拓给全局 scalar symmetry。可在相应商面填入这些合法cusp。它们与base∞不必同轨道，规范root值对应κ(U)=1与κ(U^{-1})=−1，故是原最近±1相位，而非只在base返回子群中寻找oddκ。

## 8. 未完成的几何及算术部分

本稿证明的是两个实际可填的额外zero-cusp分支，以及保住γ核、原period和最终非零系数的全参数修复。它没有给出新多生成元群的完整基本域、全部剩余cusps、实际uniformization导数或能量。

加入新parabolic不自动提高半径到e，也不使所有共轭都拥有原η=0。迭代积分在多个zero lifts处的值仍需重核。新的合法surface与全部地方预算必须另外构造，不能把‘最近两点省略证明不再适用’写成‘CDT已经成功’。
