# 完整 Raw 增量的相对链同伦：独立审稿

2026-10-01。审读 [PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_ZH.md](PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_ZH.md) §§0–5，初审最新版 SHA256：c60b618cbed39afaabd77b9eb88a55e8b9eb83220a9012c6e5fb92d8f1ca5dee，含全部素数的共同格比较。

**结论：全文数学通过。** 终稿已明示n>=1及两相邻实际状态均满足固定s的degree约束。所给E_n确是原K中的零端点多项式primitive，第三层消去是完整相对boundary的真实除p，而非仅靠积分相等或circle exact。没有证明全部circle到triangle Frobenius图闭合。

## 1. 两种表达确为同一原积分

核对已审 LARGE_PRIME_PROFILE 与 POLYNOMIAL_CHORD_INCREMENT：原radial矩为mu_j=(2j+2)^(-1) integral q(v)^j dv，故R_n中的-1/2及j从1到m准确。

原完整Chebyshev弦算子，在P_n(X_a)=0后，所有端点减项的反对称和消失。用z-w=(zeta-zeta^(-1))v，有

q^(m-1/2)P_n(X(v))=sum a_h(f_kl-f_lk)/[(zeta-zeta^(-1))v]。

于是原弦算子恰为q^(m-1/2)P_n(X(v))(1-2v)/(1-v)，与本稿B_m公式相同。并未另换角归一化或略去完整log边界。

inverse-CRT恒等式给P_(n+1)-P_n=fW^n Q_n(S_n)，而F_(n,a)=q^m Q_n(X(v))。将已审polynomial增量的H^n振幅展开，第一项恰为-1/2 F_(n,a) sum q^(j-1)/(m+j)，第二项恰为B_(m+d)(P_n^Delta)。这确认(Inc)是实际原增量的另一个完整1form。

本稿所用m=dn+s/2要求处于最终固定s可用的n范围，且degS_n、degS_(n+1)<=s。更低degree可以用同一齐次次数；不能由实际degree-saving推广到任意物理状态。n>=1保证引用的截断log系数格适用。

## 2. Angular符号的直接代数核验

置a(v)=2-uv、q=1-uv+uv^2、X=a/sqrt(q)，U=v q^(-1/2)P(X)。直接微分得

2q U′=[(2q-vq′)/sqrt(q)]P+[2v a′-v a q′/q]P′。

第一括号是X；第二括号等于X^2-4，因为

2q-vq′=a，2v a′q-v a q′=a^2-4q=-u(4-u)v^2。

所以2qU′=XP-(4-X^2)P′=D(P)，正文正号正确。无需选sin theta的扩域或依赖角向方向的口头约定。

## 3. E的多项式性、端点及完整恒等式

对P_n的奇单项式X^(2ell+1)，E中第j项为

v q^(m+j-ell-1) a^(2ell+1)/(m+j)。

degP_n<=2m-1给ell<=m-1，故q的指数非负；该项degree<=2m+2j。所有半整数幂已消掉，系数在原K；临时U有理不妨碍E多项式。

v=0的显式因子给E(0)=0；v=1时q=1、X=X_a，而P_n(X_a)=0，给E(1)=0。因此E属于v(v-1)K[v]，不是只具有未知的相同两端常数。

将Raw与Inc逐项相减得

1/2 sum q^(m+j-1)(Q_n-1)/(m+j)+(q^d-1)B_m(P_n)。

首项用Q_n-1=2qU′化为U′ sum q^(m+j)/(m+j)；次项用(q^d-1)/(1-q)=-sum q^(j-1)化为Uq′ sum q^(m+j-1)。两项正好是E′。故相对同伦公式在多项式环逐项成立。

## 4. 全部素数的格，不漏固定坏处

2T L_(2n)清P_n的全部有理系数，a=2-uv及q均在O_K[v]。因此2T L_(2n) lcm(m+1,...,m+d)确清E，不需要额外判别式或sin theta分母。

B_m中的u不产生坏素数损失：vq′/(1-q)=(2v-1)/(1-v)，u已精确抵消。q^(m-1/2)P_n(X(v))在v=1为0；除以首一v-1在整系数环不添分母。这也解释原弦首一除法为什么能用于全部素数，而非只用于某个好局部域。

两因子L_(2n)、lcm(m+1,...,m+d)分别整除L_(2(m+d))，故乘积整除其平方。于是E的显示清分母整数整除原已用2T L_(2(m+d))^2，包括p整除2T的固定坏处。该句是清分母理想包含，不是最小分母理想的等式。

## 5. 好p的实际两层、共振式和Bockstein

p不整除2T且p^2>2(m+d)+2时，也有p^2>2(n+1)，所以pP_n及pP_(n+1)均整。径向分母j<=m+d至多一层p，原B算子不添分母，故pR_n、pR_(n+1)整。E额外仅含一个m+j分母，故p^2E整。

若p>d，区间m+1,...,m+d至多含一个p倍数。没有倍数时p^2E模p为0；有唯一m+j=ep时，由m+j<p^2得到e为p单位，直接留下

p^2E=v q^(ep-1/2)(pP_n)(X(v))/e modp。

这是完整系数层已经可能含p分母时的公式，故确处理了径向共振与系数层重叠。它并未把半整数记号作为新根扩域；第3节的展开说明约化前后都是真多项式。

令Z=-p^2E，则

p^2 omega_inc-dZ=p^2 omega_raw，
[p^2 omega_inc-dZ]/p=p omega_raw。

符号和真正除p的次序均正确。Z整且两端为0，所以这是相对复形中的指定lift。模p所得p^2 omega_inc=-d(p^2E)被Cartier杀掉，但这不等于原积分整。

Raw和Inc的degree至多2(m+d)-1，积分分母至多2(m+d)<p^2，所以原Raw系数至多一层p再积分只付一层p。新表达若机械叠加两层系数及一次积分会得到虚假的第三层；E的零端点相对boundary精确移除了它。接着判第一copy仍需对p omega_raw的完整lift继续计算。

## 6. Frobenius边界及仍开放的对象

对保持0、1的合法Frobenius lift，零端点0-cochain的pullback仍零端点；同伦公式可随pullback保持。于是这两种指定表示的转换不能额外产生endpoint log或Fermat常数。此处没有构造全部circle到triangle的Frobenius链映射，也没有从“积分相等”擅自完成链图。

低参数半步、实际系数高位、primitive累加恢复原A_n及其它gauge中的完整Fermat配对仍须核。所有角和原方向权须在同一局部分量完整合成。正文没有声称nonkernel一般密度、first-copy非零分布或主猜想已证。

终版读回（2026-10-01）：§1已明确n>=1、n与n+1均处于固定s尾部及两个实际degree约束；其余仅改审定状态/链接，数学未变。最终正文 SHA256：9f763b7d45e919430259be3bbec1012530086765c974c6dafc45d0bbc591cc3f。全文通过并冻结。
