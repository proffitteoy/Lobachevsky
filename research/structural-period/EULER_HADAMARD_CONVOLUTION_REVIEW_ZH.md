# 互补 Euler／Hadamard 卷积：独立审稿

2026-10-01。审读 [EULER_HADAMARD_CONVOLUTION_ZH.md](EULER_HADAMARD_CONVOLUTION_ZH.md) §§0–10，正文初审 SHA256：431f09d6b6eceba4a757b50de4ffae3fa3446bc9c4505ab30d51254bf835bfa3。

**结论：数学主链通过。** 完整目标可填 iff eta=0、全部 Puiseux 余项的有限单值性、新 rank4 companion、非零 transformed forcing、全互补有理参数的 good-prime 分母首层及规范尺度均成立。本文仅沿用确经两个合法 based loops 核准的实际薄群模板，没有得到其它 cusp 的 stabilizer 或新的完整净量。

## 1. 对象规范及原余项

本稿使用去掉旧代数 gauge 的 B=H G，而非旧 A G，其中 A=vH、v=(1+sqrt(1-16t))/2。两者不能仅凭代数可逆便视为同一个整数格；此处 v 和 1/v 的 t-Taylor 系数确为整数，常数均为1，所以这种替换可合法保存截断共同整数分母。独立首层证明也只用 H(0)=1，不需要旧 A_1=0；后者对应的导数第二阈值并未搬用。

原 S 公式若写 u=-1/tau、r=exp(pi i u)，有

G_a=iD_a-3C_a tau-tau R_a(u)+4tau R_a(u/2)，
H(tau)=i H(u)/tau。

故新的 C_a=B_a-iD_a H 精确等于 i H(u)[-3C_a-R_a(u)+4R_a(u/2)]。H(u) 是 r 的整数幂级数，R_a(u/2) 的首项是 r^(a/M)。又 delta=1-16t=lambda(u)=16r+O(r^2)。因此本稿 b_0=4i c_(a0)16^(-a0/M) 正确，余项在 M 次覆盖全纯；不能把旧 A 的 2i 系数直接代入。最小非零 primitive 指标 a0 保证这个非整数项不能被其它指标抵消。

## 2. 完整 Hadamard monodromy 定理的实际使用

独立读 Pérez-Marco，arXiv:2011.10497v1（2020-11-20）Theorem1.1，PDF第2页，并核 §§2–3 的局部积分推导。原定理假定从0出发的 holomorphic germs，相关孤立奇点满足 Stolz 意义的 (z-alpha)F(z)->0。公式确为有限和 Delta Sigma^j F 与 Delta Sigma^j G 的积分，不是单一 Darboux 首项。

此处起始 f、h、C=f-eta h、k_alpha 在0全纯；指定目标分支只有有界非负 Puiseux 或 log，因而满足 integrable 条件，所有有限次目标单圈后的分支也满足。核的唯一有限非零奇点为1，原系统的有限非零真正奇点亦只有1；标量消元的 apparent singularity 不添此处积分贡献。因此目标乘积奇点仅需 (1,1)。这里没有把无穷远或其它返回分支的解析性当作已知。

核的精确 jump 是 Delta k_alpha=-2pi i g_alpha k_alpha(delta)，第二次 jump 为0。因此对 C 取 N=M 时，积分中有限和直接变成 (Sigma^M C-C)Delta k_alpha=0。这一完整恒等式排除了全部 log，而不只是最高阶项。

还须独立排除 poles：在固定不贴负实切口的 delta 扇区，|delta+w| 与 |delta|+w 可作一致比较。双 Euler 端点权 s^(-alpha)r^(alpha-1) 在 w=s+r 方向积分给有限 Beta 常数，因为 0<alpha<1；剩下的 log majorant 积分在 delta->0 时有界。C 的估计更强。局部继续所得有限条分支之差由同一定理的有界积分给出，故这些分支均有界。有限单值性加这一有界性才能用可去奇点定理，得到 M 次覆盖全纯。

## 3. log 符号、完整系数及 Puiseux 非零项

Delta h=-2i h(delta)。两 jump 的乘积为 -4pi g_alpha h(v)k_alpha(... )；乘原定理前因子 -1/(2pi i)，再用 u=1-v 反向积分，得到

Delta(h Hadamard k_alpha)=2i g_alpha L_alpha(delta)。

因 Delta log delta=2pi i，log coefficient 正是 g_alpha L_alpha/pi，符号为正。L_alpha 是收敛的 Q[[delta]]，首项 delta；其参数 alpha 已固定为有理数。扣除这项后余项单值且有界，故全纯。与上一节相加得到正文(3.2)完整分解，eta非零时任何有限圈数都不能杀此增量，eta为零时余项已在有限覆盖全纯。

对 b delta^lambda，lambda非整数，单圈积分的首项给 -g_alpha b delta^(lambda+1)/(lambda+1)。亦可将两次 Euler 的 Gamma 比相乘并消去中间因子，得到 Gamma(-lambda-1)/(Gamma(alpha)Gamma(1-alpha)Gamma(-lambda))。正文(3.3)因而正确；即使中间单 Euler 发生共振，完整 Hadamard 公式仍给相同结果，不能逐次忽略中间 log。

新首个非整数指数 1+a0/M 的分母仍为M，系数非零，故覆盖次数没有降低。原点系数在K不意味着连接余项常数在K；正文已明确保留新的积分常数。

## 4. rank4 与 transformed forcing

独立读 Heckman 2015-12-08 讲义 §3.2：第62页说明目标 monodromy 与恒等阵之差秩至多1；第63页Theorems3.8–3.9给 disjoint-spectrum 不可约性和 Levelt 描述。上方参数 (1/2,1/2,alpha,1-alpha) 在0<alpha<1时没有整数，下方指数全为1，所以该超几何表示不可约，所选非零齐次解的最小阶确为4。

目标指数为 (0,1,1,2)，故 monodromy 所有特征值为1；上段秩至多1，再由已算非零log确定秩恰为1，Jordan型(2,1,1)。Legendre symmetric cube 的非平凡 cusp unipotent 是单块(4)，取有限正幂仍不同。因此它不是旧系统的 symmetric cube。

令 R_n=n^2 f_n-(n-1/2)^2 f_(n-1)。用 k_n/k_(n-1)=(n-1+alpha)(n-alpha)/n^2，逐系数严格给 L4Y 的第n项为 n^2 k_n R_n。这核定(5.2)全部常数。原forcing非零，R_0=0且k_n非零，故结果非零；实际Y不是齐次rank4解，不能从companion阶数推出完整模块为rank4或rank5。

对(5.3)，设 y_n=k_n f_n，乘原递推共同因子 n(n-1)...(n-s+1) 的平方。第j项正为

P_j(n-j)(n-j+alpha)_j(n-j+1-alpha)_j (n-s+1)_(s-j)^2 y_(n-j)。

这与所列 Ore 算子逐项相同。n<s且j<=n时，最后的整数连续乘积含0，所以初始阶也自动满足；j>n无贡献。各x^j系数的非零性及PBW展开保证整体算子非零，阶不超过r+2s。它是完整输入的明确上界，不是最小阶声明。

Dettweiler–Reiter Theorem1.2的 irreducibility、rank matching 和至少两个非平凡局部monodromy条件确存在；本稿没有用它跳过含扩张输入与实际区间积分的条件，做法正确。

## 5. 逐素数及共同分母

(7.1)从两条整数等差数列的乘积直接成立。p不整除参数分母b时，两广义二项式各在Z_p，故k_n为p整数；p整除b时两分子都为单位，得到精确负赋值 -2n v_p(b)-2v_p(n!)。代数系数用 v_mathfrakp(p)=e_mathfrakp 转换，(7.2)没有丢掉分歧因子，也没有把原b_n的上界称为exact。

取n0=2m0p且p>2bm0。每条等差数列在其2m0p个指标中恰有2m0个p倍数，最大正分子小于p^2，故没有更高幂；n0<p^2，分母n0!的p赋值恰2m0。于是k_n0恰为p单位。

旧原首层在n0是唯一含p分母的首项，整数gauge或直接H(0)=1均保存其exact p^2分母。p^2>N/2时此前无更早p分母，之后至多p^2。PNT对 sqrt(N/2)<p<=N/(2m0) 给 log D_good=N/m0+o(N)；较小p由旧LCM证书贡献O(sqrt(N)log N)，固定坏p不影响good-prime率。该证明对所有有理互补参数成立。

alpha=1/2的整数binomial平方版本有独立Lucas witness：p>4m0时高低位均无carry，binom(4m0p,2m0p)模p等于binom(4m0,2m0)，后者为单位。乘整数系数提供原LCM上界，故其完整共同分母率确仍为1/m0。

参数坏素数的线性成本只对k_n本身exact，实际Y系数还必须加v(b_n)；正文没有从该因子赋值冒称总赋值没有取消。

## 6. 规范、模板及未证范围

Gamma ratio 给k_n~g_alpha/n，不改变普通Taylor半径。最小非整数分支经卷积仍非零，故即使eta=0，普通半径也仍为1/16。有限覆盖全纯不能据此宣称底面普通半径增大。

整数版本Z(t)=Y(16t)准确地把target与任一t模板导数缩16，并将每阶2-adic赋值加4n。一般C_b=b^2 product_(p|b)p^ceil(2/(p-1))的整性由Legendre上界直接得出；它是可用scale而未必最优，所有尺度必须同时运输。

两条based loops的固定性可重新从本对象证明：原点起始germ全纯，target指定分支在eta=0时由M次覆盖填入，所以取安全J=2M，T^2与U^J均固定同一germ。它们生成的同一实际薄群及t-map不依赖原rank3表示；群的乘积固定性是由这两个具体生成元所得。其余mixed gamma、dyadic或zero-cusp返回路径没有因此获准。

已审薄群模板的全局省点证明给R_J<=25pi/32；它适用于这一明确两parabolic曲面。alpha=1/2整数版本导数R_J/16<1，沿用unit有限处盘和现有LCM证书不能产生正净量。此判断没有排除别的真实曲面、别的p-adic过收敛或更强算术输入；也未将其它嵌入eta_sigma随指定关系消掉。

## 7. 文献与结果边界

关键原文的版本、Theorem1.1及Heckman页码均已实际核读。Pérez-Marco使用的是完整局部monodromy而非Darboux估计；Dettweiler–Reiter的适用条件被明确保留。CDT/LSZ的Calabi–Yau讨论只作动机，不参与这里的任何新公式或独立性结论。

因此可以发布为一个有完整单一eta目标判据的新解析候选及其明确算术/模板边界。尚未给出新的完整stabilizer、全部地方CDT矩阵或原主猜想证明。

终版核验（2026-10-01）：[LSZ v2](https://arxiv.org/abs/2505.05005v2) 首次提交2025-05-08、v2为2026-05-26；原PDF第2页(1.1)及第17页将Calabi–Yau几何写为potentially的限定已核。CDT正式稿对应段确区分2-adic结果与实zeta(5)。这两项均只作动机。正文最终仅更换审定状态与链接，SHA256为45d1a3d9d38ac716a75d1230d76bf09f83796734412fc1c8413494cc23a728f0；全文通过并冻结。
