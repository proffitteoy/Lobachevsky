# N12 C–Type-I 嫁接成果包

基准：`proffitteoy/Lobachevsky@f562b683d2ac23f53b7a2ebd1793527f2f314d06`。

**N=12 未证明。** 本包包含局部同余迁移及本原投影的全阶推导、两个结构化新族的有限实验、一个保留 C 同余的有理极限模型，以及实际失败候选的精确证书。不是一个 N=12 完成证明包。

先读 `N12_C_TYPEI_GRAFT_2026-09-24.md`。

仅验证已保存的有限结果（Python 标准库）：

```bash
python scripts/verify_delivery.py
```

完整复现：

```bash
python -m pip install -r requirements.txt
python scripts/graft_experiments.py
python scripts/scan_primitive_projections.py
python scripts/certify_selected_forms.py
python scripts/verify_local_bridge.py
python scripts/verify_delivery.py
```

搜索与对数表是数值诊断；局部同余、整数投影与最终实数区间断言使用精确算术。数值筛选不声称全局最优。所有全阶命题的依据在正文证明，有限测试不能替代它们。

没有对远程仓库写入。没有包含此前成果包或第三方论文。`MANIFEST.json` 给出当前文件的 SHA-256。
