# 全部 monic Q 列消元：4k+2 阶全素数 presentation，并保留完整顶部配对

2026-10-04。接 STRIPE_REFERENCE_LATTICE_AND_ALL_PRIME_EDGE_ZH.md。本文把已证8k+2阶 presentation进一步降为4k+2阶；关键不是忽略参考素数，而是在已经加入饱和投影核之后，利用 Q 的 monic 多项式除法把全部 Q 列消去。原猜想仍未解决。

## 1. 每条链的整 monic 除法

沿用 V、W、D、e=4k+2、饱和核基 N_A。第d条chain在 V 中为 t^r e_d，0≤r≤m_d，在W中延长至m_d+2。

令 Q_z(t)=t²−zt+1∈Z[z,t]。每个chain上的f(t)∈Z[z,t]、deg f≤m_d+2，有唯一分解

f(t)=r_f(t)+Q_z(t)q_f(t)，deg r_f<2，deg q_f≤m_d。

两部分仍在Z[z,t]。因为 Q monic，以下两个整基之间的变换是unimodular：

(1,t,t²,...,t^(m_d+2)) ↔ (1,t,Q,tQ,...,t^(m_d)Q)。

三角最高次系数均为1。它对任意素数同时有效，不需要任何 reference determinant 或 discriminant 为unit。

把这个除法逐chain作用于 N_A 的e列，记

R_A(z)∈Mat_(e×e)(Z[z])：各余式的1,t系数；
V_A(z)∈Mat_(D×e)(Z[z])：各商式的V单项式系数。

若 L 是将各chain的1,t嵌入W的矩阵，M_Q是真实乘Q矩阵，则

N_A=L R_A(z)+M_Q(z)V_A(z)。                          (1)

即使最外chain的原V只有1，L中的t仍合法地位于W；不需要假定这列已在V中。

## 2. 全素数4k+2阶对象

在新整基中，[N_A,M_Q]精确变为

[R_A,0; V_A,I_D]。

因此

det R_A(z)=±delta_A det K_A(z)，
coker R_A(z)≅Λ_A[z]/K_A(z)Z[z]^D。                 (2)

这将原8k+2阶整presentation降到e=4k+2阶。它与只在reference-good prime成立的4k阶有理edge版本不同；(2)包含所有reference numerator primes。

原边界是每条chain的首项1，其monic除法商为0。故其在(2)中的像是同一个0/1矩阵

B_rem∈Mat_(e×s)(Z)，每列选对应chain的常数坐标。

这个结论甚至不需要Chebyshev周期性。它不随source i、offset A或z改变。

## 3. 不只内部coker：同一个完整 Schur numerator也保留

先考虑单source。设顶部已按各行c_d清整，记

C_top=diag(c_d) w B^0，F_top=diag(c_d) w E^T。

在W生成元上的完整整block为

[C_top, 0_(s×e), F_top;
 B_W, N_A, M_Q]。

其Schur scalar是原对象，det等于±(product c_d) U_i b，U_i=delta_A detK_i。原因是P_A N_A=0、P_A M_Q=K、P_A B_W=B；求解底部方程的Q列变量恰为K^−1B。

逐chain换为monic除法基后，完整block变为

[C_top, 0, F_top;
 B_rem, R_A, 0;
 0, V_A, I_D]。

用底部单位块消去全部Q变量，得到完全明确的小整block

boxed: [C_top, −F_top V_A;
        B_rem, R_A]。                               (3)

所有消元均整且unimodular，顶部C_top不变，因为原边界的商为0。它不是仅有相同分母的另一个辅助数。

由(1)施加P_A，得到K V_A=−P_A L R_A；而P_A L B_rem=B。因此

K^−1B=−V_A R_A^−1 B_rem。                           (4)

(3)的Schur补为C_top+F_top V_A R_A^−1B_rem，恰等于C_top−F_top K^−1B。

多个source时，将R_(A_i)(t_i)作直和，下方共同B_rem纵叠，上方第i块为−diag(c_d)w_i E_i^T V_(A_i)(t_i)，顶部为diag(c_d)Σ_iw_iB_i^0。重复上述整消元，得到同一个完整 numerator 和同一个 b_q^stripe。

因此若V_vis为共同B_rem进入直和coker R_i的像，仍有全prime界

d_K(b_q^stripe)|(C_top_scalar) Fitt_0(V_vis)。       (5)

更精细的实际顶部配对正是(3)中E_i^T V_A，而非一个任意自由top matrix。

## 4. 高度及真正下一算术对象

余式明确为

t^r mod Q_z=−U_(r−2)(z/2)+U_(r−1)(z/2)t，
U_−2=−1，U_−1=0。

实际z=t_i时，这些Chebyshev值M周期且各实嵌入有只依赖M的界。商也有明确式：t^r除以Q的商为Σ_(j=0..r−2)U_j(z/2)t^(r−2−j)。因此R_A(t_i)和V_A(t_i)的每个条目均为N_A同chain至多L+3项的有界权和。对每个嵌入，maxentry(R_A),maxentry(V_A)≤C_M(L+3)maxentry(N_A)。monic除法对余式和商都不增加指数高度或新分母；真正未控仍是饱和N_A本身，以及商与顶部moments的真实分母配对。

本改进没有证明N_A具有小整数height，没有删去delta_A，也没有证明(5)的norm小。它把下一步真正联合的对象写成三个明确块：

C_top， E_i^T V_(A_i)(t_i)， R_(A_i)(t_i)。

若要抵扣现有顶部C的120k²费用，必须证明这三个块在同一个完整 determinant 中的整除性质；仅压内部det的arch norm不能做到。

唯一精确回归见check_monic_remainder_border.py及MONIC_REMAINDER_EXACT_CHECK.json。它验证同一个M4,k1实际stripe族的整数monic lift、detR=U、(4)、全部顶部清整以及完整border determinant恒等式。全阶结论来自上述monic除法与饱和核exact sequence，不由小阶样本推断。

## 5. 共同因子可写成半行／联合行的明确 minors

把每个 R_A(t_i) 的行统一重排为先全部常数、后全部t，写

R_i=[R_(0,i);R_(1,i)]，两块均为s×2s，e=2s。

共同边界为 B_rem=[I_s;0]。

### 5.1 单source

F=cokerR_i，V_const为常数边界像。模去常数生成元后，

F/V_const≅coker R_(1,i)。

故若 I_s(R_(1,i)) 表示全部 s×s minors 生成的O_K理想，则

Fitt_0(V_const)=(detR_i) I_s(R_(1,i))^−1。            (6)

这是每个DVR上的长度恒等式，继而给全球理想恒等式。R_(1,i)满行rank由F有限自动得到，不需添加一般位置假设。这个gcd包含所有素理想，不能只取有理norm的整数gcd。

### 5.2 两source的真正共同边界

两source的 V_diag 是 v↦([v;0],[v;0]) 的像，不能把两个V_const的指数简单相乘。对两组常数坐标作整数行变换，保留第二组减第一组，消去共同常数生成元，得到

T_joint = [−R_(0,1), R_(0,2);
            R_(1,1), 0;
            0,       R_(1,2)] ∈Mat_(3s×4s)(O_K)。

于是

(F_1⊕F_2)/V_diag≅coker T_joint，
Fitt_0(V_diag)=(detR_1 detR_2) I_(3s)(T_joint)^−1。    (7)

这里 detR_i 指完整2s×2s矩阵的det，不是半行块的det。(7)没有分裂／惯性或good-prime限制，所有来源不同的内部素数都保留。

将(7)代入(5)给一个具体的充分 denominator upper。若要进一步使用q的真实权重，必须同时使用(3)的顶部−F_top V_A，而不能把该顶部换成任意矩阵后声称得到了实际q-specific约消。
