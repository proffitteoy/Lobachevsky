# 返回 cusp 的全阶全纯性与三个 cusp 的合法 disk domain

2026-10-03。本稿补充一个必须区分的正向结论：返回 trace 的算术 Taylor 系数含未知 L-period，**并不妨碍原 Hrep 在返回 cusp 全纯**。已有精确 transport 足以证明整个展开；不需要逐项边界导数，也不要求非 base cusp 的函数值属于系数数域。

## 1 全阶 transport 直接消除全部 log 项

记 L=L(2,χ₋₃)，κ=ρ√3，a=9√3/32，

Hrep=V−aU4−(κ−a)U2，P=[[1,0],[12,1]]，j=12τ+1。

在 P 下 x,r 不变，w,s 翻号，F(Pτ)=jF(τ)。已证明的 exact identities 为

V(Pτ)+V=F[G+(6G+3iπ²/4)τ]，

U2(Pτ)−U2=6LτF，

U4(Pτ)+U4+4U2=F[3L+(6L+8i√3π²/9)τ]。

因此，在尚未施加原 period 关系时，已有完整恒等式

Hrep(Pτ)+Hrep(τ)
 =2(3a−κ)U2+(G−3aL)F+6(G−κL)τF。

a 的取值恰好使纯π²·τF项归零。右侧唯一非 q-periodic 项是6(G−κL)τF。在 G=κL 的原有理关系假设下，它也归零，从而

Hrep(Pτ)=−Hrep(τ)+2(3a−κ)[U2(τ)−L F(τ)/2]。

右侧是完整的 convergent q-series；没有任何残余 q^n log q。P∞=1/12，该 cusp 在原 full curve K₀ 上宽为1，因此 q=e^{2πiτ} 正是返回 cusp 的局部参数。**Hrep 在这个指定返回 lift 全纯。**

返回值为

Hrep(1/12)=G−27√3L/32=√3(ρ−27/32)L。

这个数无需已知代数性。CDT arithmetic 条件检查的是原 base 的 Taylor coefficients；这里检查的是 analytic continuation 的全纯性。

## 2 原 target 与算术输入

Hrep 中 U4、U2 的系数之和为κ，所以原τ=0 target仍由同一个 G=κL 关系消log。由已核验的 C/E Apéry remainder 值，其值为

Hrep(0 cusp)=π²(ρ/18−3/64)。

原base x=0、r=s=1 的 Hrep 属 Q(√3)[[x]]，且有 d_floor(n/2)² 的真实all-prime denominator bound。Hrep、θ_xHrep 两列的 type 参数均为1/2，总和1。

源方程为

L₀Hrep=e−a c_s+(3a−κ)c2。

三种代数 characters均非零；实际ρ<3/4<27/32排除c2系数退化。旧的 Legendre irreducibility/forced-log²论证给rank5 basis Hrep,θ_xHrep,c2,c_s,e。在返回cusp，x仍是一次参数，c2,c_s,e 都无极点，θ_xHrep也全纯；在原target可共同乘整数unit-at-base多项式 (1−3x)² 清除这些basis的有限阶极点。这不改变type或独立性。

## 3 精确群与获准的三个 lifts

令 T=[[1,1],[0,1]]，P=U₁₂，并设

Q=P T P⁻¹=[[-11,1],[-144,13]]。

在原关系假设下：

- Hrep 在 T 下不变，因为原base q-series periodic
- Hrep 在 P²=U₂₄ 下不变，因为原target的完整局部展开全纯
- Hrep 在 Q 下不变，因为第1节的返回 q-series periodic

同样，原 x,r,s 及上述代数basis在这三个矩阵下不变。故全部函数可下降到

G_rep=<T,P²,PTP⁻¹>⊂Γ₀(24)∩kerχ₁₂。

G₁₂=<T,P> 是 free rank2 的两-cusp、一-funnel pants group。可用 |Reτ|≤1/2 与两个 isometric circles |12τ±1|=1 构成标准 Ford domain；12>4保证 circles 与竖边分离。G_rep 是自由群中令 T↦0、P↦1 的 Z/2 kernel；Schreier generators恰为上面三项，index2、rank3。

这一double cover的ends精确如下：

- ∞ cusp 的T稳定子parity0，所以分成两个cusps，代表∞与P∞=1/12，宽都1
- 0 cusp 的P稳定子parity1，所以只有一个lift，ramification2，宽24
- funnel的boundary word可取TP⁻¹，parity1，所以只有一个funnel，cover degree2

Euler characteristic为−2；三个cusps加一个funnel迫使genus0。将这三个cusps填入后所得Riemann surface是disk，且它合法映入原 K₀ curve。这里填的是路径标记的∞、0、1/12三处 lifts，不是把同一 geometric cusp 上的所有 Eichler continuations 一并视为全纯。

负sqrt3 embedding通常不满足这些消除条件，可以独立使用原q-disk。需要计算的正embedding conformal radius是上述三-cusp填充disk在base∞的半径；本文没有计算其数值。

## 4 与 trace 及 projection 的边界

旧 trace formula仍完全正确：

Hrep(Pτ)+Hrep(τ)=2(3a−κ)[U2−L F/2]。

它的Taylor常数含未知L，当前未建立这个trace在Q(√3)[[x]]的arithmetic type。不能因此宣称它“不在该数域”，也不能把它直接当作合法的新arithmetic germ。这个限制与Hrep本身在返回cusp全纯是不同命题。

填后的G_rep disk到填后的G₁₂ disk有degree2、在target0分歧的holomorphic map。但Hrep并不在P下不变，其trace也未建立数域Taylor条件。因此不能未经检查就把它归入equivariant arithmetic descent的同一germ情形。与此同时，这并不自行给出正budget。

## 5 当前 cheap-log baseline 仍然存在

原eta units满足：P4和P6在∞、0为units，在返回denominator12处的orders分别为1、−3。因此

Q_eta=P4³P6

在三个获准cusps均为非零unit，在H内也无零极点。它在新填充disk上有正规的holomorphic logarithm，且

Q_eta=1+3q⁴−8q⁶+…，log Q_eta 的type≤1/4。

故只取代数basis加Hrep的最小CDT族，仍会被这个更便宜的log输入作同rank比较所支配。新domain与全阶全纯性是真实入口；下一步仍须提供超出这个baseline的算术信息，或改变可填cusps集合，才可能形成净budget收益。

## 6 可重放核验

`check_return_holomorphy.py` 精确检查完整transport组合、唯一log项、target/return值、Schreier matrices与Q_eta在三cusps的零阶。源三条transport的证明与原核验保留在 `RETURN_CUSP_PERIOD_OBSTRUCTION_ZH.md`、`check_return_transport.py`。该旧稿只限制trace算术使用，不应被解读为cusp不可填。
