# exchange lift 完整Euler残差：独立审读

2026-10-01。审读 EULER_EXCHANGE_LIFT_COMPLETE_EULER_RESIDUAL_ZH.md。
SHA256：61d5bf98ac7e46236921e993f534e8e6b9df017cc413b9b9fe113021506030d9。

**结论：通过，无需数学修订。** 认证是候选word的完整可填残差公式，不是解出了共同kernel、neutral image或scalar固定环。未修改被审源，

## 1. literal congruence 与 winding

在torsion column convention中，A的矩阵为[[1,−2],[0,1]]，B为[[1,0],[2,1]]。直接相乘

A^rB^sA^r=
[[1−4rs,−4r+8r²s],[2s,1−4rs]]。

由2r≡2s≡1 modN，得到modN的[[0,−1],[1,0]]。r、s为even又使各A^r、B^s在mod4为I。交换矩阵将A²共轭为B²，所以D A²D^−1 B^−2在modN为I；mod4同样为I。N odd给CRT模4N恒等。

该候选B-winding为s−s−2=−2，确与N互素。W的word简化也正确：中间A^r A² A^−r=A²，得到正文六块式。去掉左端A^r只在origin转动局部支，有限ramification全纯性与其逆动作都保持，所以W和W'的可填测试等价。

有限congruence恒等只使原forcing monodromy返回；它不使Euler extension cocycle、低log行或scalar差自动消失。正文正确保留此区别。

## 2. actual forcing sign sector 的证明

共同level4N的CRT involutions可记为ε_N=(I mod4,−I modN)和ε₄=(−I mod4,I modN)。N阶odd方向在自然嵌入时对ε_N为odd。F(2τ)的两个lifts在mod4为0/2型，F(4τ)的四个lifts覆盖完整mod4 fiber；两种trace都保持mod4负号的even性，并保持N方向的odd性。

Kubert complete trace和首一distribution reduction与这些CRT involutions等变。因此指定seed及其整个Γ(2)循环模块确在odd-N/even-4 sector中，不是由nominal level推断。

Γ(2) mod4的生成像为abelian群，X、S在其中都平方为I。另一方面，modN有X^N=S^N=I、(SX)^N=−I，因为SX=−I+nilpotent、N odd。因此在CRT中

X^N=(X mod4,I modN)，
S^N=(S mod4,I modN)，
(SX)^N=(SX mod4,−I modN)。

前后两类算子都在整个finite Γ(2)像的中心。ε_N在本sector为−1，所以(SX)^N=−X^NS^N。指定seed由origin固定给X^Nv=v，由已审original infinity恒等式给(SX)^Nv=v；centrality将两式推广到其整个循环W。故W上X^N=I、S^N=−I，特别Fix(S)=0。

这只针对finite forcing W，不把S^N=−I搬到含Legendre齐次核的完整原V。

## 3. 全整数powers的压缩递推

从完整双Euler的A一步式a'=Xa+(S−I)b、b'=b+k、k'=k，正j次给

Σ_(ell=0)^(j−1)X^(j−1−ell)=H_j(X)，
Σ_(ell=0)^(j−1)ell X^(j−1−ell)=T_j(X)。

因此a的两个非齐次项正是正文所列次序，未把X与S交换。对negative j，U^j−1以及U^j−1−j(U−1)分别被U−1和(U−1)²整除于Laurent ring；故同一H_j,T_j定义合法，不是取谱逆。

例如H_−1=−U^−1、T_−1=U^−1，准确恢复A^−1。用Laurent cocycle递推即可推广到所有整数。B^j同理由a,b保持不动的affine recurrence k'=Sk+Fσa+Gσb给出，negative powers也成立。

替换成X₀,S₀就是完整原κ递推，η-cocycle仍在这些矩阵中。参数σ来自互补双Euler组合，未把单个z依赖任意丢掉。

## 4. 五步word与参数次数

按右至左执行：

B^−2：(v,0,σH_−2(S)v)，因为Fσv=σv；
A^−r：a₁=v+T_−r(X)(S−I)k₀，b₁=−rk₀；
B^−s：得到正文k₁；
A²：H₂=I+X、T₂=I，得到正文a₂,b₂；
B^s：得到正文k₂。

五步没有省略任何b引起的k反馈。k₀、a₁−v、b₁为σ一次；k₁为至多二次；a₂、b₂至多二次；最后k₂至多三次。π与全部原monodromy相容，所以原/forcing两套输出严格对应。

后面的projector和unique lift不依赖β，因此完整F1–F5仍是有限degree≤3的参数残差；不是有限conductor扫描。

## 5. F1、F2恰等价于E1

已审一般偶level E1下q=p−Sk为S-fixed。当前Fix(S)=0，所以p=Sk，且由SXp=p得k=Xp，故(XS−I)k=0。

R=0还给Pp=P(S−I)b，X-fixed投影又给Pk=PXp=Pp，于是F2成立。

反向，F1使(S−I)k=(I−X)Sk，故R=0。再用(T/N)(I−X)=I−P，E1定义的p变成

p=Sk+P[(S−I)b−Sk]。

F1经P作用给PSk=Pk，因此F2使括号投影为0，即p=Sk。随即SXp=p，所以E1全成立。这里没有遗漏R或constant-period通道。

## 6. unique original lift及全低log iff

E_C是finite W上Fix(SX)的实际平均投影。J_C由原L₂ exact sequence得到：在Legendre核上S₀X₀−I可逆（∞eigenvalue−1），因此每个fixed forcing向量有唯一fixed原lift。

对任意候选先定义ρ=J_CE_C(Sk₂)，使残差在整个input空间上均为线性定义。F1、F2成立时，Sk₂正是E1中的p且已为SX-fixed，投影不改变它。

所以F3就是完整actual原函数E2，F4/F5就是同一unshifted局部rows的E3/E4。已审偶criterion的必要性与整条log函数充分性可直接应用，因此F1–F5共同为零恰等价于该返回在origin经有限覆盖全纯。

ρ保留原矩阵中的真实period数据；没有将它误当成自由symbol或以额外η共轭关系求解。没有新的Euler finite part行被遗留或默认为零。

可填性不等于返回同一scalar germ；本残差系统没有声称W是scalar stabilizer元素。

## 7. neutral修正族必须遵守的范围

完整odd trace D_d=T_d−d^−1I的η为0是已知distribution identity，不是对原未知η的投影。R-compatible两尺度算子满足A+B=I，已审Kubert half-mode清除也保持η，因此把这些操作作用于known-zero方向可得到真正的zero-period修正。

此解释严格要求每个trace的source level、target level与所有intermediate roots都已包含于预选共同奇N。若对full-N方向再加入一个扩大level的trace，就必须扩大共同模块并重新选择/核验word；不能仍用旧的mod4N congruence。正文已明确提出这一限制。

selected Taylor field只有在保留完整trace、写出其原字段表达时才可沿用；单独挑根或任意截断preimages不能使用该结论。新增odd scales还须重算firstfrequency、bad-prime数据、forcing cover/rank。

本稿只列出合法修正的条件与实际image inclusion任务，没有证明某个预定N内必有足够多这样的修正，更没有证明残差map满射。原cusp行的满射不替代F1–F5联合像的计算。

## 8. 认证终点

word的winding−2、原finite congruence identity和五条actual Euler残差都已严格确定。共同kernel、rational修正系数、非零最终输入与真正新可填/固定返回仍未求出。

因此没有新的scalar固定环、CDT证书或容量改善由本稿得到；后续必须解完整残差，不能退回最高symbol或有限jet测试。
