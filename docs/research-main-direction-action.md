# 主猜想的数学推进接口

一般分母的[单嵌入证明稿](#volume-regulator-interface)待审。算术主线仍需给原 Rodrigues 完整和补上[命题 B 的子列估计](../proof/BLOCKER.md)。十二分角另有一个具体的[几何补面命题](#borromean-capping)。其他候选方法的已证输入可从[证明地图](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)按对象查找，十月各批的验收范围见[历史记录](../history/README.md)。

## 共同输入与验收规则

一般分母的算术路线固定任意偶分母 $M=2h$、对应数域 $K$ 和不随逼近阶数变化的 $0\ne q\in\mathbb Z^{I_M}$，记 $Q=\|q\|_1$。仅在指定实嵌入中反设 $\xi_q=0$。一般完成结论须覆盖全部固定对象；范围较窄的新引理须写清导子、参数及模块条件，并另给补齐一般情形的论证。常数与无限子列可以依赖 $M,q$。Euler 的具体输入依其原 level 和归一化定义，不由本页的偶分母约化自动取得其额外假设。

走整数范数路线时，必须同时固定一个全局有限代数数、系数域、选择规则、非零性、所有嵌入界和真实完整分母理想。原构造的误差与新构造的分母不得交叉使用。无条件公共范数成本、关系带来的差额及归一化新成本均应明确计入。

<a id="gaussian-lattice"></a>

## 十二分角的格点行列式

固定互素整数 $a>0>b$，在 $aT_1+bT_5=0$ 的假设下，[原行列式](../research/routes/gaussian-lattice-20261212/hankel.md)的单素数限制已可用[平滑截断和模二非零性](../research/routes/gaussian-lattice-20261212/smooth.md)避开。但常数项为 $1$、系数公分母对数为 $o(X)$ 的单一多项式截断仍需 $(1+o(1))X$ 的对数分母。

[截断外相减与同时闭路](../research/routes/gaussian-lattice-20261212/cycles.md)按下标改变倍数，逐项消去 $n^2$。下一步优先检查式 (43) 的高次同余。保留式 (38) 的实处误差时，若要以标量反证，须让最简分母对数小于 $z-\tfrac{15}4\log d-O_{a,b}(1)$ 并保证非零。只消去最高一次模 $d$ 余数还不够，需同时控制 $d$ 的高次幂和归一化分母 $CZ$。矩阵方向已能同时满足模 $p$ 奇异，但式 (46) 的商块行列式赋值恰为 $1$。新闭路须改变商块的高次赋值，并重新核验同一行列式的实处和全分母。

<a id="actual-row-content"></a>

## 原 Rodrigues：选带约消与稀疏获胜子列

[完整阅读与证据边界](../research/routes/rodrigues-basis-20261018/READING_GUIDE_ZH.md)：每阶基与最小域稳定已补齐。仍交付原完整和同一子列的全有限处分母净量，不以新扫描代替子列证明。

**输入。** 固定 MAIN 的原完整 $b_m(q)$、原域、原方向与原误差证书。每阶分母算法、指定素数幂局部等式、前三个素数带的范围明确平均界继续有效。[实际初值与高度](../research/structural-period/actual-seed-height-20261003/README.md)、[共同整数耦合](../research/structural-period/diagonal-prime-coupling-20261003/README.md)及[Newton 非零性](../research/structural-period/seed-newton-nonvanishing-20261003/README.md)已补齐固定原初值的主连接与最终非零输入，不再要求重证这一项。

**需要输出。** 对原共同整数在指定移动素数带内证明选择性 radical／算术导数 gcd 估计，明确它如何改善原完整分子的真实模平方约消；再联合其余素数层、[归一化分子](../research/structural-period/normalizer-cancellation-20261003/README.md)、小素数及全部嵌入，在每个可能关系方向的同一子列取得下文原 Rodrigues 净量。整个整数的高度上界收费过宽，不能直接当作足够小的带内费用。

**子列限制。** [首活跃带定理](../research/structural-period/third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md)对固定偶数 $M\ge10$ 给出 $O_{M,q}(X^{3/4})$ 的计数。[跨阶计数新稿](../research/routes/rodrigues-spacing-20261212/README.md)对固定偶数 $M\ge4$ 把所有非零整数方向的候选阶并集限制为 $O_M(\log(2X))$。对可能关系方向，任一满足原预算条件的无界子列最终须有 $m_{j+2}>(1+\delta_M)m_j$。新稿尚待外部审读。式 (10) 只能约束三阶共有的例外素数，下一步要对一个孤立阶的实际尾和做逐阶估计。若得到的是排除所有大阶的下界，它只说明原证书不能通过该方式收尾，不能推出周期关系成立。

[同对归一化不变量](../research/structural-period/normalization-invariant-20261003/README.md)只限制搬运原嵌入界的同一系数对。准确计入共同理想后，同乘标量不改善预算。非比例新行、新族或更强余项必须重新证明完整证书。

**N=12 的必要质量门槛。** [原完整尾和的平方约消结果](../research/routes/rodrigues-arithmetic.md#n12-square-cancellation)将可能关系方向的首活跃权固定为1。沿无界获胜子列，在 $T_m/2<p\le T_m$、$T_m=24m+2$ 中定义总质量 $S_m$、$p\mid F_{m,p}$ 的质量 $S_{1,m}$、$p^2\mid F_{m,p}$ 的质量 $S_{2,m}$，均按 $\log p$ 加权，必须满足

$$
\liminf S_{1,m}/S_m\ge1-\log2/4,\qquad
\liminf S_{2,m}/S_m\ge1-\log2/2.
$$

新贡献若要排除原证书的全部无界子列，须对所有充分大阶或所有候选子列严格阻断这些必要条件；若构造获胜子列，则满足它们仍须核算其余全部有限处。旧六阶无平方约消仅是有限核对。

新有理增广 Padé、[跨阶转移](../research/structural-period/affine-transfer/AFFINE_N_TRANSFER_AND_RECESSIVE_TEST_ZH.md)和[RH 接口](../research/structural-period/rh-interface/STAR_RH_NORMALITY_INDEPENDENT_REVIEW_ZH.md)继续是不同构造；实际衰减子空间、连接泛函及各自范数门槛尚未闭合。

<a id="transport-interface"></a>

## 全局 source transport：原配对、整数 word 与 CDT 全费用

[完整阅读与证据边界](../research/routes/source-holonomy-20261018/READING_GUIDE_ZH.md)：新完整稿的21行／两列LCM给明确终点 $S_K>2B_M$ 与 $21(S_K-2B_M)>E_K$，$B_M=\max(2M,13)$；每嵌入仍漏一点的映射类已被限制。须补canonical最终认证附件，并交付合法全局好纤维与同一映射的全嵌入导数／能量界。新稿的数值完成只按来源报告，不从旧partial推得。

**当前证据边界。** 固定原 $a_q$ 的微分分离、全反射像最小共同消去子 $L_{16}$ 与 $L_{16}\varphi_B$ 判定继续开放。指定半整数 source 的 $d=8\to2$ 交织只提供规范匹配的另一实现；现存92维运输是未完成试跑。探针稿47项所指v2未附，现存43项JSON不自动审定新脚本／新稿。完整规范及版本见[整理记录](../history/docs/local-research-organization-2026-10-18.md#evidence-boundary)；本次不补跑这些计算。

**输入。** 使用[实际完整 source 系统](../research/structural-period/global-transport-20261002/README.md)的原 $q$、允许参数 $d$、全部齐次与 source 坐标及匹配路径。value／derivative source、逆 Euler 状态与三个 saddle 处 ordinary 已证；一个齐次配对非零也已认证。两项输入不等于实际 source 配对 $c_i(q)$ 非零。

**需要输出。** 使用已求出的原 source 返回及[完整 B 有限部公式](../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#full-pairing)，从原规范初值评价或严格控制全部原方向的 $c_i(q)$；给出同一全局整数 word 下所有 saddle 系数与周期行，证明所需同时消去只使用原指定关系。然后核每个嵌入的同一可用叶、原 normalization 的全部系数域和分母 profile，逐项满足所引用 pullback／CDT 定理及负预算。原允许 $d$ 保持固定，解析匹配不允许免费以参考数值参数代替其算术费用。

**保留边界。** [source orbit](../research/structural-period/source-orbit-20261003/README.md)不计算 $c_B$；局部 injectivity 不保证实际 saddle 配对；[全字词与有限探针盲区](../research/structural-period/target-observability-20261003/README.md)有不同量词。若越过某项限制，应说明改变了哪项观测或使用了什么原规范算术信息，不能假设新增周期关系。完整 corrected coupling 已在[稳定性判据范围](#coupled-stability-interface)内接回原 $d=2$ 局部系数；其余范围仍需原输入的完整修正。

**可复用的新输入。** [三维 B 行](../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md#b-row)、[完整返回及规范 Euler 提升](../research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md)、[无损共振滤波](../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#resonance-filter)及完整有限部公式已完成明确对象的推导。应用滤波时保留 $(1/3,1/2)$ 常数、原初值与恢复 scalar；使用三维行前须证明返回向量属于该 Taylor 扇区。$x=1$ 反项、B端核、value／derivative 与 inverse-Euler 半部都不能省略。

**需要认证的评价。** [现有数值](../research/routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md#scope)只包括 raw 单源及 $1/3,2/3$ 反射对；N12 中须乘原权 $c_q(4)=\sqrt3(q_1-q_5)$ 才恢复 $r=4,8$ 对的贡献，其余源对未算。可先在同一路径上给该已算对的严格尾项及舍入包络，再扩展完整原输入。新的非零定理须控制所有可能原关系方向，不能由一个源对的小数外推。若转用 $d=8$ 规范配对，须通过实际交织返回原 $d$，其 Taylor 阵列与 CDT 全费用仍按原对象核算。

<a id="coupled-stability-interface"></a>

### 完整分布耦合：当前局部单射范围与可扩展部分

**已完成范围。** [稳定性原稿](../research/routes/coupled-stability-20261004/THEOREM_ZH.md)证明：不同奇素数 $p,r\ge5$、$(p-8)(r-8)>56$ 时，所有 $M=2^e p^a r^b$、$e,a,b\ge1$ 的原 $T_M(q)$ 在有理方向上单射，原 $d=2$ 的 $B_2(0)$ 非零。它使用全部 $p^i r^j$ 耦合，没有截断无穷 Neumann 级数。

**新增已完成范围。** [坏节点事件分离 §2](../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md#route2-coupling)保留同一 $T_M$、原反射条件和全部无穷反馈。定义 $\chi_4(u)=(-1)^{(u-1)/2}$、$L_p=\mathrm{ord}_r(\chi_4(p)p)$、$L_r=\mathrm{ord}_p(\chi_4(r)r)$，有

$$
\beta_{p,r}=2\frac{p+r-1}{(p-1)(r-1)}+
5\left(\frac1{p(1-p^{-L_p})}+\frac1{r(1-r^{-L_r})}\right).
$$

$\beta<1$ 即给同一全指数单射性，且 $\beta\le7\delta$ 保留旧范围。$(11,23),(13,17),(13,19)$ 的有理上界依次为 $859/880,62/63,709/756<1$，三组家族不再列为待证。

**2026-10-13 的相位回代扩展。** [本地推导与精确核验](../research/routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)同时控制好节点梯度 $G$ 与全部梯度 $C$，在坏节点两条可用单位行中选择较小的完整事件质量 $E$。令 $A=1/[p(1-p^{-L_p})]+1/[r(1-r^{-L_r})]$、$b_*=(3+4\delta-3E)/(1-3E)$，则 $3E<1$、$\kappa=[4\delta+3(b_*-1)A]/2<1$ 给同一完整算子的量化稳定性。$(11,17)$、$(11,19)$ 的精确有理 $\kappa$ 分别约为0.9383022221、0.8916005005，故新增这两对的全部 $e,a,b\ge1$ 家族；后者可选择 $E=0$。这是局部系数结论，尚无外部独立数学审稿。

**可交付扩展。** 在 $p<r,p\ge11$ 中仍未覆盖 $(11,13)$，其新 $\kappa\approx1.0798554322>1$；含3、5、7、更多奇素因子以及奇导子另需论证。下一步可使用原 primitive 支撑或更细的节点回代结构。常数7的原最优性保持；任何充分判据未通过都不表示实际算子存在核。

**接回全局的责任。** $T_M(q)$ 是局部系数，原周期关系不是 $T_M(q)=0$ 的假设；还需原规范 source 的实际 saddle 配对、合法整数 word 和全 CDT 费用。无条件局部非零不允许把未知周期关系作 Galois 共轭。

[全模数辅助矩形核分类](../research/routes/exact-continuation-20261004/README.md)的自由度与[实际非自伴余切矩阵](../research/routes/exact-continuation-20261004/README.md)分别限定不同对象。拟扩展论证须保留原 primitive 支撑、完整 $R_N$ 及反射条件，不能用自由辅助核冒充原关系。

<a id="source-retraction-interface"></a>

### 统一 source 投影：原周期行、算术 Taylor 与单一换叶词

**已关闭的特定接法（2026-10-15）。** [完整返回差分重构](../research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)证明，对 $f=\operatorname{restore}(Ev_a)$ 和任意 $R\in\mathbb C(z)[\partial_z]$，原点单值性 $B_0(Rf)=Rf$ 强迫 $Rf=0$。后续不再以对这个完整返回施加有理微分算子取得非零 Taylor 芽为目标。

**原 Taylor 芽上的正向对象（2026-10-18）。** 同稿 §§6.1–6.3 已证明，固定 $P\in K[z,\theta]$ 作用于原 $a_q,b$ 时不增加前缀分母指数率；目标是 $P\operatorname{restore}(Ev_a(q))=0$ 且 $P\varphi_B\ne0$。全反射像有明确的代数 Frobenius 初值，其最低阶首一共同消去子 $L_{16}\in K(z)[\partial_z]$ 给出统一方案的待算量 $L_{16}\varphi_B\ne0$。已有188维 `M3-d2` 输入的固定次数候选消去子可用显式有限前缀认证，候选算子仍未求得。尚未计算该最小算子或完成判定；还须证明 $Pa_q\ne0$、全局可用叶及 CDT 完整预算。其他投影分量继续承担各自的算术下降责任。

**绕行探针的现行有限接口。** [145阶递推](../research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)已给完整谱、支撑增长和次数至多5的顶边多项式。真正待求的是同一路径上实际初始连接系数及顶边非零，随后还要覆盖原有理方向、保留全部 alias，并给同时整数消去词及完整费用。该递推不自行排除原周期关系。

**固定输入。** 使用[完整证明](../research/structural-period/source-retraction-20261004/PROOF_ZH.md)的实际 $B,T,\Omega_M,F_M,D_M$、规范源逆像 $\mathcal W$、$\Pi_0,\Pi_s$ 和原 $v_a(q),v_b$。一般原固定 $d$ 的 Euler 右因子及完整核继续保留。不要把基点群代数投影当作整个微分模的水平分裂。

已有 $h_q=\Pi_0v_a(q)$、$s_q=\Pi_sv_a(q)$、$\Pi_0v_b=v_b$、$\Pi_sv_b=0$；原周期行严格为

$$
\Xi(q)=-\frac{\ell_B(h_q)+\ell_B(s_q)}{\ell_B(v_b)}.
$$

**需要输出。** 控制原规范分量在同一实际路径上的周期行及 saddle 配对；若使用原关系，须只使用两项之和为零，不能单独将其一设零。还需建立实际采用的分量在原点全纯、其 Taylor 系数所在数域及真实分母 profile，必要扩域支付全部嵌入和新增有限处。

最终给合法的同一整数 continuation word、全部函数的共同可用叶、全嵌入余项、实际换叶后完整分母及能量，满足所引用 CDT／整数范数判据。$D_M$ 只清群词前的有理系数；$\|\Pi_s\|_{\ell^1}<2^{-19}$ 不控制实际 monodromy 矩阵、解析小量或正预算。[本轮实际投影检查](../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#source-gate)证明某个实际展开 word 满足 $\|\rho(g)\|\ge4718587/5$，未给 CDT 能量下界。先核对 $(B-I)\Pi_0v=[B,\Pi_0]v$、负幂及 Taylor 算术；实际高三矩交换子尚未计算。比较系统的投影为 $\log4-\log z$，只否定一般投影自动保全纯的接法，不是实际 source 反例。

[实际返回的参数原点系数](../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md#scalar-return)已给出 $[\xi^4]H_2$ 中非零 $-5\log^3z/(48z)$。这是实际家族的延拓点结果，补充了上述比较系统的边界；它不证明每个 primitive 样本或 $\Pi_0v_a(q)$ 都有同样障碍。对这个固定系数可减主部或施加 $(\theta+1)^4$ 修复；对原 $\xi=2/3$ 可作无损滤波。后续仍需逐个说明原关系方向的全部分量、齐次周期与 Euler 核如何保留，不能用这两项已知修复替代一般算术 Taylor 定理。

## 保留的 dense、Euler 与 Brown 接口

以下三条分别针对新辅助构造。原 Rodrigues 的命题不变；不同构造的余项与算术成本不可交叉配对。可用输入和审读范围在[当前证明地图](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)，本节只维护需要交付的命题。

<a id="dense-interface"></a>

### Dense：同一原方向的周期分离与实际成本

**输入。** [完整五状态](../research/structural-period/BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md)、[基本解矩阵](../research/structural-period/BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_ZH.md)和[原方向 Frobenius 层](../research/structural-period/BISECTOR_DENSE_FROBENIUS_REMAINDER_ZH.md)。逐个本原角的完整状态满足 $E_{N,s}=W_{N,s}\Xi+D_{N,s}$，这里的 $\Xi$ 及投影依原稿定义。

**需要输出。** 固定原有理方向，给出全局代数行的选择规则，使实际周期系数为一；合成后的代数辅助数记为 $b_N(q)$。在同一子列证明其关系假设下非零，并对每个嵌入给可核对的上界 $B_{\sigma,N}$，其中指定嵌入的界趋零。最终验收为

$$
N\mathfrak d_K(b_N(q))\prod_{\sigma:K\hookrightarrow\mathbb R}B_{\sigma,N}\longrightarrow0.
$$

**必须计入。** 分离行的全域高度、所有移动系数极点、小素数／分歧处和完整 harmonic、polynomial tails。若改变数域，应改为新域的全部嵌入与理想，不能继续使用上式的旧成本。

**已知边界。** 对固定基阶 $n$ 的窗口 $N/(n+1/5)<p\le N/n$，在原稿全部条件及固定坏素数排除后，局部整且保周期的行保留原方向的赋值 $-2$。利用非整行相消时，须把其新极点和所有嵌入重新算入。基本解矩阵的逆、二阶 minors 的单位理想及全素数粗界均未完成上述输出。

角平分线 Hankel／Beta／径向 Rodrigues 仍是其他可选对象，使用时须重新固定完整和及本族界；[高重数候选](../research/structural-period/BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_ZH.md)还需补全轮廓、主导鞍点及 signed 非相消，才能作为实际解析输入。

<a id="euler-interface"></a>

### Euler：实际闭路、完整周期行与全地方账本

**输入。** 原单一关系 $\eta_c=0$、原函数及实际归一化系数域；相应范围的[奇 level 完整原点判据](../research/structural-period/EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)、[偶二幂完整判据](../research/structural-period/EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)和[gauge 后的剩余周期行](../research/structural-period/EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_ZH.md)。既有排除定理仅用于其输入与词型范围。

**需要输出。** 明确实际 word、Euler 参数和 neutral 修正；计算全部有理残差行及最后 transported 周期行，证明只由原单一关系即可通过完整原点条件。形式使用该关系时须核常数为零、周期系数属于原关系的允许张成；若采用其他实际数值相消，必须另证，不能假设新的关系。

继而给出真正独立的行、每行完整分母 profile、实际可用曲面与能量估计，并逐项满足所引用 holonomy／CDT 定理的假设和负预算。仅找到新 cusp 或容量增加不能验收。

**字段门槛。** 对有理参数使用[真实字段修复条件](../research/structural-period/EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_ZH.md)。$K$ 必须包含原 normalization 的实际数组，不能以去掉代数 scalar 后的较小 Taylor 域替代。非实交域或扩域仅是可能逃离现有限制的必要门槛；仍须支付新增次数、所有嵌入、坏素数及解析域费用。

<a id="brown-interface"></a>

### Brown：同一双线性矩阵的共同模预算

**输入。** [双变量双线性矩阵](../research/structural-period/BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_ZH.md)中的固定原方向、$F=\Phi_M$、$MK_0<D$、$k=2K_0+1$、原整数补空间和全部矩阵块；[共同模](../research/structural-period/BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md)精确固定

$$
Z=VC^{-1},\qquad S=A_E-ZU_q,\qquad
\Lambda_0=\mathcal O_K^k+Z\mathcal O_K^{D^2},\qquad
\Lambda=\Lambda_0+S\mathcal O_K^k.
$$

**需要输出。** 给出固定阶 $D$ 下该实际共同模在所有素理想的成本及对应全局归一化，推导同一个非零代数行列式 $b_D(q)$ 的真实分母界。再与该矩阵自己的全嵌入估计合账，证明

$$
N\mathfrak d_K(b_D(q))\,|N_{K/\mathbb Q}b_D(q)|<1
$$

在每个假定关系方向的某个已保证非零的阶成立，或沿同一子列趋零。使用显示分母证书时须注明只是上界；若采用比值，还要支付共同理想和归一化新素数。

**解析输入。** 此双线性族的实际余项满足其原稿中的 $\|S_G\|=O(1/D)$ 及合法参数范围的 determinant 界。另一 M-step 族的二次 Schur 常数不自动属于这个矩阵。使用另一族应同时重建其真实分母和范数对象。

**局部输入。** 对角 $D=p$ 的 resolvent 非零只排除固定有限的主项坏素数。近素数 $D=p+e$ 的递归还要求两个实际 moving minors 为单位；须在同一 $D$ 下控制这些条件失败的素数及其余层。look-ahead 改变 $e$，不能直接用于原阶全素数总和；一元 minor 结论也不能移植到二维。整数坐标、Hilbert 逆整性、实正性及无权 Smith 都不能替代实际 $\Lambda$ 的计算。

## 原 Rodrigues 完整和

**输入。** [MAIN](../proof/MAIN.md) 固定的 $b_m(q)$、显式有理 $\Delta_{M,m}$、全部嵌入界和关系假设下最终非零性。

**需要输出。** 对每个固定可能关系方向，在同一严格递增子列上证明

$$
N\mathfrak d(b_m(q))\,Q^r\Delta_{M,m}
(M/2+\Delta_{M,m})^{r-1}\longrightarrow0.
$$

这就是 [BLOCKER 的命题 B](../proof/BLOCKER.md)。新增 `rodrigues_local(C,q,m,p)` 已用完整分子与多层 Smith 精确恢复 $v_pN\mathfrak d(b_m)$，包括归一化重叠。全局支持为所有 $p\le4hm+r$ 及所有 $p\mid A_m$。具体输入和局部公式见 [Rodrigues 算术](../research/routes/rodrigues-arithmetic.md)。缺的是这些精确局部成本随阶数增长的统一总量估计；此有限算法尚未成为有界状态自动机。

### 素数幂子列的具体剩余接口

最新[局部定理](../research/routes/rodrigues-arithmetic.md)允许固定一个避开明确有限坏集的奇素数 $p>4h+r$。对 $m_s=p^s$，已有 $v_pN\mathfrak d(b_{m_s})=2rs$。设 $e_\ell(m)=v_\ell N\mathfrak d(b_m)$，真正需要的其余成本为

$$
H_{\ne p}(m_s)=\sum_{\substack{\ell\ \mathrm{prime}\\\ell\ne p}}e_\ell(m_s)\log\ell.
$$

在每个固定可能关系方向下，证明同一轨道（或其无限子列）上的完整验收量趋零。一个可核对的充分输入是存在 $\varepsilon>0$，使充分大子列阶数满足

$$
H_{\ne p}(m_s)\le(\log4096-\varepsilon)m_s.
$$

因为该 $p$ 的成本只有 $2r\log m_s$，R8 的误差上界即给净量趋零。此估计仍未证明；必须覆盖全部其他素数、归一化支持和同一固定方向，不能把不同素数各自的轨道合并计账。

`stable_jet(C,q,k,p,alpha)` 对 $p>4hk+r$ 返回所有 $s\ge\alpha$ 共用的扭转完整分子剩余类；`leading_coefficient(C,q,k)` 返回截断不含 $+r$ 的 $C_k^{(0)}$；`first_tail_lift(k,p,J)` 返回实际尾和模 $p^2$ 的完整修正。实现见 [lift.py](../experiments/results/2026-09-30-prime-power-lift/prime_power_lift/lift.py)。增长精度信息已建立，全部其余有限处预算尚未建立。

### 闭合验收与不成立的一般桥接

[闭合核查](../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)的代数反例说明：全嵌入指数逼近、每阶非零、Galois 矩阵可逆和全部固定精度联合自动性不能直接验收。新贡献须证明实际权重在变动素数和变动精度下的定量成本。

若不用趋零子列，也可对每个固定假定关系证明存在某阶满足 $b_m(q)\ne0$ 且严格 $\mathcal N_m(q)<1$。这仍是覆盖全部固定对象的证明任务，不能由有限方向扫描替代。原 BLOCKER 的量词和净量定义保持原式。

## 全局归一化 Hankel

**输入。** [Hankel 路线](../research/routes/combined-tail-hankel.md)中固定的非零子式 $\gamma_B$、全局正有理缩放 $\alpha_B$、$\delta_B=\alpha_B\gamma_B$，以及同一子式的有理界 $\mathscr A_B,\mathscr C_B$。已有非零选择、边框列恒等式、单列分母整性和原始矩阵的完整两层 Smith 上界。

**需要输出。** 在每个固定可能关系方向的同一无限子列上证明

$$
\widetilde W_B-G_B\longrightarrow-\infty,
$$

$$
\widetilde W_B=
\log N\mathfrak d(\delta_B)+r\log\alpha_B+r\log\mathscr C_B,\qquad
G_B=\log\left(1+\frac{(1-1/B)^{B-1}}{256}12^{5B}\right).
$$

或者给可对所有固定关系方向验收的一阶负值。一个便于比较的充分估计为
$\widetilde W_B\le(\log248832-\varepsilon)B$，其中 $\varepsilon>0$ 可依赖固定对象。

**须保留的成本。** $\alpha_B$ 的高度、完整分母、小素数与分歧素数。仅估计 $N\mathfrak d(\delta_B)$ 或逐素数改选不同子式不能满足这个接口。

## 显式合流矩与圆分组合矩

**输入。** [Mellin 路线](../research/routes/mellin-constructions.md)固定的本原整数多项式 $\widetilde P_n$、有限代数数 $\beta_n(q)$、误差 $E_n(q)$、全部有限处上界和最终统一非零性。

**需要输出。** 在同一子列证明真实净量

$$
N\mathfrak d(\beta_n(q))E_n(q)(MQ+E_n(q))^{r-1}\longrightarrow0.
$$

**已失败的输入组合。** 用整段 LCM 替代真实分母，再乘区间一致范数误差；其全阶正增长下限已经证明，并覆盖代数系数、系数理想约消与最优一致逼近。新贡献须提供完整求和后的额外理想约消、更强积分余项，或显式更换对象并建立全部新输入。

圆分余式条件提供另一构造入口：对所选多项式 $p$ 的 Mellin 变换 $F$，要求每个层 $k$ 上
$\Phi_M(X)\mid\sum_vF'(k+v/h)(X^v-X^{M-v})$。需要同时给可控整数高度、边界非零及完整净收益；只有条件数压缩不能验收。

## 二维 Mellin 的周期无关块归一化

**输入。** 固定正则化域 $L$、$d_L=[L:\mathbb Q]$、滤波参数规则 $m=m_n$、有限矩阵主行列式 $\Gamma_{n,m}$ 和无条件非零周期无关块行列式 $\Delta_{n,m}$。原稿提供关系下 $\Gamma\ne0$ 及全嵌入有理界 $\mathcal B_{n,m},\mathcal C_{n,m}$。完整定义见 [Mellin 路线](../research/routes/mellin-constructions.md)。

**需要输出。** 对同一个归一化代数数和同一子列证明

$$
\frac{N\mathfrak d_L(\Gamma_{n,m}/\Delta_{n,m})}{|N_{L/\mathbb Q}\Delta_{n,m}|}
\mathcal B_{n,m}\mathcal C_{n,m}^{d_L-1}\longrightarrow0.
$$

等价地，令

$$
W_{n,m}=\log\frac{N\mathfrak d_L(\Gamma/\Delta)}{|N\Delta|}
+d_L\log\mathcal C_{n,m},\qquad
G_{n,m}=\log(\mathcal C_{n,m}/\mathcal B_{n,m}),
$$

需要 $W_{n,m}-G_{n,m}\to-\infty$。共同三次衰减已包含在无条件成本中；固定 $m=O(n)$ 时显式差额仅为二次尺度。

**现有成本计算。** 对共同分式理想 $I=\Gamma\mathcal O_L+\Delta\mathcal O_L$，有精确恒等式
$N\mathfrak d_L(\Gamma/\Delta)/|N\Delta|=1/NI$。清分母后可用横拼整基乘法矩阵的 HNF 指数直接求值。它保留全部归一化成本，不能用有理范数 gcd 代替。

### 原数域 Bézout 新族的专用输入

新增 [Bézout 构造](../research/routes/mellin-constructions.md)固定 $K$ 中的 $R/D,Z,\lambda$，其中 $Z\equiv\lambda\pmod D$ 且 $ZG_q$ 在所有实嵌入为正。滤波后仍只保留原周期 $\lambda36^m\xi_q$。新矩阵、$\Gamma,\Delta$ 和 $\mathcal B,\mathcal C$ 全部使用该族自己的定义，直接验收

$$
\frac{\mathcal B\mathcal C^{r-1}}{N(\Gamma\mathcal O_K+\Delta\mathcal O_K)}\longrightarrow0.
$$

同一局部清分母规模 $p^\ell$ 下，内部 $n^2$ 阶块的有理整基 Smith 赋值最小 $r\max(0,n^2-2n-1)$ 项之和 $L_p$ 已给成本上界 $v_p(1/NI)\le r\ell(n+1)^2-L_p$。首极点层有一维 Hankel 分解，较高层须保留完整 Schur 耦合。

**需要的新估计。** 内部较小 Smith 因子的全阶分布，联合全部小素数、分歧素数及移动素数求和；同时支付 $Z,\lambda$ 的嵌入高度。共同衰减、内部行列式总赋值或有限正保留量都不能独立验收。

<a id="mellin-schur-interface"></a>

### 固定 m=0 的原域 Mellin 商：强 Schur 率与 scalar 分母门槛

[完整阅读与证据边界](../research/routes/bezout-mellin-20261018/READING_GUIDE_ZH.md)：PR #4已经合入。优先验收下文临界 $n\log n$ 门槛及完整边界求和赋值；后续交流稿不作为已证的正匹配／低分母输入。

**同一对象。** 固定上述 Bézout 正则化的 $K,M,q,Z,\lambda,Z_*$，取 $m=0$、$b_n=\Gamma_{n,0}/\Delta_{n,0}$。设 $s=2n+1$，定义

$$
C_n=\left(\frac1{1+M(i+j)}\right)_{0\le i,j\le n},\quad H_n=C_n\otimes C_n,
\quad U_{(i,j),a}=1_{i-j=a},\quad T_n=U^tH_n^{-1}U,
$$

其中 $-n\le a\le n$，$T_n$ 是 $s$ 阶有理正定矩阵。令 $A=Z_*M^3Q/64$、$c_0=\lambda hQ$；[同对象 Schur 定理](../research/structural-period/bezout-mellin-schur-20261003/SCHUR_QUOTIENT_CERTIFICATE_ZH.md)给完全有理证书

$$
B_s=\frac{A^s}{\det T_n},\qquad
C_s=\frac{\det(AI_s+c_0T_n)}{\det T_n},\qquad
\mathcal Q_n=N\mathfrak d_K(b_n)B_sC_s^{r-1}.
$$

指定关系下 $b_n>0$ 且 $|b_n|\le B_s$；其余实嵌入满足 $|\sigma b_n|\le C_s$，不设其周期为零。[强率适用性核对](../research/structural-period/bezout-mellin-schur-20261003/PRIOR_SCHUR_RATE_COMPARISON_ZH.md)已把既有 M-step 结果接到实际 Bézout 权和参考权 $\rho=1$：

$$
C_*=4\log2+\frac{16G_{\rm Cat}}\pi\approx7.4375631867,\qquad
\log B_s=-C_*n^2+o(n^2),\qquad \log C_s=O_{M,q}(n).
$$

**需要输出。** 对每个固定可能关系方向，证明同一无界子列的真实 $\mathcal Q_{n_j}\to0$。一个足够而尚未证明的算术输入是存在 $\varepsilon>0$ 使

$$
\log N\mathfrak d_K(b_{n_j})\le(C_*-\varepsilon)n_j^2.
$$

[全阶余项精化](../research/routes/bezout-mellin-20261018/ANALYTIC_ZH.md)进一步给
$\log B_s\le-C_*n^2+(4-8/M)n\log n+O_{M,q}(n)$、
$\log C_s=s\log c_0+O_{M,q}(\log n/n)$。因而同一无限子列上的充分算术输入可放宽为

$$
\log N\mathfrak d_K(b_{n_j})
\le C_*n_j^2-(4-8/M+\varepsilon)n_j\log n_j.
$$

这允许二次系数达到 $C_*$，但需要明确的 $n\log n$ 节省；仍是未证明的输入。$M=12$ 时系数 $4-8/M=10/3$。

这条门槛只属于该 $m=0$ 商。一般 $m$、旧扩域族及 Brown 双线性共同模仍使用各自证书。

[全部有限处的边界外幂公式](../research/routes/bezout-mellin-20261018/ARITHMETIC_ZH.md)已将真实局部指数写为 $\max(0,\ell s+a-v_{\mathfrak P}\mathscr L)$；$\mathscr L$ 是所有边界子集的完整加权和，$\ell$ 是同一完整矩阵的局部清分母指数。需要的是这些实际赋值在同一子列上的全局总量；逐项非零或低位移秩不能替代该估计。

**新素数及实际耦合。** [固定 $n=1$ 原商](../research/routes/mellin-constructions.md#mellin-new-prime-coupling)已精确保留 cutoff 29 外的全部分母范数；它们没有自动约消。若通过内部 Smith 核研究收益，须在每个相关离散赋值环检查边界耦合量 $v^t\operatorname{adj}(E)u$，与内部非单位标量 $d$ 一起决定 $b=\det E-v^t\operatorname{adj}(E)u/d$ 的真实极点。该有限实例不能转为全阶下界，内部总赋值或正定性也不替代耦合检查。

**必须计入。** 精确式 $N\mathfrak d_K(\Gamma/\Delta)=|N\Delta|/N(\Gamma,\Delta)$ 中，$\Delta$ 分子的全部新素数，包括显示 cutoff 外素数；共同分式理想须逐素理想处理，不能用有理范数 gcd 代替。[上半带](../research/structural-period/mellin-upper-half-recursion-20261003/README.md)的真实式为

$$
v_{\mathfrak P}(b_n)=-2L+v_{\mathfrak P}\det E_A-v_{\mathfrak P}\det E_D.
$$

两整余块模素数返回同构造较小阶；只有较小实际 $\Gamma$ 为单位才保证分母指数至少 $2L$，其余素数、异常余块、高层和零类都保留。[实际平方压缩满秩](../research/structural-period/mellin-compression-boundary-20261003/README.md)不提供费用上界，也不排除低位移秩或真实约消。新贡献直接估计上述完整 scalar 分母，不移植另一 cofactor module 的费用。

<a id="mellin-prime-mass-interface"></a>

### 原商的 prime-mass 必要二择

仍取同一 $m=0$ Bézout–Mellin 商。为核算设原 $n^2$ 阶内部为 $D_n$，参考 $H_n=C_n\otimes C_n$，这里 $(C_n)_{ij}=1/[1+M(i+j)]$、$0\le i,j<n$；归一化内部 $Q_n=H_n^{-1}D_n$ 的局部 Smith 指数 $e_{\mathfrak p,i}$ 可以为负。选原显示分母 cutoff $T_n=2Mn+O_{M,q}(1)$，定义

$$
P_{\le T}(n)=\sum_{p\le T_n}\sum_{\mathfrak p\mid p}f_{\mathfrak p}
\sum_i\max(e_{\mathfrak p,i},0)\log p,
\qquad
G_{>T}(n)=\sum_{p>T_n}\sum_{\mathfrak p\mid p}f_{\mathfrak p}
\min(v_{\mathfrak p}\Gamma_n,v_{\mathfrak p}\Delta_n)\log p.
$$

$f_{\mathfrak p}$ 是剩余次数。按原内部权 $W(t)=\sum_aw_at^a$ 设 $W_c(z)=\sum_jw_{c+Mj}z^j$，

$$
\mathcal A_q=\{a\in(\mathbb Z/M\mathbb Z)^\times:W_{a-1}\ne0,\ a\ne1\},
\qquad \kappa_{M,q}=\frac{rM|\mathcal A_q|}{\varphi(M)}.
$$

[原对象定理](../research/routes/normalized-prime-mass-20261004/NORMALIZED_PRIME_MASS_ALTERNATIVE_ZH.md)已证：若同一无界子列 $\Gamma_{n_j}\ne0$ 且 $\log N\mathfrak d_K(\Gamma_{n_j}/\Delta_{n_j})=O(n_j^2)$，则

$$
P_{\le T}(n_j)+G_{>T}(n_j)\ge\kappa_{M,q}n_j^3+o(n_j^3).
$$

**贡献责任。** 这是达到上文二次门槛的必要输入结构，不是足够预算。新估计必须说明三次抵扣由小素数正 Smith、cutoff 外真实共同理想或二者共同提供，并实际回到完整 scalar 分母上界。不能删除 $P_{\le T}$ 而把 $G_{>T}$ 单独写成三次下界；也不把 $\det Q_n$ 换成新辅助数或将此必要二择记为原商失败。

<a id="saturated-fusion-interface"></a>

### 饱和有理内部的新商：本商约消、解析界与系数融合

[完整阅读与证据边界](../research/routes/saturated-carry-20261018/READING_GUIDE_ZH.md)：全阶负Smith与完整账本将原N12全方向规范的必要抵扣精化到约6274.166462；旧4494.122046仍是较弱必要条件。实际边界共同理想三项不能遗漏或重复计数。半周期新模型的续推数值须先补九份程序／日志，不借用不同对象的解析常数。

**固定对象。** 使用[饱和构造的完整输入](../research/routes/mellin-constructions.md#saturated-interior)，保持原域、固定非零方向、原边界周期；取本稿的 $d_n$、$U_n,V_n,a_n$ 及 $b_n^{\rm sat}=V_n/(a_n^sU_n)$。报告给出关系下严格正性、继承的原 $B_s,C_s$ 及本商完整二次分母上界；构造级组合尚无外部独立审定，有限接口已重放。

**需要输出。** 使用下式继承证书或下文适用的本商直接证书，对每个固定可能关系方向，在同一无界子列证明

$$
\frac{|N_{K/\mathbb Q}(a_n^sU_n)|}
{N(V_n\mathcal O_K+a_n^sU_n\mathcal O_K)}
B_sC_s^{r-1}\longrightarrow0.
$$

**已补齐的直接解析输入。** [同商双变量定理](../research/routes/mellin-constructions.md#saturated-bivariate-certificate)对每个固定偶 $M\ge4$、原域及合法固定方向给

$$
\mathscr C_M=2M\log(\varrho_M^2/\alpha_M),\quad
\varrho_M=\gamma_M+\sqrt{\gamma_M^2-1},\quad
\gamma_M=1+2\sin\frac\pi{2M},\quad\alpha_M=(\gamma_M+1)/2,
$$

$$
\log b_n^{\rm sat}\le-(\mathscr C_M-\varepsilon)n^2+O_{M,q,\varepsilon}(n)
\quad\text{对每个 }\varepsilon>0.
$$

其他嵌入仍为线性对数高度。新贡献若在同一无界子列给 $\log N\mathfrak d_K(b_{n_j}^{\rm sat})\le(\mathscr C_M-\eta)n_j^2$、固定 $\eta>0$，即可用 $\varepsilon<\eta$ 合账。边界处只采用 limsup／任意 $\varepsilon$，不直接使用固定边界 $O(n)$ 界。原商 prime-mass 定理不自动迁移。

$N=12$ 在合法乘积域内取 $\varrho=2$，安全率 $24\log(32/9)\approx30.444272$，临界保证率约31.025517；适用所有合法固定方向。可能关系 $q=(a,b)$ 取 $S=S_0+4QD$，$Q=|a|+|b|$，得 $d_n=12n+7$；下述固定旧模型仍取 $S=S_0+3D$，不能混用真实分母。

固定旧 $q=(1,-2)$ 模型有可立即使用的完全有理证书

$$
K=46976204800000000000000,\quad
B_n^{(1)}=29575^{2n+1}(2/5)^{24n^2+28n+14},\quad
B_n^{(2)}=K^{2n+1}2^{-(48n^2+52n+14)}(9/8)^{24n^2+24n},
$$

$$
C_n=433^{2n+1},\qquad
\mathcal Q_n^{\rm sat}=N\mathfrak d_K(b_n^{\rm sat})\min(B_n^{(1)},B_n^{(2)})C_n.
$$

[完整364维原构造精算](../research/routes/mellin-constructions.md#saturated-exact-certificate)已完成 $n=1$ 商的计算，方法为对称分块及精确 Schur 求解；两种分母公式一致，1102个整数残差全零。$\log N\mathfrak d_K(b_1)\approx14889.780630$，用较小旧证书得 $\log\mathcal Q_1^{\rm sat}\approx14878.401709>0$；cutoff45外两分块无跨块约消。新贡献仍须给同一个 $V_n,a_n^sU_n$ 的真实共同理想约消及无限子列门槛。粗上界约7140.466539未过关；固定阶大费用不是全阶下界，原 $4\times4$ 商不能配用这里的解析率。

**新增质量责任。** [同商全阶必要条件](../research/routes/mellin-constructions.md#saturated-arithmetic-mass)固定原 $\Gamma_n,\Delta_n$、$\mathscr A_d=H_d^{-1}G_d$ 及 cutoff $T_n=2d_n+w-1$。全 N12 规范达到上式临界门槛的子列必须满足

$$
P_{n_j}+G_{n_j}\ge(4494.122046037073\ldots+\eta)n_j^2+o_q(n_j^2).
$$

新贡献须控制小素数正 Smith 质量 $P_n$ 和大素数真正共同理想 $G_n$ 的可用范围，并回到同一 $H_{\mathrm{fin},n}$ 的充分上界；不能删除一项后把另一项当作单独下界，也不能把达到必要质量记为范数证书已通过。旧固定 $S_0+3D$ 对象另需约4558.387389的系数，常数不与一般规范混用。

[完整原实例](../research/routes/mellin-constructions.md#saturated-complete-ledger)在 $p>45$ 的真正共同理想为1，14个小素数正质量精确为 $\log(2^{70}5^{12}11\cdot13^7\cdot23^4)$；既有边界阶引理在该实例的大素数处没有额外削费。固定 $n=1$ 结果不证明所有阶如此，也不把显示舍入的费用差用于验收。

**公共多项式的真实缺陷。** [压缩乘法定理](../research/routes/mellin-constructions.md#saturated-compression-defect)要求保留 $M_{DS}=M_SM_D+E_d$。全 N12 方向下 $96n+8\le\operatorname{rank}E_d\le96n+40$，原固定实例精确秩136，不能将它当成秩 $\le2n+1$ 的边界修正。新的分解须处理整个余项以及 $M_S^{-1}$ 的分母；秩非零不能被写成共同理想或费用下界。更大空间及不同结构仍可研究。

**同一辅助数的线性整数表示。** [条带／行替换公式](../research/routes/mellin-constructions.md#strip-integer-row-replacement)已将原商写为

$$
b_n=(-\beta/L)^s\frac{\det B_*}{\det A_*},\qquad
\mathfrak d_K(b_n)=(L^s\det A_*)\bigl(L^s\det A_*,(-\beta)^s\det B_*\bigr)^{-1}.
$$

两矩阵前 $k-s$ 行相同，$k=2wd-w^2$；N12 为 $k=192n+48$，交换两块尺寸为 $96n+28$ 和 $96n+20$。新的算术贡献可直接在这个实际矩阵对上研究共同理想，但须保留全部小素数、$L^s$、源主元 $\beta$ 与原 $4^{-n}$ 因子，最终回到上述同子列充分门槛。cutoff 外的共同理想在避开固定首系数和源系数坏集后与原对象完全相同，坐标变化不会制造抵扣。

**CRT 分解的可用边界。** [有限矩形 CRT](../research/routes/mellin-constructions.md#strip-finite-crt)要求 $RS\equiv\lambda\pmod D$、$\lambda\ne0$，平方坐标变换仅付 $O_{K,q}(n)$ 的附加费用。N12 必须保留全部 $S$ 方程和32个角落约束；若继续对其求核或作 Schur 消元，须核对对象身份并计算这一步的全部新分母。原右端化为 $\lambda B$ 与零，不给原内部的免费算子分裂。

**核格边界的实际算术接口。** [公共行核格定理](../research/routes/mellin-constructions.md#kernel-lattice-boundary)给 $\mathcal L_n=\ker C_n$ 及边界行列式理想 $\mathfrak a_{A,n},\mathfrak a_{B,n}$，原行饱和商与 $\mathcal L_n^*$ 同构。一般数域只保证局部自由，不能直接假定全局整基。真正分母为

$$
\mathfrak d_K(b_n)=(L_0^s)\mathfrak a_{A,n}
\big((L_0^s)\mathfrak a_{A,n}+((-\beta)^s)\mathfrak a_{B,n}\big)^{-1}.
$$

公共行最大子式因子已在原完整 gcd 中，不能再次扣账。旧 $n=1$ 已有饱和整基和1×1／2×2边界矩阵，$p>45$ 部分未减少。新贡献应控制同一无界子列的真实边界共同理想及全部 $L_0^s,\beta,4^{-n}$ 费用；固定原条带坐标下的1509／843位基高度下界不提供全阶增长估计，改变环境坐标须支付实际换基及逆的费用。

**块递推末端接口。** [原内部递推](../research/routes/mellin-constructions.md#kernel-block-transfer)给 $wd$ 维末端矩阵及同一个完整 Schur 商；N12 为 $96n+56$，状态至多 $2wd$。推进主元在 $p>2d+w-1$ 且 $W_w$ 为单位处整可逆，范围外真实共同理想保持，但末端 determinant 的大素数仍须收费。新贡献可给末端矩阵对的全阶共同理想估计并回到上述充分门槛；若提供实际 K 上重建，须含全部有理条目、源与边界以及所有有限处证书。现有四个模分支只核验递推身份，不是完整分母测量。固定块阶数、粗分母上界超过门槛或固定阶大费用均不能排除无限获胜子列。

**成品融合的单独接口。** 对 $b_t=t b_R+(1-t)b_A$，各嵌入误差按 $|\sigma t|\varepsilon_{R,\sigma}+|1-\sigma t|\varepsilon_{A,\sigma}$ 计入，再与同一个非零 $b_t$ 的完整分母合账；选择系数须写明系数域及全部高度。

**六组原配比的全有理限制。** [有理融合引理 §5](../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#rational-fusion)对 $m=1,\ldots,6$、$n_C=4m,n_E=12m$，在全部 $(q_1+q_5)(q_1-q_5)\ne0$ 的整数方向与全部 $t=u/v\in\mathbb Q$ 上证明 $\Theta_t(q)\ge L_m>1$。本原系数 $(u,v-u)$ 的伴随矩阵整除给 $N\mathfrak d(z_t)\ge vD/\gcd(vD,R)\ge D/\gcd(D,R)$；方向高度由分母与误差下界抵消，未扩大扫描。两个退化方向已有正性／分布排除。继续增加这六组的有理 $q,t$ 搜索范围不能改善原证书；新输入须改变阶数、使用代数无理系数并完整收费，或给实际有符号余项相消的新证书。不覆盖全部 $m$。

在离散赋值环中，令 $y=b_A$、$\delta=b_R-b_A$。若 $v(y)<0$ 且 $v(\delta)>v(y)$，所有整 $t$ 都不能消掉这个主极点；可消处的有限 CRT 同余解仍须控制全部嵌入的系数高度。新贡献应给新的系数与阶数选择规则及完整获胜证书，不能只扩大原小网格。

### 可直接调用的有限算法

实现与完整证明来源为 [algorithms.py](../experiments/results/2026-09-30-arithmetic-integration/algorithms.py)及[原报告](../experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md)。$C$ 为提供真正整基的实圆分域对象。

| 函数 | 输入 | 精确输出及边界 |
|---|---|---|
| `bezout_regularizer(C,q)` | 固定域与非零整数方向 | 原域整系数正则化、周期同余及正性证书 |
| `make_mellin(C,q,n,m)` | 固定方向及辅助阶数 | 新矩阵、内部块和本族有理解析证书 |
| `joint_cost(C,gamma,delta)` | 同域两个非零代数数 | 共同分式理想成本 $1/NI$，覆盖所有有限处 |
| `smith_profile(A,p,precision)` | 整数矩阵、素数及精度 | 精度封顶的完整 Smith 赋值，零剩余类不是精确零 |
| `high_prime_blocks(C,cs,n,p)` | 整权重系数及合格首极点素数 | 首层 Hankel 块；不独立提升到更高层 |
| `retained_smith_lower(profile,r,t,s)` | 统一清分母后的内部正则表示 | 可保留的小因子下界，须计入清分母成本 |
| `rodrigues_local(C,q,m,p)` | 原完整和的固定方向、阶数和素数 | 真实局部分母范数指数；无限预算仍待证 |

## 整基联合投影

**输入。** [联合投影路线](../research/routes/cutoff-projection.md)的固定 Gram、独立分母 $D_m$、格点选择规则、距离 $\rho_m$ 与辅助逼近 $\widetilde b_m(q)$，令
$g_m(q)=N(D_m\mathcal O_K+D_m\widetilde b_m(q)\mathcal O_K)$。

**需要输出。** 在已有解析误差可忽略的同一子列证明
$D_m^{r-1}\rho_m/g_m(q)\to0$，并核对实际分母理想。单独的有界投影距离或充分大阶非零性尚不够。

<a id="complete-schur-interface"></a>

## 新 Schur／Jacobi：同一完整分子分母的方向专属约消

**选择一个对象。** [连续内部与向量提升](../research/routes/parity-denominator-20261004/README_ZH.md)、[整数 Jacobi／native 等族](../research/routes/signed-schur-20261004/TERMINAL_AND_TRIAL_STATUS.md)、[tensor Jacobi](../research/routes/tensor-jacobi-20261004/README.md)已分别给出实际有限代数数及全素数二次上界。不要再把这些新族的完整算术表示登记为缺失；上界仍未小于各自的解析门槛。

固定原稿允许的系数域、源集、方向、period 边界及阶数，取同一非零商 $b_k=Z_k/V_k$，$Z_k,V_k\in\mathcal O_K$。设本族指定关系嵌入的界为 $B_{\mathrm{id},k}$，其他嵌入为 $B_{\sigma,k}$。需要输出同一子列上

$$
\frac{|N_{K/\mathbb Q}V_k|}{N(Z_k\mathcal O_K+V_k\mathcal O_K)}
\prod_\sigma B_{\sigma,k}\longrightarrow0.
$$

如果本族已有 $\log B_{\mathrm{id},k}=-C_{\rm family}k^2+o(k^2)$ 且其余嵌入总费用为 $o(k^2)$，可交付充分输入 $\log N\mathfrak d_K(b_{k_j})\le(C_{\rm family}-\varepsilon)k_j^2$。原稿双嵌入整数 Jacobi 的门槛约 $11.828363$，tensor 门槛约 $5.105076$，不能混用。

**Tensor 原商的精算接口。** [全阶算法](../research/routes/exact-continuation-20261004/README.md)固定原 tensor Jacobi 商及 $K=\mathbb Q(\sqrt3)$。以 $L_k=\operatorname{lcm}(1,\ldots,24k+6)^2$ 清整实际有限矩阵，再从 $b_k=Z_k/(U_kL_k^{2k+1})$ 得其 primitive 表示 $(A_k+B_k\sqrt3)/d_k$，$\gcd(A_k,B_k,d_k)=1$。同一个最终数的完整分母为

$$
N\mathfrak d_K(b_k)=\frac{d_k^2}{\gcd(d_k,A_k^2-3B_k^2)}.
$$

这已保留 $U_k$ 的全部新素数，不需要素数 cutoff 或整数分解。继续研究须把此真实量与本族完整全嵌入解析证书配对，在覆盖固定关系方向的同一子列获胜；两个方向 $k=2,\ldots,8$ 的费用对数及原渐近衰减率不构成有限阶范数证书。控制方向未被当作实际关系。

**统一性边界。** 连续向量族中 $V_k=a^sU$ 不依赖 $q$，$Z_k(q)$ 为整系数多项式。其精确统一分母为 $(V_k)J_k^{-1}$，$J_k$ 由 $V_k$ 与全部非零整数方向的 Newton content 生成。这个理想同样清 $q=0$；无条件全正零方向强迫统一范数费用至少为 $rC_Jk^2+o(k^2)$，故该统一任务不能直接突破单关系嵌入门槛。新贡献可使用固定可能关系方向的额外共同理想；若只取 primitive 方向，须另证统一理想，不能套用全整数格证书。

**一般源条件。** [共同正密度推广](../research/routes/signed-schur-20261004/trial-span/general-common-positive/GENERAL_SIGNED_CONSTANT_COMMON_INTERIOR_ZH.md)要求固定偶 $M\ge6$、全实 $K$、$G_i=a_i/(1-z_it+t^2)$，其中 $a_i,z_i\in\mathcal O_K$，各实嵌入满足 $|\sigma z_i|<2$，且分母整除 $1+t^{M/2}$。正化密度 $\rho_q=\sum_i|q_i|C_i+\sum_iq_iG_i$ 对 $q\ne0$ 严格正，零方向退化，避免上面的无条件零方向对象。仍须明确把原有理关系送入该源模型的合法有理约化或共同非零缩放；不预设任意 conductor 已完成该转换。

stripe 的 residue 类、实际 Frobenius、positive Smith 尾、共同 border 新素数与 native regular lift 全部按原稿保留。已证 overlapping 因子不重复收费；displayed clearer、primitive 格或 whole-germ 的下限不自动成为最终商的真实分母下界。

<a id="period-coupling-interface"></a>

## 共同周期／trace／moving Hankel：原关系专属的全局解析输入

[完整阅读与证据边界](../research/routes/common-source-moving-20261018/READING_GUIDE_ZH.md)：实际一重LCM首Hankel已无限非零，移动Padé极点包相消与无二次权重费用已给。当前交付同一无限好素数子列的 $\sum_\sigma\log|\sigma\Delta_p|\le-(3[K:\mathbb Q]/(2t)+\varepsilon)s_p^2$；统一trace／容量估计不够。

**固定范围。** [共同 Apéry 包](../research/routes/period-coupling-20261004/README.md)已经在原稿两源与共同代数曲线上建立 period 合并、原 target 的条件全阶全纯、多 period PV／Wronskian 独立性和实际 moving 辅助数。原稿有理归约的范围继续保留；一般主猜想还需要覆盖任意固定目标方向的构造，不能从这两个源直接扩大其结论。[指定返回 lift 的原 $H_{\rm rep}$ 全阶全纯性](../research/routes/period-coupling-20261004/common-apery/RETURN_CUSP_HOLOMORPHY_ZH.md)已经由 exact transport 补齐；其返回值含未知 period 不妨碍这一结论。全部候选基及实际 maps 的单值全纯性仍需分别证明。

### 函数族与 CDT

[数域纯 LCM relaxed 判据](../research/routes/period-coupling-20261004/common-apery/new-budget/NUMBER_FIELD_RELAXED_CDT_ZH.md)要求一个固定数域中 $m$ 个 holonomic germs 在 $K(x)$ 上线性无关，各行具有自己的全素数 LCM array。对每个嵌入，须给出使**全部同一函数族**单值全纯的 map $\phi_\sigma$，$\phi_\sigma(0)=0$、$\phi'_\sigma(0)\ne0$。采用原文度量，令

$$
S=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi'_\sigma(0)|,
\qquad
E=\frac1{[K:\mathbb Q]}\sum_\sigma\iint
\log|\phi_\sigma(z)-\phi_\sigma(w)|\,d\mu(z)\,d\mu(w),
\qquad \tau=\tau^{\flat\flat}(\boldsymbol b).
$$

**需要输出。** 证明原指定关系使这组实际 maps 合法，并给 $S>\tau$ 与 $m(S-\tau)>E$ 的严格预算。判据只在源稿证明的纯 LCM 型 $e_i=0$ 范围使用；这里按数域平均规范化，没有额外乘一次域次数。代数覆盖次数、moving normalizer、全部有限处和实际 level 均须按本族计入。

原固定十五行的精确 $\tau=391/900$ 与同 maps、同 rank 无条件辅助族 $211/900$ 已核准，不能继续靠压低同一纯 LCM profiles 验收。明确稀疏单 period 加纯 log 幂族的全幂数支配定理也保留其范围，不排除非矩形多 period 或新算术机制。

[新有理坐标的 trace 与 logs](../research/routes/period-coupling-20261004/common-apery/new-coordinate/ARITHMETIC_WINDOW_LOG_AUXILIARIES_ZH.md)已有算术窗口独立性和低 type profiles；原 trace 前缀共同理想的主率 $2[K:\mathbb Q]n+o(n)$ 已证，不能当成尚未估计的可免费消去量。下一步须核 trace 的无限 period monodromy、全部 logs 的 divisor 与同一 maps 的能量，不能只用有限 resolvent 或一个 source 的可填性替代。

[forcing germ 的尖锐前缀成本](../research/routes/period-coupling-20261004/holonomy-cost/SHARP_GERM_DENOMINATOR_ZH.md)为 $\log N\mathfrak D_n(g)=13n+o(n)$，范围为原两点模型及稿内本原方向／滤波条件。采用固定或亚线性阶同源滤波时，不能声称这一 whole-germ 费用降低；若最终求和另有共同理想约消，须对该最终对象证明。该前缀结论不提供最终 scalar 分母下界。[二次 isogeny 塔](../research/routes/period-coupling-20261004/common-apery/isogeny-tower/TOWER_ENTRY_ZH.md)已给每级代数和局部分歧输入；使用它缩小 type 时，须同时重算实际次数、亏格、解析域与全部 CDT 费用。

### 实际 x-Hankel 与有限窗口的边界

原 one-witness 构造在 $N=6p^2$、$s=3p^2+1$ 下给 $\Delta_N^x\ne0$，每个 $\mathfrak p\mid p$ 的赋值为 $-4s$；固定 $B$ 的 $(Bp^4)^s\Delta_N^x$ 是非零代数整数，完整整数化对数范数为 $2N\log N+O_B(N)$。这些不是待补的非零性或分母输入。

**需要输出。** 对同一真实 x-Hankel，使用原关系带来的全局解析结构，建立全部嵌入的可核界 $A_{\sigma,N}$，使同一完整清分母量 $L_N$ 满足 $|NL_N|\prod_\sigma A_{\sigma,N}<1$ 于一个已证非零的阶，或沿同一子列趋零。须处理真实单值覆盖、global monodromy、分歧和能量；标准 cut 容量的上界不能反用为 determinant 下界。

纯 q-Hankel 的固定小核公式及正增长只作用于未乘真实周期的支线。[无条件 same-jet completion](../research/routes/period-coupling-20261004/x-hankel/channel-next/UNCONDITIONAL_SAME_JET_TARGET_COMPLETION_ZH.md)保留原 determinant 使用的有限 jets 和现有局部信息，因此新证明必须指出哪项真正依赖原关系的全局输入越过这条边界。它不否定全部 Hankel 方法。

<a id="catalan-determinant-interface"></a>

## N12 周期对齐行列式：突破已有证书的算术障碍

**已有输入。** [任意阶局部块定理](../research/routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md)给可能关系方向的全大阶非零及真实分母下界 $\liminf n^{-2}\log N\mathfrak d(\Delta_n)\ge48/13$。[四色核证书](../research/routes/natural-rational-kernel-20261018/REPORT_READABLE_ZH.md)的实处衰减率严格达到 $239/100$，仍不足以配平该下界；旧统一椭圆及这套固定新证书都不能沿无限子列获胜。 [显式测度与 Jensen](../research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_READABLE_ZH.md)又证明整个逐项逐点绝对值积分方法的净费用至少为 $1/39$，所以瓶颈已不只是当前对偶常数不够尖锐。

**需要输出。** 保持同一 $A_n$ 时，下一项是给出未取绝对值的双 Andréief／四色 Cauchy 积分的全阶相位抵消估计，同时控制真实完整分母及另一嵌入，使 $N\mathfrak d(\Delta_n)\prod_\sigma A_{\sigma,n}\to0$，或在某个非零阶严格小于1。总衰减率至少须达到 $48/13$；这仍只是必要门槛，不能把分母下界用作收尾所需的上界。改用新子空间或泛函时，先重证周期身份、非零性及全部费用。继续搜索旧证书的罕见获胜阶已不能收尾。

<a id="natural-schur-interface"></a>

## 一般自然矩阵：同一无限子列的全处约消

[完整阅读与证据边界](../research/routes/natural-global-nonvanishing-20261018/READING_GUIDE_ZH.md)：一般固定有理方向的充分大阶非零不再列为未知。围道／相位全文另给一般log16上界及N12相位分解；须把实际相位率和同一方向的完整分母费用合账。

**已有输入。** [完整 Schur 补与递推](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur)固定 $M,q,A_n$；非例外首活跃带给精确 $\eta_{p,\mathfrak p}$ 和全部剩余次数。有限扫描已取得真实二重约消，未提供一般非零子列或渐近约消率。

[完整局部平方更新](../research/routes/natural-schur-local-20261013/REPORT_ZH.md)已补齐穿过奇异点的全精度递推，以及持续一维剩余核支路的赋值变化限制。接下来的具体入口是控制同一实际矩阵中 $\epsilon=t-u^{\mathsf T}E^{-1}b$ 的高阶赋值及奇异支路重入，并合并各素理想的加权质量；仅凭首层逃逸、一重状态保持或通用段长界不能得到所需渐近估计。该局部定律无须周期零假设，尚未提供原关系方向专属的收益。

**需要输出。** 对每个固定可能关系方向，在同一非零无限子列控制全部素理想和所有嵌入，使 $N\mathfrak d(\det A_n)\prod_\sigma A_{\sigma,n}\to0$，或一阶完整证书严格小于1。沿用现有 Gram 证书且必要门槛主系数为正时，首带 $\mathcal E_n$ 至少达到 $(rM/[k_0(k_0+1)^2]-\log4)n^2+o(n^2)$；其他带仍须收费。线性阶加权平均约消、完整高层 Schur 补和共同子列都必须证明；固定多层精度、位移秩2或增加模零样本不足以验收。

N12 已有全大阶非零及 $48/13$ 分母下界，旧 Gram／固定统一椭圆及当前 $239/100$ 四色核证书已排除，须遵守上节接口。其他一般 $M$ 的局部研究保持原量词。

N12 的旧无限非零子列只在原量词内复用；不同一般 $M$ 或新压缩族不能据此宣称非零。若使用自然冗余列池过滤，保留实际 $C$、首层降秩及 $\log|\det C|$；改变核或周期秩时重算本族账本。quasi-Riemann 型素数误差改善不能改变现有完整上界的正二次主系数。

<a id="hankel-punctured-interface"></a>

## Legendre 压缩与穿孔插值：新对象的非零和完整费用

**压缩输入与输出。** 固定[同一 $\beta_{d,B}$](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured)、其子空间、Gram 比值和真实 Smith 分母理想，证明本族在一个可用无限子列非零并使完整 $\mathcal U_{d,B}\to0$。若另给更强积分界或新子空间，须写完整周期身份、全部嵌入与归一化新增素数。相同子空间换基不改证书，有限228例均大于1没有排除未测试参数。

<a id="dense-zero-hankel-interface"></a>

**密集零点的另一子空间。** [新族](../research/routes/dense-zero-hankel-20261013/REPORT_ZH.md)已有局部子式界及明确参数范围的无限非零子列；[平方族证书障碍](../research/routes/dense-budget-20261015/REPORT_READABLE_ZH.md)已排除当前方案全部合法 $s=2$ 参数。[半周期整体导数族](../research/routes/arithmetic-frontier-20261018/REPORT_ZH.md)的全处界、无限非零及其现有平方证书障碍也已补齐。下一项应改变真实局部内容或解析估计；仅继续参数扫描或直接减半 Gram 步长不能推进现有证书。

**插值输入与输出。** 固定实际 $F_q$、延拓支、路径和目标零关系，给穿孔域／无限覆盖上明确的 jet 插值满射、单值性条件、解析界和全部算术高度，最终仍需同一对象的非零整数范数小于1。现有路径余项界保留 $\xi_q$ 与 $F_q'(1)\log_\gamma z$；它不替代整函数大圆估计。有限代数覆盖＋低阶对数有理运算的排除命题保留范围，形式周期的数值取值核稳定或单射不能预设。

所有程序仅在[外部副本](../history/docs/schur-hankel-two-intake-2026-10-09.md#replay-layout)运行，`extended_scan.py` 完全重建前须移走副本中的已存结果；`verify.py` 是选定身份和最终比较的验收，不等同于重建全部算例。

## 十二分角的几何构造

十二分角现有一个实际的切割与拼接对象。固定同一张闭全测地边界后，任意两种块数都能在一个双曲流形上实现体积和，以及忠实稠密共轭表示的体积差。两种体积一起能恢复公共有限盖上的两类块数；不同块数比不能靠覆盖交换。要推进无理性，还需证明这个特定共轭表示在相对基本类上非零。两类尖点的不同模数域已排除反号对称；仅由像稠密、各块忠实、尖点完整来证非零的尝试已有精确零体积反例。[拼接与共同盖](../research/routes/common-closed-surface.md#commensurability) · [尖点检验与反例](../research/routes/common-closed-surface.md#zero-test)

指定的真共轭在所有外围幺幂条件下局部孤立。容许有界数目的尖点失去完整性，全群忠实稠密表示的体积就能在同一个流形上穿过零。对两类尖点同时作普通长斜率填充时，两支体积改变量之比趋于二次无理数；该族两支的域关系仍开放。[忠实变形](../research/routes/common-closed-surface.md#faithful-zero-deformation) · [普通长填充](../research/routes/common-closed-surface.md#cusp-deformation-test)

同阶锥填充的循环覆盖已经实现几何 holonomy 的指定域共轭。若未填中心的体积差为零，相应的正、负小体积分别以完整体积倒数的量级趋于零。$5_2$ 的闭双曲覆盖存在更小的忠实稠密共轭体积，排除了对所有闭流形使用统一倒体积下界的反证。两种构造在靶端的极限几何有区别：混合流形的靶端保留一张闭切面和两种完整秩二抛物格，$5_2$ 的靶端趋向欧氏锥退化。回到原猜想仍须在指定的完整尖点和切面条件下控制中心配对。[闭覆盖与指定共轭](../research/routes/common-closed-surface.md#closed-cone-covers) · [小体积对照](../research/routes/closed-small-galois-volumes.md)

在短核方向，真实尖端与管子的等面积截断已经给出局部体积差，外部差为正且量级为 $m^{-3}$。两者的外围 holonomy 排除了沿整个环面光滑地交换这两块。[锥角稿第 10 节](../research/routes/turks-head-cone-periods.md#core-cusp-comparison)

若用真实的理想四面体、八面体胞腔剖分解释趋零的填充体积亏损，每条边的角和以及完备刚性给出统一的正间隙。对 $T_m$，任何真实几何理想三角剖分还须容纳收缩的填充核。比较不同流形的体积时，应指出实际提供体积关系的拓扑操作。[剖分刚性及其适用范围](../research/routes/turks-head-volume.md#regular-cell-gap)

<a id="borromean-capping"></a>

Borromean 环补空间的 $6k\pm1$ 块边星可向外配好多层，总亏损仍趋零。不同轴的圆形星之间已给出一张实际配面，但每颗移动的圆形星只能接走标准星的有界多张外面。现有目标是在四条指定轴之间加入一般的正向过渡块，配完外面，并使其余边的带权截断长度之和为零。一旦完成，Schläfli 公式和凹性就给出整链亏损 $\pi/(6k)+O(k^{-3/2})$，足以证明 $v_8/v_3$ 无理。对这组轴，由尖点截面的面积可知任何补法至少共需 $c k^3$ 块。[多层构造](../research/routes/turks-head-volume.md#borromean-star-collar) · [尖点面积与块数下界](../research/routes/borromean-star-face-matching.md#small-cusp-scale) · [四轴补面命题](../research/routes/borromean-edge-length-balance.md#four-axes)

在 m2 矩阵标记下，四条中心边已能首尾接成同一源四边形，并带有不交换的两条配面闭路。已有对全部剩余面逐一验群的公式和八块闭链对照。仍缺把这条开放链补成小总亏损循环的构造。[四星连通](../research/routes/borromean-edge-length-balance.md#connected-four-stars) · [群判据和配面对照](../research/routes/borromean-matrix-audit.md)

对十二分角的 [Turk’s head 构造](../research/routes/turks-head-volume.md)，固定标准形状的五项化简及跨覆盖相消均有障碍。在指定实嵌入，第 5 节由锥角导数证明，固定若干不同倍数后，相应填充体积亏损的任何非零整数关系都需要至少 $c m^2$ 的系数绝对值和。因此同时用非负标准块体积和表示 $V_m,V_{2m},V_{3m}$ 所需的共同分母至少线性增长。任意稀疏子列上的标量关系仍开放。

[锥角闭路与标准端点](../research/routes/turks-head-cone-periods.md)给出两个端点的精确 Dirichlet 矩。相邻两阶消去三个初等项后，约分所得比值最终严格从下方趋于 $v_8/v_3$，误差等价于显式正数除以 $n$。该族尚需 $\liminf q_n/n=0$，其中 $q_n$ 是既约分母。每个充分大的 $[N,N^2]$ 至多有 30 阶达到 $q_n\le n$；对任何能使 $q_n/n\to0$ 的子列，两个显式公因数的乘积还必须超过指数规模的约消门槛。[计数证明](../research/routes/turks-head-reduced-denominators.md) · [公因数的精确必要条件](../research/routes/turks-head-denominator-factors.md)

固定 $c<3$ 的整数窗口 $[N,cN]$ 无法用 $o(N)$ 总权重给出非零目标。允许除去最终公因数时，五行足以实现任意指定的整数端点系数，其最优代价见锥角稿第 8 节。

<a id="volume-regulator-interface"></a>

## 一般体积／regulator：有理方向的指定坐标机制

**直接检验指定实值。** [有限差分与两端展开](../research/routes/single-embedding-local.md)给出支撑宽度和系数的限制。[正积分公式 (8)](../research/routes/single-embedding-local.md#measure)把一般问题化为固定正测度的加权矩有理线性无关性。十二分角只需证明式 (9) 的均值无理，改进有限精度的区间不能完成这一步。

**[圆分路径条件证明](../research/routes/cyclotomic-fixed-line.md)的审读。** 检查 (5) 的子动机及 (7)–(8) 的三种实现是否与 (11) 的扩张类使用同一比较，再核对 [OpenAI 两项输入](../literature/README.md#cyclotomic-fixed-line)的证明。正文只需推论 7.2 的二维情形和引理 3.1 的路径与整类相容性。第 7 节另需对称幂上的判据。

[完整阅读与证据边界](../research/routes/volume-conjugates-20261018/READING_GUIDE_ZH.md)：同域单位、奇素数整除与真实非零相对范数收缩已经给出；下一项交付须覆盖全部基域嵌入的绝对范数。固定几个共轭、指定纤维或仅降低高度都不够。

**已有输入。** 任意 $N\ge3$，固定 $0\ne q\in\mathbb Q^{I_N}$；保留[实际径向体积与共同核](../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md)、[完整 regulator](../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)、$F=\mathbb Q(\zeta_N)$ 与实域 $K$ 的区别。所有有理方向曲率非零、完整谱／全向量下界、每种整数符号以及 $r\ge2$ 双侧趋近均已建。

**新增可用对象（2026-10-18 核验）。** [有限圆分乘积与统一正矩](../research/routes/volume-transforms-20261013/REPORT_ZH.md)给中点乘积、素数子列真实分母和实际相对范数。位移滤波已经具有增长阶统一误差、阈值不依赖采样阶数的非零定理；二次幂采样经选择倒数可使同一个 $Z_{n,p}-1$ 成为非零代数整数。待输出的是[式 (27) 的全共轭充分收缩](../research/routes/volume-transforms-20261013/REPORT_ZH.md#filtered-norm-target)：对每个固定假定关系找到允许的 $(n,p)$，使完整右侧严格小于 1。这个子族不再欠缺有限处分母或增长阶非零性，但仍缺全部实嵌入的净估计。现有乘法下降丢失新增单位通道，逐因子高度证书不获胜。正 Stieltjes 矩已有精确递推和代数积分算子；新矩阵仍须处理 $G,\log2$ 两个通道、保留代数位移并核算本族分母。

**需要输出。** 真正依赖原 $q$ 有理性且不预设目标的零体积禁止机制，证明 $2\Xi_N(q)=(R_Nq)_1\ne0$。用共同核须覆盖混合变号方向并排除加权积分约消；同号系数证书只处理满足其条件的一个方向。用几何须构造真实正向角结构、拼接及完备性，与原有符号体积相同并核算全部补偿。有符号独立径向 Hessian 和非闭合链不满足严格凹性输入；曲率非零不排除孤立二重零。

五项补偿 $C_q(t)=2\Xi_N(q)-V_q(-\log t)$ 不可丢弃；复体积实部模 $\pi^2\mathbb Q$ 本已零，不新增约束。群代数标量限制只针对**全部实方向**保零，不排除其他有理算术机制；原有理核 Galois 稳定在此与目标等价，必须另证。He–Lee 的单特征提取仍标明 Conjecture1.3或弱分裂假设。高度下界须尊重正文抽屉原理必要小值尺度，不能从全向量下界反推单坐标下界。

体积 `verify_evidence.py` 验收完整整数坐标、秩子式、核及代数符号；regulator 同名入口重算冻结整数方向256位向外舍入端点，验收不依赖 NumPy 候选生成。谱／微分／积分／五项数值诊断分别保留非区间标签。所有执行进入[外部恢复目录](../history/docs/general-three-intake-2026-10-07.md#replay-layout)，不覆盖冻结证据。

<a id="source-filter-interface"></a>

## 全源正凸滤波：当前验收命题

[完整阅读与证据边界](../research/routes/source-filter-20261018/READING_GUIDE_ZH.md)：一般N全源指数逼近、全部嵌入收敛和最终非零；相邻短差与真实局部约消。同一实际分母率严格小于本族解析率。沿用固定原方向、同一对象、同一子列与全部有限处／嵌入的共同验收规则。

<a id="additive-height-interface"></a>

## 加法滤波与移动高度：当前验收命题

[完整阅读与证据边界](../research/routes/additive-height-20261018/READING_GUIDE_ZH.md)：非零代数整数与指定小量；权高度降为对数费用；半圆单位节点保留原周期。全部共轭范数预算，或未归一化非零小量与指定特殊化单射。沿用固定原方向、同一对象、同一子列与全部有限处／嵌入的共同验收规则。

<a id="stieltjes-padic-interface"></a>

## Stieltjes／p进检测：当前验收命题

[完整阅读与证据边界](../research/routes/stieltjes-padic-20261018/READING_GUIDE_ZH.md)：完备正性证书、列明圆分塔局部单射、三次幂三阶检测。全方向搜索终止，或复周期关系强制标准截面的所需局部整性。沿用固定原方向、同一对象、同一子列与全部有限处／嵌入的共同验收规则。

全源滤波的充分终点为 $\limsup n^{-1}\log N\mathfrak d(\beta_n)<\gamma(\varepsilon)$；三次幂局部支线则需证明 $D_\infty(\beta)=0\Rightarrow[h^3]H_\beta\in S$。两者使用不同辅助对象，不能互换费用。

## 贡献的保存与状态更新

新全阶引理给出假设、证明及与上面对象的精确关系；有限计算给出代码、参数、环境和冻结证书。外部定理标明版本与核对范围。若改变构造，应提交完整替换链，由有理约化到整数矛盾全部接通，再同步更新唯一主证明和缺口。当前接口全都保留未完成状态，有限复算不升级它们。

固定有限种子 Laurent 与自然镜像接法的具体无限阶限制见 [Mellin 路线](../research/routes/mellin-constructions.md)。需要重新使用时，先指出被排除的假设怎样改变。
