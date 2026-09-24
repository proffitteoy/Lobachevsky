# 圆分算术与最终正规性研究包

先读 `ARITHMETIC_AND_NORMALITY_ZH.md`。本包没有证明 Milnor B 或 N=12。

## 复现

Python 3.10+，本轮运行环境详见 `VERIFICATION_ALL.json`。安装依赖：

```bash
python -m pip install -r requirements.txt
python verify_all.py
```

`verify_all.py` 重新读取全部 35 份有限模型，复核端点、Taylor 消失、算术提升格、辅助行列式有理下降及分段积分上界。数值值与积分检查仅作诊断。该程序不运行一个不存在的“无限阶证明验证器”；最终正规性的数学证明在报告 §4。

## 文件说明

- `ARITHMETIC_ALL_35.json`：完整 Smith／指标审计与小素数赋值展示。
- `DETERMINANT_DESCENT.json`：显式圆分因子和下降后的有理辅助行列式。
- `CANCELLATION_CERTIFICATES.json`：原 20 组模型的合并余项界，包含相同行重算结果。
- `EXTENDED_CERTIFICATES.json`：15 组新增模型的合并余项界及算术审计。
- `SUBDIVIDED_LEVEL_3.json`：35 组最终的 8 区间 Bernstein 有理上界。
- `VERIFICATION_ALL.json`：独立重读后的完整复核结果。
- `NORMALITY_DIAGNOSTICS.json` 与 `NORMALITY_LARGE_M_DIAGNOSTICS.json`：首项行列式公式的精确代数实例与高精度渐近诊断。
- `reference/`：前轮必要的原始模型、生成器和报告。`extension_inputs/`：新增精确模型。

## 从头生成有限结果

```bash
python arithmetic_audit.py
python cancellation_refinement.py
python extend_tests.py --N 5 8 12 15 16 --m 3 4 6
python subdivision_bound.py --level 3 --extended
python normality_diagnostics.py
python verify_refinement.py
python verify_all.py
```

扩展与分段脚本会跳过已保存的同参数条目；需要重生成这些文件时，可先将对应输出 JSON 另存或删除。`verify_all.py` 不跳过任何条目，会重新计算并比对全部最终上界。

远程仓库未修改。这里的全阶结构结论为本轮推导，不宣称文献优先权；主猜想所需的净判据量趋零尚待证明。
