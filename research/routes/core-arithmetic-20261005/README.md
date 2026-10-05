# 饱和商核心算术续推

先读 `REPORT_ZH.md`。本包不包含主猜想的完整证明。

本轮文件：
- `core_checks.py`、`core_results.json`：同一完整饱和商的共同理想、内部行列式与真实截断缺陷。
- `local_mass_check.py`、`local_mass_results.json`：上半素数带两层的固定原矩阵核验。
- `small_prime_audit.py`、`small_prime_layers/`：该原矩阵所有p≤45的负Smith层和正质量。
- `verify_ledger.py`、`mass_ledger.json`：全部有限处的精确乘积公式。
- `det_quadratic.cpp`、`minus.det`、`plus.det`：分数自由精确行列式及完整结果。

依赖：Python 3.10+、NumPy、SymPy。只有重算内部行列式才需要C++17和GMP开发库。直接核验可使用随包提供的det文件。

原矩阵和原解位于 `input/`，其字节未修改。运行本轮Python程序会刷新本轮对应结果JSON，不会访问网络或修改远端仓库。
