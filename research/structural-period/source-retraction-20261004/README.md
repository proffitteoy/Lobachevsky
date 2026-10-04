# 原规范 source 重构与周期敏感投影

2026-10-04，基线 `dafa42d3ed6d757fada98ab9fddf386875eb5b3b`。一般 Milnor 猜想仍未证明。

[完整证明](PROOF_ZH.md)与[系数域及作用范围复核](SCOPE_AUDIT_ZH.md)一起阅读。正文将已有单源 rank-one 恒等式整合为同一个全模数、有理系数的 source 返回。参数导数通过双重整除保留，全部 Galois 源通过整多项式统一，未增加逼近阶数或扫描范围。

核心构造为 `Omega=(B^(2M)-I)^10(I-T)`、`Pi_0=F_M(Omega)^2/F_M(0)^2`、`Pi_s=I-Pi_0`。在规范源的逆像上，它们是互补投影；`Pi_s` 恢复源，`Pi_0` 保留原齐次周期方向。完整边界及 Euler 核继续保留，不把普通核误认成三维齐次模块。

`2<=d<=5` 时直接覆盖原 raw value/参数导数对；任意原固定 `d>=2` 经明确 Euler 交织覆盖同一源商，不替换原目标或其算术预算。N12 的多项式与共同系数分母完全显式：

```
C = 4*24^10
F(X) = (X^2-724*C*X+C^2)(X-C)(X-32*C)(X-243*C)
D = 2^330 * 3^110
```

这里 D 只清群代数系数；不是最终辅助数的分母预算。群代数线性组合不是单一 continuation word，也不自动给出共同全纯覆盖。原周期敏感行的实际配对和正算术预算仍未完成。

复算：`python verify_source_retraction.py --out verification.json`。需要 Python 3 与 SymPy 1.14.0。九组结构性精确核验通过；没有阶数循环、模数扫描或数值解析继续。`SOURCE_PROVENANCE.json` 固定数学输入与外部原文审读范围。
