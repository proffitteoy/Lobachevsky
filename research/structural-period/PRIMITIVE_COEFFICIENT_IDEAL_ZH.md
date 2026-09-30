# 本原 P_n 系数分母理想：所有好素数的精确阶

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。独立短补充，已通过独立审读，见 [PRIMITIVE_COEFFICIENT_IDEAL_REVIEW_ZH.md](PRIMITIVE_COEFFICIENT_IDEAL_REVIEW_ZH.md)。不修改已审完整 raw profile。

## 1. 精确结果

固定 n≥1、T=lcm(M,2)，P_n 为同一个唯一 Hermite primitive。令 den(P_n) 是其全部有理系数的最小正公共分母。对每个 p∤2T，

**v_p(den(P_n))=floor(log_p(2n))。** (CoeffExact)

这是 P_n 本身的系数 ideal；不把它当作完整 A_n(q) 的最小分母，也不与径向面积分母机械相乘。

## 2. 一个端点 jet 给下界

由于 Q_n=1+𝒟(P_n) 被 (X²−4)^n 整除，P_n(2+w) 的前 n 个 Taylor 系数 c_j 满足

2c_0=−1，(4j+2)c_j+j c_{j−1}=0，1≤j<n。

所以

c_j=(−1)^{j+1}(j!)²/[2(2j+1)!]
   =(−1)^{j+1}/[2(2j+1) binom(2j,j)]。

给好素数 p，置 e=floor(log_p(2n))。若 e≥1，取 j=(p^e−1)/2<n。j 的前 e 个 base-p digits 全为 (p−1)/2，将 j+j 相加没有进位。因此 Kummer 定理给 v_p binom(2j,j)=0，而 2j+1=p^e，故 v_p(c_j)=−e。

X↦X+2 的 Taylor 变换及其逆 X↦X−2 都是整系数三角变换，故标准系数与端点 Taylor 系数生成相同的 Z_(p) 分式理想。这证明 v_p(den(P_n))≥e。

## 3. 已审上界闭合

已审 TRUNCATED_LOG_DENOMINATOR 给 2T L_{2n}P_n∈Z[X]。对 p∤2T，上界正是 e；结合第2节得 (CoeffExact)。e=0 时同一整性上界已给无 p 分母。

本证明覆盖 p≤sqrt(n) 的所有 prime powers，不需要 p²>2n。有限坏素数 p|2T 仍按已审上界另列。

## 4. 对完整辅助数的准确用途

P_n 系数的 L_{2n} 层不是纯证明松弛：在所有好素数处都真实出现。但完整 A 的非径向项是一次弦积分，须与径向项及方向系数一起合成。已审 LARGE_PRIME_PROFILE 的 (TopPrimitive)/(Boundary2) 正是这种合成；可能的自动 Cartier 消去或方向消去不由 (CoeffExact) 决定。故本补充没有增加 raw 分母预算，也没有证明任何剩余单层密度。
