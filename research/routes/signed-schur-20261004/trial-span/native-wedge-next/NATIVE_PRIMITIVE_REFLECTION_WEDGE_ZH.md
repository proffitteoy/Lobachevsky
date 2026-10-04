# Native α=1/6：逐列 scalar 提尽后的真 whole-wedge 反射指数

2026-10-04。本文处理实际 native 族自身，不改变冻结文件，不沿用旧格的 Smith 结论。所有反射均在完整多项式上证明，再经真实边界与 quotient 映射传到 Z/U；没有 prime、rank 或 determinant 扫描。

## 0. 主结论和计费范围

对 plus 取 M=2k，对 minus 取 M=2k−2 后乘 A1=X²−Y²。先用精确的 2/3 分母清除量整化每列，再除去该trial多项式整列的**全部** scalar content。所得 primitive 列格记为 L。

仅使用 M<p<2M 内的角反射，就可构造更大的整数多项式格 L^♯，满足

    [L^♯:L] = I_k,
    log I_k = (167/231) k² + o(k²).

这里每一被用到的列在目标 p 处原本就无 scalar p，故 I_k 完全是逐列 content 之外的新 wedge index。实际整辅助数满足

    Z_prim = I_k² Z_♯,
    U_prim = I_k² U_♯,
    b = Z_prim/(C_k U_prim) = Z_♯/(C_k U_♯).

Z_♯、U_♯仍在原数域整数环，故二次域 Norm 的真实预算收益为

    4 log I_k = (668/231) k² + o(k²) = 2.8917748917… k² + o(k²).

本指数不是最优饱和指数，只是显式、全阶、可同时提取的下界。p≤M 的同一恒等式延伸另见 `NATIVE_SUB_N_REFLECTION_EXTENSION_ZH.md`，不混入上述主定理。

## 1. 记号与所需的最小条件

置 α=1/6、v=X−Y、t=XY，l 为偶整数，0≤l≤M，定义

    C_l(v,t)=(1−t)^l Legendre_l(v/(1−t)),
    P_(M,l)=C_l(v,t) J_(M−l)^(2l+1,α−1)(2t−1).

p≥5 为素数。事实上以下局部定理不需要 p>M；只需

    (p−1)/2 < l < p,  l≤M,
    l′=p−1−l,  d=l−l′=2l−p+1,
    m=M−l≥0,  m_L=m+d=M−p+1+l < p.                 (1)

此时 l′、d 均为非负偶整数，d>0，且 l′<l≤M。两个 Jacobi 次数 m、m_L 都小于 p，所以其系数对参数的二项式公式可在 Z_(p) 中直接约化。

记

    h_p=(p−1)/6             (p≡1 mod6),
    h_p=(5p−1)/6            (p≡5 mod6).

h_p 是区间 [0,p−1] 内 α+h_p≡0 modp 的唯一整数。

## 2. 两条完整多项式恒等式

### 2.1 角反射

当 0≤l<p 时，超几何有限式为

    Legendre_l(1−2u)=Σ_r [(-l)_r(l+1)_r/(r!)²] u^r.

令 l′=p−1−l。模 p 后两上参数互换，因为 −l′≡l+1，l′+1≡−l。所有 r<p 的分母都是 unit，r>l′ 的系数含 p。因此

    Legendre_l(z) ≡ Legendre_l′(z) (modp),
    C_l(v,t) ≡ (1−t)^d C_l′(v,t) (modp).           (2)

这不是只比较某条 strip。

### 2.2 径向负整数参数恒等式

对任意 m,d≥0，有特征零多项式恒等式

    J_(m+d)^(-d,α−1)(2t−1)
      = [(α+m)_d/(m+1)_d] (t−1)^d
        J_m^(d,α−1)(2t−1).                         (3)

可直接从 Bernstein 展开证明：左侧第 r 项含

    binom(m,r) binom(m+d+α−1,m+d−r),

只在 0≤r≤m 非零。提出 (t−1)^d 后，与右側 Jacobi 的第 r 项之比恒为 (α+m)_d/(m+1)_d。该证明是参数多项式恒等式，不在模 p 的 0/0 表达式上约分。

本族参数满足

    2l+1 = p+d,
    2l′+1 = p−d.

由 m_L<p，约化参数合法；而 d 为偶数，(t−1)^d=(1−t)^d。结合 (2)(3) 得到完整反射

    P_(M,l′) ≡ c_(m,d) P_(M,l) (modp),
    c_(m,d)=(α+m)_d/(m+1)_d.                       (4)

(4) 对所有满足 (1) 的 pair 成立，哪怕 c 含 p。

## 3. Unit 区间、逐列 primitive，以及为何不是 scalar 重复

由于 0≤m<m_L<p，(m+1)_d 为 p-unit。分子中只有在

    m≤h_p<m_L

时才出现 p。因此

    c_(m,d)∈Z_(p)^×  ⇔  m_L≤h_p 或 m>h_p.         (5)

第二个分支不能漏掉：此时 φ_m=(α)_m/m! 与 φ_(m_L) 都含恰一个 p，但显式区间乘积 c_(m,d) 仍是 unit。本文始终用 (3) 的显式乘积约化，不把 φ 的模 p 值写成 0/0。

高角列在 p 处一定 primitive。其径向在 t=1 的值是

    J_m^(2l+1,α−1)(1)
      =binom(m+2l+1,m)
      =binom(p+m_L,m)
      ≡binom(m_L,m) ≠0 (modp).                     (6)

故径向没有 scalar p；C_l 也没有 scalar p，因为 C_l(1,0)=Legendre_l(1)=1。Z_(p)[v,t] 的 Gauss content 乘法说明它们的乘积 P_(M,l) 非零模 p。若 (5) 成立，则 (4) 又使低角列同样非零模 p。

(v²,t)→((X−Y)²,XY) 的代入模 p 仍单射（p>2 时等价于用对称变量 X²+Y² 与 XY 的三角变换）；因此上述 primitive 判定对实际 XY 多项式不变。minus 再乘首一 A1 同样不改变 content。

令 a_l P_(M,l)=F_l 是把 2/3 分母清除、再把所有 scalar content 除尽后的整数列。因 (5) 中两列在 p 处原本就 primitive，a_l 与 a_l′ 都是 p-unit。于是

    F_l′ ≡ u F_l (modp),  u=(a_l′/a_l)c_(m,d)∈F_p^×.             (7)

这是在全部 scalar 提取之后仍存在的非平凡两列关系。它不能计入既有 scalar 因子，也没有从已被 scalar 除掉的零列再取一次收益。

作为另一个核对，scalar 定理中的两个余数正好交换：

    (m+2l+1) modp = m_L,
    (m_L+2l′+1) modp = m.

当 m,m_L 同在 h_p 一侧时，两列的 scalar 判据都为0。straddle 分支恰是低列 scalar p，本文明确排除。

## 4. 一个 pair 给一层真正的整数格指数

选整数 A≡u modp。由 (7)，

    G_l′=(F_l′−A F_l)/p

是整数多项式。用 G_l′ 替换 F_l′，保留 F_l，得到包含原两列格的新格，指数恰为 p，因为换基行列式为 1/p。

同一 p 的 pairs 互不相交：高角 l>(p−1)/2，低角 l′<(p−1)/2，且反射为 involution。若本 sector 有 R_M(p) 个合法 pairs，可同时提取 p^(R_M(p))。所有列在特征零独立，故指数恰为此值，而不是仅有形式上的行列式除数。

对不同 p 的局部扩张取和。各扩张商是 p-primary，故存在一个全局整数多项式格 L^♯，并且

    [L^♯:L]=∏_p p^(R_(2k)(p)+R_(2k−2)(p)).         (8)

这也给出全prime兼容性：不必假设对某个 p 作的 shear 会原样保留其他 p 的配对公式；局部化后其他 prime 的分母都是 unit，或者直接用各 p-primary 扩张的和即可。

## 5. 真实 correction、Z/U 平方、数域与高带相容性

边界映射 B 是模 1+XY 的实际整数余项：单项式 X^aY^b 化为 (−1)^min(a,b) X^(a−min)Y^(b−min)。所以

    F↦g=B(F)−F,  F↦q=g/(1+XY)

均为整数多项式之间的线性映射。minus 先乘 A1 后应用同一映射。因此每一新的 G 列仍给真实的整数 correction 和 quotient，不是只给一条原始 residue。

原 moment clearer 的整性只依赖允许的 monomial exponent 范围与整数系数。上述线性组合不增 degree，故原 top row clearers 与 ell_k 全部继续适用。若 T 是新内部基对旧 primitive 基的有理换基矩阵，det T=±I_k^(−1)，则精确地

    D_♯=T^t D_prim T,
    Γ_♯=diag(I,T)^t Γ_prim diag(I,T).

故使用完全相同的 top/bottom clearers 后，Z、U 都各除 I_k²。该论证没有要求任何特征 p 的 eigenvalue λ 为 unit，也没有要求某个 Schur、H0、R 或 lift block 可逆。特征零 correction 注入性由既有 native boundary-recovery 身份保证；其中 λ≠0 即可。M=0 的零 minus correction 须按既有约定删除，对渐近不影响。

数域取原二次域 Q(√3)。Z_♯、U_♯继续在 Z[√3]；每个 rational p² 是该环中的共同整数因子。无论 p 在该域 split 或 inert，都有

    Norm(p²)=p⁴.

因此 Norm 收益是 4 log I_k，而非2 log I_k。结论同时适用于两个实嵌入，不依赖密度参数的符号或某个高 λ 的模 p 可逆性。

本稿使用的 p<4k，原自伴高带 p>18k+6 与之不交。因此高带 certificate 在此换基下仍是局部 unit 换基；可与已证高带因子相乘。对任何有重叠 prime 支撑的其他 certificate，仍须另作联合证明，不自动把指数相加。

## 6. M<p<2M 的精确计数

对 p≥5、M<p<2M，条件 l<p 和 m_L<p 自动成立。记

    L_p=floor((p−1)/4),
    R_M^lo(p)=max(0, floor(min(M,h_p−M+p−1)/2)−L_p),
    R_M^hi(p)=max(0, floor(min(M,M−h_p−1)/2)−L_p).

前式数 m_L≤h_p 的 pairs，后式数 m>h_p 的 pairs。两支互不相交，故 R_M=R_M^lo+R_M^hi。M=2k 与2k−2的差只改 O(1) 个 pairs，端点小区间也仅改 o(k²) 的 log index。

写 x=p/k；两sector在主项均给如下每sector pair 数：

p≡1 mod6：

    k(1−x/3)+O(1),          2<x<3,
    k(x/3−1)+O(1),          3<x<24/7,
    k(1−x/4)+O(1),          24/7<x<4.

p≡5 mod6：

    k(2x/3−1)+O(1),         2<x<24/11,
    k(1−x/4)+O(1),          24/11<x<4.

其他区间为0。这些计数来自精确偶整数区间，不是从有限 k 的 rank 采样猜出。

用模6素数定理 Σ_(p≤y,p≡a mod6) logp = y/2+o(y)。两个 sector 的2倍与每类素数密度1/2抵消，所以

    C_(1)=∫_2^3(1−x/3)dx
         +∫_3^(24/7)(x/3−1)dx
         +∫_(24/7)^4(1−x/4)dx
         =1/6+1/14=5/21,

    C_(5)=∫_2^(24/11)(2x/3−1)dx
         +∫_(24/11)^4(1−x/4)dx
         =16/33,

    C_wedge=C_(1)+C_(5)=167/231.

若只保留两 φ 各自为unit的旧较弱分支，会漏掉1/6，得到257/462；其原积分本身无误。

## 7. 固定检查与尚未声称的结论

`check_native_wedge.py` 只检查预先指定的有限反射恒等式、primitive整数shear、实际边界与quotient可整除性及上述有理积分；没有 prime、rank 或determinant扫描。它另含p≤M的两条固定检查，属于附篇的交叉核验。

本文不声称 L^♯ 已饱和，不声称解决全预算，也不把真新收益抵消到另一个辅助数上。以原 native 安全upper 341.9304278562947为起点，若与独立已证 scalar主项

    C_odd=2+8π/(3√3)−log432

一起使用，则仅本主定理给出的更新为

    341.9304278562947−4C_odd−668/231
      =335.965162098998… .

这是同一个 native 辅助数的合法改进，仍高于旧族318.111548，远未建立最终正预算。
