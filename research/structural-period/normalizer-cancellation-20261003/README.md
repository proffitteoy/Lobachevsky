# 原完整 Rodrigues 归一化的分支约消机制

先读 `SPLIT_NORMALIZER_CANCELLATION_MECHANISM_ZH.md`。一般固定q的次指数约消命题仍未解决，本包没有主猜想证明或无限获胜子列。

精确局部定理：当p>T、p|A_m且原q→B_m(q)矩阵在Z_p上可逆时，本原q的v_pC_m至多(r−f_min)v_pA_m；CRT可达到这个界。

具体原对象证书：M=14,m=1,p=43>T=31，q=(1,−1,1)给C1=43，q=(1,9,−10)给C1=43²。第一个方向的所有非零周期权重均为代数单位，故约消不能归入权重范数的坏素数集合。

## 复算

需要Python 3与SymPy，已在Python 3.12.14 / SymPy 1.14.0下运行。

    python derive_split_prime_mechanism.py

此命令重建最小精确证书，检查原完整和的两个HNF理想、三个素理想分支及模43²的精确赋值。

可选有界诊断：

    python exact_content_scan.py --max-m 20

本精简包仅附 `exact-content-scan-summary.json` 的聚合计数和原始文件哈希，不附4.35MB原始明细。以上可选命令可重新生成 `exact-content-scan.json`。其2240个有限配置仅用于发现和回归上述机制，不能外推渐近。其他日志或较宽诊断不属于科学结论所需文件；交付文件以MANIFEST.json为准。

`inputs/core.py`是原公开仓库的未修改真实圆分整基算术辅助文件，来源和SHA-256见`inputs/PROVENANCE.json`。本包不需要网络、账号、外部写入或私有环境。

独立标准库复算：`python audit/verify_normalizer_independent.py`。83条断言包括输入哈希检查；精简包将原始诊断的哈希检查替换为聚合摘要的哈希检查，所有数学断言及检查代码保持不变。
