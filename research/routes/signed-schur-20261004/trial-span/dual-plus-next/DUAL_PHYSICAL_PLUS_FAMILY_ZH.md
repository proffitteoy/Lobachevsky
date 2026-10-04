# 两个物理参数的双 plus 新族：覆盖两个 prime 类，原period不变

2026-10-04。构造新辅助数product，不与旧318.111548或单alpha plus/minus辅助数混同。目的是真正避开native minus的固定width缺陷，让所有高prime类都使用同一个已证plus反射机制。当前完整安全费用335.9304278563，仍没有正预算。

## 1. 不引Tate period的alpha5/6密度

K=Q(sqrt3)，Q_i(u)=1−z_i u+u²，z_i=±sqrt3，R=1+u6。因为

`u4(1−z_i u)−1=Q_i(u)[u4−R/Q_i(u)]`，                         (1)

两个核 `u4(1−z_i u)/Q_i(u)` 与 `1/Q_i(u)` 的差恰为K系数多项式。这里是精确除法，没有残留额外π²或log period。

固定非零整数q=(q1,q5)，W=|q1|+|q5|，定义

`rho_1(u)=5W+Σ_i q_i/Q_i(u)`，
`rho_5(u)=u4[5W+Σ_i q_i(1−z_i u)/Q_i(u)]`。                   (2)

全部实嵌入中Q_i∈[1/4,4]，并且 `(1−z_i u)/Q_i=1−u²/Q_i∈[−3,1]`，所以

`W≤rho_1≤9W`，`2W u4≤rho_5≤8W u4`。                          (3)

两种密度的唯一非代数period都为 `xi_q=Σq_i xi_i`；其差只是degree≤4的多项式。其M12-step边界period矩阵相同。

在X=x6,Y=y6变量中，rho_1的自然Jacobi参数是alpha1=1/6；rho_5的u4使自然参数变为alpha5=5/6。后者恰在p≡5mod6时满足alpha5≡−floor(p/6)，正是所需自伴/reflection条件。

## 2. 两个真正 plus block

对alpha∈{1/6,5/6}分别取同一阶N=2k的plus trial

`P_j^alpha=(1−XY)^(2j) Legendre_(2j)((X−Y)/(1−XY))`
`          ·Jacobi_(2k−2j)^(4j+1,alpha−1)(2XY−1)`，j0…k。

取其真实R余式边界B(P)，修正g=B−P，共同boundary可选

`B+=(1,X²+Y²,…,X^(2k)+Y^(2k))`。

边界period矩阵为diag(1,2,…,2)。两block各自D/E仍完全代数；它们使用不同rho、不同eigenspace，不宣称二者内部矩阵相等。

定义各自有限Schur determinant b_1,b_5，及新辅助数

`b_dual=b_1 b_5`。

如果指定原关系xi_q=0，则两者均是真实正Gram Schur determinant，所以product非零。每个plus的归一化乘积为(CJ/4)k²+O(klogk)，各自解析率CJ/2；product仍有

`log b_dual≤−CJ k²+O_q(klogk)`。

其它实嵌入继续以真实正Schur加固定period矩阵控制，故只增加O_q(klogk)。q0时两密度全退化，没有新增无条件非零q0方向。

## 3. 完整全素数原费用保持同一二次量

两个plus的boundary总维数2k+2、内部总维数2k+2，与旧plus+minus的2k+1只差常数。每个plus只需一份逐行C，两个合起来仍满足logC_product=60k²+o(k²)。Bottom ell的总Norm费用仍为192k²。

Rrho_5的u degree≤10、R²rho_5≤16；按u mod6分解，t=XY系数的degree仍分别≤1、2。原固定offset扩大到这些安全范围即可，不改变k²费用。

两个alpha的radial归一化相比旧整数Jacobi仅差poly(k)，angular完全相同，故raw内部合计的精确Norm率仍为(2CJ−8log2)k²。两种固定有理参数的系数分母都只含2、3；采用同一安全c_j给额外8log(24sqrt3)k²。

所以未提high因子的完整upper仍为359.9304278563。精确physical-degree kernel的DVR论证适用于两个block和全部high prime，原第一F合计仍省12k² Norm。

## 4. Matched plus反射覆盖所有high prime

p≡1mod6时alpha1匹配，p≡5mod6时alpha5匹配。每个p恰有一个matched block，其中真实反射有

`L_+=k−floor(r/2)`，r=4k−floor(p/6)，

并给2L_+完整共同p层；另一个block保原nu_+=k−r层。不能给unmatched block也加反射层。

相对于两个block各自原第一层，新增量每个prime为

`2L_+−nu_+=k+(r mod2)`。

由于现在两个prime类均覆盖，新增rational factor的对数为6k²+o(k²)，Norm省12k²。因而本新product的完整安全upper为

`logNorm den(b_dual)`
`≤[288+2CJ−8log2+8log(24sqrt3)]k²+o_q(k²)`
`=335.9304278562947…k²+o_q(k²)`。                              (4)

这里包含全部2、3、小prime、new determinant numerator primes和全部top。没有把单alpha只覆盖一半prime的因子误算两次。

## 5. Scalar与wedge须在新参数重新核，不能逐prime硬搬

alpha5把6s+1的scalar阈值换为6s+5；两个prime类的leading阈值1/6、5/6正好互换。因此相应PNT面积的总主项与alpha1相同，但实际逐prime因子须用alpha5自身的carry规则。

本稿(4)尚不把另一稿尚待对应专门化的更宽whole-wedge因子自动加入。安全的N<p<2N两branch证明只依赖theta为(alpha)_m首零点，可在两个参数各自实施，prime类交换后总面积不变；每项均须在已除scalar的新整数格中检查不重叠。

这个product统一了后续真实Jordan-lift的plus模型，不能由此说完整regular border已退化。两个密度period相同也带来period-neutral差值的潜在baseline，后续任何统一共同clearer都应检查它是否同时清除这些无条件差值。当前没有将这种提醒当作全方法不可能性。
