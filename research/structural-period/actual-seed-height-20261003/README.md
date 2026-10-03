# 原尾和初值与稀疏异常

先读 `ACTUAL_INITIAL_SEED_AND_SPARSE_OBSTRUCTION_ZH.md`。

本包包含两个经独立审查的一般论证：

1. 原完整尾和除以实际边界项后，精确归约为有限多组固定有理函数值；导数恢复第二p-adic层
2. 只利用原三状态输运和非零源、但不使用实际有限和初值的论证，允许无限稀疏的整带异常，因而不能单独排除原稀疏获胜子列

第二项的替代递推解不是原尾和；第一项恢复的真实初值正是两者的区别。原初值对应的斜线整除估计仍未解决。

复算：

    python check_exact_diagonal_seed.py
    python check_prescribed_source_zero.py

第一条仅用标准库，以Fraction及有理数对偶运算检查1598组原完整和、模p及模p²恒等式。第二条用SymPy读取已发表的原递推多项式，保留同一实际源，验证不同初值的13条精确递推断言。没有进行无限阶数值外推。

原科学输入位于 `inputs/`，来源哈希见其PROVENANCE.json。需要Python3，第二条另需SymPy1.14.0。无网络或外部账号需求。

更强的全阶高度定理见 `BALANCED_SEED_EXPONENTIAL_HEIGHT_ZH.md`：固定初值序列及导数具有指数共同分母和指数实大小，因此对数高度为O_M(ℓ+1)。它由 `INDEPENDENT_EXPONENTIAL_HEIGHT_AUDIT_ZH.md` 独立审查，仍不提供沿斜线整除的点态上界。

`INDEPENDENT_INITIAL_SEED_AND_SCOPE_AUDIT_ZH.md` 审查主稿的精确公式与量词；`python independent_seed_review.py` 用反向求和及p步有限差分独立复算，10,242条精确检查通过。

`python check_balanced_height_gate.py` 以反向阶乘比和直接乘积法则检查固定素数以外的共同分母；1,120组固定序列参数、2,400条精确断言通过。该有限检查不替代全阶高度证明。
