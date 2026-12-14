# 历次构造与未解决的问题

> 2026-12-14 归档。以下保留原稿的时间和判断。现行主线见[圆分路径条件证明](../proof/MAIN.md)。

一般分母的算术主线已归结到同一个 Rodrigues 完整有限和的分母估计。十二分角另有几何构造，把目标化为两种标准双曲体积之比的无理性。这两项构造均有缺口。

- 查一般分母的周期条件证明与独立审读所需的外部输入，读[圆分路径与固定直线判据](../proof/MAIN.md)。
- 查一般分母的 Rodrigues 论证和最后一条待证估计，读[主证明](rodrigues/MAIN.md)和[分母缺口](rodrigues/BLOCKER.md)。
- 查十二分角的几何进展和此前的算术约化，读[十二分角专题状态](n12/methods.md#geometric-capping)。
- 对照不同算术构造的可用结论、适用范围和来源，读本页的[构造总表](#当前可继续的对象)和[结构研究目录](../research/structural-period/README.md)。十条路线、原始材料及复算结果按接收批次存放在[10 月 20 日接入记录](../history/docs/ten-route-intake-2026-10-20.md)。

## 目标及已经建立的逻辑

**一般分母的周期条件证明尚待独立审读。** 目标是有理角 Lobachevsky 值的全部预期有理线性关系。下述算术证明针对 Milnor 猜想 B：每个有限分母的 primitive 半角数族在有理数域上线性无关。通过有理可逆约化，固定偶分母 $M$；此后固定任意不随逼近阶数变化的非零整数方向 $q$，只假定其指定实周期 $\xi_q$ 为零。全部方向的这一条件性反证完成后，才得到一般结论。$n,m,B$ 是辅助逼近参数。

已建立的主线是：固定 Rodrigues 完整有限代数和；显式有理误差和其他嵌入界；关系假设下充分大阶非零；真实分母理想将范数转成非零整数。最后仍缺同一个有限和的完整分母理想净量沿无限子列趋零。每阶 Smith 公式、有限证书、群谱非退化都没有完成这个无限估计。

对以辅助代数数的整数范数作反证的路线，误差、非零性、全部有限处成本必须属于同一个全局代数数和同一子列。代数数为零可以传播到其共轭，指定实周期关系不能自动传播。一般代数系数 Fourier 变换也不保持目标实数族的有理维数。

## 当前具体推进位置

10 月各算术构造的完整正文与已有复核运行汇集在[本地材料目录](../research/structural-period/README.md#local-results-20261018)。局部 Schur 更新、全周期双极点族、半周期整体导数与原 Legendre 压缩各自记录所用对象和费用。原平方预算稿的半周期缺项由后续算术前沿稿补齐，旧稿的复核止于当时的版本。source 的结构、交织与尚待完成的运输也分别记录。

原 Rodrigues 已取得获胜阶稀疏限制与同对归一化不变量，实际初值及 Newton 非零性已经补齐；原域 Mellin m=0 商已有强 Schur 率和 prime-mass 必要二择；全局 source closure 与规范源统一重构已完成；完整分布耦合在明确双奇素因子范围内给出原局部系数单射性。饱和有理内部的新商已在同一对象上组合继承 Schur 界与完整二次分母上界，仍需本商的充分约消或解析改善。新 Schur／Jacobi 族已给出完整分母上界，共同周期方法已推进到 trace／Wronskian 独立性和真实非零 moving x-Hankel。

原三路分别缺选带算术及完整子列费用、同一商的完整 scalar 分母门槛、实际 source 配对与 CDT 全费用；新 Schur／Jacobi 缺方向专属的充分约消，共同周期／moving 辅助数缺原关系专属的全局解析优势。详细输入、范围和来源见[证明地图](routes/ACTIVE_PROOF_MAP_ZH.md)，可交付命题见[推进接口](research-main-direction-action.md)。

新有理增广 Padé、signed Schur、定向投影及 ray／sheet 仍按各自原目标与审读范围保留；它们的连接与获胜预算没有因本轮整理而完成。

## 当前可继续的对象

| 构造 | 已提供的数学输出 | 待交付的内容 |
|---|---|---|
| [有理级数与格点行列式](routes/ACTIVE_PROOF_MAP_ZH.md#gaussian-lattice) | 同余双重和、截断外相减、双侧逼近及同时闭路 | 控制标量的素数阶高次幂与归一化分母，或提高闭路商块的赋值 |
| [原 Rodrigues](routes/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 每阶有理基、最小域稳定与首带约消。跨阶计数新稿给出每个倍增区间至多常数个候选阶 | 三阶共有素数的限制仍允许孤立阶。需在固定方向的同一子列控制完整分母净量 |
| [原域 Mellin m=0 商](routes/ACTIVE_PROOF_MAP_ZH.md#mellin) | PR #4：同商全阶余项与临界 $n\log n$ 门槛、全有限处耦合及精确位移 | 同一无界子列的 scalar 分母上界；交流稿的后续数值未复现 |
| [饱和有理内部](routes/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 全阶负 Smith 主项、完整二次账本、实际边界共同理想；N12必要抵扣约6274.166462 | 同商充分约消；新半周期候选缺九份程序／日志，不当作已复现定理 |
| [全局 source transport](routes/ACTIVE_PROOF_MAP_ZH.md#transport) | 完整新稿的双探针、23／20维结构、整数返回和21行两列LCM | canonical最终附件未提供；原关系到全局好纤维及严格CDT收益仍缺 |
| [完整 Schur／Jacobi](routes/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 连续内部、统一理想、真实共同因子、完整二次上界及 tensor 原商精算 | 同一个最终辅助数的关系方向专属约消，包含全部新素数 |
| [共同周期／trace／moving Hankel](routes/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | 一重LCM实际首Hankel的无限非零、完整Padé极点包相消、无二次移动权重费用 | 同一首Hankel的严格负全共轭率；trace零与统一绝对值容量不足 |
| [角平分线／dense](routes/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) | 同周期小量、完整五状态、基本解矩阵全素数粗界及实际 Frobenius 层 | 有净收益的周期分离行，移动极点与全嵌入成本 |
| [Euler](routes/ACTIVE_PROOF_MAP_ZH.md#euler) | 完整可填准则、剩余周期行、限定词族排除和实际字段门槛 | 新有效固定闭路及全部地方的曲面／能量预算 |
| [Brown 双变量](routes/ACTIVE_PROOF_MAP_ZH.md#brown) | 周期闭合、双线性 Hilbert 补空间、共同模及条件 carry 层 | 同一固定阶的 weighted minors、共同模全素数费用与本族范数预算 |
| [原 primitive／量子连接](routes/ACTIVE_PROOF_MAP_ZH.md#retained) | 指定范围的模块忠实、真实率及量子 Kummer 连接 | 原族的完整理想预算或真正次数下降 |
| [带边框 Hankel](routes/combined-tail-hankel.md) | 符号变化满秩、秩一共轭项、单列归一化、全处两层 Smith 上界 | 归一化后的完整成本进入线性关系差额窗口 |
| [显式合流矩](routes/mellin-constructions.md) | 无需逐阶求逆的整系数族、全阶矩消去、误差与统一非零 | 真实完整求和额外约消，或突破当前一致范数证书的余项 |
| [二维 Mellin 边界块](routes/mellin-constructions.md) | 原域周期保持正则化、共同理想成本、内部因子保留界和首层 Hankel 分解 | 较小 Smith 因子的全阶分布、正则化高度与全部有限处共同扣账 |
| [整基联合投影](routes/cutoff-projection.md) | 固定维有理 Gram、独立分母及辅助逼近最终非零 | 同一子列上投影距离与真实理想公因子的联合增长估计 |
| [N12 周期对齐行列式](routes/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) | 真实分母下界48/13及绝对值方法限制；新增原首块相位分解与全阶围道上界 | 同一有符号对象的相位收益和完整负预算，不能拼接不同测试方向 |
| [一般自然周期矩阵](routes/ACTIVE_PROOF_MAP_ZH.md#natural-schur) | 一般N、每个固定非零有理方向的充分大阶非零；完整局部更新与相位输入 | 同一无限子列的真实全处费用与相位衰减；有限区间不提供渐近率 |
| [密集零点／半周期整体导数](routes/ACTIVE_PROOF_MAP_ZH.md#dense-zero-hankel) | 同一原周期身份、全处局部界及明确参数下无限非零子列；两类现有平方证书均有障碍 | 本族更强解析界或真实局部内容；不把既有证书限制外推为所有构造失败 |
| [Legendre 子空间压缩与穿孔插值](routes/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured) | 原周期保持、换基不变量、Smith 完整费用；有限覆盖限制及有效路径界 | 新族无限子列非零与完整净量，或具有全插值／高度账本的新解析构造 |
| [一般体积／regulator](routes/ACTIVE_PROOF_MAP_ZH.md#volume-regulator) | 同域平方根／单位、奇素数整除、完整纤维常数；真实非零相对范数收缩 | 全部基域嵌入的绝对整数范数收益；相对范数小不等于绝对范数小 |
| [全源正凸滤波](routes/ACTIVE_PROOF_MAP_ZH.md#source-filter) | 一般N全源指数逼近、全部嵌入收敛和最终非零；相邻短差与真实局部约消 | 同一实际分母率严格小于本族解析率 |
| [加法滤波与移动高度](routes/ACTIVE_PROOF_MAP_ZH.md#additive-height) | 非零代数整数与指定小量；权高度降为对数费用；半圆单位节点保留原周期 | 全部共轭范数预算，或未归一化非零小量与指定特殊化单射 |
| [Stieltjes／p进检测](routes/ACTIVE_PROOF_MAP_ZH.md#stieltjes-padic) | 完备正性证书、列明圆分塔局部单射、三次幂三阶检测 | 全方向搜索终止，或复周期关系强制标准截面的所需局部整性 |

各行的具体输入、输出公式、程序函数和验收量在[推进接口](research-main-direction-action.md)。结构方法的当前状态由[证明地图](routes/ACTIVE_PROOF_MAP_ZH.md)统一维护，逐轮变化见[历史记录](../history/docs/structural-period-proof-map-2026-10-01.md)。这些候选未替换 MAIN；各自对象不同，不能把某族的解析率与另一族的理想成本拼接。

下文保留原 Hankel、Mellin、投影和 Rodrigues 的完整已建输入，方便复用。它们的局部结论没有因新结构方法出现而失效。

## N12 新行列式与一般体积／regulator 的当前定位

[完整阅读与证据边界](../research/routes/volume-conjugates-20261018/READING_GUIDE_ZH.md)：体积后续已给同域单位、整除与真实相对范数收缩；仍缺全部基域嵌入的绝对范数。[全源正凸滤波](../research/routes/source-filter-20261018/READING_GUIDE_ZH.md)与[加法高度](../research/routes/additive-height-20261018/READING_GUIDE_ZH.md)分别提供新的解析／高度优势，各自的完整范数责任仍开放。

[任意阶局部块证明](../research/routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md)用 Abel 界、负定性和有理广义谱间隙，给全部可能关系方向的全大阶非零及 $\liminf n^{-2}\log N\mathfrak d(\det A_n)\ge48/13$。[真实四色 Cauchy 核](../research/routes/natural-rational-kernel-20261018/REPORT_READABLE_ZH.md)把实处衰减率严格提高到 $239/100$，仍低于新门槛；固定证书不能沿任何无限子列获胜。此前二至四阶精确证据及统一椭圆限制保留，原 Rodrigues 缺口未变。 [完整方法限制](../research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_READABLE_ZH.md)用实际存在的正实单色项及密度 $6x^5$，经 Jensen 证明整个逐项逐点绝对值积分的能量高于 $-11/3$，与 $48/13$ 合账仍至少差 $1/39$。因此下一步须控制尚未取绝对值的实际相位抵消；该限制不推断实际行列式的下界。

[一般体积](../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md)补齐共同正权代数核、曲率和五项补偿；曲率不排除二重零，变号方向排除统一同号，补偿带回原体积。[完整 regulator](../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)保留全导子／素数幂谱因子并给全向量下界；整数符号／双侧趋近排除覆盖全部方向的真闭锥与统一角间隙。原圆分类复体积实部模有理格已为零，没有新增约束。

[有限圆分乘积与统一正矩](../research/routes/volume-transforms-20261013/REPORT_ZH.md)进一步复用体积公式：中点乘积具有非零逆奇次首项，同域位移滤波具有允许增长阶的统一误差和非零定理。二次幂采样子族在适当素数阶经选择倒数后已完全整化；原体积关系下产生同一非零代数整数，待证其全部实共轭乘积的充分收缩。正矩递推及算子提供另一个接口，但不能省略代数修正或直接移植旧矩阵预算。2026-10-18 的本地核验不构成主猜想证明。

普遍实方向保零的群代数滤波只能为有理标量，原有理核的 Galois 稳定仍是目标重述，依赖有理系数的其他机制继续开放。确切量词见[证明地图](routes/ACTIVE_PROOF_MAP_ZH.md#volume-regulator)，待交付命题见[推进接口](research-main-direction-action.md#volume-regulator-interface)；有限严格区间验收未证明指定坐标单射。

## 自然矩阵、具体压缩与穿孔插值的当前定位

[完整阅读与证据边界](../research/routes/natural-global-nonvanishing-20261018/READING_GUIDE_ZH.md)：一般充分大阶非零已交付；[有符号围道与相位稿](../research/routes/natural-contour-archimedean-20261018/READING_GUIDE_ZH.md)另给一般log16上界及N12原块相位分解，完整负预算仍缺。

[五条移植路线](../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md)将首活跃指标扩至全部固定方向，并明确局部行列式成本必须包含完整 Schur 补；[后续深入稿](../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md)给闭合秩一／位移递推、真实二重约消和当前 Gram 证书的二次必要门槛。局部统计不提供无限子列频率，素数计数误差改善不改变旧上界的正主项，受限列滤波必须支付周期系数矩阵高度。

新 $\beta_{d,B}$ 是高阶 Legendre 子空间的有理压缩，完整 Smith 费用包含截断外归一化素数；228例非零但证书均大于1，152例压缩比同维基准更差。有限失败不外推全参数结论，同一子空间换基也不改本证书。具体对象与费用在[证明地图](routes/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured)，验收量在[推进接口](research-main-direction-action.md#hankel-punctured-interface)。

原目标生成函数保留分支点及中心 monodromy；有限代数覆盖加低阶对数有理运算无法单值化非平凡目标依赖，穿孔路径上已有有效界而全插值和高度仍缺。一般周期 $L$ 组合、CM 纯部分和 Deligne–Drinfeld 形式自由性各缺具体桥梁，均未成为指定点值无关性证明。原 Rodrigues 的 BLOCKER 与其他族费用保持。

## 新完整 Schur／Jacobi 与原 Mellin 商的区别

[连续内部族](../research/routes/parity-denominator-20261004/README_ZH.md)给真实 $b_q=Z(q)/(a^sU)$、固定宽度末列费用和包含所有新分子素数的二次上界。其 q-free 向量提升及最小统一理想已完成；统一理想同时清零方向，只限制全整数方向的一致费用，不排除固定关系方向的额外约消。

[整数 Jacobi、native、tensor 及一般共同正密度](routes/ACTIVE_PROOF_MAP_ZH.md#complete-schur)各有自己的实际小内部、whole-wedge、逐行共同因子和所有嵌入界。原稿双嵌入整数 Jacobi 的完整上界约 318.111548、门槛约 11.828363；tensor 的上界约 244.664974、门槛约 5.105076。两者仍缺正预算，不能只比较分母绝对常数。一般正密度推广有明确半周期源条件及完整费用，不假设一般 conductor 已约化。

原 $m=0$ Bézout–Mellin 商继续是另一对象。[prime-mass 定理](../research/routes/normalized-prime-mass-20261004/README.md)已把成功二次分母子列的必要责任转为小素数正 Smith 与 cutoff 外实际共同理想合计的三次抵扣。这不是分母上界，也不是新素数单侧下界。

## 构造级组合与同周期成品融合

[完整阅读与证据边界](../research/routes/saturated-carry-20261018/READING_GUIDE_ZH.md)：全阶负Smith主项已给，当前N12必要抵扣约6274.166462。下文4494.122046是旧较弱门槛；均不证明已经获得足量共同理想。

[饱和内部新族](routes/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion)保持原域和边界，交叉权与内部权约消为整多项式。新[双变量界](../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#saturated-bivariate)直接用原完整内部，对每个固定偶 $M\ge4$ 给任意 $\varepsilon$ 的二次衰减保证；$N=12$ 安全率约30.444272、极限 limsup 率约31.025517，其他嵌入仍付线性高度。[完整364维固定商](../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#saturated-exact)已通过精确分块求解及1102个整数残差验收，真实分母范数6467位，但净证书仍大于1。一般方向正则化 $S_0+4QD$ 与固定精算旧 $S_0+3D$ 的商分别核算。[同商质量必要条件](../research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md#arithmetic-mass)要求全 N12 规范达到解析门槛的子列由小素数正 Smith 与大素数共同理想合计补偿至少约4494.122046的二次系数，不能删除其中任何通道。旧固定实例的大素数共同理想精确为1，小素数正质量约100.728075，完整乘积公式按整数验收。[截断乘法缺陷](../research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md#compression-defect)的秩在 $96n+8$ 与 $96n+40$ 之间，旧 $n=1$ 为136，排除免费消 $S$ 和过小内部修正。[全阶条带与整数行替换](routes/mellin-constructions.md#strip-integer-row-replacement)现将同一个辅助数写为两张线性规模整数矩阵的行列式比，前缀行相同，只替换原边界数量的末行；所有有限处仍含原清分母与固定源系数。[有限矩形 CRT](routes/mellin-constructions.md#strip-finite-crt)有32个相容条件，坐标变化费用仅为线性，全部 S 方程继续保留。全阶充分约消仍开放；维数下降、必要质量、固定阶费用及非零秩均不构成分母改善或全阶失败定理。

[公共行核格与边界理想](routes/mellin-constructions.md#kernel-lattice-boundary)将原条带矩阵对的公共行因子精确提出；行饱和商是核格的对偶，一般数域须用局部基或伪基。固定旧实例已形成真正的1×1、2×2整边界矩阵，所有有限处分母不变，公共行与边界共同理想都没有 cutoff45 外因子。固定原条带坐标下，任意整基至少含1509／843位系数，交付约化基为1510／844位。[原内部块递推](routes/mellin-constructions.md#kernel-block-transfer)保持同一个完整商，N12 末端为 $96n+56$ 维、状态至多 $2wd$；推进主元只含显示范围及固定首系数坏素数，全部新素数费用转到末端行列式。默认复算验证交付基及四个模分支，没有完成本机从零求基或 K 上末端矩阵重建；固定维边界和固定块阶数都不给充分分母上界。

[Rodrigues／Apéry 的有理融合限制](../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#rational-fusion)覆盖原六组 $m=1,\ldots,6$、$n_C=4m,n_E=12m$ 的全部非退化整数方向及全部 $t\in\mathbb Q$，原绝对误差范数证书均大于1。该全参数结论由本原格的伴随矩阵整除证明，固定有理数检查只是交叉核验。继续扩大有理搜索不能改善这些原证书；其他阶数、代数无理系数及实际余项相消机制仍开放。

完整的新商公式与交付条件见[饱和融合接口](research-main-direction-action.md#saturated-fusion-interface)，既有原商、连续 parity 和共同周期对象继续使用各自费用。

<a id="原-source-的两种进展及精确算术的作用"></a>

## 原 source 的返回、完整配对与局部耦合

[完整阅读与证据边界](../research/routes/source-holonomy-20261018/READING_GUIDE_ZH.md)：新完整稿的双探针、整数返回、21行独立性与两列LCM推进了旧接口；最终canonical JSON／checkpoint／缓存缺件，数值完成按来源报告。当前停点是全局好纤维和同对象严格CDT收益；下文旧Ev修复限制、旧探针与局部耦合保留其对象范围。

对完整返回 $f=\operatorname{restore}(Ev_a)$，[原点差分重构定理](../research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)已排除非零的有理微分单值修复。该稿 §§6.1–6.3 转向原规范 $a_q$：固定多项式系数微分操作保持原 Taylor 算术及前缀分母指数率；全反射像的代数 Frobenius 输入把统一分离的待算量固定为 $L_{16}\varphi_B\ne0$。该判定、输出非零及全局预算未完成；其他投影分量仍需各自的算术下降。[双绕行探针的145阶递推](../research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)控制支撑随路径变化的增长，但其初始连接数据及候选顶边非零尚未确定，仍不能用于原周期无关性收尾。

[统一重构与周期敏感投影](routes/ACTIVE_PROOF_MAP_ZH.md#transport)恢复原规范 value／参数导数源商，保留齐次周期方向。新增[前置 B 行](../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md#b-row)只评价三维齐次 Taylor 扇区；[完整返回](../research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md)明确全部 source 分量并保留一般原 $d$ 的 Euler 核；[反射与无损滤波](../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#resonance-filter)在原 $\xi=2/3$ 通道消掉共振 Gamma／log 块，保持驱动、初值、高三矩与 scalar，滤后常数继续收费。

[完整 B 有限部公式](../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#full-pairing)已经接通原 source 与实际目标行。[数值评价](../research/routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md#scope)只覆盖 raw 单源及 $1/3,2/3$ 反射对，N12 的其余输入未评价。规范配对的实际 $d$ 交织不替换原 Taylor 阵列或 CDT 费用；设置间一致没有区间认证。一般方向的全局评价、算术 Taylor、合法整数 word 和负预算仍缺。

[完整分布稳定性](../research/routes/coupled-stability-20261004/THEOREM_ZH.md)及[事件分离](../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md#route2-coupling)继续提供原 $d=2$ 局部首系数在明确双奇素因子范围内的全指数单射性。[2026-10-13 相位回代](../research/routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)利用坏节点两条可用单位行的不同反馈质量，新增 $(11,17),(11,19)$ 的全部指数家族；$(11,13)$ 仍未覆盖。局部单射与上述全局配对承担不同责任，不能互相替代。饱和路线、完整理想及其固定实例费用不因这次连接进展失效。

## 共同周期、trace 与 moving Hankel 的接续关系

[完整阅读与证据边界](../research/routes/common-source-moving-20261018/READING_GUIDE_ZH.md)：当前一重LCM实际首Hankel已有无限非零和合法移动围道；缺严格负全共轭率。旧三LCM与多源CDT输入仍分别保留，不能用旧停点否定新极点包相消。

[共同周期包](../research/routes/period-coupling-20261004/README.md)已有原两源的合法 period 合并、条件 target 全阶全纯、全 PV 底场的多源独立性、Wronskian 前缀 content 和实际 scalar order。新 trace 与 type $1/3,1/5$ 的 logs 有算术窗口独立性；[指定返回 lift 的全阶全纯性](../research/routes/period-coupling-20261004/common-apery/RETURN_CUSP_HOLOMORPHY_ZH.md)已证；全部候选基在同一 maps 上的单值全纯仍待建立。forcing germ 的尖锐前缀费用与 isogeny 塔的代数输入已接入[地图](routes/ACTIVE_PROOF_MAP_ZH.md#period-coupling)，各自的 whole-germ 范围及覆盖费用保留。有限代数 resolvent 尚不提供无限 period 单值性。

原固定十五行的精确费用 $391/900$ 已被同 maps、同 rank 的 $211/900$ 无条件基线支配，明确稀疏单 period 族也不能靠增加 log 幂逃离这个指定比较。

实际 moving x-Hankel 已非零且完整整数化，当前缺的是原关系专属的全局解析估计。纯 q 支线的固定小核正增长不适用于真实 x 对象；无条件 same-jet completion 保留已用的有限信息，因此下一步需找真正未被该 completion 保留的 global monodromy／覆盖／能量输入。源族结论的范围继续保留，不能直接宣称一般主猜想已经只剩这个实例。

具体对象和新贡献的验收式分别见[完整算术接口](research-main-direction-action.md#complete-schur-interface)与[周期解析接口](research-main-direction-action.md#period-coupling-interface)。新结果没有替换 MAIN。

## Hankel：公共衰减与关系优势分开记账

组合尾项的有限代数序列在每个嵌入中都是正区间有符号矩加一个负点原子。指定关系仅使该嵌入的原子消失。符号变化次数有界，通过有限个额外行可选择非零子式；其他嵌入的原子只产生秩一修正。

对同一个 cubic 子式 $\gamma_B$，原显式界为 $\mathscr A_B$ 与 $\mathscr C_B$。它们共有的二次衰减已经无条件地约束真实分母高度。新审计给精确差额

$$
W_B=\log N\mathfrak d(\gamma_B)+r\log\mathscr C_B\ge0,\qquad
G_B=\log\left(1+\frac{(1-1/B)^{B-1}}{256}12^{5B}\right),
\qquad \log\mathcal N_B=W_B-G_B.
$$

其中 $G_B=B\log248832+O(1)$。原来严格二次节省的条件性目标仍是充分条件，但它不能成为对实际非零方向的无条件高度结论。下一步需要使用关系条件，处理扣掉共同成本后的线性差额。

相邻列相加把累积尾和集中到一列。余子式向量作全局有理本原化后，$\delta_B=\alpha_B\gamma_B$ 的分母可由单列 LCM 控制；归一化因子 $\alpha_B$ 的高度仍须支付。原始矩阵的大素数成本已有两层 Smith 上界，小素数及分歧素数也纳入。当前缺的是全局归一化高度与分母的联合估计，而不是再证明一次矩阵满秩。

## 合流矩：明确族已建成，当前证书结构已被排除

前一轮显式乘积多项式与新一轮阶乘比多项式，本原化后给同一个无移位合流族。它同时消去普通矩及对数矩，边界归一化非零；新续推补齐固定辅助数的所有嵌入误差、完整分母上界及充分大阶统一非零。它解决了逐阶求逆的未知分母输入，但现有净量尚未取得正预算。

新增的无限阶分析证明：该族的本原化 LCM 证书在任何无限子列上都发散。更广地，允许代数系数、完整系数理想公因子和最优一致逼近，只要仍使用整段 LCM 加一致范数乘积，就有正的指数下限。这是**证书结构的全阶障碍**；实际完整求和的分母与真实积分余项仍可额外约消。

圆分商环将每个矩层的独立有理条件压到实际数域维数。直接求解压缩矩阵已有有限尝试，没有得到低高度且有净收益的全阶族。新的输入应提供可控整数结构，并明确怎样超越上面的证书障碍。

## 二维 Mellin：新的全局对象与可计算的边界接口

符号正则化给指定关系下每阶确定的正 Gram 主行列式。相位匹配严格消去新增的对数周期，唯一目标周期的系数矩阵秩为 $2n+1$，总矩阵维数为 $(n+1)^2$。整可逆的边界/内部基把周期全部集中在小边界块；周期无关块 $\Delta$ 在指定嵌入中无条件为正，具有多项式权重和有限 Cauchy 张量表示。

对 $\Gamma/\Delta$ 的归一化证书已重新计算真实分母并支付完整 $|N\Delta|$。有限归一化改善来自可识别的正赋值整因子，仍未给出无限阶估计。共同三次衰减也适用于保留周期的嵌入界，因此接口继续使用完整成本减去关系差额；该差额在 $m=O(n)$ 时为二次尺度。下一步具体对象是周期无关块的全阶整因子、归一化新素数，以及全部移动素数层的同子列估计。

Pascal 换基保持同一行列式及真实分母不变；Borchardt 必须逐个合法 Cauchy 展开项使用。逐处选最好子式、只删归一化分母或直接套混合核公式都不能产生可验收的净量。

新增算法整合轮建立了对全部固定目标方向有效的原域 Bézout 新族。约分密度为 $R/D$ 后，构造 $Z=RS\equiv\lambda\pmod D$，其中所有嵌入的 $S$ 都正；滤波后唯一目标周期只乘以 $\lambda36^m$。这解决了扩域及周期保持问题，代价是需要支付显式正则化高度。新族使用自己的矩阵和解析界。

归一化成本现在可精确写为共同分式理想的倒范数：$N\mathfrak d(\Gamma/\Delta)/|N\Delta|=1/N(\Gamma,\Delta)$。内部 Smith 的较小因子给共同整理想保留下界；首极点层拆成一维 Hankel 块，较高层保留完整 Schur 耦合。剩余问题已具体到这些保留因子的全阶分布、全部有限处和高度的联合估计。恒等式与算法本身没有改善净预算，23个新族有限证书仍全部大于1。

固定 $m=0$ 时，最新证书直接作用于同一商 $b_n=\Gamma/\Delta$：指定关系下 $\log B_s=-C_*n^2+o(n^2)$、其他嵌入 $\log C_s=O(n)$，其中 $C_*=4\log2+16G_{\rm Cat}/\pi\approx7.4375631867$。既有强率对这个实际 Bézout 权的适用性已核实；完整 scalar 分母低于 $(C_*-\varepsilon)n^2$ 的同子列上界仍未证明。一般滤波参数和旧扩域族继续使用上文成本差额，详见[专用接口](research-main-direction-action.md#mellin-schur-interface)。

## 原 Rodrigues 自动机与其他接法的边界

原归一化因子有常数项表示
$A_m=\operatorname{CT}[x^{-3}(1+x)^4(x+2)^3]^m$。固定素数后的 Cartier 状态递推有闭合支撑，给全阶模素数自动机；模二恒为一。此项只处理标量归一化因子。

新增 `rodrigues_local` 已从完整尾权重计算分子—归一化的素数幂约消，并用整基多层 Smith 精确恢复局部分母指数。每阶算法覆盖全部有限处支持，包括大于截断长度的归一化素因子。它尚未构造成有界状态自动机，也未提供移动素数的无限阶统一总成本定理。主证明的条件性链和最终缺口保持一致，新增算法已接到[分母理想引理](rodrigues/lemmas/05-denominator-ideal.md)。

最新[素数幂结果](routes/rodrigues-arithmetic.md)进一步证明实际权重的逐系数增长精度同余；沿 $m=kp^s$ 扭转后的完整整分子具有稳定高精度展开。首层有限代数数在每个基阶都非退化，对一个明确有限坏集之外的素数，得到所有轨道层数的精确局部分母指数。这个结果超过逐个固定模数的有限检验，但仍只涉及指定轨道和一个素数；对数级的成本没有决定阶数级全局预算。固定平移的仿射消去限制也须保留其 $p$-整及总和一的条件。

实际尾和的新结果已经补齐原初值主连接与 Newton 外插最终非零，并将同一固定阶异常素数耦合到共同整数。整个整数的高度收费过宽，接续工作是指定移动带的选择性 radical／gcd 和原归一化约消。首活跃带将原预算获胜阶计数限制为次线性，仍未排除无限稀疏子列；搬运原界的同一系数对归一化不改变预算。这些边界按同一对象使用，见[Rodrigues 算术](routes/rodrigues-arithmetic.md)。

## 全局运输：source 闭合与实际配对分开验收

完整 source 系统、三个 saddle 处 ordinary 和实际齐次运输已经建立；一个认证的非零齐次配对与原 source 的实际配对是不同对象。后者及同时整数 word、共同可用叶、CDT 全费用仍缺。局部 leading coefficient 的有理 injectivity 只覆盖原稿导子范围，双奇素因子的 corrected coupling 已在稳定性余量范围内接通；其他范围仍需完整修正。全字词齐次盲区与固定有限 half-probe 目录盲区各保留其量词，也保留使用原规范初值非线性算术的可能，见[当前 transport 地图](routes/ACTIVE_PROOF_MAP_ZH.md#transport)。

## 闭合核查：明确不能使用的桥接

[核查原稿](../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)构造一对共轭代数逼近，极限为 $(1,3)$。每阶的全部非零有理方向和 Galois 矩阵都非退化，误差快于原主线，全部固定素数/精度的联合输出自动；极限仍有关系 $(3,-1)$。对应辅助数的分母范数乘真实范数每阶等于16，整数下界始终没有矛盾。

因此这些通用结构不能替代实际构造的完整定量预算。反例不否定主猜想，也不否定 Rodrigues 权重进一步取得特殊约消估计的可能。30个原主判据有限核验没有过关，仍不能排除真正关系方向和稀疏子列。正成本基线减去共同理想收益得到的是局部成本上界；不能把基线的三次项转为真实全局成本下界。

主链的条件性 BLOCKER 在已有引理下与目标逻辑等价，数量上的“只剩一个缺口”不衡量证明距离。对每个假定关系，只要在确证辅助数非零的某阶取得严格净量小于1，也足以完成反证；目前两种覆盖全部对象的验收方式都没有建立。Holonomy 定理所需完整输入与正预算同样未补齐，见[对应路线](routes/holonomy.md)。

无限阶续推也排除了一个精确限定的固定有限种子 Laurent 接法，并给自然镜像/周期加权指数级数的显式坏系数和分母增长。这些结果限制所定义的辅助表达式，不能转写成原 BLOCKER 的下界。[holonomy](routes/holonomy.md)、[超几何](routes/hypergeometric.md)、[regulator](routes/regulator.md)、[Legendre](routes/legendre.md)、[Chebyshev](routes/chebyshev.md)及[整数矩阵](routes/integer-matrices.md)保留已有结果和各自缺桥。

## 下一项贡献如何接入

[Stieltjes／p进支线](../research/routes/stieltjes-padic-20261018/READING_GUIDE_ZH.md)保留完备正性半判定、圆分塔局部单射和三阶检测；仍须全方向终止或合法跨实现整性传播。它没有把指定实周期关系免费传到局部。

提交时先选一个[开放接口](research-main-direction-action.md)，写清同一全局对象、固定系数域和关系假设；证明新增估计覆盖的无限量词与全部有限处。若仍沿用已经排除的证书，须指出哪项假设或成本机制发生改变。数值样本、正规性、局部秩和等价改写可作为证据，但验收以完整净量为准。

[实验索引](../experiments/README.md)保存有限复算边界；[历史页](../history/README.md)保存原报告、来源和哈希。历史中的具体实例用于复核，不承担一般目标的量词。

## 补充：基变换与分母提升的准确算术边界

[完整算术分拆](routes/rodrigues-arithmetic.md)、[Frobenius剖面](routes/frobenius-denominators.md)、[规范分母提升](routes/smooth-conductor-lift.md)分别固定原完整和、原始系数列与多尺度新族，三者的分母不可互换。原始行基可以合法重新分配算术成本，规范倍数提升可拉回原系数域；两者都还缺关系依赖解析收益与完整净预算。参见各报告中的完整量词和精确回归边界。
