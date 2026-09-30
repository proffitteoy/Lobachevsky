# 全有理方向有限率旗标复核

相关：[signed真实率主稿](PRIMITIVE_SIGNED_SADDLES_ZH.md)、[相位审定](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md)、[有效判零审定](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)、[全方向率旗标](PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md)、[旗标审定](PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md)。

2026-09-30。复核 [PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md](PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md)。该稿是主体定理的严格线性代数推论，审查通过；依赖主体的相位复核与有效 holonomic 复核。

对固定 M 和最终稳定次数 s，全部相位及其代数临界值均与方向 q 无关。同指数局部 germ 对 q 线性。先对有限块求共同 annihilator，再取 indicial 阈值，确可得到独立于 q 的有限矩阵 C_E，而不是逐个方向选用不同阈值。

这些有限 jets 属于一个可显式生成的有限实代数数域 F。按 F 的有理基逐坐标展开，一个代数行等于零恰等价于有限多个有理行等于零；故对有理方向，展开前后的核完全相同。若某算子的 indicial 多项式没有非负整数根，可使用零行矩阵，表示相应解析 germ 恒零，并无特殊漏洞。

按 E 降序累积这些核，某方向离开旗标的首层恰是最大的非零指数组；在该组内按 jet 次数累积，首个非零 jet 给出多项式损失次数。由于所有相位为正且主体已排除“全阶消失却留下指数尾”的情况，这两个结论没有遗漏振荡或超代数余项。

最后的共同核只对应固定最终 s 分支的全部 moments；对原实际次数族只能立即推出充分大 n 的消失。不能用固定 s 分支的 n=0 偷换裸 Lobachevsky period，也不能把序列映射的单射性当作单次 period 泛函的单射性。草稿已明确保留这些限制。条件性非零定理只能在原关系假设下排除该方向落入共同核。

本推论不提供最小有限处分母理想，不把未知关系共轭，也不宣告猜想已证。它提供的是同一辅助族全部有理方向的有限、精确、可终止的真实实率分类。

最终改名与状态已读回，正文 SHA-256 为 `cad35f443b1202faa7ab3afd2dd92e7309c9155b14a66704de26c9dfca19dfa0`；数学内容未变，审查结论维持。
