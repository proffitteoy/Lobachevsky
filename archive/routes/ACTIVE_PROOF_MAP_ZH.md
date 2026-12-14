# 旧证明地图与各方法的适用范围

> 2026-12-14 归档。以下保留原稿的时间和判断。现行主线见[圆分路径条件证明](../../proof/MAIN.md)。

一般分母的条件证明集中在[主证明](../rodrigues/MAIN.md)，其缺口是[命题 B](../rodrigues/BLOCKER.md)。十二分角的几何工作从[正向整数链](#borromean-capping)进入。下文记录各种辅助对象能提供的结论，对应原稿和核验证据见[主题目录](../../research/structural-period/README.md)。

## 阅读顺序

当前对象包括[原 Rodrigues](#rodrigues)、[原域 Mellin 商](#mellin)、[饱和有理内部](#saturated-fusion)、[全局 source transport](#transport)、[完整 Schur／Jacobi 算术](#complete-schur)、[共同周期及 moving 辅助数](#period-coupling)、[N12 新行列式](#catalan-determinant)、[一般自然矩阵](#natural-schur)、[压缩与穿孔插值](#hankel-punctured)及[一般体积／regulator](#volume-regulator)。后续贡献的完整量词和验收公式在[推进接口](../research-main-direction-action.md)。dense、Euler、Brown 及其他输入继续在下方按各自对象维护；逐轮日志见[历史页](../../history/README.md)。

## 共同目标与证明协议

从一个固定的非零有理方向出发，只假定其指定实周期为零。不同稿中的周期记号及归一化须依其定义核对；共同乘非零因子才保持同一有理关系。逼近阶数随构造增长，关系方向保持固定。

走整数范数路线时，必须在同一个全局代数对象上同时得到：目标周期保持、关系假设下非零、指定嵌入小量、其余嵌入界、完整有限处成本，以及非零整数范数小于一。局部算术、解析率和审读结论都保留原对象与参数范围。

<a id="gaussian-lattice"></a>

## 有理双重级数与格点行列式

[有理双重级数](../../research/routes/gaussian-lattice-20261212/README.md)先在形式分布模上平移，后用奇特征证明有理矩阵可逆。十二分角上，分离两轴的矩形移位至多秩二。[第一种行列式](../../research/routes/gaussian-lattice-20261212/hankel.md)在充分大的分裂素数阶有 $v_d(J_d)=-2d$，仅此素数已超过该稿实处估计的收益。

[平滑截断](../../research/routes/gaussian-lattice-20261212/smooth.md)在二维 Fourier 零频消去面积项，首个非零频率给出两侧有理逼近。新矩阵由模 $2$ 保证非零。格点平移控制所有截断尾部，使零关系假设下每个固定倍数区间内的大分裂素数都保留二次分母，除去权的少量例外。式 (28) 的实际分母对数为 $(1/2+o(1))d^2$。

[混合权与同时闭路](../../research/routes/gaussian-lattice-20261212/cycles.md)利用 Bessel 函数的平移公式控制截断内的主项，再用截断外的交错消去逐项清除 $n^2$。指定线性和的对数分母从线性阶降至 $\Theta(\sqrt d\log d)$。同一批修正项分给多个素数的循环矩阵后，公共特征线保留这个低分母，但完整矩阵在零关系下仍有二次阶对数分母。[下一步](../research-main-direction-action.md#gaussian-lattice)须控制式 (43) 以后的赋值或改变商块。

<a id="rodrigues"></a>

## 原 Rodrigues：实际初值已补齐，获胜子列与真实约消仍开放

[完整阅读与证据边界](../../research/routes/rodrigues-basis-20261018/READING_GUIDE_ZH.md)把同一完整截止的非零性加强为每阶有理基，并给最小域稳定及首活跃 $t\mid M$。获胜子列与真实全分母仍开放；阶段扫描和Newton完整高度限制均不排除无限稀疏子列。

固定 [MAIN](../rodrigues/MAIN.md) 的原域、完整 $b_m(q)$ 和正误差证书。[首活跃带定理](../../research/structural-period/third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md)对固定偶数 $M\ge10$ 和固定非零整数方向给出

$$
\#\{m\le X:\mathcal N_m(q)<1\}=O_{M,q}(X^{3/4}).
$$

[跨阶计数新稿](../../research/routes/rodrigues-spacing-20261212/README.md)用实际尾和、一次矩和边界项组成三维状态。直接跨阶式把长为 $H$ 的转移所需对数高度控制在 $O_M(H\log(e m/H))$。外幂估计保证三个时刻的观测行列式非零，故三个相近阶的共同例外素数总量受限。新稿给出对所有偶数 $M\ge4$ 的统一计数

$$
\#\{m\le X:\exists q\ne0,\ \mathcal N_m(q)<1\}=O_M(\log(2X)).
$$

这是待审的必要限制，仍允许无限稀疏子列。[第三素数带](../../research/structural-period/third-prime-band-20261003/ACTUAL_THIRD_PRIME_BAND_THEOREM_ZH.md)及此前两个素数带各保留其明确参数范围，不能替代全素数绝对预算。

[同一系数对归一化定理](../../research/structural-period/normalization-invariant-20261003/README.md)令 $b=B/A\ne0$，证明共同分式理想满足 $A\mathcal O_K+B\mathcal O_K=A\mathfrak d(b)^{-1}$。同乘标量并准确计入理想、搬运原嵌入界，原预算不变；实际整标量实现的预算不小于原预算。它只限制同一系数对及原界，不排除非比例新行、新族或更强余项界。

| 已有输入 | 可用结论 | 保留的边界 |
|---|---|---|
| [实际初值与高度](../../research/structural-period/actual-seed-height-20261003/README.md) | 首活跃带尾和归为固定有理序列及导数；保留模平方；全阶对数高度线性、统一 LCM 九次方分母 | 可变初值解族的限制不作为原尾和反例；高度求和未控制带内质量 |
| [斜线共同整数](../../research/structural-period/diagonal-prime-coupling-20261003/README.md)、[实际非零性](../../research/structural-period/seed-newton-nonvanishing-20261003/README.md) | 固定阶异常素数耦合到共同整数；原初值的平方根主连接及 Newton 外插最终非零、准确指数率已证 | 整个整数的高度收费过宽，仍需指定移动带的选择性 radical／gcd |
| [真实归一化约消](../../research/structural-period/normalizer-cancellation-20261003/README.md) | 分裂素数的尖锐局部界与原有限和的精确例子 | 固定方向渐近未证；不能抵消其他地方已有的负赋值 |

对 $N=12$ 的可能关系方向，[平方约消门槛](rodrigues-arithmetic.md#n12-square-cancellation)进一步要求：在 $T_m/2<p\le T_m$、$T_m=24m+2$ 的同一移动带中，沿无界获胜子列的一重及二重约消对数质量比例分别至少为 $1-\log2/4\approx82.67\%$ 与 $1-\log2/2\approx65.34\%$。这是渐近必要条件；旧六阶复算均无二重约消，不外推到所有阶。

现在缺的是[同一无限子列的完整成本](../research-main-direction-action.md#actual-row-content)，包括原分子、归一化、各素数层与全部嵌入。逐阶 Smith 与指定素数幂的精确局部等式继续可用，见[Rodrigues 算术](rodrigues-arithmetic.md)。

<a id="mellin"></a>

## 原域 Bézout–Mellin：同一商的强 Schur 衰减与完整分母

当前阅读以[完整阅读与证据边界](../../research/routes/bezout-mellin-20261018/READING_GUIDE_ZH.md)为准：已合入PR #4的18份研究文件保持原字节，下文全阶余项与临界门槛可用；后续正匹配／三初值数值另列交流稿，未附新增证明和代码。

本节专指原域正则化族的固定 $m=0$ 对象 $b_n=\Gamma_{n,0}/\Delta_{n,0}$。关系只在指定实嵌入成立，此时 $b_n>0$；其余嵌入保留原周期。一般 $m$ 及旧扩域族仍依各自证书，见[Mellin 路线](mellin-constructions.md)。

[完整 Schur 证书](../../research/structural-period/bezout-mellin-schur-20261003/SCHUR_QUOTIENT_CERTIFICATE_ZH.md)给出同一商的完全有理界 $B_s,C_s$，其中 $s=2n+1$。经[逐项适用性核对](../../research/structural-period/bezout-mellin-schur-20261003/PRIOR_SCHUR_RATE_COMPARISON_ZH.md)，既有 M-step Schur 率适用于实际 Bézout 权及参考权 $\rho=1$：

$$
C_*=4\log2+\frac{16G_{\rm Cat}}\pi\approx7.4375631867,
\qquad \log B_s=-C_*n^2+o(n^2),\qquad \log C_s=O_{M,q}(n).
$$

因此一个足够但未证的输入是：对每个固定可能关系方向，存在 $\varepsilon>0$ 与同一无界子列，满足 $\log N\mathfrak d_K(b_{n_j})\le(C_*-\varepsilon)n_j^2$。详细可核对公式见[专用接口](../research-main-direction-action.md#mellin-schur-interface)。这里只沿用了已经核实属于该对象的解析率，没有移植其他 Brown 共同模的有限处费用。

[2026-10-18 线路②精化](../../research/routes/bezout-mellin-20261018/REPORT_ZH.md)对同一原商给出全阶上界 $\log B_s\le-C_*n^2+(4-8/M)n\log n+O_{M,q}(n)$，并将原 $\log C_s$ 的余项精化为 $\log C_s=s\log c_0+O_{M,q}(\log n/n)$。因此上述充分条件可以放宽为

$$
\log N\mathfrak d_K(b_{n_j})
\le C_*n_j^2-(4-8/M+\varepsilon)n_j\log n_j.
$$

这一更弱的算术上界仍未证明。该包另给全部有限处的实际边界求和赋值公式，以及原内部秩恰为 $2n-2$ 的位移式；数据压缩没有变成完整分母上界。真正 Bézout 族中的三次小素数正质量实例只排除对所有合法方向的通用次三次估计，该实例自身已知不是可能的零关系。

完整成本始终为 $N\mathfrak d_K(\Gamma/\Delta)=|N\Delta|/N(\Gamma,\Delta)$。$\Delta$ 分子在显示 cutoff 外产生的新素数不能删除。[上半带两层递归](../../research/structural-period/mellin-upper-half-recursion-20261003/README.md)保留两个实际整余块的行列式赋值差；较小原 $\Gamma$ 为单位才保证相应下界，异常余块、零类及更高层仍需核算。

[平方压缩边界](../../research/structural-period/mellin-compression-boundary-20261003/README.md)证明实际正权的平方压缩缺陷正定、满秩 $n^2$。参考 Cauchy 逆的分母只含 $M$ 的素因子，但这一性质不能传递给实际加权张量；参考 Jacobi 的线性秩修正不能原样移植。它不排除低位移秩、其他分解或真实约消，也不控制特征值大小。

[原商的 prime-mass 定理](../../research/routes/normalized-prime-mass-20261004/NORMALIZED_PRIME_MASS_ALTERNATIVE_ZH.md)现在把成功子列的算术责任进一步分开：若同一非零原商的完整分母沿子列为 $O(n^2)$，则参考 Cauchy 左归一化内部的小素数正 Smith 质量与 cutoff 外实际共同理想抵扣之和至少为 $\kappa_{M,q}n^3+o(n^3)$。常数和完整定义见[专用接口](../research-main-direction-action.md#mellin-prime-mass-interface)。这是一条必要估计，不能删掉小素数项后宣称新素数自身有三次下界，也未证明该商失败。

[固定原商的新素数实例及局部耦合判据](mellin-constructions.md#mellin-new-prime-coupling)已经补齐：$M=12,q=(1,-2),n=1,m=0$ 的原 $4\times4$ 商在显示 cutoff 29 外，真实分母范数恰为 $150819738738130948176790998711171766745102395667$。该合数的全部新素数都未与分子约消；这是有限同对象证据，不是全阶增长下界。内部非单位 Smith 因子还须检查边界对其局部核的实际耦合。

<a id="saturated-fusion"></a>

## 饱和有理内部：同一个新商的 Schur 界与完整二次分母

[完整阅读与证据边界](../../research/routes/saturated-carry-20261018/READING_GUIDE_ZH.md)给实际全阶负Smith主项 $4rw(\log2)d^2$、完整二次账本与三项边界共同理想；原N12全方向规范的必要抵扣已精化到约6274.166462。下文4494.122046是此前较弱门槛；均不表示已取得约消。新半周期／Jacobi候选缺后续九份程序和日志。

[方法融合稿 §§2–3](../../research/routes/method-fusion-20261004/INTEGRATION_REPORT_ZH.md)在既有 Bézout 正则化输入上给出一个构造级组合。固定原域、非零整数方向和原边界，把内部扩大为 $\mathcal I_n^{\rm sat}=(D(xy)/R(xy))K[x,y]_{\deg_x,\deg_y<d_n}$，其中 $d_n=Mn+O_{M,q}(1)$。交叉权与内部权分别约消为整多项式 $RS$、$DS$；$R$ 的实零点不造成这些内积发散。报告是本地组合推导，尚无外部独立审定；本次核对了其所用 Schur 比较和末列分母引理的适用条件，复算了有限接口。

原内部包含于新内部，边界周期保持，关系下新商 $b_n^{\rm sat}>0$，继承的原 $B_s,C_s$ 继续有效。[同商双变量定理](mellin-constructions.md#saturated-bivariate-certificate)已覆盖每个固定偶 $M\ge4$ 与合法固定方向。定义

$$
\gamma_M=1+2\sin\frac\pi{2M},\quad
\varrho_M=\gamma_M+\sqrt{\gamma_M^2-1},\quad
\alpha_M=(\gamma_M+1)/2,\quad
\mathscr C_M=2M\log(\varrho_M^2/\alpha_M).
$$

对每个 $\varepsilon>0$，关系下 $\log b_n^{\rm sat}\le-(\mathscr C_M-\varepsilon)n^2+O_{M,q,\varepsilon}(n)$，其余嵌入保持线性对数高度。临界处只用 limsup／任意 $\varepsilon$，不声称真实渐近率。$N=12$ 的域内安全率约30.444272、极限保证率约31.025517；每个可能关系有显式 $S=S_0+4QD$ 的合法输入。

固定旧模型 $q=(1,-2),S=S_0+3D$ 的[有理证书](../../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#n12-certificates)取旧一变量与新双变量上界的较小值，保留 $C_n=433^{2n+1}$。[完整 $n=1,d=19$ 精算](mellin-constructions.md#saturated-exact-certificate)已得到364维原构造的商：$b_1=b_+b_-/4$，全部1102个整数残差为零；真实分母范数6467位，$\log N\mathfrak d_K(b_1)\approx14889.780630$，$\log\mathcal Q_1^{\rm sat}\approx14878.401709>0$。cutoff45外费用约14585.207900，两分块该部分互素。粗全阶上界约7140.466539仍未达门槛，固定阶精算不提供增长下界。原 $m=0$ 商、Jacobi/tensor 各自核算；接续责任见[同对象接口](../research-main-direction-action.md#saturated-fusion-interface)。

[同商算术质量定理](mellin-constructions.md#saturated-arithmetic-mass)现将责任明确为 $H_{\mathrm{fin},n}+P_n+G_n\ge(2rw+\sum_\sigma\log c_\sigma)d_n^2+o(d_n^2)$：$P_n$ 为小素数正 Smith 质量，$G_n$ 为原完整行列式的大素数共同理想。全 N12 规范若达到临界解析率减去 $\eta>0$ 的分母目标，必须有 $P_n+G_n\ge(4494.122046\ldots+\eta)n^2+o_q(n^2)$。两项都保留，这是必要条件而非已获得抵扣；旧 $S_0+3D$ 对象另需约4558.387389的补偿系数。

[固定实例完整账本](mellin-constructions.md#saturated-complete-ledger)补齐两个内部 determinant 及真正共同理想：$p>45$ 的共同理想恰为单位，全部新素理想存活；$P_{\le45}=\log(2^{70}5^{12}11\cdot13^7\cdot23^4)\approx100.728075$。14个小素数包括分歧处，乘积公式由整数恒等式验收，不外推到全阶。[实际压缩缺陷](mellin-constructions.md#saturated-compression-defect)满足 $96n+8\le\operatorname{rank}E_{d_n}\le96n+40$，旧 $n=1$ 精确秩136；不能免费消公共 $S$，也不能用秩不超过 $2n+1$ 的内部修正覆盖整个缺陷。该秩不提供分母增长下界。

[全阶条带压缩](mellin-constructions.md#strip-compression)在同一个 $V_d$ 中仅消去 $W V_{d-w}$ 的实际未截断列，得到 $k=2wd-w^2$ 维方程。原右端 $RSB$ 的除法商为零，低次数解完整重构；[整数行替换](mellin-constructions.md#strip-integer-row-replacement)将同一 $b_n$ 写成两张共享前 $k-s$ 行的整数矩阵比，保留 $(-\beta/L)^s$ 及全部有限处。N12 两块尺寸为 $96n+28$、$96n+20$，替换行数为 $n+1$、$n$，原 $4^{-n}$ 因子保持。

[有限矩形 CRT](mellin-constructions.md#strip-finite-crt)在 $D,S$ 互素时单射，余维 $2\deg D\deg S=32$。平方坐标变化仅有固定素数支撑和线性费用；右端分别为 $\lambda B$ 与零，内部仍含全部 $S$ 方程及角落相容条件。固定 $n=1$ 压缩至124／116维后，完整数与真实分母逐项保持；新整数表示没有新增共同理想抵扣或改善全阶分母上界。

[公共行核格](mellin-constructions.md#kernel-lattice-boundary)现给原条带矩阵对的完整理想身份：公共行最大子式理想乘以限制在饱和核上的边界行列式理想。两块核秩为1／2，真正的整基及单位约化已由双向生成式验收；固定旧实例降至1×1／2×2边界，公共行与剩余共同理想均不含 $p>45$ 因子，全部大素数费用仍为14585.207899741081。固定原条带系数坐标的完整 Gram 比较给任意整基1509／843位下界，交付基1510／844位；不外推全阶或任意环境换基。

[原内部的精确块递推](mellin-constructions.md#kernel-block-transfer)使用无限 Jacobi 路径投影，保留全部原截断；N12 末端 $wd=96n+56$ 维，状态上界 $2wd$ 随阶增长。推进主元的范围外费用集中于末端行列式，仍须计入原完整商。四个模分支验证361→152维 determinant 身份及原源解推进；没有重构 K 上152维的完整巨大有理矩阵。提交正文的全阶身份、默认证书验收和提交者未完成的额外重建分别记账。

[Rodrigues／C/E Apéry 的有理融合引理](../../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#rational-fusion)将六组原配比 $m=1,\ldots,6$、$n_C=4m,n_E=12m$ 的限制扩展到全部非退化整数方向与全部 $t\in\mathbb Q$：原绝对误差证书均有 $\Theta_t(q)\ge L_m>1$。两个退化方向由正性及分布排除。该证明不排除其他阶数、代数无理系数或有符号余项新证书；[旧整数结果](../../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md#route5-fusion)与[旧网格](../../research/routes/method-fusion-20261004/fusion_results.json)作为发展证据保留。

<a id="transport"></a>

## 全局 source：统一重构、完整耦合与实际周期行

当前理论叙述转到[完整阅读与证据边界](../../research/routes/source-holonomy-20261018/READING_GUIDE_ZH.md)：双探针、23维循环／20维商、整数返回、21行独立性与两列LCM均有新完整分篇。新稿报告的双支299段canonical认证缺最终附件，按来源报告使用；旧partial仍只证明其旧范围。当前责任是全局好纤维及同一映射的严格全嵌入CDT收益。下文原Ev修复限制、旧探针和规范配对的适用范围继续保留，不将新检测与原周期非零等同。

[完整 source 闭合](../../research/structural-period/global-transport-20261002/README.md)给原 value／参数导数、常数边界和逆 Euler 坐标，三个实际 saddle 的齐次输入及一个非零齐次配对继续可用。新增[统一重构证明](../../research/structural-period/source-retraction-20261004/PROOF_ZH.md)保留原规范源和完整耦合，产生周期敏感的基点分解；[完整分布稳定性](../../research/routes/coupled-stability-20261004/THEOREM_ZH.md)在明确双素因子范围内补齐原局部系数单射性。两份新稿均为本地推导，尚无外部独立数学审稿。

### 原返回、三维 B 行与完整有限部配对

[原点差分重构](../../research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)在全部原固定 $M,q,d$ 上给出 $D_M f=-2E H_M(\Omega_M)\Delta_Mf$，其中 $f=\operatorname{restore}(Ev_a)$、$\Delta_M=(B_0^{2M}-I)^{10}$。故任何有理系数微分算子的原点单值输出必为零；这个完整返回的非零微分修复不再是开放接口。原 $a_q$ 或保周期分量不由此被排除。

同稿 §§6.1–6.3 已给原 $a_q$ 经固定 $P\in K[z,\theta]$ 处理的 Taylor 算术和前缀分母控制，正向目标为 $Pf=0$ 且 $P\varphi_B\ne0$。完整连接在 $1/16$ 的残基满足 $A_0^2=-(33/2)A_0$，由此明确全反射像的代数 Frobenius 初值及其 $K(z)$ 最小共同消去子 $L_{16}$ 的输入；现有188维连接的精确残基检查只验证实际样例。该 `M3-d2` 输入的固定次数候选消去子可用显式有限前缀认证，候选算子仍未求得。$L_{16}\varphi_B\ne0$ 尚未判定，$Pa_q\ne0$、全局可用叶和完整预算也未证明。

同稿 §6.4 已在指定 ambient derivative 半整数扇区证明 $d=8$ 到 $d=2$ 的严格交织，并保留原 $-81\theta^4U_2$ 恢复输出；这不是全局B配对的非零认证。[实际92维区间运输输入](../../research/routes/source-origin-repair-20261013/UNIFORM_ORBIT_COMPUTATION_ZH.md)及两个 reviewed 试跑均未绕完B；旧1024-bit试跑已被原作者排除出严格误差证据。探针[现存43项结构证据](../../research/routes/source-probe-growth-20261013/structure_checks_20261018.json)属于较早稿／脚本，原稿声称的47项v2未附，不能替代实际 seed 或全局连接数据。本次只整理这些本地证据，未复跑。

[随原点双绕行变化的探针](../../research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)保留整个、奇、1周期性。完整865维实现的分层谱给 $R_w(X)=(X-1)^{128}(X+1)^5(X-w)^6(X-w^{-1})^6$，从而仅需145个初始探针确定递推，Fourier 支撑斜率至多一，候选顶边为次数至多5的多项式。初始支撑、实际连接系数及顶边非零尚未评价；全词齐次盲区、整数 word 和 CDT 全费用继续保留。精确程序只核对谱因素、递推与有限系数，未建立一般非零性。

[前置证明](../../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md#b-row)在原 $d=2$、零常数齐次 Taylor 扇区的有理初值基 $(V_B,V_1,V_3)$ 上给出规范 B 行 $(1,2\zeta(3),4\zeta(5))$，初值 determinant 为 $3826375200/7$。这不是整个63维齐次实现或完整带源系统的行。[实际参数原点返回](../../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md#scalar-return)给 $[\xi^4]H_2$ 的最高项 $-5\log^3z/(48z)$；$\xi=0$ 是延拓参数点，不能将它说成每个 primitive 样本的反例。实际有限 Fourier 行满足两矩约束，含 $\sin(2\pi\xi)(1-\cos(2\pi\xi))^2$；剩余多项式、系数域和 cutoff 未评价。

[完整 source 返回](../../research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md#full-return)在 $2\le d\le5$ 明确六个偶整数 Frobenius 分量和四个分数分量；任意原固定 $d\ge2$ 通过下限1的规范 Euler 积分提升，完整 Euler 核不删。$\xi=2/3$ 的六阶零与 Gamma 极点约消后保留非零 $K_d x^{-1/3}$，其参数导数含 $K_d x^{-1/3}(L_d-\log x/2)$。返回 source 不等于完整目标行，Gamma／polygamma 常数尚无原数域结论。

[原反射与共振滤波](../../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#resonance-filter)保持原初值、驱动、高三矩及标量。反射导数保留链式负号；在 $\xi=2/3$ 用

$$
\widetilde S=(\theta+1/3)S,\qquad
\widetilde T=(\theta+1/3)T+S/2
$$

同时杀共振 Gamma／log 块，不新增 $k=-1/3$ 极点。滤后常数为 $(1/3,1/2)$，不能省略。$d=2,\ldots,5$ 的 source 方程由15降到14阶，但未声称最小阶；滤后 value 的原点 B 循环为13维。原前缀清分母至多新增固定因子6，并非全部运输后算术的上界。

[完整 canonical B 配对](../../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#full-pairing)已写为同一确定路径、匹配 source 分支和实际 adjoint 行的 Hadamard 有限部：

$$
\widehat c_B(q)
=-\frac{2\pi i}{(m-1)!}
\operatorname{FP}\int_\gamma\mathcal K_B(x)\mathcal F_q^-(x)\,dx,
\qquad m=\max(21,2d+5)-2d-3.
$$

$x=1$ 端至多 $m$ 个反项，B端收敛；$d=2$ 至多14个，原固定 $d\ge8$ 至多2个。这是原目标完整扩张的公式，不是仅 source 商的公式；原 $M,q,d$ 和全部 inverse-Euler 规范继续在右端内。

[限定输入评价](../../research/routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md#numerical-results)对 raw 单个 $1/3$ source 及原 $1/3,2/3$、权 $+1,-1$ 对给出非区间运输诊断。后者的 $\eta\approx12923.56014260887985075\,i$、$I_8\approx-46.92469722670672402960\,i$、规范行约为 $-294.83656815869437747663$。$M=3$ 的原目标已由正性解决；N12中这对的原权为 $c_q(4)=\sqrt3(q_1-q_5)$、$c_q(8)=-c_q(4)$；单位权配对须乘原权才得到该对贡献，其他源对尚未评价。规范量可由实际高三矩交织解释为其他固定 $d$ 的同一 canonical 配对，但不能用 $d=8$ 的 Taylor 阵列替换原 $d$ 的算术费用。低／高设置相对差约 $1.138\cdot10^{-36}$、$1.780\cdot10^{-33}$，均不是误差界；没有严格非零、精确纯实／纯虚或一般 $q$ 的结论。

**剩余接口。** 一般原关系方向上的实际配对与必要数域／分母、返回分量的原点条件、单一整数 word、共同可用叶及 CDT 全费用仍须完成。三维 B 行、原完整返回和有限部公式不再列为未求出的对象；已知公式的全局评价、认证与全部原方向的覆盖继续开放。[统一收据](../../research/routes/b-pairing-evaluation-20261006/INTAKE_REPLAY.json)区分719项精确检查、冻结数值分析与未重跑的 GMP 路径运输。

### 原局部系数：耦合在明确范围内已经接通

[恢复的局部系数](../../research/structural-period/leading-coefficient-cotangent-20261002/README.md)仍按原参数维护：$d\ge3$ 的可达分支中 $t^{5/2}$ 系数消失，未证明更后项 $C(0)\ne0$。以下单射性专指 $d=2$ 的原 approach 系数，不能直接替代跨 saddle 配对。

| 输入 | 当前可用结论 | 范围与停点 |
|---|---|---|
| [原偶导子单奇素因子](../../research/structural-period/even-single-odd-prime-20261002/README.md) | 原局部系数的全指数单射性 | 原稿的 $2^e p^a$ 范围 |
| [双奇素因子完整稳定性及事件分离](../../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md#route2-coupling) | 原矩形界与全部素数幂反馈联合，$\beta_{p,r}<1$ 时原 $T_M(q)=0\Rightarrow q=0$ | $M=2^e p^a r^b$，$e,a,b\ge1$，不同奇素数 $p,r\ge5$；保留旧范围，新增 $(11,23),(13,17),(13,19)$ 全指数家族 |
| [辅助矩形全核分类](../../research/routes/exact-continuation-20261004/README.md) | 任意模数核由无锚路径恢复，$\dim\ker\mathcal R_m=1+t-\delta$；$m=105$ 有9维辅助核 | 自由辅助函数不是原 primitive 输入；不能从这个核推出周期关系 |
| [实际修正余切算子](../../research/routes/exact-continuation-20261004/README.md) | $K_{21}$ 有非实谱，排除该算子的正定自伴化；实际 $K_{105}$ 为24阶可逆矩阵 | 辅助矩形核与实际耦合核不同；有限可逆性不证明全模数结论 |

双素数证明使用完整 $R_N=(I-P_p/p)^{-1}(I-P_r/r)^{-1}$，$N=2M$；奇数支撑使2因子确实为恒等作用。令 $h=\|H\|_\infty$、$\varepsilon=\|\pi_UH\|_\infty$、$\eta=\|\pi_UR_NH\|_\infty$。当 $1-7\delta_{p,r}>0$ 时，有

$$
\delta_{p,r}=\frac{p+r-1}{(p-1)(r-1)},\qquad
h\le7\varepsilon,\qquad
\varepsilon\le\eta+\delta_{p,r}h,\qquad
h\le\frac{7\eta}{1-7\delta_{p,r}}.
$$

旧统一估计将全部反馈按7收费。新[事件分离证明 §2](../../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md#route2-coupling)将普通非单位位置按2收费，只对纯素数轨道的坏节点事件追加5。令 $\chi_4(u)=1$ 或 $-1$ 分别对应 $u\equiv1$ 或 $3\pmod4$，并置

$$
L_p=\mathrm{ord}_r(\chi_4(p)p),\quad L_r=\mathrm{ord}_p(\chi_4(r)r),\qquad
\beta_{p,r}=2\delta_{p,r}+5\left(\frac1{p(1-p^{-L_p})}+\frac1{r(1-r^{-L_r})}\right).
$$

完整无穷反馈满足 $\|\pi_U(R_N-I)H\|_\infty\le\beta_{p,r}\varepsilon$；$\beta<1$ 给 $h\le7\eta/(1-\beta)$，原有理余切核等价与反射条件使 $\eta=0\Rightarrow q=0$。因 $\beta\le7\delta$，旧范围全部保留。新增三对的简单有理上界依次为 $859/880,62/63,709/756<1$，覆盖 $(11,23),(13,17),(13,19)$ 的全部指数。

2026-10-13 的[好／坏节点相位回代](../../research/routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)进一步使用坏节点两条可用单位行的精确事件质量，在同一完整算子上得到 $\kappa_{11,17}\approx0.9383022221<1$、$\kappa_{11,19}\approx0.8916005005<1$；严格比较由有理数正差承担，覆盖两对的全部 $e,a,b\ge1$。推导给出非零输出下的量化稳定性，程序核验完整周期质量及剩余类身份；尚无外部独立数学审稿。

在 $p<r,p\ge11$ 中剩余 $(11,13)$，其新判据仍大于1；含3、5、7、更多奇素因子和奇导子仍不被这些证明覆盖。常数7在原未加 primitive 限制矩形类中可取等，回代利用特殊反馈相位，没有否定原最优性。判据失败不等于实际有核，局部单射也不替代原周期行和 saddle 配对。详见[专用接口](../research-main-direction-action.md#coupled-stability-interface)。

### 全模数 source 重构与周期敏感分解

固定原 $M$、原 $d$、同一基点和实际算子 $B=T_0$、$T=T_{16}$。令 $s=\lfloor(M-1)/2\rfloor$、$C_M=4(2M)^{10}$、$\alpha_r=2-\zeta_M^r-\zeta_M^{-r}$，原稿构造

$$
\Omega_M=(B^{2M}-I)^{10}(I-T),\qquad
F_M(X)=\prod_{r=1}^{s}(X-C_M\alpha_r^5)\in\mathbb Z[X],
\qquad D_M=F_M(0)^2.
$$

双重整除使 $F_M(\Omega_M)^2$ 消去全部规范 value／一阶参数导数源，并保留其非对角通道。在规范源逆像 $\mathcal W=\pi^{-1}(\mathcal C)$ 上，

$$
\Pi_0=\frac{F_M(\Omega_M)^2}{D_M},\quad \Pi_s=I-\Pi_0,
\qquad v_a(q)=h_q+s_q,\quad h_q=\Pi_0v_a(q),\quad s_q=\Pi_sv_a(q).
$$

$\Pi_0$ 保留齐次周期方向，$\Pi_s$ 恢复规范源商；$2\le d\le5$ 直接覆盖 raw 源，任意原固定 $d\ge2$ 通过 $J_d=(\theta+1)^{2d-4}$ 的精确右因子交织覆盖同一源商。原 $d$、目标及 Euler 核保持。该返回不要求先完成全模数局部首系数单射性。

原关系只能给 $\ell_B(h_q)+\ell_B(s_q)=0$。普通核含边界和 Euler 方向，不能缩成三维齐次模；投影未被证明与其他 saddle monodromy 交换。$D_M$ 只清群代数系数，$\|\Pi_s\|_{\ell^1}<2^{-19}$ 也只界定展开系数。[范围复核](../../research/structural-period/source-retraction-20261004/SCOPE_AUDIT_ZH.md)保留原分量各自的原点条件和 Taylor 算术责任。上述三维 B 行、实际 source 返回、无损共振修复及有限部公式补齐了明确连接输入，尚未建立全部投影分量的原点全纯性、原数域 Taylor 和完整连接矩阵；群代数和也不是一个合法整数 continuation word。

[全局接法核对](../../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#source-gate)进一步给实际投影展开支持中某个 word 的必要范数下界 $\|\rho(g)\|\ge4718587/5=943717.4$；它不是 CDT 能量下界。对原规范全纯状态 $Bv=v$，应核对 $(B-I)\Pi_0v=[B,\Pi_0]v$ 并排除负幂项，再证明 Taylor 算术及分母。报告的比较 Fuchsian 系统投影为 $\log4-\log z$，说明一般投影原理不足；它不是实际 source 的反例，实际交换子及 saddle 配对尚未算出。

下一步是[保留原规范的周期行、投影算术及全费用接口](../research-main-direction-action.md#source-retraction-interface)。已有齐次盲区仍适用于 $\Pi_s$；$\Pi_0$ 的恒等项保留原周期敏感性，不与旧定理冲突。

<a id="complete-schur"></a>

## 完整 Schur／Jacobi 辅助数：全素数上界已建，方向专属约消仍缺

新材料已经给出若干包含归一化分子新素数的完整上界，不能继续把所有新族都记作“尚无完整分母公式”。它们仍是不同辅助数，且当前上界均未达到自己的解析门槛；MAIN 的原对象保持不变。

| 固定构造 | 已完成的完整算术 | 当前限制 |
|---|---|---|
| [连续内部商与 q-free 向量提升](../../research/routes/parity-denominator-20261004/README_ZH.md) | Hilbert 左归一化只在固定宽度末列收费；真实 $b_q=Z(q)/(a^sU)$，含所有新素数的二次上界；向量版内部不依赖方向 | 常数仍过大；不是原冻结 parity 商的上界。全非零整数方向的最优统一理想也清零方向，不能直接压到单嵌入门槛 |
| [整数 Jacobi 共同小内部](../../research/routes/signed-schur-20261004/TERMINAL_AND_TRIAL_STATUS.md) | 真实 whole-wedge、反向恢复及次二次 primitive index；在原稿双嵌入模型中，完整上界约 $318.111548k^2$，解析衰减约 $11.828363k^2$ | 仍缺同一个最终辅助数的充分共同理想约消；clearer 或格的费用下限不等于最小 scalar 分母下界 |
| [tensor Jacobi](../../research/routes/tensor-jacobi-20261004/README.md) | 实际内部维数 $2k-3$；同一完整分子、分母的逐行公共因子满足 $\log F=6k^2+o(k^2)$；原稿双嵌入完整上界约 $244.664974k^2$ | 同一原商已有[无截断精算](../../research/routes/exact-continuation-20261004/README.md)；原解析率约 $5.105076k^2$，十四个有限样本不是无限费用估计 |
| [一般共同正密度](../../research/routes/signed-schur-20261004/trial-span/general-common-positive/GENERAL_SIGNED_CONSTANT_COMMON_INTERIOR_ZH.md) | 固定偶 $M\ge6$、全实域和满足半周期因子条件的源集；保留原周期，所有嵌入及全部有限处；安全上界 $d[25M/2+C_J-4\log2]k^2+o(k^2)$ | $d=[K:\mathbb Q]$，$C_J=8\log2+2\pi$；尚未证明任意原目标到该源集的合法有理约化，奇导子转换也不包含在该陈述内 |

连续向量族的 [Newton content 定理](../../research/routes/parity-denominator-20261004/NEWTON_UNIVERSAL_DENOMINATOR_CONTENT_ZH.md)给最小统一理想，而非有限方向猜测。零方向下限只限制全整数方向统一的费用；固定可能关系方向的额外约消仍可研究，primitive-only 统一性也不能免费沿用该定理。

[stripe、terminal 与 native 索引](../../research/routes/signed-schur-20261004/TERMINAL_AND_TRIAL_STATUS.md)保留全部 residue 类、实际 Frobenius 共轭、source 分离、第二 image、真实 regular border 与高 Smith 层。native 的相容组合上界约 $334.9968363$；dual-plus、tangential 和 tensor 是各自重建的新族，不把旧 minus 性质、相交素数带或重复因子累计为收益。下一贡献应接入[同对象全费用接口](../research-main-direction-action.md#complete-schur-interface)。

<a id="period-coupling"></a>

## 共同周期与 moving 辅助数：独立性和非零性已建，全局解析责任已明确

[完整阅读与证据边界](../../research/routes/common-source-moving-20261018/READING_GUIDE_ZH.md)给同一具体一重LCM首Hankel的无限非零、完整Padé极点包相消及 $o(s^2)$ 移动权重费用。最新未证终点是 $\sum_\sigma\log|\sigma\Delta_p|\le-(3[K:\mathbb Q]/(2t)+\varepsilon)s_p^2$；统一trace零与绝对值容量不自动给实际负率。旧多源CDT及三LCM对象仍按各自费用阅读。

[共同 Apéry／Legendre 周期包](../../research/routes/period-coupling-20261004/README.md)在原稿固定的两个源及共同代数曲线上合并周期；原关系使指定 target cusp 的函数全阶全纯，并已由[精确 transport](../../research/routes/period-coupling-20261004/common-apery/RETURN_CUSP_HOLOMORPHY_ZH.md)证明原 $H_{\rm rep}$ 在指定返回 lift 全阶全纯。返回值含未知 period 不妨碍全纯，也无需先证明它属于系数数域。该源族目前的有理约化只在原稿目标范围内成立，不能当作一般导子的统一构造。目标函数可填、候选基全部可填、覆盖上可填与原变量平面上单值是不同条件。

| 方法输入 | 已完成 | 真正停点 |
|---|---|---|
| [多 period Wronskian](../../research/routes/period-coupling-20261004/wronskian/FULL_PERIOD_PV_AND_WRONSKIAN_INDEPENDENCE_ZH.md) | 完整齐次 PV 底场独立性、外积三角独立性、cusp 耦合与真实前缀 content；共同代数域上的最小 scalar order 为 $\binom{r+2}{2}$ | 回到原变量需支付代数域次数；moving 阶数的归一化、分母、真实分歧与全局能量仍联合收费 |
| [三次 trace 与低 type logs](../../research/routes/period-coupling-20261004/common-apery/new-coordinate/ARITHMETIC_WINDOW_LOG_AUXILIARIES_ZH.md) | 原始 trace 的前缀分母理想对数范数为 $4n+o(n)$；真实 log 辅助 type 为 $1/3,1/5$；固定 shift 的算术窗口证明 trace 与两个 logs 的代数独立 | 必须建立实际 trace 和全部 logs 在同一组 maps 上单值全纯，并核 finer transport 费用与数域平均能量 |
| [原固定十五行](../../research/routes/period-coupling-20261004/common-apery/new-budget/SHARP_FIXED_FIFTEEN_PROFILES_ZH.md) | 精确费用 $391/900$ 与固定 pure-LCM profiles 锐性；同 maps、同 rank 的合法纯辅助族费用 $211/900$ | 已被指定基线严格支配，继续优化同一行阵列不能闭合；稀疏单 period 加纯 log 幂的明确全幂数族也受支配，仍未排除其他新函数族 |
| [实际 moving x-Hankel](../../research/routes/period-coupling-20261004/moving-sieve/ACTUAL_NONZERO_MOVING_HANKEL_AUXILIARY_ZH.md) | one-witness 素数给精确非零性和完整整数化；全有限处收费包含延迟 period 修复及 level | 需要真正依赖原关系的全局解析估计；标准 cut 的容量界只是上界，不能当作 determinant 下界 |

[原 Sun–Zhou 两点 forcing germ](../../research/routes/period-coupling-20261004/holonomy-cost/SHARP_GERM_DENOMINATOR_ZH.md)在 $K=\mathbb Q(\sqrt3)$ 的真实前缀共同分母满足 $\log N\mathfrak D_n(g)=13n+o(n)$。所述本原整数方向、固定微分多项式及系数理想为单位的 $o(n)$ 阶滤波保留该斜率。这只约束 whole-germ／prefix 成本，不是最终 Padé 或 Hankel 最小分母的下界。

[二次 isogeny 塔](../../research/routes/period-coupling-20261004/common-apery/isogeny-tower/TOWER_ENTRY_ZH.md)每级的函数域、整数 germs、共同 Legendre 方程及 cusp 分歧已经建立；type 缩小时，覆盖次数、亏格和实际解析域同步改变，当前仍没有正 CDT 预算。

纯 q-Hankel 支线已有固定小矩阵公式与无条件正增长；它不适用于乘真实齐次周期后的 x-Hankel。[无条件 same-jet completion](../../research/routes/period-coupling-20261004/x-hankel/channel-next/UNCONDITIONAL_SAME_JET_TARGET_COMPLETION_ZH.md)又证明指定有限 origin／target 窗口及现有局部信息尚未向这个实际 determinant 传入原关系的额外优势。这不排除整个 Hankel 方法，接续工作须使用不被该 completion 保留的全局输入，见[周期与解析接口](../research-main-direction-action.md#period-coupling-interface)。

路径的 exact Rouché／Bernstein 证书及 rational transport 验证器已经发布；证书重组完整性、固定费用复算与数学全阶审读分别登记在[接入记录](../../history/docs/auxiliary-period-intake-2026-10-04.md)。三次代数坐标或有限 resolvent 并未支付无限 period monodromy。

<a id="bisector-dense"></a>

## 角平分线与 dense：已知完整状态，尚缺获胜的周期分离

### 已有输入

[角平分线 Hermite 族](../../research/structural-period/PRIMITIVE_BISECTOR_HERMITE_ZH.md)换成角适配的二次权重，保持原周期系数为一，给原域代数余项、关系假设下最终非零小量及有界共轭。它是新辅助族，不能继承旧高次 primitive 的滤波禁阻或分母。

由 Hankel、Beta、径向 Rodrigues 到 dense 双极点的变化与准确费率保存在[历史记录](../../history/docs/structural-period-proof-map-2026-10-01.md)。这些构造各有自己的实际误差和费用。当前 dense 的有效输入集中为：

| 输入 | 支持内容 | 范围或限制 |
|---|---|---|
| [五个完整辅助函数](../../research/structural-period/BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md) | 原周期与完整代数余项，保留 harmonic 和 polynomial tails | 周期系数局部为单位不控制所有小素数和全域行高度 |
| [完整五状态递推](../../research/structural-period/BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md)、[零启动](../../research/structural-period/BISECTOR_DENSE_ZERO_START_PLUCKER_ZH.md) | 同一完整函数、周期系数、余项的递推；实际二阶 minors 的大素数单位理想 | 一组 minors 生成单位理想不使某个固定 minor 处处为单位 |
| [完整基本解矩阵与 content](../../research/structural-period/BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_ZH.md) | 显式行列式、正反向 entries 和全素数线性指数粗界 | 现成 scalar inverse 测试未得到范数趋零；更好分离行仍开放 |
| [实际 Frobenius 余项](../../research/structural-period/BISECTOR_DENSE_FROBENIUS_REMAINDER_ZH.md) | 完整高极点层与原方向的实际 residue | 在明确移动窗口，局部整的周期系数一行保留赋值 −2；允许行系数有移动极点的情形未覆盖 |

### 当前确切停点

固定原方向后，可选固定基阶并去除固定坏素数，在相应移动素数窗口得到局部整行的真实线性分母成本。二阶 minors 的高层相消与单一余项的分母仍是两件事。原始有限处 polylog 整性只给同余，不能把指定实周期为零运输成有限处周期为零。

需要在同一原方向上构造周期系数为一的实际分离行，核其非零误差、所有嵌入、行系数的新极点及完整余项理想，证明整数范数矛盾。[高重数候选](../../research/structural-period/BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_ZH.md)目前只有作用量和指定证书比较，尚非全轮廓的实际误差渐近。

<a id="euler"></a>

## Euler：原单一周期关系与实际可填闭路

这里“可填”指指定分支在原点经过有限覆盖后全纯。函数重设初始坐标不能删除原函数实际产生的周期行。

### 当前可用的结构

- [奇 level 完整原点判据](../../research/structural-period/EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)、[偶二幂完整判据](../../research/structural-period/EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)与[原函数的 gauge 及剩余周期行](../../research/structural-period/EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_ZH.md)在各自范围区分有理条件和仍需处理的 transported 周期行。只用原单一关系时，该行必须属于已知关系的允许张成，不能因其不在已知张成就宣称实际值非零。
- [奇 level 全参数三段词分类](../../research/structural-period/EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_ZH.md)、[axis-affine forcing](../../research/structural-period/EULER_AXIS_AFFINE_FORCING_NONCANCELLATION_ZH.md)、[shared-five 指定词排除](../../research/structural-period/EULER_SHARED_FIVE_DIAGONAL_FORCING_OBSTRUCTION_ZH.md)及[独立双参数的一个 origin block](../../research/structural-period/EULER_INDEPENDENT_EULER_ONE_ORIGIN_BLOCK_OBSTRUCTION_ZH.md)各限定输入、level、词型和参数，不合并为全部 Euler 方法失败。
- [非互补参数的系数域门槛](../../research/structural-period/EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_ZH.md)要求使用实际归一化的系数域。对有理参数，若其与参数域的交域全实，已有下降仍排除 affine 修复非零 axis forcing；真正越过这条门槛需核非实修正或受控扩域。

### 当前确切停点

尚无带完整原点条件的新有效固定闭路，也没有因此获胜的算术曲面预算。下一步须给出完整 word、全部残差行和最后周期行，证明只使用原关系即能可填，再核独立行、原域或扩域、所有地方的分母和能量。任意长词、不同外侧幂及适用范围之外的输入仍开放。

<a id="brown"></a>

## Brown：双变量周期闭合与真实共同模

### 当前对象及输出

[完整双变量周期 forms](../../research/structural-period/BROWN_BIVARIATE_EXACT_PERIOD_FORMS_ZH.md)先核全部 products 的周期闭合；[双线性 tensor-Hilbert 矩阵](../../research/structural-period/BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_ZH.md)取同一原方向、完整圆分权重、整数补空间及真实非对称 Schur 余项。其周期块为单位置换，充分大阶行列式非零，解析和有限处使用该稿自己的定义。

[共同模的精确 quotient](../../research/structural-period/BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md)保留同一矩阵中两项的实际相消，不能由 Hilbert 逆的整性直接删除交叉分母。[圆分 resolvent 非零](../../research/structural-period/BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_ZH.md)保证固定非零有理方向的对角局部主项仅有有限坏素数；此处取共轭的是代数 resolvent。

[carry 格](../../research/structural-period/BROWN_TENSOR_HILBERT_CARRY_LATTICE_ZH.md)、[近素数递归](../../research/structural-period/BROWN_BIVARIATE_NEAR_PRIME_CARRY_RECURSION_ZH.md)及[weighted minors 的 look-ahead](../../research/structural-period/BROWN_WEIGHTED_MINORS_CARTIER_AND_LOOKAHEAD_ZH.md)已给条件下实际层与一元单位指标间隔，仍保留所有边界项。

### 当前确切停点

近素数递归依赖两个实际 moving determinants 为有限处单位；实正性不能替代这一条件，改变阶数的 look-ahead 不能使原阶数自动单位。对角局部成本也不能替代同一固定阶的全素数预算。

需要控制真实共同模的所有地方费用及归一化成本，并与该矩阵自己的全部嵌入余项合账。[M-step 矩阵的完整二次 Schur 率](../../research/structural-period/BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md)保留为独立结果；未建立特殊化关系时，不能与双线性矩阵的共同模直接配对。该率现已核实适用于上文原域 Bézout m=0 商；这里双线性矩阵的共同模仍没有转为那个商的 scalar 分母。旧高极点矩阵、单变量 bilinear 及新双变量矩阵同样分开。

<a id="catalan-determinant"></a>

## N12 周期对齐行列式：全大阶非零与明确证书的算术障碍

[完整推导](../../research/routes/catalan-determinant-20261007/REPORT_READABLE_ZH.md)固定 $q=(q_1,q_5)\in\mathbb Z^2\setminus\{0\}$、$K=\mathbb Q(\sqrt3)$、$a=q_1+q_5,b=q_1-q_5$ 和 $\xi_q=4(q_1\Lambda(\pi/12)+q_5\Lambda(5\pi/12))$。新 $A_n$ 的对角为 $-S_2(12r;q)$，非对角为 $(S_1(12s;q)-S_1(12r;q))/(12(s-r))$；$\Delta_n=\det A_n$，实际矩核 $M_n=A_n+\xi_qI$。这是新辅助族，不套用原 Rodrigues、residual 或 source 的 B 配对费用，不共轭指定实关系。

[十二基块](../../research/routes/catalan-determinant-20261007/REPORT_READABLE_ZH.md#nonvanishing)的36个有理系数经精确核验；$\sqrt3$ 系数分离证明每块对**全部**非零有理方向非零。每个固定 $q$ 有可计算有限例外 $E(q)$；充分大 $p\equiv1\pmod{12}$ 且 $p\nmid E(q)$、$n=2p$ 时，两个 $\mathfrak p\mid p$ 均有 $v_{\mathfrak p}(\Delta_{2p})=-4p$，因此有无限非零子列。冻结检查中的四个模零分支保留，不能声称每个该同余类素数都通过。

[原全素数推导](../../research/routes/n12-full-certificate-20261013/REPORT_ZH.md)的一至三阶块给 $92/39$ 下界；[四阶 Bézout 证书](../../research/routes/arithmetic-frontier-20261018/FOURTH_BLOCK_ZH.md)提高到 $35/13$。进一步的[任意阶局部块定理](../../research/routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md)以 Abel 范数界和负定性处理 $v\ge2$，Schur 补处理 $v=0,m\ge2$，有理广义谱正负间隙处理 $v=1$。固定任意 $R$ 后，$n/R<p<12n/13$ 的全部素数、全部分支均有 $v_{\mathfrak p}(\Delta_n)=-2n$；先取 $n\to\infty$ 再取 $R\to\infty$，得到 $\liminf n^{-2}\log N\mathfrak d(\Delta_n)\ge48/13$。坏素数集可依赖 $R,q$；没有交换两个极限。所有充分大阶仍非零。

[旧统一椭圆证书](../../research/routes/n12-full-certificate-20261013/ANALYTIC_KERNEL_ZH.md)的极限率约1.875312。[真实四色核](../../research/routes/natural-rational-kernel-20261018/REPORT_READABLE_ZH.md)保持混色 Cauchy 行列式，利用第一矩惩罚和有理平方对偶，将实处率严格提高到 $239/100$；[精确常数证书](../../research/routes/natural-rational-kernel-20261018/result.json)及[内部复核](../../research/routes/natural-rational-kernel-20261018/REVIEW_20261018_READABLE.md)已通过。但 $48/13-239/100=1693/1300>0$，故这套固定证书仍不能沿任何无限子列获胜。任意阶块另经[内部数学复核](../../research/routes/arithmetic-frontier-20261018/GENERAL_BLOCKS_REVIEW_ZH.md)；原二至三阶证据保持冻结。[专用接口](../research-main-direction-action.md#catalan-determinant-interface)据此调整；主猜想及原 Rodrigues 缺口保持。

[整个绝对值方法的限制](../../research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_READABLE_ZH.md)进一步取正实单色、两侧密度 $6x^5$，精算 $E_1=-38/15$、$E_{12}=-3+2\log2$，得到真实能量 $>-11/3$。该颜色在每个可能关系方向均出现；由有界密度和 Jensen 得逐项逐点绝对值积分和本身的同一下界，故完整证书的对数二次系数至少为 $48/13-11/3=1/39>0$。[内部复核及共轭补充](../../research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_REVIEW_READABLE_ZH.md)另证实际 $\log|\det\sigma(A_n)|=O_q(n)$ 的双边界，故即使用共轭精确值也无法弥补这一差额。这排除继续仅优化此无抵消能量的方法；原积分与颜色项的相位抵消仍未控制。

<a id="natural-schur"></a>

## 一般自然周期矩阵：完整约消对象与必要门槛

[完整阅读与证据边界](../../research/routes/natural-global-nonvanishing-20261018/READING_GUIDE_ZH.md)已给一般N及每个固定非零有理方向的充分大阶非零；[围道与相位全文](../../research/routes/natural-contour-archimedean-20261018/READING_GUIDE_ZH.md)给非零周期嵌入双侧渐近、$\log16$上界与N12完整相位分解。现缺同一有符号行列式的充分相位收益与完整分母预算，有限处有理方向不与实零周期诊断混用。

固定偶数 $M\ge4$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$、$r=[K:\mathbb Q]$ 和不随阶数变化的 $0\ne q\in\mathbb Z^{I_M}$。[自然矩阵全文](../../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md#fixed-object)用 $U_q(k)=\sum_aq_a(\zeta_M^{ak}-\zeta_M^{-ak})/(\zeta_M-\zeta_M^{-1})$，满足 $\mathcal M_n=A_n+\xi_qI$。$M=12$ 时与上节周期对齐矩阵的归一化一致；一般 $M$ 的非零子列不能自动继承 N12 十二块定理，也不使用原 Rodrigues 的费用。

$k_0=\min\{1\le k<M/2:U_q(k)\ne0\}$ 对全部非零方向存在；$U_q(pk)=\nu_p\sigma_pU_q(k)$ 是代数恒等式，未共轭指定实零关系。排除固定有限坏素数，令 $T=M(n-1)$，在 $T/(k_0+1)<p<T/k_0$、$p>n-1$、$p^2>T$、$p>k_0$ 的首活跃带上取 $\ell_p=\lceil k_0p/M\rceil$、$R_p=n-\ell_p$。[完整局部 Schur 补](../../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md#full-schur)和[后续递推](../../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md#schur-recursion)给

$$
v_{\mathfrak p}(\det A_n)=-2R_p+v_{\mathfrak p}(\det\mathscr S_{p,n}),\qquad
\overline{\mathscr S}_{p,n}=\overline{A_{\ell_p}}+
\frac{\overline{U_q(pk_0)}}{M^2}\sum_{j=\ell_p}^{n-1}v_jv_j^{\mathsf T},
\quad v_j=((j-a)^{-1})_{0\le a<\ell_p}.
$$

相邻合法阶仅增加秩一项；位移秩至多2，但矩阵与生成向量仍随阶数增长。[二重约消](../../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md#double-cancellation)在 $M=10,q=(1,-1),n=32,p=181,\zeta\equiv46$ 上精确给 $\eta=2$、$v(\det A_{32})=-24$；第二层残量为 $143-10\equiv133$，完整整数代表行列式另给 $\det B_p/p^2\equiv47$。邻阶额外赋值为零，这不是无限族。

[完整局部更新与持续一维核平方定律](../../research/routes/natural-schur-local-20261013/REPORT_ZH.md)（2026-10-13，本地推导与内部复核）把递推提升为 $\mathscr S_{n+1}=\mathscr S_n-\delta^{-1}ww^{\mathsf T}$，其中 $\delta$ 为局部单位，无须补矩阵可逆。一维剩余核与 Cauchy 向量配对非零恰对应下一阶可逆；连续保持一维核时，固定基下的剩余标量满足 $r_{n+1}-r_n=(\lambda/\gamma)\epsilon^2$，系数为单位、$\epsilon\in p\mathcal O$。相邻约消赋值若不同，较小者必为正偶数；一重／至少二重的状态在这种连续段内保持。25个旧奇异分支、36次 $p^5$ 相邻更新及5个原始有理矩阵重建已验收；通用局部对照允许二重变三重，因此该定律不提供高层质量界。

写 $\eta_{p,\mathfrak p}=v_{\mathfrak p}(\det\mathscr S_{p,n})$，在非零阶以全部剩余次数加权：

$$
\mathcal E_n=\sum_{p\ \mathrm{in\ band}}\sum_{\mathfrak p\mid p}
f_{\mathfrak p}\min(2R_p,\eta_{p,\mathfrak p})\log p.
$$

[必要门槛](../../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md#cancellation-threshold)只针对现有 Gram／其他嵌入上界证书：若它沿非零无限子列给小于1的整数范数上界，则 $\mathcal E_n\ge(rM/[k_0(k_0+1)^2]-\log4)n^2+o(n^2)$。$M=10,k_0=1$ 的系数 $5-\log4$ 约3.613706，须消掉首带加权费用约72.2741%；系数非正时门槛无实质内容，其他素数尚须计入。有界额外层数只带来 $O(n)$ 收益。

自然列池的[滤波高度限制](../../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md#filter-height)仅在非退化整数周期系数矩阵 $C$ 及稿内素数条件下给 $\sum_p\delta_p\log p\le\log|\det C|$，不排除低周期秩或新列池。完整成本现有二次上界 $r(M+1/M)-\log4$ 为正；改善素数计数误差不改变该证书主项，不证明真实成本下界。[专用接口](../research-main-direction-action.md#natural-schur-interface)仍开放。

<a id="hankel-punctured"></a>

## 具体 Hankel 压缩与穿孔插值：保留原周期后的费用

[有理函数压缩族](../../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md#hankel-compression)固定 $d\ge2,B\ge0,A=d+B-1$，整留数矩阵 $V$ 保证 $\mathcal B=V^{\mathsf T}A_{A+1}V$、$C=V^{\mathsf T}V>0$、$\beta_{d,B}=\det\mathcal B/\det C\in K$ 只带原周期。其多项式空间恰为移位 Legendre 的 $L_B,\ldots,L_{B+d-1}$，同一空间有理换基不改变完整证书。$H_{ij}=1/(M(i+j)+1)$、$G=V^{\mathsf T}HV$、$\tau=\operatorname{tr}(C^{-1}G)$、$Q=\|q\|_1$，$C_0=(M/2-1)MQ/4,L_0=MQ/2$ 给

$$
\mathcal U_{d,B}=N\mathfrak d(\beta_{d,B})\,C_0^d
\frac{\det G}{\det C}(C_0\tau+L_0)^{d(r-1)}.
$$

Smith 完整分母公式继承[原引理](../rodrigues/lemmas/05-denominator-ideal.md)，包含归一化新增素数；$M=10,q=(1,-2),d=3,B=1$ 的截断30外真实出现 $41^2$。本机从零重建的228例全部非零、$\mathcal U>1$，152个 $B>0$ 样本比同维 $B=0$ 更差；没有本族无限子列非零定理，也没有全参数失败定理。

[生成函数](../../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md#interpolation) $F_q(1)=\xi_q$ 及 $\theta^2F_q=R_q$ 留下非零分支项；清端点积分常数不修复整函数条件。穿孔延拓的[交换子](../../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md#punctured-interpolation)固定低阶对数并使 $F\mapsto F+c(2\pi i)^2$，因此有限代数覆盖加低阶对数上的有理运算不能单值化非平凡的 $F$ 依赖。路径余项有 $MQ R_*\mathscr L^2/(8\delta\rho^2)$ 有效界，尚无全局插值／高度／净预算；无限覆盖、非有理变换和完整 holonomy 未被排除。

一般周期级数没有特征乘性，各 $L$ 函数无零点不推出其组合无零点。CM 纯 Hodge 类不恢复混合扩张参数；完整群平均消掉奇部分，形式自由性不证明数值取值单射。这些[具体失败接口](../../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md)没有排除整个研究方向；待交付量见[压缩与插值接口](../research-main-direction-action.md#hankel-punctured-interface)。

<a id="dense-zero-hankel"></a>

### 密集零点与半周期整体导数

[密集整数零点高矩族](../../research/routes/dense-zero-hankel-20261013/REPORT_ZH.md)取 $a=An,b=Bn,d=Cn$、$sB+2C\le2A$，以全周期双极点保持原 $\xi_q$。正确规范化、falling-binomial 基全部素数粗整性及 mixed-minor 下界已给；首活跃指标 $\ell$ 满足 $(\ell+1)C+\ell B/M<A$ 时，明确素数子列上有 $v_{\mathfrak p}(J_n)=-2Cn$。主嵌入全局 majorant 未认证；[平方族全参数障碍](../../research/routes/dense-budget-20261015/REPORT_READABLE_ZH.md)证明当前局部／仿射-sech证书不能通过调整合法平方参数获胜。[半周期整体导数族](../../research/routes/arithmetic-frontier-20261018/REPORT_ZH.md)的 rank-one Cauchy–Binet 全处界与明确条件下的无限非零子列现已补齐；其现有平方证书全参数二次费用严格为正。直接半周期 Gram 的一次周期系数矩阵有惯性 $(o,o,e-o)$，消去该周期的子空间维数至多 $\lceil m/2\rceil$；N12 可能关系方向的该周期非零，故截止量没有免费减半。它们与旧 Legendre 子空间分别记账。

## 十二分角的几何构造

在十二分角的[闭全测地曲面拼接](common-closed-surface.md#signed-hybrid)中，完整双曲结构与其忠实稠密域共轭给出两类块的体积和、体积差。若两座拼接流形有共同有限盖，两类块数都必须按同一覆盖次数比缩放。各块为真双曲块，闭曲面不切尖端。两种尖点形状排除了沿整体反向对称产生的抵消；共轭表示的有界体积类有满范数，其基本类配对仍待证非零。[共同盖证明](common-closed-surface.md#commensurability) · [零体积检验](common-closed-surface.md#zero-test)

固定接缝标记后，少数尖点的形变可在保持全群忠实与稠密的同时把表示体积调到精确零。保持全部外围幺幂时，指定共轭特征局部孤立。在同一簇长填充中，两种表示体积的变化有不同的二次首项，首项之比无理。未填流形的指定基本类配对仍开放。[忠实零表示](common-closed-surface.md#faithful-zero-deformation) · [两类尖点的填充比较](common-closed-surface.md#cusp-deformation-test)

同阶锥填充后取 $p$ 重循环覆盖，所得光滑闭双曲流形的几何表示和忠实稠密域共轭的体积分别为 $pV_0+O(p^{-1})$ 和 $pW_0-\pi^2j^2(C_E-C_G)/p+O(p^{-3})$，其中 $C_E-C_G\ne0$。若 $W_0=0$，共轭体积按倒体积量级趋于零。$5_2$ 结上另有完整体积与 $n$ 成正比、正共轭体积为 $O(n^{-2})$ 的光滑闭例。所有闭流形上统一的倒体积正下界已被排除，原混合流形的中心配对仍待决定。[闭盖体积展开](common-closed-surface.md#closed-cone-covers) · [正的小共轭体积](closed-small-galois-volumes.md)

对短核，真实未填尖端和嵌入核管的等面积比较给出总亏损的 $1-O(m^{-2})$，其余部分有严格正的 $m^{-3}$ 量级差。[局部体积比较](turks-head-cone-periods.md#core-cusp-comparison)

[拓扑理想剖分的体积间隙](turks-head-volume.md#regular-cell-gap)区分流形的实际剖分与有向形状和。充分大的 $T_m$ 没有 $4m$ 块的拓扑理想三角剖分；其填充短核也排除了所有二面角有统一正下界的几何理想三角剖分族。

<a id="borromean-capping"></a>

对 Borromean 环补空间中的完整正向整数循环，每条边的截断长度按 $\nu_e-6k_e$ 加权后，所得总和的负值乘以 $\pi/6$ 给出整链亏损的上界。已有四轴候选能让该上界趋零，仍缺满足其余边长度抵消条件的全局配面。标准边星外已能配上随绕数增长的多层。四轴候选在 $\delta=O(1/k)$ 的预算下至少要用 $c k^3$ 块，且源尖点链接中围绕中心的标准六价圆盘半径有界。[多层构造](turks-head-volume.md#borromean-star-collar) · [尖点面积与块数下界](borromean-star-face-matching.md#small-cusp-scale) · [长度判据与链接限制](borromean-edge-length-balance.md)

取轴端点 $1/q$、绕数 $k=q^2$，已有亏损 $O(k^{-1})$ 的连通开放链，四条中心构成源四边形。两个配面环路的交换子迹为 $18$。完整的度数一八块闭链提供另一组精确面记录，总亏损固定为正。[带四条中心边的开放链](borromean-edge-length-balance.md#connected-four-stars) · [矩阵标记的独立核对](borromean-matrix-audit.md)

[十二分角与 Turk’s head 剪拼](turks-head-volume.md)由链环的四个变形形状构造变号泛函。对 $m\ge17$，表示其剪拼类所需的圆分域外理想四面体在有符号整数计数下最少为 $4m$。在指定实嵌入，写 $\delta_m=4mv_3-V_m$，有 $2\delta_{2m}-\delta_m>0$ 且其首项为 $\sqrt3\pi^4/(8m^3)$。固定若干倍数后的亏损关系具有二次系数下界。

[锥角闭路与实际体积](turks-head-cone-periods.md)将原函数的回程实部精确分为两个值。不同尺度的全纯函数芽在 $\mathbb C(x)$ 上代数独立；结合限制 Pfaffian 分块定理，有限个固定尺度间多项式高度的实际标量关系只能发生于对数幂数量的阶。函数芽与单个实际体积的断言分别见该稿第 2、3 节。

该稿第 5–9 节从 $\pi/3,\pi/2$ 两个标准端点给出整余弦权重。相邻两阶的标准体积形式最终可定号；约分后大小等价于常数乘 $q_n/n$。形状分支点 $2\pi/3$ 迫使逼近的两支形式展开均超越，故每个充分大的 $[N,N^2]$ 至多有 30 阶满足 $q_n\le n$。对固定 $a\ge2$ 的阶数 $ap-1$，充分大素数 $p$ 上有线性下界。该族仍缺 $\liminf q_n/n=0$。宽窗口另有投影及支持数限制，五行有理解给出代价的双侧界。[分支点与计数](turks-head-reduced-denominators.md) · [素数降阶与幂塔](turks-head-prime-descent.md)

<a id="volume-regulator"></a>

## 一般体积／regulator 与单嵌入周期

[指定实嵌入的直接检验](single-embedding-local.md)用整数有限差分定位短区间内的可能关系，另由[双边积分](single-embedding-local.md#all-scales)排除一类跨全部分母的方向。固定分母下的[正积分](single-embedding-local.md#measure)仍需处理变号分子。以上推导不使用固定直线判据。

[圆分路径证明稿](../../proof/MAIN.md)给出了依赖预印本的单嵌入论证。取常数与反对称二字坐标得到二维子动机。全体嵌入只用于检验扩张非分裂，指定嵌入靠固定直线判据处理。需独立复核[外部输入及适用条件](../../proof/MAIN.md#sources)。下列体积和分母估计仍保留各自的适用范围。

[完整阅读与证据边界](../../research/routes/volume-conjugates-20261018/READING_GUIDE_ZH.md)补齐同域平方根、合法奇采样单位与奇素数整除；原关系下真实相对范数 $R_m\sim c m^{-(2J+1)}\ne0$ 已收缩。其他基域嵌入仍有实际正增长，缺的是全部嵌入的绝对整数范数收益。[加法高度支线](../../research/routes/additive-height-20261018/READING_GUIDE_ZH.md)和下方全源滤波使用各自的新辅助对象。

固定任意 $N\ge3$ 和 $0\ne q\in\mathbb Q^{I_N}$，$\Xi_N(q)=\sum_aq_a\Lambda(\pi a/N)$；$F=\mathbb Q(\zeta_N)$ 与实域 $K$ 分开使用。[实际径向体积](../../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md#radial-volume) $V_q(u)=\sum_aq_aD(e^{-u+2\pi ia/N})$ 为偶函数，$V_q(0)=2\Xi_N(q)$。Okada 的 $k=1$ 输入给 $V_q''(0)=-\frac12\sum_aq_a\cot(\pi a/N)\ne0$。若原关系成立，原点可以是孤立非退化二重零点；曲率和显式下界不排除这个零点。

### 同一体积的共同核与闭合补偿

[代数核](../../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md#common-kernel)给原体积的共同正权积分，$P_q\in\mathcal O_K[Y]$：

$$
2\Xi_N(q)=s\int_2^\infty\frac{P_q(Y)}{\Psi_N(Y)}
\frac{\operatorname{arcosh}(Y/2)}{\sqrt{Y^2-4}}\,dY,\qquad s=\sin(2\pi/N).
$$

$P_q(2+X)$ 非零系数同号是**一个方向**的充分非零证书。任取两个不同 primitive 下标存在无限整数方向使核在 $[2,\infty)$ 变号，排除全部方向统一同号接法，不给零体积反例。有符号独立径向 Hessian 对混合 $q$ 为鞍点，不满足 Casson–Rivin 正向角结构严格凹性的条件。

[原径向链](../../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md#bloch-boundary)在 $F(t)^\times$ 未取 Steinberg 商的有理外平方中有边界 $t\wedge\prod_a(1-t\zeta_N^a)^{q_a}$；赋值逐项读出 $q_b$，非零方向不闭合。[五项补偿](../../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md#five-term-compensation) $[tz]-[t]+[tc_z]-[c_z]=[z]$、$c_z=(1-z)/(1-tz)$ 恢复有理化零边界，也带回 $C_q(t)=2\Xi_N(q)-V_q(-\log t)$ 的完整体积。不能丢弃补偿，尚未构造正向完备流形。

### 有限圆分乘积与统一正矩（2026-10-18 核验）

[同体积变换](../../research/routes/volume-transforms-20261013/REPORT_ZH.md)给全正圆分乘积 $\alpha_m$ 与整数消项 $\beta_m$，在原关系下分别具有非零的 $m^{-1}$、$m^{-3}$ 首项及显式余项。素数子列的真实分母理想已精确识别；直接相对范数及真正下降到原域的共轭整数单项式会丢掉新增单位通道。固定共轭的内部零点常数不能省略，完整 regulator 还给另一个指数增长共轭。

[同域位移滤波](../../research/routes/volume-transforms-20261013/REPORT_ZH.md#same-conductor-filter)进一步给允许增长阶的统一误差；[统一非零定理](../../research/routes/volume-transforms-20261013/REPORT_ZH.md#growing-order-nonzero)证明固定 $N,q$ 下所有 $m\ge1$、$J+1\ge L_0(N,q)$ 都满足关系假设下 $\Gamma_{J,m}\ne1$。取 $n=J+1=2^s$，在适当素数子列上选择该数或倒数，得到真正的非零代数整数 $Z_{n,p}-1$，全部有限处分母已经消除。其环境域为 $\mathbb Q(\zeta_{2nNp})^+$；剩余接口是[同一对象的真实全共轭乘积](../../research/routes/volume-transforms-20261013/REPORT_ZH.md#filtered-norm-target)，当前逐因子高度证书仍大于 1。没有把新的整数判据视为主猜想完成。

同报告的 $x=\operatorname{sech}u$ 换元给共同正 Stieltjes 权，矩满足 $k m_k=(k-1)m_{k-2}-1/(k-1)$、$m_0=2G,m_1=\log2$。算子 $\mathcal T[P]=x(1-x^2)P'+(1-2x^2)P$ 的权积分精确为 $\int P\in K$，提供两个固定常数通道的消去接口。正矩条目本身不属于已知代数数域；当 $\sum q_a(N-2a)=0$ 时，这种加法修正不能把原核变成非负非零函数。尚未接通同一辅助数的整数矛盾。

### 完整谱、整数方向与复体积

[完整矩阵](../../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md#full-spectrum) $R_N=(D(\zeta_N^{ab}))_{a,b\in I_N}$ 的奇特征谱，对导子 $f$ 的 $\chi^*$ 为

$$
E_N(\chi)=\frac{f}{iN}\tau(\chi^*)L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p)),
\qquad \{\sigma_j(R_N)\}_{j=1}^r=\{|E_N(\chi)|/2:\chi(-1)=-1\}.
$$

$\|R_Nq\|_2\ge\pi^2\sqrt3\,\|q\|_2/(10N)$ 只控制全向量。整数舍入给每种符号模式；$r\ge2$ 时从两侧任意靠近第一坐标超平面的无限整数方向，其第一坐标始终非零。这排除统一角间隙与覆盖全部有理像的真闭锥，不构成主猜想反例。

[圆分 Bloch 类](../../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md#complex-volume)本来属于共轭负空间，$\rho(\beta)=iD(\beta)\pmod{\pi^2\mathbb Q}$；Chern–Simons 实部模有理格为零未新增有理约束，也不表示每种 flattening 实数严格零。[群代数限制](../../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md#galois-filter)针对对**全部实方向**保留第一行零核的 $T\in\mathbb Q[G_N]$：其 odd 作用只能为有理标量；不排除依赖有理系数的其他算术机制。原有理核 Galois 稳定在此与目标等价；He–Lee 单特征提取保留 Conjecture1.3／弱分裂假设。

严格区间与非区间诊断分别记在[本机审读与复算](../../history/docs/general-three-intake-2026-10-07.md)。单坐标机制的审读要求见[推进接口](../research-main-direction-action.md#volume-regulator-interface)。

<a id="source-filter"></a>

## 全源正凸滤波：解析优势已完成，真实分母率开放

[完整阅读与证据边界](../../research/routes/source-filter-20261018/READING_GUIDE_ZH.md)保持一般N的原周期，在原数域中给全源指数逼近、所有嵌入收敛和最终非零。关系下 $0<|\beta_n(q)|\le e^{-\gamma(\varepsilon)n+o(n)}$，其余嵌入有界。真正缺项是同一无限子列上 $\limsup n^{-1}\log N\mathfrak d(\beta_n(q))<\gamma(\varepsilon)$。显示证书费用障碍和一个局部第二层反例不等于真实分母渐近下界。

<a id="additive-height"></a>

## 加法滤波与移动高度：新的整数对象与全共轭责任

[完整阅读与证据边界](../../research/routes/additive-height-20261018/READING_GUIDE_ZH.md)将巨大求积权的高度费用从 $R_n$ 降为 $\log R_n$，有非零代数整数与指定小量；双尺度非圆分单位节点保留原半圆周期极限。前者仍须获胜的全共轭范数预算，后者仍须未归一化的非零小量；权 $-3$ 几何修复也不替代指定特殊化单射。

<a id="stieltjes-padic"></a>

## Stieltjes 正性与完整局部调节子：两条未闭合桥梁

[完整阅读与证据边界](../../research/routes/stieltjes-padic-20261018/READING_GUIDE_ZH.md)给分布修正的完备正性证书与列明圆分塔上的完整局部有理单射；三次幂族有三阶检测，N37首层秩亏不阻止有理单射。正性半判定未证明全部primitive输入终止；局部单射未证明单个复周期零关系强制标准截面三阶整性。两个缺口均保留，不把局部无关性改称实周期无关性。

<a id="retained"></a>

## 仍可复用的其他路线

| 方法 | 可复用内容 | 当前边界 |
|---|---|---|
| 原高次 primitive | 目标模块、signed 实率、指定二幂范围的实际 tensor／Ext 忠实性、局部两层算法 | 同族固定阶保周期滤波限制保留；完整有限处理想与全范数尚未获胜 |
| 量子周期／模双 | 真实非零积分、算术评价、有限 theta 连接及 Kummer 次数 | 次数仍增长，原变量整数格与固定次幂下降未完成 |
| Hodge／regulator／几何 | [径向体积、补偿与完整谱](#volume-regulator)，既有跨实现必要约束保持 | 全调节子及复体积实部不证明指定坐标有理单射 |
| 原 Hankel／Mellin／投影 | 完整构造、非零性、归一化及局部成本算法 | 各自完整净量仍开放，见[方法总览](../methods-overview.md) |

原 primitive、几何高极点、Catalan residual 的详尽适用范围见[历史接口记录 §§1–5](../../history/docs/structural-period-proof-map-2026-10-01.md)；跨实现推导见[结构路线](structural-period-bridge.md)。数值实例仅作诊断，不组织一般目标。

## 证据入口与维护

[主题目录](../../research/structural-period/README.md)列出全部正文、审读和代码；[R35 来源](../../research/structural-period/R35_SOURCE_PROVENANCE.json)保存完整状态脚本的复算记录，[R36 来源](../../research/structural-period/R36_SOURCE_PROVENANCE.json)保存该阶段十对稿件及 QA 指纹；后续来源在对应包内。使用某结论时，应连同对应审读范围核对。本次整理复用这些来源，没有新增独立数学审定。

具体贡献交付到[推进接口](../research-main-direction-action.md)。新结果进入相应方法段；按轮次描述的过程只进入历史，未闭合内容不改写为已证。

## 旧节链接的历史定位

以下锚点保留旧引用，正文已归入历史页；其中的开放状态均以本页和推进接口为准。

<a id="1-原-primitive同一-p_nwns_n-与-triangle-raw-a_nq"></a>

- [历史：1. 原 primitive：同一 P_n、W^nS_n 与 triangle raw a_n(q)](../../history/docs/structural-period-proof-map-2026-10-01.md#1-原-primitive同一-p_nwns_n-与-triangle-raw-a_nq)

<a id="2-原-primitive-的解析过滤固定阶-kn-shift"></a>

- [历史：2. 原 primitive 的解析过滤：固定阶 K(n) shift](../../history/docs/structural-period-proof-map-2026-10-01.md#2-原-primitive-的解析过滤固定阶-kn-shift)

<a id="3-holonomiceisenstein下降原单一η关系"></a>

- [历史：3. Holonomic／Eisenstein下降：原单一η关系](../../history/docs/structural-period-proof-map-2026-10-01.md#3-holonomiceisenstein下降原单一η关系)

<a id="4-其它对象与保留的证书边界"></a>

- [历史：4. 其它对象与保留的证书边界](../../history/docs/structural-period-proof-map-2026-10-01.md#4-其它对象与保留的证书边界)

<a id="5-新-degree-2-bisector全m同一period的小量"></a>

- [历史：5. 新 degree-2 bisector：全M同一period的小量](../../history/docs/structural-period-proof-map-2026-10-01.md#5-新-degree-2-bisector全m同一period的小量)

<a id="6-r27同period-cofactor新增cusp与实际下一层"></a>

- [历史：6. R27：同period cofactor、新增cusp与实际下一层](../../history/docs/structural-period-proof-map-2026-10-01.md#6-r27同period-cofactor新增cusp与实际下一层)

<a id="7-r28实际算术接口与完整三段词分类"></a>

- [历史：7. R28：实际算术接口与完整三段词分类](../../history/docs/structural-period-proof-map-2026-10-01.md#7-r28实际算术接口与完整三段词分类)

<a id="8-r29整滤波有限行与新辅助族"></a>

- [历史：8. R29：整滤波、有限行与新辅助族](../../history/docs/structural-period-proof-map-2026-10-01.md#8-r29整滤波有限行与新辅助族)

<a id="9-r30精确局部分母与新矩阵边界"></a>

- [历史：9. R30：精确局部分母与新矩阵边界](../../history/docs/structural-period-proof-map-2026-10-01.md#9-r30精确局部分母与新矩阵边界)

<a id="10-r31新辅助族与完整预算边界"></a>

- [历史：10. R31：新辅助族与完整预算边界](../../history/docs/structural-period-proof-map-2026-10-01.md#10-r31新辅助族与完整预算边界)

<a id="11-r32abel完整格exchange残差与4d素数分层"></a>

- [历史：11. R32：Abel完整格、exchange残差与4D素数分层](../../history/docs/structural-period-proof-map-2026-10-01.md#11-r32abel完整格exchange残差与4d素数分层)

<a id="12-r33真实渐近受限排除与cofactor理想"></a>

- [历史：12. R33：真实渐近、受限排除与cofactor理想](../../history/docs/structural-period-proof-map-2026-10-01.md#12-r33真实渐近受限排除与cofactor理想)

<a id="13-r34实际递推neutral通道与新period空间"></a>

- [历史：13. R34：实际递推、neutral通道与新period空间](../../history/docs/structural-period-proof-map-2026-10-01.md#13-r34实际递推neutral通道与新period空间)

<a id="14-r35完整五状态单period行与双变量算术接口"></a>

- [历史：14. R35：完整五状态、单period行与双变量算术接口](../../history/docs/structural-period-proof-map-2026-10-01.md#14-r35完整五状态单period行与双变量算术接口)

<a id="15-r36实际frobenius层字段门槛与条件carry递归"></a>

- [历史：15. R36：实际Frobenius层、字段门槛与条件carry递归](../../history/docs/structural-period-proof-map-2026-10-01.md#15-r36实际frobenius层字段门槛与条件carry递归)
