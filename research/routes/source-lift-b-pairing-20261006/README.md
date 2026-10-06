# 原 source 到 B 配对的续推

先读 `REPORT_ZH.md`。完整猜想未证明；本包没有数值评价完整 B 配对积分。

本次保存实际有理反射关系、ξ=2/3的原耦合和滤波耦合、原齐次ODE数据以及核验程序。

```bash
python checks.py
python export_pairing_kernel.py --d 2
python export_pairing_kernel.py --d 8
```

从原更新重新生成矩阵时运行 `explore_coupling.py`、`derive_filtered.py`。原 q、d、moment 初值和 source 常数都必须保留；禁止只在旧返回式中手动删除共振项。

`input/` 保留上一轮文件的原字节。代码不联网、不修改仓库。源代码中的数值 k 检查仅作实现核验，不以有限样本替代报告的全阶证明。
