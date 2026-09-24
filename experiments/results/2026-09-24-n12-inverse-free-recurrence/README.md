# N=12 无逆矩阵递推续推包

**本包没有证明 N=12。** 正文：`N12_INVERSE_FREE_RECURRENCE_2026-09-24.md`。

本包给出与原 `G_d` 一致等价的无逆矩阵单调 Gram 度量、显式 40 维有理系数状态、823 维线性 Gram 状态的构造、以及独立有限验证。整数最小值逃逸未证。

在本目录执行：

```bash
python scripts/forcing_system.py --degree 40 --output results/forcing_gram.json
python scripts/verify_continuation.py
```

以上只需 Python 标准库。`scripts/derive_scalar_ode.py 1` 和 `2` 是需要 SymPy 的可选符号消元。不要加 `-O`。

`input/prior_metrics.json` 是前一成果包的原度量摘录，包含来源文件 SHA256；它仅用于本轮的精确交叉检查。远程基线为 `9a95fea7ecbd854b19ec5f6fa97b6d69e9b812da`。未修改远程仓库。
