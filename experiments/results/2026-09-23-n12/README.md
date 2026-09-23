# N12 主攻研究交付包 · 2026-09-23

基于 `proffitteoy/Lobachevsky` 提交 `935a4c23eff36c5a49731caa20adf50d16f000c3` 的独立研究补充。未修改远程仓库。

**先读 [完整研究报告](docs/N12_RESEARCH_2026-09-23.md)。最终 N=12 无理性尚未证明。**

本包包含实际数学推导、精确算术脚本及已经执行的结果；不附带第三方论文 PDF。

## 内容

- `docs/N12_RESEARCH_2026-09-23.md`：完整证明、候选构造、失败条件和后续突破点。
- `docs/SOURCES.md`：输入版本、原始文献及读取边界。
- `scripts/`：二次域精确分母、普通 Padé、显式 Hermite–Padé、严格区间误差验证和预算核算。
- `results/`：已执行结果。`hp_verified_1_to_50.csv` 是最新有效的 1600 位数值预算；误差非零另有精确有理证书。
- `MANIFEST.json`：文件 SHA256、运行环境和证据范围。

## 安装与运行

要求 Python 3.10+，测试环境 Python 3.13.5。仅需 mpmath 1.3.0；整数与有理数计算使用标准库。

```bash
python -m pip install -r requirements.txt
python scripts/run_all.py --output ./reproduced_results
```

小规模功能复核，不覆盖附带的参考结果：

```bash
python scripts/run_all.py --quick --output ./quick_check
```

Windows 下可将 `python` 换成 `py -3.12` 或已安装的具体版本。运行实验无须联网。

## 结果解释

`raw_denominators.csv`：两个级数、每一个 n=1,...,300。`D_sum` 是化简后和的最小分母；`D_terms` 是逐项公分母。两者不能混用。

`raw_valuations.json`：指定 n 的逐素数赋值。公式还与每个 k≤300、每个 p≤900 的直接整除结果作了核对。

`hp_verified_1_to_50.csv`：每个 n=1,...,50 的显式候选；多项式先除去整系数最大公因数。`log_cross_norm_budget_over_n` 包括清分母和两点分母多项式的范数，数值为正不能用于获得整数范数小于 1 的矛盾。

`hp_interval_certificates.json`：100 个误差严格非零证书的摘要。以 `isqrt(3*10**8192)` 构造 √3 的精确有理包围，使用原交错级数的相邻截断夹逼，再与候选代数数相减。端点判断全为有理数运算。JSON 保存参数、符号和十进制幂外包围；脚本可重算精确端点。

`hp_exact_small.json`：n=1,...,5 的完整原始整系数分母及三个分子，系数按升幂排列。

`prime_block_diagnostics.json`：46,276 个有限素数检验，最低约消规律没有反例；列出四个额外约消实例。普遍同余命题仍未证明。

`analytic_diagnostics.json`：更正后的最优长度比 0.572095...、理想分母预算 0.198273...、保守收敛底数和 holonomy 原型的圆盘半径。

`pade_results.csv`：普通 Gaussian Padé 的对照；实际阶数是 1,2,3,4,5,6,8,10,12,15,20。

`verification_summary.json`：有限核查范围；`ratio_irrationality_proved` 明确为 false。

## 证据边界

完整报告中提供了全阶同时消失与解析收敛证明。程序中的精确消失检查是独立有限验证，不替代理论证明。对数预算是高精度数值，不能被称为严格全阶渐近。误差非零证书不等于目标线性形式非零证书。全体 n 的更强分母整除、完整连接矩阵、目标整数线性形式和 CDT 的全部适用条件仍有缺口。
