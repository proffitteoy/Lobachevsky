# N12 新行列式、一般体积与 regulator：三轮接入及复算

接入前项目基线 `6dc5b9606dc7c81b2a44b6d50b16e5416f5ba5cf`。本批三轮为[N12 行列式移植](../../research/routes/catalan-determinant-20261007/REPORT_READABLE_ZH.md)、[一般体积／Bloch 补偿](../../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md)、[完整 regulator 谱与接口限制](../../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)。一般主猜想及 N12 完整无关性仍未证明。

当前结果进入[证明地图的新行列式](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant)和[一般体积／regulator](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#volume-regulator)、[方法总览](../../research/methods-overview.md)、[推进接口](../../docs/research-main-direction-action.md)及[结构证据目录](../../research/structural-period/README.md#general-three-index)。MAIN 只增加导航；其数学正文、BLOCKER、用户原稿及 Git 暂存区保持。旧 source 和算术结果继续有效。

## 三轮成果如何接续

| 对象 | 已给出的输入 | 保留的缺口 |
|---|---|---|
| N12 周期对齐 $A_n$／$\Delta_n$ | 原关系进入满秩周期系数矩阵；十二块36有理系数与$\sqrt3$分离给全部非零有理方向的基块非零；有限例外外 $n=2p$ 无限非零子列 | 同一子列的完整净预算；现有二次上界 $145/6-\log4\approx22.780372>0$ 未形成矛盾，上界过宽不是失败定理 |
| 一般径向体积与共同核 | Okada $k=1$ 给曲率非零；共同正权代数核、方向性同号证书；变号方向、符号Hessian、原Bloch边界和五项补偿 | 孤立二重零仍可能；统一同号／直接严格凹性不可用；闭合补偿完整带回原体积，未构造正向完备流形 |
| 完整 regulator | 全分母导子及素数幂谱、准确 $1/2$ 奇异值、全向量下界；所有整数符号、$r\ge2$双侧趋近；CM复体积实部冗余及普遍实方向保零滤波标量限制 | 指定坐标对所有非零有理方向单射；真闭锥、统一角间隙、增加CS实部与自动Galois传播均未补桥；He–Lee仍有假设 |

维护者内部审读核对原周期归一化和指定实嵌入、十二块非零论证及有限例外、同族实处／全部有限处账本；体积共同核、代数域、曲率范数界、变号与零值之区别、有符号Hessian、未取Steinberg商的外平方和完整补偿；regulator诱导特征全部因子、半代表归一化、整数舍入、共轭负空间和滤波的实方向量词。区间实现核对向外舍入、Machin交错余项、atanh正尾项、Bernoulli偶zeta与Clausen正尾界。完整推导来自保留的报告正文；这不是外部独立审稿或形式化证明。

Catalan 新族不同于原 Rodrigues、residual 和 source 的 B 配对。四个有限模零例外真实保留：$p=37$ 的 $(q,\sqrt3\bmod p)=((1,0),22),((0,1),15)$；$p=61$ 的 $((1,0),53),((0,1),8)$。它们不是所有同余类素数都非零的证书，也不推翻避开 $E(q)$ 的无限子列定理。

## 选择、原件和来源

三包29个文件成员全部保留：完整证明和来源、精确生成器／验收器、满秩子式、核／符号证书、完整dyadic端点、最终诊断及环境、清单。丢弃这些坐标、端点或代码会失去相应验收能力；没有选择运行缓存、临时中间日志或完整环境镜像。29个字节身份均为本批新原件，正式目录中一份；没有重复复制到 experiments。

路径安全、无符号链接、ZIP CRC、大小及SHA通过；26项内部清单及三份根报告逐字节对应通过。[统一收据](../../research/routes/general-regulator-20261007/INTAKE_REPLAY.json)逐成员覆盖未列自身的三个清单，保存原ZIP的prefix／SHA与根报告身份。regulator引用的体积报告SHA完全一致；四个项目来源blob存在，内容与接入前HEAD一致，仅工作区换行规范可能不同。

上游 Catalan `nonvanishing.tex` 固定 blob `0fc7c72efd7643026c914a5b77987005765544fb` 已取得并验Git对象身份；检查回文基、Frobenius和固定块组织，不以Catalan无理性为本题前提。维护者重新取得Neumann–Yang、Gun–Kandhil–Philippon、Futer–Guéritaud、He–Lee四个版本化PDF，只核所列选定页和命题；指纹及范围在收据，书目在[文献目录](../../literature/README.md)。Neumann–Yang复用正式1995条目并补arXiv1997版本；Okada使用二手Theorem19而未重读原文。Thurston、DLMF、Iwasawa本轮没有新增全文审读，不把提交者阅读记录冒称维护者记录。

| 退役根输入 | SHA-256 |
|---|---|
| Lobachevsky_Catalan_N12_transplant_20261007.zip | `fc9361a1433ab7069e6d69f69b1635b8be2a39c3a9c34b8a8ee29fbaa6b0781c` |
| REPORT_ZH(20261007-015218).md | `62b47c3a97b08ffa1c9116b37b964112eee2add06f92502c366a153c0383653d` |
| Lobachevsky_General_N_Regulator_20261007.zip | `8c151ec17bb1be1d72544e5d7bc81b5c25aaa6ff5d8d22bc8951b65cef25846f` |
| REPORT_ZH(20261007-084313).md | `7456d314ae137ee3e169228ebfd89263c6c843015e4235787ab326007f599232` |
| Lobachevsky_General_N_Volume_20261007.zip | `ea113952c7ef3002b437543a265ed4cc6a0d4cf7ed766674178896dc15396b34` |
| REPORT_ZH(20261007-075032).md | `b3061bae4c965c524f386218ee65be925027aa2858196072ff9ffd47a1d302c5` |

原件以 `.gitattributes` 的 `-text` 保持指纹。三份阅读稿保留完整正文，只补维护说明、稳定锚点并规范公式分隔符；正文行及展示公式逐组对比，114组展示公式内容一致。原技能检查器对有效TeX行间距 `\\[3pt]` 在阅读稿第87行误报“legacy delimiter”；首次write未写文件。隔离检查副本只将分隔符检测限制为未被反斜杠前缀转义的单反斜杠，规范化过程和其他检查保持；实际正文／公式另逐项比较，原技能及原公式保持。差异与脚本指纹记录在统一收据readability。不会从阅读稿反向覆盖原件。

<a id="replay-layout"></a>

## 不依赖根 ZIP 的外部恢复与复算

在仓库根运行以下恢复；只读正式映射，不读取根ZIP。所有程序都在项目外副本运行，验收使用assert，勿启用 `-O`。

```powershell
$repoRoot = (Resolve-Path '.').Path
$replayRoot = Join-Path $env:TEMP ('lobachevsky-general-three-' + [guid]::NewGuid())
$receipt = Get-Content -LiteralPath 'research/routes/general-regulator-20261007/INTAKE_REPLAY.json' -Raw | ConvertFrom-Json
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
$catalan = Join-Path $replayRoot 'catalan-determinant-20261007'
$volume = Join-Path $replayRoot 'general-volume-20261007'
$regulator = Join-Path $replayRoot 'general-regulator-20261007'
py -3.12 -B (Join-Path $catalan 'transplant.py') --output (Join-Path $catalan 'recomputed') --numeric
if ($LASTEXITCODE -ne 0) { throw 'catalan failed' }
py -3.12 -B (Join-Path $volume 'verify_evidence.py')
if ($LASTEXITCODE -ne 0) { throw 'volume failed' }
py -3.12 -B (Join-Path $volume 'five_term_closure.py')
if ($LASTEXITCODE -ne 0) { throw 'five-term failed' }
py -3.12 -B (Join-Path $regulator 'verify_evidence.py')
if ($LASTEXITCODE -ne 0) { throw 'regulator failed' }
```

从零重建体积证书另在 `$volume` 副本执行 `volume_general.py --rank-tests --max-N 160 --output 新文件`、`--kernel-tests --output 新文件`、`--numeric-tests --output 新文件`；regulator候选与谱执行 `regulator_experiments.py --max-N 48 --out 外部新目录`。本机这些默认范围都已生成并比较，冻结目录未被覆盖。恢复保证全部成员的字节可用，不声称重建原ZIP容器头部／压缩字节。

## 本机实际验证及比较

| 运行 | 验证范围 | 与冻结结果的比较 |
|---|---|---|
| `transplant.py --numeric` | 36个系数；162880项模矩阵；16次直接模行列式；6个精确小阶行列式／理想范数；3方向矩核及2截断核80位诊断 | JSON仅排除Python版本后全部字段一致；系数Markdown仅规范CRLF／LF后一致；四个模零例外不删除 |
| 体积验收及三种生成模式 | N3…160的158份满秩证书／3902列；72核身份、10正证书与10变号inconclusive、298代数符号及10根隔离区间 | 三份JSON仅排除环境及运行时间后全字段一致，含有限差分及积分诊断 |
| `five_term_closure.py` | 25个外平方矩阵坐标；21个80位体积诊断 | JSON全部字段一致 |
| regulator生成及冻结方向验收 | 3000有理运算包含性；N3…48的355奇特征75位谱诊断；N17/35/105/256的44整数方向／1800严格区间；N3…200的12230 Bernoulli有理身份 | 完整方向含全部端点、算术、对称性和REPLAY字段一致；谱精确标签及75位字符串一致，NumPy浮点字段另按绝对1e-10容差比较 |

本机Python3.12.0rc3、SymPy1.14.0、mpmath1.3.0、NumPy2.4.6；提交者Python3.13.5、NumPy2.3.5，另两库一致。谱的最大NumPy差约 $2.1094237468\cdot10^{-14}$，Fourier最大残差约 $2.5782826701\cdot10^{-74}$。这些是非区间谱诊断；44方向的严格符号由256位整数向外舍入、100项log和112项Clausen及显式尾界验收，候选产生不承担符号证明。

所有八个执行入口／模式退出0；精确、严格区间、非区间诊断分别记账，不相加冒充主猜想完成度。统一收据保存实际exit、耗时、输出摘要、完整字段比较及浮点差异。未安装依赖或改变全局环境。

## 覆盖、恢复与重复输入退役

三份完整阅读稿、正文／公式保持、旧锚点、1714个局部链接、原件指纹、Git可追踪性、MAIN数学正文、BLOCKER／用户原稿和暂存区核对通过；已从正式映射恢复29成员，Catalan精确默认、体积和regulator验收均再次退出0，确认不依赖根ZIP。六个重复根输入已在覆盖和恢复通过后删除；自建完整工作／恢复副本随后清理，来源与恢复能力在正式文件中保持。

本轮使用math-research-solve、technical-doc-writer和markdown-math-format；只做这三包的增量接入，没有声称全历史递归去重、完整外部独立数学审定或新增浏览器视觉验证。未提交、推送或改动暂存区。
