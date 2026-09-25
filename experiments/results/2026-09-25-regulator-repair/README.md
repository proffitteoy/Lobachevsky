# Lobachevsky 调节子改造成果包

日期：2026-09-25。

先读 **REPORT_ZH.md**。本包完成了显式有限阶反修正及其 Kummer 类计算，给出整指数／Kubert 修正的模素数共振论证，以及全阶反修正的 Borel 极点与阶乘发散论证。

**本包没有证明 Milnor B、N=12 或当前 Chebyshev 族的最后全处高度定理。** 证明稿尚需独立审稿，不主张文献优先权；没有修改远程仓库。

## 内容

- `REPORT_ZH.md`：完整定义、定理 A–F、证明、文献边界和未证收尾。
- `verify_exact.py` 与 `EXACT_RESULTS.json`：本原整指数滤波和有限域模幂检测。
- `verify_kubert.py` 与 `KUBERT_RESULTS.json`：归一化 Kubert 权重及其精确分母。
- `polynomial_repair.py` 与 `POLYNOMIAL_EXAMPLE.json`：N=12 的六阶代数反修正。
- `diagnostics.py` 与 `DIAGNOSTICS.json`：浮点渐近诊断；不作为证明。
- `*_LOG.txt`：实际运行输出。
- `SOURCE_NOTES.json`：来源和读取范围。
- `MANIFEST.json`：各文件大小及 SHA-256，不包含清单自身。

## 复现

实际运行环境为 Python 3.13.5、SymPy 1.14.0、mpmath 1.3.0。进入解压后的目录执行：

```bash
python -m pip install -r requirements.txt
python verify_exact.py
python verify_kubert.py
python polynomial_repair.py
python diagnostics.py
```

脚本仅使用本地计算并覆盖同目录结果 JSON，不访问网络或改动 GitHub。日志是本次运行保存的快照，重新运行不会自动更新日志。原始外部 PDF 未再分发。
