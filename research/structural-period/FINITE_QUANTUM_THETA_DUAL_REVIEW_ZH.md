# 有限 theta 配对逐项双系统的独立审稿

相关：[有限配对正文](FINITE_QUANTUM_THETA_PAIRING_ZH.md)、[divisor与插值审定](FINITE_QUANTUM_THETA_INTERPOLATION_ZH.md)、[收敛与系数格审定](FINITE_QUANTUM_THETA_ARITHMETIC_REVIEW_ZH.md)、[逐项双系统](FINITE_QUANTUM_THETA_DUAL_SYSTEM_ZH.md)及[审定](FINITE_QUANTUM_THETA_DUAL_REVIEW_ZH.md)。

2026-09-30。裁决：FINITE_QUANTUM_THETA_DUAL_SYSTEM_ZH.md §§1–4通过。两种连续参数移位、约化对偶核比值及加权环域消源均正确；每个显示乘积确为完整约化双系统的亚纯解。未发现实质错误。本审稿没有证明这些解构成 fundamental basis，也不重复另两份独立审稿已核验的全部算术系数格。

冻结输入 SHA256：

- FINITE_QUANTUM_THETA_DUAL_SYSTEM_ZH.md：de044ff57646f41a11bab513bd971f33d739bdd8378e4cefa68323a9802ae678
- FINITE_QUANTUM_THETA_PAIRING_ZH.md：初审源 e6761923ade37b6e22f29de91afb929b76164d45acf0e4ec684b7d611c6b17bf；终版 ad6acf3563d7c789eff0fd8b9d61953b193c85801653f964f1de0801c4738245。终版仅更新审查状态及审稿引用，已读回确认，数学公式和边界不变。

同时对齐 QUANTUM_REDUCED_ORE_SYSTEM_ZH.md 的约化算子及既审 Jackson 轮廓。以下直接计算，不从总和等于原积分倒推单项。

## 1 节点与参数分支

固定 log T=−2πi/τ，τ=iη。节点 α_i=−i/[2D(D+1)]、v_i=T^(−α_i)、c_i=exp(2πiα_i) 均随 μ 固定。H_i^μ 的节点归一化含 T^(−μα_i)，不可丢弃此 character；μ→μ+1 时它乘 v_i，μ→μ+τ 时它乘 c_i。

Abel 禁集为 μ−(A+k²)/2−1/4∈Z−τZ，因 2πi/log T=−τ。故两个参数移位及其整数迭代都保持非共振域。这里不必为了应用多项式算子临时排除另一组移位后的奇点。

对固定 μ 非共振，vH_i^μ 的 T 乘子为 Tκv^(−D)，与 H_i^(μ+1) 一致；所有 D 个节点值也一致。插值唯一性严格给出

 H_i^(μ+1)(v)=vH_i^μ(v)。

μ→μ+τ 则 κ 数值不变，明确的 theta 插值公式不变，节点归一化乘 c_i，故

 H_i^(μ+τ)(v)=c_i H_i^μ(v)。

这些是固定 lift 上的恒等式。不得把 Z^α_i 重新解释成每次取主值的多值幂，也不得把 μ+1 时的插值函数误作 μ 无关。

## 2 对偶核比值的独立计算

置 Q=T^(−1)、H=T^(−1/2)，并暂记 K_i=H_i/D_T。从主稿两个 automorphy 直接反向移位得到

 H_i(Qv)/H_i(v)=κ^(−1)Q^D v^D，
 D_T(Qv)/D_T(v)=T^(k²/2)Q^(n²−1)v^(n²−1)。

因 D−(n²−1)=A、κ=T^[μ−(A+k²)/2]，两式相除严格给出

 K_i(Qv)/K_i(v)=T^(−μ−A/2)v^A=Q^μ H^A v^A。

另一方面，有限 Pochhammer 移位给

 φ_T(Qv)/φ_T(v)
 =∏_{j=0}^{n−1}(1+H Q^(r+j)v^n)/(1+Hv)^n。

因此 S_i=W H_i=φ_T K_i 满足

 (1+Hv)^k S_i(Qv)=Q^μ C_−(v)S_i(v)，
 C_−(v)=H^A v^A∏_{j=0}^{n−1}(1+H Q^(r+j)v^n)/(1+Hv)。

其分母确可约：j=k/2−r 位于 0,…,n−1，因 n 奇，对应因子为 1+(Hv)^n。所得正是既审约化系统的多项式，没有额外 T 常数或 μ 相位。

## 3 常数项换圆及唯一极点的消去

CT_R f 定义为 (2πi)^(−1)∮_|v|=R f(v)dv/v，R=T^(r/k)=T^(−ρ)。由第一节，G_i(μ+j)=CT_R v^j S_i^μ(v)。全部有限整数移位在同一圆合法。

令 J(v)=(1+H^(−1)v)^k S_i^μ(v)。由第二节及变量 w=Qv，约化对偶算子给出的差恰为

 P_−^red G_i=CT_R J−CT_(QR) J。

这里 (1+Hv)^k=(1+H^(−1)w)^k，换元 dv/v=dw/w，没有 Q 的 Jacobian 因子。

物理半径满足 0<r/k<1/2，所以 R<1 且 QR=T^(r/k−1) 位于 T^(−1/2) 与 T^(−1) 之间。W 的外侧可能极点为 v=−T^(−j−1/2)，j≥0；此闭环域仅含 j=0，阶至多 k。J 的权重 (1+T^(1/2)v)^k 在该点为 k 阶零，完全消除，而非只令简单残数为零。

W 的内侧极点满足 v^n=−T^(r+1/2+j)，其最大半径 T^[(r+1/2)/n] 严格小于 R，因为

 (r+1/2)/n−r/k=(k/2−r)/(nk)>0。

H_i 对 v 在 C* 全纯；μ 的 Abel 极点与 v 环域内极点是不同问题。W 其它乘子不生新极点。故 J 在闭环域及其邻域全纯，Cauchy 定理给两个零模相等，严格证明 P_−^red G_i=0。

这与固定 anchor 的非零对偶缺陷相容：当前 G_i 已经完成有权 theta 常数项配对，不能与早先只取 S_μ(s_i) 的固定采样混淆。

## 4 逐个乘积的正向方程

令 Y_i(μ)=B_i(q,L)G_i(μ)，L=exp(2πiμ)。由 G_i(μ+τ)=c_iG_i(μ)，正向移位 E^j 对 Y_i 的作用为

 E^jY_i=G_i(μ)c_i^j B_i(q,q^jL)。

写 B_i=φ_q(c_i)Σ_m g_m L^m，系数相邻比正是

 a(c_iq^m)g_m=b(c_iq^(m−1))g_(m−1)，
 a(x)=(1+h^(−1)x)^k，b(x)=C_+(x)。

故 a(E)Y_i 与 Lb(E)Y_i 的每个 L^m 系数相等。双边 Gaussian 正常收敛允许有限移位及重索引，整数指标无初项源。φ_q(c_i) 与 μ 无关，不影响该等式。因此 P_+^redY_i=0。

μ→μ+1 不改变 L，B_i 为 L∈C* 上单值双边 Laurent 和，所以对偶算子中 B_i 可提出，得到 P_−^redY_i=B_iP_−^redG_i=0。约化系统成立亦推出原未约化系统成立。

## 5 结论及尚未证明的事项

上述证明首先在 τ=iη、η>0 的 Abel 非共振域成立，并作为 μ 的亚纯恒等式理解。主稿只为整个有限和在共振处作可去延拓；本稿未擅自赋予各单项共振有限值，这一范围正确。

D 个显示项共同满足双系统，不自动证明其线性独立、非零性或构成任一指定常数域上的 fundamental basis。也不能用 D 维 theta 插值空间的独立性代替配对后的解独立性；常数项配对可能产生关系。当前报告明确不作这些推论。

本次逐项系统核验不改变原有限配对格的算术范围，尤其不推出根单位处逐块可求值、联合径向抵消受控、固定次数下降或主猜想。

原始源稿指纹用于确认审定版本；路径与行文整理后副本指纹见本目录MANIFEST.sha256。
