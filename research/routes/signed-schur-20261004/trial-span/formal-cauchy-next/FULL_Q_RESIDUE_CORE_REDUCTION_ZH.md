# 完整真实 Q* 的全 r residue 降阶：至多 9r+2 阶 core，无需逆 R 或 H0

2026-10-04。只作用于 `../top-residue/ACTUAL_TOP_RESIDUE_AND_JOINT_DENOMINATOR_ZH.md` §10.1 的真实 residue Q*；仍为原同一 trial、原 dxdy、全部 E、原完整顶部与真正 C_k U。

## 1. 精确新结论与严格范围

令 N=2k、n=4k−r、0≤r<k、t=floor(r/2)，p 位于原高 prime 带，并假设 p 不整除固定非零权重 w_-。

在每个 sector epsilon=0,1，能够用显式 F_p-unit 行列变换及增加/删去已知 unit block，把真实 Q* 的该 sector 化成一个小矩阵 S_epsilon，并且

`nullity(Q*) = nullity(S_+) + nullity(S_-)`。             (1)

若 r≥1，其总阶数满足

`dim S_+ + dim S_- ≤8r+2floor(r/2)+2≤9r+2`。            (2)

r=0 时总阶数≤3。该构造允许 R 奇异（包括 w_+=w_- 且 r 奇）和 H0 奇异；真实 low-high K、全部 active E、top feedback 都保留。

这是完整 **residue Q*** 的精确 nullity 等价，而非仅有必要条件的小矩阵，也非假定所有三角对角为 unit。构造选取的 unit pivots 至少有 `dim L_epsilon−r` 个。

它仍未证明 S_+、S_- 在正长度 prime 带上统一亏秩，因此没有新的二次 common-factor budget。特别，(1)(2) **不是**完整 p-adic Smith 或完整 M' 的同阶压缩：若要向高 lift 推进，必须保留原 entries 与 residue 公式之间的 p·error，并保留 M' 中未选的 s−b 条顶部行；不能把 mod-p 低秩更新当成全高-lift 低秩。

## 2. 先把两份真实顶部按 sector 拆开

对每个 active deficit d，使用原 x/y 边界的

`b_d^+=(X^(2(k−d))+Y^(2(k−d)))/2`，
`b_d^-=(X^(2(k−d))−Y^(2(k−d)))/2`。

此换基在 p>3 时为 unit。由原同轴 R、mixed residue=0，两个 sector 的顶部 Gram 都是 `S=R/2`。plus/minus 的真实 E 符号保证 cross-sector residue 为0。所以 Q* 精确拆成两个 sector block，各自写作

`Q_epsilon=[ S      F^T      e^T
              0      H0        0
              e       K        C ]`。                  (3)

每个 S 的阶数 b=t+1。高维数为 `a_+=r+1`、`a_-=max(0,r−1)`。

这里的 S=R/2 正好与已审形式边界 `v_d=z^(2d)/[2(z+Y)]` 的 Gram 相同，不是忽略两份真实边界后凭空写入 factor2。

## 3. 裸 trial 替换可以在完整 Q 内完成，不需逆 R

已审实际 quotient 恒等式为

`q_f = q_f^bare + sum_d c_d(f)v_d`，
`q_f^bare=−G_f/(z+Y)`，`c_d(f)=2[z^(2d)]b_f(z)`。        (4)

全部 c_d 都 p-integral。按 high/low 分列，记这些系数矩阵为 C_H、C_L（行是边界坐标）。对 (3) 先作列 shear

`P_col=[ I_b   −C_H   −C_L
          0      I_a     0
          0       0     I_nu ]`，                      (5)

再作行 shear

`P_row=[ I_b      0      0
           0      I_a    0
        −C_L^T    0     I_nu ]`。                      (6)

两者 determinant 都是1，未使用任何逆 S。直接相乘得到

`P_row Q_epsilon P_col
 = [ S       F_bare^T     e_bare^T
      0          H0            0
      e_bare   K_bare       C_bare ]`。                (7)

例如

`e_bare=e−C_L^T S`，
`K_bare=K−e C_H−C_L^T F^T+C_L^T S C_H`，
`C_bare=C−e C_L−C_L^T e^T+C_L^T S C_L`。

这些正是对裸 q 计算的真实 formal Gram；low-high 也保留了全部交叉项。high 行不作 (6) 的低行 shear，因此 H0 不会被误替换成某个 raw 单极点层。裸替换不改变 double coefficient 的独立次数证明见 Green 主稿 §5。

因此，R 奇异时也可以在完整 Q 内合法换成裸 trial。此前“只有 R 可逆才可在 Schur 商中删除边界差商”的结论在这里被加强为一次明确的完整矩阵 unit shear，而非通过不合法的 R^{-1} 延拓。

## 4. 固定 Hilbert 核与 rank≤2r 更新

对每个 sector，M=N−2epsilon，实际初值 `f_h=Y^(M−2h)`，low 节点集合为

`I={h0,...,k−epsilon}`，
`h0=r+1`（plus），`h0=max(0,r−1)`（minus）。

采用 `FULL_HILBERT_TRIANGULAR_REDUCTION_ZH.md` 的已证分解。令 `Lambda_r=Y^r Omega_r`，

`Lambda_r f_l=sum_(d=0)^r tau_d(l) f_(l−d)`，
`H_(h,j)=−1/[6(h+j+2epsilon)]`。

设 J={h0−r,...,h0−1}，T_(j,l)=tau_(l−j)(l)。则真实裸 low 方块为

`C_bare=H_II T_II+H_IJ T_JI+(1/3)V_I E_r V_I^T`。       (8)

这里 V_I 为 Y=1 的前 r 个 jets 矩阵；r=0 时外节点和 jets 两项均为空。记

`A=[H_IJ | V_I]`，
`B=[T_JI ; E_r V_I^T/3]`，                             (9)

故更新只有 m=2r 个显式辅助坐标，`C_bare=H_II T+AB`。

H_II 的 Cauchy determinant 是 p-unit：其全部非零节点差、节点和及常数6的 prime 因子均<p。此证明和实际外节点的分母安全界见前稿 §2.1。因此给 low 行乘 H_II^{-1} 是合法 unit 操作。

在 (7) 中把 top 与 high 合成 core 坐标 x（维数 c0=b+a），于是得到

`W=[ A0    D
      L   T+UV ]`，                                   (10)

其中全部项都明确为

`A0=[ S        F_bare^T
       0           H0 ]`，
`D=[ e_bare^T ; 0 ]`，
`L=H_II^{-1}[e_bare | K_bare]`，
`U=H_II^{-1}A`，`V=B`。                               (11)

没有消去 S、H0，也没有删除 top-to-low 的 D。

## 5. 至多 r 个非unit三角对角，可显式选 unit 主子块

由 `SPECTRAL_DIAGONAL_ZH.md` §§1–2，三角对角是

`tau_0(h)=P_r((N−beta_h)²)`，`beta_h=M−2h`，

其中 P_r 在 F_p 上次数恰为 r，首系数为

`w_-(-4M+r−1)_r/[r!(-2M)_r²]`，                         (12)

它是 p-unit。实际谱节点为 plus 的4h²，minus 的4(h+1)²，在当前 prime 带内两两不同。因此零对角节点集合

`Z={h in I : tau_0(h)=0 in F_p}`

满足 s=|Z|≤r。其余集合记 P=I\Z。

T 按原节点顺序为上三角，所以 T_PP 仍上三角且全部对角为 unit；无需假设相邻节点或所有对角非零，即知 T_PP 可逆。它至少有 nu−r 阶。

以上是谱多项式的全阶根数结论，不是对 prime 或 k 逐一做 rank 扫描。固定 w_- 时 p|w_- 的例外只有有限个；在这些例外，(3)–(11) 仍精确，但不能使用 s≤r 的维数界。

## 6. 显式 terminal core，所有反馈保留

先给 (10) 增加 I_m auxiliary block，写成

`Bord=[ A0    D      0
         L    T      U
         0   −V     I_m ]`。                           (13)

消去 I_m 恢复 (10)，所以 nullity 不变。现在把 low 节点按 P、Z 排列，消去已证 unit block `Jp=T_PP`。剩余坐标为 x、Z、auxiliary，精确矩阵为

`S_epsilon =`

`[ A0−D_P Jp^{-1}L_P,
    D_Z−D_P Jp^{-1}T_PZ,
   −D_P Jp^{-1}U_P ;`

`  L_Z−T_ZP Jp^{-1}L_P,
   T_ZZ−T_ZP Jp^{-1}T_PZ,
   U_Z−T_ZP Jp^{-1}U_P ;`

`  V_P Jp^{-1}L_P,
  −V_Z+V_P Jp^{-1}T_PZ,
   I_m+V_P Jp^{-1}U_P ]`。                             (14)

这是严格的高斯 Schur 公式，(14) 的每一项都必须保留。它与 (3) 有完全相同的 nullity，绝不要求 (14) 或其任一未知部分可逆。

高行的 D 原来为0，因此高 H0 行不被虚构成独立新 unit 块；所有 high/low/top 反馈通过 (14) 保留。特别，不能只取右下角 matrix determinant lemma 项而忽略其它格子。

维数为

`dim S_epsilon=(b+a_epsilon)+s+2r
               ≤(t+1)+a_epsilon+3r`。                 (15)

r≥1 时 a_++a_-=2r，两个 sector 相加即 (2)。r0 时 s=m=0，两个 core 的总阶数为 (1+1)+(1+0)=3。

## 7. 与原共同因子证书的准确连接

若先提出原过清除 `gamma=2·1_(p≡7 mod12)`，原权威证书给

`p^(gamma+nu+nullity Q*) | Z, C_k U`。

用 (1) 后恰为

`p^(gamma+nu+nullity S_+ + nullity S_-) | Z, C_k U`。     (16)

这是同一个 residue 证书的精确解析降阶，没有增加或减少其指数。若不预先提出 gamma，则把对应零行仍计入 Q，不能再重复加 gamma。

尚未给出 S_+、S_- 的统一新 nullity 下界，故 (16) 不能立即扣掉任何新二次预算。它也未计算或抛弃 U 的任何其它 numerator prime。

## 8. 轻量 proof check 与未声称的高 lift

同目录 `check_green_transfer.py` 在固定 k3、r2、符号 w_+,w_- 上增加两次完整 sector Q 检查：直接由原实际 quotient 生成 Q，再执行 (5)(6)，与裸 G 独立生成的完整 Q 逐项一致。没有调用 R^{-1}，也没有使用 determinant 或 rank 计算。

此前的 21 条 actual strips、10 个 Green 身份、10 个全边界 Schur 身份、10 个 H0 身份、七个三角支撑、七个闭式对角、10 个固定 Hilbert 身份一起在 core3 约五秒通过。根数≤r、Cauchy unit 主块和 (14) 的全阶证明均在正文，不从固定检查外推。

本稿只保证当前 residue 的 nullity 等价。所选 unit pivots 可以提升为 p-local 高斯消元，但提升后的残余 entries 含原始 p·error，且完整 M' 还有未纳入 Q* 的顶部行。没有把这些误差或行删掉，因此也没有在未证明的情况下声称得到完整高 Smith 尾或 9r+2 阶的原有理辅助数 determinant。
