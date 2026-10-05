# 同一饱和商的整数条带表示

先读 `REPORT_ZH.md`。本包固定原 `n=1,d=19` 输入用于精确复算；全阶量词由报告证明承担。

```bash
python -m pip install numpy sympy
python strip_compression.py
python crt_structure.py
```

不需要编译或运行原大行列式算法。程序不访问网络、不写入 `input/`，但会重写本包自身的派生矩阵和结果文件；保留冻结版本时请在本包副本运行。

复算结论：同一完整辅助商逐项保持，新的整数矩阵仅有线性规模；原真实分母没有因坐标变化下降。一般猜想尚未闭合。
