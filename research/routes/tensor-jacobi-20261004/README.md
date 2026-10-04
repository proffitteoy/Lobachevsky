# N12：整数 tensor Jacobi 辅助数与完整逐行分母因子

2026-10-04。这是对原 rational-angle Lobachevsky period 问题的新辅助数构造，原线性无关性猜想仍未证明。

## 已证明的主要结果

1. 相邻两层 total-degree tensor Jacobi 的 uv=1 余式映射对全部 k≥2 可逆，其 determinant 精确等于低次数空间上 multiplication by 1−uv 的压缩 determinant。
2. 四个 endpoint correction 为零；删除后真实内部维数恰2k−3，完整原边界保留2k+1维。
3. 条件 ξ_q=0 下，实际 Schur determinant 的指定嵌入精确衰减率为
   C_tensor=4log2+8G/π=5.105075954486331…，G为Catalan常数。
4. 整数 shifted-Legendre 实现中，真实内部 determinant 的双嵌入 Norm 率为16G/π=4.664974464493100…。
5. 完整 top/bottom 逐行清整给
   log Norm den(b_q)≤(240+16G/π)k²+o_q(k²)
   =244.664974464493100… k²+o_q(k²)。
6. 从统一 bottom clearer 到逐行 clearer 的改进是同一个实际辅助数的显式共同因子：Z_old=FZ_new、U_old=FU_new，logF=6k²+o(k²)。它覆盖所有素数及其幂，不依赖未估计的 Smith 尾或删除新 numerator primes。

## 仍未解决的差距

244.664974 仍远高于5.105076，没有正预算。新族的分母上界和解析门槛都低于此前的不同辅助数，不能仅据绝对分母常数降低宣称更接近解决猜想。尚需对同一个完整 Γ/D 证明更强的 moment 共同理想约消，或换用可证明更优的新辅助数。

## 文件

- `period-foundations.md`：原 period、positive density、完整代数 Schur 接口
- `tensor-trace-and-budget.md`：全阶空间、精确 determinant、log端点控制、实际解析率、初步所有素数上界
- `row-sharp-common-factor.md`：进一步逐行清整、真实共同因子和最终244.664974上界
- `verify_tensor_k2.py`、`verification_k2.json`：唯一符号 k=2 回归检验及高精度常数
- `verification-summary.md`：核验范围与原始公式来源

## 复现

Python 3，依赖 SymPy 与 mpmath。已有依赖后在本目录运行：

`python verify_tensor_k2.py`

脚本只检验一个符号 k=2 情形，不作 degree、prime 或 rank 扫描。全阶结论由正文证明给出；该检验不承担从有限样例外推的职责。
