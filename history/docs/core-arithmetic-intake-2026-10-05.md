# 饱和商核心算术：2026-10-05 接入、复算与边界

接入前项目基线为 `a3ad423a0effd5605406fdc253aa9de6959f8678`；新稿的继承数学基线仍为 `995355a9c74885918bfaeea7ea8a495dbc952b1f` 及此前两批研究包。一般主猜想与 N=12 完整无关性仍未证明。当前结论按对象进入[Mellin 方法页](../../research/routes/mellin-constructions.md#saturated-arithmetic-mass)、[证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion)、[方法总览](../../research/methods-overview.md)及[推进接口](../../docs/research-main-direction-action.md#saturated-fusion-interface)。[完整阅读版](../../research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md)保留全部证明；MAIN 只更新导航，数学正文和 BLOCKER 原命题保持。

## 本批贡献与旧对象的连接

| 贡献 | 原对象和推导链 | 范围及确切停点 |
|---|---|---|
| 同饱和商全阶二次质量必要条件 | 原域、固定方向、原 $\Gamma/\Delta$；真实内部与 Hilbert 左归一化的负 Smith 两层、Gram 下界、乘积公式及普通素数定理 | 保留小素数正层 $P_n$ 与大素数共同理想 $G_n$；不倒读为分母下界或充分约消，不搬给原 M-step 三次定理 |
| 全 N12 方向明确责任 | 上批 $S=S_0+4QD$，$DS\ge Q/4$、可能关系 $Q\ge3$；原双变量临界解析门槛 | 成功子列须有 $P_n+G_n\ge(4494.122046037073\ldots+\eta)n^2+o_q(n^2)$；达到必要量仍不保证证书通过 |
| 原固定完整费用 | 旧 $q=(1,-2),S=S_0+3D,n=1,d=19$；对称／反对称内部190／171维与边界2／1维 | 真正共同理想在全部 $p>45$ 恰为单位；14个小素数及精确乘积公式完整核验；不外推全阶 |
| 截断乘法缺陷 | 原 $V_d,P_d,\mu_D,\mu_S$；$M_{DS}=M_SM_D+P_d\mu_S(I-P_d)\mu_D$ | 全 N12 规范秩位于 $96n+8$ 与 $96n+40$ 之间，旧 $n=1$ 精确秩136；排除免费消S和过小内部修正，秩不控制共同理想大小 |

新旧两种正则化的商分别核算。旧 $S_0+3D$ 对象的自身质量常数约4589.412906，临界目标需要补偿约4558.387389；不能代入一般规范约4494.122046的系数。原 Rodrigues、source、Jacobi/tensor 及其他方法未获本批新的全阶算术界，主线未更换。

本次是维护者依据实际正文和代码的内部范围审读，不是外部独立数学审稿。审读包括：上半带两层消元的单位条件及固定坏集，负质量次可加性，标准格与限制标量的指数对应，Hilbert 参考 determinant 的全小素数支持，以及截断缺陷的外部空间维数。一般量词由正文完整推导支撑，本机有限运行不替代全阶证明。

旧模型 $DS\ge15/16$ 的安全下界也可由直接估计复核：在两嵌入中，$S=5-4t^2+3t^4\pm3\sqrt3(t-t^3)$，其中 $-4t^2+3t^4\ge-4/3$、$3\sqrt3|t-t^3|\le2$，故 $S\ge5/3$；$D\ge3/4$ 给更强的 $DS\ge5/4$，足以支持原稿采用的保守常数。这是对继承条件的核对，不改原稿或当前采用的门槛。

## 必要证据选择及覆盖

本批保存29份新原件：完整报告、README、来源、SHA清单、五份原程序、两个det文件、核心与局部结果、14个小素数层、完整账本及新requirements。det文件是最终共同理想和 determinant 范数的必要输入；原程序、精确矩阵、解及每处Smith层共同支撑重放。21项旧输入按哈希复用前两包，避免永久重复整套矩阵和嵌套input目录。

全部50个 ZIP 文件条目、49项SHA清单、CRC、大小及项目覆盖映射见[收据](../../research/routes/core-arithmetic-20261005/INTAKE_REPLAY.json)。ZIP的顶层目录在映射中单独记为 `archive_root_prefix`，`archive_path` 相对此目录。两个冻结仓库来源以995355a的实际 Git blob 核对；本批 provenance 引用的旧容器哈希与前轮收据一致。原件在 `.gitattributes` 下保持 `-text`，不因换行转换丢失指纹。

| 原输入 | SHA-256 |
|---|---|
| 根报告与包内 REPORT_ZH.md | `d32d6e1f41d1f81f06ff8bef21c6ac5fe9e510d0cdda65ef25fac2f2e5e6e2a3` |
| Lobachevsky_core_arithmetic_20261005.zip | `26d8d8da6eb3be08738eca593cddb45ca9fb904eb7cc4883fa5829f60e8193e3` |

派生阅读版统一39组展示公式和14组行内公式，补齐稳定锚点、纯文本数学标识与复算导航。39组展示公式的正文与原稿逐组核对不变；原作者的远端、执行及文献查阅声明均注明其来源，维护者不继承未执行的声称。既有清单受控证据不改写。

<a id="replay-layout"></a>

## 按覆盖映射恢复完整运行目录

原包的脚本依赖完整 `input/Lobachevsky_continuation_20261005/`，其中还包含前一批五路线input；项目目录按哈希复用这些原件。不能只复制本包新文件就运行，也不在冻结目录直接执行写JSON的程序。在仓库根目录执行以下命令，创建新的项目外临时副本并核对每个哈希；无需原ZIP。

```powershell
$repoRoot = (Resolve-Path '.').Path
$replayRoot = Join-Path $env:TEMP ('lobachevsky-core-' + [guid]::NewGuid())
$receipt = Get-Content -LiteralPath 'research/routes/core-arithmetic-20261005/INTAKE_REPLAY.json' -Raw | ConvertFrom-Json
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
foreach ($entry in $receipt.project_added_replay_files) {
    $target = Join-Path $replayRoot $entry.path
    Copy-Item -LiteralPath (Join-Path $repoRoot $entry.project_path) -Destination $target
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256) {
        throw ('Hash mismatch: ' + $entry.path)
    }
}
py -3.12 -B (Join-Path $replayRoot 'core_checks.py')
if ($LASTEXITCODE -ne 0) { throw 'core verification failed' }
py -3.12 -B (Join-Path $replayRoot 'local_mass_check.py')
if ($LASTEXITCODE -ne 0) { throw 'local mass verification failed' }
foreach ($auditPrime in @(2,3,5,7,11,13,17,19,23,29,31,37,41,43)) {
    py -3.12 -B (Join-Path $replayRoot 'small_prime_audit.py') $auditPrime
    if ($LASTEXITCODE -ne 0) { throw ('small prime verification failed: ' + $auditPrime) }
}
py -3.12 -B (Join-Path $replayRoot 'verify_ledger.py')
if ($LASTEXITCODE -ne 0) { throw 'ledger verification failed' }
py -3.12 -B (Join-Path $replayRoot 'verify_determinants.py')
if ($LASTEXITCODE -ne 0) { throw 'exact determinant verification failed' }
```

本机环境为 Python 3.12.0rc3、NumPy 2.4.6、SymPy 1.14.0、mpmath 1.3.0；本批原requirements列NumPy与SymPy，复用输入的requirements还列mpmath。使用已有环境，未安装或更改全局环境；不要启用 `-O`，部分原程序以断言验收。14个小素数程序覆盖722维限制标量矩阵，包括分裂、惰性和分歧处。

16份本机输出JSON的精确字段与冻结结果一致；展示浮点按绝对差 $10^{-9}$ 核对，全部有限处费用平衡则以完整整数乘积恒等式验收。原14行账本完全相同，正小素数因子为 $2^{70}5^{12}11\cdot13^7\cdot23^4$，$G_{>45}=0$。核心程序重新核对原解的1102个整数等式、12项模素数 determinant 交叉检查与实际缺陷秩136。冻结目录未运行或覆盖。

现有 g++ 编译原 `det_quadratic.cpp` 时缺少 `gmpxx.h`，该尝试失败。项目另保存[Python全量验证器](../../research/routes/core-arithmetic-20261005/verify_determinants.py)，用大整数Bareiss消元从原矩阵重新计算两个内部det文件；每次二次域除法均检查两个整数余数为零，最后与冻结det的全部整数token比较。171维和190维重算均退出0，分别耗时约291.045秒和477.283秒；1,943,985次二次域精确除法、3,887,970次整数整除全部通过，两份det的全部整数token一致。精确执行结果和耗时记入收据；没有把12项模素数交叉检查当成全量det验收，也没有为此安装GMP。此额外验证器是维护者新增的检查代码，原C++和原证据保持原字节。

## 退役、当前状态和未完成项

在50项覆盖、哈希、原程序重放和行列式精确核验完成后，删除重复根报告 `REPORT_ZH(20261005-101612).md` 与根ZIP `Lobachevsky_core_arithmetic_20261005.zip`；必要原件、复用输入、来源哈希和完整复算映射保留在正式路径。项目外运行目录在检查结果写入收据后清理，不保留第二套矩阵。用户《猜想命题.md》及历史证据保持。

新稿没有取得足够的 $P_n,G_n$ 控制来回到真实分母上界；旧固定实例净证书仍大于1，质量责任不倒读为已完成补偿。$G_{>45}=0$、缺陷秩136和小素数质量均不外推到全部阶数或方向。原MAIN／BLOCKER的无限子列问题未变。

普通素数定理在原稿引用 DLMF §27.12；原作者另查Ariznabarreta–Mañas论文元数据和摘要，未援引未审正文。此次没有新增外部全文审读、优先权调查或引用数据库条目。维护检查针对本批阅读层和依赖：公式、链接、旧锚点、原件哈希、可追踪性及Git空白结果保存到收据，不作全历史审计或浏览器视觉核验。本轮仅本地改动，未提交或推送。
