# 研究状态与路线索引

更新：2026-09-28。主线数学材料基线为 `88538df`（#018，2026-09-26）。新增组合尾项、秩一原子 Hankel、整数核、同时边界 Padé 与五路线适配材料；新子式有全嵌入预算，但其完整分母理想的无限阶增长仍未控制。**Milnor 猜想 B 仍未证明。** [各方法的可读总览](methods-overview.md)列出各构造自己的验收式。

## 当前主线

唯一连续证明入口是 [proof/MAIN.md](../proof/MAIN.md)。它选择有理约化、Rodrigues 完整代数和及整数范数反证；唯一待证命题集中在 [proof/BLOCKER.md](../proof/BLOCKER.md)。已提供的全阶推导包括完整余项、有理误差证书和关系假设下最终非零性。缺少的是完整分母理想净量沿无限子列趋零的独立证明。

此处“全阶推导”指既有提交稿的数学论证；本机有限验证、清单检查与独立审定全阶证明是不同的证据范围。实验范围见[实验索引](../experiments/README.md)。[旧 Rodrigues 局部算术](routes/rodrigues-arithmetic.md)给出移动素数平方约消的必要门槛；[三轮候选构造](routes/cutoff-projection.md)通过改权重、逐块投影和整基联合投影改变整性与误差成本。最后一轮以旧有限和为输入、另造新逼近族；其充分收尾条件不等同于原 BLOCKER 的数量估计，两者均未证明。

对新上确界范数表述的[笔记工具核查](routes/supnorm-vault-tools.md)已给出正弦子空间的受限对偶范数及联合投影目标；可用于下一步收紧误差证书，尚无新的优化计算或无限阶增长估计。笔记库保持只读。

## 探索路线

下列页面保存方法、已得结论、适用范围和各自停止位置；它们不是 MAIN 的平行分支。局部方法失败不等于猜想被否定。

| 页面 | 已有内容 | 尚未完成或已知限制 |
|---|---|---|
| [Chebyshev](routes/chebyshev.md) | 正核、每阶正规、严格误差 | 固定旧证书受限；全处分母预算未闭合 |
| [整数矩阵与 Gram](routes/integer-matrices.md) | 满秩整数判据、行平衡上界 | 最小值逃逸与目标等价，尚无独立逃逸证明 |
| [Legendre](routes/legendre.md) | 正核、Smith 公式、逐项 gcd 斜率、$M=8$ 必要条件 | 求和后额外约消的无限阶增长未证 |
| [Rodrigues 局部算术](routes/rodrigues-arithmetic.md) | 新权重必要预算、方向算子、2 进公式、移动素数平方约消门槛与固定及缓增尾段 | 正比例增长尾段的平方约消权重及完整分母理想净预算未控制 |
| [截断匹配与算术投影](routes/cutoff-projection.md) | 新权重消去移动素数分母；逐块与整基联合投影；群谱给新族充分大阶非零性 | 新族投影距离与真实理想公因子的无限阶联合估计未证 |
| [组合尾项、秩一原子与 Padé](routes/combined-tail-hankel.md) | 符号变化和全阶满秩；原子共轭界；同时边界 Padé 正规性 | 新 Hankel 子式与 Padé 族各自的完整理想增长仍未证 |
| [Holonomy](routes/holonomy.md) | 旧二次分支、新 Rodrigues 解析域和 35 次覆盖；Mellin 分母 | 旧标准预算不足；新完整 CDT 输入未建成 |
| [超几何](routes/hypergeometric.md) | 完整积分的合法 120 阶变换及导数成本 | 缺少作用于完整周期的新整性定理 |
| [Regulator](routes/regulator.md) | 全嵌入与模幂检测 | 缺少指定实关系到固定幂下降的桥梁 |

## 历史与维护

- [阶段记录](../docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)保留各轮结论与证据边界，只承担研究日志功能。
- [归档导航](../archive/README.md)按 $N=12$、提交材料和实验组织旧成果；[旧主稿快照](../archive/submissions/2026-09-26-main-proof-018.md)保留 #018 的章节和公式编号。
- [行动与验收](../docs/research-main-direction-action.md)说明如何提交能接入当前缺口的证明；[研究计划](../docs/research-plan.md)规定材料的归属。

后续实验和候选方法先进入对应路线页面。只有依赖、系数域和无限量词均核对后，才能修改 MAIN 所用引理；只有命题 B 得到不循环的证明，才能移除其未证标记。更换主线必须明确说明替换的构造与判据，并同步更新 MAIN、BLOCKER 和本页，不能悄悄叠加第二条证明链。
