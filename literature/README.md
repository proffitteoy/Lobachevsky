# 文献导读与核查记录

<a id="cyclotomic-fixed-line"></a>

## 圆分路径与单嵌入周期判据（2026-12-14）

[一般分母条件证明稿](../proof/MAIN.md)使用两项新预印本输入。相应的[适用条件和待核验步骤](../proof/BLOCKER.md)分别对应 [M] 的双过滤测量与比较和 [Z] 的实现兼容性。OpenAI 两份 TeX 的署期均为 2026-12-09，作者目录标为 12 月 11 日版，[发布记录](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026)为 12 月 12 日。核对的是发布提交 `0a7d702ba75db81ba09de7600adeefcd637588c1`，未据此认定正式发表。

- [M，Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3176-L3202)，TeX blob `0c1be1d57179eb955a60112bd16245e8c94ee281`。核读 [§5 的状态和比较](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1950-L2652)、§8.1 的适用条件、§7 的行像估计及推论 7.2、定理 7.3 附近的论证。主线改用[负位段上的一个商](../proof/MAIN.md#transfer)，对照[标签归一化](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L6215-L6257)与[商长度读数](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L6471-L6518)。正增量及算术特化的上游估计未独立复审。推论 7.2 用在归档的[对称幂推论](../archive/routes/symmetric-powers.md#fixed-line)。[Lean 范围](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L24)未把一般周期关系定理列入 Comparator 陈述。
- [Z，Algebraic independence of odd zeta values](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L579-L595)，TeX blob `85c9ac99bbd20b719c83c7b5bed4edcec96eb200`。采用引理 3.1 的相容性，核对 §§2–5 中路径实现、扩张单射与比较的有关部分及附录 A 的相关构造。引理 3.1 在本题所需的[图表、子商与整类比较](../proof/MAIN.md#realization)见主稿 §3.4，未独立证明整个附录。原文的普通多重 ζ 值定理没有直接覆盖本题。
- [Deligne–Goncharov](https://arxiv.org/pdf/math/0302267v2)，2003-02-21 首稿，02-27 修订 v2，2005 年正式发表。沿用 `deligneGoncharov2003Tate`。核对命题 2.10、§§2.11–2.13 的有理分次与共轭、§§3–4 的路径模型与局部单值态射，以及 §§5–6 的 (5.11.4)–(5.11.5)、命题 5.17、6.6。
- [Neumann–Yang，§2](https://arxiv.org/pdf/math/9712225v1#page=5)，1995 年发表，1997-12-04 上传 arXiv v1。沿用 `NeumannYang1995Rationality`。复核第 5 页转述的有理 Bloch 群与 $K_3$ 的维数、Bloch–Wigner 调节子及[第 9 页](https://arxiv.org/pdf/math/9712225v1#page=9)的圆分基。[路径扩张对应的因子 $2$](../archive/routes/bloch-regulator.md#bloch)由本地稿计算。
- [Friedlander–Suslin](https://www.numdam.org/item/ASENS_2002_4_35_6_773_0.pdf#page=62)，2002 年期刊版，定理 13.6。[Voevodsky](https://arxiv.org/pdf/0805.4430v2#page=42)，2008-05-28 首稿，2010-02-09 修订 v2，2011 年正式发表，定理 6.17(1)。[Cisinski–Déglise](https://arxiv.org/pdf/1305.5361v4#page=88)，2013-05-23 首稿，2014-12-05 修订 v4，2016 年正式发表，核读 §7.1.7 和定理 7.2.24 的陈述。这些对照限于所用谱序列、有限系数比较及实现函子。

[权二扩张的有限层检验](../archive/routes/dyadic-splitting.md#sources)另核对 Voevodsky 定理 6.17(1) 的次数 $0,1$，以及 Cisinski–Déglise 定理 4.5.2、推论 5.5.4–5.5.5、§7.2 的完备化、心与有理化。Quillen 的有限生成定理与 Soulé 关于奇次 $K$ 群的同构按 Weibel，*The K-book*（2013）作者网站的 [IV 定理 6.9](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=59) 和 [V 定理 6.8](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=44)使用。这里只涉及扩张类，不覆盖主稿 §3 的图表比较。

## 有理双重级数、格点和与行列式（2026-12-12）

以下均按 arXiv v1 的首发日期记录。核读范围限于列出的段落，未核查后续修订与期刊发表状态。[格点和推导](../research/routes/gaussian-lattice-20261212/README.md)和[行列式估计](../research/routes/gaussian-lattice-20261212/hankel.md)由本地稿分别给出。

- [Nobuo Sato，2026-11-04，定理 1.1 与第 3 页](https://arxiv.org/pdf/2611.06002v1#page=2)。虚二次域射线类和增强二对数提供格点分组的动机。所有共轭上的调节子公式不能直接搬运单个实周期关系。
- [Morley Davidson、Aravind Raja，2026-12-02，式 (3) 和第 7 节](https://arxiv.org/pdf/2612.04171v1#page=9)。四组阶乘因子的乘积固定后，逐素数选择行列分配以估计局部秩。另行考虑的半周期线性节点需要新的反射论证。格点行列式用同余卷积消去低项，未移用该文关于 $\zeta(3)$ 的数值常数。
- [Veekesh Kumar、Riccardo Tosi，2026-10-30，定理 1](https://arxiv.org/pdf/2610.41458v1#page=1)。随着权重范围增大给出实 Dirichlet 特征非临界值中无理值数量的下界，不能指定两个权二值的比值。

## Borromean 环补空间中的尖点整数链（2026-11-24）

Jung–Reid 在定理 1.2 的证明中记下 Borromean 环群在 $\mathrm{PSL}_2(\mathbb Z[i])$ 中的指数为 $24$。Purcell 的定理 9.20 给出用极限球面截断边长书写的理想四面体 Schläfli 公式，Futer–Guéritaud 引理 5.3 给出角坐标体积的严格凹性。由这些输入推出的整数链高绕数下界、局部边星及待证的外侧面配对条件见[研究稿 §7](../archive/routes/turks-head-volume.md#borromean-integral-cycles)。[Jung–Reid，预印本第 19 页](https://arxiv.org/pdf/2003.05427v1#page=19) · [Purcell，作者版定理 9.20](https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf#page=202) · [Futer–Guéritaud，引理 5.3](https://arxiv.org/pdf/1004.0440#page=17)

Fominykh 等在 §5.1 说明理想正则四面体镶嵌 $\{3,3,6\}$ 及其对称群。预印本 v1 首发于 2015-02-02，v2 修订于 2015-10-15，期刊版于 2016-04-06 在线发表。[蜂窝原文，v2 第 15–16 页](https://arxiv.org/pdf/1502.00383v2#page=15) · [期刊版](https://doi.org/10.1080/10586458.2015.1114436)

本地[厚层构造](../archive/routes/turks-head-volume.md#borromean-star-collar)沿这座镶嵌的轴展开，并把有限邻域的顶点移到高斯有理尖点。[不同轴的边星面配对](../archive/routes/borromean-star-face-matching.md)给出直接粘合的数量限制；[完整循环的边长判据](../archive/routes/borromean-edge-length-balance.md)给出四轴补面的候选。

矩阵标记取自 Matsumoto 的 Borromean 群描述，2005 年讲义 §5 的三个矩阵经 $z\mapsto-z/2$ 共轭便给出 m2 的群，2006 年期刊文定理 1 已给出其坐标中的同余判据。Tiwari–Verrill 的预印本 v1 提交于 2026-09-29，v2 修订于 2026-10-14；所用五矩阵与表示在 v2 附录 A.3 的**命题 A.4**。本项目按附件的具体标记推导了三个奇偶量的公式，并对照了原始面表。[Matsumoto 讲义](https://www.math.sci.hokudai.ac.jp/~matsu/pdf/semi.pdf) · [Matsumoto，期刊版定理 1](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms130101.pdf#page=9) · [Tiwari–Verrill，v2](https://arxiv.org/html/2609.36629v2) · [矩阵复核](../archive/routes/borromean-matrix-audit.md)

## 循环分支覆盖与接近零的共轭体积（2026-11-24）

- **八字结。** Porti 的例 2.6 给出子午线迹坐标下不可约特征曲线的二次方程。Hilden–Lozano–Montesinos-Amilibia 的锥多面体在角度 $2\pi/3$ 达到欧氏极限。Mednykh–Rasskazov（2006）的双曲体积积分可在作者 2010 年讲义定理 6 直接核对。利用该积分估计循环分支覆盖的共轭体积，是本项目的推导。[Porti，2017](https://numdam.org/articles/10.5802/wbln.18/) · [Hilden 等，1995，定理 6.3 及其后说明](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms020301.pdf#page=50) · [Mednykh–Rasskazov，2006](https://doi.org/10.3836/tjm/1170348178) · [作者讲义，第 19 页](https://www.math.sci.hiroshima-u.ac.jp/branched/files/2010/Mednykh/PresentationVolumesKnotsLinks.pdf#page=19)
- **结 $5_2$。** Abrosimov–Mednykh 定理 8.1 确定双曲锥角区间和欧氏端点 $\alpha_0$。Abrosimov–Kolpakov–Mednykh 定理 2.1 研究归一化极限 $\lim_{\alpha\uparrow\alpha_0}V(\alpha)/\ell(\alpha)^3$，其中 $\ell$ 是奇异核长，第 5.3 节给出 $5_2$ 的正值及最小多项式。其预印本 v1 首发于 2021-07-07，期刊卷年为 2024。Tran–Yadav 第 5.2 节给出用于辨认锥角色的 Riley 三次方程，正式版于 2026-05-25 在线发表。[Abrosimov–Mednykh，2021，定理 8.1](https://doi.org/10.4171/IRMA/33-1/20) · [归一化极限与 $5_2$ 算例](https://arxiv.org/pdf/2107.03275v1#page=8) · [2024 年期刊版](https://doi.org/10.1090/proc/16353) · [Tran–Yadav，第 5.2 节](https://link.springer.com/article/10.1007/s00031-026-09973-z)
- **指定角色的圆分特化。** Zannier（2010）命题 2.1 给出抽出同源因子后的幂映射拉回不可约性（PB）。同文定理 2.1 说明，定义于数域的圆分闭包且满足（PB）的覆盖，在有限个真挠陪集以外的挠点有不可约纤维。一维底环面上只需排除有限个点。预印本首发于 2010-01-18。同类的 Laurent 多项式表述见 Ferretti–Zannier（2007）命题 3.1。[Zannier，两条结果同见预印本第 6 页](https://arxiv.org/pdf/1001.3079#page=6) · [2010 年期刊版](https://doi.org/10.1215/00127094-2010-027) · [Ferretti–Zannier，第 465 页](https://numdam.org/item/ASNSP_2007_5_6_3_457_0.pdf#page=9)

## 闭全测地曲面、混合表示与填充核（2026-11-24）

[公共闭曲面与混合流形](../archive/routes/common-closed-surface.md)使用下列已定位的结果。两种切块的共同度量、覆盖次数的调整和所构造表示的体积公式见该稿的本地推导。

[变形与填充](../archive/routes/common-closed-surface.md#cusp-deformation-test)使用 Menal-Ferrer–Porti 推论 1.2、1.3 的完整点孤立性及外围迹局部坐标。Neumann–Zagier 的定理 1A、引理 4.1 给出几何填充的体积首项与经纬线复乘子之间的关系。一般表示上的一阶变分取自 Pitsch–Porti 定理 1，使用可微的外围三角化。Klaff–Tillmann 第 3 节也说明该微分可用于非几何分支。Francaviglia 期刊版命题 4.17 给出已下降表示在 Dehn 填充前后的体积相容性。这里推得的二次无理比属于两个填充改变量的首项。[Menal-Ferrer–Porti](https://doi.org/10.5802/ambp.306) · [Neumann–Zagier](https://doi.org/10.1016/0040-9383%2885%2990004-7) · [Pitsch–Porti，定理 1](https://arxiv.org/pdf/1704.01321#page=2) · [Klaff–Tillmann](https://arxiv.org/pdf/1309.6010v2#page=4) · [Francaviglia，第 437 页](https://www.dm.unibo.it/~francavi/lavori/art_vs_IMRN.pdf#page=13)

Raimbault 构造过同体积而不共度的混合双曲流形族，预印本首发于 2011-12-12，期刊版收录于 2013 年卷。这里只用其刊物摘要定位此前工作，当前两种有尖块的次数比判据在本地稿第 5 节另证。[预印本](https://arxiv.org/abs/1112.2484) · [期刊版](https://doi.org/10.1093/imrn/rns151)

- 叶圣奎报告提供了利用有限覆盖排除自交的思路。伍晓磊、叶圣奎论文 v2 推论 6.2（PDF 第 22 页）断言有限秩自由群与无限循环群的半直积具有循环子群可分离性。闭曲面的基本群需要更强的输入。Agol–Long–Reid 定理 1.1 给出 Bianchi 群的几何有限子群可分离性，同页推论 1.2、1.3 前分别记载八字结群和 Borromean 环群的指标 12、24。伍、叶首稿于 2025-04-19 提交，v2 于 2026-10-16 修订，期刊版发表于 2026 年 11 月。[伍、叶 v2](https://arxiv.org/pdf/2504.14192v2#page=22) · [期刊版](https://doi.org/10.1093/imrn/rnag260) · [Agol–Long–Reid，2001，第 600 页](https://web.ma.utexas.edu/users/areid/annals.pdf#page=2)
- Milnor 第 7.4 节给出两个 Bianchi 例子。Chu–Reid 第 2.1 节给出符号为 $(n,1)$ 的有理二次型的各向异性与对应算术格共紧性的判据。Mila 第 2 节、定理 3.1 给出沿等距全测地边界拼接及其伴随迹域的框架。[Milnor，第 167–168 页](https://library.slmath.org/books/gt3m/PDF/7.pdf#page=14) · [Chu–Reid，2021，第 2630 页](https://math.rice.edu/~ar99/agt_Chu_R_publish.pdf#page=6) · [Mila，2019 年预印本](https://arxiv.org/pdf/1911.13157v1#page=6) · [Mila，2021 年期刊版](https://doi.org/10.1093/imrn/rnaa114)
- Francaviglia 定理 1.1 保证尖流形同一表示的伪展开映射有相同体积。Bucher–Burger–Frigerio–Iozzi–Pagliantini–Pozzetti 定理 2 在边界分量基本群可和时给出二阶及以上相对到绝对有界上同调的等距同构；此处应用于尖端环面。Bucher–Burger–Iozzi 第 4.2 节和命题 6.1 证明前的三维公式把表示体积写成紧核相对基本类的配对。该文第 6.2 节另有同种全测地块循环拼接再折叠的实例，其表示体积是流形体积的指定有理倍数。[Francaviglia，2004](https://www.dm.unibo.it/~francavi/lavori/art_vs_IMRN.pdf) · [相对有界上同调，预印本定理 2](https://arxiv.org/pdf/1305.2612v1#page=3) · [表示体积配对与折叠实例，2021](https://doi.org/10.1007/s00208-020-02047-9)
- James Farre 在 v3 定理 1.1 给出稠密表示的有界体积类的半范数 $v_3$。定理 4.11 的证明在稠密与离散两种表示的比较中给出可检测差异的秩二自由子群。首稿于 2018-11-30 提交，v3 于 2021-03-10 修订，期刊版收录于 2022 年卷。Breuillard–Gelander 定理 1.1 保证连通半单实李群的稠密子群含二生成稠密自由子群。[Farre，v3 第 1、27 页](https://arxiv.org/pdf/1811.12761v3#page=27) · [Farre，期刊版](https://doi.org/10.1093/imrn/rnab078) · [Breuillard–Gelander，v2 第 1 页](https://arxiv.org/pdf/math/0206236v2#page=1)
- [钻孔尖端与填充核管的比较](../archive/routes/turks-head-cone-periods.md#core-cusp-comparison)使用 Hodgson–Kerckhoff 引理 5.9 后针对锥流形给出的 Schläfli 公式。Champanerkar–Kofman–Purcell 定理 2.3 给出三股 weaving 链环连同辫轴的补空间体积，引理 3.6 的证明给出辫轴子午线的覆盖次数。[Hodgson–Kerckhoff，2008，第 1082 页](https://msp.org/gt/2008/12-2/gt-v12-n2-p09-s.pdf#page=50) · [Champanerkar–Kofman–Purcell，2016，第 3308、3315 页](https://www.math.csi.cuny.edu/~ikofman/weaving-AGT.pdf#page=8)

## 十路线与已拉取 PR 的来源边界（2026-10-20）

[本批接入记录](../history/docs/ten-route-intake-2026-10-20.md)定位13包、8份单独输入、PR #4及Smith固定提交。全部来源清单、证明与原复核按确切版本保留；线路⑥完整新稿与旧ZIP分开，尚缺最终认证附件。新的Stieltjes、Borel、圆分纤维、Padé、CDT等外部引用均按原稿的定位保存，本次未重新审读外部全文，也未新增未核实BibTeX条目或文献优先权结论。科学验证只覆盖所列5份本地标准库程序，不等于外部同行审稿。

## 2026-10-18 本地成果的来源与复核边界

新增10目录的正文及现存证据见[主题阅读目录](../research/structural-period/README.md#local-results-20261018)。本批整理沿用原报告所列仓库来源、方法来源和本地复核，不新增外部全文审读、文献优先权主张或BibTeX条目。各 `REVIEW_*.md` 所称“独立”是原记录描述的内部推理／程序路径，不升级为外部同行审稿；保存的审查时SHA只对其所绑定版本生效。

N12 的二／三阶、四阶与任意阶块是同一自然矩阵的逐步发展；密集零点平方稿之后的半周期全处界及非零性在后续算术前沿稿交付。旧复核对当时缺项的描述保留为版本事实，不用来否定后续证明。体积的特殊值来源与正矩方法仍按原稿使用；source的修复限制、原芽算术和半整数交织分属不同对象。

本次静态核对41条可解析版本绑定，36条匹配、5条指向较早source稿／脚本；另记录探针47项v2缺件与现存43项结果的区别。没有用重写SHA、改原结果或重新运行来消除版本差异。具体指纹和出处见[整理清单](../history/docs/local-research-organization-2026-10-18.json)与[证据边界](../history/docs/local-research-organization-2026-10-18.md#evidence-boundary)。

**2026-10-06 本地 source 三轮贡献：** [前置连接](../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md#sources)、[完整返回](../research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md#sources)、[滤波与有限部公式](../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#sources)和[限定输入评价](../research/routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md#sources)继承固定提交 `995355a` 的原核、source 更新、三矩实现及 adjoint 规范。七份前置仓库来源与固定提交一致（仅工作区换行不同），手工 witness 的完整3×5原块经符号比较。DLMF §§5.4、5.5、5.11、5.15、16.8及24.4是原稿背景来源；本轮未新增外部全文审读、独立优先权调查或 BibTeX 条目。新增公式的证明归属提交正文，有限重跑只覆盖所列程序范围；详情见[接入记录](../history/docs/source-three-intake-2026-10-06.md)。


**2026-10-05 核格与块递推来源：** [完整稿来源](../research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md#sources)定位 Stacks Project [Lemma 15.22.11 (0AUW)](https://stacks.math.columbia.edu/tag/0AUW) 的 Dedekind 无挠模局部自由性、[DLMF §18.9](https://dlmf.nist.gov/18.9) 的 Legendre 三项关系及 [SymPy normal forms](https://docs.sympy.org/latest/modules/matrices/normalforms.html) 文档。公共行行列式理想身份和末端递推由本稿直接推导，不将其归于上述外部条目。本机审读提交内容及重放有限证书，未新增外部全文审读、优先权核查或引用数据库条目；[接入记录](../history/docs/kernel-lattice-intake-2026-10-05.md)说明实际验证范围。

**2026-10-05 条带压缩与 CRT 来源：** [完整稿来源](../research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md#sources)及[接入记录](../history/docs/strip-reduction-intake-2026-10-05.md)区分本稿的条带、整数行替换和有限矩形 CRT 推导，与继承的连续 Hilbert 清分母方法。原作者只查阅 Ariznabarreta–Mañas 的 [arXiv:1503.04786](https://arxiv.org/abs/1503.04786) 摘要，未援引未审正文定理，不宣称文献优先权。本机审读提交内容并复算有限证据，未新增外部全文审读或引用数据库条目。

**2026-10-05 饱和商核心算术来源：** [新阅读版来源](../research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md#sources)使用普通素数定理并定位 [DLMF §27.12](https://dlmf.nist.gov/27.12)，局部两层、同商质量组合及截断缺陷证明在提交正文。原作者另查 Ariznabarreta–Mañas 论文 [arXiv:1503.04786](https://arxiv.org/abs/1503.04786) 的元数据与摘要，未引用未审全文定理。本机审读提交证明并重放计算，没有新增外部全文审读或优先权调查；引用数据库、PDF 清单及外部文献审定状态保持。详见[接入记录](../history/docs/core-arithmetic-intake-2026-10-05.md)。

**2026-10-05 双变量与精算续推来源：** [新阅读版](../research/routes/continuation-20261005/REPORT_READABLE_ZH.md#evidence)仍引用既有 [DLMF §18.12](https://dlmf.nist.gov/18.12) 的生成约定；乘积域几何、双变量截断、全有理格引理和整数证书由提交正文提供。来源 Git blob 与包内哈希已核对，未新增外部文献全文审读或优先权调查；不升级引用数据库和 PDF 清单的审定状态。详见[接入记录](../history/docs/continuation-intake-2026-10-05.md)。

**2026-10-05 五路线续推来源：** [阅读版 §4](../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md#route4-saturated)引用既有 NIST DLMF 的 [18.12.7](https://dlmf.nist.gov/18.12.E7) 作为 Chebyshev 生成公式来源；尾界、试探空间、Schur 证书与分母接法由提交正文推导。本机只审读报告并重放其有理核恒等式及有限证书，没有独立审读该网页全文或调查优先权，不扩充已核实 PDF 清单或升级文献审读状态。具体边界见[接入记录](../history/docs/five-routes-intake-2026-10-05.md)。

**2026-10-04 tensor Jacobi 核验：** [新辅助数正文与核验范围](../research/routes/tensor-jacobi-20261004/verification-summary.md)使用既有 NIST DLMF 条目的 [Table 18.3.1](https://dlmf.nist.gov/18.3) 与 [§18.9](https://dlmf.nist.gov/18.9)，核对 Jacobi/Legendre norm、首项系数及递推规范化；压缩 determinant、log 端点控制和完整分母因子在项目正文独立证明。未新增外部 PDF，未声称这些公式证明原猜想。

**N=12 新报告对既有文献的使用：** [2026-09-23 接收记录](../history/docs/research-intake-n12-2026-09-23.md)引用现有 [SZ25] 的 Table 2／Guillera–Rogers 归一化及 [CDT25] Theorem 2.1 的条件。报告列明其核查范围；本轮整合没有把这些较广的核查声称追加为本仓库已独立审读的 PDF 范围，也没有新增外部文献条目。

**2026-09-23 新增主线文献：** [SZ25] Zhi-Wei Sun、Yajun Zhou, *Fast converging irrational series for $L(2,(d/\cdot))$*, [arXiv:2506.01865v3](https://arxiv.org/abs/2506.01865v3)，首稿 2025-06-02，v3 2025-07-14。已保存 [20 页 PDF](sources/sun-zhou-2025-v3.pdf)，核对 Theorem 1.2(b) 与 (1.17)–(1.18)，PDF 第 3–4 页；它提供 $G$ 与 $L(2,\chi_{-3})$ 的共同级数表达，不证明其比值无理。[N=12 约化](../archive/n12/N12_REDUCTION.md) 记载仓库推导。下文的“11 项、8 份 PDF”是 2026-09-22 首轮快照统计，不含本次新增。

核查日期：2026-09-22。共整理 **11 项文献（含 2 项待分辨的延伸线索），8 份公开 PDF 已保存**。全文已保存不代表已完整审查证明；下面明确记录本轮阅读范围。版本、页数和 SHA256 见 [manifest.json](manifest.json)，可引用条目见 [references.bib](references.bib)。

## Source 重构的既有局部文献输入

[2026-10-04 审读记录](reviews/source-retraction-20261004.md)保存 Beukers–Heckman (1989) 印刷页327、329–330的原作者核对范围：非整数 excess 的局部结构，保留共振参数的 Levelt 等价边界。统一返回、一阶参数 jet、整多项式及投影由本地新稿推导。本次整理复用此范围，没有重新声称审读外部 PDF、增加外部定理或改动引用数据库。

## 建议阅读顺序

先读 [T] 的猜想原文和 [LL] 的现代问题分解，再读 [CDT24] 的主定理。[M83] 和 [GMR11] 是需要补齐全文的经典基础。[P24]、[CLM+26] 用于几何背景。

| 编号 | 文献及来源 | 本轮核查范围 | 本地文件 |
|---|---|---|---|
| T | J. W. Milnor, **Computation of volume**, in W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, Chapter 7. [SLMath 原始讲义](https://library.slmath.org/books/gt3m/PDF/7.pdf) | §7.1；A/B 位于印刷页 159、PDF 第 5 页；基本恒等式及小规模数值搜索说明 | [PDF](sources/thurston-ch07.pdf) |
| M83 | J. Milnor, **On polylogarithms, Hurwitz zeta functions, and the Kubert identities**, *L'Enseignement Mathématique* 29 (1983), 281–322. [DOI](https://doi.org/10.5169/seals-52983) | DataCite 书目核实；全文下载失败。其他论文的参考文献中偶见 “their Kubert identities”，这里采用档案登记标题 “the Kubert identities” | 未下载 |
| GMR11 | S. Gun, M. R. Murty, P. Rath, **On a Conjecture of Chowla and Milnor**, *Canadian Journal of Mathematics* 63(6) (2011), 1328–1344. [DOI](https://doi.org/10.4153/CJM-2011-034-2) | Crossref 书目；维数下界由 C12 第 2 页及 LL 第 2 页交叉核查。本轮未读原论文全文 | 未下载 |
| C12 | T. Chatterjee, **On the dimension of Chowla-Milnor space**, *Proceedings of the Indian Academy of Sciences — Mathematical Sciences* 122(3) (2012), 313–317. [arXiv v1](https://arxiv.org/abs/1308.6445v1) | 5 页短文的第 1–3 页：引言、主定理、余切导数公式；正式发表年 2012，arXiv 上传年 2013 | [PDF](sources/chatterjee-2012.pdf) |
| P24 | A. Papadopoulos, **Some footnotes on Thurston's Notes “The Geometry and Topology of 3-manifolds”**. [arXiv v1](https://arxiv.org/abs/2402.08302v1) | §7，PDF 第 21–23 页；历史背景和 Milnor 1978 手稿的记载。此处引用预印本，未独立核实最终书籍版页码 | [PDF](sources/papadopoulos-2024.pdf) |
| CDT24 | F. Calegari, V. Dimitrov, Y. Tang, **The linear independence of 1, ζ(2), and L(2, χ−3)**. [arXiv v2](https://arxiv.org/abs/2408.15403v2) | 摘要、引言、Theorem A（第 3 页）、相关推论和参考文献；未完整审读 218 页证明 | [PDF](sources/calegari-dimitrov-tang-2024.pdf) |
| LL | L. Lai, J. Li, **A partial result towards the Chowla–Milnor conjecture**. [arXiv v2](https://arxiv.org/abs/2505.12687v2) | 第 1–3 页定义及 Theorem 1.5、证明结构、参考文献。首稿 2025-05-19，v2 更新 2026-04-09；不要只按文件名中的 2025 判断版本 | [PDF](sources/lai-li-2025.pdf) |
| CDT25 | F. Calegari, V. Dimitrov, Y. Tang, **Arithmetic holonomy bounds and effective Diophantine approximation**. [arXiv v1](https://arxiv.org/abs/2510.04156v1) | 摘要、§5.1、Theorem 5.1（第 15 页）；有效无理性度量。预印本上传 2025；PDF 有 2026 SIAM 版权标记，正式出版元数据待核实 | [PDF](sources/calegari-dimitrov-tang-2025.pdf) |
| CLM+26 | E. Chesebro, J. Lanier, E. N. McQuire, J. Morgan, J. S. Purcell, H. Segerman, **Volumes of ideal hyperbolic drums**. [arXiv v1](https://arxiv.org/abs/2602.22389v1) | 摘要、引言、Theorem 1（第 4 页）；理想双曲反棱柱体积公式。全文没有给出本仓库猜想的解决结果 | [PDF](sources/chesebro-et-al-2026.pdf) |


## 延伸线索：尚不能并入本猜想的直接进展

| 编号 | 文献及来源 | 核查内容和缺口 | 本地文件 |
|---|---|---|---|
| BG17 | J. I. Burgos-Gil, S. Goswami, **Higher Arithmetic Intersection Theory**. [arXiv v2](https://arxiv.org/abs/1712.10150v2) | 首稿 2017，v2 更新 2018-04-06。摘要和第 66 页以 Milnor 的二重对数值猜测为条件，讨论高阶算术交叉配对的非平凡性。其引用为 M82 第 21 页；涉及 $\alpha\in\mathbb Q(i)$ 的值，不能未经核查直接视为讲义有理倍角 A/B 的应用 | [PDF](sources/burgos-goswami-2017.pdf) |
| M82 | J. W. Milnor, **Hyperbolic geometry: The first 150 years**, *Bulletin of the American Mathematical Society* 6(1) (1982), 9–24. [DOI](https://doi.org/10.1090/S0273-0979-1982-14958-8) | Crossref 书目已核实；AMS PDF 入口 HTTP 403，未取得全文。需检查第 21 页猜测原文及其与 A/B 的关系 | 未下载 |

BG17 展示了值得追踪的算术几何联系，但其条件性结论不构成解决本仓库猜想的证据。

## C12 的具体结果

当奇整数 $k>1$ 且 $q,r>2$ 互素时，$\dim_{\mathbb Q}W_k(q)\geq\varphi(q)/2+1$ 与 $\dim_{\mathbb Q}W_k(r)\geq\varphi(r)/2+1$ 至少一个成立。它不是对每个固定模数都独立增加一维的定理，也不是本项目的 $k=2$ 问题结论。

## 原文、文本和引用的使用

- `sources/*.pdf` 是下载原件；不在其上写入批注或修改内容。
- 同名 `.txt` 是通过 pypdf 6.10.0 提取的搜索辅助文本，标有 `=== PDF page n ===`；控制字符已清理，版面和公式可能失真，引用应回到 PDF。
- 未下载文献的 `local_pdf` 在清单中为 `null`，不以空文件占位。
- 参考文献中提及的 Okada、Nesterenko、Fischler、Bloch 群和 Borel 调节子等是后续可追踪线索，本轮没有冒充逐篇核查。
- 这些材料仅作本地研究收集；如以后准备公开仓库，应先检查各 PDF 的分发许可。

## 2026-09-23 新成果包引用的待核查文献

以下条目来自 [新增资产接收记录](../history/docs/research-intake-2026-09-23.md) 所列三组成果包。本仓库尚未下载这些文献的 PDF 或独立核对所引定理、版本及优先权；现登记为引文线索，不计入上方首轮“11 项、8 份 PDF”的核查统计，也不加入只记录已查来源的 manifest.json。

| 编号 | 成果包给出的来源 | 待核查用途 |
|---|---|---|
| Mat98 | E. M. Matveev, 1998，[DOI](https://doi.org/10.1070/IM1998V062N04ABEH000190) | 固定底数对数线性形式下界；核对常数和适用条件 |
| Mat00 | E. M. Matveev, 2000，[DOI](https://doi.org/10.1070/IM2000V064N06ABEH000314) | 上述下界的后续版本 |
| CS | L. Caffarelli、L. Silvestre，[arXiv](https://arxiv.org/abs/math/0608640) | 调和延拓与分数阶算子背景 |
| KOS | R. Kenyon、A. Okounkov、S. Sheffield，[arXiv](https://arxiv.org/abs/math-ph/0311005) | Ronkin–Legendre 对偶与 Monge–Ampère 背景 |
| BS | F. Beukers、C. J. Smyth，[作者版本](https://www.maths.ed.ac.uk/~chris/preprints/beukers_smyth.pdf) | 曲线上单位根坐标点算法的完备性条件 |
| RZ | M. Rogers、W. Zudilin，[arXiv](https://arxiv.org/abs/1102.1153) | 相关多项式 Mahler 测度与椭圆曲线 L 值 |
| BRV | D. W. Boyd、F. Rodriguez-Villegas，[arXiv](https://arxiv.org/abs/math/0308041) | 调节子微分形式与 Mahler 测度 |
| O | T. Okada, Acta Arithmetica 38 (1980/81), 341–345 | 余切值无关性；成果包通过已收录 C12 间接引用 |

上述条目的 BibTeX 仅据成果包建立；使用其数学结论前须核对原文。Milnor 1983 的 Kubert 模块论证仍是

## 2026-09-24 一般 N 报告的外部引文状态

[一般 N 原报告](../history/submissions/2026-09-24/GLOBAL_CYCLOTOMIC_RESULTS_ZH.md)的 [S1] Fischler, arXiv:1202.2279v2, §4.3 Proposition 1，以及 [S2] David–Hirata-Kohno–Kawashima, arXiv:1912.03811v2, Theorem 2.1，属于提交者报告其已核对的来源；本轮整合没有取得或独立审读这两篇全文，故暂登记为待核查引文，不加入只记录本仓库已查来源的 manifest.json 和 references.bib。[S3] Lai–Li 与 [S4] Calegari–Dimitrov–Tang 已在上方目录，但本轮没有把报告所称的新阅读范围升级为本仓库独立核查。主报告关于一般 N 的核心结构命题给出了自身推导，引用这些论文不等于其完成定理已可直接套用。

## 2026-09-24 角色调节子报告的外部定理

[提交报告](../history/submissions/2026-09-24/CHARACTER_REGULATOR_RESULTS_ZH.md)引用 F. Calegari、S. Garoufalidis、D. Zagier, Bloch groups, algebraic K-theory, units, and Nahm’s conjecture, arXiv:1712.04887v3, Theorem 1.2 与公式 (7)–(8)，用于模 $p$ regulator 的单射性和根单位专门化。该阅读与适用范围是提交稿的陈述；本仓库本轮未独立取得并审读论文全文。因此暂列为待核查引文，不加入仅记录已核实来源的 manifest.json 与 references.bib。有限域检测器的本机复核也不替代对所引一般定理的审稿。

## 2026-09-25 核心攻坚报告的引文边界

[主报告](../history/submissions/2026-09-25/RESULTS_ZH.md)引用 NIST DLMF §18.5(i)、18.5.1 的 Chebyshev 表示与 §25.15 的 Dirichlet $L$ 函数标准背景；这些是提交者报告的来源说明，本仓库本轮未独立打开并审读网页。半周期导子公式、四项例外、素数阶 Frobenius 同余及最终代数基结论均为该报告自身推导，不能归为 DLMF 已证明的 Lobachevsky 猜想结论。暂不把这些网页加入仅存已核实 PDF 的 `manifest.json`。

## 2026-09-25 特殊分母技术报告的引文范围

[新增报告](../history/submissions/2026-09-25/LOBACHEVSKY_ATTEMPT_REPORT_ZH.md)列出 CDT、mixed-motive、Habiro、Iwasawa、Siegel lemma 与一篇 Catalan 无理性预印本等来源。这里保留它们作为**提交稿所述来源和待核对线索**；本次只核对原件、包清单与有限验证器，没有逐篇获取并审读外部论文。报告对预印本某个中间恒等式的反例不等于对其主结论的最终审查，更不能当成一般 $N$ 猜想的证明或反证。
## 2026-09-25 调节子审计的来源边界

[审计原稿](<../history/submissions/2026-09-25/RESEARCH_NOTE_ZH(1).md>)报告读到 Neumann–Yang §4、Goncharov 的相关猜想陈述以及 Calegari–Garoufalidis–Zagier 的指定定理与证明；本仓库此轮没有重新取得并逐页核对这些 PDF。该原稿明确表示 Ramakrishnan 1989 §7.1.2 和 Milnor 1983 原文未完整取得。文献接点只按提交稿的阅读范围引用，不能升级为本仓库独立核实的主猜想收尾定理。
## 2026-09-25 一般分母两轮的引文边界

[Legendre 原稿](../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)报告核对了 CDT 算术 holonomy 两篇工作、DLMF 的 Legendre 公式，以及 Habiro、Iwasawa 预印本中的指定定理和条件；[公因子原稿](../history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md)报告使用 DLMF 的素数定理背景，并检查 Fischler–Zudilin 2010 的有条件线性无关判据。这些阅读范围属于提交稿；本次整合核对了原稿与包的字节、有限验证器和本地证明接法，没有逐篇独立复审外部论文。Fischler–Zudilin 判据并不会自动产生所需公因子，CDT 的当前标准分母证书亦没有正余量；两者都不能列为已完成的主猜想定理。故不把这些新条目未经核验加入只记录已核实来源的清单。
## 2026-09-26 两轮报告的来源边界

[M=8 局部报告](../experiments/results/2026-09-26-m8-local/REPORT_ZH.md)引用 DLMF 18.5.7 的 Legendre 展开；[Rodrigues 报告](../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)引用 DLMF §§18.5、18.9 的 Jacobi/Rodrigues 公式和 §5.11 的 Gamma 比值渐近。本轮核对提交文本、包清单和有限验证器，未独立逐页审读 DLMF，也未审定文献优先权；这些引用保留为提交稿来源，不升级为已经外部核实的主猜想定理。

## 2026-09-26 两路线续稿的引文边界

[提交稿阅读版](../history/submissions/2026-09-26/RODRIGUES_TWO_ROUTES_READABLE.md)引用 Calegari–Dimitrov–Tang arXiv:2510.04156v1 §2 的 arithmetic holonomy 条件、Krattenthaler–Zudilin arXiv:1802.08856v2 §3 的 Thomae 群，以及 DLMF 的素数定理、Gamma 渐近和超几何变量变换。报告给出其使用的二次提升的直接积分推导。本轮复核了提交包、有限代码和主证明接法，没有独立审读上述外部论文全文；不把提交者对文献适用性的判断升级为已核实的主猜想定理，也不据此更新仅存已核实来源的清单。

## 2026-09-27 移动素数平方报告的来源边界

[新提交稿](../experiments/results/2026-09-27-prime-square-attack/REPORT_ZH.md)使用固定比例素数区间的标准素数定理，并将 DLMF §27.12 列为出处；另提到 Eskandari 的 Catalan 常数逼近预印本 arXiv:2609.26354v1，作为“变换时同时核算整性成本”的相关例子。报告未把该预印本的结论用于 Lobachevsky 线性无关性。本轮核对了提交材料、有限代码和仓库内引用关系，未独立审读该预印本全文；不把它登记为已核实的主猜想定理。

## 2026-09-28 群谱与联合投影报告的来源边界

[新原稿](../experiments/results/2026-09-28-joint-projection/lobachevsky_derivation_20260928.md)引用 DLMF §§27.4、27.10 的 Euler 乘积和周期函数背景，并列 Yamagata–Yamagishi 2016 的实圆分域整数环论文；还借用了用户三份笔记中的有效子空间、字符正交和 Abel 分部求和思想。本轮核对了原稿、脚本及有限计算，未独立逐页审读论文，也未以笔记或数值谱残差代替报告中群谱与整基论证的审定。这些出处只记为提交稿来源，不升级为已核实的主猜想证明。

## 2026-09-28 五路线报告的来源边界

[五路线原报告 §13](../experiments/results/2026-09-28-all-routes/REPORT_ZH.md)列 Sun 的 Catalan 预印本 arXiv:2609.04176v1、Wachs 的勘误说明 arXiv:2609.22339v1，以及 Lai–Li、David–Hirata-Kohno–Kawashima、Calegari–Dimitrov–Tang、Calegari–Garoufalidis–Zagier 的指定版本和定理。报告明确不采用有争议的 Catalan 无理性结论，也不把变模数维数下界、holonomy 条件或模幂单射直接套成固定分母点值无关性。本轮只核对提交稿、清单与本地有限复算，未独立重新审读六篇外部论文；故这些报告引文不追加到仅含已核实来源的 `manifest.json` 和 `references.bib`。

## 2026-09-30 五轮的来源与审读边界

[跨领域稿的来源页](../experiments/results/2026-09-30-crossfield/SOURCES.md)登记 Stanford Smith–McMillan 讲义、Higham 的 Schur 补文章、Daubechies–Saab 的误差整形、Rowland–Yassawi 与 Rampersad–Shallit 的自动机，以及 switched-system 背景。[二维 Mellin 原稿 §10](../experiments/results/2026-09-30-pascal-mellin/REPORT_ZH.md)登记 Brown arXiv:2604.20741v1、Krattenthaler 的 Borchardt 公式与 DLMF 素数渐近；[无限阶续推稿 §11](../experiments/results/2026-09-30-infinite-continuation/REPORT_ZH.md)登记 Kuijlaars 多重正交、Delaygue arXiv:1108.4352v1 的镜像整性判据、Laurent/Hankel–Somos、容量方法及 Uvarov 型压缩。

各提交稿列明其实际阅读范围。本次整合核对文本、来源关系、构造接口及有限代码，未重新取得并独立审读这些外部全文；不把它们追加到仅登记本仓库已核实来源的 manifest.json 与 references.bib。特别是 Delaygue 定理的条件仍按提交稿转述，稿内另给的坏系数推导应与外部定理适用性分开评估。Brown 的有理无理性判据没有直接提供目标周期的数域下降，Borchardt 只用于合法 primitive Cauchy 展开项，固定素数自动机也没有提供全部移动素数的统一高度。
## 2026-09-30 算法整合轮的引用边界

[算法整合原稿 §9](../experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md)只把 SymPy normalforms 官方文档、Rowland–Yassawi arXiv:1310.8635v2 和 Straub arXiv:2205.09902 的摘要/书目页作为工具背景。没有借这些引用断言完整 Rodrigues 分子的自动性。本轮核对本地来源、直接代数推导接法及有限实现，未重新审读两篇全文；没有新增外部定理作为主证明依赖，因此已核实来源清单和引用库保持原样。
## 2026-09-30 素数幂与闭合核查的引用边界

[素数幂原稿 §9](../experiments/results/2026-09-30-prime-power-lift/prime_power_lift/REPORT_ZH.md)记录提交者核对DLMF §25.15(i)（25.15.1、25.15.2、25.15.6）及§27.8、27.8.6，正文展开所需的有限字符矩阵、诱导字符与Euler乘积尾界推导。[闭合核查 §4](../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)记录读取CDT arXiv:2510.04156v1 HTML §2.1、Theorem 2.1及相关说明，未补齐目标所需输入和正预算。

本地整合检查两份正文的逻辑边界及有限实现，没有重新审读这些外部全文，不把提交者查阅范围升级为本地独立文献核验。Rowland–Yassawi仍是背景，未提供本对象的全局高度界。既有已核实来源清单与引用库保持原样。

## 2026-09-30 原解析证书审定使用的标准公式

[解析报告](../experiments/results/2026-09-30-analytic-certificate/REPORT_ZH.md)引用 NIST DLMF [§5.11](https://dlmf.nist.gov/5.11) 的 Stirling 展开及 [§5.12](https://dlmf.nist.gov/5.12) 的 Beta 积分。报告给出新渐近式的独立推导；标准公式引用不代表完整主猜想已有外部证明。

## 全素数与Frobenius审定的阅读范围

[Frobenius报告](../experiments/results/2026-09-30-frobenius-denominators/REPORT_ZH.md)及代数行基补篇核对 NIST DLMF §27.12 的素数定理/算术级数素数定理，并核对 CDT arXiv:2510.04156v1 §2.1 Theorem2.1及§2.2的分母输入、独立性与亚纯条件。没有声称完整复审CDT证明，也没有据此宣布得到点值无关性。报告内列出原始来源链接与实际阅读边界。

## 2026-09-30 结构性周期审查

[统一入口](../archive/routes/structural-period-bridge.md)及各篇来源节记录CGZ有限Kummer单射、Zhang精确模异常、DG全部嵌入实现、KRS2026符号/动机同构、de Jeu函数关系常数残项、BPS/Gao–Klingler变分边界、Vlasenko–Zwegers非模反例及Boyd类Mahler正周期约束。均区分定理结论与不能移植的假设；具体版本、页码与核对范围以各报告为准，没有将单个数值调节子单射写成已有定理。

进一步核查：[几何来源与表示体积](../research/structural-period/GEOMETRIC_DOMINATION_ZH.md)、[Campbell–Zakharevich 2024剪拼结构](../research/structural-period/SCISSORS_2024_SCOPE_ZH.md)、[Hurwitz/Barnes与Gamma刚性边界](../research/structural-period/BARNES_PERIOD_RIGIDITY_ZH.md)。来源节分别列明实际所读预印本版本、正式发表时间与未审全文的摘要项，不将对象同构或函数级结果转写为单个特殊值单射。

## 正定 Nahm 构造与新周期文献续读（2026-09-30）

- Garoufalidis–Scholze–Wheeler–Zagier, *The Habiro ring of a number field*, arXiv:2412.04241v2（2025-08-27）：核对 Definition1.4、Proposition1.5、Theorem5、式(31)、(36)、(40)–(42)、(115)–(123)及Remark3.11。扭曲模块及Gaussian扩域不能省略；Corollary1.10的记号/正规化疑点留在[适用性报告](../research/structural-period/HABIRO_COMPLETION_SCOPE_ZH.md)，不据此声称普通基域下降
- Garoufalidis–Zagier, *Asymptotics of Nahm sums at roots of unity*, arXiv:1812.07690v1，Ramanujan J.55 (2021)：核对Theorem3.1的正定、根阶及唯一正实解输入，不能替换成任意复解。新矩阵构造和参数界在[构造稿](../research/structural-period/POSITIVE_NAHM_REALIZATION_ZH.md)直接证明
- Huber–Wüstholz、Sertöz–Ouaknine–Worrell、Fischler–Rivoal、Snodgrass以及Bell–Coons–Rowland七份一手文献的版本和实际阅读范围见[专门来源表](../research/structural-period/E_OPERATOR_SOURCES.md)。2026 rapid-decay框架的整个上同调有理结构不提供单个周期单射，原点端点问题明确保留
- 理想drums论文arXiv:2602.22389v1本轮审读全文6页，并核查公式图像；新增[五项归约与形变审查](../research/structural-period/DRUM_DEFORMATION_ZH.md)。Yadush的2026讲座只找到摘要，具体恒等式未核验

本轮没有新增有限扫描；参考文献定理与本地一般构造分别标明，全部核心计算已有独立复核。

## 真实量子周期与平衡端点（2026-09-30）

- [descendant审读记录](../research/structural-period/DESCENDANT_PROJECTOR_LITERATURE_ZH.md)：Wheeler 2023博士论文、Garoufalidis–Zagier SIGMA 2024，以及Fantini–Wheeler arXiv:2410.20973的精确递推/已证与猜想范围；首次上传、作者副本和不同内部日期分别标明
- [量子积分来源](../research/structural-period/QUANTUM_INTEGRAL_LITERATURE_ZH.md)：GK20 arXiv:2008.12465v2的Theorems1.1–1.3、Corollary1.4给全实轴一致量子余项；直接核推另给L1导数控制，支撑本地实际目标主导证明。GK2013/2017、Fantini–Fenyes2025、Andersen2020的现成定理输入也已核查，不能跨越不同斜率和量子依赖振幅假设
- [平衡状态积分](../research/structural-period/BALANCED_STATE_INTEGRALS_ZH.md)从产品定义独立核验Φ反演，记录所读旧副本的文面不一致，并直接证明收敛、真实端点源、连续参数极点及局部端点周期；未据此宣称完整FW定理已经推广

本轮已证实际周期非零性，不等于原w整数格或原猜想无关性已经证明。新增文献与推导均通过[独立核查](../research/structural-period/QUANTUM_INTEGRAL_REVIEW_ZH.md)。

## 有理量子评价、Kummer类与曲率（2026-09-30）

- Garoufalidis–Kashaev, *Evaluation of state integrals at rational points*：首次预印本2014-11-22；本轮核读作者2015-05-28稿§2.1 Lemmas2.1–2.3及Theorem1.9，另核正式版CNTP9(3),549–582(2015)元数据。倾斜轮廓、固定过滤与精确轨道和为[本地推导](../research/structural-period/RATIONAL_INTEGRAL_EVALUATION_ZH.md)
- CGZ arXiv:1712.04887v3的Theorem1.2、式(7)–(8)、Lemma2.4和Proposition2.5已再次逐项核对。总符号系数不一定零，必须单独处理Cη(1)；普遍Kummer域不能冒称为Eℓ。[新识别](../research/structural-period/FILTERED_KUMMER_CLASS_ZH.md)明确固定F和增长Eℓ
- Di Vizio–Hardouin, *On Grothendieck conjecture on p-curvatures for q-difference equations*：实际读作者2011-12-28稿，arXiv首稿为2012-05-08。Theorem3.1、Theorem4.5、Corollary4.10及§5的不同q情形输入分别核查。[本报告](../research/structural-period/ARITHMETIC_CURVATURE_ZH.md)只应用函数域圆分曲率版本，不把点曲率、数的赋值或一条无限素数列当充分平凡性判据

新评价的非零性、条件代数性、S整性、相对范数与精确扩域次数已有两份独立审稿；它们未证明固定下降或主猜想。

## 模双、全纯cocycle与实际归一化（2026-09-30）

- Ni An、Stavros Garoufalidis、Shana Yunsheng Li，*Algebraic aspects of holomorphic quantum modular forms*：arXiv首稿2024-03-05、v2于2024-07-12修订；正式发表2024-08-05，Research in the Mathematical Sciences 11, 54，DOI 10.1007/s40687-024-00464-9。实际审读正式版§§1–5及Appendix A。Theorems1–4针对指定pretzel积分的分解、六阶递推、配对及cocycle；Theorem5为形式驻相。§5总引言与§5.2保留渐近比较及Habiro型算术，不是任意整charges积分的统一下降定理
- Garoufalidis–Wheeler，*Modular q-holonomic modules*，arXiv:2203.17029v1，2022-03-31。实际读取Definition1.1与Theorem1.2，pp.3–5；指定亚纯延拓定义不包含固定数域取值，推广到群的相应版本还要求Ω_T=I
- CGZ arXiv:1712.04887v3的Theorem1.2、式(7)–(8)及§2.2再次用于对称完成的ℓ≡−1层；本原根的ℓ次根此时为逆根，必须追踪循环重排和lift修正。原ℓ≡1的精确Kummer定理已在上一轮审定，本轮不重复登记为新增

[主报告](../research/structural-period/MODULAR_DOUBLE_NORMALIZATION_ZH.md)、[对称完成](../research/structural-period/MODULAR_DOUBLE_SYMMETRIC_COMPLETION_ZH.md)、[共同基准](../research/structural-period/MODULAR_DOUBLE_COMMON_BASE_ZH.md)及[审定记录](../research/structural-period/MODULAR_DOUBLE_REVIEW_ZH.md)区分文献定理、本地全参数证明和未完成的全局算术连接。

## q-Borel求和及原积分连接的边界（2026-09-30）

- Thomas Dreyfus，*Building meromorphic solutions of q-difference equations using a Borel-Laplace summation*：arXiv:1401.4564首稿2014-01-18、v3修订2014-09-22；审读下载件内部日期2018-07-11单独记录，不能代替预印本修订日期。正式发表IMRN 2015(15),6562–6587，DOI 10.1093/imrn/rnu137；出版元数据与提交历史已核对[arXiv记录](https://arxiv.org/abs/1401.4564)。实际审读Definition1.1、Lemmas1.3–1.6、Theorem1.10、Proposition1.14
- 本地[正规化推导](../research/structural-period/THETA_REGULARIZATION_ZH.md)取大底数Q=T⁻¹、μ=1/C、K=1，直接证明所需续延及螺旋增长界，明确完整T采样与1/C。文献保证的是同一辅助差分方程的亚纯求和解，不自动识别原指定轮廓积分
- Garoufalidis–Kashaev arXiv:1304.2705v1的§1.1、§2.1和Theorem1.1再次核读；[本核的实际残数](../research/structural-period/QUANTUM_QSERIES_BLOCKS_ZH.md)显示标准双晶格普通求和的具体失败，不将该文主族的收敛分解移植到本核

[独立审稿](../research/structural-period/THETA_REGULARIZATION_REVIEW_ZH.md)确认正规化候选的固定S Taylor格，同时保留I_b=R_λ未证、辅助z的q-Gevrey不能替代原b→0比较的限制。

## CM转移、Morita作者稿、有限刚性与连接（2026-09-30）

- Huang arXiv:2507.05792：v1首发2025-07-08、稿面07-09；v2于2025-09-01修订、稿面09-03并改题。已核两版及v2 pp12–15、23–28；相关全群自由作用、ordinary顶维体积配对步骤尚未核准，不据此宣判主定理错误。[CM报告与原文](../research/structural-period/CM_BLOCH_TRANSFER_ZH.md)
- Bolbachan arXiv:2010.06575v1：2020-10-13提交、稿面2019-09；实际读Definitions1.2.2–1.2.3、Theorem1.2.4及证明，始终使用Q系数resolution。Rudenko的限制—转移相容性另按Theorem1.2、Corollary1.3核读
- Gangl–Kontsevich，*A finite regulator map for the Bloch group*：已读作者官网12页稿并核第6页图像；作者稿与AMS正式章未逐页比对，元数据日期不替代数学版本号。粗商与CGZ细商严格区别。[作者稿限定与矩阵核查](../research/structural-period/FINITE_REGULATOR_MORITA_ZH.md)
- Hutchinson arXiv:2104.14413v4：引言及Theorem3.1核准R_ζ=c_ζ²；这不是有限调节子与单个Archimedean坐标的核比较
- Radchenko–Wheeler arXiv:2609.21892v2：首发2026-09-18、v2修订09-29、PDF内部09-30；实际审读§§1、3.1–3.2、4.1–4.3、5.1–5.5。[本向量反射测试](../research/structural-period/FINITE_QUANTUM_RIGIDITY_ZH.md)保留原点、metric、有限Fourier及非线性方程前提。Gun–Kandhil arXiv:2212.00376v1 §2/Theorem11作为cot半系独立性的交叉出处
- Garoufalidis–Wheeler作者下载稿的§2.3 Lemmas2.1–2.3、§3.3、§5.8 Theorem1.10另行核读；首页“35 May 2022”不能用作出版日期。Meikle–Olde Daalhuis arXiv:2510.24485v3（页眉2026-02-20、正文02-23）§1、§3 Theorem3.1用于比较求和框架，不预设本核有Cauchy–Heine表示。[实际连接检验](../research/structural-period/QUANTUM_THETA_CONNECTION_ZH.md)直接证明方向差和额外极点，未把辅助求和自动认作原积分

本轮只链接来源，不附源PDF。两份CM/Morita报告与参数族连接均有独立审定；族级反证和文献适用性限制不是原Milnor猜想证明。

## 量子环面简单性与约化模块（2026-09-30）

- Claude Sabbah，*Systèmes holonomes d’équations aux q-différences*：[作者24页原稿](https://perso.pages.math.cnrs.fr/users/claude.sabbah/articles/eqdfbis.pdf)，已核§3.2.1–3.2.2（PDF第21页）。作者书目列Lisbonne 1990会议论文集、de Gruyter 1992、125–147；Roques参考文献列1993，此处以作者原稿与章节定位，不将年份差异视作两个定理。真正采用的是量子环面简单性及明确的局部化证明
- Julien Roques，*Generalized basic hypergeometric equations*，Invent. Math.184（2011），499–528：[作者稿](https://math.univ-lyon1.fr/~roques/GqHE.pdf)§5.1 Propositions7–8及Sabbah引用。其等长度非零参数、两端regular singular的整体对象不直接覆盖当前合流算子
- Julien Roques，*On classical irregular q-difference equations*：[作者20页稿](https://math.univ-lyon1.fr/~roques/CIqDE.pdf)§4.2、§7.1 Theorems25–26。其显式GL结论有额外条件，当前报告没有据此断言GL_D；出版元数据未另行核定

[应用及系数域限定](../research/structural-period/REDUCED_QUANTUM_MODULE_ZH.md)与[独立审定](../research/structural-period/REDUCED_QUANTUM_MODULE_REVIEW_ZH.md)分别记录源文和本地推导。只链接源PDF，不复制文件；有理最小阶不等于特化值的算术次数。

[实际不规则扇区及审定](../research/structural-period/QUANTUM_IRREGULAR_SECTOR_REVIEW_ZH.md)是对原积分的直接轮廓、反射与双尾估计，新增非零投影不依赖把一般Newton理论误作指定解的投影定理。先固定小η再令后裔N趋无穷；不作未证联合极限或原特化值推断。

## 双边Jackson连接的文献边界（2026-09-30）

- Takeshi Morita，*A Connection Formula for the q-Confluent Hypergeometric Function*，SIGMA9（2013），050，13页，正式发表2013-07-26：[原文](https://sigma-journal.com/2013/050/sigma13-050.pdf)。已核方程(1)、两端基、Zhang公式(2)及新连接定理。其二阶2φ₀/2φ₁对象不等于本D阶双端不规则方程；q周期theta系数也不自动为算术常数
- Jinghong Lin、Yiming Ma、Xiaomeng Xu，*Explicit evaluation of the q-Stokes matrices for certain confluent hypergeometric q-difference equations*，arXiv:2412.02281v1，2024-12-03：[原文](https://arxiv.org/html/2412.02281v1)。已核Theorems1.1–1.2与方程(5)，分母参数非零假设不允许直接代入本C个零参数
- Dreyfus arXiv:1401.4564v3 的§1.2、§2.1 Theorem2.1、Lemma2.2、Corollary2.3已进一步核读。一般可逆亚纯基构造不评价本指定连续平均的有限基坐标；2014版本日期与所存PDF内部2018-07-11日期保持区别

[实际应用与显式F₀权重](../research/structural-period/QUANTUM_BILATERAL_JACKSON_ZH.md)以及[独立审定](../research/structural-period/QUANTUM_BILATERAL_JACKSON_REVIEW_ZH.md)严格区分固定anchor整系数、连续平均和原周期算术格。源PDF只链接。

## 有限theta配对与离散周期配对（2026-09-30）

Tarasov，*Bilinear Identity for q-Hypergeometric Integrals*，arXiv:q-alg/9709001：[已读v3原文](https://arxiv.org/pdf/q-alg/9709001)，页眉1998-08-28、正文日期1997-08-19。实际核查§2 generic条件(2.1)、Propositions2.3–2.4、Theorem2.9及引言的离散de Rham/椭圆周期配对说明。文献的非退化结论不能直接代入本例重复或零参数；当前[有限配对](../research/structural-period/FINITE_QUANTUM_THETA_PAIRING_ZH.md)通过显式divisor、Lagrange插值及真实CT配对独立构造，不借用未经验证的退化特例。

[两项数学核查及逐项系统审定](../research/structural-period/FINITE_QUANTUM_THETA_DUAL_REVIEW_ZH.md)给出版本记录。系数格是模双局部收敛格，未提供根单位特殊值的次数界。

## 椭圆丛分类与局部投影边界（2026-09-30）

Atiyah，*Vector Bundles over an Elliptic Curve*，Proc. London Math. Soc. (3)7 (1957), 414–452：[原文](https://math.berkeley.edu/~nadler/atiyah.classification.pdf)。已核Lemma15、Theorem5、Theorem7及Corollary、Lemma22；用于[整双解唯一性](../research/structural-period/QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_ZH.md)前，独立计算了全部flat twists的截面及正负次数。不能仅由有理差分模块简单性推断解析丛简单性。

Ramis–Sauloy–Zhang，*Local analytic classification of q-difference equations*，Astérisque355 (2013)：[原文](https://arxiv.org/pdf/0903.0853)，已核§2.2.3.1–2.2.3.2和Theorem2.2.4。形式规范直和与解析滤过不同；[局部投影报告](../research/structural-period/QUANTUM_LOCAL_PROJECTORS_ZH.md)保留了求和方向、螺旋极点及非整数斜率分歧的边界。

Garoufalidis–Zagier正式论文Lemma2.1的Pochhammer渐近另按有限分组重算，Theorem3.1的正定Nahm主导定理未移植到本双边和。[联合根单位边界审定](../research/structural-period/QUANTUM_ROOT_UNITY_PAIRING_REVIEW_ZH.md)区分外部首常数与尚未完成的全块渐近。

David–Hirata-Kohno–Kawashima：[arXiv:2010.09167v2](https://arxiv.org/html/2010.09167v2)，已核Theorem1、Remark1与定量判据；Zsigmondy 1892：[原文扫描](https://zenodo.org/records/2131326)，核印刷p283及真实例外。[收缩及高度审定](../research/structural-period/POLYLOGARITHM_CONTRACTION_REVIEW_ZH.md)保留Li₁/log伴生项、预Bloch的−[t]与独占素理想支持，未得到一般关系转换。

## Hyperbolic行列式与共同小点Padé（2026-09-30）

- F. J. van de Bult，*Hyperbolic Hypergeometric Functions*，2007博士论文：[原文](https://pure.uva.nl/ws/files/4364984/53985_vdbult_tekst.pdf)。已核§5.1/5.2规范、Definitions5.3.14–17、5.5.2、Theorem5.5.11末式及m=0说明，并渲染PDF181页/正文180页确认平方外1/2。文献level t=2κ，非κ；实际hook及B域另逐项核准。[应用与审定](../research/structural-period/QUANTUM_DETERMINANT_SELBERG_REVIEW_ZH.md)
- Carlo Viola、Wadim Zudilin，*Linear independence of dilogarithmic values*，MPIM2014-26原稿，正式J. Reine Angew. Math.736（2018），193–223：[原文](https://archive.mpim-bonn.mpg.de/1914/1/preprint_2014_26.pdf)。核Lemma2.6、Lemma3.3、Proposition3.1及相关轮廓；原文只给特定有理实参数独立性。[单点CM扩展及独立同伦/范数证明](../research/structural-period/CM_DILOGARITHM_EXTENSION_REVIEW_ZH.md)为本项目适用推导
- Stéphane Fischler，*Shidlovsky’s multiplicity estimate and irrationality of zeta values*，Journal of the Australian Mathematical Society105（2018），145–172，online2018-06-18：[正式论文](https://www.imo.universite-paris-saclay.fr/~stephane.fischler/caract.pdf)。实际核正文147–148页Theorems1.1–1.2；此处使用普通点数值导数行满秩，未假设每个对角Padé指标normal
- Fischler–Rivoal，*Linear independence of values of G-functions*：[作者稿](https://rivoal.perso.math.cnrs.fr/articles/gfndio.pdf)，所读PDF内部日期2018-02-25。第3页用于核查既有Chudnovsky小点/高度背景；该页所引1984/1985原文没有冒称已全文阅读。[共同Padé适用推导及限定](../research/structural-period/MULTILOG_HERMITE_PADE_ZH.md)不宣称small-point方向首创

源PDF只链接；新稿均有独立审定。完整det评价与小点联合独立仍不控制原固定period系数或单根Kummer下降。

## Eisenstein holonomy与G函数period连接（2026-09-30）

- Calegari–Dimitrov–Tang，*Arithmetic Holonomy Bounds and Effective Diophantine Approximation*：正式2026 ICM Proceedings vol.3，356–376，SIAM，2026-07，DOI10.1137/25m1806776。[正式记录](https://authors.library.caltech.edu/records/meecf-0zp15)已核Theorems2.1、2.6及Remarks2.5、2.8；2025-10-05预印本另记，不混用定理编号。2024 χ₋₃主文另核§2、§11–12的特定14函数输入，不冒称其已覆盖全M
- Berndt–Straub [secant Dirichlet/Eichler原文](https://arxiv.org/pdf/1406.2273)，核§§4–6及Example6.4；Brown [multiple modular values原文](https://arxiv.org/abs/1407.5167)用于标准代数周期归一化，全模群范围不直接替代任意级别定理；Garrett [Deligne特殊值讲义](https://www-users.cse.umn.edu/~garrett/m/mfms/notes_2015-16/07a_Deligne_conjectures.pdf)用于gamma/parity检验。theta、lambda、Legendre规范参见DLMF §§20.7、23.15、19.2
- Fischler–Rivoal，*On the values of G-functions*，Comment. Math. Helv.89(2)（2014），313–341，DOI10.4171/CMH/321：[作者全文](https://rivoal.perso.math.cnrs.fr/articles/gvalues.pdf)，已核Theorems1–3、6–7、§4.4、§7.2 Proposition3；连接常数属于值环和任意大半径表示不提供统一全共轭分母预算
- Fischler–Rivoal，*Values of globally bounded G-functions*，Proc. AMS147(6)（2019），2321–2330，DOI10.1090/proc/14402：[正式期刊稿](https://www.imo.universite-paris-saclay.fr/~stephane.fischler/GB.pdf)，已核2322–2323页Theorems1–3。同层边界绝对收敛不等于同层任意大半径，不能漏掉这一开放范围

[Eisenstein总审定](../research/structural-period/EISENSTEIN_HOLONOMY_REVIEW_ZH.md)保留实际模板像域限制与优化分母；[G函数连接审定](../research/structural-period/GFUNCTION_PERIOD_CONNECTION_REVIEW_ZH.md)明确apparent-singularity反例不能反驳ordinary-point定理。源PDF只链接。

## 几何线性形式与低分母辅助（2026-09-30）

- [Sun，2609.04176v1](https://arxiv.org/pdf/2609.04176v1)，2026-09-03；[Wachs，2609.22339v1](https://arxiv.org/pdf/2609.22339v1)，2026-09-16：现已审读这两个指定版本。全参数 dyadic 账本可重建，Sun 所需余子式实估计未补足；不能采用其标题中的无理性宣称。此前“未独立审读”的记录保留为历史
- [Eskandari–Murty–Nemoto，2510.20648v3](https://arxiv.org/pdf/2510.20648v3)，指定修订2026-08-29：已审读小 motive、period–log 分解及线性形式生成机制，未将其转述为 Catalan 无理性或一般 M 独立性证明。版本指纹见[来源记录](../research/structural-period/cyclotomic-geometry-qa/SOURCES.md)
- [Kraus–Roth，1405.0383v1](https://arxiv.org/abs/1405.0383)，首稿2014-05-02：核 Theorems1.1–1.2、Remark1.8 及第5页最优欧氏导数 Γ 公式，应用中的全 r,k 比较见[独立审定](../research/structural-period/EISENSTEIN_LOW_AUXILIARIES_REVIEW_ZH.md)。CDT 2024 v2 的矩阵式(2.5.2)–(2.5.3)及同余模函数有界分母的[UDC 作者稿](https://www.math.toronto.edu/dimitrov/UDC.pdf)§4.2、§7.1另核；显示的平坦矩阵限制不等于最优 τ♯ 结论

[几何完整审定](../research/structural-period/CYCLOTOMIC_GEOMETRY_REVIEW_ZH.md)确认正高极点族的任意固定方向最终非零，保留 primitive/正化不继承率排序及真实分母净量未证的边界。源 PDF 未复制。

## 完整素数层、薄群模板与 Selberg 残余块（2026-09-30）

- Krattenthaler–Rivoal，[Multivariate p-adic formal congruences and integrality of Taylor coefficients of mirror maps](https://rivoal.perso.math.cnrs.fr/articles/mirrormult.pdf)，arXiv:0804.3049v3，核 §1.1 Theorem1；Delaygue，[Arithmetic properties of Apéry-like numbers](https://arxiv.org/pdf/1310.4131v2)，所读 v2 日期2015-11-18，核 §1、Theorems1–2。其整值及全阶同余前提未被当前 p⁻² 矩自动满足；本研究首层由直接计算证明
- Hempel–Smith，[Uniformisation of the twice-punctured disc — problems of confluence](https://doi.org/10.1017/S0004972700003294)，Bull. Austral. Math. Soc.39（1989），369–387。已核印刷 p370 式(1.4)的 proximity 参数及容量倒数规范；在线日期2009不混作发表年份，小 puncture 渐近不套到大 J
- Bertola–Gekhtman–Szmigielski，[Cauchy Biorthogonal Polynomials](https://arxiv.org/pdf/0904.2602v1)，v1 日期2009-04-16，核 pp.6–9 Theorem2.1 的 kernel determinant 方法。真实残余块另由直接 Andréief/Gram 算子证明，未假设交错项全正
- [DLMF §§14.7、14.10](https://dlmf.nist.gov/14.7)核 Ferrers Q 的实支、Legendre 卷积余项和导数递推。CDT 主文另核 §8 (8.0.2) 的任意矩阵 τ♭♭ 与 §6 的积分 τ♯，不把两者与旧单调列证书混用

[完整素数层审定](../research/structural-period/GEOMETRIC_COMPLETE_SUM_ARITHMETIC_REVIEW_ZH.md)、[profile/模板审定](../research/structural-period/EISENSTEIN_PROFILE_TEMPLATE_REVIEW_ZH.md)和[残余块审定](../research/structural-period/RESIDUAL_MINOR_SELBERG_REVIEW_ZH.md)分别保留小素数/全实处、真实能量/全部地方、完整全 odd 预算的缺口。源 PDF 只链接；固定常数的严格有理脚本只认证相应常数，不承担主猜想证明。

## 本原插值、Cartier 与模板预算的追加核查（2026-09-30）

本次没有把新文献摘要当成证明：Hermite 分母按有限 cardinal 总阶、全根单位网格及整系数取余直接证明；[DLMF §4.6](https://dlmf.nist.gov/4.6)仅提供二项式展开背景，[§27.12](https://dlmf.nist.gov/27.12)用于 LCM 对数主项。Kummer 进位的逐素数账本、无 p 次根 Cartier 规范及完整边界和均由各稿逐式核对。

CDT 已列主文的整数行输入、积分 τ♯ 和任意矩阵 τ♭♭ 用于[能量基线](../research/structural-period/EISENSTEIN_ENERGY_BASELINE_REVIEW_ZH.md)与[全参数积分比较](../research/structural-period/EISENSTEIN_LOG_INTEGRATION_REVIEW_ZH.md)；没有将低分母行数量或容量正下界单独宣布为完整反证。[M-step 范围纠正](../research/structural-period/RESIDUAL_MINOR_SELBERG_REVIEW_ZH.md#11-追加独立纠正m-step-不保留关系检测)撤回原关系检测解释，保留积分和纯解析非零结论。无源 PDF 复制。

## 半周期核、p-ordering 与固定次数 Angelesco 接口（2026-09-30）

- Grinberg–Petrov，[1909.01965v5](https://arxiv.org/pdf/1909.01965v5)，v5日期2026-06-13：核 ultra triple 的负距离/任意权范围与 Theorems4.1–4.2。应用另有 residue-tree 直接证明；不把 envelope 最优性称为真实求和 gcd
- Neuschel–Van Assche，[1509.04542v2](https://arxiv.org/pdf/1509.04542v2)，v2日期2016-01-07、所读PDF内部日期2018-08-15：仅核 pp.1–2 的 Jacobi–Piñeiro 背景。重复平方参数不满足普通 AT 参数差前提，半周期核使用自足有限 Euler 变换
- Van Assche–Coussement，[math/0103131v1](https://arxiv.org/pdf/math/0103131v1)，2001-03-21，核 §2 印刷第5页 Theorem1；Kozhan–Vaktnäs，[2503.15122v1](https://arxiv.org/pdf/2503.15122v1)，2025-03-19，核 Definition3.2、Theorem3.3 与 Proposition4.6/Corollary4.7。这里只借正测度零点机制，真实渐近由固定维 moment/Vandermonde 与逐区间 Laplace 直接证明
- [DLMF 25.16.3](https://dlmf.nist.gov/25.16.E3)用于完整 prime-power 求和的 ψ(x)=x+o(x)。[预算审定](../research/structural-period/RESIDUAL_ODD_BUDGET_REVIEW_ZH.md)已重跑纯有理常数证书，不以有限 prime/minor 表推渐近

[显式cocycle审定](../research/structural-period/EISENSTEIN_EXPLICIT_COCYCLE_REVIEW_ZH.md)以完整 Mellin 推导为依据，未完成的 Sczech/Stevens 规范对照不作为论据。源 PDF 只链接。

## 有效period判零与同对象2-adic识别（2026-09-30）

- Oaku，[Algorithms for integrals of holonomic functions over domains defined by polynomial inequalities](https://arxiv.org/abs/1108.4853v2)，v2日期2011-10-29，核印刷p15 Theorem1、p18 Algorithm4及[作者勘误](https://www.lab.twcu.ac.jp/oaku/JSC2013errata.pdf)。实际signed实现用平方代换变成紧支撑光滑代数积分，直接Alg4；没有省掉proper support，也没有使用未修正Alg8。Chyzak [2011讲义](https://www.numdam.org/item/10.5802/ccirm.14.pdf) pp.23–24与Lairez [1404.5069v3](https://arxiv.org/abs/1404.5069v3) pp.1–2只作有效闭包背景，不替代当前相位/π/有限jet证明
- Beukers，[Irrationality of some p-adic L-values](https://webspace.science.uu.nl/~beuke106/padicL.pdf)，作者稿2007-01-23：核引言Θ、R定义，Cor4.5，Prop5.1，Theorem7.2、Cor7.3与Appendix。PDF p7半差公式漏1/2、p9证明末行ζ符号与定义不一致，已逐式重建并核正。只有经过同一Tate disk唯一性证明后，才把已知ζ₂(2)无理性用于本文Euler G₂
- 已列Calegari–Dimitrov–Tang ICM稿本轮另核§5 (5.9)–(5.11)：实连接有额外π²项，2-adic连接不同。不会将2-adic无理性搬成实Catalan结论
- [DLMF 18.5.2](https://dlmf.nist.gov/18.5.E2)用于Chebyshev U的规范；resultant符号由定义直接核算。峰点的扩域不是原圆分域的免费替代

[完整dyadic矩阵审定](../research/structural-period/RESIDUAL_MATRIX_DYADIC_SMITH_REVIEW_ZH.md)明确区分真实termwise公内容、最后2部和未控odd求和消去。[signed有效审定](../research/structural-period/PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)把一般holonomic工具限定为当前原始族的具体应用，没有宣称新的一般闭包定理。所有源PDF只链接。

## Dixon–Anderson、具体解最小化与有限域适用边界（2026-09-30）

- Rains，[Transformations of elliptic hypergeometric integrals](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p03-p.pdf)，Annals 171 (2010)，印刷175页Theorem2.1及176页determinant说明。当前原moment积分满足实际参数/交错域条件，并独立复核残数Jacobian；Anderson 1991仅记录出版来源，不声称逐页读取未获取原文
- Bostan–Rivoal–Salvy，[2209.01827v3](https://arxiv.org/abs/2209.01827v3)，v3标注2023-07-18，稿内日期2023-07-19，首次2022-09-05。核具体解minimization、Algorithm1、Theorem2.2及有效界；不是将任意factorization当成所选解的最小算子
- Beukers–Heckman，[Inventiones 95 (1989)](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf)，印刷331页Propositions3.2–3.3、332页Levelt Theorem3.5，用于通用目标函数模块。函数不可约不推出原数值period独立
- Greene [1987原文](https://www.d.umn.edu/~jgreene/papers/Hypergeometric_Trans.pdf) Theorems4.35、4.37，Evans–Greene [2009原文](https://www.d.umn.edu/~jgreene/papers/Evaluations_Hiroshima.pdf) Theorem1.4，Adolphson–Sperber [1601.05127v1](https://arxiv.org/abs/1601.05127v1) Theorem2.3、Proposition2.11，以及Varchenko [2010.11275v2](https://arxiv.org/abs/2010.11275v2) Theorem7.2、Corollary7.7，均核准确对象及适用条件。普通factorial和不能直接当字符超几何，generic非零和完整解基可逆也不保证特定Hankel compression非零
- Mattarei–Tauraso，[1012.1308v6](https://arxiv.org/abs/1012.1308v6)，首次2010-12-06、v6修订2011-09-22，正式发表J. Number Theory 133 (2013), 131–157；核v6引言式(2)、§§5–6的完整p−1截断与有限polylog机制；当前M4的p/4端点和含额外binomial，尚无合法直接移植
- [DLMF25.15](https://dlmf.nist.gov/25.15) 的有限Hurwitz表达、Euler因子、functional equation与L(1)非消失用于dyadic中性满射；这不是非临界L(2)独立性。CDT全共轭账本继续按已列作者稿Remark8.2.42的数域规范

所有新结论均附对应独立审稿。源PDF只给原文链接；显示证书、真实最小理想、同一关系运输和目标/误差的不同非零条件分别保留。

## Cartier 整格与微分 Galois 扩张（2026-10-01）

- Nicholas M. Katz，[Nilpotent connections and the monodromy theorem: applications of a result of Turrittin](https://www.numdam.org/item/PMIHES_1970__39__175_0/)，Publ. Math. IHÉS 39 (1970), 175–232。已审稿核§5定义(5.0.4)、Theorem5.1（190–191页）及Theorem7.2尤其(7.2.3)（200–201页）。相对于基底Frobenius twist的Cartier不等于triangle pair的边界上同调；一般零p-curvature也不自动给多项式整格余核、实际除p的高位或raw配对非零
- Daniel Bertrand，[Unipotent radicals of differential Galois group and integrals of solutions of inhomogeneous equations](https://www.imj-prg.fr/preprints/239.pdf)，Math. Ann. 321 (2001), 645–666，[DOI](https://doi.org/10.1007/s002080100243)。核作者稿§§1.1–1.2、PDF5–8页Theorem1.1及向量子群构造；稿未标明确修订日。当前tensor结果使用相应扩张的直接证明，未借用更深三层扩张结论

Dixon–Anderson与Beukers–Heckman继续按前列一手定位使用；新增的偶块、relative forcing、实际核及对称幂递推均附逐式审稿。只链接源PDF，不复制；cohomology商与所选cycle的零值、强形式关系与实际eta分别表述。

## 单lobe moment、Mellin同对象与完整Hadamard monodromy（2026-10-01）

- Pakovich，[On the polynomial moment problem](https://arxiv.org/abs/math/0205134)，Math. Res. Lett.10 (2003),401–410，第402页Theorem1：不可复合及两个端点等式均已核。该定理只先给固定振幅结论，C(n)忠实性另证
- Loeser–Sabbah，[41页作者稿](https://perso.pages.math.cnrs.fr/users/claude.sabbah/articles/det.pdf)，§1.2第7–8页Theorem1.2.1/Lemma1.2.2及§1.3第11页(1.3.2)–(1.3.3)。出版为Comment. Math. Helv.66 (1991),458–503；当前定位使用作者稿，不混出版页码。保留de Rham/solution对偶、dt/t的Euler移位及局部化torsion
- Pérez-Marco，[2011.10497v1](https://arxiv.org/abs/2011.10497v1)，2020-11-20，第2页Theorem1.1及§§2–3，使用完整integrable-singularity monodromy公式，不仅Darboux首项
- Heckman，[2015-12-08讲义](https://www.math.ru.nl/~heckman/tsinghua.pdf)，§3.2第62–65页Theorems3.8–3.9，核disjoint-spectrum、Levelt及rank-one目标monodromy。Dettweiler–Reiter [math/0305311v1](https://arxiv.org/abs/math/0305311v1)首次2003-05-22，PDF排版日期2018-10-30另记；Theorem1.2及Euler条件不能直接套在当前含扩张输入上
- Silverman，[1988原文入口](https://www.sciencedirect.com/science/article/pii/0022314X88900194)，JNT30,226–237；Graves–Weiss [2503.19144](https://arxiv.org/abs/2503.19144)引言用于区分abc条件与非Wieferich分布。本文端点校正不等于最终原raw密度
- Lai–Sprang–Zudilin，[2505.05005v2](https://arxiv.org/abs/2505.05005v2)，首发2025-05-08、v2为2026-05-26，第2页(1.1)与第17页谨慎的Calabi–Yau表述已核；仅作动机，不把当前rank4模块认同为该论文对象，也不把2-adic结果转成实zeta独立性

源PDF只链接，未复制。无有限参数扫描替代一般证明，未审的新Euler或endpoint模型不在本组。

## 卷积群比较、规范polar与Brown矩阵（2026-10-01）

- Katz，[Convolution and Equidistribution作者稿](https://web.math.princeton.edu/~nmk/mellin329.pdf)，第81–82页Theorem17.1；pure、translate及两个端点的unipotent条件已逐项核准。有限域convolution群与char0差分PV群分别证明
- Gabber–Loeser，[Duke 83 (1996),501–606原文](https://webusers.imj-prg.fr/~francois.loeser/gabber_loeser.pdf)，第505页char0范围、§§3.5–3.7的negligible商/middle image及§9的Mellin；与已列Loeser–Sabbah作者稿共同核同一Serre商及tensor结构
- Shenghao Sun，[1511.01393v1](https://arxiv.org/abs/1511.01393v1)，2015-11-04，后刊J. Algebraic Geom.26 (2017),513–555。核Proposition4.1.1、Remark4.1.3及comparison；只特化一个固定有限mixed tensor图，不取所有tensor或逐ell层坏集合的无限交。trait上使用从generic纤维运输的perverse心
- Brav–Thomas，[1210.0523v1](https://arxiv.org/abs/1210.0523v1)，2012-10-01，Theorem1及第4页d=16,k=8表；新增校准给明确conjugacy。齐次Z*Z性质不判可约原函数的指定向量stabilizer；full Euler使用已列Dettweiler–Reiter完整矩阵且保留actual kernel
- Francis Brown，[2604.20741v1](https://arxiv.org/abs/2604.20741v1)及[正式版Oxford ORA](https://ora.ox.ac.uk/objects/uuid:15b46bec-e678-4996-92a0-31740741c2d3)，正式发表2026-08-19，[DOI](https://doi.org/10.1080/10586458.2026.2695605)。核§§3、7、8，Lemma7.8在v1印刷23页、正式版印刷24页。对该lemma显示的一般矩阵简写给局部反例与精确补充条件，不判整个方法无效；本项目另证原数域真实格/全嵌入充分条件，未证明阈值

ordinary Ind的完整wreath证明和polar最高列取消均有自足逐式审稿。只保留原文链接，不复制PDF；新ordinary有限域稿及任意mixed word候选未纳入本组。

## 实际tensor、CT容量与Hankel单位块（2026-10-01）

- 既列Katz Chapter17 Theorem17.1、Loeser–Sabbah与Gabber–Loeser、Sun的fixed-diagram比较继续用于同一ordinary对象；[ordinary有限域审稿](../research/structural-period/PRIMITIVE_ORDINARY_FINITE_FIELD_KATZ_REVIEW_ZH.md)逐项核条件，[单角](../research/structural-period/PRIMITIVE_SINGLE_ANGLE_TENSOR_EXT_REVIEW_ZH.md)及[多角审稿](../research/structural-period/PRIMITIVE_MULTIANGLE_TENSOR_EXT_REVIEW_ZH.md)分别核joint群与实际求值。有限域群、char0比较及实际period列是不同步骤
- 既列Brown正式版§§3.3–3.5用于[CT全norm审稿](../research/structural-period/BROWN_CT_FULL_NORM_AND_CONTENT_REVIEW_ZH.md)；最大fractional Γ、同一CT联合域与未消Ξ_σ均显式保留，不据文献替代本项目未证的负阈值
- Christian Krattenthaler，[Advanced Determinant Calculus](https://arxiv.org/abs/math/9902004v3)，首次提交1999-02-01，v3修订1999-05-31；正式刊于Séminaire Lotharingien de Combinatoire 42 (1999)，B42q。核§2.7；原归一及p-adic单位条件在[最高层审稿](../research/structural-period/BROWN_ACTUAL_TOP_RANK_HANKEL_REVIEW_ZH.md)逐式另证
- Peter J. Forrester、S. Ole Warnaar，[The importance of the Selberg integral](https://arxiv.org/abs/0710.3981v1)，v1为2007-10-22，正式刊于Bull. Amer. Math. Soc.45 (2008)，489–534。核§1.1式(1.1)–(1.2)，未把实Selberg正性直接当有限域非零
- Wiesław Pleśniak，[Nearly optimal meshes in subanalytic sets](https://link.springer.com/article/10.1007/s11075-012-9578-6)，Numerical Algorithms60 (2012)，545–553，在线发表2012-04-26。核印刷547页Corollary3及其后Pawłucki–Pleśniak的UPC说明；[联合域审稿](../research/structural-period/BROWN_JOINT_LOCALIZATION_COST_REVIEW_ZH.md)只使用fat compact subanalytic集合的局部内尖条件，不外推任意集合的Bernstein–Markov性质

保留公开原文链接，不复制源PDF或未审稿。文献核读范围与本项目全参数论证、有限代数恒等式核验分开记录。

同轮[degree-2 bisector族](../research/structural-period/PRIMITIVE_BISECTOR_HERMITE_ZH.md)是自足新推导，独立审读分别核完整根单位网格、原域格、同period公式、全M真实率与Beta闭式；不新增未核文献依赖。Hankel后续未被该审稿覆盖。

## R27 cofactor prior art与原对象审查（2026-10-01）

- Timothy Ferguson，[Rational Approximations via Hankel Determinants](https://arxiv.org/abs/2003.10616v1)，2020，印刷p2 Theorem1。一般Hankel cofactor与Hilbert投影逼近是已有方法；[当前应用](../research/structural-period/BISECTOR_HANKEL_SHIFTED_COFACTOR_OUTLIER_ZH.md)另证本题signed分布和随N移位的统一正定，未取得算术height阈值
- Dettweiler–Reiter，[On the middle convolution](https://arxiv.org/abs/math/0305311)，2003，特别Lemma6.11；[实际residue审查](../research/structural-period/EULER_RESIDUE_NORMAL_CLOSURE_REVIEW_ZH.md)不将不可约满秩定理套给可约输入
- 既列Krattenthaler与Forrester–Warnaar仅用于指定determinant／beta identity；[原B审查](../research/structural-period/BROWN_B_EXACT_DETERMINANT_OBSTRUCTION_REVIEW_ZH.md)保持二维原整数B，不以经典正Gram替换

## R28 Pearson–Cauchy 的文献边界（2026-10-01）

U. Helmke、P. A. Fuhrmann，1989，Bezoutians，Linear Algebra and its Applications 122/123/124，1039–1097，[作者站点全文](https://math.bgu.ac.il/~paf/bezoutians.pdf)。共同审读核查 §2 Theorem 2.1、§3 Theorem 3.2 的 scalar polynomial model 与 Bezoutian 识别；不能直接套用于当前重谱及非不变 radical 压缩以证明非退化。见[完整审读范围](../research/structural-period/BROWN_ANOMALOUS_CENTERED_INDEPENDENT_REVIEW_ZH.md)。

## R29 忠实 forcing 基与 Pearson/Selberg 的使用范围（2026-10-01）

- Soumyadip Sahu，A note on the spaces of Eisenstein series on general congruence subgroups of SL₂(Z)，[arXiv:2312.10627v2](https://arxiv.org/html/2312.10627v2)，2024-07-15修订版。primitive residue 基、odd cusp常数项及§7.1 G-series区分已由[独立审读](../research/structural-period/EULER_PRIMITIVE_TORSION_FAITHFUL_FORCING_BASIS_REVIEW_ZH.md)核查；additive的有理关系完备性由本题另证
- M. Álvarez de Morales、L. Fernández、T. E. Pérez、M. A. Piñar，[A semiclassical perspective on multivariate orthogonal polynomials](https://arxiv.org/abs/math/0610153)，2006-10-04预印本，Definition3.1先假设quasi-definiteness。[实际双Pearson审读](../research/structural-period/BROWN_TWO_BULK_PEARSON_OPERATORS_REVIEW_ZH.md)不逆用结构关系证明有限域非退化
- 既列Forrester–Warnaar的[Selberg恒等式及收敛条件](https://arxiv.org/html/0710.3981v1#S1)用于新period determinant的精确归一；原real积分身份不是未证Smith秩的替代

## R30 Jacobi、Smith与普遍分母的来源边界（2026-10-01）

- NIST DLMF [18.5.7](https://dlmf.nist.gov/18.5#E7)、[18.3归一表](https://dlmf.nist.gov/18.3)用于formal Jacobi显式式。负参数specialization的合法性由本题另证的多项式恒等式和分母控制保证，见[审读](../research/structural-period/BROWN_HOMOGENIZED_JACOBI_INVERSE_AND_NORM_REVIEW_ZH.md)
- Richard P. Stanley，[The Smith normal form of a specialized Jacobi–Trudi matrix](https://math.mit.edu/~rstan/papers/jtsnf.pdf)，作者稿日期2016-12-27，Theorem1.1在Q[n]上。它与既列Krattenthaler的binomial determinant只作背景，不替代本题大素数Z_p specialization证明
- Wadim Zudilin，[Well-poised hypergeometric service for diophantine problems of zeta values](https://www.numdam.org/item/JTNB_2003__15_2_593_0.pdf)，JTNB15(2)，2003，593–626。端点分母稿仅列作特殊超几何整性背景，自足普遍模证明不借此移植实际entry整性

## R31 Jacobi与binomial-brick来源边界（2026-10-01）

- A. Heimonen、T. Matala-aho、K. Väänänen，An application of Jacobi type polynomials to irrationality measures，Bull. Austral. Math. Soc. 50 (1994)，225–243，[DOI](https://doi.org/10.1017/S0004972700013691)。已核对出版社19页原文；只作Jacobi构造背景，完整Beta误差及prime集合不能直接移植到本题moving triangle，[本题独立重证](../research/structural-period/BISECTOR_RADIAL_RODRIGUES_FILTER_ZH.md)
- C. Krattenthaler、T. Rivoal，On a linear form for Catalan’s constant，[作者原文](https://rivoal.perso.math.cnrs.fr/articles/catandrews.pdf)，arXiv:0810.1927。已核对11页原文的§3 Lemma1；双极点稿另证所需一阶integer-valued binomial-brick整性，不移用未匹配的well-poised变换或content结论，[准确范围](../research/structural-period/BISECTOR_FULL_PERIOD_DOUBLE_POLE_ZH.md)
- 本轮Kubert零period修正的distribution与Bernoulli规范在[正文及审读](../research/structural-period/EULER_KUBERT_NEUTRAL_EVEN_PHASE_ALL_DIRECTIONS_ZH.md)自足核对，不依赖从未知关系作Galois或字符投影

## R32 Abel正则化与Jacobi应用边界（2026-10-01）

- Wadim Zudilin，Approximations to -, di- and tri-logarithms，J. Comput. Appl. Math. 202 (2007)，450–459，[作者版](https://wain.mi-ras.ru/PS/poplog-JCAM2007-4author.pdf)，[DOI](https://doi.org/10.1016/j.cam.2005.04.076)。已核对§1 Lemmas1–3及解析延拓位置；本题step-M与独立zero order的算术、canonical Abel及contour另行自足证明，不移植该文的误差率
- C. Krattenthaler，Hankel determinants of linear combinations of moments of orthogonal polynomials, II，[出版社全文](https://doi.org/10.1007/s11139-021-00514-8)。在线发表2021-11-22，正式卷61（2023），597–627。Theorem1的基础orthogonal norms非零及具体moment multiplier是必要输入；本题chord-dependent incomplete-beta/Cartier correction尚未匹配该输入，不能由此推出actual A₁ rank
- Jacobi显式式与norm继续使用既列DLMF；本轮[B₁单位部分与实际扰动的区别](../research/structural-period/BROWN_HOMOGENIZED_SCHUR_JACOBI_CANCELLATION_ZH.md)已自足审定

## R33 一手输入与不能移植的结论（2026-10-01）

- Bhakta、Loughran、Rydin Myerson、Nakahara，The elliptic sieve and Brauer groups，Proc. London Math. Soc.126(6) (2023)，1884–1922，[出版社全文](https://doi.org/10.1112/plms.12520)。核§3.5 Lemma3.15的log-weighted prime sum及随后progression过滤；本题另用partial summation，不移用椭圆曲线特殊假设
- Yang、Wang、Kanemitsu，Determinant expression for the class number of an abelian number field，Kyushu J. Math.77 (2023)，237–254，[原文](https://www.jstage.jst.go.jp/article/kyushujm/77/2/77_237/_pdf/-char/en)。核§1 composite-modulus cotangent independence背景及Dedekind/Dirichlet框架；weight-one输入只用于本题代数残数非零，不替代weight-two猜想
- Bader–Onn，On some geometric representations of GL_n(o)，[arXiv:math/0404408v3](https://arxiv.org/pdf/math/0404408)，2012-10-05修订。有限局部环Hecke/incidence框架提供背景；本题p² projective fiber投影与SL action直接证明，不从GL不可约性跳步
- 已列Berndt–Straub [arXiv:1406.2273](https://arxiv.org/pdf/1406.2273)，§§4–6用于characters、parity及Eichler展开背景；本轮quadratic twist另核原G/η规范和实际old-factor作用
- 已列Krattenthaler [Advanced Determinant Calculus](https://arxiv.org/pdf/math/9902004)，Eq.(3.9)，与[Hankel moments II](https://doi.org/10.1007/s11139-021-00514-8)，Theorem1，分别用于新rank-one空间的Borchardt及固定degree Christoffel恒等式。它们不提供共同cofactor ideal或Smith费用定理

## R34 递推、quadratic与neutral来源边界（2026-10-01）

- Branquinho、Díaz、Foulquié-Moreno、Mañas、Wolfs，Integral and hypergeometric representations for multiple orthogonal polynomials，[arXiv:2407.15001v1](https://arxiv.org/html/2407.15001v1)，2024-07-20。核§1.4.2及§3.2.2；本题负且重复参数不满足其正权/AT前提，不能移植normality或Casoratian结论
- W. Zudilin，Quadratic transformations and Guillera’s formulae for 1/π²，[arXiv:math/0509465v2](https://arxiv.org/pdf/math/0509465)，2006-04-30修订，Theorem1式(5)。本题逐项核对终止指标、无零denominator及factorial normalization；只改写H_N，不自动变换full harmonic remainder
- P. Garrett，[Heisenberg groups over finite fields](https://www-users.cse.umn.edu/~garrett/m/repns/notes_2014-15/05_finite_heisenberg_ssw.pdf)，2014-10-19讲义，§7作为finite quadratic representation背景；本题intertwiner、谱、实际companion及selected-field descent直接证明。Eisenstein parity继续使用既列Berndt–Straub，原G/η规范另核
- Brown的新Hilbert inverse、Legendre log projection、endpoint corner与rank-k ideal结论均在正文和独立审读自足展开；不由已有fixed-degree Christoffel公式自动推出inverse费用或整个Schur谱的指数衰减

## R35 一手输入与精确可运行证据（2026-10-01）

- 重新核对已列Heckman [Tsinghua Lectures](https://www.math.ru.nl/~heckman/tsinghua.pdf)，2015-12-08，§3.2 Theorem3.8及Levelt说明。零启动parity证明只在避开4N或6N共振的generic参数上用不可约性，再以rational matrix identity特殊化；不声称整数N模块不可约
- Dense的full E/Q/B transfer由实际rational-function/Abel边界证明，不能只引用angular hypergeometric表示。三份exact SymPy脚本及其相互import均已发布，有限核验与all-N推导的角色分别记录
- Euler的Fricke/distribution、Bernoulli原模块与target gauge沿用已列原Eichler来源和已审实际规范；本轮all-word axis-affine正交为直接group-ring证明，不借未验证表示论分类
- Brown的arcsine/Schur主率、exact Li₁/Li₂ closure及tensor-Hilbert complementary-minor恒等式均在正文及配套独立审读展开；它们不提供未证明的actual cofactor-module upper。既有参考条目不重复登记

## R36 一手文献与适用范围（2026-10-01）

- Besser，[Finite and p-adic polylogarithms](https://arxiv.org/pdf/math/0006051)，2000-06-07 v1，Proposition2.1、Corollary2.2已核对：Coleman/finite polylog的整性及单位根residue，不运输指定complex period零
- Besser–Buckingham–de Jeu–Roblot，[On the p-adic Beilinson conjecture for number fields](https://arxiv.org/pdf/0707.3682v2)，首稿2007-07-25，v2为2007-11-19；Proposition4.17、Remark4.18的Abelian regulator结果不免除本项目comparison缺口
- Glasby–Lübeck–Niemeyer–Praeger，[Primitive prime divisors and the n-th cyclotomic polynomial](https://arxiv.org/pdf/1504.02598v4)，首稿2015-04-10，v4为2016-10-09；Lemmas5(c)、7(b)用于base4、M≥3的primitive prime。全原q resolvent非零另由正文unique-pole证明
- Krattenthaler，[Hankel determinants of linear combinations of moments of orthogonal polynomials, II](https://arxiv.org/pdf/2101.04225v5)，首稿2021-01-11，v5为2021-09-10，期刊2023；Theorem1沿用既有bib条目。所有monic/binomial finite-place corrections单列，不能将characteristic-zero公式直接当作modp unit theorem
- Adolphson–Sperber，[A generalization of the Hasse-Witt matrix of a hypersurface](https://arxiv.org/pdf/1701.04509)，2017-01-17 v1；其特定hypersurface矩阵的generic invertibility并未识别本项目endpoint Cartier矩阵，也不保证固定specialization全部moving primes非零

本轮只发布研究阅读稿与来源记录，不复制一手PDF。探索性higher-m phase、实际field下降和carry消元均依配套审读的严格量词引用；没有通过文献名称替代未完成的算术估计。

## N12 移植与一般体积／regulator 来源边界（2026-10-07）

十二分角的[链环剪拼研究稿](../archive/routes/turks-head-volume.md)使用 Vesnin–Mednykh (1995) 的四个形状与两座流形的等体积定理、Neumann–Yang (1997 年预印本，1999 年出版) 定理 8.5 的填充后 Bloch 类、Futer–Kalfagianni–Purcell (2008) 定理 3.5 的体积界，以及 Neumann (1998) 定理 2.4 的普通剪拼商。具体使用范围与原文链接见研究稿末节。

链环剪拼研究稿第 6 节使用 Francaviglia 期刊修订版的定理 1.2、定义 4.3 和推论 4.13，将允许退化项的拓扑理想剖分有向体积和与完整结构的体积相认。预印本 v1 于 2003-05-19 提交，期刊版发表于 2004 年。由此导出的剖分间隙与短核论证见研究稿。[作者的期刊版](https://www.dm.unibo.it/~francavi/lavori/art_vs_IMRN.pdf#page=9) · [预印本记录](https://arxiv.org/abs/math/0305275)

[锥角闭路研究稿](../archive/routes/turks-head-cone-periods.md)使用 Zagier (2007) 第一章 §3 对 Bloch–Wigner 函数的单值性，以及 Binyamini–Novikov–Zak (2024) 的限制 Pfaffian 分块计数。就后者核对了 2022-02-10 首发的 arXiv v1 第 2 页定理 2、基本块定义及限制 Pfaffian 结构的适用条件；期刊版于 2024-03-05 在线发表。[定理原文](https://arxiv.org/pdf/2202.05305v1#page=2) · [期刊条目](https://annals.math.princeton.edu/2024/199-2/p05)

同稿第 7 节在估计宽窗口内必须使用的权重数时，使用 Jia (1996) 在 Acta Arithmetica 76，第 21 页给出的几乎所有短区间素数下界。核对了主定理中的 $1/20+\varepsilon$、例外数与素数个数的定量陈述。[论文原文](https://matwbn.icm.edu.pl/ksiazki/aa/aa76/aa7613.pdf#page=1)

出处全文仍在[三份原稿及阅读稿](../research/structural-period/README.md#general-three-index)，固定版本、下载SHA及实际核对范围见[统一收据](../research/routes/general-regulator-20261007/INTAKE_REPLAY.json)。提交者更广的“已读取”记录保留；下列只描述维护者此次取得原文后实际核对的选定命题。

- OpenAI `openai/math` 的 `nonvanishing.tex`：[源码入口](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/nonvanishing.tex)，固定 blob `0fc7c72efd7643026c914a5b77987005765544fb`。已取得该blob并核验Git对象身份，检查回文基、Frobenius抽取、三个48×48块及有限例外；只借组织方法，不以 Catalan 无理性为前提，main 链接仅是可浏览入口。
- Neumann–Yang，[arXiv:math/9712225v1](https://arxiv.org/pdf/math/9712225v1)，1997-12-04；复用既有 `NeumannYang1995Rationality`，正式1995年与后补arXiv年份分开。重新取得12页PDF，核第5、8–10页Borel表述、Corollary3.2、圆分基／Milnor单嵌入表述、Proposition4.3，未重新审定全部正文。CM负空间的复regulator实部模有理格为零不给新约束。
- Gun–Kandhil–Philippon，[arXiv:2212.00366v1](https://arxiv.org/pdf/2212.00366v1)，首发2022-12-01，*On linear independence of Dirichlet L values*。核第6页Theorem19转述Okada：$k=1$、$N>2$、primitive半代表与系数域$\mathbb Q$。没有新增Okada原文审读或把weight-two猜想当定理。提交稿另列JNT244(2023),63–83，本次未重新核出版元数据。
- Futer–Guéritaud，[arXiv:1004.0440v2](https://arxiv.org/pdf/1004.0440v2)，v2为2010-11-09。核第16–17页Lemmas5.1、5.3及正角／每四面体角和条件；有符号独立径向变量不满足严格凹性前提。提交稿另列正式2011年，本次未重新核出版元数据。
- He–Lee，[arXiv:2510.21515v2](https://arxiv.org/pdf/2510.21515v2)，2025编号；提交稿列v2为2026-01-07。核第4–5页Conjecture1.3、TheoremB、Remark1.4与§1.2：单特征提取继续依赖分裂／线性无关假设，较弱版本也有假设。PDF未显示完整时间线，提交稿日期不冒称本次新核元数据。

一手PDF只在外部审读目录暂存，正式库保留版本链接、下载指纹与命题范围。本次未重新取得Thurston、DLMF或Iwasawa全文，对应来源继续按提交者审读引用。

## 自然矩阵与压缩／插值的来源边界（2026-10-09）

[第一原稿来源](../research/routes/five-routes-20261009/REPORT_READABLE_ZH.md#sources)与[后续原稿来源](../research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md#sources)保留提交者自己的阅读范围。维护者取得六份 OpenAI TeX 并匹配各自冻结 Git blob：Catalan odd-primes 383–507行；π interpolation 1–63及determinant 152–229；quasi-Riemann 48–130及150–245；CM Hodge introduction 1–45；Deligne–Drinfeld introduction 1–98。仅核对被移植接口：完整列池两层费用、对数曲线坐标互异与整函数平移、目标特征乘性、纯Hodge类及奇权形式自由性；没有审定这些手稿主定理或重建Lean。

项目 `research/status.md` 和 `proof/lemmas/05-denominator-ideal.md` 的Git blob分别匹配后续来源所列 `beeca847977123511c66d1b175a341cd1d4a236b`、`9a6d0f8bc2158e38f801dbe99e040bb45aaaa6c5`；先前报告／程序的SHA也匹配。已重读一般Smith公式与既有Bézout正则化的相应段落，明确复用而非登记为新定理。

Dupont 2024 的混合Tate介绍与 Li Lai 2026-10-05 手稿只按提交所给HTML定位和范围保存，维护者本批未重新获取或审定这两篇全文，未借用其重大主定理。新一般公式的支撑是提交正文及内部审读；有限复算只检验所列参数和实现。详细版本指纹、核对结果及局限见[统一收据](../research/routes/schur-hankel-20261009/INTAKE_REPLAY.json)和[接入记录](../history/docs/schur-hankel-two-intake-2026-10-09.md)。本批未新增声称外部全文已审定的BibTeX条目。
