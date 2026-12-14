# 实验数据与本地复算

查某个实验时，从下面对应日期的记录进入原表、代码和复算说明。各批次的核验范围以该日期的记录为准。研究问题和证明进度见[仓库首页](../README.md)。圆分路径主线的复核命令见 [Lean 工程](../formalization/README.md)。下列算术和几何实验按原批次保留。

<a id="rodrigues-spacing"></a>

## 原 Rodrigues 完整和的跨阶公式（2026-12-12）

[推导](../research/routes/rodrigues-spacing-20261212/README.md) · [脚本](../research/routes/rodrigues-spacing-20261212/verify.py) · [结果](../research/routes/rodrigues-spacing-20261212/results.json) · [记录与 SHA-256](../research/routes/rodrigues-spacing-20261212/computation-record.json)

在仓库根目录运行 `py -3.12 -B research/routes/rodrigues-spacing-20261212/verify.py`。使用标准库逐项核对 2155 个真实整数截断、1280 个有理转移矩阵、4480 个三时刻行列式，以及 $M=4,8$ 的素数带边界。核验范围见推导第 7 节。没有通过扫描估计无限阶计数。

<a id="gaussian-lattice"></a>

## 格点级数与有理行列式（2026-12-12）

[一般分母的约化](../research/routes/gaussian-lattice-20261212/README.md) · [格点行列式及式 (8)–(17)](../research/routes/gaussian-lattice-20261212/hankel.md) · [脚本](../research/routes/gaussian-lattice-20261212/verify.py) · [结果](../research/routes/gaussian-lattice-20261212/results.json) · [环境与 SHA-256](../research/routes/gaussian-lattice-20261212/computation-record.json)

在仓库根目录运行以下命令。脚本只需 Python 3.12 标准库，在标准输出写 JSON，不覆盖留存数据。

```powershell
py -3.12 -B research/routes/gaussian-lattice-20261212/verify.py
py -3.12 -B research/routes/gaussian-lattice-20261212/verify_smooth.py
py -3.12 -B research/routes/gaussian-lattice-20261212/verify_cycles.py
```

- 整数消元核对 $3\le N\le80$ 的有理矩阵和消失剩余类比例。枚举两种格点至 $n=1600$。Poisson 首项采用 90 位十进制浮点数，截到 36000 项，参数和偏差见结果中的 `poisson`，不作区间认证。
- 对 $(a,b)=(1,-2),(2,-21)$ 及 $d=5,13,17,29,37,41,53,61,73,89,97$，用整数 Bareiss 消元核验 22 个有理行列式。全部满足式 (11) 和 (12)，并专门检查 $v_5(J_{13})=-28$ 的第一组方向。结果只对小阶保留完整分数，其余列出位长和局部数据。
- 在式 (15) 适用的 182 个阶数、方向、素数组合中，164 个用足局部分母上界，18 个发生约分。模素数平方的补块检验在其中 16 个给出完整收益。另两个均为 $(37,41)$，式 (17) 解释其四层收益。这里覆盖的是测试参数，不能据此断言无穷素数阶的实际分母率，也没有假设样本方向给出零周期。

**平滑截断。** [推导与式 (18)–(33)](../research/routes/gaussian-lattice-20261212/smooth.md) · [脚本](../research/routes/gaussian-lattice-20261212/verify_smooth.py) · [结果](../research/routes/gaussian-lattice-20261212/smooth-results.json) · [记录和 SHA-256](../research/routes/gaussian-lattice-20261212/smooth-record.json)

第二条命令复用第一份脚本中的整数函数。用两组各 240 项的 Euler 变换构造独立有理区间，核对五组双侧逼近、5130 次模素数平方同余和六个行列式。夹逼用精确分数比较，余弦偏差和间距展示用双精度浮点。参数和误差范围见推导第 7 节。

**截断外相减与同时闭路。** [推导与式 (34)–(47)](../research/routes/gaussian-lattice-20261212/cycles.md) · [脚本](../research/routes/gaussian-lattice-20261212/verify_cycles.py) · [结果](../research/routes/gaussian-lattice-20261212/cycle-results.json) · [记录和 SHA-256](../research/routes/gaussian-lattice-20261212/cycle-record.json)

第三条命令对八个素数阶计算 16 个线性和。七阶的两种比值夹住参考区间，$d=173$ 时均偏高。前四阶另作 66 次完整矩阵的模素数幂消元，其中 $(d,j,p)=(179,0,53)$ 回收四层，其余回收三层。两侧夹逼没有覆盖所有小阶。

<a id="borromean-eight-tetrahedra"></a>

## Borromean 八块闭链的精确复算（2026-11-24）

在仓库根目录用 Python 3.12 运行以下两个脚本，均只需要标准库。第一条核对群标记与成员判据；第二条读取仓内坐标和面配对表，逐行核对配面及每条边的角和。

```powershell
py -3.12 -B archive/routes/borromean_membership.py
py -3.12 -B archive/routes/verify_borromean_faces.py
```

面配对表的坐标变换撤销后，32 个有向配面全部通过成员判定。八块共形成三个尖点、四条四价边和四条八价边，每条边的角和都是 $2\pi$。该闭链的亏损固定为 $8v_3-2v_8>0$。[矩阵标记、证明与几何解释](../archive/routes/borromean-matrix-audit.md#baseline)

两份表按原字节取自 `capping-materials.zip` 的 `capping/04-tools/`。原包 SHA-256 为 `d11d93c35cd98620b87c336f344777c8c49d2fdc4e674318c88c44c9d46d2223`。持有 ZIP 时，也可把它的路径作为第二条命令的唯一参数。

| 原表 | 字节数 | SHA-256 |
|---|---:|---|
| [八块四面体的顶点坐标](results/borromean-eight-tetrahedra/exact-coordinates.txt) | 478 | `1ed0b2d365034c0533601ce9f9fc23d77933c9e8f52485c5e5ad3ee1dcbbe0b7` |
| [32 个有向面配对](results/borromean-eight-tetrahedra/exact-pairings.txt) | 2357 | `65e33819af50852246c20548a2e4fdb01173da39c758f2fd04ec075363cd2ff1` |

## 十路线接入的实际验证范围（2026-10-20）

本批在仓库外从正式证据恢复原布局，核对331项来源记录与307个正式文件路径。仅重新执行5份已经逐行审查、只依赖标准库的精确验证器：PR #4三个；线路⑧的全参数多项式恒等式与一个局部反例两个。结果全部通过，见[完整范围](../history/docs/ten-route-intake-2026-10-20.md)与[本次结果](../history/docs/ten-route-validation-2026-10-20.json)。

其余生成器、大扫描、Arb行列式、完整运输和浮点诊断未重跑；原证据与审读保留原归属。线路⑥完整新稿声称完成的299段双支认证缺最终附件，不用旧partial替代。下方2026-10-18“不复跑”只描述前批整理。

<a id="新增本地运行证据本次只整理2026-10-18"></a>

## 新增本地运行证据：前批只整理（2026-10-18）

用户确认新增研究均已在本地运行。本次不执行任何 `check.py`、`verify*.py`、候选扫描或区间运输；复用现存13份程序、18份JSON及原复核记录。静态解析JSON、读取字段和计算文件SHA不构成数学复算。

| 证据主题 | 现存内容与范围 |
|---|---|
| 自然局部Schur | 25旧奇异分支、36相邻更新和5个原始有理矩阵重建记录；通用2→3反例不冒充自然矩阵新三重约消 |
| N12与两类高矩 | 二至四阶块、全阶常数和绝对值方法证书；两类平方参数障碍及半周期明确非零子列按各自稿件使用 |
| 局部耦合 | $(11,17),(11,19)$ 两家族的有理余量，保留 $(11,13)$ 未通过对照 |
| source结构和运输 | 结构JSON实际43项；原稿47项所指v2未附。3份运输JSON均为 `INCOMPLETE_TRANSPORT`，旧未修正1024-bit结果不作严格误差证据 |
| 体积 | 初始、中点算术、位移滤波、增长阶四批结果；80位普通高精度诊断与精确检查分开，不改称区间认证 |

[完整整理记录](../history/docs/local-research-organization-2026-10-18.md#evidence-boundary)、[现存文件及版本绑定](../history/docs/local-research-organization-2026-10-18.json)与[正文／程序目录](../research/structural-period/README.md#local-results-20261018)共同定位证据。本批已保存结果保持原字节；下文早期“重放通过”的陈述仍属于其原日期和原版本。

## 自然矩阵与压缩／插值两轮复算（2026-10-09）

[完整接入记录](../history/docs/schur-hankel-two-intake-2026-10-09.md)和[统一收据](../research/routes/schur-hankel-20261009/INTAKE_REPLAY.json)保存实际命令、环境、26项覆盖及无 ZIP 恢复。第一轮：2684项圆分身份、1044分支、144整数det对照；第二轮：2194分支／位移／重新消元、25奇异首层升至模 $p^5$、独立二重约消。228压缩算例全部从零重建，原验收通过10多项式、350精确评价、24换基、54有限环像枚举和152基准比较；另补70完整符号身份。

10份结果的46451个精确叶字段及772个展示小数字段一致（Python版本差异单列）；日志小数不用于判零或获胜。228个非零辅助数的完整证书均大于1，有限约消不提供渐近频率。全部执行位于外部副本，冻结原件未被重写。

## N12 行列式、一般体积与 regulator 复算（2026-10-07）

[新三轮记录](../history/docs/general-three-intake-2026-10-07.md)及[统一收据](../research/routes/general-regulator-20261007/INTAKE_REPLAY.json)连接29份原件和全部命令。Catalan：36个系数、162880项模矩阵、16次模行列式、6个小阶精确理想／范数；体积：158份秩证书／3902列、72项核身份、298项符号、10根隔离区间和25外平方坐标；regulator：3000项有理运算包含性、44方向／1800严格区间、12230项Bernoulli身份。75／80位谱、微分、积分及五项诊断另计，不升级为主猜想证明。

生成器与默认验收器在项目外副本执行；精确字段及全部dyadic端点一致，NumPy谱诊断最大差约2.1094e-14，绝对容差1e-10。必要证据仅在[结构目录](../research/structural-period/README.md#general-three-index)，[无 ZIP 恢复命令](../history/docs/general-three-intake-2026-10-07.md#replay-layout)避免覆盖冻结结果。

## source 三轮接入与复算（2026-10-06）

[接入记录](../history/docs/source-three-intake-2026-10-06.md)与[统一收据](../research/routes/b-pairing-evaluation-20261006/INTAKE_REPLAY.json)连接原件、继承依赖和外部恢复命令。前置114、返回128、滤波290及评价187项精确检查通过；返回9项诊断与共振导数重算，四份冻结运输输出重新分析，两套 ODE 模型重建。完整 GMP 运输未在本机执行，数值未获尾界或严格非零认证。必要证据在[结构目录](../research/structural-period/README.md)，没有复制到另一实验目录。

<a id="2026-09-30-接收与本地复算"></a>

## 当前证据入口

本目录保存冻结实验。结构方法的正文、审读、脚本及 JSON 证书保存在[结构主题目录](../research/structural-period/README.md)。本节汇总截至 2026-10-07 的材料，见[证明地图](../archive/routes/ACTIVE_PROOF_MAP_ZH.md)。下文各日期的“最新”均指当时材料。

R35 的三份完整状态脚本、依赖及有限复算范围见[结构目录的代码区](../research/structural-period/README.md#code-evidence)及[R35 来源](../research/structural-period/R35_SOURCE_PROVENANCE.json)。R36 的补充 QA 与实际正文范围见[R36 来源](../research/structural-period/R36_SOURCE_PROVENANCE.json)。本次整理未覆盖或重跑这些冻结结果。2026-10-02／03 新包的独立审读、程序与来源继续由[研究包分类目录](../research/structural-period/README.md#按方法查研究包)定位；本轮未重新执行全部科学验证器。

这些方法当时的进度见[原方法总览](../archive/methods-overview.md)，相应待证估计见[归档记录](../archive/research-main-direction-action.md)。下表只记录证据范围；全阶推导仍来自报告正文，有限重跑不审定全部证明。

| 材料 | 原件与代码 | 本地复算范围与结果 |
|---|---|---|
| 跨领域与自动机 | [目录](results/2026-09-30-crossfield/README.md) | 8 个 Hankel 完整算术模型；5 个自动机共140状态、1,102转移与605次整数对拍。结果 CSV 和全部自动机 JSON 与冻结材料一致。 |
| 合流矩与圆分压缩 | [原稿](results/2026-09-30-confluent-mellin/REPORT_ZH.md)、[公式阅读版](../history/submissions/2026-09-30/CONFLUENT_MELLIN_READABLE.md) | 30 个 Schur 模型、45 个显式 Mellin 模型及792条矩恒等式、10个直接压缩模型和5个整基/压缩矩阵核对。4个结果 JSON 剔除时间字段后一致；55个净证书均未小于1。 |
| 带边框与两层 Smith | [目录](results/2026-09-30-border-smith/README.md) | 60个模型、1,478个大素数层和75个 Smith 算法对照。模型 JSON 及两份 CSV 排除时间字段后一致；原始与归一化证书均未小于1。 |
| Pascal 与二维 Mellin | [目录](results/2026-09-30-pascal-mellin/README.md) | 六个验证器全部通过。216个按配置计数的净证书、45个完整归一化、672个多项式块元素、6,840项符号检查及130位诊断；6份结果 JSON 排除时间字段后一致。配置可对应同一代数数。 |
| 无限阶续推 | [目录](results/2026-09-30-infinite-continuation/README.md) | 标准库构造器的18个选定实例完成整数除法、合流矩和分母整性检查，并与前一轮无移位本原多项式逐项相同；没有冻结实验表可对拍。报告的无限阶结论依赖正文证明。 |
| 算法整合续推 | [目录](results/2026-09-30-arithmetic-integration/README.md)、[完整整数结果](results/2026-09-30-arithmetic-integration/full-exact-results.json) | 49个原域正则化配置；100个完整 Rodrigues 配置与2,588个素数处检查、2,088个权重剩余类及4个高归一化层；18个旧族共同理想对照；23个新二维配置、335个首层分解、30个内部因子检查（7个正下界）；192个精确 Smith 对照及2个退化回归均通过。23个净证书全大于1。 |
| 素数幂提升与局部极点 | [报告](results/2026-09-30-prime-power-lift/prime_power_lift/REPORT_ZH.md)、[代码](results/2026-09-30-prime-power-lift/prime_power_lift/lift.py) | 60个增长精度配置、18,264个系数与36,528个模权重对拍；1,055个尾和、240个二项式oracle；12个稳定完整分子、9个有理和/Smith范数、42个首层非退化矩阵、21个固定平移和与21个仿射组合均通过。没有新增全局净证书扫描。 |
| 证明闭合核查 | [报告](results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)、[目录](results/2026-09-30-closure-review/README.md) | 自动性桥接反例的64个精确Smith/范数实例、768项固定精度检查通过；原R7/R8与真实分母的30个主判据全部大于1。140位Clausen计算只核对误差界，不能证明无关性。 |

五个 ZIP 共61个条目的路径、CRC与各自清单哈希均已核对；五份独立报告与对应包内原稿逐字节相同。冻结文件保持原字节。合流矩原稿的26对旧式公式分隔符只在阅读副本中按 Markdown 技能规范化。

复算环境为 Python 3.12、SymPy 1.14.0、mpmath 1.3.0；提交者部分记录使用 Python 3.13.5。运行前复制完整对应目录到新的隔离位置，按其 README 命令执行；验证器可能覆盖同目录结果。具体参数与测试方向保留在各原稿和冻结数据中，不能视为已知真实周期关系。

新增算法整合包14个文件的路径及CRC检查通过；5项清单哈希与独立报告逐字节核对通过。保留6个必要实验文件、完整整数结果及2个交付来源文件，直接复用逐字节相同的2个既有依赖；补丁和两个候选阅读页的重复表示由现有阅读层承接，来源选择记入[历史页](../history/README.md)。冻结证据未改写。

本机实际复算环境为 Python **3.12.0rc3**、SymPy 1.14.0。新目录与相邻 Mellin 依赖复制到隔离位置，再运行 `verify.py --out 新摘要路径 --details 新完整路径`。完整整数 JSON 仅 Python 版本字段不同；摘要在统一源码路径斜杠并排除 Python 版本后，与冻结摘要全部相同。源码哈希和三个完整记录数组哈希一致。验证器拒绝覆盖已有输出，复算应使用新的输出路径；有限回归与全阶证明审定分别记账。

## 最新两轮的原件及可复算布局

两包共23个文件经安全路径、CRC和清单完整覆盖核对。17个新文件按原字节保留；6份重复依赖指向既有3个源文件，哈希逐字节相同。保留的原清单仍使用交付布局，核对依赖项时按下列映射读取既有路径。原报告和结果不因目录位置变化而改写。

复算时先组装**新的隔离目录**：

1. 复制 `results/2026-09-30-prime-power-lift/`；把既有 `results/2026-09-30-arithmetic-integration/` 和 `results/2026-09-30-pascal-mellin/` 复制到其根下，保持两个原目录名。随后运行 `py -3.12 -B prime_power_lift/verify.py --out 新输出路径`，输出必须不存在。
2. 复制 `results/2026-09-30-closure-review/`；在工作副本的 `dependencies/` 下按同样目录名放入上述两个依赖目录。运行 `py -3.12 -B check_bridge_countermodel.py`、`py -3.12 -B check_main_budget.py`；它们会覆盖副本内JSON，不能在冻结目录运行。

三个验证器已在此布局完整重跑。Python 3.12.0rc3、SymPy 1.14.0、mpmath 1.3.0下，三份结果JSON排除Python版本及运行时间后所有字段与冻结结果相同，包括全部精确整数、有理数和诊断字段。提交者使用Python 3.13.5。有限复算不独立审定全阶论证；指定轨道局部等式和抽象反例的无限结论仍依据报告正文。原压缩包与独立报告经完整核验后退役，来源哈希见[历史记录](../history/README.md)。

## 完整 Schur／Jacobi 与共同周期包的选定复算

本批源稿、依赖、清单及冻结 JSON 在[研究包目录](../research/structural-period/README.md#auxiliary-package-index)，本次读取基线为 `9a36e5d`。完整数学证明来自正文；本次只复用源稿所列独立审读范围，执行下列选定检查。

| 检查 | 隔离副本中的实际结果 |
|---|---|
| `period-coupling-20261004/common-apery/independent/check_fifteen_fee.py` | 45 个 dual、2700 条有理不等式通过，费用上界 391/900 |
| 同目录 `check_fifteen_primal.py` | 7 个区间、320 条端点非负断言通过，费用下界 391/900；与上界相等，两个完整输出均与冻结 JSON 一致 |
| `tensor-jacobi-20261004/verify_tensor_k2.py` | 唯一符号 k=2 核验通过，完整 JSON 与冻结结果一致，没有参数扫描 |
| `common-apery/lambda_certificate_data.py` | 全分片顺序、长度及哈希重组通过，原证书 2,382,379 字节和 SHA-256 一致；未重跑 Rouché 路径判定 |

六份最终发布清单覆盖的 422 个文件与 Git 原 blob 的字节及 SHA-256 一致。Windows `core.autocrlf=true` 的签出会将 LF 转为 CRLF，直接用工作副本做严格分片长度或哈希核验会失败。复算时在新的隔离目录按 Git 原字节保存所需脚本、JSON 和相对依赖；例如 Python 用 `subprocess.check_output(['git','show','9a36e5d:仓库相对路径'])` 得到原字节，再用 `Path(...).write_bytes(...)` 保存，避免文本管道重编码。不要改写清单或冻结文件来消除差异。

程序会重写副本里的结果，运行只在隔离目录进行。本机为 Python 3.12.0rc3，使用本机 SymPy／mpmath；原件保持签出字节。原稿全部全阶推导、其他 prime／rank 检查器、较长的路径 verifier 没有本轮重跑。完整来源、哈希和本次局限见[接入记录](../history/docs/auxiliary-period-intake-2026-10-04.md)。

## 饱和内部与 Rodrigues／Apéry 融合的完整默认复算

正文与冻结文件见[方法融合包](../research/routes/method-fusion-20261004/README.md)，当前数学对象见[Mellin 阅读页](../archive/routes/mellin-constructions.md#saturated-interior)。在只含所需原脚本与输入的隔离副本运行：

```powershell
py -3.12 -B fusion_check.py
py -3.12 -B saturated_schur_check.py
```

`fusion_check.py` 使用标准库，实际运行 18 组、2322 个整数候选；`saturated_schur_check.py` 另需 SymPy，核对多项式恒等式、3249 个一维归一化条目、2565 个未截断投影条目、1083 个交叉矩条目和9个边界条目。两个完整输出 JSON 均与冻结结果语义一致，无字段排除；本机为 Python 3.12.0rc3、SymPy 1.14.0，机器可读结果见[重放记录](../research/routes/method-fusion-20261004/REPLAY_REPORT.json)。

脚本会覆盖同目录结果，所以复制解包文件后在隔离目录运行，保留原件。该结构程序不计算完整 364 阶行列式，也不测量真实 scalar 分母；混合结果只限于其固定原稿源、三方向、阶数和整数系数范围。报告另述的 36 个 100 位数值交叉检查没有随这两个程序重放，不计入本次复算。详见[范围及来源](../history/docs/method-fusion-intake-2026-10-04.md)。

## 完整分布耦合、source 重构与 tensor 精算的选定重放

本机在隔离 Git 原字节／原包副本上运行下列完整默认检查；科学原件和冻结结果未覆盖：

| 程序 | 本机实际重放 |
|---|---|
| [verify_recorded_results.py](../research/routes/exact-continuation-20261004/verify_recorded_results.py) | 两个原稿方向、$k=2,\ldots,8$ 的十四个完整辅助数确定性哈希；$m=105$ 辅助核维数9；actual $K_{21},K_{105}$ 的精确行列式全部匹配 |
| [verify_source_retraction.py](../research/structural-period/source-retraction-20261004/verify_source_retraction.py) | 九组结构符号／精确代数检查；除 Python 版本及由它改变的 payload SHA 外，全部字段与冻结结果一致，两个 payload SHA 各自重新核对 |
| [check_symbolic_identities.py](../research/routes/coupled-stability-20261004/check_symbolic_identities.py) | 34项符号断言通过；只排除 Python 版本，全部其余字段与冻结结果一致 |

本机 Python 3.12.0rc3、SymPy 1.14.0；原作者 Python 3.13.5。来源与机器可读[重放范围](../research/routes/coupled-stability-20261004/INTAKE_REPLAY.json)见[接入记录](../history/docs/source-coupling-intake-2026-10-04.md)。本次未重新执行530条积分、30个行列式算法对照、1440个 Smith、180模数及十个余切矩阵的全部双路径检查；其原证据仍保留。

三个程序的数学范围不同：符号程序不替代稳定性无穷级数及最大值论证；重构的固定共振 jet 代数模型不是实际共振连接矩阵；tensor 有限哈希不是全阶或有限解析范数证书。复算时复制相应包及相对依赖到新的隔离目录，或先以 Git 原字节保存，使用各 README 命令；程序写 JSON 时只作用于隔离副本。

## 五路线续推的隔离重放（2026-10-05）

[阅读版](../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md)、[原验证器](../research/routes/five-routes-20261005/checks.py)、[冻结输出](../research/routes/five-routes-20261005/results.json)、[原来源](../research/routes/five-routes-20261005/PROVENANCE.json)和[本机收据](../research/routes/five-routes-20261005/INTAKE_REPLAY.json)均可追踪。输入固定于 `995355a9c74885918bfaeea7ea8a495dbc952b1f`，五个 Git blob 已核对。

在新的项目外临时目录复制该包六份原件，依照 `requirements.txt` 使用 SymPy 与 mpmath，再运行 `py -3.12 -B checks.py`。程序会重写副本的 `results.json`，不能在冻结包内直接运行。此次环境为 Python 3.12.0rc3、SymPy 1.14.0、mpmath 1.3.0；提交版 Python 为3.13.5，除该字段外全部输出一致。

六组检查包括六对耦合常数与完整剩余类事件分类、饱和解析恒等式及有理证书、18组固定方向的全整数混合下界、六组固定阶数的全方向下界、旧六阶素数带、原内部4×4商的两种行列式计算及全部 cutoff 外新素数成本。有限复算没有检查全阶数学证明、364×364饱和行列式或完整全局 source 连接；详细量词见[接入记录](../history/docs/five-routes-intake-2026-10-05.md)。

## 双变量续推与完整饱和商精算

[本轮阅读版](../research/routes/continuation-20261005/REPORT_READABLE_ZH.md)、[覆盖收据](../research/routes/continuation-20261005/INTAKE_REPLAY.json)、[矩阵生成器](../research/routes/continuation-20261005/build_saturated.py)、[完整商验证器](../research/routes/continuation-20261005/verify_saturated.py)与[符号／有理验证器](../research/routes/continuation-20261005/checks_continuation.py)保存必要证据。项目包按哈希复用旧输入，先按[复算步骤](../history/docs/continuation-intake-2026-10-05.md#replay-layout)恢复到新项目外目录，再运行两个验证器；不要在冻结目录运行生成器。

本机 Python 3.12.0rc3、SymPy 1.14.0、mpmath 1.3.0，解析展示精度70位；两验证器全部精确字段与冻结结果一致，展示小数不承担相等验收。另从定义重建对称／反对称矩阵，所有整数 token 及输入元数据相同，矩阵哈希差异仅来自 CRLF/LF。提供解的551个二次域方程／1102个整数残差全零，无需重跑 C++／CRT；CRT 生成记录保留为原作者来源。

有限范围始终是旧 $q=(1,-2),n=1,d=19$ 的364维构造及六组原融合配比；完整分母范数6467位，净证书严格大于1，cutoff45外分块无跨块约消。任意偶分母解析定理与全部有理系数的量词由正文证明给出，不能由本机有限计算推出。source 比较例不是实际系统反例，全阶分母和实际全局连接未完成。

## 饱和商核心算术的完整固定阶复算

[本轮阅读版](../research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md)、[覆盖／重放收据](../research/routes/core-arithmetic-20261005/INTAKE_REPLAY.json)及[恢复布局步骤](../history/docs/core-arithmetic-intake-2026-10-05.md#replay-layout)连接29份新原件与21项复用旧输入。程序会刷新结果，先复制到新的项目外目录，再运行 `core_checks.py`、`local_mass_check.py`、全部14个素数的 `small_prime_audit.py` 和 `verify_ledger.py`；冻结项目目录不运行这些写结果脚本。

Python 3.12.0rc3、NumPy 2.4.6、SymPy 1.14.0、mpmath 1.3.0。16个输出JSON的整数、字符串和断言全字段一致，展示浮点差按绝对误差 $10^{-9}$ 核对，不参与乘积公式验收。账本的原14行完全一致；正小素数因子为 $2^{70}5^{12}11\cdot13^7\cdot23^4$，大素数共同理想为1，实际乘法缺陷精确秩136。核心程序再验收原解1102个整数方程及12项模素数 determinant 交叉检查；全阶量词依报告证明，而非有限表。

现有 g++ 缺少 `gmpxx.h`，原 C++重编译未成功。另保存[Python 验证器](../research/routes/core-arithmetic-20261005/verify_determinants.py)，以 Python 大整数全量重建两个内部 determinant，逐项验收精确整除并与冻结 `.det` 比较，无需安装 GMP；实际执行结果见收据。此前双变量常数与矩阵重建不重复执行。全部证据只对旧 $n=1,d=19,q=(1,-2),S_0+3D$ 的同一对象完整核验，不外推全阶，也不混用全 N12 规范的费用。

## 同一饱和商的条带压缩与 CRT 重放

[完整阅读版](../research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)、[收据](../research/routes/strip-reduction-20261005/INTAKE_REPLAY.json)和[恢复步骤](../history/docs/strip-reduction-intake-2026-10-05.md#replay-layout)覆盖67个原 ZIP 成员，17份新原件保存、50项输入复用。只在恢复的项目外副本运行 `strip_compression.py` 与 `crt_structure.py`；两程序会重写八份矩阵／解和两个结果 JSON。

本机两程序退出0，1102个条带／重构整数等式及另1102个原矩阵等式成立，完整辅助数与真实分母逐项保持。两份 JSON 精确字段一致，展示浮点按绝对差 $10^{-9}$ 核对；八份输出的全部整数及换行归一化后的文本相同。原件哈希未改；Windows CRLF 导致重放文件和结果内嵌哈希不同，实际差异见收据。

新矩阵 determinant 整数对由全阶身份、已验收原det和精确 Schur 运算恢复，另有48项直接模素数交叉检查；本轮没有独立重算新矩阵的全部大整数行列式，也没有重复前轮原det验收。实际 CRT 单射、源身份与复合秩通过，全阶量词依正文。条带规模下降、CRT 坐标的线性费用均未降低原分母，全部 $S$ 方程和32个相容条件继续保留。

## 公共行核格与块递推的默认重放

[完整阅读版](../research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)、[接入收据](../research/routes/kernel-lattice-20261005/INTAKE_REPLAY.json)和[恢复步骤](../history/docs/kernel-lattice-intake-2026-10-05.md#replay-layout)覆盖38个原 ZIP 成员：27份新原件、11项旧输入精确复用。按映射在项目外恢复原布局，再执行 `py -3.12 -B reproduce.py`；它只在副本的 `recomputed/` 内写入结果。默认不执行 `--rebuild`，不要启用 `-O`。

本机 Python 3.12.0rc3、SymPy 1.14.0、NumPy 2.4.6，NumPy 与原包严格要求2.3.5不同，环境未修改。两次默认路径均退出0，七份 JSON 的3477个精确叶字段匹配，18项展示浮点按绝对差 $10^{-9}$ 检查且实际相同。饱和核子式 gcd、平方根整数作用、整基双向生成式、约化单位、完整 Gram 比较、原 K 标量与所有有限处分母通过；默认验收不能登记为重新生成 HNF、Euclidean 基或全部约化过程。

两个素数各两个分支，共四项递推检查，每分支核对3249个投影条目、361→152维 determinant 身份及1083个原源坐标。未重构 K 上完整152维末端矩阵。本机不重复已验收的原大整数 determinant；提交者未完成的额外重建记录及现有 GMP 环境边界见[接入历史](../history/docs/kernel-lattice-intake-2026-10-05.md)。

# 较早接收记录

2026-09-28 [五路线与秩一原子](results/2026-09-28-all-routes/README_ZH.md)：原 ZIP 的 22 个条目经路径、CRC、大小及包内 SHA-256 清单核对；独立报告和包内报告逐字节一致。Python 3.12、SymPy 1.14.0、mpmath 1.3.0 的隔离副本运行六个验证器，11 个结果 JSON 剔除运行时间等环境字段后与冻结数据相同。903 个精确净范数证书中 0 个小于 1；522 个素数层、49,344 个数域元素同余通过。验证器会覆盖同目录结果，复算须复制整个解包目录。全阶数学推导仍属提交稿；[方法整理](../archive/routes/combined-tail-hankel.md)说明与原主线及未证极限的关系。

2026-09-28 [群谱与整基联合投影](results/2026-09-28-joint-projection/lobachevsky_README_20260928.md)：6 个 ZIP 条目 CRC 与解包字节、独立报告与包内报告逐字节一致。原报告另有[数学排版阅读版](../history/submissions/2026-09-28/LOBACHEVSKY_JOINT_PROJECTION_READABLE.md)。Python 3.12、SymPy 1.14、mpmath 1.3 的隔离副本运行两脚本：48 个奇字符谱 JSON 与冻结结果一致；144 组投影主 JSON 的共同字段全部一致，冻结文件多 144 个当前脚本不输出的显示字段。100 位小数仅作数值诊断；144 组净范数证书全大于 1。脚本会覆盖同目录结果，复算先复制整个解包目录。数学关系与未证极限见[候选路线](../archive/routes/cutoff-projection.md)。

2026-09-28 [幂次与 Banach 投影续稿](results/2026-09-28-powers-projection/RESULTS_ZH.md)：8 个 ZIP 条目 CRC、字节及 7 项 SHA-256 清单已核对，独立报告与包内正文相同。Python 3.12 隔离副本重跑 `verify.py`、`extra_checks.py`、`nonzero_check.py`，三个 JSON 与冻结结果语义一致。有限范围包括原权重 464 组参数、局部投影 464 组参数、45 组泛函范数比较、15 组全截断投影和 45 组非零性检查；细节以原报告 §7 为准。脚本会改写同目录 JSON，复算先复制解包目录。全截断分母上界与非零性并未给出净范数趋零；[合并路线](../archive/routes/cutoff-projection.md)说明两轮关系。

2026-09-27 [截断匹配平方权重](results/2026-09-27-cutoff-matched/README_ZH.md)：3 个 ZIP 条目的 CRC、字节及独立报告一致。Python 3.12 隔离副本重跑 `verify_cutoff.py`；除耗时外，结果与冻结 JSON 语义一致。范围为 640 组参数、24,348 个移动素数、2,368 个完整剩余类分母检查，以及 10 项真实理想范数与有理误差比较。新族在指定移动区间的整性是提交稿全阶推导；有限计算不能证明完整净预算或主猜想。复算先复制目录，脚本另写 `recomputed_results.json`。

2026-09-27 [移动素数平方约消报告](results/2026-09-27-prime-square-attack/REPORT_ZH.md)：10 个 ZIP 条目及计算记录中的 9 项大小、SHA-256 与 CRC 已核对，独立正文和包内正文逐字节一致。Python 3.12、SymPy 1.14 的隔离副本重跑三个脚本：$M=8$ 的 470388 对 $(m,p)$、一般偶分母 126 组配置、增长尾长 256 组检查均通过；剔除运行时间和 Python 版本字段后，三个 JSON 与保存结果语义一致。原报告使用 Python 3.13.5，本机没有该版本。复算须先复制整个解包目录，脚本会覆盖旁边的 JSON。有限样本没有证明平方约消在每条无限子列上稀疏；数学结论与精确未证目标见 [Rodrigues 局部算术](../archive/routes/rodrigues-arithmetic.md)。

2026-09-27 [Kummer 与完整尾和](results/2026-09-27-kummer-tail-attack/REPORT_ZH.md)：报告、代码、逐阶完整数据及计算记录已纳入 Git。给出 $M=8$ 全阶 2 进分母公式、大素数模平方尾和判据和固定尾长的有限例外定理；两组程序共通过 293646 项有限精确断言，主范围为 $1\le m\le128$。新增局部引理尚不能控制无限子列的完整范数预算。复现先复制目录，依次运行 `py -3.12 -B kummer_tail.py`、`py -3.12 -B tail_lemmas.py`；主程序以排他方式创建 `orders.jsonl`，应在仅含代码和 `source/` 的新副本中运行。研究入口见 [Rodrigues 局部算术](../archive/routes/rodrigues-arithmetic.md)。

2026-09-26 [Rodrigues 完整和算术攻坚](results/2026-09-26-final-arithmetic-attack/REPORT_ZH.md)：此前仅在 `.local/` 的报告及其代码、结果现一并纳入 Git，作为后一轮的直接依据。包含新权重公共因子必要预算、方向算子和归一化母函数微分阶数论证；原验证器通过 3361 项精确断言，新脚本通过 3400 项精确断言，另有嵌入和奇分母数值诊断。详见报告的范围与限制；不构成主猜想证明。复算须先复制整个目录，避免改写保存结果。本次入库保持代码和计算结果的原字节，仅调整报告位置说明、相对链接和导航。

2026-09-26 新版两路线：[原稿、代码和数据](results/2026-09-26-two-routes/README.md)，[数学阅读版](../history/submissions/2026-09-26/RODRIGUES_TWO_ROUTES_READABLE.md)。17 个 ZIP 条目通过路径、CRC、大小和全项 SHA-256 检查，独立报告与包内报告逐字节一致。隔离副本运行精确验证器通过 258425 项断言，代数分支结果与归档 JSON 相同；数值验证器通过，归档比较仅见计时及最大约 $1.4\times10^{-13}$ 的浮点误差差别。本机 NumPy 2.4.6 与原清单的 2.3.5 不同，故不声称数值 JSON 逐字节一致。验证器会写入 results，复算须先复制解包目录。所有检查只验证有限实现及数据，不审定全阶证明。

2026-09-26 两轮复算：[一般偶分母 Rodrigues 解包材料](results/2026-09-26-rodrigues/README.md)与[$M=8$ 旧核局部材料](results/2026-09-26-m8-local/README.md)。两 ZIP 全项哈希、大小、CRC 和报告字节一致；在隔离副本运行 M=8 验证器通过 120086 项断言，Rodrigues 精确验证器通过 3361 项断言，高精度嵌入检查与渐近诊断的 JSON 与归档语义一致（计时、环境和排版字节不要求相同）。运行验证脚本需要先解包；清单受控文件保留原字节，ZIP 只登记历史 SHA-256，不作为复算入口。两包脚本会写回各自的 JSON 结果，复算时应先复制对应解包目录到独立临时目录，再运行 M=8 的 `py -3.12 verify.py --max-n 101`，以及 Rodrigues 的 `py -3.12 verify_exact.py`、`py -3.12 check_numerics.py`、`py -3.12 probe_asymptotics.py`；不要在清单受控目录直接运行。有限验证不证明无限阶分母极限。

# 后续数值实验
2026-09-25 [一般分母 Legendre 包](results/2026-09-25-general-legendre/lobachevsky_general_N/README.md)：原 ZIP 的 16 项 SHA-256 清单匹配，独立正文与包内一致。两份验证器在独立副本以 Python 3.12、SymPy 1.14 通过：22 项母函数系数、26 组 Frobenius/有限基、288 条实际分母记录、24 项 Smith 枚举、65 份有理误差证书及 3 项解析映射检查。它们不证明全阶定理或主猜想。

2026-09-25 [一般分母公因子包](results/2026-09-25-general-gcd/lobachevsky_gcd_completion/README.md)：原 ZIP 的 11 项清单匹配，独立正文与包内一致。独立副本验证器通过 93 份全局记录、3985 项大素数模平方检查与 1689 项含归一化素数的全层局部检查。所测整数方向并非假定的真实周期关系；有限记录不建立求和后约消的无限阶指数下界。
2026-09-25 [特殊分母技术包](results/2026-09-25-lobachevsky-attempt/lobachevsky_attempt/README.md)：原 ZIP 的 13 项 SHA-256 清单匹配，独立原稿与包内正文一致；在独立副本运行 verify_math.py 返回 140 个精确分母理想实例及有限核验通过。此包主要检验特殊分母的方法成本，不能当作一般 $N$ 主猜想证明；[原 Rodrigues 主稿](../archive/rodrigues/MAIN.md)另列无限阶缺口。

2026-09-25 [调节子审计包](results/2026-09-25-regulator-audit/)与[修复包](results/2026-09-25-regulator-repair/)分别保留两轮原始材料。审计 ZIP 只有 3 项、没有清单；修复 ZIP 17 项清单已核对，三份验证器在独立副本通过。它们检验的是实关系到局部固定幂下降的候选桥梁，未证明该桥梁。

2026-09-25 [核心攻坚证书包](results/2026-09-25-core-attack/README.md)：两版原 ZIP 的 CRC 与各自 SHA-256 清单均通过，v2 的 13 项清单受控文件保持原字节；v2 沿用首包主报告与证书，仅增加续审、更新 README。独立副本在 Python 3.10.11、SymPy 1.14.0 运行三份验证器，通过 15 个有理格模型、15 个 Frobenius 实例、3 个已知关系对照、19 个有限半周期基、4 个例外角色和 13 个相关极限对照。重算 JSON 的数据与原包完全一致，字节差异仅为 Windows CRLF 换行。全阶定理仍属提交稿，证明缺口见[当时的阶段记录](../archive/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)。

2026-09-24 [角色调节子算术包](results/2026-09-24-regulator-arithmetic/README.md)：原 ZIP 的 11 项清单 SHA-256 匹配；独立副本运行验证器通过 15 组有限素数检测、42 行分裂素数数据、35 个奇表示对照与 5 组余切秩检查。85 位渐近数值仅作诊断。主猜想的实单射步骤仍未证明，见[当时的阶段记录](../archive/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)。

2026-09-24 新增[误差斜率包](results/2026-09-24-cyclotomic-slope/README.md)与[一般分母正滤波包](results/2026-09-24-global-chebyshev/README.md)。原 ZIP 清单分别 39 项、73 项匹配；独立副本复核斜率包 19 个模型、15 份 Bernstein 证书、10 份二幂证书，以及正滤波包 57 个模型和 7 组偶部分对照。全阶证明见[当时的阶段记录](../archive/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)及两份原报告；有限复核不证明 Milnor B。

2026-09-24 一般 N 圆分路线：[完整原稿与 20 份有限证书](results/2026-09-24-global-cyclotomic/README.md)。原 ZIP 的 33 项清单哈希全部匹配；独立暂存副本运行 verify_results.py 通过。结构证明、满维判据与无限阶缺口见[当时的阶段记录](../archive/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)。

2026-09-24 Route 2 新成果包：[卷积／Schur 结构与有限证书](results/2026-09-24-n12-route2-structural/README.md)；[无逆矩阵续推与有限证书](results/2026-09-24-n12-inverse-free-recurrence/README.md)。两包清单分别 25 项、18 项，原始提取物全部通过 SHA-256；在独立暂存副本运行三个标准库验证命令通过。全阶推导、条件性收尾及未解决的整数最小值逃逸见[完整论证稿](../archive/n12/N12_PROOF_WITH_GAP.md)。有限验证不构成 N=12 证明。

2026-09-24 C–Type-I 嫁接成果包已落盘：[原报告与有限证书](results/2026-09-24-n12-c-typei-graft/README.md)；全阶局部结论、34 个有限失败候选与剩余实数端阻塞见[最新整理](../history/docs/N12_C_TYPEI_GRAFT_RESULTS_2026-09-24.md)。本机只读运行包内 verify_delivery.py 通过；没有重跑全量指数扫描或独立审完全阶证明。

2026-09-24 最后阻塞成果包已落盘：[原报告、脚本和证书](results/2026-09-24-n12-final-blocker/README.md)；状态及剩余证明义务见[最新整理](../history/docs/N12_FINAL_BLOCKER_RESULTS_2026-09-24.md)。本机只读运行了包内 verify_delivery.py，已保存十个有限形式的精确断言通过；未独立审完全阶证明，也未重跑格搜索。

2026-09-23 A–D 之后的联合 Type-I 成果包已落盘：[原报告与可复现材料](results/2026-09-23-n12-joint/README.md)；数学状态及最后阻塞见[联合攻关整理](../history/docs/N12_JOINT_ATTACK_FINAL_BLOCKER_2026-09-23.md)。d≤24 有完整辅助向量，d=32 只有恢复摘要、没有完整辅助向量；本次整合未重跑搜索。

2026-09-23 A–D 四线成果包已分别落盘：[A](results/2026-09-23-n12-A/README.md)、[B](results/2026-09-23-n12-B/README.md)、[C](results/2026-09-23-n12-C/README.md)、[D](results/2026-09-23-n12-D/README.md)。独立正文与包内正文一致，清单哈希已核对；数学结论和下一阶段阻塞点见[四线汇总](../history/docs/N12_RESULTS_AND_NEXT_BLOCKERS_2026-09-23.md)。本次未重跑完整实验。

2026-09-23 新增三组原始复现材料：[证明推进](results/2026-09-23-progress/README.md)、[跨领域笔记](results/2026-09-23-crossfield/README.md)、[续推](results/2026-09-23-continuation/README.md)。提交者的运行报告与本地独立复核须区分。



2026-09-22 已接收并复核一组精确形式秩与高精度数值结果，见 [研究方向计算记录](results/2026-09-22-research-directions/README.md)。该组计算未运行 PSLQ，也不构成 Milnor 猜想的证明。下文仍作为后续实验规范。

建议使用 Python + mpmath 或 SageMath，先从一个脚本开始。每次运行保留以下信息：

| 项目 | 必须记录的内容 |
|---|---|
| 对象 | $N$、指标集合、是否加入 $1$ 或其他常数、已消去关系 |
| 数值 | 计算公式、十进制精度、独立交叉校验方式 |
| 搜索 | 算法、容差、整数系数界、迭代/步数限制 |
| 输出 | 候选整数向量、残差、增精度复核结果 |
| 环境 | 解释器和依赖版本、脚本版本、时间 |

至少检查 $\Lambda(\pi/4)=G/2$、$\Lambda(\pi/3)=\sqrt3 L(2,\chi_{-3})/4$、奇性、周期性和分布关系。基础测试应验证数学契约，而不是照抄实现。

结果写入 `results/日期-实验名/`；目录重名时使用后缀，保留旧结果。未发现关系必须同时写明搜索界，不能表述为“已证明线性无关”。

2026-09-24 圆分算术与正规性续稿：[35 份有限证书与验证器](results/2026-09-24-cyclotomic-arithmetic/README.md)。63 项原清单匹配；独立副本运行 Python 3.12 验证器，返回 ALL 35 PASS。固定余量正规性的全阶证明见[原报告](../history/submissions/2026-09-24/ARITHMETIC_AND_NORMALITY_ZH.md)；该验证器只复核有限模型，不判定主猜想。

## 原固定解析证书的独立审定

[2026-09-30 解析证书报告](results/2026-09-30-analytic-certificate/REPORT_ZH.md)给出原证书的正首项、准确预算、任意固定阶有理区间与下一阶修正。650项精确有理与160项高精度断言通过，独立复核另检查840个精确移位比值。新目录的验证器只向标准输出写JSON，不覆盖冻结结果。有限测试仅诊断实现；全阶结论依据正文推导。

同轮在Python 3.12.14、SymPy 1.14.0重跑既有算法整合验证器，全部断言通过，摘要与原冻结文件只有Python版本字段不同。原冻结文件未修改。

## 全素数、Frobenius与规范提升审定

- [全素数分拆](results/2026-09-30-global-arithmetic-audit/README.md)：120配置、3578项精确算术断言，另138项稳定子恒等式检查；不声称算法识别所有最小子域
- [Frobenius分母](results/2026-09-30-frobenius-denominators/README.md)：49个有理方向模型、341420项局部指数检查；8个代数方向模型、30682项检查，后者经独立隔离复跑一致
- [分布与提升](results/2026-09-30-distribution-audit/README.md)：历史形式基证明复核；12880项奇性与5834项素数分布关系；40组光滑提升1854频率；42组任意倍数3596频率、10个双尺度及4个多尺度完整和

上述有限回归只核验实现。全阶结论来自自足证明；主猜想与新构造净预算仍未证明。
