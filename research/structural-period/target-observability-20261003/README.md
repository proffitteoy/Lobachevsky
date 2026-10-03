# 原周期可观测性与半投影的严格边界

2026-10-03。科学输入固定为 `a6de667a7dd06689197857a694dc3715f52d077e`。

- `ACTUAL_PERIOD_ROW_AND_SOURCE_BLINDNESS_ZH.md`：实际 scalar log 与核心坏行的精确 crosswalk；任意全局词中含 E 的观测均杀掉齐次模块，不能线性恢复原周期的直接 B 行；明确保留原规范算术信息
- `FIXED_FINITE_HALF_PROBES_CANNOT_OBSERVE_ALL_DIRECTIONS_ZH.md`：在已发表有限 Fourier 输入下，固定有限路径目录对素分母具有维数无界的实际有理盲区
- 三份独立审查分别核对完整 scalar/算术范围、全字词消去子结论及固定有限目录的量词

两种盲区具有不同量词，不构成原 Milnor 猜想的反例，也不排除利用原规范初值的非线性算术推断。本文未证明新整数取消词、共同好叶或获胜范数/CDT预算。

可重跑的精确数学核验：

```
python check_period_row_obstruction.py
python check_finite_probe_obstruction.py
```

前者通过28条精确断言；后者通过294条精确圆分正交性及537条实际 alias/盲区核验。一般结论由正文证明，有限测试只检查实现。
