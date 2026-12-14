# 换线前的研究状态

> 2026-12-14 归档。以下保留原稿的时间和判断。现行主线见[圆分路径条件证明](../proof/MAIN.md)。

截至 2026-12-14，一般分母有一份依赖新预印本的条件证明，尚待审读。原 Rodrigues 分母估计、十二分角几何补面及格点和估计各有未证步骤。

## 指定实嵌入上的直接估计

[短区间非零估计](routes/single-embedding-local.md#result)不依赖两份新预印本。固定支撑大小 $d$，若宽度 $W\le(\log N)^\beta$、整系数绝对值之和 $Q\le(\log N)^\alpha$ 且 $2\alpha+d\beta<1$，则充分大的 $N$ 上任意位置都没有这类非零关系。[系数多项式的符号条件](routes/single-embedding-local.md#all-scales)还给出一族适用于全部分母的方向。推导待独立审读。一般方向及[十二分角的均值无理性](routes/single-embedding-local.md#measure)仍未证明。

## 圆分路径的单嵌入判据

[条件证明稿 §§1–6](../proof/MAIN.md)在同一条路径上取常数和反对称二字积分。[几何表示](../proof/MAIN.md#geometry)用三字环路函数将二维子动机写成光滑七维簇上同调与 Tate 线的张量子商。[扩张的调节子](../proof/MAIN.md#nonsplit)为 $2Rq$，在[与 Bloch–Wigner 调节子相容的归一化](../proof/MAIN.md#bloch)下对应 $2\beta_q$。全矩阵只检测扩张非分裂。还须借助[同一扩张的 $2$ 进实现](../proof/MAIN.md#etale)和固定直线判据，才能回到指定嵌入。

结论依赖[两份预印本](../literature/README.md#cyclotomic-fixed-line)中的推论 7.2 与引理 3.1。这两个输入及其圆分应用仍待独立审读。[对称幂加强推论](../proof/MAIN.md#stronger)单列，主结论不依赖它。

[Lean 形式化](../formalization/README.md)已核验三字恢复式 (8a)、有限指数子群上的轨道张成、十二分角调节子行列式的正性，并直接证明了 $N=3,4,6$ 的猜想 B。一般分母的条件定理仍需完整调节子可逆和各非零有理方向的相容周期数据。十二分角仍需后者。

## 目标与原主证明

目标是全部有理角 Lobachevsky 值的预期有理线性关系，定义见[问题说明](../docs/problem.md)。固定目标数族、系数域和非零有理方向，只在指定实嵌入假定原周期为零。

反设固定方向的关系成立，原 Rodrigues 完整和 $b_m(q)$ 已有误差界，且对充分大的 $m$ 非零。若能沿同一无限子列使其真实分母理想的范数与误差证书的乘积趋于零，非零整数范数就会小于一。完整量词和推导见[条件性证明](rodrigues/MAIN.md)与[待证命题 B](rodrigues/BLOCKER.md)。

原完整和的[跨阶计数推导](../research/routes/rodrigues-spacing-20261212/README.md)尚待外部审读。固定偶数 $M\ge4$，即使把所有非零整数方向合在一起，$[Y,2Y]$ 内原预算小于 $1$ 的不同阶也至多 $O_M(1)$ 个。对可能关系方向，充分短的固定比例区间内，同一首活跃指标至多对应两个阶。缺口集中在单个孤立阶能否实现足量约消，格点和的分母估计不能用于这里的 $b_m(q)$。

## 已建立的输入与确切停点

<a id="borromean"></a>

### 十二分角的 Borromean 正向整数链

记 $v_3,v_8$ 为正理想四面体、正理想八面体的体积。若存在一列完整正向整数闭链，各含 $n$ 个四面体、度数为 $d$，且 $0<nv_3-2dv_8\to0$，就能推出 $v_8/v_3$ 无理，从而证明十二分角特例。[特例的约化](n12/methods.md#geometric-capping) · [整数链判据](routes/turks-head-volume.md#borromean-integral-cycles)

轴端点 $1/q$ 与绕数 $k$ 可独立选取。取 $k=q^2$，四条中心边已在一条连通正向开放链中首尾组成四边形，源中有两条不交换的真实配面闭路，总块数 $O(k)$、亏损 $O(1/k)$。仍有外面未配，完整循环的带权边长条件待证。m2 坐标下的群归属现可由三个奇偶量判定。仓内八块模型的 $32$ 条有向面记录也已逐项核对，可作度数一、固定正亏损的闭链对照。[四星连通构造](routes/borromean-edge-length-balance.md#connected-four-stars) · [矩阵判据与八块对照](routes/borromean-matrix-audit.md)

小亏损迫使某条边的绕数至少为 $c/\delta$。对标准绕数 $k$ 的边星，已能配好向外增长的多层四面体并保持总亏损趋零。要将它闭合为 $\delta=O(1/k)$ 的循环，任何补法至少共需 $c k^{7/5}$ 块。[整数链与边绕数](routes/turks-head-volume.md#borromean-integral-cycles) · [多层构造](routes/turks-head-volume.md#borromean-star-collar) · [完整补法的块数下界](routes/borromean-star-face-matching.md#arbitrary-completion-growth)

四条轴 $(\infty,0),(0,1),(1,1/k),(1/k,\infty)$ 的截断边长给出了更具体的目标。若能用正向四面体完成配对，并使其余边的带权截断长度之和为零，则整链亏损自动为 $\pi/(6k)+O(k^{-3/2})$。最后一条轴在一个尖点截面上的尺度迫使完整链至少用 $c k^3$ 块；每个中心的尖点链接中，完整六价三角网的半径也必须有界。此处轴端点取 $1/k$，块数下界使用这一尺度。[四轴与体积预算](routes/borromean-edge-length-balance.md#four-axes) · [尖点面积下界](routes/borromean-star-face-matching.md#small-cusp-scale) · [六价圆盘限制](routes/borromean-edge-length-balance.md#cusp-link-annuli)

### 共同切面、混合流形与填充

在八字结补空间与 Borromean 环补空间的有限盖中构造了同一张闭全测地曲面，两侧各沿它切开仍连通。取两类固定块各 $a,b$ 份沿环拼接，完整双曲结构的体积为 $aV_E+bV_G$，全群忠实且像稠密的域共轭表示的有向体积为 $aV_E-bV_G$。比较两种体积可证 $a/b$ 不同的拼接流形没有共同有限双曲覆盖。两种尖点的模数域也排除了使有向体积变号的整体对称。真共轭表示在基本类上的体积是否可能恰为零，仍未决定。[共同切面与有向体积](routes/common-closed-surface.md#signed-hybrid) · [不共度证明](routes/common-closed-surface.md#commensurability)

在无穷多座两两不共度的混合流形中任选一座。对固定区间 $[-V_G,V_G]$ 中的每个数，该流形的基本群都有一个忠实且像稠密的表示，以此数为有向体积。只须让有界数目的尖点离开原抛物结构，其余尖点保持完整。这批流形原本的指定域共轭表示都有严格正体积。同时固定所有外围幺幂条件时，指定表示的特征是孤立点。在两类尖点上同时作长 Dehn 填充，两种表示的体积改变量之比趋于一个二次无理数，因此任何固定有理系数的非平凡线性关系在这些填充上最终不成立。一般的未填流形上，指定体积差仍待判定。[忠实零体积与整个区间](routes/common-closed-surface.md#faithful-zero-deformation) · [全尖孤立与填充](routes/common-closed-surface.md#cusp-deformation-test)

十二分角的混合流形已有一族闭双曲循环覆盖，能在填充后实现指定的域共轭，且它在整个闭流形群上忠实、像稠密。若原体积差为零，这些共轭体积从两侧以完整体积倒数的量级趋于零。对照中，$5_2$ 结有一列闭双曲分支覆盖，其几何体积与覆盖度 $n$ 成正比，正的忠实稠密共轭体积却只有 $O(n^{-2})$。因此没有适用于全部闭双曲流形的倒体积统一正下界。原混合流形在全部尖点完整时的指定体积差仍待证非零。[混合流形的闭覆盖](routes/common-closed-surface.md#closed-cone-covers) · [$5_2$ 的构造与证明](routes/closed-small-galois-volumes.md)

在同一混合流形上，给两类尖点分别取不同的素数阶，可以独立改变两个锥角。在所得同一闭流形上，用延拓同一个原域嵌入的忠实稠密共轭，除以覆盖次数后的体积能逼近原体积差两侧的一个固定区间。因而即使观察到两侧的体积符号，仍需单独判定未填中心的值。[两类尖点独立填充的证明](routes/common-closed-surface.md#two-cone-orders)

### Turk’s head 链环的体积与剖分

[十二分角 Turk’s head 研究](routes/turks-head-volume.md)给出体积与剪拼的两个结论。若 $V_m,V_{2m},V_{3m}$ 都能写成正理想四面体和正理想八面体体积的非负有理组合，则在 $m$ 充分大时，共同分母至少为 $c m$。对 $m\ge17$，即使免费使用所有圆分形状，链环补空间的整数有符号理想四面体表示仍至少需要 $4m$ 个圆分域外的块，循环覆盖给出的表示达到下界。$v_8/v_3$ 的无理性仍开放。

[理想剖分刚性](routes/turks-head-volume.md#regular-cell-gap)给出与块数无关的体积间隙。对充分大的 $m$，$T_m$ 的每个拓扑理想三角剖分至少用 $4m+1$ 块；任何一列正向几何理想三角剖分的最小二面角都趋于零。填充核的短闭测地线迫使真实剖分出现退化形状。

对充分大的 $m$，实际未填的辫轴尖端与已填的短核管可取等面积截面。两块的体积差占总亏损的 $1-O(m^{-2})$，外部体积差为正且量级为 $m^{-3}$。沿整个截面光滑拼接原度量会要求两种外围 holonomy 共轭，取有限盖后它们的核仍有不同的秩。[短核附近的体积亏损](routes/turks-head-cone-periods.md#core-cusp-comparison)

[锥角闭路与实际体积](routes/turks-head-cone-periods.md)给出 $E_m=2\delta_{2m}-\delta_m$ 的全部四个回程实部，其中只有原值趋零。对 $m\ge34$，其剪拼类恰需 $20m$ 个圆分域外的四面体。固定 $K$，对 $m\le M$，允许高度至多 $M^K$ 的有理系数时，能把 $E_m$ 表成两个标准体积的阶数至多为对数的固定次幂。无限稀疏子列与不受限的系数仍开放。

同稿第 5–9 节的两个端点 Dirichlet 矩给出单侧有理逼近。相邻两阶消元后，约分体积形式的大小等价于显式正数乘 $q_n/n$。对每个固定 $K>0$，$n\le X$ 中满足 $q_n\le n^K$ 的阶数只有 $O_K(1+\log\log X)$ 个。固定 $a\ge2$、$p$ 遍历充分大素数时，有 $q_{ap-1}\gg_a ap-1$。是否存在 $q_n=o(n)$ 的无穷稀疏子列仍开放。更宽的整数窗口另有权重下界和五组有限证书。[小分母计数与分支点](routes/turks-head-reduced-denominators.md) · [素数子列](routes/turks-head-prime-descent.md)

<a id="auxiliary-methods"></a>

### 各辅助方法的已知结果与开放条件

| 同一对象 | 当前可用的输出 | 尚未完成 |
|---|---|---|
| [有理双重级数与格点行列式](routes/ACTIVE_PROOF_MAP_ZH.md#gaussian-lattice) | 全 $N$ 有理约化。十二分角有两种混合权的双侧逼近和同时闭路的精确赋值 | 标量对数分母仍比实处衰减多一个 $\log d$ 因子。闭路矩阵的商块只回收一层 |
| [原 Rodrigues](routes/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 每阶原完整和的有理基、最小域稳定、首活跃指标限制；首带联合约消账本 | 同一无限稀疏子列的完整分母净量；有限扫描不排除该子列 |
| [原域 Mellin 商，固定 m=0](routes/ACTIVE_PROOF_MAP_ZH.md#mellin) | PR #4：同商全阶余项与临界 $n\log n$ 门槛、全有限处耦合及精确位移 | 同一无界子列的 scalar 分母上界；交流稿的后续数值未复现 |
| [饱和有理内部新商](routes/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 全阶负 Smith 主项、完整二次账本、实际边界共同理想；N12必要抵扣约6274.166462 | 同商充分约消；新半周期候选缺九份程序／日志，不当作已复现定理 |
| [全局 source 与完整 B 配对](routes/ACTIVE_PROOF_MAP_ZH.md#transport) | 完整新稿的双探针、23／20维结构、整数返回和21行两列LCM | canonical最终附件未提供；原关系到全局好纤维及严格CDT收益仍缺 |
| [辅助矩形与修正余切](../research/routes/exact-continuation-20261004/README.md) | 矩形系统任意模数的完整核及有理基；m=105 核恰九维；实际 K21 无正定自伴内积的精确证书，K105 可逆 | 稳定性判据未覆盖范围的完整 corrected coupling；全模数实际系数单射性。辅助核不等于实际余切核，不排除非对称方法 |
| [完整 Schur／Jacobi 算术](routes/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 连续内部、统一理想、真实共同因子；tensor 同一原商的无截断精算与完整分母公式 | 固定关系方向的足够约消与本族全嵌入证书；十四个有限精算样本不提供无限估计 |
| [共同周期／moving 辅助数](routes/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | 一重LCM实际首Hankel的无限非零、完整Padé极点包相消、无二次移动权重费用 | 同一首Hankel的严格负全共轭率；trace零与统一绝对值容量不足 |
| [角平分线／dense](routes/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) | 同周期小量、完整五状态、基本解矩阵及实际 Frobenius 层 | 有净收益的周期分离行、移动极点与全域高度 |
| [Euler](routes/ACTIVE_PROOF_MAP_ZH.md#euler) | 完整原点条件、剩余周期行、受限词族排除和真实系数域门槛 | 新实际可填闭路及全地方曲面／能量费用 |
| [Brown 双线性矩阵](routes/ACTIVE_PROOF_MAP_ZH.md#brown) | 周期闭合、真实共同模、对角及条件近素数层 | 同阶 moving minors 的单位条件、共同模全素数费用和本族预算 |
| [N12 周期对齐行列式](routes/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) | 真实分母下界48/13及绝对值方法限制；新增原首块相位分解与全阶围道上界 | 同一有符号对象的相位收益和完整负预算，不能拼接不同测试方向 |
| [一般自然周期矩阵](routes/ACTIVE_PROOF_MAP_ZH.md#natural-schur) | 一般N、每个固定非零有理方向的充分大阶非零；完整局部更新与相位输入 | 同一无限子列的真实全处费用与相位衰减；有限区间不提供渐近率 |
| [密集零点／半周期整体导数](routes/ACTIVE_PROOF_MAP_ZH.md#dense-zero-hankel) | 同一原周期身份、全处局部界及明确参数下无限非零子列；两类现有平方证书均有障碍 | 本族更强解析界或真实局部内容；不把既有证书限制外推为所有构造失败 |
| [Legendre 子空间压缩与穿孔插值](routes/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured) | 原周期保持、换基不变量、Smith 完整费用；有限覆盖限制及有效路径界 | 新族无限子列非零与完整净量，或具有全插值／高度账本的新解析构造 |
| [一般体积／regulator](routes/ACTIVE_PROOF_MAP_ZH.md#volume-regulator) | 同域平方根／单位、奇素数整除、完整纤维常数；真实非零相对范数收缩 | 全部基域嵌入的绝对整数范数收益；相对范数小不等于绝对范数小 |
| [全源正凸滤波](routes/ACTIVE_PROOF_MAP_ZH.md#source-filter) | 一般N全源指数逼近、全部嵌入收敛和最终非零；相邻短差与真实局部约消 | 同一实际分母率严格小于本族解析率 |
| [加法滤波与移动高度](routes/ACTIVE_PROOF_MAP_ZH.md#additive-height) | 非零代数整数与指定小量；权高度降为对数费用；半圆单位节点保留原周期 | 全部共轭范数预算，或未归一化非零小量与指定特殊化单射 |
| [Stieltjes／p进检测](routes/ACTIVE_PROOF_MAP_ZH.md#stieltjes-padic) | 完备正性证书、列明圆分塔局部单射、三次幂三阶检测 | 全方向搜索终止，或复周期关系强制标准截面的所需局部整性 |

[密集整数零点高矩族](../research/routes/dense-zero-hankel-20261013/REPORT_ZH.md)保持原周期，已有完整粗整性、局部子式界及条件性无限非零子列；主嵌入的全局 majorant 仍缺。[平方参数障碍](../research/routes/dense-budget-20261015/REPORT_READABLE_ZH.md)排除本族现有 mixed-minor／仿射 majorant 证书的全部合法平方参数。[半周期整体导数族](../research/routes/arithmetic-frontier-20261018/REPORT_ZH.md)已补齐全处界及明确条件下的无限非零子列；其现有平方证书也对全部合法参数失败。直接半周期 Gram 消除一次周期后的容量限制已证，完整负预算仍缺。

原 source 的[完整返回](../research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md)和[实际完整配对公式](../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#full-pairing)已补齐，不再列为未知形式。三维齐次 Taylor 扇区的规范 B 行已评价为 $(1,2\zeta(3),4\zeta(5))$，不能用于未处理的对数、负幂或 Euler 分量。[数值评价](../research/routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md#scope)只覆盖 raw 单源和权 $+1,-1$ 的 $1/3,2/3$ 对；N12 的其他源对未算，没有一般非零定理。原 $d$ 的 Euler 核、Taylor 阵列和全部算术费用继续保留。

原 source 的局部耦合已由[相位回代](../research/routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)覆盖 $M=2^e11^a17^b$、$2^e11^a19^b$ 的全部 $e,a,b\ge1$；$(11,13)$ 仍未覆盖。完整反射返回的非零有理微分修复已被[原点限制](../research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)排除，原 $a_q$ 上的固定微分操作及显式有限零判据是另一接口。$d=8$ 到 $d=2$ 的指定半整数像交织保持本输入的配对规范，不更换原方向的算术参数。

[双绕行探针](../research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)给145阶递推和支撑斜率上界；实际 seed、顶边非零及整数消去词未解决。旧结构证据为43项旧版本，原稿47项所指v2未附；旧1024／4096-bit结果仍为 `INCOMPLETE_TRANSPORT`。新完整稿另报告92／93维各299段完成及canonical正区间，但未交付最终JSON／checkpoint／缓存，因此当前只有来源报告，不能用旧partial认证新结论。版本与试跑范围见[整理记录](../history/docs/local-research-organization-2026-10-18.md#evidence-boundary)。

## 后续贡献的交付位置

十二分角的补面构造须同时给出配面和整链亏损估计。其他候选方法各有自己的对象、非零条件和分母或范数估计，具体量词列在[推进接口](research-main-direction-action.md)。比较不同方法可查[方法总览](methods-overview.md)。

## 证据与限制

八块闭链的原表、群成员判定和面配对可以直接复算。[复算入口及哈希](../experiments/README.md#borromean-eight-tetrahedra)

早期算术结果的执行范围、版本差异和未交付附件可按阶段查证。十月二十日的十路线接入核对了 13 个压缩包并完成 5 项精确复算，各报告所述的无限阶断言仍以对应推导为依据。[十路线接入](../history/docs/ten-route-intake-2026-10-20.md) · [早期各批核验记录](../history/README.md) · [实验索引](../experiments/README.md)

- 有限核验、固定精度自动性、矩阵非退化和等价改写均不证明点值无关。
- 指定实周期关系不能作 Galois 共轭，也不能免费运输成有限处零关系。
- 原 Rodrigues 的稀疏获胜阶限制与平方约消质量门槛均不排除无限稀疏子列；整个整数的高度收费未解决选带费用。
- 饱和商解析界的提升属于同一新商；固定模型常数及原六组融合限制不外推到其他对象或全部阶数；质量必要条件不能倒读为已获得约消，固定阶共同理想为单位和非零缺陷秩也不证明全阶分母下界；条带维数下降和 CRT 坐标的线性费用也不降低已知真实分母，全部 S 方程与32个角落约束继续保留。固定原条带坐标的核格高度下界及固定实例的大素数费用均已验收；公共行因子在完整 gcd 内只计一次。递推块阶数固定，但块大小和状态维数增长，末端行列式费用仍待控制。
- Mellin 的压缩满秩只限制参考 Jacobi 边界修正的直接移植；Brown cofactor module 的费用仍不能冒充该商的 scalar 分母。
- 全字词的齐次盲区与固定有限探针目录的有理盲区有不同量词；均不是主猜想反例。双奇素因子稳定性在写明范围内已接通 corrected coupling；其余范围及全局配对仍开放。
- 新 Pi_s 仍杀掉齐次周期方向；Pi_0 保留它。群代数重构不等于单一合法 continuation word，系数范数不等于解析或能量界；实际展开 word 的范数下界943717.4也不是 CDT 能量下界，比较反例不是实际 source 反例。

## 原追加节的历史位置

<a id="n12-的整数-tensor-jacobi-候选2026-10-04"></a>

- [历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md#n12-的整数-tensor-jacobi-候选2026-10-04)

<a id="2026-10-04-已发布的完整辅助数研究"></a>

- [历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md#2026-10-04-已发布的完整辅助数研究)
