# 有限域圈偶 convolution 群独立审读

2026-10-01。审读对象：PRIMITIVE_CIRCLE_FINITE_FIELD_KATZ_ZH.md，终稿 SHA256 为 ad3193e789df57aa98293ce4bba90e43d0a6d08cc593260db7df7768dce47917。初审源为 042e97683991ec63416534bc99fb6afbf6c5db503abdd5d6592ee2aab559a47f；终稿只修改审定标识及链接，数学内容未变，已读回核准。结论仅为本文所列有限域定理；不包括 characteristic-zero 比较、实际周期求值或有限处分母改善。

## 1. 一手定理核验

直接核对 Katz 作者版《Convolution and Equidistribution》[mellin329.pdf](https://web.math.princeton.edu/~nmk/mellin329.pdf)，印刷第81–82页 Theorem17.1 的前置条件、定理和证明，并核对第85–86页 Theorem17.6 中通过 Kummer twist 和 inversion 运用同一定理的方式。

所需条件为几何不可约、weight-zero 的非 Kummer 局部系统，middle extension 无非平凡乘法平移稳定，且两端的 unipotent 部分分别为单个 Jordan 块及零。结论为卷积 Tannakian 群 GL，不能理解成源多项式覆盖的通常 monodromy 群。

## 2. 对象核查

- f̂ 的根简单且位于 (0,4)。Ŵ 的非零临界点简单：其对数导数在每个根间隙严格递减，次数计数排除额外复临界点。允许非中央临界值彼此相等
- 中央值与其它非零临界值分离保证该纤维无 ramification，唯一经过 u=0 的逆分支给纯单坐标 sign flip。覆盖的传递性使这些翻转生成全部坐标翻转，因此推前局部系统不可约
- 分歧有限，排去源与临界点碰撞及固定 ramification 相关素数后，以上局部描述在有限域中保持。可扩大基础有限域定义节点与所需角色，不要求这些数据在素域中分裂
- 非零 singular support 在特征零是有限正实集合，没有非平凡乘法稳定元。逐个排列写代数等式，排除一个非零差值的范数素因子，给有限个坏素数；这是全良好素数论证，不是有限扫描
- 源二阶 Kummer 系统有有限群算术结构，故纯性、有限推前和 middle extension 的规范符合定理要求。half Tate twist 只选标准 weight 规范

## 3. 两端与维数

在零点，每个 f̂ 根的二重覆盖给一次 +1 和 −1，u=4 的单支给 −1，故重数分别 r、r+1。在无穷远，源系统局部单值为1，度 d 的全 ramification 给全部 d 次单位根，各一次。取非平凡 order-d 的 Kummer twist 后，旧零点无 unipotent 部分、旧无穷远恰一个 Unip(1)，交换两端后可用 Theorem17.1。

非零有限处的总 drop 为 r+1：r 个临界点各贡献一个，中央点贡献一个；相同临界值中的不交换位贡献相加。两端 tame，不添 Swan 项。因此卷积维数为 r+1。Kummer twist 与 inversion 是卷积 tensor 自同构，故可将所得 GL(r+1) 结论回传原对象。

## 4. 审读结论与禁止的升级

正文有限域命题通过：对于每个满足中央单峰条件的固定 M，除有限个坏素数并作所述有限域扩张后，原圈偶对象的几何和算术 convolution 群均为 GL(r+1)。已审全部 2 幂导子族满足该条件。

本结果没有证明以下任何一项：有限域卷积群与原 C(n) difference-PV 群相同；circle-dual 与 ordinary chord 的联合群为直积；指定 Cramer/弦周期的 tensor 求值忠实；实际 Ext 类在指定 quotient 中非零；mod-p 系数或真实分母层不消失。每项都需要独立同对象证明。
