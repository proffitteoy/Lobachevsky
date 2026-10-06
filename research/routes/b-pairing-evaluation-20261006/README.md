# B 配对评价包

本包包含原 source 到 B 配对的实际高精度路径运输、参考周期行的归一化推导、完整输入与可重放输出。

**一般 Milnor 猜想及 N=12 完整无关性未证明。数值运输不使用区间算术，因此本包不是非零定理的计算机辅助证书。**

正文为 `REPORT_ZH.md`。已计算两个输入：一个1/3单通道，以及实际1/3、2/3反射源对。后者不等于完整N=12 source驱动。

## 验证已交付数据

```bash
python verify_results.py
```

该命令检查文件哈希、187项精确代数断言及四份完整数值输出的一致性。它不会把精度一致性认证成真值误差界，也不会重新执行全部路径运输。

## 重新计算一组完整路径

需要Python、SymPy、mpmath，以及C++17编译器与GMP开发库。

```bash
python run_transport.py --case paired --setting high
```

可选 `--case raw`，可选 `--setting low`。脚本同步运行并保存检查点，可用同一命令恢复；模型或设置不匹配会拒绝复用。新结果写入 `recomputed/`，冻结数据不覆盖。

## 文件

`transport.cpp` 是实际GMP Taylor运输实现；`models/`保存实际有理微分方程；`results/`保存四组完整输出与日志；`numerical_results.json`保存数值解析结果和限制标记；`exact_checks.py`及`exact_results.json`保存精确核验。

`export_ode.py`可从随包原输入重建模型：

```bash
python export_ode.py --xi 1/3 --d 8
python export_ode.py --xi 1/3 --d 8 --paired
```

这两个命令会写入`models/`；为保留原字节，重建前应复制本包。原模型的source首项常数是500位mpmath数值，其余微分方程系数均为精确有理数。没有联网需求，没有远端仓库写操作。
