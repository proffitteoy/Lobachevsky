# General-N Lobachevsky research attempt — 2026-09-25

本包针对一般分母，固定输入仓库提交 `57a56067316ded020aadd0248b66e4bd3bc8c0ca`。没有修改远程仓库。

**没有证明 Milnor B 或最后的整数最小值逃逸定理。** 全阶推导、具体失败位置与有限复核分开记录在 `REPORT_ZH.md`。

## 内容

`REPORT_ZH.md`：中文完整推导。第 2 节是旧 Chebyshev 极点障碍；第 3–4 节是全分母 Legendre 替换、误差、整性、Frobenius 同余和显式微分系统；第 5 节给出全部嵌入的覆盖以及标准分母证书的严格预算失败；第 6 节证明一般数域的分母理想 Smith 公式；第 7 节核对 Habiro/Iwasawa 的实际条件。

`scripts/verify_general.py`：整数圆分实域、两类多项式核、Frobenius、有限代数基、实际分母理想范数。

`scripts/verify_system_and_bounds.py`：微分方程、精确矩、完全有理误差证书、Smith 公式独立枚举复核、覆盖和 holonomy 预算。

`results/`：精确大整数与有理数 JSON，展示用浮点对数，以及成功运行日志。

## 复算

需要 Python 3.11 或更新版本和 SymPy 1.14.0。无外部网络、无数值识别、无未公开库。脚本按所在位置定位 `results/`。

```sh
python -m pip install -r requirements.txt
python scripts/verify_general.py
python scripts/verify_system_and_bounds.py
```

Windows 可把 `python` 替换为 `py -3.12`。

两份脚本复算时会覆盖本包内对应的结果 JSON。需要保留原始运行记录时，先复制整个目录再执行。运行时间字段因机器而异。

## 有限复核范围

偶分母：6、8、10、14、16、18、20、22、24、26、28、30、32。每个分母使用同一个程序；奇分母沿报告中已有的有理约化接入。

核心脚本：22 项普适系数恒等式，26 组“分母 × 核”Frobenius/有限基检查，288 条实际全处分母记录。补充脚本：13 个分母的微分系统检查，24 个模乘法像的独立核验，65 份完全有理误差证书，以及普适覆盖恒等式。

这些有限核验用于查错，不证明无限阶定理。报告中的全阶结论由相应正文证明；最后的周期独立性没有被证明。
