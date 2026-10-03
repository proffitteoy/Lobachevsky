# 原 Rodrigues 同一系数对的归一化不变量

先读 `SAME_RODRIGUES_PAIR_NORMALIZATION_INVARIANT_ZH.md`。

主要结论是一般精确代数定理：对原系数对 `(A_m,B_m)`，准确保留共同系数理想后，任意标量或共同理想归一化所得的整数范数预算完全不变。实际整系数标量实现只会增加预算。它不能排除原路线的无限稀疏获胜子列。

适用边界同样重要：只归一化分子时可以降低一个形式预算。所附 M=14 原 Rodrigues 完整和精确实例验证了这一点，因此本文没有宣称所有改变辅助数的方案都被排除。

复算：

    python audit/scalar_normalization_regression.py
    python audit/original_object_numerator_check.py

第一条仅用 Python 标准库。第二条使用 SymPy 1.14.0，以原双重有限和、resultant 和 HNF 独立核验实际例子。局部回归和实际例子用于检查一般证明及其边界，不提供渐近证据。

`inputs/` 保留原定义、已审实际例子和密度推论依赖。输入和科学文件哈希见来源记录及总清单。无需网络或外部账号。
