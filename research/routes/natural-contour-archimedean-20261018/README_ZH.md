# 自然周期矩阵路线：本轮完整推导与复核包

基线提交：c1415b65b05e3f5e670587fd0ad5226419b377ad（2026-10-18）。

**Milnor 猜想 B 仍未获得无条件证明。** 本包包含一般非零周期嵌入的双侧渐近、一般 N 的 log16 全阶上界、N=12 原首主块的精确相位分解，以及直接有限处核验。主猜想需要的严格负完整范数预算尚未证明。

## 阅读顺序

直接阅读 REPORT_ZH.md 可获得所有定义、证明和有限核验范围。各 CONTINUATION_*_ZH.md 是相同内容的分篇版本。SOURCES.md 给出固定提交下的原仓库来源及分析背景。

建议接入路径为 research/routes/natural-contour-archimedean-20261018/。这是可复核的研究稿，尚未写入远端仓库，也未改写 MAIN 为无条件证明。

## 复现环境

本轮环境：Python 3.12.14、python-flint 0.9.0、SymPy 1.14.0、mpmath 1.3.0。依赖版本见 requirements.txt。无需联网读取项目数据；安装依赖后，核验只使用本包中的代码和明确给定的数学常数。

在本目录内运行：

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
mkdir rerun
python check_continuation.py --output rerun/continuation_checks.json
python check_energy.py --output rerun/energy_diagnostics.json
python check_phase.py --cached signed_probe_results.json --output rerun/phase_checks.json
python probe_large_primes.py --orders 20 40 80 --output rerun/large_prime_probe_results.json
python probe_large_primes.py --orders 160 320 --output rerun/large_prime_probe_large_results.json
```

输出路径必须不存在，程序会拒绝覆盖。脚本在存在同级 deps 目录时优先使用它；通常安装到虚拟环境即可。

要独立重算相位检查复用的原有符号行列式，可以运行：

```bash
python probe_signed.py 20 60 120 240 --output rerun/signed_probe_results.json
python check_phase.py --cached rerun/signed_probe_results.json --output rerun/phase_checks_fresh.json
```

## 证据范围

| 文件或方法 | 核验内容 | 逻辑作用 |
|---|---|---|
| continuation_checks.json | 2112 个精确局部元素比较、51 个精确范数赋值检查、12 个 Arb 围道积分、4 个有无限核的模型 | 独立有限核验，不替代一般证明 |
| phase_checks.json | 6 个新增 Gram／边框 Arb 积分、2 个边框对偶范数核验、4 个全相位行列式区间 | 只针对精确定义的实零周期方向，未假定其有理 |
| large_prime_probe_results.json 与 large_prime_probe_large_results.json | 979 个“阶数—素数”对的全部剩余域秩 | 固定有理测试方向 (-7,17) 的精确有限结果 |
| energy_diagnostics.json | 密度质量、一次矩及能量公式的高精度积分 | 普通高精度浮点诊断，未称为区间证明 |
| signed_probe_results.json | 20、60、120、240 阶原有符号行列式的 Arb 区间 | 原数据缓存，代码可完全重算 |

这里的两个方向严格区分：固定有理方向 (-7,17) 用于有限处检验；由实际周期比值决定的实方向用于相位积分。任何表格都没有把两者视为同一有理关系方向。

## 完整性

SHA256SUMS 覆盖包内除该清单外的全部文件。manifest.json 明确记录已证明的研究命题与未证明的主目标。不同机器的用时和浮点诊断最后几位可以不同；有限域秩、精确比较以及严格区间核验的断言应保持一致。
