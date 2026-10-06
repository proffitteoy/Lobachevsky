# 实际 source 的完整返回与共振参数处理

阅读 `REPORT_ZH.md`。本包固定此前使用的 `995355a9` 对象，未修改远端。一般猜想尚未证明；新推导未经外部独立审定。

核心文件：

- `REPORT_ZH.md`：完整证明、共振极限、原 d 的规范恢复和适用范围。
- `return_formula.py`：实际原点返回公式及独立的 x=1 Frobenius 计算；含 ξ=1/2、2/3 的显式值，以及 ξ=2/3 的第一参数导数。
- `derive_spectral.py` / `spectral_coefficients.json`：六个精确谱多项式。
- `exact_checks.py` / `exact_checks.json`：92项符号/有理结构检查。
- `euler_checks.py` / `euler_checks.json`：36项原 d 的精确局部系数比较。
- `run_numerics.py` / `numerical_checks.json`：9项非区间数值诊断，不作为严格误差证书。

复算：

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

复算结果写入 `recomputed/`，不覆盖冻结证据或 `input/`。

直接数值评价一个非零有理采样：

```bash
python return_formula.py --xi 2/3 --d 2 --dps 95 --terms 500
```

输入变量为 `x=16z`。命令行诊断固定 x=1/4；导入函数可选择其他 0<x<1。显式六项反射公式的直接计算范围为 d=0,…,5，其中本研究实际使用 d≥2。更大的原 d 用报告中的规范 Euler 积分；`local_jump` 可直接计算该原 d 的局部半整数分支，用于数值诊断。

本包没有评价完整高三矩扩张的 B 配对，没有给出原周期无关性的整数范数或 CDT 矛盾。Gamma 常数未被当作已经证明属于数域的数。
