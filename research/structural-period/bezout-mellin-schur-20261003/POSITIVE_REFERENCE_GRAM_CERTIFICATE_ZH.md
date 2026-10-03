# 原域Bézout–Mellin族：正参考Gram界与真实证书改进

2026-10-03。状态：一般推导与五组原对象精确检查完成，尚待独立审查。固定的是已发表的原域Bézout正则化二维Mellin族，滤波参数m=0。本文不改变其周期、不改变系数域、不改变Gamma、Delta或共同理想；新内容是替换一个过宽的解析上界，并给出同步Cauchy/Pascal公式。尚未证明获胜净预算或原猜想。

## 1. 已发表输入与新目标的区分

固定偶数M>=4、h=M/2、r=phi(M)/2、K=Q(zeta_M+zeta_M^(-1))和固定非零整数方向q，Q=||q||_1。以下内容来自已发表 `2026-09-30-arithmetic-integration`，本文重新使用而不宣称为新结论：

- G_q=R/D、D首一且整、D|(1+t^h)，原域内的S,Z=RS及正整数lambda满足Z=lambda modD、sigma S>=1
- rho_q(t)=Z(t)G_q(t)=R(t)^2 S(t)/D(t)，在所有实嵌入中非负，且在开集正
- 对X=x^M、Y=y^M、0<=i,j<=n，真实Gram矩阵为A^0+lambda Xi_q E，其中E_(ij,kl)=1_(i+k=j+l)，秩s=2n+1
- Gamma=det A^0；在唯一指定关系Xi_q=0下Gamma>0；双曲线基的内部n²阶块行列式Delta在所有嵌入无条件为正
- 对I=(Gamma,Delta)，完整规范费用为1/NI；在同一对象上需证明B C^(r-1)/NI趋零

原密度的其他嵌入周期Xi_sigma通过各自的收敛级数定义；不对未知周期取域自同构。

## 2. 一个显式的一致密度上界

令Z_*为已发表代码采用的全部嵌入系数绝对值和上界。对每个原二次分母及每个实嵌入，有

    1−2cos(theta)t+t² >=16/M², 0<=t<=1.

这是因为原本原角距pi整数倍至少2pi/M，sin(2pi/M)>=4/M；cos(theta)<0时下界更直接。又|sigma(u_a)|<=M/4，因此

    |sigma G_q(t)|<=M³Q/64.

所以对全部实嵌入都有

    0<=sigma rho_q(t)<=A:=Z_* M³Q/64.             (1)

A是已确定的正有理数；正则化高度Z_*没有被遗漏。

## 3. 完全显式的参考Cauchy tensor

置d=n+1、N=d²，定义

    C_n=(1/[1+M(i+j)])_(0<=i,j<=n),
    H_n=C_n tensor C_n.

H_n是相同单项式x^(Mi)y^(Mj)关于dxdy的正Gram矩阵。Cauchy行列式给

    det C_n=M^(d(d−1)) product_(i=0)^(d−1)(i!)²
                 /product_(i,j=0)^(d−1)[1+M(i+j)],
    det H_n=(det C_n)^(2d)>0.                    (2)

其逆也为显式有理数：

    (C_n^(-1))_(ij)=(-1)^(i+j)
      product_(k=0)^n[1+M(i+k)] product_(k=0)^n[1+M(j+k)]
      /{[1+M(i+j)]M^(2n)i!(n−i)!j!(n−j)!}.      (3)

令U_(ij,a)=1_(i−j=a)，−n<=a<=n，J_(a,b)=1_(a=−b)。则E=UJU^T，J是正交置换矩阵。定义正有理数

    Theta_n=tr(U^T H_n^(-1) U)>0.              (4)

这里没有求未知周期值，也没有逐嵌入选择不同矩阵。

## 4. 新的全部嵌入证书

**定理1。** 同一个Gamma可用以下有理数界：

    B_new=A^N det H_n,
    C_new=A^(N−s)(A+lambda hQ Theta_n)^s det H_n,
    s=2n+1.                                    (5)

在指定关系Xi_q=0下|Gamma|<=B_new；在每个实嵌入均有|sigma Gamma|<=C_new。因此原同一共同理想给出合法完整证书

    Q_new=B_new C_new^(r−1)/N(Gamma,Delta).       (6)

**证明。** 由(1)，真实Gram矩阵T_sigma在Loewner序上满足0<=T_sigma<=A H_n。指定关系下A^0=T_id，取行列式即得B_new。

在任一嵌入，A^0_sigma=T_sigma−lambda Xi_sigma UJU^T，且|Xi_sigma|<=hQ。以H_n^(-1/2)左右合同，真实Gram部分的算子范数至多A；扰动秩至多s，范数至多

    lambda hQ ||H_n^(-1/2)U||²
    <=lambda hQ tr(U^T H_n^(-1)U)
    =lambda hQ Theta_n.

在扰动核上，新矩阵的算子范数至多A。奇异值min-max故给至多s个奇异值可能超过A，且它们均至多A+lambda hQ Theta_n；其余N−s个至多A。乘全部奇异值并恢复det H_n即得C_new。这个步骤允许E不定，没有把它误当正Gram。

共同理想和Gamma、Delta均未改变，故(6)仍覆盖小素数、分歧、分裂及规范化所有费用。证毕。

## 5. 与已发表证书的严格渐近比较

记rho=3+2sqrt(2)，a_n=T_n(3)=(rho^n+rho^(-n))/2。已发表m=0证书为

    B_old=f_n c^N, c=MQ Z_*,
    C_old=B_old sum_(j=0)^s binom(N,j)[(lambda/Z_*)a_n^4]^j,
    f_n=ceil(sqrt(N^N))/2^(4n²(n+1)).             (7)

**定理2。** 对每个固定M,q，沿Gamma非零的阶，

    log(Q_new/Q_old)
       =−r(n+1)² log(n+1)+O_(M,q)(n²).          (8)

特别新证书对所有充分大阶严格优于原证书；这不是声明任一证书最终小于1。

**参考行列式。** 令alpha=1/M。C_n=M^(-1)H_alpha，其中H_alpha=(1/(i+j+alpha))。Cauchy乘积式显示log det H_alpha−log det H_1=O_M(d)：比较每个分母因子，对角和k的重数与k+1同阶，相关倒数和为O(d)。普通Hilbert行列式有精确乘积

    det H_1=product_(j=0)^(d−1) 1/[(2j+1)binom(2j,j)^2].

由中心二项式的Stirling估计，log det C_n=−2log2·d²+O_M(d)，从而

    log det H_n=−4log2·d³+O_M(d²),
    log f_n=−4log2·d³+d² log d+O(d²).            (9)

因为A/c=M²/64固定，(9)给log(B_new/B_old)=−d²log d+O_M(d²)。

**周期扰动的指数率没有被丢失。** 由(3)，|C_n^(-1)_(ij)|<=M² |H_1^(-1)_(ij)|。用移位Legendre正交基表示H_1逆，并以P_k(3)<=rho^k界其系数和，得到

    Theta_n<=M^4(n+1)^6(2n+1)^2 rho^(4n).       (10)

反向地，Theta_n的每个有效加项均为正：在i−j=k−l时，逆矩阵两因子的符号乘积是(-1)^(i+j+k+l)=1。因而Theta_n至少为任一(C_n^(-1)_(ii))²。取i为n/sqrt(2)的最近整数，(3)和Stirling给

    log |C_n^(-1)_(ii)|=2n log rho+O_M(log n).

其指数来自最大化2[(1+u)log(1+u)−(1−u)log(1−u)−2u log u]，最大点u=1/sqrt(2)。所以

    log Theta_n=4n log rho+O_M(log n).           (11)

由(5)、(7)、(11)，两份证书的周期差额都等于

    log(C/B)=8log rho·n²+O_(M,q)(n log n).       (12)

因此C_new/C_old与B_new/B_old有相同的−d²log d主项；同一个NI约掉后即得(8)。证毕。

## 6. 同步Pascal公式：展示因子但不免费扣账

以下为本次重新推导并逐元素核验的公式。在双曲线基后，边界为1,X,...,X^n,Y,...,Y^n，内部为(XY−1)X^iY^j。仅在内部作整数可逆Pascal变换，改成(XY−1)(X−1)^i(Y−1)^j。

记

    V(t)=(t^M−1)R(t)^2S(t)/D(t)=sum v_a t^a,
    W(t)=(t^M−1)^2R(t)^2S(t)/D(t)=sum w_a t^a,
    F_(ij)=M^(i+j)i!j!.

两个权重均在O_K[t]。若把内部第(i,j)行和列各除以F_(ij)，得到同一显式矩阵K_n。其边界块不变；边界单项式X^uY^v与内部(i,j)的交叉元素为

    (-1)^(i+j) sum_a v_a
      /[ product_(s=0)^i(a+1+M(u+s))
         product_(s=0)^j(a+1+M(v+s)) ].           (13)

内部元素为

    (-1)^(i+j+k+l) binom(i+k,i)binom(j+l,j)
       sum_a w_a
       /[ product_(s=0)^(i+k)(a+1+Ms)
          product_(s=0)^(j+l)(a+1+Ms) ].          (14)

它们直接来自有限差分Beta积分，不对混合Cauchy tensor错误使用单个Borchardt公式。

定义

    V_n=M^(2n²(n−1)) [product_(i=0)^(n−1)i!]^(4n).

则精确有Gamma=V_n det K_n、Delta=V_n det K_n,int，故

    (Gamma,Delta)=V_n(det K_n,det K_n,int).        (15)

V_n的理想范数与两个解析界必须同步处理，完整证书不因这次缩放改变。新证书的改进来自第4节的正参考Gram界，不来自偷偷删除(15)的任何因子。

## 7. 全部有限处的界限及实际检查

在m=0，原有限矩的分母素数支持被一个明确的线性截断T_n涵盖。p>T_n时Gamma、Delta都整，故共同理想在这些地方的赋值非负，1/NI不能产生新的正费用；可能的正共同因子仍保留为费用抵扣。对p<=T_n，依旧必须计算实际共同理想或全部小Smith因子，不能从显示LCM上界倒推出真实成本下界。

本次五个原对象为M=8的n=1,2,3及M=12的n=1,2，全部q=(1,-2)、m=0。执行了：

- 独立多项式矩与已发表完整矩的450个元素恒等式
- 五个完整共同理想HNF计算及(15)的精确费用不变式
- 所有截断内素数的局部保留因子界与完整共同理想指数比较
- 两个实嵌入中C_new对Gamma的精确代数比较，不假定数值周期为零

五例的新证书都严格小于旧证书；对数改善分别约17.65、60.41、130.09、14.76、54.46。五例仍均大于1。这些是有界核验，既不证明渐近获胜，也不排除未来阶。

## 8. 未补齐的正向目标

现在应使用同一个新界重新定义

    W_new=−log NI+r log C_new,
    G_new=log(C_new/B_new).

原单关系下Gamma已保证非零，正向目标是同一子列W_new−G_new→−infinity。虽然G_new仍具有(12)的二次尺度，而W_new已去掉旧解析证书中不必要的r n²log n费用，尚无覆盖所有有限处的理想估计完成该目标。

尤其本文不把有限n中的改善称为原猜想的接近证明，也不把旧Rodrigues证书的点态障碍移植给这个不同辅助族。
