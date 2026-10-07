# 一般 N 的体积路线研究包

**一般 Milnor–Lobachevsky 猜想未证明。** 完整量词、证明和边界见 [REPORT_ZH.md](REPORT_ZH.md)。

本包包含一般分母径向体积公式、余切二阶观测单射、显式曲率下界、未修正形变的 Bloch 边界障碍，显式五项关系补偿与完整体积成本，以及可复算的方向性非零证书。不存在把有限分母检验当作一般证明的结论。

```bash
python -m pip install sympy mpmath
python volume_general.py --rank-tests --max-N 160 --output rank_certificates.json
python volume_general.py --kernel-tests --output kernel_certificates.json
python volume_general.py --numeric-tests --output numerical_diagnostics.json
python verify_evidence.py
python five_term_closure.py
```

单个方向的精确充分判据：

```bash
python volume_general.py --N 35 --q 35,0,0,0,0,0,0,0,0,0,0,-1
```

下标按 `0<a<N/2` 且 `gcd(a,N)=1` 递增排列。输出 `inconclusive` 只表示这个符号证书没有通过，不表示发现关系或证明关系存在。代数符号使用有理根隔离和区间计算；数值诊断单独存放。

远端仓库保持不变。本包可作为独立候选路线保存，不替换原 MAIN 或 BLOCKER。
