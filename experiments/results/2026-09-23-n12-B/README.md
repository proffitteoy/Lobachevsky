# 阻塞 B 成果包

首先阅读 `B_DENOMINATOR_PROOFS.md`。

本包给出本原 Hermite–Padé 分子分母界的全阶证明，以及两个指定级数的全阶最低素数分块约消证明。包含原条件性分母指数上界的无条件推论、新增额外约消证书与独立复现脚本。

边界：尚无所有额外约消的统一闭式分类；没有证明 Milnor 猜想的 N=12 情形。文献优先权及独立同行审阅未完成。

运行 `python -m pip install sympy` 后，执行 `python verify_blocker_b.py --mode all`。有限测试与全阶证明在报告中明确分开。`results/` 内是实际执行输出，`MANIFEST.json` 包含文件摘要。

仓库基准：`proffitteoy/Lobachevsky`，提交 `083866755dcbbbb4349e9176fa38ba22f3182edc`。未修改远程仓库。
