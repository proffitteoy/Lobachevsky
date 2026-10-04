# 正密度带低角的真实原始配对：系数 9/16、1/4、0

2026-10-04。与 arithmetic 的带内 corner 分解配合使用。本文只证明消元前的精确层恒等式，不把它偷换成最终 Schur 配对。

令 p=12m+1、k=m+r、m≥2r+1，L=12k，负 offset A=7，Q=1−zt+t²。令 W_r 为 stripe 中每个变量次数≤12r−1 的低角空间，g(t)=t^p−1/4，t=xy。因此 g W_r⊂V_k。下面包含 Q 的内部 moment 与不含 Q 的 boundary cross 同时成立。

## 1. 低角 self-pairing 原本就是整的

对 f,h∈W_r 的单项式，D(f,h) 的每个基本分母 a,b 满足

1≤a,b≤24r+7<p。

因此 D(f,h)、D(tf,h)、D(t^p f,h)、D(t^(2p)f,h) 等相关平移 moment 在 p 处都整，且 p 平移不改 reduction。直接展开两个 g 得

D(gf,gh)=D(t^p f,t^p h)−(1/4)D(t^p f,h)
         −(1/4)D(f,t^p h)+(1/16)D(f,h)，

所以

D(gf,gh)≡(9/16)D(f,h) modp。                    (1)

同样 D(gf,h)≡(3/4)D(f,h) modp。Q 的三个系数和 offset 原样保留，不生成额外 period；这是内部 moment 恒等式。

## 2. 与整个原空间及边界的 cross

若 f∈W_r，u∈V_k，则每个未平移基本分母

a,b≤12m+24r+8=p+24r+7<2p。

故只有以下三个可能：没有 p 因子、恰有一个 p 因子、两个分母都等于 p。

对基本 moment μ(a,b)=1/(ab)，施加一个 g 是

μ(a+p,b+p)−(1/4)μ(a,b)。

- 无 pole：它整，reduction 为 (3/4)μ(a,b)
- 恰一个 pole，例如 a=p、p∤b：其一阶 residue 为 (1/2−1/4)b⁻¹=(1/4)b⁻¹
- 双 pole a=b=p：表达式严格等于 1/(2p)²−1/(4p²)=0，甚至不是只在 modp 下消失

将原 D 的精确一阶 pole 层记为 D^[1]，即只收集恰一个积分分母含 p 的项，并已乘 p、去掉单位分母。则

pD(gf,u) modp=(1/4)D^[1](f,u)。                 (2)

p²D(gf,u) modp=0。                              (3)

E 的同一证明不含 Q 求和，故

pE(gf,B) modp=(1/4)E^[1](f,B)。                 (4)

这里绝不能把 D^[1] 写成 pD(f,u) modp：后者在原 pair 有双 pole 时根本不整。公式 (2) 明确保留正确的一阶层。

## 3. 与 monic 两通道的直接接合

p≡1 mod12，且 Q 的两个根是12次根单位，所以 t^p−t 本来就被 monic Q 整除。因此在实际二次商 O_𝔭[t]/Q 中有特征0的精确恒等式

g=t^p−1/4=t−1/4。

在基 (1,t) 上，它的乘法矩阵是

G=[−1/4,−1;1,z−1/4]，detG=Q(1/4)=(17−4z)/16。

因此除241上方的异常素理想外，corner 因子 g 在 monic 两通道上是局部单位。低角没有因此自动变成不可观测子模块；其 remainder 与共同 B 必须通过这个明确可逆矩阵继续传递。这个结论只用于内部商，不把一次 t 项当作原 Lobachevsky period 的标量倍。

## 4. 必须继续支付的项

若首先消掉 leading unit 块 U，其 residue 为 A₀，置 F=D^[1](W_r,U)，则低角在下一个有效整层中的贡献至少要包含

(9/16)D|_(W_r) −(1/16)F A₀⁻¹Fᵀ，              (5)

并同时保留与其他 radical 臂的交互及 boundary cross (4)。若 W_r 尚与其他第一 radical 在 p¹ 层配对，不能直接将 (5) 当最终 H；还须做那一层共同消元。

(1)–(4) 已证。式 (5) 是由精确 Schur 展开给出的待计算配对，不宣称其第二项消失。它为实际 (k,p)→r 递归提供原始 moment 数据，而不靠 rank/counts 推 valuation。

## 5. 完全整数化，并且是同一个辅助数的全素数基变换

改用整数乘子

G_p=4t^p−1=4g。

于是 (1)–(4) 等价于

D(G_pf,G_ph)≡9D(f,h) modp，
pD(G_pf,u) modp=D^[1](f,u)，
pE(G_pf,B) modp=E^[1](f,B)，

双 pole 仍精确消失。系数只有4与−1，没有依赖 p 的 coefficient height。

更重要的是，这不是替换为另一个 Gram 辅助数。低角单项式 f 与其 high partner t^pf 都属于原 V_k，且两批单项式不交：低角双次数≤12r−1<p，high partner 的两个次数都至少 p。对每对 (f,t^pf)，保留 t^pf，只将 f 改为 4t^pf−f。对应整数基变换为

U_pair=[−1,0;4,1]，det U_pair=−1，U_pair²=I。

不同 pair 的支持不交，所以这些变化组成整个原 V_k 的一个 Z-unimodular involution，最大 entry 为4。对每个 source 同时作 D_i↦UᵀD_iU、E_i↦UᵀE_i，全部 detD_i 与完整 bordered numerator 均精确不变，原 b_q 完全相同。这一步对全部素数有效，包括2；没有隐藏的4^dimension投影 index。

它没有自动把剩余 radical 的 p-cross 消掉，但把已经证明的 Frobenius corner 作为一个明确、全素数饱和、低高度的原 lattice 子块暴露出来。

## 6. monic 商与 polynomial quotient 也有独立于 p 的系数界

在特征0二次商中精确有

G_p=4t−1， multiplication matrix=[−1,−4;4,4z−1]，det=17−4z。

因此这个二通道变换在所有不除固定 Norm(17−4z)=241 的素理想上为单位，不引入 p 随动的新理想因子。

甚至被 Q 除掉的商也不是高系数对象。写

U₁₂(t)=(t¹²−1)/Q(t)∈O_K[t]，

则 p=12m+1 给出特征0精确式

[G_p−(4t−1)]/Q
 =4t U₁₂(t) ·Σ_(j=0)^(m−1)t^(12j)。            (6)

每个 block 的支持在 [12j+1,12j+11]，互不重叠。对 z²=3，具体

U₁₂=t¹⁰+zt⁹+2t⁸+zt⁷+t⁶−t⁴−zt³−2t²−zt−1。

两实嵌入的最大系数均为2，因此 (6) 的最大系数不超过8，独立于 p。域、原 Q 和原 boundary 都没有改变。

这一结论只支付此显式整数基变换和 monic 转移本身。要得到最终分母率，仍须对 §4 的真实共同 Schur 修正及其它臂作完整计算；不把 bounded polynomial coefficients 当作未知整关系核的总 height 上界。
