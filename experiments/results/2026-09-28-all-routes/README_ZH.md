# 本轮结果包

阅读入口：`REPORT_ZH.md`。摘要数据：`computation_summary.json`。

本包记录对五条外部路线的实际适配、辅助证明和精确试验。新增一般偶分母上的组合尾项满秩引理、同时边界 Padé 正规性，以及保留单个负点原子的全嵌入行列式估计。没有证明主猜想，也没有证明原 Rodrigues BLOCKER。没有修改远端 GitHub 仓库。

精确算术共 903 个净范数证书，当前没有一个上界小于 1；另有 522 个移动素数层、49,344 个数域元素同余，逐一核对 153,408 个有理坐标。有限结果的边界见报告第 12 节。

## 复算

使用 Python 3.11 或更高版本，在本目录执行：

```bash
python -m pip install -r requirements.txt
python verify_all_routes.py
python verify_extensions.py
python verify_atomic_hankel.py
python verify_integer_kernels.py
python verify_analytic_checks.py
python verify_atomic_analytics.py
```

这些脚本不访问网络，不读取认证信息，不写远端仓库。复算会覆盖本目录同名结果文件。运行时间字段和数值诊断的末位可能依赖环境；精确分母理想、整数范数、正交方程、同余和有理阈值比较是主要复核对象。`computation_summary.json` 是打包时的汇总，不由上述脚本自动更新。

`verify_all_routes.py --route beta --M 8 12 --out /path/to/new_output` 支持缩小模型范围；避免把局部范围输出覆盖完整结果后误认为仍有 903 个模型。

## 文件说明

报告完整写出新构造、非零性证明、所有嵌入的同一对象估计和仍缺失的全处分母估计。六个 Python 文件对应精确算术、扩展检查、新原子结构、同次数整数核及两类独立高精度诊断。

JSON 文件保留真实分母理想范数、乘法范数、整数范数断言结果以及有理误差界。对数仅用于显示，不参与严格阈值判断。`pade_large_prime_audit.json` 使用全部正交方程和右端项的最大原始分母指标 `h*(N+n)-1`，不会漏算线性系统右端项。

`SHA256.json` 列出打包时各文件的 SHA-256。复算覆盖文件后哈希自然改变，特别是包含运行时间的文件。包中不包含外部论文 PDF；原始来源和阅读范围在报告第 13 节。
