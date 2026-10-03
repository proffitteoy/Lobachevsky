# 实际素数带算术与原完整分母预算

2026-10-03。两个直接针对原 Rodrigues 对象的算术结果，均保留固定 M、固定 q、原完整有限和、全部素理想分支及正规化因子。

## 主要结果

1. `FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md`：对每个固定偶M≥10和非零原整数q，原完整 b_m(q) 的真实分母具有首活跃素数带下界。原MAIN预算在除去至多O_(M,q)(X^(3/4))个m≤X后指数增长；仍不排除无限稀疏获胜子列
2. `ACTUAL_THIRD_PRIME_BAND_THEOREM_ZH.md`：对固定偶M≥14，真实第三区间 T_m/4<p≤T_m/3 的全部分支分母差额累计为O_(M,q)(X^(11/6))，一个或两个活跃权重时分别改善为7/4、9/5
3. `audit/` 中的三份独立审查分别核对完整第三带、三重confluent首系数和原MAIN首活跃带结论

这没有解决原Milnor猜想，也没有取得完整内容比的有利符号。零密度异常集合仍可能无限；原BLOCKER的子列量词必须保留。

## 复算

Python 3.12、SymPy 1.14：

```
python check_first_active_band.py
python check_third_band.py
python audit/independent_full_checks.py
python audit/verify_triple_confluent.py --max-gap 6
python audit/independent_M18_normalizer_example.py
```

作者脚本分别通过232179与39149条精确断言；完整第三带独立脚本通过148257条断言；三重confluent独立脚本通过60项有限乘积恒等式及15项Schur恒等式。另有原M18完整分子的独立精确复核。有限检查仅核验实现和具体实例，渐近结论由正文证明。

`input/telescoper_e0.json`与`input/telescoper_e1.json`是已发表且逐字节保留的精确多项式证书。其他已发表输入的路径、版本、指纹见`SOURCE_PROVENANCE.json`；本包文件指纹见`MANIFEST.sha256`。
