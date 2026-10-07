# 一般 N：regulator 实际攻坚记录

先读 `REPORT_ZH.md`。主猜想未证明；该报告包含一般谱公式、全 regulator 下界、统一锥限制、复体积冗余和群代数保零滤波限制。

复算保存的严格证书：

```bash
python verify_evidence.py
```

重新生成全部实验数据（浮点仅提出整数候选，最终符号由整数区间认证）：

```bash
python regulator_experiments.py --max-N 48
```

依赖：Python >=3.10、SymPy、NumPy、mpmath。实际版本见 `RUN.json`。没有使用 Python-FLINT，不依赖网络或 API。

`rigorous_clausen.py` 的精度为256位，显式级数尾界另计。`spectral_diagnostics.json` 属于高精度数值诊断，不能冒充严格区间证明；`regulator_direction_certificates.json` 和 `verify_evidence.py` 才是整数方向的严格区间检查。

所有一般数学结论依赖报告正文的证明。有限次数、分母范围和方向计数均不替代一般量词。未修改远端仓库。
