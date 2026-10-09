# 自然周期矩阵、Hankel 压缩与穿孔插值：两轮接入

接入日期：2026-10-09。接入前 HEAD：`de37a1857e38ab31888d34aa87d8ce3d181a1261`。使用 `math-research-solve` 保存研究对象和证据边界，`technical-doc-writer` 维护现行入口、完整阅读稿及来源说明，`markdown-math-format` 验收公式分隔符。维护者作内部审读与本机有限复算，不称外部独立审稿。

**主猜想仍未证明。** [MAIN](../../proof/MAIN.md)、[BLOCKER](../../proof/BLOCKER.md)与用户[原稿](../../猜想命题.md)字节保持。新增结论进入[现行证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur)、[方法总览](../../research/methods-overview.md)、[推进接口](../../docs/research-main-direction-action.md#natural-schur-interface)、[证据目录](../../research/structural-period/README.md#schur-hankel-index)，本页保存本次接入过程和验收范围。

## 选择、原件与完整阅读版

| 输入 | 正式位置 | 所保留的内容 |
|---|---|---|
| `lobachevsky_five_routes_20261009.zip`、`REPORT_ZH(20261009-015500).md` | [五路线目录](../../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md) | 完整推导、原检查程序、最终局部分支、来源和SHA清单，共5份 |
| `lobachevsky_deepening_20261009.zip`、`REPORT_ZH(20261009-114606).md` | [深入检验目录](../../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md) | 完整推导、6份算法及依赖、228例最终矩阵算术、2194分支、二重约消、环境和来源，共21份 |

26个成员全部有用途：证明全文、固定算法、最终结论所需证书或来源元数据。`extended_scan.json` 虽支持断点续跑，实际包含完成的78个混合方向算例，属于保留的最终结果，不作为缓存删掉。未重复复制到 experiments。两个根报告分别与包内原稿逐字节一致；ZIP路径、重复成员、符号链接和CRC检查通过，24项原SHA清单均通过。

ZIP SHA-256分别为 `545f3ceb3acb1a40560c1d6569daff12686c10072ab4e7210986d41fdb72ace2`、`559a41fafad643d40408ce3c19c0021956206215cb466a7673401cac59227365`。逐成员字节、哈希、正式路径与包依赖见[唯一收据](../../research/routes/schur-hankel-20261009/INTAKE_REPLAY.json)。第二轮引用的第一轮报告／程序指纹也精确一致。这里只对本批及所引用来源作增量核对，没有全历史递归去重或容器审计结论。

两份 `REPORT_READABLE_ZH.md` 保留完整数学正文、证明和来源，分别含31、44组展示公式。只在定义处显式修正第一稿的 `$u_k$` 为 `$\nu_k$`、第二稿的 `$u=U(pk_0)$` 为 `$\nu=U(pk_0)$`；其余正文不删节。维护说明标注原稿过程与本机验收的区别，补充稳定锚点。原 `REPORT_ZH.md`、代码和证书的字节不改，新增目录设为 Git `-text`，保证后续提交不改证据指纹。

## 数学审读与实际范围

自然矩阵是 $\mathcal M_n=A_n+\xi_qI$，只在指定实嵌入假定 $\xi_q=0$。首活跃 $k_0$ 覆盖全部固定非零整数方向；$U_q(pk)=\nu_p\sigma_pU_q(k)$ 是代数恒等式，不是把原实周期关系共轭。完整局部 Schur 补把首层秩与真实行列式分母连接；秩一／位移递推保留增长的矩阵维数，不是固定维全阶估计。

本机按正文检查块行列式身份、Schur 修正符号、二阶核残量、素数加权积分主系数、压缩族留数与子空间、原周期保持、Smith 分母、各嵌入界及 monodromy 的受限量词。新的二次门槛只约束自然矩阵沿用当前 Gram 证书的接法；它是必要条件，不是充分约消。有限二重约消和无更多观察不能推断无限子列频率。N12 旧十二块非零定理不自动覆盖一般 $M$ 或新压缩族。

第一轮代码另要求 $p>n+\lfloor n/4\rfloor$、$p^2>M(n+\lfloor n/4\rfloor)$，比报告式 (1.2) 更强；枚举本次34方向、4阶的全部合格分裂素数后，确认实际遗漏数为零。单位列滤波有限检验仅是一个方形上双对角矩阵；冗余列池高度约束依正文证明，未声称穷举所有滤波。

有理函数压缩恰为高阶 Legendre 子空间；同空间换基不改变 $\beta$ 和完整证书。归一化新增素数必须保留，截断30外的 $41^2$ 已精确复算。228个样本失败不构成全参数失败定理；没有本族无限子列非零定理。有限代数覆盖的单值化排除只针对低阶对数上的有理运算，不能扩大到无限覆盖、非有理变换或全部 holonomy 方法。路径余项界保留两项积分常数，没有补齐全插值或算术高度。

## 从零重建与证据比较

运行环境：Windows 11，Python `3.12.0rc3`，SymPy `1.14.0`，NumPy `2.4.6`。提交环境为 Linux／Python `3.13.5`／SymPy `1.14.0`／NumPy `2.3.5`，原元数据保留。全部程序先审查读写范围；没有网络写入，可能重写结果的程序只在项目外副本执行。

| 执行 | 本机重建／验收 |
|---|---|
| 第一轮 `checks.py` | 2684项整数圆分商环身份、1044局部分支、144个精确整数det对照；额外赋值1035个0、9个1 |
| `schur_scan.py` | 2194分支，$p\le193$、阶3–73；重新消元／逆矩阵与位移检查；排除1个非单位系数分支 |
| 奇异首层 | 25个全部升至模 $p^5$；额外赋值2169个0、24个1、1个2，无截断未决分支 |
| `double_lift.py` | $M=10,q=(1,-1),n=32,p=181,\zeta\equiv46$；残量$143-10\equiv133$，$v(\det A_{32})=-24$；完整整数代表det另给$\det B_p/p^2\equiv47$ |
| 五次 `explore.py` 与 `extended_scan.py` | 五组各30例、混合方向78例，全228例从零重建；没有复用续跑状态跳过算例 |
| `verify.py` | 10实圆分多项式、350精确评价、24换基、54有限环像枚举、monodromy符号矩阵，以及228非零／证书大于1、152同维比较 |
| 本机 `verify_intake.py` | 26原件指纹、70个完整有理函数部分分式身份，以及归一化$66420$和截断外真实分母范数$1681$ |

原350项实际为210个部分分式在三个有理点的精确评价，加140个正交矩检查，不是350个完整符号恒等式；维护者另外做70个完整约分为零的有限参数检查。一般全参数身份仍依正文留数论证。

10份重建JSON有 **46451个精确叶字段**一致；另有 **772个展示浮点字段**一致，最大绝对差为0。第一轮结果中的Python版本差异单列，未覆盖原件迎合本机版本。小数仅展示净预算、对数与能量，不参与判零和证书比较；本批没有把浮点一致说成区间认证。所有228个辅助数非零且完整证书严格大于1，152个压缩样本比同维基准更差。

所有命令的exit、耗时、选定输出与比较计数保存在收据。比较辅助脚本初次命名为 `inspect.py`，遮蔽Python标准库同名模块；外部脚本改名后重新完成比较及参数枚举，科学程序的上述运行不受影响。首次GitHub blob API获取遇403限流，改用raw文件地址后匹配全部6个冻结Git blob，不把限流登记为来源不存在。

<a id="replay-layout"></a>

## 无 ZIP 恢复与复算布局

完整恢复目录必须位于项目外。本批从正式收据的 `all_archive_members_covered` 映射重建26原件，另恢复维护验收器与收据；恢复时不读取四个根输入。先检查字节和哈希，再在第二份外部运行副本执行，避免改写恢复原件。

```powershell
$projectRoot = 'F:\Lobachevsky 函数值的猜想'
$restoreRoot = 'C:\Users\84025\.codex\visualizations\2026\10\05\01a10b34-14f0-7063-a1da-b103ca78fddc\two-rounds-20261009-replay'
$receiptFile = Join-Path $projectRoot 'research\routes\schur-hankel-20261009\INTAKE_REPLAY.json'
$intake = Get-Content -LiteralPath $receiptFile -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($member in $intake.all_archive_members_covered) {
    $sourceFile = Join-Path $projectRoot $member.project_path
    $targetFile = Join-Path $restoreRoot $member.project_path
    New-Item -ItemType Directory -Path ([IO.Path]::GetDirectoryName($targetFile)) -Force | Out-Null
    Copy-Item -LiteralPath $sourceFile -Destination $targetFile
    if ((Get-FileHash -LiteralPath $targetFile -Algorithm SHA256).Hash.ToLowerInvariant() -ne $member.sha256) {
        throw "恢复指纹不符：$($member.project_path)"
    }
}
foreach ($maintained in @('INTAKE_REPLAY.json', 'verify_intake.py')) {
    $relative = "research\routes\schur-hankel-20261009\$maintained"
    Copy-Item -LiteralPath (Join-Path $projectRoot $relative) -Destination (Join-Path $restoreRoot $relative)
}
```

在恢复目录的 `research/routes/schur-hankel-20261009/` 运行 `py -3.12 -B verify_intake.py`，先验原件哈希。复制为外部运行副本，再分别运行第一目录的 `checks.py` 和第二目录的 `schur_scan.py`、`double_lift.py`、`verify.py`，比较重写JSON的精确字段。本次无ZIP恢复重放这些关键验收；228例已在首次副本全部从零重建，没有再重复昂贵扫描。

要另行完整重建228例，在运行副本将 `extended_scan.json` 移走，再依次运行 `explore.py 8`、`10`、`12`、`14`、`16`，然后 `extended_scan.py`、`verify.py`。直接运行存在最终JSON的 `extended_scan.py` 会跳过完成参数，不能据此声称从零重建。

## 来源、保护与输入退役

六份OpenAI TeX原文件的实际Git blob均与提交来源清单一致，维护者审读范围与具体接口见[文献目录](../../literature/README.md#自然矩阵与压缩插值的来源边界2026-10-09)。Dupont与Li Lai的HTML条目只继承提交者出处，未在本批重新获取全文，未借用其重大主定理。项目原Smith引理与status的blob匹配所列来源，既有Bézout正则化保留原归属。

26项原件指纹、两份阅读稿的546个正文非空行和75组展示公式、旧锚点、全部所查本地链接及保护文件验收通过；从正式映射无ZIP恢复并重放五个关键入口通过。已按用户已有授权删除两份重复根报告和两个ZIP；有用原件继续在正式目录，ZIP容器本身不保留。自建完整项目外副本、源文件下载和辅助脚本也在需要的选定输出进入收据后清理，仅保留小型MRS会话。未暂存、提交或推送。
