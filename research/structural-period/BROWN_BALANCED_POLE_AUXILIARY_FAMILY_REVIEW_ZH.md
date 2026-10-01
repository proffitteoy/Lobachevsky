# Balanced-pole 新辅助族独立复核

2026-10-01。受审源 SHA256：874d0e9c350db74f06a4867d3ee45a1acdc090ee282262e2f665f8b48c8c0a58

结论：通过本文的结构、正内容上界、收敛与 signed 非退化入口。没有认证最终范数净量。

1. 偶 D、4J≥D 保证第一表达式全部指数非负，确为原整数多项式空间的新基。乘积 angular exponent n=2J+j+l，X 指数 2n+i+k−D 非负。原 binomial 前向差分给 period 矩阵式(3)，包括符号与负下标为零；没有引入新 period。
2. 新权重虽写成 X^(−D)，实际为 R^(2K₀J)X^(4J−D)V^(2J)，在原紧三角形上有界。原 measure total variation 有限，所以圆周顶点收敛没有额外假设。
3. radial 列块逆序后是块三角，反对角块恰为同一 shifted central-binomial Hankel，整个 determinant 为其 D+1 次幂。附录 arcsine/Andreief/Selberg 的 4、π、s! 归一逐项正确。独立核对 Forrester–Warnaar arXiv0710.3981v1 §1式(1.1)及收敛式(1.2)，另用精确有理算术核对20个小参数归一，未以这些检查代替通式证明。
4. 完整 factorial product 最大 numerator 参数 4J+2D，分母亦不超过它，故更大 p 处整 B 矩阵确为单位。stack 包含 B 的行，正 Smith 内容受 log det B 控制；此为上界而非等式。Stirling 主项的 D³log D 与线性阶乘项确实抵消。
5. 端点 V 的最大值趋于 Pθ(1)=L²cot²(θ/2)，远离 R=1 的部分受 R^K 指数压制；由 R^K(1−R)² 的精确最大点得式(9)。有限原角的严格排序只需一个充分大固定 K₀。
6. 最高角存在不与其它支持相交的正 regular image 小矩形。固定区间多项式 norm 比较只付 exp(O(D))，式(10)正确保留 X^(−D) 的成本。足够大固定 κ 和依 q 的 J₀ 因此给 eventual signed definiteness；未声称这些参数满足算术阈值。
7. 展开 X 后最大 Ln+h 的确为 2(L+K₀+2)J+(2L+5)D。原 moment 清分母可提供所述保守上界，不能继承旧 full-grid 的实际 prime 层或容量。K₀ 的算术成本未被省略。

尚缺新 A 的实际负层、完整嵌入 determinant/mixed 容量及最终净量。旧矩阵的未解 Smith 问题没有被声称解决；这是一个 period determinant 显式的新矩阵。

一手归一来源：https://arxiv.org/html/0710.3981v1#S1
