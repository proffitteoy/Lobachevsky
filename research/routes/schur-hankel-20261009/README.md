# 复算说明

本目录是2026-10-09对 Lobachevsky 三条路线的深入检验。主猜想未证明；没有修改远端仓库。

先读 `REPORT_ZH.md`。依赖 Python、SymPy、NumPy。实际环境版本记录在 `ENVIRONMENT.json`。

`python schur_scan.py` 重建2194个首活跃带局部分支。`python double_lift.py` 独立复算 M=10 的二重约消。`python verify.py` 重做恒等式、换基、分母理想和已有数据的精确比较。

完整矩阵扫描先运行 `python explore.py 8`，并把最后的参数依次替换为10、12、14、16；再运行 `python extended_scan.py`。后者识别已有的 `extended_scan.json` 并从未完成参数继续。需要完全重建时，先将该 JSON 移走再运行。没有任何网络请求或远端写入。

JSON 内的大整数和有理数保存为十进制字符串。`log_*` 和 `energy_*` 字段仅供展示，全部成功/失败比较由精确有理数确认。

`local_arithmetic.py` 继承上轮公开交付的局部算术函数，增加返回完整模矩阵供独立检查。本轮不是对上游论文 Lean 工程的重建。
