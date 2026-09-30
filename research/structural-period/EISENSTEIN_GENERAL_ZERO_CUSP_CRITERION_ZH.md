# 任意 zero-cusp 的精确可填条件：不引入新的 period 关系

相关：[一般zero-cusp条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[dyadic中性满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)、[真实曲面与全共轭账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)。单一关系的合法运输及逐嵌入cusp条件仍须保留。

2026-09-30。自足推导，已通过独立审定。与 [EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md) 的特定三坐标修复分开。以下既不声称有限 level 已固定原 scalar 函数，也不把一个原 η 关系投影到别的 root 方向。

## 1. 对象与结论

令
\[
 \alpha(m)=\sum_j c_j(e(x_jm)-e(-x_jm)),\quad c_j\in\mathbf Q,\ x_j\in\mathbf Q,
\]
\[
 G(\tau)=\sum_{m\ge1}\frac{\alpha(m)}{m^2}\frac{q^m}{1+q^m},\quad
 \eta=\frac12\sum_{m\ge1}\frac{\alpha(m)}{m^2},\quad B=A_\theta G.
\]
取所有 roots 的共同阶 f。经无条件 distribution 展开的 oldform 混合也属于这个形式，且 η 仍须按完整展开保留。

设 γ∞=a/c，gcd(a,c)=1，a奇、c>0偶；这正是有限 zero-cusp 的 Γ(2) 类型。原点∞另由原 q级数处理。取
\(Q=\operatorname{lcm}(f,2c)\)。定义
\[
 \frac{P_c}{\pi^2}=\frac{2}{3c^3}\sum_jc_j
 \{8B_3(\{cx_j/2\})-B_3(\{cx_j\})\}\in\mathbf Q.
\]
对 1≤r<Q，令
\[
 \beta_r=\begin{cases}
 \alpha(r)\{e(ar/c)/(1+e(ar/c))-1/2\},&r\not\equiv c/2\pmod c,\\
 0,&r\equiv c/2\pmod c,
 \end{cases}
\]
\[
 R_{a,c}=\frac1{2Q^2}\sum_{r=1}^{Q-1}\beta_r\csc^2(\pi r/Q).
\]
则 \(R_{a,c}\in\mathbf Q\)，且局部展开为
\[
 \boxed{G(a/c+\varepsilon)=P_c/\varepsilon+eta+\pi^2R_{a,c}
 +K_{a,c}\varepsilon+\varepsilon\cdot(\text{收敛 cusp 级数}).}
\]
\(K_{a,c}\) 可以含其它 period 值，本稿不宣称其有理；但它不产生 log 障碍。

在唯一给定的假设 η=0 下，B 在该 zero-cusp 经有限覆盖后全纯的充分必要条件是
\[
 \boxed{P_c=0\quad\text{且}\quad R_{a,c}=0.}
\]
两者都是明确有理线性条件。没有 η 的其它方向需要被设零。

## 2. Mellin 的 s=1 pole：明确 Bernoulli 系数

按 Q 分组的双 Hurwitz 式与已审稿相同。n 方向在 s=1 的根单位和只支持 e(am/c)=−1，即 m≡c/2 mod c；这一条件不依赖奇数 a。因此
\[
 \operatorname*{Res}_{s=1}D(s)
 =-\sum_{m\ge1,\ m\equiv c/2\,(c)}\alpha(m)/m^3.
\]
Mellin变量 t=−2πiε 给 pole系数
\[
 P_c=\frac1{2\pi i}\sum_{m\ge1,\ m\equiv c/2\,(c)}\alpha(m)/m^3.
\]
用 residue indicator 的 Fourier展开及 B₃ 的绝对收敛 Fourier级数，得
\[
 P_c/\pi^2=\frac2{3c}\sum_j c_j\sum_{h=0}^{c-1}(-1)^h
 B_3(\{x_j+h/c\}).
\]
把偶数、奇数 h 分开并用 Bernoulli distribution，内和为
\(c^{-2}[8B_3(\{cx_j/2\})-B_3(\{cx_j\})]\)，即结论所列公式。c=2 时恢复半平移的 \(A_w-A_{w^2}/8\)。

若 reduced cusp denominator 为奇数，则无 −1 共振，P自动为零；这是处理偶数 dilation 后的 cusp reduction 时应重新使用的规则，不能盲目套奇 n 的1/n公式。

## 3. s=0 的常数只含原 η

非共振 residue 类的有限 ζ(0) 和为 e/(1+e)。共振类的 n级数则是 −ζ(s)，在 s=0 的值精确为1/2。因此应在该类把 β定义为0，而不是把 α也错误置零或写成0乘无穷。

减去共同的1/2后，β为偶的 Q周期序列。正整数和等于双边和的一半，得到
\[
 D(0)=\eta+\frac{\pi^2}{2Q^2}\sum_{r=1}^{Q-1}\beta_r\csc^2(\pi r/Q).
\]
这说明任意 cusp 的常数项中，未知 dilogarithm 部分始终是原 η，系数1；并不需要 a≡1 mod f 或 f|c。

把三角函数写为 ζ_Q 的有理函数。对任意 h∈(Z/QZ)^×，α(r)、e(ar/c)、csc²项同时变成下标hr；共振集合也保持，因为h为奇数且与c互素。完整和被所有 Galois 自同构固定，所以 R_{a,c}∈Q。此操作没有施于 η。

## 4. s=−1 不产生隐藏的 εlogε

在潜在的 ζ(s+2) pole 处，内层值
\[
 Z_r=-\tfrac12\sum_{l=1}^{Q}(-1)^{l-1}e(arl/c)B_2(l/Q)
\]
满足 Z_{Q-r}=Z_r：重标 l→Q−l、Q偶及B₂的反射对称即可。α为奇，所以 Σα(r)Z_r=0。这不要求旧主稿的 f|c 条件。D(s)在−1正则，故Gamma留数只给线性 ε项，没有 εlogε。

完整的有限 Puiseux展开也可直接由已证 Eisenstein 全 cusp 模性验证：G的二阶导数是holomorphic weight3 forcing，Bol变换后的二阶原函数等于一个二次多项式加收敛 Fourier级数。Mellin的pole和常数确定其二次与一次项；剩余 K仅进入常数。采用安全宽度4f即可消除剩余分数指数。

## 5. 为什么正则恰为两条条件

写 γ=(a,b;c,d)，则
\(\gamma z-a/c=-1/[c(cz+d)]\)。于是
\[
 (cz+d)G(\gamma z)
 =-cP_c(cz+d)^2+(\eta+\pi^2R_{a,c})(cz+d)-K_{a,c}/c+
 \text{收敛 Fourier项}.
\]
A_theta|₁γ 在 zero-cusp 是一个非零holomorphic theta级数，leading t阶为0或1。若 P非零，上式产生不可由有限覆盖消掉的log²项；若P为零而常数项η+π²R非零，则产生log项。若两者为零，仅剩合法常数与Fourier项，乘theta后全纯。

其它period若出现在K中，只改变填点处的合法函数值，不能误把‘填点值不是代数数’当作亚纯性失败。反过来，若还要求某个迭代积分在全部零lifts消失，则是额外条件，不能由本正则判据免费取得。

## 6. 简单修复与保 γ 的重修复是不同对象

对于 w=i、偶 dilation2，先约化 n·(1/2)为整数 cusp。G_i(2τ) 在该 cusp无pole，而G_i(τ)的pole为π²/32，所以 U_{i,2}的pole为−π²/32、period为零。它可用一个有理系数消原P，但未自动保留 mixed γ 的Q=0。

另稿的奇 dilation n=d² 修复使用两个原rank列、第三列与一个自由核方向，同时保留原η、mixed γ核、q首项和primitive jet。它的字段/level大得多。不能把简单修复的字段成本与重修复的scalar群或容量互相沿用。

## 7. 可填集合的准确约束

对一个候选 cusp，以上两条有限有理条件给精确局部可填测试。在原η=0下不涉及其它未知period关系。

但 forcing 的有限level作用不自动把全部返回分支归为有限个scalar状态：同一个forcing cusp类型的不同代表，R_{a,c}仍可能因完整cocycle改变。P的零条件只有有限residue信息，不表示R的零条件也由同一个有限表决定。实际商面应使用已证明的scalar stabilizer，再逐个检查其cusp轨道；不能将全principal模曲线的cusps全部免费填入。

本稿不证明可填集合已经产生足够大的uniformization导数，也不提供全部共轭、有限处或能量估计。

即使某个有限level中所有列出的cusp都通过局部正则测试，也不能据此认定整个finite-index群固定scalar函数。该曲面的genus cycles仍可能携带非零一次cocycle；杀掉parabolic monodromy所得normal closure可能仍为无限index。有限cusp的线性条件与完整monodromy/cohomology问题必须分别处理，更不能从所有cusp正则直接推出forcing为零或主猜想成立。

## 8. 无需增长圆分域的纯 Bernoulli 计算式

令 b≡a^{-1} mod c。相同的 R还可直接写成
\[
 \boxed{R_{a,c}=\sum_jc_j\sum_{l=1}^{c-1}(-1)^l\overline B_1(bl/c)
 \left[B_2(\{l/c+x_j\})-B_2(\{l/c-x_j\})\right].}
\]
这里不要求 f|c。证明在Q周期DFT中进行：T_r=e(ar/c)/(1+e(ar/c))−1/2（共振处补0）具有周期c，所以其Q-DFT只支持k=(Q/c)l，值为(−1)^l B̄₁(bl/c)。csc²项的Q-DFT为2Q B₂(k/Q)−1/(3Q)。α的DFT只支持±Qx_j；卷积求和因子Q与2Q恰好消去前面的2Q²，常数项相消。遂得所列纯有理式。

因此给定任何实际候选zero-cusp，可完全在Q中形成P_c、R_{a,c}的两条方向线性条件；这不把这些局部条件提升成全monodromy核条件。
