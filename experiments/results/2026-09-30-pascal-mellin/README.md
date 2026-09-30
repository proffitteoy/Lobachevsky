# Lobachevsky：Pascal–Borchardt 与二维 Mellin 研究包

日期：2026-09-30。冻结仓库基线：`f69af396ea53c66467f48f1902ad3dbff0cf91de`（#025）。

先读 `REPORT_ZH.md`。它包含本轮构造、全阶辅助命题及证明、精确实验和证据边界。

**主猜想、原 Rodrigues BLOCKER 和本轮新二维族的无限阶算术收尾均未证明。** 216 个按构造配置计数的主要净范数证书中，0 个小于 1。配置可能对应相同的代数数，不能当作独立统计样本。没有修改远端仓库。

## 本轮得到什么

原数域内的二次正则化适用于 M=8、10、12 的每个固定非零整数方向。一般偶分母的论证允许固定有限扩域，但本包仅实现二次实圆分域的精确实验。

二维 Mellin 的相位匹配严格消去所有新增的 weight-one 周期；大小为 (n+1)^2 的 Gram 矩阵，其目标周期系数矩阵秩为 2n+1。整可逆的边界/内部基把全部周期集中在左上角；其余矩阵块具有多项式权重和有限 Cauchy 张量表示。周期无关块的归一化已计入全部新分母，在 45 组测试中改善 32 组净证书，但没有使证书小于 1。

Pascal 变换保持行列式及真实分母理想不变。Borchardt 只能用于合法展开后的 primitive Cauchy 项，不能直接套到混合平方倒数核上。

## 复算

需要 Python 3.11 或更新版本。本次执行环境为 Python 3.13.5、SymPy 1.14.0、mpmath 1.3.0。先复制本目录到新的工作目录，避免覆盖冻结 JSON。随后运行：

```bash
python -m pip install -r requirements.txt
python verify_pascal.py --max-B 5
python verify_mellin.py --max-n 2
python verify_extensions.py
python verify_analytic.py
python verify_schur.py
python verify_block_polynomial.py
```

`verify_schur.py` 读取同目录下 `mellin_results.json` 与 `extension_results.json` 的配置列表，应在这两个验证器之后执行。所有验证器会覆盖自身的结果 JSON。只缩小某个范围后，不能继续声称得到了本报告的完整配置数量。

程序无需访问 GitHub 或互联网，不读取凭据，不写远端仓库。`pip install` 本身需要访问软件包来源；依赖已经安装时可跳过安装步骤。

## 文件

| 文件 | 内容 |
|---|---|
| `core.py` | 精确实圆分域、符号判定、正则化、Smith 分母理想及范数、解析有理证书、整可逆基 |
| `verify_pascal.py` | 108 组 Hankel/Pascal 配置，最大子式及平方和备用线，266 个 Borchardt primitive 项 |
| `verify_mellin.py` | 36 组二维配置、相位匹配、低秩周期和边界分块 |
| `verify_extensions.py` | 9 组更大矩阵、6 组形式周期行列式次数检查 |
| `verify_analytic.py` | 360 个方向的正则化，6,840 项精确符号检查；130 位积分/行列式诊断 |
| `verify_schur.py` | 45 组周期无关块归一化，完整逆分母和范数成本 |
| `verify_block_polynomial.py` | 15 组多项式化配置，672 个交叉/内部矩阵元素的独立精确核验 |
| `*_results.json` | 六份冻结结果；所有过阈值判断使用精确有理算术 |
| `computation_summary.json` | 范围与主要结果摘要，不由单个验证器自动更新 |
| `reproduction_check.json` | 六个验证器在隔离副本重跑后的逐文件一致性检查 |
| `SHA256.json` | 交付文件的 SHA-256 清单；不列清单本身 |

`REPORT_ZH.md` 末尾列出原始来源和实际阅读范围。本包不包含外部论文 PDF 或私有仓库认证信息。

## 证据强度

有限精确检查验证所列矩阵和参数；130 位数值计算仅是独立诊断。报告中的全阶结构命题依靠正文推导，重跑程序不等于独立审定这些证明。最终仍需对同一个辅助代数数、同一个无限子列给出完整算术上界，不能把不同构造的误差和分母拼接。
