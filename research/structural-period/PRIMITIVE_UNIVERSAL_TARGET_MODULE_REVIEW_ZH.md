# 通用 determinant density 超几何模块独立审稿

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。审读 PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md，SHA256 `64cec031b2db26d509ccb0470bc766293a9ea28a34ce134c355198ab2be6eb91`。全文 §§1–6 通过，无数学修订需求。

## 1. 概率归一化和普适性

D_0=π√(VΔ)/R!，故 u_0=1。相位除以𝒫后，Dixon–Anderson闭式中 V、Δ 全消，归一化moments仅依赖R。[0,1]紧支撑概率measure由moments唯一确定，因此普适分布结论成立。

残数坐标中两个端点给16V T_0T_d；内节点平方乘积给V²Δ²∏T_j²，合成16V³Δ²。除以𝒫后确为4d^{2d}T_0T_d∏T_j²。加权AM–GM的内部最大点及最大值1均核准。

## 2. 约参数和正measure交叉核验

阶乘倍乘先给 numerator (1/2)_n^{R+2}(1)_n^R 和 denominator 的2d个参数。共同1/2、1各约一次，留下a列表长度2R、b列表长度2R。全部Gamma缩放常数互相消去，(2.2)对n=0归一为1。

b中恰R个在(1/2,1)、R个在(1,3/2)。所列Beta配对均具有正shape，且总shape差为(R+1)/2，故乘积density在1处的指数为(R−1)/2，与原峰几何一致。

## 3. Mellin与正端点边界

θ映到−(n+1)，z乘法映到S；故第一乘积映成A(n)，第二项映成B(n)S，得到原精确moment recurrence的整体负号版本。特别地第二组是θ+2−b，不是θ−b。

因为全部组合可用θ与z写出，n=0也没有非法负moments。紧支撑distribution的全部moments为0迫其为0，故得到完整distribution方程，不是漏掉端点的形式积分分部。R=1也适用这个直接论证。

## 4. 原文不可约条件

独立读取 Beukers–Heckman, Invent. Math.95 (1989)，定义(2.5)、Propositions3.2–3.3及Levelt实现：
https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf

其算子定义允许两侧各n个参数，不要求某个β预设为1。本式α=2−b、β=2−a，所以交叉差a−b从不为整数：a=1/2时严格在(−1,0)，a=1时在(−1/2,1/2)且非0。重复同侧参数不破坏定理。

因此复monodromy不可约，非零实际density的最小微分算子恰为order2R的所列算子。两Levelt特征多项式分别有所有2d次单位根去掉±1，以及±1的指定重数，因而互素；常数和根集合皆核准。

## 5. 实际分离接口范围

𝒫为正有理数，拉回到t变量保持原域和绝对不可约。目标右gcd只能为0阶或2R阶；一个认证共同坏算子若order小于2R，确不可能消去目标density。要从非最小坏算子含因子推出全部滤波失败仍不合法，原稿保留了这一限制。

本审稿不判断实际坏模块是否包含该目标因子，也不把函数monodromy不可约性变成Lobachevsky值的无理性。源稿明确保留过滤误差非零和有限处净量两个额外验收，范围准确。

## 最终状态版读回

已读回终源 SHA256 `d53aba9266bb42299edb51c0053b06f28184aac60f3c919c14ec9c97cfe91bf1`。只更新审定状态，数学与上述审定一致。正文及本审稿冻结。
