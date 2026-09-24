# global-cyclotomic：一般 N 的精确研究原型

本包从本原有理目标直接构造圆分 Type-I 辅助多项式，并计算含目标子式成本的认证误差上界。**不包含 Milnor B 或 N=12 的完整证明。**

完整数学推导与证据边界见 [GLOBAL_CYCLOTOMIC_RESULTS_ZH.md](GLOBAL_CYCLOTOMIC_RESULTS_ZH.md)。研究基准为 `proffitteoy/Lobachevsky@50e7305b74f1292a1ecbd043cb27e58087dcc467`。本包未修改远程仓库。

## 内容

`global_cyclotomic.py`：实圆分数域、有理微分系统、端点预约束 Padé、精确域高斯消元、有限整数盒选行、有理区间误差与子式账本。

`lattice_refinement.py`：对相同有限图样补做七档 LLL 选行，允许目标高度大于 8；选出的整数行重新接受精确有理误差计算。不是无限阶格定理。

`verify_results.py`：重新读取有限证书，检验精确端点、Taylor 消失、形式关系矩阵和长截断的有理秩；复核 LLL 输出的有理误差。90 位实际周期值与积分仅作为额外诊断。

`results/`：20 组有限代数构造和整数盒证书、4 个汇总文件。`LLL_CERTIFICATES.json`：20 组补充格选择结果。`VERIFICATION.json`：复核结果与运行环境。`RESEARCH_STATUS.json`：供下一轮程序/智能体读取的状态和缺口。

## 安装与复现

Python 3.11 或更高版本。依赖版本见 `requirements.txt`；本次实际环境为 Python 3.13.5。无需 Sage、Mathematica、fpylll 或网络 API。

Windows PowerShell / CMD 中，在本文件夹内运行：

```powershell
py -m pip install -r requirements.txt
py verify_results.py
```

重新生成全部有限结果：

```powershell
py global_cyclotomic.py --N 5 8 12 15 16 --n 3 --m 1 --height 8 --out results
py global_cyclotomic.py --N 5 8 12 15 16 --n 4 --m 1 --height 8 --out results
py global_cyclotomic.py --N 5 8 12 15 16 --n 6 --m 2 --height 8 --out results
py global_cyclotomic.py --N 5 8 12 15 16 --n 8 --m 2 --height 8 --out results
py lattice_refinement.py
py verify_results.py
```

Linux/macOS 中把 `py` 换成对应环境的 `python`。若有多个 Python，先激活安装了依赖的虚拟环境。

## 参数与范围

要求 `n>2m>=0`、`height>=1`。N 是一般参数；默认五个 N 只是回归测试。N=3、4、6 的一维目标由正性直接处理。有限整数盒搜索有 200000 个候选格点的保护阈值，避免维数增加造成指数级内存占用；大维数应换用格选择或降低 `--height`，不能把这个小型原型称为高维可扩展求解器。

代数运算严格在 `Q[T]/Psi_N(T)` 中完成。JSON 中数域元素按 T 的降幂系数保存；外层多项式按 z 的升幂系数保存。`P[target][a][z_degree]` 表示第 target 个单位整数目标的第 a 个函数系数。每个有限构造保存所有系数以及非零高斯主元。

`*_rational` 字段是真正的有理认证值；`*_diagnostic`、`*_upper` 的 JSON 浮点数仅供显示。低于 1 的一个有限上界不证明线性无关；需要报告定理 4.1 的量沿无限子列趋零。

## 尚未证明

本构造的无限正规子列；提升系数与整数子式的统一数量关系；最终认证量趋零；当前系统满足某个可直接调用的 adelic holonomy 完成定理。不能从这些有限结果直接填写任何一项“已完成”。
