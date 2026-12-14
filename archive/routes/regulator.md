# Regulator 路线与特例方法审查

角色：保存有价值的替代路线与失败接法，供重新研究；不参与原 [MAIN](../rodrigues/MAIN.md) 的依赖链。

## 已得结构与缺桥

[角色调节子报告](../../history/submissions/2026-09-24/CHARACTER_REGULATOR_RESULTS_ZH.md)给出全部嵌入 regulator 的非退化、标准奇循环单位及模 $p$ 幂类满维。这些结论没有给出指定一个实评价的单射性。

要由该路线证明主猜想，仍须独立建立：指定实嵌入中的周期关系，迫使标准根单位首项在无限好素数上发生固定幂下降，随后才能接上模幂检测。[审计](<../../history/submissions/2026-09-25/RESEARCH_NOTE_ZH(1).md>)与[修复报告](../../history/submissions/2026-09-25/REPORT_ZH.md)检验了若干直接接法，未建立这条桥梁。

固定阶修正、模 $p$ 共振与相应全阶发散属于特定方法的结论。它们既不能代替实关系到有限处的桥梁，也不能写成对主猜想的否定。

[2026-09-28 五路线报告 §11](../../experiments/results/2026-09-28-all-routes/REPORT_ZH.md)进一步核对：在其群谱矩阵可逆的前提下，指定实评价的有理核若对乘法群稳定，则该核已经为零。因此“单个实关系自动传播到整条轨道”在此模型中等价于目标无关性，不能当作免费桥梁。CGZ 的模幂单射仍需先建立有限处的 Bloch 类消失或幂下降；本轮没有取得该输入。

## 一般体积与完整谱的当前接口

2026-10-07 的[体积／补偿](../../research/routes/general-volume-20261007/REPORT_READABLE_ZH.md)与[完整谱及接口限制](../../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)补齐共同核、曲率、五项补偿和诱导特征的全部谱因子。全向量下界、整数符号及双侧趋近已建；原圆分类复体积实部模有理格本已零。完整 regulator 仍不给指定坐标有理单射性，原有理核 Galois 稳定仍与目标等价；普遍实方向保零滤波的标量限制不排除其他有理算术机制。需要输出的独立箭头见[专用接口](../research-main-direction-action.md#volume-regulator-interface)。

## 特殊分母技术包

[特殊分母技术报告](../../history/submissions/2026-09-25/LOBACHEVSKY_ATTEMPT_REPORT_ZH.md)主要研究一个分母的两个周期。分模逼近、二次数域分母公式、Catalan 正滤波下界和 Pochhammer germ 检验可用于检验方法成本；它没有提供一般分母的无限阶收尾。通用形式母函数恒等式也尚未附带所需的全嵌入 holonomy 输入。

该包和 [$N=12$ 专题](../n12/README.md)保留各自范围。历史正文及式号见[旧主稿 §10](../submissions/2026-09-26-main-proof-018.md)，有限验证范围见[实验索引](../../experiments/README.md)。
