# 原移动素数带的Newton耦合

先读 `DIAGONAL_PRIME_INTERPOLATION_COUPLING_ZH.md`。主要结果是明确的共同整数整除关系与两层公式，伴随解析定理已经解决最终非零门槛；足够小的收费常数仍是独立门槛。

运行 `python check_diagonal_interpolation.py`，只用Python标准库。它检查原尾和、整个插值前缀单位性、模p²耦合及分子平方整除，不用浮点拟合证明恒等式。四个M18高度例子仅用于判断当前收费是否有用，没有渐近外推。

`seed_exact.py`保留上一个已审科学包的有理数有限和与导数实现。本包不修改此前发布的文件。

独立复算：`python independent_lagrange_review.py`。它用Lagrange基和反向阶乘比核验，5,086项计数断言通过。

同批 `seed-newton-nonvanishing-20261003` 证明外插值最终非零及精确增长率；`FULL_NUMERATOR_HEIGHT_OBSTRUCTION_ZH.md` 据此证明原M18方向的完整分子高度收费常数必然过大。这不排除指定带内因子远小于完整分子的可能。

公开包只保留聚合结果，不附逐类原始诊断。可选 `python check_diagonal_interpolation.py --full` 会同时重建完整逐类JSON；这不会改变任何数学检查。
