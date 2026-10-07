# N=12 Catalan 行列式移植原型

**N=12 猜想未证明。** 已完成新辅助族的原周期对齐、十二个固定基块的精确证书、素数尺度压缩和无穷子列非零性。完整有限处与实处上界已经作用于同一对象，但目前的上界不足以产生整数矛盾。

正文：`REPORT_ZH.md`。

程序：`transplant.py`（标准库）；`python transplant.py --numeric` 可另做 mpmath 数值健全性检查。数值检查不提供严格区间证书。

证据：`results/BASE_BLOCK_CERTIFICATE.md`、`results/verification.json`。

本目录是候选方法，不更改原 Rodrigues 的 MAIN/BLOCKER，不代表原 source 的 B 配对、整数 word 或 CDT 预算已经闭合。
