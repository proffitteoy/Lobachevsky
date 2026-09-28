# Lobachevsky: 群谱与联合投影复算包

日期：2026-09-28。主猜想未证明。

先读 lobachevsky_derivation_20260928.md。

依赖：Python >=3.10、sympy、mpmath。原测试环境：{'python': '3.13.5', 'sympy': '1.14.0', 'mpmath': '1.3.0'}。

运行：

```bash
python -m pip install sympy mpmath
python lobachevsky_joint_projection_20260928.py
python lobachevsky_spectral_check_20260928.py
```

第一条运行执行 144 组有理/整数计算，并用 100 位小数作诊断。精确最近格点搜索对数域次数可能是指数复杂度；默认仅测试 r<=8。脚本另提供全维数适用的确定性条件期望舍入。第二条运行核对 48 个奇字符的谱公式归一化。

JSON 内的 certified_budget_below_one 均为 false。早期有 11 组矩阵未满秩；本报告只证明充分大阶数的非零性。

报告与代码未提交到远端仓库。
