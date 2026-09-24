# Character / regulator arithmetic package

研究对象：Milnor 的 Lobachevsky 有理点值猜想 B。基准提交：`8360441f1ffcb57246ed3be1d27e77eb0335d445`。

**没有证明主猜想，也没有证明新的非平凡分母。** 本包区分整 Bloch 类的模素数检测与一个实 regulator 的非零性。

先读 `CHARACTER_REGULATOR_RESULTS_ZH.md`。主要可复核对象是奇循环二重对数单位的有限域模幂检测矩阵；所有目标的实际实线性无关性仍未证明。

环境：Python 3.13.5、SymPy 1.14.0、mpmath 1.3.0。数值诊断使用 85 位，有限域证书完全使用整数运算。

安装依赖并复核已有证书：

```bash
python -m pip install -r requirements.txt
python verify.py
```

重新生成本轮全部数据：

```bash
python research.py
python verify.py
```

`research.py` 会覆盖本包内同名 JSON；不会读取或修改远程仓库。先备份已有输出再改变参数。

文件说明：

- `FINITE_PRIME_CERTIFICATES.json`：15 个 (N,p) 检测器、42 个分裂素数行、原始有限域乘积。
- `ODD_MODULE_COUNTERMODELS.json`：35 个抽象奇表示对照，不是实际 Bloch regulator 反例。
- `COTANGENT_EXACT_CHECKS.json`：5 个分母的数域内余切系数秩。
- `ASYMPTOTIC_DIAGNOSTICS.json`：28 个高精度实渐近诊断，不是区间证明。
- `VERIFICATION.json`：生成环境和计数。
- `INDEPENDENT_VERIFICATION.json`：第二个程序重读并直接重算的精确验证结果，不表示外部同行审稿。
- `MANIFEST.sha256`：其余文件的 SHA-256。

所有一般证明和来源边界均在正文，不从有限实验外推主猜想。
