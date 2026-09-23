# N=12 阻塞 C：3 幂射线非零性成果包

主报告：`N12_C_NONVANISHING_3POWER_RAYS.md`。

结论：保持原 Hermite–Padé 逼近公式，在所有 n=3^m 上严格证明两个逼近数之比不属于 Q；其 sqrt(3) 系数乘以 9 后恒为 2 mod 3。进一步覆盖任意固定正有理阶数比例的两条 3 幂射线，充分大的阶数门槛在主报告中给出。

这提供最终范数反证所需的无限非零性。原族对每个正整数 n 的强版本仍未证明；范数衰减和 N=12 无理性仍未证明。

复核：

```bash
python verify_c_nonvanishing.py
```

只用 Python 标准库。默认精确检查 53 个阶数、10000 个赋值界实例及 108 个已有 Hermite–Padé 消失系数。结果写入 `results.json`。可修改 `--max-order`、`--powers`、`--extra` 和 `--output`；增加有限检查不扩大已证定理的范围。

`INTEGRATION_C.md` 提供可交给阻塞 A/B 研究的接口和状态措辞。本包没有写入 GitHub。
