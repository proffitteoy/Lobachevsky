# 大于截断的归一化约消：行列式例外预算

2026-10-03。独立审查补充，不改动原冻结报告。本条不要求 G_m 在所有相关素数处可逆。

## 命题

沿用原完整 Rodrigues 对象，m≥1、r=[K:Q]，q∈Z^r 本原且 B_m(q)≠0。设

    L_T=lcm(1,…,T),   H_m=L_T²G_m∈Mat_r(Z),
    δ_m=det H_m∈Z,
    A_out=∏_(p>T) p^(v_p A_m),
    C_out=∏_(p>T) p^(v_p C_m(q)).

则有精确整数整除关系

    C_out | A_out^(r−1) gcd(A_out,δ_m).

这里 gcd 取非负值，允许 δ_m=0，此时右端为 A_out^r，仅恢复平凡界。A_out=1时式子也成立。

## 证明

固定 p>T 且 p|A_m，令 a=v_p(A_m)、d=v_p(δ_m)，δ_m=0时记 d=∞。p 不分歧且 L_T 为 p 单位。取 y=H_m q，即 L_T²B_m(q) 的整基坐标；令

    c=min_i v_p(y_i).

由于 q 本原，至少一个 q_i 为 p 单位。伴随矩阵恒等式

    adj(H_m)y=δ_m q

左端坐标都被 p^c 整除，故 c≤d。

又因 O_K 在 p 处不分歧且 L_T 为单位，

    c=min_(P|p) v_P(B_m(q)).

选择一个达到 c 的分支 P，其剩余次数 f≥1。所有其他分支对 C 的贡献至多其剩余次数乘 a，因此

    v_p C_m(q) ≤ (r−f)a+f min(a,c)
                = ra−f(a−min(a,c))
                ≤ (r−1)a+min(a,c)
                ≤ (r−1)a+min(a,d).

最后一式恰为 A_out^(r−1)gcd(A_out,δ_m) 在 p 处的指数。对全部 p>T 相乘，得证。

## 对已审实例的核对与范围

M=14、m=1 时 A_out=43。独立复算得到 det G_1≡10 mod43，而 L_T²为43单位，所以43∤δ_1。该命题给 C_out|43²，两个精确值43与43²均满足，第二例达到此统一界。此处使用的模43系数矩阵和精确 C 值已在 `normalizer-independent-results.json` 中独立重建。

这个命题把大素数处的非可逆例外显式计入 gcd(A_out,δ_m)，但未估计该 gcd 随 m 的增长，也不控制 p≤T 的约消。它不推出固定 q 的 log C_m=o(m)，更不构成原全局判据的获胜子列。

冻结参考报告 SHA-256：`83f23958dd2257e8ef62f43f4120a6b29f45164e068858b2af1b104bf5417e9c`。小证书 SHA-256：`9e558fdf3e3a1356e992eca67fc085a68ebaf8ed835c3b3207c113c09eb50941`。
