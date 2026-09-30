# 2026-09-30 算法整合研究包

先读 [REPORT_ZH.md](REPORT_ZH.md)。本轮提供一般偶分母的原域 Bézout 正则化、共同理想成本、内部 Smith 保留界、二维首极点层 Hankel 分解，以及完整 Rodrigues 分子—归一化的多层局部算法。主猜想、原 BLOCKER 和新族无限阶净预算仍未证明。

`algorithms.py` 实现新接口，直接复用相邻 `2026-09-30-pascal-mellin` 目录的 `core.py` 与 `verify_mellin.py`；两份旧文件保持不变。`verify.py` 运行全部精确回归。`results.json` 是冻结摘要，包含参数、源码哈希及完整结果数组的哈希。更大的完整整数记录按以下命令重建，避免默认覆盖旧证据。

在仓库根目录执行（Python >=3.11，SymPy 1.14.0）：

```bash
python experiments/results/2026-09-30-arithmetic-integration/verify.py \
  --out /tmp/lobachevsky-integration-results.json \
  --details /tmp/lobachevsky-integration-details.json
```

Windows 可把 `/tmp/...` 改成一个尚不存在的本地路径。已有输出须显式使用 `--overwrite` 才能覆盖。程序不联网，不读取凭据，不写远端仓库。验证环境为 Python 3.13.5、SymPy 1.14.0。JSON 中对数仅用于展示，通过阈值以精确有理数比较。

主要范围：49 个正则化配置；100 个 Rodrigues 全局分母配置与 2,588 个局部素数检查，另有 4 个高归一化层；18 个旧族共同理想对照；23 个新二维配置、335 个首层 Hankel 检查及 30 个内部因子保留检查；192 个随机矩阵的精确 Smith 对照。全部断言通过，23 个新族净证书均未小于 1。

`MANIFEST.sha256` 列出本目录交付源码、报告与摘要的哈希，不包含清单自身。报告给出全阶命题及证明；有限测试不替代证明审定，也不构成无限阶总预算估计。完整 Rodrigues 接口是任意阶有限算法，尚非有界状态自动机。
