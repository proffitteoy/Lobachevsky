# 一般分母的大公因子分析与精确复算

**本包没有证明 Milnor B 或最后的高度定理。**

`REPORT_ZH.md` 给出全部定理、证明、输入边界和未证步骤。主要新结果是固定一般 M、固定任意非零整数 q 的逐项公因子精确指数，以及包含求和后约消的局部 Smith 公式。逐项抽因子的限定证书不够收尾；不能将这一结论写成真实分母的下界。

## 复算

需要 Python 3.11 或更新版本，以及 SymPy。实际运行环境为 Python 3.13.5、SymPy 1.14.0。

```bash
python -m pip install -r requirements.txt
python scripts/verify_gcd.py
```

从本目录运行。脚本不连接网络，不读取外部输入，也不操作远程仓库。它会重写 `results/` 下的四个 JSON 文件和摘要；标准输出可另存为运行日志。内置测试覆盖 12 个偶分母、三个素数次数和固定整数方向，共 93 份全局记录，3985 项大素数模平方检查与 1689 项全层局部检查。数学判断使用精确整数或有理数，对数只用于显示。

## 文件

- `scripts/cyclotomic.py`：实圆分域整幂基、乘法矩阵、周期 u_k。
- `scripts/verify_gcd.py`：逐项 gcd、理想 HNF、全局 Smith、两种局部检验。
- `results/gcd_heights.json`：93 组精确分子、标准分母、理想范数及显示斜率。
- `results/local_residues.json`：模素数平方的局部—全局相容性。
- `results/all_prime_layers.json`：n=23 时全部标准分母素数处的局部—全局相容性。
- `results/summary.json`、`results/run.log`：运行结果与环境。
- `PROVENANCE.json`：输入与来源记录。
- `MANIFEST.sha256`：除自身外的文件校验。

有限检查不证明无限阶额外公因子增长，也没有把测试方向当作真实周期关系。
