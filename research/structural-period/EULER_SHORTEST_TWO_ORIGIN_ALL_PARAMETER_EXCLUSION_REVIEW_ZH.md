# BABAB 奇 canonical level 全参数排除：独立审读

2026-10-01。审读 EULER_SHORTEST_TWO_ORIGIN_ALL_PARAMETER_EXCLUSION_ZH.md。
最终源 SHA256：23444ecb0525e9e61641d3373fc306116d943a59d66ef3d76a06da8d0b73fc05。
初审源为 a68c6e291fc005f8cf89546e87029124d4eb3de08f1e80220ce17c720f751692；最终版本仅在定理开头明确 c∈Q 及奇性，已完整重读并复核最终哈希。

**审读结论：在最终源明确的非零有理奇 canonical 系数范围内，全部通过。** 以下逐项从原完整矩阵及已审忠实 forcing 基复核。本认证不支持把定理扩张至任意复系数 c。没有修改被审源，

## 1. 压缩递推来自完整双 Euler 矩阵

直接使用 CORE/REPORT 中原完整 B₀、B₁、D₀、D₁，并令 z=e(β)、s=2−z−z^−1。对于 κ=(X−z^−1)c+(z^−1S−I)d：

D₀ 保持 c、d，第一对变成 (Xa+(S−I)b,b+κ)，故 A 递推准确。

D₁ 保持 a、b，后两块为

c'=(X−zI)a+(S−I)b+zc，
d'=(1−z)b+(zX−I)c+Sd。

将这两式代回 κ，a 系数为

(X−z^−1I)(X−zI)=(X−I)²+sX，

b 系数为

(X−z^−1I)(S−I)+(z^−1S−I)(1−z)
=(X−I)(S−I)−sI，

旧 c、d 项恰合并为 Sκ。不存在交换 X、S 的非法操作，也未假设原完整坐标独立。

从 e=(v,0,0)、Xv=v 开始，依次右端先作用 B,A,B,A,B：

第一次 B 后 κ=sv；
第一次 A 后 (a,b,κ)=(v,sv,sv)；
第二次 B 后 κ=sCv+s(1−s)v；
第二次 A 后 a=sSv+(1−s)v，b=sCv+s(2−s)v。

再代 B 递推，SC 项与 X²S 项分别抵消，得到

κ=s[C²+(1−s)C+(s²−3s+1)I]v。

所以 (1.1) 三条均完全正确。

## 2. 必要条件及 faithful sector 的权限

已审 OC1 直接给 P(S−I)b=0。OC2 的 forcing 部分给 (S−I)κ=0；这里只使用必要性，未把两条 forcing 行误当成完整充分条件。

已审 primitive 基最终源 ec44ddb7f16a8f82dab6ab63f161cb54de3527c7cfe4b0afd1c01f0851553066，及其独立 review，已证明实际 forcing 的 primitive 半组独立。原非零有理奇 c 投影为 −2U((I−2R)^−1c)，故在 (1,0) sector 得到非零有理奇 pure-axis v。X、S 保持此 sector，所以完整 group-ring 递推及两条必要行均能合法投影，不需要该投影仍在原 cyclic W 内。

primitive odd 半组中 X、S 是带符号置换，标准正定内积使它们酉。X^M=I，故 P=M^−1ΣX^j 是真正的正交投影。

## 3. M≠3 的 support 障碍

按列指标，C=XS 的矩阵为 [[−3,−2],[2,1]]，因此 C、C²、SC、SC²、S 作用于 (a,0) 分别给

(−3a,2a)、(5a,−4a)、(−3a,−4a)、(5a,6a)、(a,2a)。

a 与 2M 互素，M≥3 奇。第二坐标 2a、−4a 不会为 0 mod2M；6a 为 0 当且仅当 M=3。模 ±奇性不会消除此非零第二坐标。因此在 M≠3 时，(S−I)κ 的 axis 分量仅来自原 v，准确为 −s(s²−3s+1)v。无任何不同 support 的潜在函数关系，因为使用的是已审的实际独立基。

v≠0、s>0 迫 s=(3±√5)/2。OC1 除以 s 后为 u−s w=0，其中

u=P(S−I)(C+2I)v，w=P(S−I)v。

u、w 的全部 primitive 坐标在 Q，所以 1、s 的 Q-线性独立性逐坐标迫 u=w=0。这个推理允许 β 任意实数；不要求事先 β 有理，也不对任何 η 作共轭。它确实需要 c 在 Q 上，不能在此把任意 C 系数默认当有理。

w=0 与 Pv=v 给 PSv=v。正交投影的范数等号及 S 酉给 Sv=v，故 Cv=v。另一方面写 C=−I+D，D=[[-2,−2],[2,2]]、D²=0，则奇 M 下 C^M=−I+MD≡−I mod2M。在 odd 符号空间中这恰是算子 −I。于是 v=−v，矛盾。

## 4. M=3 不靠数值搜索

level6、sector(1,0) 的 axis 奇空间只有一维，任意非零轴向量是 e_(1,0)−e_(5,0) 的非零倍数。直接 mod6：

Cv=e_(3,2)−e_(3,4)，故 SCv=Cv；
C²v=e_(5,2)−e_(1,4)=−2e_(1,4)，且 SC²v=−v；
Sv=e_(1,2)−e_(5,4)=2e_(1,2)。

因此 axis 行是 −s(s²−3s+2)v，只剩 s=1、2。两值均满足 s²−3s+1=−1，且 (S−I)Cv=0，所以余下整向量为

(S−I)κ/s=−C²v−Sv=2e_(1,4)−2e_(1,2)。

(1,4) 与 (1,2) 不是同一 ±轨道，均为 primitive，故由 faithful 基独立性确为非零。该分支不需要 OC1，单独 OC2 的 forcing 必要性已矛盾。

## 5. η、算术及结论范围

本排除的两个必要 forcing 条件来自 odd-center/OC 必要性；该必要性推导不使用 η_c=0。归一化轴投影也只处理 E'' 与原 canonical 普通/2-old 组合，未使用 η 关系。因此“无需额外使用 η_c=0”有依据。这里并未宣称原 full target 周期或完整 OC2–OC4 中 η 可以删除。

本证明排除的是每个奇 M≥3、每个非零有理奇 canonical c、每个 0<β<1 下的单一词形 BABAB。它不分类一般 B^mA^rB^nA^tB^q，不把必要条件提升为充分条件，也不证明新填点、新固定词或容量结论。原 Taylor 对象及算术分母规范完全不变。
