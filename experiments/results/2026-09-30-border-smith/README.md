# Lobachevsky：2026-09-30 研究增量

阅读 `REPORT_ZH.md`。本轮未证明主猜想或原 Rodrigues BLOCKER。

本地交付包含带边框整数核改造、两层局部秩的完整分母上界、现有解析界的线性阶关系收益，以及 60 个模型的精确验证。没有修改 GitHub 远端。

复现：

```bash
python -m pip install sympy
python verify.py
```

默认范围：`M=8,10,12,16,30`，`B=2,3,4`，两个方向，两种核。约定与推导详见报告。算术全程精确；对数只用于展示。

`results/` 保存冻结结果，`MANIFEST.sha256` 保存哈希。测试方向不被认定为真实关系；未出现净证书小于 1。
