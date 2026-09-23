# 2026-09-23 证明推进包

正文：[progress_2026-09-23_zh.md](../../../progress_2026-09-23_zh.md)；原包：[lobachevsky_progress_2026-09-23.zip](../../../lobachevsky_progress_2026-09-23.zip)。

本目录仅提取原包中的 verify_progress.py 与 verification_results.json，保持成员字节。包内 README 和 SHA256SUMS.txt 仍可从原 ZIP 读取。正文与包内同名文件逐字节一致，故不在此重复存放。

提交者报告精确检查 19 个不超过 400 的非平凡素数幂、8 组模板、整数阈值和符号证书；另有 1,208 个向量的高精度浮点查错。本次整合未重跑脚本。浮点检查没有区间证书，形式秩检查不能证明真实函数值无关。运行需 Python、SymPy 和 mpmath；脚本会写结果文件，复现宜使用工作副本。