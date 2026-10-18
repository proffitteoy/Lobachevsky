# 本地新增研究的阅读层整理

日期：2026-10-18；接收时HEAD为 `659c36883c6c711a5364773a73490bda8a439524`。用户明确这些材料已在本地运行，本次只整理，不重新执行研究程序。本批使用 `math-research-solve` 维护对象／证据／发展关系，`technical-doc-writer` 整理阅读入口，`markdown-math-format` 规范派生阅读版的公式分隔符。

**主猜想仍未证明。** 唯一主链[MAIN](../../proof/MAIN.md)、[BLOCKER](../../proof/BLOCKER.md)和用户原稿均保持字节不变；已有六个入口的本地修改继续保留并纳入整理。没有暂存、提交或推送。

## 从哪些对象继续阅读

| 本地目录 | 完整正文及发展关系 | 原有程序与结果 |
|---|---|---|
| natural-schur-local-20261013 | [完整局部更新](../../research/routes/natural-schur-local-20261013/REPORT_ZH.md)：模首层推进到局部环；核逃逸、持续一维核平方变化保留各自条件 | [check](../../research/routes/natural-schur-local-20261013/check.py)、[25分支／36更新／5重建记录](../../research/routes/natural-schur-local-20261013/result.json) |
| n12-full-certificate-20261013 | [全素数及一至三阶块](../../research/routes/n12-full-certificate-20261013/REPORT_ZH.md) → [统一椭圆核](../../research/routes/n12-full-certificate-20261013/ANALYTIC_KERNEL_ZH.md)；[原复核](../../research/routes/n12-full-certificate-20261013/REVIEW_20261015.md)保留当时范围 | [check](../../research/routes/n12-full-certificate-20261013/check.py)、[冻结结果](../../research/routes/n12-full-certificate-20261013/result.json) |
| dense-zero-hankel-20261013 | [全周期双极点高矩族](../../research/routes/dense-zero-hankel-20261013/REPORT_ZH.md)：周期保持、全处粗整性、mixed-minor及条件非零子列，实处majorant仍须认证 | [check](../../research/routes/dense-zero-hankel-20261013/check.py)、[结果](../../research/routes/dense-zero-hankel-20261013/result.json) |
| dense-budget-20261015 | [平方预算限制及半周期变化](../../research/routes/dense-budget-20261015/REPORT_READABLE_ZH.md)、[原复核](../../research/routes/dense-budget-20261015/REVIEW_20261018.md)；本稿当时缺少的半周期后续输入由下一行补齐 | [check](../../research/routes/dense-budget-20261015/check.py)、[冻结结果](../../research/routes/dense-budget-20261015/result.json) |
| arithmetic-frontier-20261018 | [半周期整体导数](../../research/routes/arithmetic-frontier-20261018/REPORT_ZH.md)及[复核阅读版](../../research/routes/arithmetic-frontier-20261018/REVIEW_20261018_READABLE.md)；另有[四阶块](../../research/routes/arithmetic-frontier-20261018/FOURTH_BLOCK_ZH.md)和[任意阶块复核](../../research/routes/arithmetic-frontier-20261018/GENERAL_BLOCKS_REVIEW_ZH.md) | [导数族check](../../research/routes/arithmetic-frontier-20261018/check.py)、[结果](../../research/routes/arithmetic-frontier-20261018/result.json)、[四阶check](../../research/routes/arithmetic-frontier-20261018/check_fourth_blocks.py)、[四阶证书](../../research/routes/arithmetic-frontier-20261018/fourth_blocks.json) |
| natural-rational-kernel-20261018 | [真实四色核](../../research/routes/natural-rational-kernel-20261018/REPORT_READABLE_ZH.md)及[复核](../../research/routes/natural-rational-kernel-20261018/REVIEW_20261018_READABLE.md) → [任意阶块](../../research/routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md) → [整个逐项绝对值方法限制](../../research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_READABLE_ZH.md)及[共轭补充](../../research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_REVIEW_READABLE_ZH.md) | [四色check](../../research/routes/natural-rational-kernel-20261018/check.py)、[结果](../../research/routes/natural-rational-kernel-20261018/result.json)、[全阶常数check](../../research/routes/natural-rational-kernel-20261018/check_general_blocks.py)、[常数证书](../../research/routes/natural-rational-kernel-20261018/general_blocks_result.json)、[方法check](../../research/routes/natural-rational-kernel-20261018/check_method_limit.py)、[方法证书](../../research/routes/natural-rational-kernel-20261018/method_limit_result.json) |
| coupled-feedback-20261013 | [好／坏节点相位回代](../../research/routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)：新增两对素数全部指数的原局部系数单射，保留未通过对照 | [verify](../../research/routes/coupled-feedback-20261013/verify_feedback.py)、[有理证书](../../research/routes/coupled-feedback-20261013/exact_certificate.json) |
| source-origin-repair-20261013 | [原点修复、原芽算术、有限零判据与半整数交织](../../research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)；[实际92维运输](../../research/routes/source-origin-repair-20261013/UNIFORM_ORBIT_COMPUTATION_ZH.md)尚未完成 | [运输程序](../../research/routes/source-origin-repair-20261013/certify_uniform_source_orbit.py)、[原1024试跑](../../research/routes/source-origin-repair-20261013/uniform-source-partial-d2-1024.json)、[1024 reviewed](../../research/routes/source-origin-repair-20261013/uniform-source-partial-d2-1024-reviewed.json)、[4096 reviewed](../../research/routes/source-origin-repair-20261013/uniform-source-partial-d2-4096-reviewed.json) |
| source-probe-growth-20261013 | [145阶递推、Fourier支撑与顶边条件](../../research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)：候选seed非零及整数消去词仍缺 | [当前程序](../../research/routes/source-probe-growth-20261013/verify_structure.py)、[现存43项结果](../../research/routes/source-probe-growth-20261013/structure_checks_20261018.json) |
| volume-transforms-20261013 | [有限圆分乘积、增长阶滤波、二次幂整化和统一正矩](../../research/routes/volume-transforms-20261013/REPORT_ZH.md)：原稿全部七节保留 | [verify](../../research/routes/volume-transforms-20261013/verify.py)、[初始](../../research/routes/volume-transforms-20261013/results.json)、[算术](../../research/routes/volume-transforms-20261013/arithmetic-results.json)、[滤波](../../research/routes/volume-transforms-20261013/filter-results.json)、[增长阶](../../research/routes/volume-transforms-20261013/growth-results.json) |

## 现行结论与旧记录的关系

N12同一自然矩阵的真实分母下界从 $92/39$ 经四阶 $35/13$ 推进到 $48/13$；这些下界不是反证需要的成本上界。四色核指定实处率 $239/100$ 仍不能获胜；进一步的单色测度与Jensen下界把整个逐项逐点绝对值方法限制为至少 $1/39$ 的净正费用。实际相位抵消和其他辅助对象未被排除，共轭处补充仍只作用于该自然矩阵和可能关系方向。

密集双极点与半周期整体导数各有自己的原周期身份、局部rank cap、整性与非零子列条件。平方预算稿的复核指出当时尚未交付半周期全处界／无限非零；算术前沿后稿实际补齐这些对象的输入，旧复核应按版本阅读。两类现有平方证书的全参数障碍不升级成真实行列式下界或所有构造失败。

source局部回代覆盖 $(11,17),(11,19)$ 的全部指数，$(11,13)$ 保留未通过；局部系数不是原周期零关系。完整返回的非零有理微分原点修复已被限制，原 $a_q$ 的微分操作、统一反射像消去子和探针词另有责任。指定半整数源的 $d=8\to2$ 交织保留同一输出与规范，尚无最终全局B配对证书。

体积乘积的增长阶非零和二次幂整化已作用于同一子族；准确开放接口是原稿式(27)的真实全共轭乘积充分收缩。正Stieltjes矩仍含 $G,\log2$ 两通道；消通道算子及正化必须保留代数位移和满秩周期项，不能直接借用旧Mellin／Rodrigues费用。

<a id="evidence-boundary"></a>

## 现存证据、版本差异与本次检查范围

本批没有复跑13份研究程序、候选扫描、区间运输，也没有安装依赖或发起外部文献重审。文中的“通过”“独立复核”保留原稿与本地运行记录的归属，不声明本次重新验证数学或外部同行审稿。

静态读取52份原件，其中21份Markdown、18份JSON、13份程序，总521965字节；完整路径、当前SHA、已有结果的可解析版本绑定见[静态清单](local-research-organization-2026-10-18.json)。41条绑定中36条与当前文件匹配，5条属于较早版本：

- 两份 reviewed source运输结果绑定的运输脚本SHA与当前脚本不同，均按历史试跑保存；不能自动审定当前脚本。原未修正1024-bit试跑已由原说明排除出严格误差证据。
- 探针43项结构结果绑定的探针脚本、探针稿、原点修复稿均为较早字节。当前稿称47项并链接 `structure_checks_20261018_v2.json`，该文件未提供；不把现存43项改名当作v2，不补造另外4项，也不由此宣布理论结论错误。阅读版将该链接改到实际43项文件并明确版本说明。
- 三份 source运输JSON的状态都是 `INCOMPLETE_TRANSPORT`，包括4096-bit结果；局部尾界及部分步骤不是最终B标量非零证书，不能登记为已判定 $L_{16}\varphi_B$。

其余结果的严格整数／有理比较、内部复核和普通高精度诊断分别沿用原标签。体积的80位普通高精度结果没有外向舍入，不改称区间证据。N12／高矩及自然局部Schur的有限验收不承担稿中一般量词。

## 阅读版、链接与原件保护

原有报告已经规范可读时直接链接；仅8份确有公式排版问题的稿件，加1份需说明证据链接版本的探针稿，生成9份完整阅读版。每份开头标记原件、维护范围及未复跑；正文、证明、公式、代码块和原复核陈述保留。阅读层中的相互引用指向相应阅读版，原路径及原SHA不改。

原格式检查器将N12矩阵的合法 `\\[2mm]` 行间距误判为旧数学分隔符。本次仅在外部检查副本给检测添加“前面不是反斜杠”的条件；全局skill不改，公式也不改。阅读版只拆开明确位于行首／行尾的 `$$`，去掉分隔符缩进并补空行，最终再次验收；不是改写数学内容。

52份原件和主证明、缺口、用户原稿及Git index均在整理前后比对SHA。新目录增加 `-text`，保持将来提交的证据字节；相同来源没有另存结果副本或生成新ZIP。导航同时检查旧锚点、当前链接和阅读版内容完整性；最终计数以静态清单为准。

现行入口按对象维护，原入口中的逐条带日期状态移至下面保留。用户已有的六个主入口修改没有被重置；本批无根输入需要删除。外部准备脚本和入口备份在验收后清理，只留下小型工作会话记录。

## 原入口的逐条状态记录

以下是整理前入口中的原有逐条说明，保留其时态和“已核验”归属；其中47项与现存43项的区别以上文版本说明为准。本次归档不等于再次执行其计算。

来自 `README.md`：

2026-10-18：[完整 source 返回的原点修复限制](../../research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)证明，对 $f=\operatorname{restore}(Ev_a)$ 的有理微分输出，原点单值必导致输出为零；该稿 §§6.1–6.3 转向原 $a_q$，给出固定微分算子的 Taylor 分母控制及全反射像的代数 Frobenius 输入，统一方案的 $L_{16}\varphi_B\ne0$ 仍待判定。[双绕行探针](../../research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)建立145阶递推及 Fourier 支撑增长界，实际连接系数非零与算术收尾仍未解决。均为本地研究结果，主猜想保持未证。

来自 `README.md`：

2026-10-13：[完整分布耦合的相位回代工作稿](../../research/routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)新增 $(11,17)$、$(11,19)$ 两对素数的全部指数家族局部单射性，附精确程序和有理余量证书；$(11,13)$ 仍未覆盖。结果属于原 source 局部系数，尚未接通原周期无关性证明。

来自 `research/status.md`：

自然矩阵续推：2026-10-18；N12 任意阶局部块非零已给真实分母下界 $48/13$，四色核实处率 $239/100$ 仍不足。半周期整体导数族的全处界、明确无限非零子列及平方证书障碍已补齐。显式测度进一步证明[整个逐项逐点绝对值核方法](../../research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_READABLE_ZH.md)仍有至少 $1/39$ 的净正费用；只继续优化其能量常数不能收尾。主猜想未证，详见下表与方法入口。

来自 `research/status.md`：

体积路线于 2026-10-18 核验：[增长阶非零定理与二次幂整化](../../research/routes/volume-transforms-20261013/REPORT_ZH.md)已作用于同一个辅助数。位移规则的精确检查、80 组余项诊断、36 组符号诊断和12组二次幂全部有限赋值检查通过；全部实共轭尚无获胜估计，主猜想保持未证。

来自 `research/status.md`：

2026-10-13 的[完整分布耦合相位回代](../../research/routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)给出本地全指数推导及精确核验：新增 $M=2^e11^a17^b$、$M=2^e11^a19^b$（$e,a,b\ge1$）的原局部 $T_M$ 有理单射性，量化判据分别约0.9383022221、0.8916005005，严格有理余量均为正。$p<r,p\ge11$ 的双素数范围现剩 $(11,13)$ 未覆盖；其他小素因子范围及全局 source 配对仍开放。此工作稿尚无外部独立数学审稿，不改变原周期猜想状态。

来自 `research/status.md`：

2026-10-18 的 source 续研保留[完整返回的差分重构与修复限制](../../research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)：对 $f=\operatorname{restore}(Ev_a)$，任何 $R\in\mathbb C(z)[\partial_z]$ 若使 $Rf$ 原点单值，则 $Rf=0$，因此该对象不能经这种操作得到非零算术 Taylor 芽。该稿 §§6.1–6.3 已给原 $a_q$ 的固定微分操作及 Taylor 分母控制、全反射像的代数 Frobenius 输入；尚未计算最小共同消去子 $L_{16}$ 或判定 $L_{16}\varphi_B\ne0$，输出非零与全局预算也未补齐。[双绕行探针](../../research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)的完整谱给出145阶递推、支撑增长斜率一上界及次数至多5的候选顶边多项式；实际初始连接系数、顶边非零和整数消去词仍未评价。47项精确结构检查（含既有188维连接的残基核验）与本会话数学交叉核对不替代这些缺失输入，也不证明主猜想。

