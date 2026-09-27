# 研究状态与路线索引

更新：2026-09-27。主线数学材料基线为 `88538df`（#018，2026-09-26）。已补入三轮 Rodrigues 算术研究的报告、代码与结果；最新素数平方报告给出移动大素数的完整分母下界与必要权重门槛，仍未取得无限阶收尾估计。**Milnor 猜想 B 仍未证明。**

## 当前主线

唯一连续证明入口是 [proof/MAIN.md](../proof/MAIN.md)。它选择有理约化、Rodrigues 完整代数和及整数范数反证；唯一待证命题集中在 [proof/BLOCKER.md](../proof/BLOCKER.md)。已提供的全阶推导包括完整余项、有理误差证书和关系假设下最终非零性。缺少的是完整分母理想净量沿无限子列趋零的独立证明。

此处“全阶推导”指既有提交稿的数学论证；本机有限验证、清单检查与独立审定全阶证明是不同的证据范围。实验范围见[实验索引](../experiments/README.md)。[Kummer 尾和研究](routes/rodrigues-arithmetic.md)解决了 $M=8$ 的 2 进局部分母及固定尾段的有限例外分类；[最新素数平方提交稿](../experiments/results/2026-09-27-prime-square-attack/REPORT_ZH.md)进一步推导一般偶分母的移动素数平方约消必要条件，$M=8$ 的条件要求至少 48.0139614580% 的 $\log p$ 权重。增长尾段的奇素数整体贡献仍未控制；有限复算不解决此无限阶问题。

## 探索路线

下列页面保存方法、已得结论、适用范围和各自停止位置；它们不是 MAIN 的平行分支。局部方法失败不等于猜想被否定。

| 页面 | 已有内容 | 尚未完成或已知限制 |
|---|---|---|
| [Chebyshev](routes/chebyshev.md) | 正核、每阶正规、严格误差 | 固定旧证书受限；全处分母预算未闭合 |
| [整数矩阵与 Gram](routes/integer-matrices.md) | 满秩整数判据、行平衡上界 | 最小值逃逸与目标等价，尚无独立逃逸证明 |
| [Legendre](routes/legendre.md) | 正核、Smith 公式、逐项 gcd 斜率、$M=8$ 必要条件 | 求和后额外约消的无限阶增长未证 |
| [Rodrigues 局部算术](routes/rodrigues-arithmetic.md) | 新权重必要预算、方向算子、2 进公式、移动素数平方约消门槛与固定及缓增尾段 | 正比例增长尾段的平方约消权重及完整分母理想净预算未控制 |
| [Holonomy](routes/holonomy.md) | 旧二次分支、新 Rodrigues 解析域和 35 次覆盖；Mellin 分母 | 旧标准预算不足；新完整 CDT 输入未建成 |
| [超几何](routes/hypergeometric.md) | 完整积分的合法 120 阶变换及导数成本 | 缺少作用于完整周期的新整性定理 |
| [Regulator](routes/regulator.md) | 全嵌入与模幂检测 | 缺少指定实关系到固定幂下降的桥梁 |

## 历史与维护

- [阶段记录](../docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)保留各轮结论与证据边界，只承担研究日志功能。
- [归档导航](../archive/README.md)按 $N=12$、提交材料和实验组织旧成果；[旧主稿快照](../archive/submissions/2026-09-26-main-proof-018.md)保留 #018 的章节和公式编号。
- [行动与验收](../docs/research-main-direction-action.md)说明如何提交能接入当前缺口的证明；[研究计划](../docs/research-plan.md)规定材料的归属。

后续实验和候选方法先进入对应路线页面。只有依赖、系数域和无限量词均核对后，才能修改 MAIN 所用引理；只有命题 B 得到不循环的证明，才能移除其未证标记。更换主线必须明确说明替换的构造与判据，并同步更新 MAIN、BLOCKER 和本页，不能悄悄叠加第二条证明链。
