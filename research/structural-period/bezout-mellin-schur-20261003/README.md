# 原域 Bézout–Mellin 商的边界 Schur 证书

2026-10-03。两个证明稿均已通过同目录的独立审查；首稿开头的“尚待独立审查”是其被审查版本的状态，保留原文以固定审查哈希。

## 既有更强解析率与本批新增范围

请先读 [既有精确 Schur 率的适用性与定位对照](PRIOR_SCHUR_RATE_COMPARISON_ZH.md)。仓库此前已证明更强常数 C_*=4log(2)+16G_Cat/pi≈7.437563。该结果适用于本包实际 Bézout 权，也使同一个完全有理参考证书满足 log B_s=−C_*n²+o(n²)。所以应以 (C_*−epsilon)n² 作为完整 scalar 分母的充分目标，而不是把下文较弱的 4log(2) 夹逼视为最佳已知常数。

本批新增范围是显式有理证书、同一个商的全有限处核算及独立原对象精确复算；一般二次 Schur 衰减现象已有更强结果。完整分母估计仍未证明。

## 主要结论

从 [SCHUR_QUOTIENT_CERTIFICATE_ZH.md](SCHUR_QUOTIENT_CERTIFICATE_ZH.md) 开始阅读。固定原域、原关系方向和原有的 m=0 Bézout–Mellin 辅助族，取同一个代数商

    b_n = Gamma_(n,0) / Delta_(n,0).

新增的 Schur 补比较给出：

- 在唯一假定的原始周期关系下，b_n 严格为正，且 log|b_n| <= −4 log(2) n² + O_(M,q)(n log n)
- 其余每个实嵌入只需 O_(M,q)(n) 的解析对数上界；没有把这些嵌入的周期设成零
- 完整分母理想始终保留，包括 Delta 的分子带来的任意大素数。可用证书为 N d_K(b_n) B_s C_s^(r−1)
- 精确有理参考矩阵给 B_s=A^(2n+1)/det T_n、C_s=det(A I+c0 T_n)/det T_n，并有逐阶合法的证书改善链

因此，一条足够的新增算术命题是：对每个固定可能关系方向，存在 epsilon>0 和同一无界子列 n_j，使

    log N d_K(b_(n_j)) <= (4 log(2)−epsilon) n_j².

这条完整分母命题尚未证明，原猜想仍然开放。五个有限例子的完整证书都大于 1；它们不证明任何渐近分母估计。

## 已有输入与新增内容

原有限矩阵、单个原周期的 Gram 正性、Bézout 正则化、双曲线整可逆换基、内部 Delta 的全嵌入正性和完整共同理想，均来自仓库已有的 [arithmetic-integration](https://github.com/proffitteoy/Lobachevsky/tree/e9b60363cec45ff4c9b6d1b6e7bf1ea6f6bda0e3/experiments/results/2026-09-30-arithmetic-integration) 与 [pascal-mellin](https://github.com/proffitteoy/Lobachevsky/tree/e9b60363cec45ff4c9b6e7bf1ea6f6bda0e3/experiments/results/2026-09-30-pascal-mellin)。三份原代码以固定字节副本保存在 published/，来源和哈希见 [INPUT_PROVENANCE.json](INPUT_PROVENANCE.json)。

本批新增：

1. [正参考 Gram 证书](POSITIVE_REFERENCE_GRAM_CERTIFICATE_ZH.md)：一致密度界、Cauchy 张量、同步 Pascal 公式、共同缩放因子的完整费用和对已有完整 Gram 证书的渐近严格改善
2. [Schur 商证书](SCHUR_QUOTIENT_CERTIFICATE_ZH.md)：只支付边界规模的扰动高度、真实商分母、精确行列式移位界、Jacobi 行列式夹逼及上述明确的二次分母充分阈值
3. 五个原对象的精确比较与两份独立数学审查。有限核验方向为 M=8 的 n=1,2,3 及 M=12 的 n=1,2，均 q=(1,−2)、m=0；不把这些方向声明为零关系

## 可重现核验

依赖 Python 3.12 和 SymPy 1.14.0。所有命令在本目录执行：

```sh
python check_mellin_m0_cauchy.py
python check_mellin_gram_bounds.py
python check_schur_gram_bounds.py
python check_schur_determinant_bound.py
python audit/independent_audit.py
python audit/check_schur_corollary.py
```

前四个检查器与已发表原构造交叉核验。独立检查器不导入作者实现或已发表构造实现，以 Fraction 数对重建两个二次数域、从原二次分式重建密度，再自行构造矩阵和理想算术。独立检查通过全部 450 个原矩阵项、五个数域例子、两个实嵌入以及七组有理参考例子。

结果文件分别记录可精确比对的有理数与有限计数。对数仅用于阅读，所有 PASS 判断使用精确算术。两份审查为 [正参考 Gram 审查](audit/REVIEW_POSITIVE_REFERENCE_GRAM.md) 与 [Schur 商审查](audit/REVIEW_SCHUR_QUOTIENT.md)。

PUBLICATION_MANIFEST.json 列出本批科学文件的 SHA-256 与 Git blob 哈希；审查自身的固定输入及结果哈希另见 audit/audit_manifest.json。
