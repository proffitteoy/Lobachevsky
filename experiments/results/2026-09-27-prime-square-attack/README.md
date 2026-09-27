# 本轮阅读与复算入口

先读 `REPORT_ZH.md`。

本轮研究当前 Rodrigues 完整和的局部分母理想，得到大素数平方约消的必要权重门槛，以及一个缓慢增长尾长区域。主猜想未证明，也没有证明所有无限子列上的平方约消稀疏性。仓库基线为 `faf80bad29c1e562d82efe8538a56dee4087c427`；未修改该仓库。

## 文件

- `REPORT_ZH.md`：定义、全阶推导、有限证据、文献范围与停点。
- `verify_prime_square.py` / `prime_square_results.json`：M=8、m≤1024 的 470388 对移动大素数；完整理想交叉检查及每阶正预算证书。
- `verify_general_field.py` / `general_field_results.json`：12 个偶分母、126 组配置，包括首个非零系数不在 k=1 的方向。
- `verify_growing_tail.py` / `growing_tail_results.json`：增长尾长高度上界的 256 组精确一致性检查。
- `computation_record.json`：范围、执行限制及 SHA-256。

## 运行

使用 Python 3.10 或更高版本；本次实测 Python 3.13.5、SymPy 1.14.0。建议先复制整个目录，以保留附带的原始结果。

```bash
python -m pip install -r requirements.txt
python verify_prime_square.py --max-m 1024
python verify_general_field.py
python verify_growing_tail.py
```

程序默认覆盖其旁边的对应 JSON。第一条也可用 `--output another_result.json` 指定输出位置。增加 `--max-m` 只扩大有限检验范围，不证明任何无限阶稀疏性。

所有整除、模平方同余、理想范数及 B_m>1 判断使用精确整数；报告中对数小数仅用于显示。不需要访问私有 GitHub 仓库即可运行这些检查。
