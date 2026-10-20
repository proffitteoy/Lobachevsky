# 十三包、八份单独报告与已拉取 PR 的接入

接入日期：2026-10-20；本地基线 `86d2fc33c525822b4025ced485549a29455ae64e`。研究材料日期为 2026-10-18。本批使用 `math-research-solve`、`technical-doc-writer`、`markdown-math-format`；两份已有 PDF 另按 PDF skill 提取比对，没有新建 PDF 或重排原稿。

**主猜想仍未证明。** [MAIN](../../proof/MAIN.md)、[BLOCKER](../../proof/BLOCKER.md)及用户原稿的字节保持不变。候选路线没有取代原主链，没有暂存、提交、推送或新建 PR。

## 覆盖、选择与来源

13 个 ZIP 的 CRC 全部通过；8 份单独报告与所有解码成员分别记录原名、大小、SHA、来源和正式保存位置。同 SHA 的已有证据复用，未因文件名相同覆盖旧版本。线路③的 18 份首轮证据由本机固定 Git 提交 `9003d27e50f3a8f611720066e0a3f2f0afbcdc92` 恢复，没有拉入整个研究分支或切换主线。

最近拉取的 [PR #4](https://github.com/proffitteoy/Lobachevsky/pull/4) 已在开始时合入本地：研究头 `5d6382a74a9175235d7e4a66c98a08a9bb779a6b`，合并头 `86d2fc3`。其 18 份研究文件与提交内容仅有工作树换行转换，原文件不改。原清单中的 Linux LF 哈希与 Windows CRLF 工作树不能逐字节混比；统一收据同时保存 Git blob、blob SHA 和当前工作树 SHA。5 个导航文件的变化纳入本次按对象维护。

全部证明正文、假设、已知失败、冻结算法、最终结果、来源清单和版本差异均保存。只不保留 PDF 排版字体及压缩包内重复渲染 PDF：它与所保留的根 PDF 共 35 页的提取文本逐页一致；TeX 和四份完整附录均在。没有删除数学证据，没有声称离线重建 PDF 的字体已齐备。

## 按对象阅读

| 线路 | 当前结果与完整阅读 | 准确停点 |
|---|---|---|
| ① 原 Rodrigues：每阶基与真实分母 | [阅读导引与全文](../../research/routes/rodrigues-basis-20261018/READING_GUIDE_ZH.md) | 仍须对每个固定可能关系方向证明同一无限子列的完整分母净量趋零；主线 BLOCKER 不变。 |
| ② 原域 Bézout–Mellin：已拉取 PR 与后续交流稿 | [阅读导引与全文](../../research/routes/bezout-mellin-20261018/READING_GUIDE_ZH.md) | 未证的是同一无界子列上的 $\log N\mathfrak d_K(b_{n_j})\le C_*n_j^2-(4-8/M+\varepsilon)n_j\log n_j$，其中 $\varepsilon>0$。 |
| ③ 饱和内部：全阶负 Smith 与边界共同理想 | [阅读导引与全文](../../research/routes/saturated-carry-20261018/READING_GUIDE_ZH.md) | 仍须给同一个完整商、固定原关系方向的全阶充分共同理想抵扣；新半周期模型须另付自己的边界、所有嵌入与有限处费用。 |
| ④ 自然矩阵：围道、相位与完整范数 | [阅读导引与全文](../../research/routes/natural-contour-archimedean-20261018/READING_GUIDE_ZH.md) | 需要同一有符号行列式的相位衰减与真实全素数分母合成严格负完整范数预算；有限负率与 $\log16$ 上界均未提供它。 |
| ④ 自然矩阵：一般充分大阶非零 | [阅读导引与全文](../../research/routes/natural-global-nonvanishing-20261018/READING_GUIDE_ZH.md) | 非零性不再是本自然矩阵族的统一待证项；仍缺同一对象完整负范数预算与所需相位渐近估计。 |
| ⑤ 体积乘积：同域平方根与相对范数 | [阅读导引与全文](../../research/routes/volume-conjugates-20261018/READING_GUIDE_ZH.md) | 须对同一非零代数整数的全部基域嵌入给获胜估计；目前相对范数收缩尚未产生绝对整数范数矛盾。 |
| ⑥ Source／Holonomy：完整新稿与证据缺口 | [阅读导引与全文](../../research/routes/source-holonomy-20261018/READING_GUIDE_ZH.md) | 需补齐原稿列出的原始认证附件，并证明原关系给出必要全局好纤维及同一共同映射的严格全嵌入 CDT 收益。 |
| ⑦ 共同源：一重 LCM 的实际 moving Hankel | [阅读导引与全文](../../research/routes/common-source-moving-20261018/READING_GUIDE_ZH.md) | 未证：在同一无限好素数子列上，$\sum_\sigma\log\lvert\sigma\Delta_p\rvert\le-(3[K:\mathbb Q]/(2t)+\varepsilon)s_p^2$。 |
| ⑧ 全源滤波：全局指数逼近与真实分母 | [阅读导引与全文](../../research/routes/source-filter-20261018/READING_GUIDE_ZH.md) | 仍须对同一无限子列证明 $\limsup n^{-1}\log N\mathfrak d(\beta_n(q))<\gamma(\varepsilon)$，或给足以替代它的同对象全范数定理。 |
| ⑨ 加法滤波与移动高度 | [阅读导引与全文](../../research/routes/additive-height-20261018/READING_GUIDE_ZH.md) | 优先控制加法滤波同一实际代数整数的全部共轭；其他支线分别补非零小量或指定特殊化单射，不互换高度与算术费用。 |
| ⑩ Stieltjes 正性与 p 进检测 | [阅读导引与全文](../../research/routes/stieltjes-padic-20261018/READING_GUIDE_ZH.md) | 三次幂族尚缺 $D_\infty(\beta)=0\Rightarrow[h^3]H_\beta\in S$；一般情形仍缺正性搜索的全方向终止或合法跨实现整性桥梁。 |

## 版本差异与未交付的证据

线路②的第二轮正匹配、三初值与费用数据，以及线路③的半周期／Jacobi／共同清整候选，均缺后续新增程序或证书，不升级为机器审定的一般定理。线路③首轮完整 Smith 证明与冻结证据已恢复，不能将两阶段的可用性混为一谈。

线路⑥的单独完整稿明显晚于 ZIP：它报告 92／93 维双支各 299 段已完成，并给 canonical 成对严格正区间；ZIP 的旧状态还说第二支未交付。两者按版本保留，新完整稿作为当前理论正文。最终 JSON、dyadic 检查点、缓存和 wrapper 未随本批提供，也未在本项目现存正式文件中找到对应字节；因此数值完成是原稿报告，未在本次独立重验。旧 partial 运输不替代新证书。新的 21 行 CDT 终点及“每嵌入仍漏一点”的映射类限制按其完整分篇和条件引用。

Rodrigues 的阶段扫描日志保留原交付说明的进度口径；不将末尾摘要改写成完整逐项扫描文件。线路⑧旧 endpoint-filter 扫描不充当新正凸相邻构造的数据；线路④的有理测试方向不充当由周期比定义的实零周期方向。

## 实际执行的验证

在外部目录从正式文件恢复 331 项来源文件记录，验证 307 个不同正式路径，不依赖根 ZIP。包括 315 项新包／单独稿／Git 来源记录与 18 项已拉取 PR 文件；2 项明确省略的排版资产不在科学恢复合同内。每个恢复文件再次核 SHA。

自动审批曾拒绝未经充分代码审查的批量科学脚本执行；本批随后改为逐行审查 5 份标准库程序，确认无网络、凭据或附件子进程操作后执行：

- PR #4：三个精确验证器全部通过，核对 Chebyshev／arcsine、全处边界耦合与实际矩阵位移。
- 线路⑧：全参数多项式环中的两条恒等式残差均为零；一个 N12 局部反例的有理与模 5 计算通过。

具体结果见[本次有限复算](ten-route-validation-2026-10-20.json)。其余科学程序、扫描、Arb 行列式、完整运输、浮点与区间结果均沿用原提交范围，未重新执行，也未安装新依赖。没有将静态 SHA、成功恢复或有限检查解释为全阶数学证明。

## 完整阅读层与清理条件

公式不规范或需要迁移链接的文档生成完整阅读版；已规范且自含的正文直接使用。阅读版只调整公式分隔符、明确成对的跨行内联公式和来源链接，保留正文、证明、假设、失败与原审读归属。合法矩阵行距 `\\[2mm]` 在检查副本中避开 skill 的误判，正式公式字节不改。系数提取记号 `[x^n](...)` 保留为数学，不当作 Markdown 链接迁移。

所有原件、Git 来源与阅读版的映射在[统一收据](ten-route-intake-2026-10-20.json)。源字节、阅读层、入口链接、受保护文件和外部恢复验收通过后，已按用户明确要求删除根目录13个ZIP与8份单独输入，共17631597字节。正式证据、必要程序、最终结果和用户原稿保留。

最终检查通过84份完整阅读版的18074段公式与完整正文保持；所检查阅读面共4177组展示公式、2404个本地链接与锚点。10份入包清单的244项成员哈希全部匹配；64份研究Python文件只解析语法，没有批量执行。MAIN、BLOCKER、用户原稿及全部既有证据字节不变，只有9份既有导航和 `.gitattributes` 作授权维护。

从仓库根运行只读检查：

```powershell
py -3.12 -B history/docs/verify_ten_route_intake_20261020.py
```

在一个尚不存在的仓库外目录恢复科学布局：

```powershell
py -3.12 -B history/docs/verify_ten_route_intake_20261020.py --restore C:\Temp\lobachevsky-restore
```

恢复工具仅复制并核 SHA，不执行附件。原压缩格式、重复渲染与字体不属于恢复目标；数学正文与科学代码／结果的路径布局按原成员恢复。
