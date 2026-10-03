# 实际 M-step 平方压缩的满秩障碍

主稿：[原实际正权的满秩压缩缺陷与参考逆的全部分母](ACTUAL_MSTEP_FULL_RANK_COMPRESSION_DEFECT_ZH.md)。本包检验一个具体的全局因式分解思路，不声称已经估计真实分母理想。

## 两个全阶结论

1. 参考 M-step Cauchy 逆的最小共同分母精确为 M^(2n)(n!_(M))²，其中 n!_(M) 只保留整除 M 的素因子。在 p不除M 处该参考逆整；这是已有显式逆公式的算术推论，不能转移为实际加权和的逆整性
2. 每个非零原 q 的保周期多项式正则化，都迫使实际内部权 W 含非整 M 残数项。于是实际 sqrt(W) 乘法在 n² 维 M-step 空间中的平方压缩缺陷严格正定、秩恰为 n²。它不能照搬参考 Jacobi 权的 O(n) 秩边界修正

第二条否定的是这一个平方压缩捷径，不否定其他行列式恒等式、低位移秩、不同变换或真实算术约消。满秩也不说明全部特征值都大。平方根矩的积分未被认定为原域中的代数数。

## 原问题还缺什么

cutoff 外的 Delta 新素数，在共同理想约消后的总量仍未控制；cutoff 内各层和异常余块也必须一起付费。既有精确 Schur 衰减常数 C_*=4log2+16G_Cat/pi≈7.437563 已适用于这个原对象，但同一无界子列上的完整条件

    log N d_K(Gamma_n/Delta_n) <= (C_*−epsilon)n²

仍未证明。这里没有获胜完整证书或一般猜想证明。

## 有界精确复算

Python 3.12，SymPy 1.14.0，在本目录运行：

```sh
python check_reference_inverse_lcd.py
python check_actual_polynomial_leakage.py
python audit/check_reference_inverse_lcd.py
```

前者检查35个参考矩阵、700个逆元素身份和700个矩阵乘积项，并核对最小共同分母。后者使用三个真正原正则化权，在两个实嵌入中精确验证四阶 W/W² 泄漏缺陷正定；没有计算 sqrt(W) 矩或从三个例子外推秩定理。

原构造三份代码的固定副本在 published/ 下，输入版本见 INPUT_PROVENANCE.json；已有结果与当前对象的区别见 [来源与适用边界](SOURCES.md)。

## 独立审查

[独立数学审查](audit/INDEPENDENT_SCIENTIFIC_REVIEW_ZH.md)确认全参数论证与其有限范围。独立检查器用标准库 Fraction 的通用 Gauss–Jordan 消元重建六个预先指定的参考逆，核对163个逆条目、273个局部赋值和共同分母；不用作者的特殊逆公式生成被测矩阵。全阶满秩结论依赖正文的多项式恒等式证明，不依赖有限逆矩阵样本。
