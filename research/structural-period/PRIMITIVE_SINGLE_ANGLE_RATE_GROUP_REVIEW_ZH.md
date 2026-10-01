# 单角完整 rate 群独立审读

2026-10-01。审读源 PRIMITIVE_SINGLE_ANGLE_RATE_GROUP_ZH.md，SHA256 fd91e42da1bc9ec4c434f503a6fe7ec7b56a7191ab736ce221096957f18e3c42；仅状态和审稿链接终修后的源 d4f22f5d47462ad981549252939ef51b32035a122781adc9d4ebc2f33bc0428e 已读回核准。已审单角 tensor/Ext 主稿及 M8 补充是本稿依赖；以下结论通过。

1. E_(n+1)=E_n A_+ 使每个完整 Cramer 列 E_n^(-1)e_i 都满足同一 dual 方程。其 degree≤R 且下一步仍≤R，符合 polynomial increment 的实际 degree-compatible 假设。限制到完整 chord lobe 的边界消失已由主稿明确核准，因此 Q、η 均不随 i 或 lobe 改变。

2. 必须保留整个 cofactor vector，不能逐个 Vandermonde 单项式赋予单独差分模。正文如此处理。终修已明确相对径向坐标 ρ=r_phys/R_θ，因此其 phase 为 ρ^(2d)H_a(v) 乘其余偶圈 phases，候选端点及 λ=G_(a,B)/M_i 一致。

3. 原完整模型与物理偶模型的逐群对应，使用已审奇 determinant 的单正端点卷积、紧支撑 moment 唯一性及不同端点的解析群唯一性。它不是仅由总和相等推分组相等；镜像缺省行已在同一变换中合并。因此正文(2.1) 是旧 normalized 完整 rate 群的同一对象。

4. 对固定 λ 相加的 forcing 仍是同一简单 tensor 模的解。非零完整群的已审真实渐近 Cλ^n n^(-1-k) 排除最终常数，所以该 forcing 不能最终为零。证明没有忽略 signed cancellation，也不预设每个候选群实际非零。

5. 非零 forcing 给简单模的忠实求值；增广 kernel 若非零就给同一非分裂 extension 的 section，矛盾。其 cyclic 闭包是全 extension，故任何杀群算子投影到平凡 quotient 后必须杀1。未 normalized 模型用原 determinant shift 比率作 Ore gauge，无需扩张固定平方根所在域。

结论覆盖全部2幂导子 M≥8 的固定单角完整非零 rate 群。它未证明存在 λ≥1 的非零群，未证明不同角 q 组合也忠实，未改善算术格或完整范数净量。它是已定义固定阶精确过滤的结构限制，不是主猜想证明。
