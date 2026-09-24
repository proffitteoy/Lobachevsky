# N12 第二路线：本轮实际结果

基线：`proffitteoy/Lobachevsky@9a95fea7ecbd854b19ec5f6fa97b6d69e9b812da`。

正文：`N12_ROUTE2_STRUCTURAL_RESULTS_2026-09-24.md`。

**N12_proved = false。** 新增的是全阶卷积／Schur结构、归一化秩一极限、单调伴随度量，以及固定上界的全尾部双方向证书。没有证明两方向上界趋零。

## 核对已有证据（仅 Python 标准库）

```bash
python scripts/verify_delivery.py
python scripts/recurrence_obstruction.py
```

不要启用 `python -O`。验证器会重算指定系数、若干直接逆、Gauss 基条件、单调更新、度量比较，以及所有 d>=40 的固定上界证书。

## 从头重建（需要 g++ 和 GMP 开发库）

```bash
g++ -O2 -std=c++17 scripts/schur_metric.cpp -lgmpxx -lgmp -o scripts/schur_metric
python scripts/run_exact.py --degree 40 --direct-max 12 --control-degree 24
python scripts/verify_delivery.py
python scripts/recurrence_obstruction.py
```

全部构造只读取有理 Taylor 系数。`run_exact.py` 中的 timeout 是运行保护，不属于数学结论。

## 可选数值诊断

```bash
python scripts/analyze_results.py
```

此脚本额外需要 NumPy、mpmath。它对目标值的计算及谱因子 FFT 都只用于事后诊断，不参与精确构造或证明；小数不能替代证书。

## 证据边界

`target_exact.jsonl` 保存 d=2,...,40 的精确矩阵、Schur残差、原与伴随度量的约化基。`uniform_tail_certificate.json` 只证明固定共同上界 <7/10000 对所有 d>=40 成立，不证明趋零。`recurrence_template_exclusion.json` 只排除所写明的低阶／低次递推模板在指定有限窗口成立。负对照对象有显式有理关系，不能误认为原 N12 的反例。

完整数学推导在正文。有限验证器不等于对无限阶证明的独立同行审稿。没有写入远程仓库。归档不附带编译后二进制文件。
