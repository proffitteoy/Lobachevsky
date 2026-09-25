# Lobachevsky：2026-09-25 技术攻坚与精确实验

**没有证明 Milnor B 或 N=12。** 先读 `REPORT_ZH.md`，其中给出明确构造、全次数论证与剩余缺口。无需联网运行本包。

## 复现

要求 Python 3.11 或更高版本。两个主要数据脚本仅依赖标准库；验证脚本另依赖 `sympy`、`mpmath`。

```bash
python -m pip install -r requirements.txt
python cheb_probe.py
python split_probe.py
python verify_math.py
```

Windows 也可将 `python` 替换为 `py -3`。各脚本会覆盖本目录内同名 JSON，不会修改目录外文件，不会连接 GitHub。

## 文件

- `REPORT_ZH.md`：完整中文研究笔记、证明、证据边界、来源定位。
- `cheb_probe.py` / `chebyshev_exact_results.json`：原 M=12 Chebyshev 逼近及真实分母理想范数。
- `split_probe.py` / `split_exact_results.json`：M=4、6 分模合成，含严格有理误差上界。
- `verify_math.py` / `verification_results.json`：符号恒等式、有限精确核指数检查和 100 位数值交叉检查。
- `MANIFEST_SHA256.txt`：交付时文件校验值。重新运行或修改文件后校验值可能改变。

JSON 中分子、分母和理想范数以十进制字符串存储，避免被浮点数损坏。显示的对数是近似值；整性和约消使用 Python 精确整数与 Fraction。

证明与实验的地位不同：全次数结论由报告中的证明承担；有限计算仅用于回归与发现错误。没有向远程仓库推送内容。
