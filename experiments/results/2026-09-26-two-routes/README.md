# Rodrigues 两条路线：实算与证明稿

本包分析两个具体提议：Mellin 阶乘比的分母与 arithmetic holonomy，以及完整残差的 Rhin–Viola/Thomae 型超几何变换。

**Milnor B 未证明。** 完整周期方向的净算术上界未建立。报告没有把自然参数族的最小共同分母当成所有可能微分基的最优 CDT 类型，也没有把合法的群恒等式当成新增公因子定理。

## 读取顺序

先读 `REPORT_ZH.md`。其中主要结论均有正文证明。`results/exact_checks.json` 保存精确核验和由公式计算的渐近常数；`results/numerical_checks.json` 是数值一致性诊断；`results/algebraic_geometry.json` 是代数分支的有限组合数据。有限检验不能替代证明。

## 复现

Python 3。实际环境版本见 `results/environment.json`。以下命令应在本目录执行：

```bash
python -m pip install -r requirements.txt
python verify_exact.py
python verify_numerics.py
python algebraic_geometry.py
```

脚本将结果写入本地 `results/`，不访问网络，不修改 GitHub。

## 文件

`denominator_rates.py` 使用精确有理断点与 digamma 函数计算单系数分母指数，并保留整数端点事件以计算前缀分母。`rhin_viola.py` 枚举全部 120 个群元素，生成四种有理倍率及其精确参数导数。`algebraic_geometry.py` 验证归一化母函数的 35 次、亏格 6 分支数据。其余两个脚本分别执行有理与数值核验。

最简示例：

```python
from fractions import Fraction
from denominator_rates import rates, derivative_rate_closed, prefix_rates
from rhin_viola import four_ratios

print(rates(4))                      # 单个系数 V_m(1/4), V'_m(1/4) 的渐近分母指数
print(derivative_rate_closed(4))      # 精确有理部分 14，加 log(256/27)
print(prefix_rates(4, 1))            # 前缀共同分母指数：96/11, 640/33
print(four_ratios(3, 1, 0, Fraction(1, 4)))
```

完整参数族的统一前缀分母斜率是 4h 和 8h；它与固定单参数、单个系数、CDT 加权矩阵类型是不同对象。完整余项保留 `1/(1+u)`；不能以 Mellin 矩的渐近式替代它的算术结构。

本包只含本轮报告、代码、运行日志和数据，不含第三方论文全文。
