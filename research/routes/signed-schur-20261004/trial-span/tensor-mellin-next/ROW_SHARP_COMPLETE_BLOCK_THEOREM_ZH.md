# 两层整数 tensor 的逐行 all-prime 清整与真实共同因子

2026-10-04。对象严格是相邻目录 tensor-jacobi-next 的整数 shifted-Legendre 两层族及同一个完整 Schur scalar。保留所有 2k+1 条原顶部、d=2k−3 条非零 mixed corrections、实际 D 的全部 numerator primes 和 K=Q(sqrt3) 两个嵌入。本稿不改变内部格，不使用 prime/rank 扫描。

## 1. 完整逐行定理

每条内部列标作 j=(a,b)，其中 a,b≥1、a+b∈{k,k−1}，令 d_j=max(a,b)。取

    P_j=L_a(u)L_b(v),  u=x^12, v=y^12,
    g_j=B(P_j)−P_j,  L_n=P_n(2u−1),
    R=1+(xy)^6,  Q_±=1∓sqrt3(xy)+(xy)^2.

Laurent trace 不增加逐变量次数，故 deg_x g_j,deg_y g_j≤12d_j，且 R|g_j。对于原全部 boundary B、任意内部列 i，E[j,B] 与 D[j,i] 的每个多项式积分单项式分母 AB 满足

    A,B≤U_j:=12(k+d_j)+5,
    A+B≤S:=24k+10.                                      (1)

因此以下不是上界猜测，而是逐 prime 的完整清整：

    ell_j=D_(12(k+d_j)+5) D_(12k+5),
    ell_j E[j,B], ell_j D[j,i] ∈ O_K,
    D_N=lcm(1,…,N).                                     (2)

令 L=diag(ell_j)，沿用任何已经合法证明的原顶部行 clearer c_b，C=∏_b c_b。则

    M=diag((c_b),L) [ B0 E^T ; E D ] ∈ Mat_(s+d)(O_K),
    Z=det M, U=det(LD), b=Z/(C U).                       (3)

所有顶部、bottom-to-top E、top-to-bottom E^T、D 和每个 higher p-adic lift 均保留。

## 2. (1) 的无遗漏 degree 核对

g_j/R 每变量 degree≤12d_j−6；R/Q_± 每变量 degree=4。所以 g_j/Q_± 是整系数代数多项式，逐变量 degree≤12d_j−2。乘 source shift (xy)^a，a∈{0,6}，再乘 boundary（每变量≤12k），所得 E integrand 每变量≤12(d_j+k)+4，积分后得到 A,B≤U_j。D 的另一 correction 每变量≤12(k−1)，其实际界更小；使用同一个 U_j 安全。

总次数方面，g 每个 (u,v) total degree≤k，即 (x,y) total degree≤12k。除 Q 降 total degree 4，再乘 shift 增至多12，故每个 E/D integrand total degree≤24k+8，积分后 A+B≤24k+10。

对任意 prime p，设 v_p(A)≥v_p(B)。第一指数由 max(A,B)≤U_j 控制，第二指数由 min(A,B)≤S/2 控制；故

    AB | D_(U_j) D_floor(S/2).

这包括 p=2,3、任意 prime powers，以及 K 中 split/inert/ramified 情形。没有把仅仅 rational residue 的整性当成全 prime 整性。

## 3. 精确二次费用与高带解释

两个 shell 上

    Σ_j d_j = (3/2)k²+O(k),   d=2k−3.

由 log D_n=ψ(n)=n+o(n)，且本稿所有 n∈[12k+O(1),24k+O(1)]，误差在该区间一致为 o(k)，得到

    Σ_j log ell_j = 66k²+o(k²).                         (4)

原 uniform ell=D_(24k+10)D_(12k+5) 的费用为72k²+o(k²)。于是完整两嵌入 denominator upper 中严格节省12k²：

    log Norm den(b) ≤ 2 log C +132k²
                       +log|Norm det D|+o(k²).          (5)

若原顶部仍用 log C=60k²，则为 252+16G/π；若另经独立证明将顶部改成 log C=54k²，则为240+16G/π≈244.664974464。这里不替代顶部证明。

等价地，对原 uniform 完整 numerator Z_old 与 U_old，精确有

    F=∏_j ell/ell_j,
    Z_old=F Z, U_old=F U,
    log F=6k²+o(k²).                                   (6)

这给同一个实际 Z_old/U_old 的真实共同因子，不是内部格 index。高带的第一 p 层可直接看出：若 p>12k+5，且12(k+d_j)+5<p，该整个 bottom row 在实际 E,D 中 p-integral，uniform ell 却含 p，所以整条完整 bottom row 可提 p。计数主项为(4 floor(p/12)−6k)_+，在18k至24k积分给6k²。

(4)、(6)和该高带计数是同一机制，只能扣一次。所有未知 det D numerator primes仍保留。

## 4. 可复现范围

全阶结论由上述逐prime与degree证明承担，不依赖checker。`python check_row_sharp.py` 仅用Python标准库，在脚本同目录写出`ROW_SHARP_EXACT_CHECKS.json`；固定核k2、k4的真实整数correction/quotient degree和四个包含prime powers的整数LCM例，无prime扫描、rank或determinant计算。文件不含运行绝对路径、外部输入或网络依赖。
