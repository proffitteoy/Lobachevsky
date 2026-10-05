# Lobachevsky 研究续推包 · 2026-10-05

正文见 `REPORT_ZH.md`。固定仓库版本为 `995355a9c74885918bfaeea7ea8a495dbc952b1f`。本包没有修改远端仓库。

主要结果：任意固定偶分母下同一饱和商的双变量解析界；原 N12、n=1、d=19 完整饱和商的精确分母证书；原六组阶数下任意有理仿射混合系数的受限排除。一般猜想尚未证明；新数学推导未经外部独立审定。

## 直接复核

在解包目录执行，Python 3.10+，需要 SymPy 与 mpmath。没有网络请求。请正常运行，不使用 `python -O`，符号核验脚本使用断言。

```bash
python checks_continuation.py
python verify_saturated.py
```

两个程序默认生成 `.recomputed.json`，并将整数、有理数等精确字段与冻结 JSON 比较。展示小数不参与精确相等比较。只有显式添加 `--write-frozen` 才覆盖对应冻结结果。

`verify_saturated.py` 读取随包提供的 `.matrix` 与 `.solution`，独立验收全部 1102 个整数方程，重算 Schur 补、完整商、真实分母理想范数、整数范数及 cutoff 外的费用。它不需要重新计算 CRT，也不依赖 C++ 可执行文件。

## 证据文件

`plus.matrix`、`minus.matrix` 是原整数化矩阵；`plus.solution`、`minus.solution` 是解向量的精确整数分子及共同分母。`saturated_input.json` 固定模型与矩阵哈希。`saturated_exact_results.json` 保存本原数域坐标、完整分母范数和有理验收量。`continuation_checks.json` 保存解析恒等式、全有理融合和 source 比较例的复核结果。

`input/Lobachevsky_five_routes_20261005/` 保存上一轮输入，便于比较原证书和重建定义。`PROVENANCE.json` 记录本次复算范围、环境与来源，`SHA256SUMS` 校验随包文件。

## 从定义重建矩阵及候选解

以下步骤仅在另一个完整解包副本中执行，避免覆盖冻结矩阵和解。重构程序需要支持 C++17 的编译器和 GMP 开发库；验证提供的解不需要它们。

```bash
python build_saturated.py
g++ -O3 -std=c++17 exact_solve.cpp -lgmpxx -lgmp -o exact_solve
./exact_solve plus.matrix plus.rebuilt.solution 4096
./exact_solve minus.matrix minus.rebuilt.solution 4096
```

参数 4096 是模素数候选重构的上限，与数学辅助阶数无关。成功只由原整数方程的精确残差决定。退出码 2 表示本次未得到通过验收的候选并已保存 checkpoint；以更大的上限再次执行同一命令可继续该精确计算。不得将 checkpoint 或重构失败当成数学证书。

重建成功后，在这个工作副本中将 `plus.rebuilt.solution`、`minus.rebuilt.solution` 复制为默认解名，然后执行验证器。候选重构所用素数个数可能与冻结记录不同：因此重建解可通过全部方程及最终数域坐标核验，但包含重构元数据的冻结 JSON 比较可能不完全一致；使用工作副本内的 `--write-frozen` 生成新来源记录，不改动交付原件。

矩阵文件依次记录维数、整数化参数 L、内部矩阵 A、交叉块 C 和边界有限块 F；每个元素以 `a b` 表示 a+b√3。解文件先记录维数、候选重构元数据、共同分母 E，随后逐项记录解分子 Z 的数域坐标。精确验收条件是 `A Z = E C`。

## 范围

本包只对一个固定 n=1 饱和商进行完整精算，没有提高 n 或扫描模数来外推。所有一般量词由报告中的证明给出。极限解析系数不等于真实渐近常数；固定阶的大分母不等于全阶下界。source 比较例并非仓库的实际系统。MAIN 与 BLOCKER 的未证状态保持不变。
