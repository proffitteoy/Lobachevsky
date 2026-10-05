# 核格与块递推研究包

从 `REPORT_ZH.md` 阅读证明及适用范围。一般猜想没有在本轮闭合。

验证已有的饱和整基、约化基、边界矩阵和递推证书：

```bash
python reproduce.py
```

从头重建整基与约化基（需要 C++17 和 GMP 开发库）：

```bash
python reproduce.py --rebuild
```

输出位于 `recomputed/`，不会覆盖原输入或冻结结果。Python 依赖见 `requirements.txt`。

`plus.reduced_verified.json` 与 `minus.reduced_verified.json` 包含真正的 Z[√3] 核基及 2×2、1×1 整数边界矩阵；每个二次域元素以 `[有理整数系数, sqrt(3)整数系数]` 保存。`*.kernel.json` 包含独立饱和证书和完整格体积。显示小数不参与精确证据比较。

所有有限计算固定在原 n=1,d=19,q=(1,-2),S=S0+3D；全阶理论见报告。未推送任何远端修改。
