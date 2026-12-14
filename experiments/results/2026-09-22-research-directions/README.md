# 2026-09-22 研究方向计算复核

本目录保存 `Lobachevsky_research_directions.zip` 中与计算直接相关的原始文件。文件字节保持与 ZIP 成员一致；数学推导正文归档于 [research_derivations_zh.md](../../../archive/submissions/research_derivations_zh.md)。

## 复现结果

- `check_formal_bases.py 3 400` 完整运行，无异常；398 条结果与 `formal_basis_results.json` 逐条相等。这是 (3\le N\le400) 范围内的精确有理线性代数检查。
- `verify_reductions_and_drums.py` 在 Python 3.12.0rc3、mpmath 1.3.0 下完成。重新生成的 JSON 与包内结果在解析后的所有字段上完全相等。
- Windows 文本写入把重新生成文件换成 CRLF，因此重算文件与包内 LF 文件的 SHA-256 不同；这是换行差异，不是数据差异。本目录保留包内 LF 原件。
- 最大约化误差为 `2.37389193643994968686831056739048928855524146e-66`，最大导数误差为 `3.70327142084632151151456448512916329014617668e-64`；60 个固定种子随机样本都没有超过候选最大值。

## 证据边界

`formal_basis_results.json` 的证据等级是有限范围的精确检查；它证明保存的有限矩阵秩事实，不证明函数求值映射单射。`numerical_checks.json` 是高精度数值证据，没有区间算术误差证书。drum 的全局极值、渐近和有理角分类仍以 [推导正文](../../../archive/submissions/research_derivations_zh.md) 的数学论证及其来源为准，并等待独立审稿和优先权核查。

## 运行命令

```powershell
py -3.12 -B check_formal_bases.py 3 400
py -3.12 -B verify_reductions_and_drums.py
```

第二条命令会重写 `numerical_checks.json`，在 Windows 上可能只改变换行格式。若需保留本目录原件，应在独立工作副本中运行。
