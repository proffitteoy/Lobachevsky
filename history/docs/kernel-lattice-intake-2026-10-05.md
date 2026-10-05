# 公共行核格与块递推：接入、复算及边界

接入前项目基线为 `57073babe99129350e72eed95d9c0a4e9d0f4d26`；继承的数学基线仍为 `995355a9c74885918bfaeea7ea8a495dbc952b1f`。一般主猜想及 N12 完整无关性仍未证明。[完整阅读版](../../research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)保留全部数学正文；当前结果进入[Mellin 方法页](../../research/routes/mellin-constructions.md#kernel-lattice-boundary)、[证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion)、[方法总览](../../research/methods-overview.md)与[推进接口](../../docs/research-main-direction-action.md#saturated-fusion-interface)。MAIN 仅补导航，数学正文、BLOCKER 和用户原稿保持。

## 对同一原商补齐了什么

| 输出 | 本批核对 | 使用边界 |
|---|---|---|
| 公共行饱和核与行商对偶 | 局部补核基的行列式理想身份；一般数域用局部基或伪基 | 核格不直接等于行饱和商；域上可逆不保证整性或低高度 |
| 真实整数核、整基和约化 | 12／26个最大子式 gcd=1，平方根作用平方为3I，双向生成式、换基范数绝对值1 | 默认验收交付的 HNF、O 基和约化证书，未从零再生成 |
| 1×1、2×2边界矩阵与全部有限处分母 | 原 K 标量交叉相乘，边界理想与旧真实分母一致 | 公共行因子属于原完整 gcd，不能重复扣账；完整商仍为 $b_+b_-/4$ |
| 固定原条带坐标的基高度下界 | 完整 Gram 与整数幂严格比较，任意整基至少1509／843位，交付约化基1510／844位 | 只用于固定旧实例和原坐标，不外推全阶或任意环境换基 |
| 原内部的逐块递推 | 无限 Jacobi 路径投影、主元支持、末端行列式分解及同商 Schur 表示 | 块阶数固定而块大小增长，N12 末端为96n+56，状态至多2wd；末端大素数费用仍须控制 |
| 四个有限域分支的原对象交叉检查 | 每分支3249个投影、361→152维 determinant 身份和1083个原源坐标 | 没有重构 K 上152维全部有理条目，不能登记为完整分母测量 |

维护者内部审读核对了饱和模与对偶的关系、局部理想分解、范数 Euclidean 舍入界、双向生成式的整基含义、Hadamard 高度比较、保留截断的 Jacobi 路径、推进符号与末端 Schur 身份。全阶身份来自提交正文的证明；本机复算只检查所交付的固定实例证书，不是外部独立数学审稿。

固定数值对象继续为旧 $n=1,d=19,q=(1,-2),S=S_0+3D$；一般可能关系规范 $S_0+4QD$ 的费用不与它混用。公共行最大子式理想范数由正文身份、已验收原 determinant 和实际边界理想恢复，没有穷举公共行全部子式。两块公共行与剩余边界共同理想均不含 $p>45$ 因子；保留的大素数费用分别为6908.288293683455和7676.919606057626，总14585.207899741081。原真实分母没有减少；该结论不排除无限获胜子列。

原稿“上一条答复的三点修正”属于原作者此前对话，本仓库没有将这些错误接法登记为已证结论。阅读说明明确区分了这段来源和本机维护判断。

## 原件、来源与覆盖

本批保存27份新原件：完整报告、包说明、来源、SHA清单、提交者收据、Python验收器与包装器、C++构造器、HNF及整基／约化证书、七份结果和环境要求。证明全文、完整基和变换、饱和子式、Gram整数及实际边界值是可核查证据，不能只留摘要。11项 `input/` 原件按逐字节相同的旧路径复用：

| 输入 | 正式保存位置 |
|---|---|
| `minus.det`、`plus.det` | `research/routes/core-arithmetic-20261005/` |
| 两份 `*.solution` | `research/routes/continuation-20261005/` |
| 两块 `*.row-base`、`*.row-replacement`、`*.shell-solution` 和 `strip_results.json` | `research/routes/strip-reduction-20261005/` |

全部38个 ZIP 文件成员经安全路径、CRC、大小和字节校验；37项 SHA 清单、11项来源输入哈希通过。清单没有列自身，但该文件也由 ZIP 原字节与正式映射覆盖。根独立报告与包内报告逐字节一致，完整映射见[本机接入收据](../../research/routes/kernel-lattice-20261005/INTAKE_REPLAY.json)。本次只核验新增包及明确依赖，没有声称完成全历史递归去重审计。

| 根输入 | SHA-256 |
|---|---|
| REPORT_ZH(20261005-113952).md | `627ee81ee7a46284c5b084b14f7dd7358ddd9fd60bed2be77aaeccc47a1694ca` |
| Lobachevsky_kernel_lattice_20261005.zip | `e8fb3a7c96fef6e8de2ee67f36a9899ee6ffcb288071fa60cfedf52d0490124c` |

原件通过 `.gitattributes` 的 `-text` 保持指纹。阅读副本规范18组展示公式，数学内容逐组保持；维护者说明、稳定锚点与导航单独添加。冻结原稿、源码、结果和清单没有改写。

<a id="replay-layout"></a>

## 不依赖原 ZIP 的复算布局

正式目录通过收据复用旧输入，直接运行原包 README 命令前须在项目外恢复 `input/` 布局。不要在冻结目录运行会覆盖结果的程序。以下命令从仓库根目录执行：

```powershell
$repoRoot = (Resolve-Path '.').Path
$replayRoot = Join-Path $env:TEMP ('lobachevsky-kernel-' + [guid]::NewGuid())
$receipt = Get-Content -LiteralPath 'research/routes/kernel-lattice-20261005/INTAKE_REPLAY.json' -Raw | ConvertFrom-Json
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
py -3.12 -B (Join-Path $replayRoot 'reproduce.py')
if ($LASTEXITCODE -ne 0) { throw 'kernel verification failed' }
```

默认包装器在副本 `recomputed/` 内重新验收核、整基、约化基和递推，再比较七份 JSON 中不含 log 的字段。维护者另比较了全部3477个精确叶字段和18项展示浮点，浮点绝对容差 $10^{-9}$，本次实际差为0。不能仅凭包装器略去的显示值作新的验收声明。不要启用 `-O`，原程序使用断言验收。

本机为 Python 3.12.0rc3、SymPy 1.14.0、NumPy 2.4.6；原作者记录为 Python 3.13.5、SymPy 1.14.0、NumPy 2.3.5。本机 NumPy 不符合原包 `numpy==2.3.5` 的严格版本要求，实际环境和通过范围已写入收据，没有安装或修改全局依赖。所有输入及冻结证书在两次验收后哈希不变。

维护者另从正式映射恢复新的完整项目外目录，不读取根 ZIP，再次执行默认包装器；退出0，七份完整结果与首次复算一致。原 ZIP 删除后，保留证据仍足以恢复默认验收布局。

## 基构造和末端重建尚未完成的部分

默认路径从交付 HNF 恢复整数核，以整数坐标、核方程、完整子式 gcd=1 和平方根稳定性验收；再用交付整基双向生成式及单位换基验收 O 基和约化基。它不重新运行 C++ HNF、Euclidean 求基或全部约化过程。[原提交者收据](../../research/routes/kernel-lattice-20261005/VERIFICATION_RECEIPT.json)记录其另一次 `--rebuild` 完成 HNF 和 O 基后，在 plus 约化阶段达到执行限额，随后默认验收再次通过；本机没有把该中止登记为完整从零重建。

已有 g++ 缺少 GMP 开发头文件的限制由[前轮记录](core-arithmetic-intake-2026-10-05.md)保留。本机使用已有 Python 环境验收证书，没有安装 GMP或重复已知失败。本批也没有重复前轮已验收的原内部大整数 determinant。

递推检查采用1009的149／860和1069的317／752四个平方根分支，精确模比较通过。原源坐标来自既有精确有理解的模约化，未重新求解 K 上末端矩阵。全阶主元支持身份仍依正文推导；末端 determinant、实际共同理想、小素数、原清分母和边界因子全部继续收费。固定基高度、固定阶费用或粗上界超过门槛都不证明路线失败。

## 当前阅读层和重复输入退役

本批通过覆盖、两次默认证书验收、公式正文与旧锚点保持、受影响链接及保护文件核对后，退役重复根报告和根 ZIP；必要原件、复用输入、来源与核验结果留在正式路径。自己创建的完整重放／恢复副本和一次性辅助脚本在核验结果安全写入后清理，避免留下重复研究容器。

Stacks Project 0AUW、DLMF §18.9 和 SymPy 文档在[原稿来源](../../research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md#sources)定位；行列式理想与递推是本稿的直接推导。维护者没有新增外部全文审读、引用数据库条目、浏览器视觉核验或独立优先权调查。本轮仅本地接入，未提交、推送或改动暂存区。

