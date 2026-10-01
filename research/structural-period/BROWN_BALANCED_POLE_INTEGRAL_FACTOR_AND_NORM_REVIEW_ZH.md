# 整数 Toeplitz 分解与全嵌入估计复核

2026-10-01。受审源 SHA256：8bfbe8c84263d9977b06e13e66ed06eb7dc843cb1fba9b9cc079d62e4b0abffb

结论：通过所列结构及上界；不认证最终范数矛盾。

1. radial 列块逆序后的系数确为(1−z)^(m₀+Lj+Ll)H_jl。截断 Toeplitz 映射保留非交换矩阵系数的乘法顺序，左右因子的常数块均I且逆系数为整数。因此完整整数等价成立，H 的每个实际 Smith 因子重复D+1次；没有把有理正交范数误用作整数 Smith 因子。
2. inverse symbol 的(j,l)项为 H⁻¹_jl(1−z)^(−m₀−Lj−Ll)，得到精确 degree≤D 的 binomial 增长。原H在[1,2]上权至少1/(2π)，shifted Legendre coefficient bound 给所列有效256^D上界，且独立于J。式(6)正确支付解析变基成本。
3. 新几何的真实绝对 measure Gram 控制 signed determinant。原对角指数a=4J−D+2i+4j非负，最大值用exp(−2K₀JX)X^a上界，a=0按连续值处理。Riemann和给C_G，平均a/D为4κ+2，故logK₀系数正确。
4. η同时包括inverse Toeplitz和最大几何对角项，严格η<1确给B⁻¹G指数趋零。其大K₀阶为K₀^(2−4κ)，仅κ>1/2保证此充分条件可满足。
5. 各嵌入只使用代数A和其独立真实几何恒等式。Ξσ无需为零，mixed determinant仍受det B乘exp(O(N))控制。唯一指定关系下的非零需前稿signed definiteness，正文已保留。
6. 最后给的是Norm determinant上界。实际covolume下界不能与此相加证明family不可能；仍缺同一Γ足够好的上界来获得矛盾。这一关键方向界限写明。

全部参数K₀先固定再取D极限，未把未收费的增长变基或未知period共轭塞入预算。
