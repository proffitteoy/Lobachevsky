# 同一饱和商的条带压缩与 CRT：接入、复算及有限处边界

接入前项目基线为 `1320d39b026e4436124c315852ab747e4f0826d5`；本稿继承的数学基线仍为 `995355a9c74885918bfaeea7ea8a495dbc952b1f`。一般主猜想及 N12 完整无关性仍未证明。现行结果进入[Mellin 方法页](../../research/routes/mellin-constructions.md#strip-compression)、[证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion)、[方法总览](../../research/methods-overview.md)和[预算接口](../../docs/research-main-direction-action.md#saturated-fusion-interface)。[完整阅读版](../../research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)保留全部数学证明；MAIN 仅补导航，数学正文及 BLOCKER 原命题保持。

## 与前一批结果的连接

| 本批贡献 | 同一原对象的身份 | 确切边界 |
|---|---|---|
| $d^2$ 维内部压缩至 $k=2wd-w^2$ | 只消去 $W V_{d-w}$ 的实际未截断列；上边缘未知量与正常余式使用不同条带坐标 | 其余全部截断保留，不假定压缩乘法可交换；低次数解完整重构 |
| 原源商为零与整数末行替换 | $RSB$ 已处于余式条带；原边界块和原辅助数保持；两张 $k$ 阶整数矩阵共享前 $k-s$ 行 | 保留 $(-\beta/L)^s$、固定首系数清分母及全部小素数；表示转换没有制造共同因子 |
| cutoff 外真正共同理想保持 | 在显示分母及固定首系数／源系数坏集之外，变换局部整可逆 | 所有大素数费用继续保留；小素数用完整理想公式，不将普通域上的可逆变换当成整可逆 |
| 有限矩形 CRT | $D,S$ 互素，映射单射，余维 $2\deg D\deg S$；长对角线使用固定 CRT，短角落保持原坐标 | N12 必须保留32个相容条件、全部 $S$ 方程；平方坐标变换的线性费用不控制原内部费用 |

两种 N12 正则化继续分别核算：固定精算使用旧 $q=(1,-2),S=S_0+3D$，一般可能关系规范使用 $S=S_0+4QD$。条带变换严格保持各自辅助数，既有非零性、全嵌入界和双变量解析证书可用于同一原数；不能把一个方向的分母借给另一正则化。上一轮的小素数正质量／大素数共同理想必要门槛及非零截断缺陷仍然有效。

本次维护者内部审读核对了除法次数范围、右端的零商、Schur 重构、整数化因子与行替换负号、局部整可逆范围，以及 CRT 的角落余维和固定坏集。全阶结论来自提交正文的证明，本机有限复算只核验原固定实例；没有外部独立数学审稿。

## 必要原件与来源覆盖

本批保存17份新原件：完整报告、说明、来源、SHA清单、两个程序、两个完整结果、八份条带／行替换矩阵与解，以及本批 requirements。完整数学证明须保留；实际整数矩阵对、条带解和程序共同提供可检查的原有限证书。50项继承输入按前一批收据精确映射到已有文件，避免永久复制嵌套 input。必要输入、原矩阵／解、两个已验收原det及所有旧证据的原字节保持。

全部67个 ZIP 文件成员经安全路径、CRC、大小和字节核对；65项 SHA 清单通过。清单未列本层及继承层的两份 SHA256SUMS，它们也分别由 ZIP 字节与项目映射覆盖。来源记录的49份继承原件哈希全部通过；所引旧连续 Schur 稿以995355a的实际 Git blob核对。完整映射见[接入收据](../../research/routes/strip-reduction-20261005/INTAKE_REPLAY.json)。ZIP顶层目录单列为 `archive_root_prefix`，`archive_path` 相对此目录。

| 输入 | SHA-256 |
|---|---|
| 根报告与包内 REPORT_ZH.md | `349b89b7484a66ef442543d5dcfc029eb37ef03048a235033dcfc1456122d799` |
| Lobachevsky_strip_reduction_20261005.zip | `e52b7dfce5bcef427c35c587b074fc0c96833cadd7bb7a5a6cf3434287fcb655` |

本批 requirements 为 NumPy≥1.24、SymPy≥1.12，和旧 requirements 内容不同，作为新原件保留。继承代码还使用已有 mpmath。原件通过 `.gitattributes` 的 `-text` 保持指纹；阅读版的38组展示公式和1组行内公式已统一分隔符，数学正文逐组核对。

<a id="replay-layout"></a>

## 无需原 ZIP 的完整重放布局

两个程序依赖完整的 `input/Lobachevsky_core_arithmetic_20261005/`，其中还有此前两批输入。运行前按收据恢复到新的项目外目录；不要在冻结目录执行会覆盖结果的程序。在仓库根目录运行：

```powershell
$repoRoot = (Resolve-Path '.').Path
$replayRoot = Join-Path $env:TEMP ('lobachevsky-strip-' + [guid]::NewGuid())
$receipt = Get-Content -LiteralPath 'research/routes/strip-reduction-20261005/INTAKE_REPLAY.json' -Raw | ConvertFrom-Json
New-Item -ItemType Directory -Path $replayRoot | Out-Null
foreach ($entry in $receipt.all_archive_members_covered) {
    $source = Join-Path $repoRoot $entry.project_path
    $target = Join-Path $replayRoot $entry.archive_path
    New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
    Copy-Item -LiteralPath $source -Destination $target
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256) {
        throw ('Hash mismatch: ' + $entry.archive_path)
    }
}
py -3.12 -B (Join-Path $replayRoot 'strip_compression.py')
if ($LASTEXITCODE -ne 0) { throw 'strip verification failed' }
py -3.12 -B (Join-Path $replayRoot 'crt_structure.py')
if ($LASTEXITCODE -ne 0) { throw 'CRT verification failed' }
```

本机 Python 3.12.0rc3、NumPy 2.4.6、SymPy 1.14.0、mpmath 1.3.0；提交者记录为 Python 3.13.5、NumPy 2.3.5、SymPy 1.14.0。使用已有环境，未安装或改动全局依赖。不要启用 `-O`，CRT 原程序使用断言验收。

本机另从正式项目路径按上述映射恢复了新的完整运行目录，不读取原 ZIP，并重放两个程序；退出码均为0，两个完整输出与首次复算一致，继承输入字节保持。原 ZIP 删除后仍可由保留证据恢复相同布局。

## 本机实际核验及行列式边界

`strip_compression.py` 与 `crt_structure.py` 均退出0。两份结果 JSON 的全部精确字段一致；展示浮点按绝对差 $10^{-9}$ 核对。八份矩阵／解的整数token逐项一致，整份文本仅有 LF／CRLF 换行差别；程序内嵌的输出哈希因此不同，冻结哈希与本机哈希均记录在收据中，没有改写原文件或清单来消除差异。

| 实际检查 | 结果 |
|---|---|
| 条带方程与全部低次数解重构 | 1102个整数等式成立 |
| 原解直接代入原完整矩阵 | 另1102个整数等式成立 |
| 两块整数条带与行替换 | 190→124、171→116；共同前缀分别122行和115行，末行替换2行和1行 |
| 新条带、带边界、行替换及行基矩阵 | 3个安全素数、每个2个分支、2块、4类矩阵，共48项直接 determinant 交叉检查 |
| 原两块和完整商 | 本原整数表示与真实分母逐项相同；完整商仍为 $b_+b_-/4$ |
| cutoff45外费用 | 两块及完整商共同理想范数仍为1；完整分母费用对数14585.207899741081 |
| CRT 身份与实际复合秩 | 全参数多项式恒等式通过；124→70+70、116→66+66满列秩，余维各16；全部源身份通过 |
| 固定 CRT 矩阵及逆 | $8\times8$，det=$64/9$，分母只含2、3 |

本批新矩阵的完整 determinant 整数对由全阶行列式身份、原精确det与精确 Schur 值恢复，再以直接模素数消元核对。它们没有重新进行独立的完整 Bareiss 大整数行列式计算。原det及相同矩阵已由[前轮全量验证器](../../research/routes/core-arithmetic-20261005/verify_determinants.py)通过3,887,970次整数整除验收；本次先核对其原件哈希并复用该结果，没有重复昂贵计算。辅助数身份还由全部精确整数等式独立验收，不依赖浮点残差。

## 当前停点与清理

新表示保留所有原分母和真正共同理想，未获得额外大素数抵扣，也未改善已证全阶分母上界。原固定完整分母范数仍有6467位，净证书仍大于1。全阶 CRT 的线性附加费用只属于该坐标变化，不能冒充原内部的线性分母界；删除 $S$ 方程或角落约束须重新核对辅助数身份与全部新费用。原 MAIN／BLOCKER 的无限子列任务保持。

在67项覆盖、哈希、重放及阅读层核验完成后，重复根报告 `REPORT_ZH(20261005-110327).md` 与根 ZIP 退役；必要原件、原输入映射、来源与本次核验结果留在正式路径。临时重放和恢复副本在结果写入收据后清理。用户原稿及已有证据保持。

原作者只查阅 Ariznabarreta–Mañas 的摘要，未援引未审正文定理；条带消元、行替换及矩形 CRT 的证明在本稿中，不宣称外部论文归属或文献优先权。本次没有新增外部全文审读或引用数据库条目。校验限于本批阅读页及其依赖，没有全历史审计或浏览器视觉核验；本轮仅本地改动，未提交或推送。
