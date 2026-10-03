# 原初值符号与Newton外插非零性

先读 `ACTUAL_SEED_SIGN_AND_NEWTON_NONVANISHING_ZH.md`，再读 `audit/INDEPENDENT_ANALYTIC_NEWTON_AUDIT_ZH.md`。

同一个实际初值序列现已证明：

1. 每阶非零，符号精确由固定有理参数b=3c−delta+1决定，包含b<0的合法类
2. 原实际生成函数在1/432确有非零平方根主奇性；这使用实际初值的下界，而非猜测递推连接系数
3. 二项变换后的向前差分最终同号，准确指数率为431
4. 原斜线上的Newton外插值P_L(m−c)在所有充分大阶非零，并有明确的指数增长率gamma_t

因此同批[共同整数耦合](../diagonal-prime-coupling-20261003/README.md)中的最终非零输入已补齐。指定素数带内的因子部分仍无足够小的上界；原猜想及原稀疏获胜子列问题仍未解决。此处的指数增长率也必须计入该构造的真实高度费用。

复算：

    python check_seed_sign_and_operator.py
    python audit/independent_top_two_coefficients.py

需要Python3与SymPy1.14.0。首个脚本执行10,240项有限符号／有理恒等检查，以及7项保留符号参数的算子恒等式；有限检查不承担全阶证明。独立脚本从原输入的最高两项重新生成算子主系数及指标，不导入作者实现。

输入及固定来源见 `INPUT_PROVENANCE.json`；所有科学文件哈希见 `PUBLICATION_MANIFEST.json`。本文没有给一个可直接用于有限m的数值非零阈值。
