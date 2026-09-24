# N12 matrix arithmetic continuation

固定研究基线：`proffitteoy/Lobachevsky@6691e9ec74e00bbb97db295a4354622658589136`。

主文：`N12_MATRIX_ARITHMETIC_2026-09-24.md`。**没有证明 N=12。**

## 已有结果的独立验证

```bash
python scripts/verify_results.py
```

该命令仅需 Python 标准库；会重新生成有理 Taylor 系数，检查所有保存的整数向量和上界。

## 从头复算矩阵和二维度量

需要 Python 3.11+、SymPy、mpmath、C++ 编译器及 GMP 开发库。

```bash
g++ -O2 scripts/det_gmp.cpp -lgmpxx -lgmp -o scripts/det_gmp
g++ -O2 scripts/solve_gmp.cpp -lgmpxx -lgmp -o scripts/solve_gmp
python scripts/analyze_matrix.py
python scripts/projected_metric.py
python scripts/verify_results.py
```

这些计算不使用 LLL。二维度量的构造不评价 S_i。最后的独立验证才使用 S_i 的严格区间来认证每一个有限形式非零。

`input_scripts/` 保留已知输入脚本及其依赖。`results/` 包含精确 JSON 与实际运行日志。表中对数只是显示；所有等式、行列式、归一化和 Cauchy 上界判断都在整数或 Fraction 算术中执行。

报告中的全阶结论由正文证明给出；有限检验不能替代其证明。Gauss 约化最优性只针对二维加权二次型，不是原来的 ℓ¹ Cauchy 成本。
