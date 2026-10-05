# 双变量解析界与完整饱和商：2026-10-05 接入及核验

本批输入固定于 `995355a9c74885918bfaeea7ea8a495dbc952b1f`。一般主猜想及 N=12 完整无关性仍未证明。当前方法段已接入[证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)、[方法总览](../../research/methods-overview.md)、[Mellin 构造](../../research/routes/mellin-constructions.md#saturated-interior)和[推进接口](../../docs/research-main-direction-action.md#saturated-fusion-interface)；完整正文见[阅读版](../../research/routes/continuation-20261005/REPORT_READABLE_ZH.md)。MAIN 只维护导航，其数学正文及 BLOCKER 原命题保持。

## 新结果与继承对象

| 本批内容 | 继承输入及本次范围 | 数学停点 |
|---|---|---|
| 每个固定偶 $M\ge4$ 的双变量界 | 同一饱和内部、原域、原边界周期与固定方向；完整矩形试探和乘积域几何；N=12 域内率约30.444272，临界保证率约31.025517 | 保证上界，不是实际渐近常数；临界只采用 limsup／任意正 epsilon；无限子列真实分母门槛未证 |
| N12 固定旧模型有理证书 | 新旧 B 的较小值，其他嵌入仍用原 C；一般方向用 $S_0+4QD$，精算仍用旧 $S_0+3D$ | 不混用两种代数商；n=1 旧证书更小 |
| 完整364维原构造精算 | 固定 $q=(1,-2),n=1,d=19$；交换对称内部分块190／171维、边界2／1维，原商 $b=b_+b_-/4$ | 真实分母范数6467位，净证书仍大于1；不是全阶或全方向费用下界 |
| 原六组配比全有理融合 | 原 $m=1,\ldots,6$、$n_C=4m,n_E=12m$、全部非退化整数方向、全部 $t\in\mathbb Q$；本原格伴随矩阵整除 | 只关闭原绝对误差证书；其他阶数、代数无理系数及有符号余项新机制开放 |
| source 接法核对 | 实际投影支持至少一个 word 范数不小于 $4718587/5$；另核对比较系统投影 $\log4-\log z$ | 范数下界不是 CDT 能量下界；比较例不是实际 source 反例；实际交换子、saddle 及 Taylor 算术未计算 |

原 Rodrigues、原 M-step Mellin 没有本批新增全阶算术结果；此前局部耦合与平方约消门槛继续使用其原条件。提高解析率属于同一饱和商，不能搬给原4×4商或 Jacobi/tensor。

本次是维护者对正文、依赖、量词及程序的内部范围核对，不是外部独立数学审稿。一般量词由提交稿正文证明支撑；程序仅核对明确的符号、有理和固定阶边界。没有新的文献全文审读或优先权调查。

## 证据选择与来源覆盖

保留十五份新原件：报告、README、PROVENANCE、SHA256SUMS、矩阵生成器、两个验证器、C++候选求解器、两矩阵、两解向量、输入JSON及两冻结结果。丢弃其中任何必要证书或输入都将失去精确复核能力。ZIP中六份旧输入及顶层 requirements.txt 按哈希复用[前包](../../research/routes/five-routes-20261005/README.md)，不增加永久重复目录。剥离 ZIP 的顶层目录后，全部22个成员到项目文件的覆盖映射、21项 SHA 清单及三个冻结 Git blob 见[收据](../../research/routes/continuation-20261005/INTAKE_REPLAY.json)。

| 来源输入 | SHA-256 |
|---|---|
| 根报告与包内 REPORT_ZH.md | `650a6449b090d684969b3df179211bc1ac32b6749fd8c6270243b5f5f4a52bb7` |
| Lobachevsky_continuation_20261005.zip | `d9e773f5159190594418b78d1d38be62e9bdd661d4e6cc6068ffce516ed3e93e` |

ZIP CRC、所有成员字节、大小及哈希均通过；根报告与包内报告逐字节一致。来源的三个 blob 通过指定提交原字节核对。原件在 `.gitattributes` 下保持 `-text`；派生阅读版只统一公式分隔符、补齐导航和稳定锚点，并注明提交者运行与本机重放的区别，没有改原稿。阅读版56组展示公式。

<a id="replay-layout"></a>

## 从项目文件恢复可复算布局

原包 README 中的“解包目录”需要完整 `input/Lobachevsky_five_routes_20261005/`。本项目按内容复用前包，不能只复制十五份新文件就运行。以下从仓库根目录执行，使用收据恢复到新的项目外临时目录，同时检查哈希；不需要原ZIP。

```powershell
$repoRoot = (Resolve-Path '.').Path
$replayRoot = Join-Path $env:TEMP ('lobachevsky-continuation-' + [guid]::NewGuid())
$receipt = Get-Content -LiteralPath 'research/routes/continuation-20261005/INTAKE_REPLAY.json' -Raw | ConvertFrom-Json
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
py -3.12 -B (Join-Path $replayRoot 'checks_continuation.py')
if ($LASTEXITCODE -ne 0) { throw 'continuation verification failed' }
py -3.12 -B (Join-Path $replayRoot 'verify_saturated.py')
if ($LASTEXITCODE -ne 0) { throw 'saturated verification failed' }
```

依赖沿用前包 requirements：SymPy 1.14.0、mpmath 1.3.0。本机 Python 3.12.0rc3，解析展示精度70位。两个验证器默认生成 `.recomputed.json`，全部精确字段与冻结结果一致；展示 log 和解析小数按原程序不用于精确相等验收。正式原件未运行或覆盖。

另在完整外部副本运行 `py -3.12 -B build_saturated.py`，从定义重建两矩阵。原矩阵的全部整数 token 与重建相同，输入元数据相同；两矩阵字节经 CRLF/LF 归一化相同，哈希差异只有换行。随后对重建矩阵重跑验证器：551个二次域方程／1102个整数残差全零，Schur 商及两种真实分母公式一致，结果精确字段仍相同。没有重新编译 GMP／C++ 或重跑 CRT，提供解可由原整数方程直接验收；候选生成参数作为原作者来源保留。

完整商的 $\log N\mathfrak d_K(b_1)=14889.7806303564$，较小旧证书的 $\log\mathcal Q_1=14878.4017093032>0$；严格大于1先由整数／有理比较决定。cutoff45外费用为14585.2078997411，两个分块的大素数范数互素且乘积精确等于完整商该部分，未进行巨整数因子分解。六组融合下界全部严格大于1。

## 根输入退役与检查范围

按既有惯例，在完整覆盖、哈希及复算核对后，删除重复根报告 `REPORT_ZH(20261005-092055).md`、根容器 `Lobachevsky_continuation_20261005.zip`，并删除前包内临时重复的 `CONTINUATION_REPORT_ZH.md`；唯一必要原件、代码、矩阵、解及冻结证据保存在正式路径。前轮重复根输入的退役情况也已修正到[原接入记录](five-routes-intake-2026-10-05.md)，不保留“根容器仍存在”的过期状态。未删用户《猜想命题.md》或其他历史证据。

公式检查、受影响链接／原锚点、原件哈希、Git 可追踪性及空白检查的机器结果写入本轮收据。检查限于本批改动及其依赖，没有全历史审计，也没有浏览器视觉核验。MAIN 的数学正文与 BLOCKER 原命题保持原字节／归一化内容，原猜想稿未修改。本次改动仅在本地，未提交或推送。
