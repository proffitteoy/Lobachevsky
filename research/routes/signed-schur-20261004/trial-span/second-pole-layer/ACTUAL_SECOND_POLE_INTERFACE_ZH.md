# 同一真实 trial block 的下一单极点层：完整共同因子接口及两个终端方向

2026-10-04。对象仍为冻结稿的同一 `b=Z/(C_k U)`、`U=det(ell_k D)`。不改变内部有理空间、原边界、共同物理密度、原 period 或两个嵌入。下文未假设高 double-pole block 满秩，没有省略顶部行或真实 E。

## 1. 已得到的正结论与范围

对 `18k+6<p≤24k+5`，置 `n=floor(p/6)`、`r=4k−n`。原公共因子在该 prime 的指数记为 ν。本文给出：

1. 已知低 physical-degree radical 上的真实 `pD mod p` 与 `pE mod p` 有显式的一维有限 Cauchy 公式，只需各内部多项式的最高 r+1 条 X 系数，不需构造大 Gram determinant
2. 把该真单极点层与未假设可逆的高 block 拼起来，得到一个**充分的、同时作用于完整 Z 和实际 U**的下一层公因子证书；只看低低 D 不足够
3. 当 `n=4k`、`k≥2` 时，两个 canonical terminal 方向使真实 D 和全部 E 都 p-integral，故在原 `p^ν` 之外，确有额外 `p²|Z/p^ν`、`p²|U/p^ν`

定义

    H_k = ∏_{p∈{24k+1,24k+5}, p为prime} p²，k≥2。

则 `F_k H_k|Z,U`。这是新证明的同一完整分子/分母公共因子，但 `log H_k=O(log(k+1))`，不改善 `300+2C_J` 的二次主系数。本文尚未证明在正长度 prime 段上该下一层有统一线性亏秩。

## 2. 合法的 canonical 坐标及已知低空间

对 K≥0、N=2K，记原 plus eigenpolynomial 为 `P_(K,j)`。其最高普通 `(v,t)` 次数 N 部分在坐标

    a_h=[v^(2h)t^(N−2h)]，0≤h≤K

中为上三角：列 j 只含 h≤j，对角为

    d_j binom(4K,2K−2j)，d_0=1，d_j=2^(2j−1) (j≥1)。

故有唯一 canonical `P̂_(K,h)`，最高普通齐次项仅为 `v^(2h)t^(N−2h)`。它只使用原列 j≤h，整个换基及其逆在 p>4k 时均 p-integral、determinant 为 p-unit。这里不是以大 λ 的数值大小判断 p-unit；上述对角 factorial 的所有 prime 都≤4k。

递推算子不增加 `wt(v)=1,wt(t)=2`，而 j≤h 的原列 angular difference≤2h，故

    deg_physical P̂_(K,h)≤4K−2h，
    |deg_X−deg_Y|≤2h。

令 B 为对 R=1+XY 取原 sparse boundary 代表的线性映射，定义实际 quotient

    f_h^+ = [B(P̂_(k,h))−P̂_(k,h)]/R，             0≤h≤k，
    f_h^- = [B(A_1 P̂_(k−1,h))−A_1P̂_(k−1,h)]/R，0≤h≤k−1，
    A_1=X²−Y²。

这一定义先乘 A_1，再取实际边界余式；所以自动保留原 minus 的额外 `λ(t²−1)A_(j−1)`，没有使用错误的 `g^-=A_1g^+`。

所有 f 每变量次数≤2k−1。更精确地

    deg_physical f_h^+≤4k−2h−2，
    deg_physical f_h^-≤4k−2h−4。                  (1)

原 `k≥2` 的全部 `2k+1` 个 corrections 独立，见已审 primitive-index 稿；k1 只有 plus 两列。这里以同一原基的 p-unit 换基工作，不改变其格的 p-local determinant。

取高坐标数

    a_+=r+1，a_-=max(0,r−1)，a=a_++a_-，

及低坐标

    L_+ = span{f_h^+:h≥r+1}，
    L_- = span{f_h^-:h≥max(0,r−1)}，L=L_+⊕L_-。

以下满维公式取k≥2。若 r=0，则 a=1、ν=dim L=2k；若 r≥1，则 a=2r、ν=2(k−r)+1。k1只有plus两列，故其r0情形ν=1。这正是原 F_k 的满 rank 指数。

由(1)，L 与整个相同 sector 的 D 配对都没有 double pole，且所有 E 本来都无 double pole。这是一个已知的**充分 radical**，没有把高 form 的真实 radical 等同于它。

## 3. 真实物理 single-pole residue

保留冻结稿的

    A(t)=w_++w_-t，
    W_1=Σ_(q=0)^4 u^q A_q(t)，A_0=A_4=A，
    W_2=(1+t)W_1，u=xy，t=XY。

记 `p=6n+e`，e∈{1,5}。在当前 prime 段，每个原物理单项分母小于2p。因此一个分母为 p 时，唯一可贡献的 residue 是 `u^(e−1)`，其 t 多项式对 E 是 A，对 D 是 `(1+t)A`。其它三个 u residue 不能给 p pole。

对于 `F=Σ F_ab X^aY^b`，对应选中 residue 的真实积分单项是

    F_ab / [(6a+e)(6b+e)]。

若 `[X^nY^n]F=0`，于是精确有

    p·Integral(F) mod p
      = Σ_(b≠n) (F_nb+F_bn)/[6(b−n)]。          (2)

这是 dxdy 的原 moment 分母直接推导，不把物理权换成 Dirichlet 权。这里所有 F 系数均 p-integral。必须使用上述 canonical 坐标中被杀 top coefficients **精确为0**的低空间；不能把此式直接用于任意模 p radical lift。若 double coefficient仅被p整除而非精确为0，`F_nn/p` 的下一 lift仍会贡献。对下文的 low-high、low-low 和 E，physical 支撑还保证提取的 b<n，所以分母 `b−n` 都是 p-unit。

实际配对为

    C(f,g)=pD(f,g) mod p，f,g∈L，
    K(f,h)=pD(f,h) mod p，f∈L，h∈H，
    e(f,b)=pE(f,b) mod p，f∈L，b为原全部boundary。

对 D，将(2)中的 F 取为 `(1+t)A(t)fg`。同 sector 的 fg 对称，故两行相等，可合为倍数2；不同 sector 的 D 严格为0。对 E，将 F 取为 `A(t)fb`。这些层仍全部在 F_p 上，与 sqrt3 的共轭选择无关。

## 4. 只需最高 r+1 条系数的有限 Cauchy 公式

置 m=2k−1，对任何实际 quotient f 定义

    q_s(f;Y)=[X^(m−s)]f(X,Y)，s≥0；q_s=0 (s<0)。

定义 Cauchy 泛函（出现的多项式都不含 Y^n）

    T_n(G)=Σ_b [Y^b]G /(b−n) ∈ F_p。

令 `w_0=w_+，w_1=w_++w_-，w_2=w_-`。若 f,g 同 sector，且至少 f∈L，则

    pD(f,g)
      = (1/3) T_n( Σ_(d=0)^2 w_d Y^d
                       Σ_(a+b=r+d−2) q_a(f)q_b(g) ) mod p。 (3)

内部和只取 a,b≥0；空和为0。这来自 `n=2m+2−r`，没有未写出的高 lift 修正。最大所需 strip 为 q_r。

对原边界 `b=X^(2j)`，1≤j≤k，记 `a_j=2j−2k+r−1`，则

    pE(f,X^(2j))
      = (1/6)T_n(w_+ q_(a_j)(f)+w_-Y q_(a_j+1)(f)) mod p。 (4)

因为未加 boundary 的 Y 方向次数≤2k<p/6，只有 X=n 一侧能出现 pole。`E(f,1)` 无 pole；交换 X,Y 后，plus 的 Y-boundary residue 等于(4)，minus 则等于其负数。

特别地，只有

    j≥k−floor(r/2)                                      (5)

的真实边界列可能在 e 中非零；其余列只是计算上已知为0，原完整顶部行仍全部保留。式(3)(4)给一套有限、精确、可以直接生成充分 common-factor 证书的 Cauchy 行；不用以近似 Mellin 权代替实际 E。

## 5. 保留所有顶部的完整共同因子引理

对原整 block 作上述 p-unit 内部 congruence，内部按 H,L 排列。把 ell_k/p² 的单位因子从底部除去。其 mod p 的底部为

    H rows: [0 | H_0 | 0]，
    L rows: [0 |  0  | 0]，

其中 `H_0=p²D_HH mod p` 是原真实 double-pole block，允许奇异。先从 ν 条 L 底行各除一个 p，记所得全矩阵为 M'。M' 仍整，并且**原全部 s 条顶部行原样留在 M' 中**。M' 底部 mod p 精确为

    V = [ 0 | H_0 | 0
          e |  K  | C ]。                              (6)

e,K,C 是(3)(4)的 raw 单极点层。对 U 同样除 ν 条低行后，对应矩阵为删去 e 列的

    V_U = [H_0 | 0
             K | C]。

令

    δ_exact = (a+ν)−rank_Fp V。                         (7)

则 full M' 的 rank≤s+rank V，且 rank V_U≤rank V，故同时得到

    p^(ν+δ_exact)|Z，p^(ν+δ_exact)|U。                 (8)

这是一条充分整除证书，不仅是约化 Schur 的必要条件。所有其它内部 determinant numerator primes 都仍留在 U 中。

若只使用更小的低层矩阵，令

    δ_low=ν−rank_Fp[e | C]。

把 V 投影到 boundary 与 low columns 后，核所在的 high-coordinate 空间至多 a 维，所以

    rank V≤a+rank[e | C]，δ_exact≥δ_low。                (9)

因此 `p^(ν+δ_low)` 同样同时整除 Z,U。整个推导不需要逆 H_0。若 H_0 奇异，其亏秩 η=a−rank H_0 还给 `δ_exact≥η`；不能未经核对把 η 与 δ_low 直接相加，但(6)(7)保留了二者真正的相互作用。

若 H_0 恰为单位 block，合法 Schur elimination 把 low-low 从 `pC` 改成 `pC−p²K H_0^−1 K^T`，low-boundary 的修正也多一个 p。因此在本层确实只剩 raw C,e。不过这是(6)的一个特例，不是本文的假设。

这些整除可在 Z_(p) 上作行消元提升，对 O_K 的 split/inert places同时成立；因为(6)的 residue 元都在 F_p，故是 rational integer p 的同时整除，不是单一 embedding 的结论。

## 6. 终端 n=4k：两条真实整行产生额外 p²

现在 r=0。取 terminal plus `f_k^+` 和 terminal minus `f_(k−1)^-`。由(1)

    deg_physical f_k^+≤2k−2，
    deg_physical f_(k−1)^-≤2k−2。

所以其每变量次数≤2k−2。与任一实际内部 f（每变量≤2k−1）相乘，再乘 W_2 中的 t 多项式（每变量最多加2），任一变量次数至多4k−1<n。与任一原边界（每变量≤2k）相乘，再乘 W_1 中的 t 多项式（每变量最多加1），也至多4k−1<n。

按选中 u residue 的原分母判断，两 terminal 的 **D 对全部内部列、E 对全部原边界列均 p-integral**；其余 u residues本来就不可能有 p pole。因此在(6)中，这两条低行连 K 也一并为0。k≥2时它们是原 p-unit 坐标基中的两个不同 sector 方向，故 `δ_exact≥2`，得到

    p^(ν+2)|Z,U，ν=2k。                              (10)

这直接证明 H_k，不依赖高 block 是否奇异或 w_- 是否为 p-unit。k1 的 minus correction为0，此时同一论证只给一条 terminal plus 的额外 p。

### 6.1 此端点的实际 Cauchy 配对也完全显式

Canonical top normalization和 angular/physical 支撑给

    q_0(f_h^+) = −Y^(2k−2h−1)，h<k；q_0(f_k^+)=0，
    q_0(f_h^-) = −Y^(2k−2h−3)，h<k−1；q_0(f_(k−1)^-)=0。

故在 r0 的 low basis 中，非terminal entries为

    C_+(h,h')=−w_- /[6(h+h')]，1≤h,h'≤k−1，
    C_-(h,h')=−w_- /[6(h+h'+2)]，0≤h,h'≤k−2。          (11)

所有 terminal 行列都为0。真实边界只有 j=k可能非零，而且

    e_+(h,X^(2k))=w_- /[12(k+h)]，h<k，
    e_-(h,X^(2k))=w_- /[12(k+h+1)]，h<k−1，            (12)

terminal 两行仍为0。若 p∤w_-，两个 Cauchy 方阵均 p-unit：其 Cauchy determinant 的差值和分母只用绝对值≤2k的非零整数。这也精确显示(11)(12)所给的低层共同 radical就是这两个方向。这里只为说明精确 pairings 的结构，没有计算大 determinant。

## 7. 为何不能删去真实 E

一个固定的最小 proof check 足以展示危险。取 k2、p43、n7、r1。在 canonical low plus 空间唯一方向 h2 上，

    f_2^+ = 5X²/2 −45XY/14 +5Y²/2 +45/28。

它的 raw 低低层为 `pD(f_2^+,f_2^+)=0 mod43`，但真实原边界给

    pE(f_2^+,X^4)=13 mod43。

这里 X^4=x^24 是 k2 的最高原边界，不是一个删减后的边界。故仅依据低低 D 的零行便宣布额外公共 p 因子会漏掉真实 boundary。这个例子只否定该不足的证书，未声称完整 determinant 在此没有其它公因子。

## 8. 完整费用与核查

在原公共 F 之外，本文无条件追加 H_k，因此可在同一准确 quotient 中写

    b = [Z/(F_kH_k)] / [C_k·U/(F_kH_k)]。

两个嵌入对应的 denominator upper 再减 `2log H_k=O(log k)`，二次主项仍为 `300+2C_J`。此处以原高prime稿作算术基线；同一真实D的独立whole-wedge高度改善可另行叠加（见 trial-span/wedge-norm 与 wedge-height 的相应稿），不是重复约去同一p因子。高 H_0 的 singular 情况已由(6)(7)保留；不以 anti 主对角的未经证明非零替代它。其它 potential high Smith 及正长度带的二次改善仍未解决。

`check_actual_second_pole_layer.py` 只在core3作固定k2的proof checks：p53端点两terminal对全部五个内部列和全部边界的真实 p-integrality；p43的真实 moment和Cauchy strip公式逐项比较；以及上述E非零例。检查全部通过，见 `ACTUAL_SECOND_POLE_LAYER_CHECKS.json`。没有 prime sweep、没有大矩阵、没有 determinant 计算。冻结源文件均未改动。
