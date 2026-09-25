# 2026-09-25 v2 补充说明

本包在原 `Lobachevsky_core_attack_2026-09-25.zip` 基础上新增
`FOLLOWUP_BLOCKER_AUDIT_ZH.md`，记录范数收尾、N=12 Route 2 接口、
两条失败闭合路线及当前真正需要的新定理。

# Lobachevsky 核心攻关记录（2026-09-25）

正文为 `RESULTS_ZH.md`。主要结果是二进制行平衡的子式判据、全部偶分母的半周期代数基，以及当前 Chebyshev 逼近的素数阶 Frobenius 同余和非退化性。**本包没有证明 Milnor B 或 N=12。**

核对仓库提交：`7f00f053dfdefff2f03525beea8c0658703ab7c3`。未修改远程仓库。

安装 SymPy 后，从本目录执行：

```bash
python -m pip install -r requirements.txt
python verify_core.py
python verify_anchor.py
python verify_boundary.py
```

`verify_core.py` 检查 15 个有限格模型、15 个素数同余实例和 3 个已知关系对照。`verify_anchor.py` 检查 19 个有限半周期基及证明中的 4 个例外。`verify_boundary.py` 检查 13 个具有同一素数同余但极限相关的对照。对应 JSON 保存精确分数、坐标、行列式与证书。

原始全阶证明在正文；这些有限检查不是全阶证明的替代。外部参考及其适用边界见正文末节。代码使用精确有理数，不使用浮点数生成认证结论。
