# 路线七续推：多尖点圆盘、完整有理 Tate cocycle 与线性修复的精确边界

> 阅读维护：2026-10-20。来源：[逐字节原件](../CONTINUATION_MULTICUSP_GEOMETRY_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


2026-10-18。本稿继续上一轮共同源研究。本文没有证明 Milnor 猜想 B。本文推导全部奇尖点的整数有限部判据、任意奇和 dilation 配对的真实多尖点圆盘及预算界、根单位平均的真实等级成本，并给出全 cocycle 的另一种短证明与二次尖点项的显式初等注入。

**与旧稿的关系。** 2026-09-30 的 `research/structural-period/EISENSTEIN_EXPLICIT_COCYCLE_ZH.md`、`EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md` 已证明完整 cocycle、有理下降和固定整数格；`EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md` §2 已说明同一推导适用于 Γ₁(m)∩Γ₀(2m)。所以本文 §§5–6 的全 cocycle 存在、有理性和等级范围不能作为首次突破。本文的贡献应准确标为 min 型整数公式、仅用正逆矩阵有限部的证明，以及 §6.1 的全偶尖点二次项注入。

记号沿用 `GENERAL_N_SOURCE_ZH.md` 与 `GLOBAL_DISK_AND_WRONSKIAN_ZH.md`。固定 N≥3、原始整数方向 c=(c_b)_{b∈I_N}，s_N=sin(2π/N)，

$$
U(m)=\frac1{s_N}\sum_{b\in I_N}c_b\sin(2\pi bm/N),\qquad
\xi=\sum_{m\ge1}\frac{U(m)}{m^2},\qquad
g(\tau)=\sum_{m\ge1}\frac{U(m)q^m}{m^2(1+q^m)}.
$$


仍取 q=e^{2πiτ}、x=λ(2τ)/16、F=θ₃(2τ)²、D=q d/dq。系数域为 K=Q(ζ_N+ζ_N^{-1})。关系 ξ=0 等价于用户的原 Lobachevsky 关系。

## 1. 全部奇尖点的整数判据

设 C≥1 为奇数，(a,C)=1。令 j=1,…,(C−1)/2，并把 a j mod C 唯一写成 ε_j k_j，其中 ε_j∈{1,−1}、1≤k_j≤(C−1)/2。定义整数线性泛函

$$
J_{C,a}(c)=\sum_{b\in I_N}c_b\sum_{j=1}^{(C-1)/2}
(-1)^{j+1}\varepsilon_j\bigl(\min(bC,k_jN)-2bk_j\bigr).
$$


### 定理 1

沿上半平面趋于 a/C 的非切向方向，g 具有有限极限，并且

$$
\boxed{g(a/C)=\frac\xi2+\frac{i\pi^2}{NCs_N}J_{C,a}(c).}
$$


特别地，全部奇尖点的 Tate 有限部属于同一条一维 Q 空间 (iπ²/s_N)Q。无需随尖点扩大系数域。

**证明。** C 为奇数，所有 C 次根都不等于 −1，因而 kernel z/(1+z) 在所涉及有限相位的径向段上一致有界。在任一固定非切向锥内也有同样结论：先把 m Im(τ−a/C) 很小的项用有限相位离 −1 的正距离控制，剩余项用 |q^m| 与 1 的正距离控制。由 Σ|U(m)|/m²<∞ 可用支配收敛。对 z^C=1，几何级数给

$$
\tan(\pi am/C)=2\sum_{j=1}^{(C-1)/2}(-1)^{j+1}\sin(2\pi ajm/C).
$$


使用 z/(1+z)=1/2+(i/2)tan(arg(z)/2)，乘积化和，以及绝对收敛的 Bernoulli Fourier 公式 Σ_{m≥1}cos(2πtm)/m²=π²B₂({t})。若 0≤u,v≤1/2，则

$$
B_2(\{u-v\})-B_2(\{u+v\})=2\min(u,v)-4uv.
$$


代入 u=b/N、v=k_j/C，即得所列整数公式。C=1 时空和为零。证毕。

### 推论 1：实际全阶全纯的双重条件

若 a/C 是奇分母尖点，则 F 在该尖点的权一 slash 展开的常数非零。在任何共同有限等级上，Bol 恒等式说明 (cτ+d)g(Aτ) 是次数至多二的多项式加收敛 cusp Fourier 级数。上面有限极限排除二次项，有限极限等于零恰排除一次项。因此

$$
\boxed{Fg\in\mathcal O^{\mathrm{an}}_{a/C}
\iff (\xi,J_{C,a}(c))=(0,0).}
$$


最后用到 U、ξ 和 J 都为实数。这个公式给出同一原始共同源的全部奇有理好尖点的精确整数筛选条件。它本身没有给这些尖点生成群的共形半径下界。

**导数警告。** 上述支配收敛只用于有限部。把 g 的导数形式级数在根单位处逐项求和，不能据此计算实际边界导数；m 与 1/Im τ 同阶的尾项可能留下未知周期。后文完整 cocycle 的证明只使用 γ 与 γ⁻¹ 的有限部，不交换这一导数极限。

## 2. 任意奇和配对的真实多尖点群

取不同正整数 d,e，使 C=d+e 为奇数，置

$$
b_{d,e}(\tau)=g(d\tau)+g(e\tau),\qquad
H_{d,e}=F b_{d,e},\qquad
M=\operatorname{lcm}(4,2Nd,2Ne).
$$


对每个 C 次根 ζ，ζ^{em}=ζ^{-dm}，故两个有限部之和严格为 ξ。由 Bol 恒等式，在 ξ=0 下，**同一个** H_{d,e} 在全部 a/C（包括非既约写法所表示的点）全阶全纯。

设 r=a/C 约分后为 a_r/c_r。其 Γ₁(M) 抛物宽度可取 w_r=M/gcd(M,c_r)，并令 B_r=w_rc_r²。对应抛物元可取

$$
P_r=\begin{pmatrix}1+rB_r&-r^2B_r\\B_r&1-rB_r\end{pmatrix}.
$$


矩阵整性来自 B_r=w_rc_r²；对角元模 M 为 1，下左元模 M 为 0。故 P_r∈Γ₁(M)。定义

$$
G_{d,e}=\langle T,P_0,P_{1/C},\ldots,P_{(C-1)/C}\rangle.
$$


### 定理 2

若 M>4C，则 G_{d,e} 有一个明确的 Ford 基本域，签名为亏格零、C+1 个尖点和一个 funnel。填入全部 C+1 个尖点得到圆盘 X_{d,e}。在 ξ=0 下，x 和 H_{d,e} 均下降为 X_{d,e} 上的全纯函数。

**证明。** 每个 P_r 的两个等距圆以 r±1/B_r 为圆心、半径为 1/B_r，并在 r 相切。由于 B_r≥M，两个相邻 cusp 的全部圆区间相距严格为正：4/M<1/C。取长度为 1、竖边位于两个相邻 cusp 中点的竖带；最靠边的圆也严格留在带内。T 配对竖边，P_r 配对对应两圆。所有配对相邻、不交织，ping-pong 给自由群，边配对给亏格零、C+1 个 puncture 和一个普通边界分量。最后一个端为 funnel；填 cusp 后为 bordered 圆盘的内部。

上节已经证明 H_{d,e} 在整个上半平面被每个 P_r 固定，故所有返回词也固定同一函数。x 在上半平面无极点，所有填入的奇分母 cusp 均映到 x=1/16，原点 cusp 映到 x=0。因此 x 全纯。证毕。

N≥5 时，写 d=gu、e=gv，gcd(u,v)=1、u<v，则 u+v≥3，

$$
\frac MC\ge\frac{2Nuv}{u+v}\ge\frac{4N}{3}>4.
$$


所以全部非平凡 N≥5 的这类配对都满足条件。N=3、4 时原 I_N 只有一个元素，其正性直接排除原关系；本稿不依靠这些低等级例外取得一般结论。

## 3. 多尖点半径的有效包络

令 R_{d,e} 是上述圆盘在 base cusp、以 q（等价地 x=q+…）为局部参数的共形半径。对实数 L>4，令 $\mathcal R_L$ 是实参数双抛物群 ⟨T,U_L⟩ 填两个 cusp 后、以 q 为局部参数的共形半径。

### 定理 3

$$
\boxed{\log R_{d,e}\le\frac1C\log\mathcal R_{M/C}.}
$$


**证明。** 令 t:τ↦τ+1/C。因为 B_r/M=c_r²/gcd(M,c_r) 是整数，P_{a/C}=t^a U_M^{B_r/M}t^{-a}。因此

$$
G_{d,e}\subseteq\langle t,U_M\rangle.
$$


后一个群经 z=Cτ 共轭为 ⟨T,U_{M/C}⟩。群包含给填后圆盘之间的全纯投影。base 的 cusp 宽度分别为 1 和 1/C，故这张投影在 base 的局部分歧阶为 C，其局部坐标关系为 Q=q^C。把两张圆盘分别用单位圆盘均匀化，投影的首项为 (R_{d,e}^C/\mathcal R_{M/C})z^C。高阶 Schwarz 引理给 R_{d,e}^C≤\mathcal R_{M/C}。证毕。

这个论证只对本节构造的多尖点群给上界，没有约束原共同源所有其他可能的解析地图。

上一稿 Green 函数级数及 continuant 证明对实参数 L 同样成立。设

$$
\lambda_L=\frac{L-2+\sqrt{L(L-4)}}2,\qquad
\mathcal B(L)=\frac{2\pi^4}{3L^2}\frac1{1-(\pi^2/(3\lambda_L))^2}.
$$


只要 λ_L>π²/3，就有 log$\mathcal R_L$≤$\mathcal B(L)$。几何证明中“0 与 ∞ 为不同 cusp”代替整数 gcd 的那一步，保证双陪集下行比值不是整数。$\mathcal B$ 在所用区间严格递减；L≥8 时 $\mathcal B(L)<120/L^2$。

### 推论 2：所有奇和配对的两慢行纯 LCM 证书都失败

对 N≥5，

$$
\boxed{\log R_{d,e}<\frac2{\min(d,e)}.}
$$


**证明。** 仍写 d=gu<gv=e。若 u≥2，则 L=M/C≥Nu≥5u≥10，所以

$$
\min(d,e)\log R_{d,e}
<\frac{120}{N^2u(u+v)}<2.
$$


若 u=1，则 v≥2，L≥20/3，且 λ_{20/3}=(7+2√10)/3>13/3。用 π²<10 得 $\mathcal B(20/3)<169/46$，故

$$
\min(d,e)\log R_{d,e}<\frac{169}{46(1+v)}\le\frac{169}{138}<2.
$$


H_{d,e} 与 θH_{d,e} 的 LCM type 均可取 (1/min(d,e),1/min(d,e))，代数源行全部整。与上一稿相同，非零原方向通过至少一个非零周期嵌入证明实际 rank=r₀+2。对指定纯 LCM 阵列，整源基准迫使任何获胜证书满足 S>2/min(d,e)，与本次完整多尖点圆盘的上界冲突。证毕。

## 4. 均匀根单位平均的真实成本

对奇整数 C≥1，定义

$$
P_Cg(\tau)=\frac1C\sum_{j=0}^{C-1}g(\tau+j/C).
$$


有限 Fourier 投影和奇数根单位的几何级数给精确恒等式

$$
P_Cg(\tau)=g_{V_C}(C\tau),\qquad
V_C(n)=\sum_{a\mid C,\ (n,C/a)=1}\frac{U(an)}{a^2}.
$$


V_C 是奇 NC 周期序列，C²V_C(n)∈O_K，并且

$$
\sum_{n\ge1}\frac{V_C(n)}{n^2}=\xi.
$$


最后一个等式直接按 a=gcd(m,C) 重排绝对收敛级数，因而无需原关系。若 gcd(C,N)=1，V_C≠0：在 n=Ck 上只有 a=C 一项，V_C(Ck)=U(C²k)/C²，而乘 C² 可置换模 N 剩余类。

因此 F P_Cg 的两慢行 type 确实为 (1/C,1/C)，固定 C² 分母不影响渐近费用。但是实际可证明共同等级为

$$
M=\operatorname{lcm}(4,2NC^2)=M_0C^2,\qquad M_0=\operatorname{lcm}(4,2N).
$$


所有 a/C 的同一边值都等于 ξ/2，故 ξ=0 下得到上一节相同的 C 点 Ford 圆盘。它满足

$$
\log R_{P_Cg}\le\frac1C\log\mathcal R_{M_0C}
<\frac{120}{M_0^2C^3}<\frac2C.
$$


所以均匀根单位平均取得的低 type 与 NC² 等级一起核算后，仍不能使这套两慢行纯 LCM 证书获胜。

## 5. 整个 Γ₁(M) 上的完整有理 Tate cocycle

现在回到原始 g，固定 M=lcm(4,2N)，并置 κ=iπ²/s_N。对 γ=(a b;c d)∈Γ₁(M)，定义

$$
p_\gamma(\tau)=(c\tau+d)g(\gamma\tau)-g(\tau).
$$


因为 D²g 是同群权三模形式，Bol 恒等式严格给 p_γ∈C[τ]、次数至多一。

### 5.1 偶分母的有理有限部

若 C 是 2N 的倍数、(a,C)=1，则在 ζ_C^{am}=−1 的所有 m 上有 N|m，所以 U(m)=0。删除这些恒零项后，其余有限相位的 kernel 一致有界，可以支配收敛。

把 tan 在 pole 类人为设为零，离散 Fourier 恒等式为

$$
\widetilde{\tan}(\pi am/C)=
2\sum_{j=1}^{C/2-1}(-1)^{j+1}\left(1-\frac{2j}{C}\right)
\sin(2\pi ajm/C).
$$


令 a j mod C=ε_j k_j，1≤k_j<C/2，ε_j=±1，并定义整数

$$
J^{\mathrm{ev}}_{C,a}(c)=\sum_{b\in I_N}c_b\sum_{j=1}^{C/2-1}
(-1)^{j+1}(C-2j)\varepsilon_j
\bigl(\min(bC,k_jN)-2bk_j\bigr).
$$


与定理 1 相同的 Bernoulli 计算给

$$
g(a/C)=\frac\xi2+\kappa\alpha(a/C),\qquad
\boxed{\alpha(a/C)=\frac{J^{\mathrm{ev}}_{C,a}(c)}{NC^2}\in\mathbb Q.}
$$


α 具有周期 1 且为奇函数。该式对 c<0 的有理点按 α(a/c)=−α(a/|c|) 解释。

### 定理 4：完整 cocycle 的明确公式

若 γ=(a b;c d)∈Γ₁(M)、c≠0，则

$$
\boxed{
p_\gamma(\tau)=\frac\xi2(c\tau+d-1)
\ +\kappa\bigl((c\tau+d)\alpha(a/c)+\alpha(d/c)\bigr).
}
$$


若 c=0，则 γ=T^b，p_γ=0。于是 h=g−ξ/2 的整个 cocycle 无条件属于 κQ[τ]_{≤1}。

**证明。** 写 p_γ=A_γτ+B_γ。沿 τ→i∞，g(τ)→0，而 γτ→a/c，故

$$
A_\gamma=c\left(\frac\xi2+\kappa\alpha(a/c)\right).
$$


同样对 γ⁻¹=(d −b;−c a) 应用有限部，得到

$$
A_{\gamma^{-1}}=-c\left(\frac\xi2-\kappa\alpha(d/c)\right).
$$


实际 cocycle 恒等式给 p_{γ⁻¹}=−(−cτ+a)p_γ(γ⁻¹τ)，所以 A_{γ⁻¹}=−dA_γ+cB_γ。解出 B_γ 即得公式。全过程没有使用实际边界导数。证毕。

### 5.2 有限生成元的共同整数分母

取 Γ₁(M) 任意明确的有限生成集 γ₁,…,γ_t，记其非零下左项为 c_i，置

$$
Q_N=N\operatorname{lcm}_{i:c_i\ne0}|c_i|^2.
$$


则对所有生成元，Q_N·P_{γ_i}∈Z[τ]_{≤1}，其中 P_γ 为定理 4 的 κ 项。由于 SL₂(Z) 对一次多项式的 slash 作用保持整数格，cocycle 乘法及逆元公式进一步给

$$
\boxed{Q_NP_\gamma\in\mathbb Z[\tau]_{\le1}\quad(\gamma\in\Gamma_1(M)).}
$$


这个分母与原整数方向的大小无关。生成集可以完全有限构造：左陪集 Γ₁(M)\SL₂(Z) 由模 M 的 primitive bottom row (c,d) 参数化，数量 ν=M²∏_{p|M}(1−p^{-2})。以右乘 S,T 作广度优先搜索选 Schreier 代表，生成元 rS\overline{rS}^{-1}、rT\overline{rT}^{-1} 即可。所列 Q_N 因而是明确可计算的有限整数；本文不声称它是最小分母。

## 6. 解析椭圆截面及不能免费代数化的边界

令

$$
z(\tau)=\frac{Q_N}{\kappa}\left(g(\tau)-\frac\xi2\right).
$$


定理 4 给 (cτ+d)z(γτ)−z(τ)∈Zτ+Z。因此 z 定义通用椭圆族 C/(Zτ+Z) 在 Y₁(M) 上的一个真实解析截面。这个构造无条件成立。ξ=0 的作用是将所取解析提升的原点常数项从 −Q_N ξ/(2κ) 变成零；它不自动使截面成为代数截面。

在任意 cusp，用 A∈SL₂(Z) 运输，Bol 展开一般为

$$
(c_A\tau+d_A)z(A\tau)=A_2\tau^2+A_1\tau+A_0+\Phi(e^{2\pi i\tau/w}).
$$


A₂ 由该 cusp 的权三源常数项决定。若 A₂≠0，在 Tate 乘法坐标中出现 exp(const·(log q)²)。有限分歧只能替换 log q 为整数倍，不能消除二次项。代数截面经有限基变换的 Tate 参数必须为 q 的有理次幂乘可逆收敛 Puiseux 级数；其对数仅有一次 log。因此不能对这样的解析截面直接使用代数截面的 Mordell–Weil 定理。

这里故意不把“解析 cocycle 可整化”与“截面代数”混同，也不对未核准的 normal function 宣称 admissibility。

### 6.1 全部二次项的显式公式与初等注入

以下 A₂ 表示 τ² 的系数，不是 τ²/2 的系数。设 A=(a b;c d)、c>0。若 c 奇，则 A₂=0。若 c 偶，则

$$
\boxed{A_2=\frac{4Q_N}{3}\sum_{b\in I_N}c_b
\left[B_3\left(\left\{\frac{cb}{2N}\right\}\right)
-B_3\left(\left\{\frac{cb}{2N}+\frac12\right\}\right)\right]\in\mathbb Q.}
$$


该系数与 ξ 无关，故假定原关系不会改变它。

**证明。** 在 a/c 处写 q=ζ_c^a e^{-t}，极点项恰为

$$
g(\tau)=-\frac{P_c}{t}+O(1),\qquad
P_c=\sum_{m\equiv c/2\,({\rm mod}\,c)}\frac{U(m)}{m^3}.
$$


当 τ=A z 时，t=2πi/[c(cz+d)]，因此 (cz+d)g(Az) 的 z² 系数为 −c³P_c/(2πi)。减去 ξ/2 只改变一次项；再乘 Q_N/κ，得 A₂=Q_Ns_Nc³P_c/(2π³)。

用 residue 指示函数的有限 Fourier 展开，以及 Σ sin(2πtm)/m³=(2π³/3)B₃({t})，得到

$$
P_c=\frac{2\pi^3}{3cs_N}\sum_b c_b\sum_{j=0}^{c-1}(-1)^j
B_3\left(\left\{\frac bN+\frac jc\right\}\right).
$$


对偶 c 拆奇偶 j 后，Bernoulli distribution 公式把内和变成 (4/c²)[B₃({cb/(2N)})−B₃({cb/(2N)+1/2})]，即得结论。证毕。

特别地，令 c=2k，则更直接地有

$$
A_2(2k)=\frac{4Q_Ns_N}{\pi^3}\rho_U(k),\qquad
\rho_U(k)=\sum_{n\ge1,\ n\,\mathrm{odd}}\frac{U(kn)}{n^3}.
$$


作为 N 周期序列空间上的算子，ρ=Id+R，且

$$
\|R\|_{\infty\to\infty}\le\sum_{n\ge3,\ n\,\mathrm{odd}}n^{-3}
=\frac78\zeta(3)-1<1.
$$


所以 ρ 可逆，并且 $\|\rho_U\|_\infty\ge(2-7\zeta(3)/8)\|U\|_\infty$。因此任何非零原 U 必有 1≤k≤N，使 A₂(2k)≠0。**原解析椭圆截面无论 ξ 是否为零，必保留一个这样的二次尖点项。**

这个注入也覆盖全部有限常数 dilation 组合：

$$
\sum_j\lambda_jg_{U_j}(d_j\tau)=g_V(\tau),\qquad
V(n)=\sum_{j:d_j\mid n}\lambda_jd_j^2U_j(n/d_j).
$$


V 是一个有界奇周期序列。若所有二次项消失，则 ρ_V=0，故 V=0，进而整个组合函数为零。这不需要调用 Eisenstein 子空间理论。

### 定理 5：线性 Eisenstein 修复无法消除全部二次尖点项

固定任意有限个原始 Eisenstein 共同源及其整数 dilation、有限平移，放在一个共同 congruence level 上。设 b 是它们的常数系数线性组合，并采用原点 q 级数的零常数规范。若 D²b 仍为权三 Eisenstein 形式，且 b 的所有 cusp Bol 二次系数都为零，则 b=0。

**证明。** 二次系数全零等价于 D²b 的所有 cusp 常数项全零，因此 D²b 是 cusp form。同时它属于 Eisenstein 子空间。对权 k>2，Eisenstein 子空间与 cusp 子空间正交：将每个 cusp Eisenstein 级数的 Petersson 配对展开到条带，cusp form 的零 Fourier 常数项给零；绝对收敛及 cusp 衰减保证展开合法。故 ⟨D²b,D²b⟩=0，得到 D²b=0。于是 b 是 τ 的一次多项式；T 周期性及零常数 q 规范进一步给 b=0。证毕。

这条限制适用于常数线性的原 Eisenstein 源空间。非线性 Wronskian、非恒定系数系统以及引入真正新 cusp 源的构造不在该定理范围内；这些构造必须重新证明其原关系判据、全部 cocycle 和完整费用。

## 7. 偶 N 的半等级特征与一个真正更大的圆盘

这一节明确计算新尖点的实际源分支。它不能通过把 Γ₁(2N) 的同源公式错误地套到 Γ₁(N) 来获得。

### 7.1 格点源给出的完整二次特征

设 N 偶。因为所有 primitive b 都为奇数，U(m+N/2)=−U(m)。定义

$$
L_U(\tau)=\sum_{m\ge1}\frac{U(m)q^m}{m^2(1-q^m)},\qquad
E_U=D^2L_U.
$$


有 g=L_U−2L_U(2τ)，以及绝对收敛的权三格点表达式

$$
E_U(\tau)=\frac1{8\pi^3i}\sum_{(m,k)\in\mathbb Z^2\setminus\{(0,0)\}}
\frac{U(m)}{(m\tau+k)^3}.
$$


因 U(0)=0，m=0 的项为零。设 γ=(a b;c d)∈Γ₁(N)。在 E_U(2τ) 的变换中，格点重编号后 m 的剩余类改变 c k/2，而 d≡1 mod N。因此，当 c/N 为偶数时 E_U(2τ) 保持；当 c/N 为奇数时，原格点的 k 偶奇带上 (−1)^k。拆 k 的奇偶得到

$$
E_U(2\tau)|_3\gamma=\frac14E_U(\tau)-E_U(2\tau)
\quad\text{若 }c/N\text{ 为奇数}.
$$


于是 f=D²g=E_U−8E_U(2τ) 满足

$$
\boxed{f|_3\gamma=\chi(\gamma)f,\qquad
\chi(\gamma)=(-1)^{c/N}\quad(\gamma\in\Gamma_1(N)).}
$$


这里 χ 确为群特征，因为 N 偶而 a,d 均为奇数。特别地，原来的无特征子群为 Γ₁(N)∩Γ₀(2N)；这与旧稿已说明的群范围一致。

对 C 为 N 的任意倍数，潜在 pole 类上仍有 U(m)=0，所以 §5.1 的 α 有限部公式继续成立。对正逆矩阵重复 §5.2 的有限部论证，而在逆 cocycle 中保留 χ，便得更一般的实际公式

$$
\boxed{
(c\tau+d)g(\gamma\tau)=\chi(\gamma)g(\tau)
+\frac\xi2\bigl(c\tau+d-\chi(\gamma)\bigr)
+\kappa\bigl((c\tau+d)\alpha(a/c)+\chi(\gamma)\alpha(d/c)\bigr).
}
$$


此处 c≠0；T 的公式仍是周期性。该式描述完整解析函数，因而描述全部返回分支，并非有限阶 jet。

### 7.2 半抛物有限部的闭式

记

$$
\ell_N(c)=\sum_{b\in I_N}(N-2b)c_b.
$$


则

$$
\boxed{\alpha(1/N)=\frac{\ell_N(c)}{2N^2},\qquad
g|_{-1}U_N=-g+\xi(1+N\tau/2)+\frac{\kappa\ell_N(c)}{2N}\tau.}
$$


为核闭式，可把 J_{N,1}^{ev}/N 看成 b 的函数。其 b 的二阶差分是 (−1)^b(N−2b)，且在 b=0,N/2 为零。满足同一边值问题的显式函数是 (1−(−1)^b)(N−2b)/4；所有 primitive b 为奇数，因此得到所列 α。常数项 ξ 也可独立由 U_N²=U_{2N} 的精确 cocycle 反解，绝不能通过丢弃边界误差取得。

当 4|N 时 F|₁U_N=F。故在 ξ=0 且 ℓ_N(c)=0 下，H=Fg 被 T 固定、被 U_N 反号。

### 7.3 N=12 的精确矩阵、Ford 图和新 cusp 分支

取方向 c=(c₁,c₅)。矩阵

$$
\gamma=\begin{pmatrix}241&220\\264&241\end{pmatrix}\in\Gamma_1(24)
$$


的行列式为 1，两个 α 相同，具体为

$$
(J_{264,241}^{ev}(e_1),J_{264,241}^{ev}(e_5))=(-31680,-6336),
\qquad
\alpha(a/c)=\alpha(d/c)=-\frac{5c_1+c_5}{132}.
$$


因此它对方向 (1,−5) 是真实零 cocycle 返回字。该方向只是精确结构例子，本文没有把它宣称为实际存在的周期关系。

它严格不属于 G₂₄：T⁻¹γ∞=−23/264 落在旧 Ford 图的普通边界区间 (−1/2,−1/12)，而 G₂₄ 的 ∞ 轨道在其 limit set 中。令

$$
\gamma_0=T^{-1}\gamma T^{-1}
=\begin{pmatrix}-23&2\\264&-23\end{pmatrix},\qquad
P=\gamma_0U_{24}=\begin{pmatrix}25&2\\-288&-23\end{pmatrix}.
$$


γ₀ 的等距圆中心为 ±23/264、半径 1/264。它们恰在 ±1/12 与 U₂₄ 的等距圆相切，因为 22/264=1/12。P 是固定 −1/12、宽度为 2 的实际抛物元。对应群

$$
K=\langle T,U_{24},\gamma_0\rangle
$$


具有相邻嵌套而不交织的 Ford 边配对：亏格零，三个 cusp（∞、0、−1/12）和一个 funnel。填 cusp 后确实是圆盘。

但还能取更大的实际群。设 G₁₂=⟨T,U₁₂⟩，并令

$$
K^*=\ker(G_{12}\xrightarrow{\chi}\{\pm1\}),\qquad
\chi(T)=1,\quad\chi(U_{12})=-1.
$$


这是 G₁₂ 的指数 2 子群，Schreier 生成元可取

$$
T,\quad U_{24},\quad
Q=U_{12}^{-1}TU_{12}=\begin{pmatrix}13&1\\-144&-11\end{pmatrix}.
$$


有 Q²=P，所以 K⊂K*。Q 不在 Γ₁(24)，但在合法无特征源群 Γ₁(12)∩Γ₀(24)。两张 ∞ cusp 的宽度均为 1，0 cusp 宽度为 24。G₁₂ 的 funnel 边界字含奇数个 U₁₂，因此该 funnel 在二重覆盖中只有一个连通提升。Euler 特征给 K* 亏格零，三个 cusp，一个 funnel；填 cusp 后仍为圆盘。

令 A=U₁₂⁻¹。新 cusp 为 A∞=−1/12。它确实不在 Γ₁(24) 的 ∞ 轨道内，但 §7.1 直接给出准确源变换：

$$
\boxed{H(A\tau)=-H(\tau)+F(\tau)
\left[\xi(1-6\tau)+\frac{\kappa(5c_1+c_5)}{12}\tau\right].}
$$


因此在 c=(1,−5)、ξ=0 下，该 cusp 的完整分支严格是 −H。局部参数为 q=e^{2πiτ}，x(Aτ)=x(τ)=q+O(q²)，并且

$$
H(\tau)=-4q+\left(-12+\frac32\sqrt3\right)q^2+O(q^3),
\qquad H(A\tau)=-H(\tau).
$$


这同时证明新 cusp 的全阶全纯及其 x 的简单零。没有用同一有限 jet 代替源运输。

### 7.4 额外零点确实改变 Cauchy 问题，但普通留数相消

旧 X₂₄ 的 x 只有一个简单零；新 X_{K*} 有两个简单零，两支分别为 H 和 −H。因此对普通全围道的 H(x)x^{−n−1}dx，两个 x=0 局部留数精确相消。多零点不能直接产生原 jet 的非零总留数。

同一例中可以合法加权。取

$$
t(\tau)=\sqrt{1-16x(\tau)}
=\frac{\theta_4(2\tau)^2}{F(\tau)}\in\mathbb Z[[q]],\qquad t(0)=1.
$$


t 在上半平面无零和极点，并在 U₁₂ 下反号。所以 tH 下降 G₁₂。它在目标 cusp 也全纯：在 K* 的参数 v=e^{−2πi/(24τ)} 中，H 只有非负奇幂，t=4v³+O(v⁹)。故 tH 的 v 阶数为偶数且至少 4，在 G₁₂ 参数 u=v² 中全纯。加权后两支乘积相同，问题回到 G₁₂ 的单零点图。

对于本节实际构造的地图，Schwarz 引理和群包含给

$$
\boxed{\log R_{24}<\log R_{K^*}\le\log R_{12}
\le\mathcal B(12)<0.506964.}
$$


严格第一不等式来自旧圆盘到新圆盘的投影：若等号，Schwarz 等号会使投影为同构，与 x 的零点数不同矛盾。后一个上界不能扩张为所有零 cocycle 群的上界。这张更大图仍不能满足原两慢行纯 LCM 证书所需的 S>2。

### 7.5 整 theta gauge 的全部 4|N 推广

若 4|N 且 N≥8，写 e=N/4，d₀=2^{v₂(e)}，使 e/d₀ 为奇数。N=4 的原关系已由单项正性排除。函数

$$
a_{d_0}(\tau)=\frac{\theta_4(2d_0\tau)^2}{F(\tau)}
$$


是 x 的代数函数，其原点 q 级数属于 Z[[q]]，常数项为 1。在上半平面无零和极点；T 固定它，而 U_N 使其乘 (−1)^{e/d₀}=−1。这由通常的 θ₄² 在变换 (1 0;2k 1) 下的 (−1)^k 特征及 F 的权一变换直接得到。

若 ξ=ℓ_N(c)=0，则 a_{d₀}H 下降 G_N。目标 K* 参数 v=e^{−2πi/(2Nτ)} 下，a_{d₀} 的首项是非零常数乘 v^{e/d₀}；H 仅有非负奇幂。所以乘积在 G_N 参数 v² 中全纯。乘这个 gauge 不增加原点的 LCM 系数上界；若建立新的微分阵列，实际代数源行和 rank 仍须一并核算，本文没有借这个乘法免除 rank 证明。

### 7.6 所有原方向的一个实际 slope 消去，但半径更小

仍设 4|N，取任意奇整数 d≥3，令

$$
b_d(\tau)=d\,g(\tau)-g(d\tau),\qquad L=Nd.
$$


设 h=g−ξ/2。由 §7.2，h|₋₁U_N^{2r+1}=−h+κNα(1/N)τ。对 g(dτ) 采用变量 dτ 后，其同一项斜率为 κdNα(1/N)τ。因此两项的 Tate 斜率在 b_d 中精确相消，而原周期成为 (d−1)ξ：

$$
\boxed{b_d|_{-1}U_L=-b_d+\frac{(d-1)\xi}{2}(L\tau+2).}
$$


于是在 ξ=0 下，使用 §7.5 对 L 的整 theta gauge，可以把同一任意原方向的辅助函数实际下降到 G_L，并在两个填入 cusp 全纯。该函数非零：g 的首个非零 q 项在 d g−g(dτ) 中不能被第二项消去。

这个构造没有扩大原 cyclotomic 系数域，其可证明慢 type 仍为 1；但是 L=Nd≥3N，比原 2N 更大，且 log R_L≤B(L)=O(L⁻²)。因此它建立的是一个完整的全参数解析消去机制，没有提供原直接证书所缺的净预算。它改变了辅助函数，不能被记为原 Γ_c⁰ 的普遍扩张。

### 7.7 同等级零周期修复：所有含奇因子的 4|N 原方向

上一小节的 Nd 等级损失可以在一个重要子族中避免。这里保留原等级 N，允许同等级的非 primitive 奇频率辅助源；原待证关系仍只由 primitive 方向给出。

设

$$
N=n d,\qquad n=2^{v_2(N)}\ge4,\qquad d>1\text{ 为奇数}.
$$


允许全部 1≤a<N/2 的奇频率，仍以 sin(2πam/N)/s_N 规范。定义整数频率向量 w，使其对应正弦多项式为

$$
W(m)=d\sum_{r=0}^{d-1}\sin\!\left(\frac{2\pi(1+n r)m}{N}\right)
-\sin\!\left(\frac{2\pi d m}{N}\right).
$$


把频率 a 与 N−a 按正弦的反射关系合并，便得 w∈Z^{\{1≤a<N/2:a\ odd\}}。置

$$
\Delta=d(n-2)(d-1)>0.
$$


### 定理 6：整数、注入、保原周期的同等级投影

该向量满足

$$
\xi_w=0,\qquad \ell_N(w)=\Delta.
$$


因此对每个原 primitive 整数方向 c，将 c 在非 primitive 频率上补零并定义

$$
\boxed{c^*=\Delta c-\ell_N(c)w.}
$$


则

$$
c^*\in\mathbb Z^{\rm odd},\quad
\ell_N(c^*)=0,\quad
\xi_{c^*}=\Delta\xi_c,
\quad c\ne0\Longrightarrow c^*\ne0.
$$


于是，在任何假定的原关系 ξ_c=0 下，同一个明确非零函数

$$
\boxed{a_{d_0}(\tau)F(\tau)g_{c^*}(\tau),\qquad
d_0=2^{v_2(N)-2},}
$$


下降到实际 G_N 圆盘，并在填入的两个 cusp 全纯。它不扩大原系数域，也不增加逐阶 LCM 分母上界。对全部 c 是同一张实际解析地图；c 只改变函数。

**证明。** 令 U_n(m)=sin(2πm/n)/s_n。根单位有限和直接给

$$
g_{W/s_N}(\tau)=\frac{s_n}{s_N}
\bigl(g_{U_n}(d\tau)-g_{U_n}(\tau)\bigr).
$$


两项的周期相同，故 ξ_w=0。这也是有限 d 倍分布关系 dΣ_r P_{1+nr}=P_d；没有使用未知周期等式。

在 U_N 下，两项均为 half-anti 分支，因为 d 为奇数。按 §7.2，其 Tate 斜率之差为

$$
\frac{s_n}{s_N}\kappa_n\frac{(n-2)(d-1)}{2n}\tau
=\kappa_N\frac{(n-2)(d-1)}{2n}\tau.
$$


另一方面，任一奇频率向量的斜率是 κ_Nℓ_N(w)τ/(2N)，所以 ℓ_N(w)=d(n−2)(d−1)=Δ。这也可直接对整数向量求和复核。

注入性并非只由周期保留推出。频率 d 非 primitive，它在 w 中的系数明确为

$$
w_d=d\bigl(\mathbf1_{d\equiv1\ (n)}-\mathbf1_{d\equiv-1\ (n)}\bigr)-1\ne0.
$$


若 ℓ_N(c)≠0，c* 的该非 primitive 分量为 −ℓ_N(c)w_d≠0。若 ℓ_N(c)=0，则 c*=Δc≠0。这证明映射在原 primitive 空间上注入。

每个 sin(2πam/N)/s_N 都是 O_K 中的 Chebyshev 值，即使 a 非 primitive 也成立。c* 是整数向量，所以逐系数平方 LCM 控制保持；theta gauge 的整性已在 §7.5 证明。最后 ξ_{c*}=0 与 ℓ_N(c*)=0 给完整 U_N 反号律，乘 gauge 后得到全部返回字固定同一函数，并由目标 cusp 的奇幂展开完成全纯性。证毕。

**N=12 的简式。** 此时 w=(3,−4,3)（频率顺序为 1,3,5），Δ=12。记 χ₄(m)=sin(πm/2)，令 j=g_{χ_4}(3τ)−g_{χ_4}(τ)，则 g_w=2j，

$$
j|_{-1}U_{12}=-j+\frac{i\pi^2}{2}\tau
=-j+\frac{\kappa_{12}}4\tau,
\qquad \alpha_j(1/12)=\frac1{48}.
$$


所以整化后的较短函数可直接取

$$
\boxed{B_c=3g_c-(5c_1+c_5)j.}
$$


它的周期为 3ξ_c、Tate slope 为零；对每个 c≠0 都非零。于是 tF B_c 对所有原方向共用 G₁₂ 圆盘，而不是仅对 §7.3 的 (1,−5) 方向成立。

这次确实把原 G₂N 的等级减半为 G_N。它并没有闭合整数范数或 CDT 预算：对 N=12，实际 log R₁₂ 仍小于 0.506964；新函数的微分阵列、能量和全部有限处仍须同时计入。该构造是一个可执行的全参数子族桥梁，不能据此宣称猜想已证明。

### 7.8 纯二幂的同等级 distribution-only 边界

若 N=2^k、k≥2，满足 U(m+N/2)=−U(m) 的奇 N 周期序列只含奇频率，而此时奇频率全为 primitive。这消除了上一节用非 primitive 奇频率做修复的空间。

更精确地，只使用同等级二幂分布关系产生的零周期源，不能提供非零的 half-anti 修复。这个结论不假设原猜想，证明如下。

引入形式周期符号 P_a（a mod N），施加 P_{−a}=−P_a、P_0=P_{N/2}=0 和基本二倍分布

$$
P_{2b}=2(P_b+P_{b+N/2}).
$$


每个偶 a 的符号都可按 v₂(a) 递归唯一写成奇 a 的符号：右边的两个下标的二进阶数均更小，反射与两个零符号保持一致。这个递归也反向构造了一个模型，使 1≤a<N/2 的奇 P_a 为任意自由基，而全部关系成立。因此形式周期空间在这些 primitive 符号上没有任何关系。更高二幂分布是基本二倍关系的迭代，没有新增 primitive 关系。

所有同等级二幂 dilation neutral 源在该形式空间的周期为零。若其合成源又是 half-anti，则其频率全 primitive；形式自由性迫使全部频率系数为零，所以源函数恒零。这个证明也允许把标量域扩成固定代数域。

范围必须保持准确：这排除的是上述 **distribution-only** 同等级修复；它没有证明实际未知周期之间不存在新关系，没有排除非 distribution 的解析构造，也没有把纯二幂情形判定为整条路线不可行。

### 7.9 完整 U₄ trace 对修复后的全部奇频率仍成立

取任意全部奇频率的 U，不要求频率与 N 互素，且 4|N。设 S=(0 −1;1 0)，在目标 cusp 写

$$
(g|_{-1}S)(z)=\frac\xi2z+B+\Phi(z),\qquad
\Phi(z-N)=-\Phi(z).
$$


这里 Φ 有收敛的 cusp Fourier 展开、无常数项。二次项为零来自 U 在 0 cusp 的有限部；Φ 的反号来自 §7.1 的半等级源特征。比较 U_N=S T^{−N}S⁻¹ 与 §7.2 的完整式，精确得到

$$
\boxed{B=-\frac{\kappa\ell_N(U)}{4N}.}
$$


这个常数由实际变换解出，没有交换导数级数的边界极限。

令 e=N/2、z=−1/τ。因为 F|₁U₄=F，

$$
H(U_4^j\tau)=F(\tau)
\left[\frac\xi2+(2j\xi-B)\tau-\tau\Phi(z-4j)\right].
$$


将 j 与 j+N/4 配对，Φ 项全部抵消，得到完整解析恒等式

$$
\boxed{\sum_{j=0}^{e-1}H(U_4^j\tau)
=\frac{e\xi}{2}F(\tau)+e\bigl((e-1)\xi-B\bigr)\tau F(\tau).}
$$


因此 §7.7 修复后的 ξ=ℓ=0 在全部原方向上给严格零 trace。若使用 S 变换后的格点 Fourier 公式直接检验，也只需频率 k 为奇数：gcd(4k,N)=4gcd(k,N)、gcd(2k,N)=2gcd(k,N)，两部分所剩 m 级数逐 k 相同。primitive 支撑不是这个 trace 恒等式的必要条件。

这个结果为有理 Padé 核的同相位移动极点提供了真实带符号抵消，但不自动解决围道问题。在 K*=ker(G_N→{±1}) 上，U_N 是实际 deck involution，有限 x 值的这对分支确实反号；两个 x=0 分支也反号。在旧单零点 G₂N 圆盘上，U_N 一般不正规化该群，所以局部写出的 [U₄^jτ] 不会自动成为所有 preimage 的不交有限包。要保留指定原点 jet，仍须给实际非对称围道或包的覆盖关系，以及相应的衰减与费用；不能仅从零 trace 跳到一个非零辅助数的指数估计。

### 7.10 带 selector 的整包留数究竟保留什么

在 N≡4 mod 8 的上述二重覆盖中，t²=1−16x，deck 使 t、H 同时反号，而 L=tH 下降到 G_N。对任意有理 selector

$$
K(x,t)=\frac{A(x)+tB(x)}{Q(x)},
$$


有严格带符号恒等式

$$
\boxed{\operatorname{Tr}\bigl(HK\,dx\bigr)
=\frac{2L B(x)}{Q(x)}\,dx.}
$$


这里 L 是 G_N 圆盘上的函数，并未断言它在整个 x 平面单值。因此 A/Q 的整个部分，包括它的移动极点和原点 jet 的整包贡献，一起消失。若 Q 有简单根 r，且底面点 p 满足 x(p)=r、dx(p)≠0，右边的留数为 2L(p)B(r)/Q′(r)。若不另行证明 L(p)=0，却要求移动根整包留数自动消去，就必须有 B(r)=0；高阶根同样需要相应阶数的约消。若在全部移动根上这样处理，则 Q 在实际留下的 B/Q 中已经约掉。

这给“自动消整包移动极点，同时用代数 selector 留下原点”的一个精确范围：完整 deck trace 自身不会保留原 A/Q 所携带的 Padé 分母优势。真实非对称围道、额外位点关系以及非全包的解析构造仍须单独研究，不受这条简单恒等式否定。

### 7.11 一个通过独立复核的非对称围道：保留原点并只收入完整极点包

与上一节的全 deck trace 不同，adelic 分项提出的局部 cusp disk 加窄走廊构造确实保留指定原点。这里记录本分项的独立几何核对及其实际带符号表达。

使用旧的单零点 X_M，M=2N，e=M/4=N/2，并令 H 为 §7.7 修复后的原始 Fg 源。在 ξ=0 下，它在 X_M 全纯，且目标完整 U₄ trace 为零。设 a=1/16。取目标 cusp 的精确局部坐标 v，使

$$
x-a=v^e.
$$


固定足够小的 ε>0，令 V_ε={|v|<ε^{1/e}}。它对 D(a,ε) 是完整的 e 阶局部覆盖。τ 的正虚轴在 X_M 给出连接原点 cusp 与目标 cusp 的嵌入弧，其 x 值单调遍历 [0,a]。把该弧的 V_ε 外部分及原点小盘取足够窄的管状邻域，使 V_ε 外的新增部分始终满足 Re x<a。

仅在 x≈a−ε 的附接位置向外平滑边界，就得到一个固定、相对紧的 Jordan 域 Ω。它含整个 V_ε，满足 Ω\V_ε⊂{Re x<a}，并且只含原来的一个 x=0 点。全部 x=a+ε 的右侧圆周点均被保留；Γ=∂Ω 与正实根支持 (a,∞) 有 e 个横截点，它们映到同一个 b=a+ε。一般不是两个横截点：目标分歧阶 e 必须计入。

因此，对任意正实 r>a，Ω 中的 x=r 点具有严格的二择一描述：a<r<b 时，恰为 V_ε 内全部 e 个局部纤维点；r>b 时，没有任何这样的点。这个结论不要求 U₄ 在整个旧薄群圆盘上正规化。

若一列有理 Padé 核 R_s 的有限移动极点均在 (a,∞)，每个 R_s 的极点数为 O(s)，可选一个固定 b 避开所有这些极点。还可以取几乎处处的 b，使最终

$$
\operatorname{dist}\bigl(b,\operatorname{Pole}(R_s)\bigr)\ge e^{-\sqrt{s}}.
$$


这是 Borel–Cantelli 的直接应用，因为坏区间总长度之和受常数乘 Σ_s s e^{−√s}<∞ 控制。它给固定合法围道；并未自动给整个 Padé 分母的对数势下界。

在每个收入 Ω 的移动极点上，R_s(x)dx/x^{n+1} 的局部系数在 e 个分支相同，H 的分支之和恒等于零。因此整个极点包的留数精确消失；高阶极点也因零 trace 的全部导数而消失。于是每个 n≥0 都有真实恒等式

$$
\boxed{[x^n](R_sH)=\frac1{2\pi i}\oint_\Gamma
R_s(x)H\,\frac{dx}{x^{n+1}}.}
$$


右边确实保留原点系数，没有把另一 x=0 cusp 一并收入。因此，记 a_{s,n}=[x^n](R_sH)，同一实际 moving Hankel 满足

$$
\boxed{
\det(a_{s,i+j})_{0\le i,j<s}
=\frac1{s!}\int_{\Gamma^s}
\prod_{i<j}\left(\frac1{x_i}-\frac1{x_j}\right)^2
\prod_{j=1}^s\left(
R_s(x_j)H_j\frac{dx_j}{2\pi i\,x_j}
\right).
}
$$


这是合法的带符号辅助表达，并在同一固定围道上允许完整移动极点包抵消。尚未完成的是该实际复积分的二次衰减和全部嵌入、分母费用。单根距离 e^{−√s} 不能直接粗乘成足够好的分母势估计；把积分整体取绝对值也可能丢失刚建立的相位收益。详见 `CONTINUATION_ADELIC_ACCELERATION_ZH.md` 的后续围道与预算分析。

## 8. 与旧 mixed 路线的准确范围对照

本节以仓库提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad` 为核对基准。下表是已读旧稿的数学范围，不是对全部路线七的不可行结论。

| 旧稿 | 已建立或排除的准确范围 | 尚未由该结果排除的范围 |
|---|---|---|
| `EISENSTEIN_EXPLICIT_COCYCLE_ZH.md`、`EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md` | 全 cocycle、有理下降、固定整数格，以及核判据 R_C(a)=R_C(d)=0；核不必正规，左右夹上核字不能修复一个非核字 | 全核在实边界的几何大小、有效均匀化及完整预算 |
| `EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md` | 对全部原方向，用 Bertrand 素数与 neutral dilation 做两列满秩修复，实际杀掉指定 blind γ，同时保留原周期和非零 q 项；实际等级、系数域和 type 已核算 | 更低等级或不同 neutral 家族能否取得更好的整体图与费用 |
| `EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md` | 特定 ⟨A,P,γ⟩ 群为自由秩 3、亏格零、两 cusp、两 funnel，填后为 annulus；同一新等级的半径严格增加，但旧 TP 上界使所用证书失败；Kummer 相位约束也被算出 | 增添其他合法零 cusp 后的新群、新 uniformization、不同系数阵列；该上界不是原全核的上界 |
| `EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md` | 指定 blind 参数族的 Euclidean floor-moment 算法对全部参数终止；特定 N=5,r=3 的所有 residue branch 无可行原方向 | 其他整数返回族、多生成元组合或不同函数 |
| `EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md` | 使用更大 neutral rank，同时杀指定 cocycle、修复指定 ±1/2 零 cusp、保留原周期、q 首项和目标 primitive jet | 加上这些 cusp 后实际群的全几何、S/E 和完整算术预算；旧稿没有完成这一步 |

旧稿有的采用 t=λ(τ)/16，本稿采用 x=λ(2τ)/16。因此不能不经坐标及源同时运输，直接把旧稿的 ±1/2 当成本稿的 x=0 cusp。

关于“任意 primitive c 的 Γ_c⁰ 是否都包含某个更大、可明确均匀化且 log R 达到约 2/(m d_max) 的群”：上述旧稿和本文都没有证明这一全参数命题，也没有证明其否定。本文的实际扩大群在特定方向上存在，并给出真实分支和有效半径上界；它没有达到所需直接预算。对未知全核，本文既不施加 G_M 的半径上界，也不把一个未构造的公共叶作为新的证明假设。

## 9. 精确回归与证明状态

伴随脚本 `verify_multicusp_exact.py` 仅使用整数和有理数 `Fraction`，输出 `MULTICUSP_EXACT_CHECKS.json`。此次运行全部通过：

- 1362 个 J 的 min 型整数公式与独立未折叠 Bernoulli 公式相等，并同时检查周期和奇性；
- 1240 个二次项 Bernoulli distribution 恒等式；
- 392 个完整加性 cocycle 的矩阵复合；
- 588 个半等级 twisted cocycle 的矩阵复合；
- 120 个 primitive 基方向的同等级 neutral 投影，核对整数斜率 Δ、非 primitive 分量、α 与消去；
- N=12 的全部具体矩阵、两个宽度、Ford 精确相切、α 向量和方向消去。

有限回归用于排查公式、符号和实现错误。各全参数命题的证明是正文的级数、格点、Bol、群配对和 Schwarz 推导，不能由回归计数替代。

## 10. 此次续推已经完成与尚未完成的部分

已完成：所有奇 cusp 的实际全阶全纯整数判据；同一奇和配对的完整多尖点群；该更大圆盘的有效半径包络；均匀根单位平均的精确 periodic source 恒等式；对已知完整有理 Tate cocycle 的短证明与共同分母；解析椭圆截面的实际构造；全偶 cusp 二次项的初等注入及线性全修复的零函数障碍；偶 N 半等级的完整特征；一个真实更大且具有额外 x=0 cusp 的圆盘、该 cusp 的全部源分支与整数 theta 加权；所有 4|N 原方向的显式 slope 消去；对所有含奇因子的 4|N，保原周期且注入的同等级整数 neutral 投影及共同 G_N 叶；纯二幂的 distribution-only 边界；以及旧 mixed 结果的适用边界和精确回归。

尚未完成：构造保留原关系且消除上述二次边界项的新非线性源，或对其他合法公共叶证明赢过全部有限处费用的有效估计。上述结果均不等同于 Milnor 猜想 B 的证明。

## 来源与复核定位

本稿所有特定公式均在正文给出推导。一般 Eichler 与 Eisenstein 背景可核对：

- Berndt–Straub, *On a secant Dirichlet series and Eichler integrals of Eisenstein series*, https://arxiv.org/abs/1406.2273 。
- *Rational functions, cotangent sums and Eichler integrals*, https://doi.org/10.1007/s40993-021-00250-4 。
- Schütt–Shioda, *Elliptic Surfaces*, https://arxiv.org/abs/0907.0298 。通用椭圆族的 Mordell–Weil 结论只适用于已证明代数的截面，本稿没有跨越这个条件。
- CDT 的实际算术 holonomy 费用沿用上一稿核准的 pure LCM 阵列，https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf 。

