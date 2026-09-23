# N=12 阻塞 A 研究补充 · 2026-09-23

**未证明阻塞 A，也未证明 Milnor B 的 N=12 情形。**

先读 `N12_BLOCKER_A_2026-09-23.md`。报告给出本原范数归一化、单位投影定理、显式二次极点递推、全阶非零子列与整数化前收敛证明，以及实际失败预算。

本包保存本轮实际生成的程序和结果，不包含第三方论文 PDF，不修改远程 GitHub 仓库。

## 内容

- `N12_BLOCKER_A_2026-09-23.md`：中文报告、完整证明、来源与证据边界。
- `scripts/attack_a.py`：重建旧 Hermite–Padé；O=Z[√3] 的精确 Euclidean gcd；本原范数预算。
- `scripts/unit_bridge.py`：从精确代数系数生成两组整数形式，核对行列式恒等式。
- `scripts/pole_recurrence.py`：共同参数下的新显式递推及本原整数系数。
- `scripts/shared_parameter.py`、`norm_anchored.py`、`direct_type_i.py`：三个有限原型。
- `scripts/validate_results.py`：独立恒等式检查、2048 位有理 √3 包围、三个巨大非零形式的严格区间认证。
- `results/`：已经执行的 CSV、精确整数/有理数 JSON 与验证摘要。
- `MANIFEST.json`：环境、证据范围及 SHA-256 清单。

## 安装与复现

要求 Python 3.10 或更高；实际测试 Python 3.13.5、mpmath 1.3.0、SymPy 1.14.0。

```bash
python -m pip install -r requirements.txt
python scripts/run_all.py --output reproduced_results
```

有限功能检查，不覆盖交付的完整证据范围：

```bash
python scripts/run_all.py --quick --output quick_check
```

Windows 可使用 `py -3.12` 或其他已安装版本。安装依赖之后，实验无需联网。复现结果会写入新目录，不会覆盖随包的 `results/`。

## 独立执行与范围

```bash
python scripts/attack_a.py --orders 1,2,3,5,10,20,50 --output my_results
python scripts/unit_bridge.py --output my_results
python scripts/pole_recurrence.py --max-order 150 --output my_results
```

`unit_bridge.py` 读取同一输出目录中的 `projective_exact.json`。`validate_results.py` 的完整认证需要第 50 阶 HP 与第 150 阶新递推；使用 `run_all.py` 默认完整模式即可满足要求。

type-I 原型仅稳定完成 `(d,m)=(4,6),(4,8)`；不要把自行增大参数后的运行速度或成功率视为本包保证。该原型在导入时对已安装 SymPy LLL 模块的取整函数作精确整数替换，以避免中间大整数被隐式转换为浮点数；只影响当前 Python 进程。

## 数据解释

`projective_reduction.csv` 同时保留“全部多项式系数清分母”“代数点交叉值清分母”“O 中本原约消”三种预算。正确的仓库对照列是 `log_repo_style_cross_budget_over_n`，不能混用较粗的 `log_unreduced_budget_over_n` 来夸大节省。

`unit_bridge_exact.json` 保存实际整数系数，不依赖重新估计特殊值来验证行列式。单位指数的选择使用高精度数值；无论选择任何整数指数，整数性与行列式恒等式都严格成立。

`pole_recurrence_exact.json` 保存精确 u、v、P、Q 和本原整数化倍率 λ；该倍率是正有理数，不一定是整数。

`validation_summary.json` 把精确验证与高精度检查分开。三个严格区间证书证明了特定形式很大且非零，**不能用于宣称全阶不可能性**。其余 CSV 对数是高精度显示值，未做全阶区间认证。

所有结果都明确保留 `ratio_irrationality_proved=false`。数学证明的范围请以中文报告中的具体定理为准。
