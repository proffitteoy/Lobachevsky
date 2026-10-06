# 原 source 到完整 B 配对：三轮接入、复算及边界

接入前项目基线为 `45c04b0`；继承数学基线为 `995355a9c74885918bfaeea7ea8a495dbc952b1f`。一般主猜想及 N12 完整无关性仍未证明。三轮分别为[完整 source 返回](../../research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md)、[反射与无损滤波／完整 B 配对](../../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md)、[限定输入的数值评价](../../research/routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md)。首包内尚未接入的[前置全局连接证明](../../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md)也是必要依赖；后两包重复内容按哈希复用。

当前内容进入[证明地图 transport 段](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#transport)、[方法总览](../../research/methods-overview.md)和[推进接口](../../docs/research-main-direction-action.md#transport-interface)。MAIN 只补阅读导航，数学正文、BLOCKER、用户原稿及暂存区保持。

## 逐轮结果如何接续

| 材料 | 新贡献 | 仍未得到 |
|---|---|---|
| 前置 source global connection | 原三维零常数齐次 Taylor 扇区的 B 行 $(1,2\zeta(3),4\zeta(5))$；实际参数原点完整返回；Fourier 两矩因子 | 全63维或完整 source 扩张的行；所有 primitive 样本的返回；Fourier 剩余多项式、截止与数域 |
| 第一轮 full source return | 六个偶整数及四个分数 Frobenius 分量；$\xi=2/3$ 六阶零／极点约消后的非零块及导数；原固定 $d$ 的规范 Euler 提升 | 完整目标行配对、Gamma 常数的原数域及运输后 Taylor 算术 |
| 第二轮 source lift and B pairing | 反射有理相邻关系；保持原初值、驱动、三矩和 scalar 的共振滤波；完整 canonical B 配对的确定路径有限部公式 | 全局运输数值、一般 $q$ 的评价／非零及 CDT 负预算 |
| 第三轮 B pairing evaluation | 实际高三矩 $d$ 交织、参考周期归一化；raw 单源与 $1/3,2/3$ 反射对的四次冻结非区间运输 | 严格尾项、舍入包络、非零／精确纯实纯虚、N12 全输入、独立有限部求积、一般整数 word |

前置 B 行从实际有限系数的参数一次／三次项、source 四阶零及 B 全纯圆盘推得；不假定 $1,\zeta(3),\zeta(5)$ 有理无关。参数 $\xi=0$ 是延拓点，标量第四系数含 $-5\log^3z/(48z)$，不能将这个家族结论直接用于每个原 rational sample。完整返回在 $\xi=2/3$ 不能先将分数系数设零：六阶 Gamma 极点留下 $K_dx^{-1/3}$，derivative 的 log 项必须保留。

第二轮以 $\widetilde S=(\theta+1/3)S$、$\widetilde T=(\theta+1/3)T+S/2$ 同时消共振块；实际耦合无新增 $k=-1/3$ 极点，常数变为 $(1/3,1/2)$。15→14阶未声称最小阶。有限部采用原 adjoint 行、固定匹配路径及完整 value／derivative／inverse-Euler 右端；$x=1$ 端至多 $m$ 个反项、B端收敛。端点次数与常数都有精确实现核对，公式的全阶证明来自完整报告正文。

第三轮 paired 的权为 $+1,-1$，$\eta\approx12923.56014260887985075\,i$，$I_8\approx-46.92469722670672402960\,i$，规范行约 $-294.83656815869437747663$。raw 不是原奇权族。$M=3$ 已由正性解决；N12 中 $c_q(4)=\sqrt3(q_1-q_5)$、$c_q(8)=-c_q(4)$，单位权配对须乘原权；其余源对未评价。两组设置使用1280／1792bits、追加Taylor128／176项、初始局部300／400项及1000项参考，每次267步；$\kappa,\kappa'$ 由500位 mpmath生成。低／高设置相对差约 $1.138\cdot10^{-36}$、$1.780\cdot10^{-33}$，不是误差界。积分值由 monodromy 差转换，没有独立有限部求积。

维护者内部审读核对原参数导数与阶乘、反射符号、六阶共振极限、Euler 下限和核、滤波常数和原耦合、companion 归一化、有限部方向及端点指数、参考周期与配对转换。原 $d$ 的 Euler 核、Taylor 阵列与 CDT 算术费用始终保持；三维行与特定源对不扩充为所有方向。此次没有外部独立数学审稿、形式化证明或完整历史研究审计。

## 原件、来源和选择

135个 ZIP 文件成员经安全路径、CRC、大小和SHA覆盖；各层132项 manifest 条目已检查。三份根报告分别与包内报告一致。68个字节身份中64份新原件写入正式路径，4个身份复用既有文件；完整逐成员映射见[统一接入收据](../../research/routes/b-pairing-evaluation-20261006/INTAKE_REPLAY.json)。

保留完整证明、原来源清单、源码及执行入口、精确结果、ODE及 kernel 模型、四份最终运输输出与参考诊断。四份运输检查点日志用于核查本机未重放的路径、续跑和完成情况；没有保留可丢弃的运行缓存或完整外部工作副本。嵌套输入与相同 `checks.recomputed.json` 不另建永久复制；原布局由映射恢复。收据既覆盖清单未列自身的 manifest，也覆盖来源中的根容器身份，但不声称已恢复早期前置 ZIP 的容器字节；前置全部成员仍完整可用。

七份前置仓库来源与固定提交逐文件比较，工作区只在CRLF／LF上有差异。实际 witness 固定blob为 `177db274c786e5bd3d3785dbf5294961678a4397`，手工转录的完整3×5原块作符号有理函数比较，15个条目一致。第二轮 prior ZIP 与第一轮实际容器SHA一致，第三轮继承ZIP与第二轮容器一致。第一轮声明的前置ZIP未单独提交，只能核验包内前置成员及来源，不能认证未收到的容器哈希。DLMF作为原稿背景来源列在各稿出处，未追加新的外部全文审读或引用数据库条目。

| 退役根输入 | SHA-256 |
|---|---|
| Lobachevsky_B_pairing_evaluation_20261006.zip | `54eeaa0f385296c7afb38a30f184079351f3988b9b4aa39e8a396aa212e4e1d9` |
| REPORT_ZH(20261006-031551).md | `d77ee5cf551976e97fda8edfb09e20fe608072d43ab6c69fe6b108ffab31a3b8` |
| Lobachevsky_full_source_return_20261006.zip | `2693270de4969e9e31091a330ca5c1c8f7c8a2e3e75ed4989774711622c1fe7a` |
| REPORT_ZH(20261006-003750).md | `2b627dae07ab64acbb74ed6001afbe29e308a440420052af3b214b6e4acc9e5a` |
| Lobachevsky_source_lift_and_B_pairing_20261006.zip | `247875c0d1e162def2b47cb5c6bcf1c89dcf99d2fc99f4b9461bdd9969245bfc` |
| REPORT_ZH(20261006-012125).md | `040b1216b6f0178b9df164872e0143c9b8f54a120e46e1e9205580ec075d157e` |

原件用 `.gitattributes` 的 `-text` 保持指纹。四份阅读稿保留全部正文，新增维护说明及稳定锚点；共143组展示公式规范为单独行的 `$$`，逐组内容保持。原稿、源码、证书及 manifest 不改写。

<a id="replay-layout"></a>

## 不依赖根 ZIP 的外部复算布局

原包 README 仍描述原目录，不直接在冻结目录执行会写结果的程序。在仓库根运行下述恢复，所有文件从正式映射读取：

```powershell
$repoRoot = (Resolve-Path '.').Path
$replayRoot = Join-Path $env:TEMP ('lobachevsky-source-three-' + [guid]::NewGuid())
$receipt = Get-Content -LiteralPath 'research/routes/b-pairing-evaluation-20261006/INTAKE_REPLAY.json' -Raw | ConvertFrom-Json
New-Item -ItemType Directory -Path $replayRoot | Out-Null
foreach ($entry in $receipt.all_archive_members_covered) {
    $source = Join-Path $repoRoot $entry.project_path
    $target = Join-Path (Join-Path $replayRoot $entry.package) $entry.archive_path
    New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
    Copy-Item -LiteralPath $source -Destination $target
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256) {
        throw ('Hash mismatch: ' + $entry.archive_path)
    }
}
$predecessor = Join-Path $replayRoot 'Lobachevsky_full_source_return_20261006/input/Lobachevsky_source_global_connection_20261006'
$sourceReturn = Join-Path $replayRoot 'Lobachevsky_full_source_return_20261006'
$sourceLift = Join-Path $replayRoot 'Lobachevsky_source_lift_and_B_pairing_20261006'
$evaluation = Join-Path $replayRoot 'Lobachevsky_B_pairing_evaluation_20261006'
py -3.12 -B (Join-Path $predecessor 'checks.py')
if ($LASTEXITCODE -ne 0) { throw 'predecessor failed' }
py -3.12 -B (Join-Path $sourceReturn 'reproduce.py')
if ($LASTEXITCODE -ne 0) { throw 'source return failed' }
py -3.12 -B (Join-Path $sourceLift 'checks.py')
if ($LASTEXITCODE -ne 0) { throw 'source lift failed' }
py -3.12 -B (Join-Path $sourceLift 'export_pairing_kernel.py') --d 2
if ($LASTEXITCODE -ne 0) { throw 'd2 kernel failed' }
py -3.12 -B (Join-Path $sourceLift 'export_pairing_kernel.py') --d 8
if ($LASTEXITCODE -ne 0) { throw 'd8 kernel failed' }
py -3.12 -B (Join-Path $evaluation 'verify_results.py')
if ($LASTEXITCODE -ne 0) { throw 'frozen evaluation failed' }
```

重建原更新时在恢复的第二包运行 `explore_coupling.py`、`derive_filtered.py`；重建第三包模型时运行 `export_ode.py` 和 `export_ode.py --paired`。Windows生成文件可能为CRLF；检查原JSON全字段、ODE规范化字节／分数条目，不把换行差异当作数学变化。不要改冻结 manifest 以迎合本机运行输出。不要启用 `-O`，验收使用assert。

维护者已从正式映射恢复新的项目外三包目录，不读取根ZIP；全部135项字节与清单一致，第三包默认验收再次退出0，187项精确检查及四份冻结输出分析一致。恢复副本及正式冻结成员在验收后哈希不变，确认后续快速复核不依赖根输入。

## 本机实际验证范围

| 复算 | 检查与比较 | 未覆盖 |
|---|---|---|
| 前置 `checks.py` | 114项精确检查；全部精确字段一致；45位诊断残差绝对值 $<10^{-40}$ | 全局 source 路径运输；外部独立证明审定 |
| 第一轮 `reproduce.py` | 92结构断言＋36有理Euler比较；3份精确JSON及9项95位诊断全部字段一致 | 数值尾界；完整目标配对 |
| 额外共振导数 | 75位、180项、中心差分步长 $10^{-10}$；解析值与冻结值差 $<10^{-45}$，中心差差约 $5.2323\cdot10^{-19}<10^{-17}$ | 区间证书或任意参数导数 |
| 第二轮重建和验收 | 从Pearson重建原／滤后耦合，290断言；d2／d8核导出，全部JSON字段及规范化字节一致 | 原目标配对数值、一般算术Taylor |
| 第三轮快速验收与模型导出 | 187断言、全部manifest、四份冻结输出重分析；全部分析字段、两套模型JSON及规范化ODE字节一致 | 四次GMP路径重放、独立有限部求积与严格非零 |

总719项精确检查含36个Euler系数比较；数值诊断另计。本机Python3.12.0rc3、SymPy1.14.0、mpmath1.3.0；原作者Python3.13.5，两库版本相同。模型和部分耦合导出首次逐字节比较失败，经定位仅CRLF／LF不同；parsed JSON全字段及去换行差异后的ODE完全一致。收据保留这一实际处理，没有声称重建哈希与原件完全相同。

第三轮快速验收是解析冻结输出与重验精确身份，不是重新执行267步路径。已有 g++ 缺GMP开发头文件的限制见[前轮记录](core-arithmetic-intake-2026-10-05.md)；本轮未安装依赖或修改全局环境。完整运输的原命令为 `run_transport.py --case paired --setting high`，仍须有C++17、GMP开发头文件和库；所有运行继续在外部恢复目录内。

## 当前阅读层与重复输入退役

逐成员映射、恢复布局、公式正文与既有锚点、受影响链接、Git差异及保护文件核对后，删除三份根报告和三个根ZIP。自己创建的完整检查／恢复副本与一次性辅助脚本在收据保存后清理。正式原件、来源、程序、冻结结果及本机核验范围留在项目，后续复算无需根ZIP。

此次只接入三包及明确必要依赖，不声称全历史递归去重或新增浏览器视觉核验；所有结果仍按原数学对象、系数域和量词使用。未提交、推送或改动暂存区。
