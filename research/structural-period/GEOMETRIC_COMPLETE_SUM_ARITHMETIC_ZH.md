# 正几何族完整代数和的移动素数层、Frobenius 首系数与导子 kernel

相关：[完整代数和素数层](GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md)、[独立审定](GEOMETRIC_COMPLETE_SUM_ARITHMETIC_REVIEW_ZH.md)，前置[正几何族非零](CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md)。

2026-09-30。阶段新稿，已通过独立核验，见 GEOMETRIC_COMPLETE_SUM_ARITHMETIC_REVIEW_ZH.md。一般独立性猜想仍未证明。

## 0. 本稿实际结果

使用最小角频率 L=M/gcd(M,2)，m=Ln，0≤t≤2n，原正族 H_L^{2n} 的完整代数余项 A_{n,t,a}。以下不只逐项估值：它识别完整和及任意固定关系方向的 p^{-2} 首层，并给一个完整 p^{-1} 残余公式。

对 p>2n、p²>2Ln+2、p∤2M 的移动素数，令 h=⌊Ln/p⌋，u=Ln−hp。定义固定次数的小和

μ_j(X)=∫_Δ(u²+Xuv+v²)^j du dv，
S_h(X)=Σ_{j=0}^{h−1}μ_j(X)，S₀=0，
B_h(q)=Σ_{a∈I_M}q_aν_a S_h(X_a)，
X_a=ζ_M^a+ζ_M^{-a}，ν_a=(ζ_M^a−ζ_M^{-a})/(ζ_M−ζ_M^{-1}).

当 u≥t 时，原完整辅助数 a_{n,t}(q)=−Σq_aν_a A_{n,t,a} 满足

**p²a_{n,t}(q) ≡ b_{n,t}ν_p σ_p(B_h(q)) mod p。**      (Top)

因此 B_h(q)≠0 时，除依 M,q 的固定有限坏素数外，每个 p 上素理想的真实赋值恰为 −2；B_h(q)=0 时这一整层确实消去。这是求和后的等式，不是粗 Lcm 上界。

所有 prefix kernels 可精确分类。若 odd 字符 χ mod M 由导子 f 的 primitive χ* 诱导，置

R_f=∏_{p|M,p∤f}p，d_χ=M/(f R_f).

则 ker(B₁,…,B_H) 的复化恰由 d_χ>H 的 odd 字符张成。取 H=⌈L/2⌉−1，除 M 是2幂时 χ_{−4} 方向外，kernel 为0；该例外方向的原 Clausen 组合为正的 Catalan 倍数，不可能是目标关系。

这给真实分母下层与真正方向 gcd 分层，尚不是完整有限处净量。p≤2n、固定坏素数以及部分 p^{-1} 抵消仍未全部解决。

## 1. 原文接口：采用实际 Frobenius 提取，不挪用 integrality 定理

已读一手文献：

- C. Krattenthaler–T. Rivoal, Multivariate p-adic formal congruences and integrality of Taylor coefficients of mirror maps, arXiv:0804.3049v3；作者稿 https://rivoal.perso.math.cnrs.fr/articles/mirrormult.pdf ，§1.1 Theorem1。
- É. Delaygue, Arithmetic properties of Apéry-like numbers, arXiv:1310.4131，§1的 factorial-ratio/Lucas 条件和 Theorems1–2，https://arxiv.org/pdf/1310.4131 。

已审读以上一手全文。前者的正式同余要求 A,g 已经取值 Z_p，并满足所有阶的商同余；后者也要求相应整值/Lucas及递推条件。这里 simplex moments 确有 p^{-2} 项，不能把它们直接当成满足前提的整值 A。下面先独立证明可适用的首阶 Cartier–Frobenius 公式；不声称已经获得这些论文的全阶 supercongruence。

## 2. 为什么完整 A 的双极首层只有径向贡献

记 b_n=binom(2n,n)/4^n。冻结稿的完整 z,w 展开给

A_{n,0,a}=−b_n Σ_{j=0}^{m−1}μ_j(X_a)+N_{n,a}.           (Split)

N_{n,a} 是全部非对角频率配对的完整弦积分和。每项频率分母为 2L(n−j)，0≤j<n；p>2n 且 p∤2L 时它们是 p 单位。弦多项式次数≤2Ln−1，其积分只含 j+1 的一维分母；p²>2Ln+2 保证

v_𝔭(N_{n,a})≥−1.

Euler–Stokes 的完整高极点公式是

A_{n,t,a}=(-1)^t binom(m,t)A_{n,0,a}+Σ_{k=1}^tγ_{t,k}B_{n,k,a}.

由于 t<p，γ 的分母 2k binom(t,k) 是 p 单位。α_a=2−X_a 在 p∤M 时为局部单位；每个 B 也是一次多项式积分，故 v_𝔭(B)≥−1。因此所有非径向项和全部边界项都不能修改 p^{-2} 首层。端点除法先作用于完整 F_n，保持其多项式性，不把单独发散 monomial 分开。

## 3. simplex moments 的精确 Cartier 首层

对 a,b≥0，a+b+2<p²，

∫_Δ u^a v^b du dv=a!b!/(a+b+2)!.

其 p 赋值至少−2。达到−2只可能 a≡b≡−1 mod p；其余项乘 p² 后模 p 为零。

写 a=ip−1、b=jp−1（i,j≥1、i+j<p）。Wilson 分块直接给

**p² (ip−1)!(jp−1)!/((i+j)p)! ≡ (i−1)!(j−1)!/(i+j)! mod p。** (Beta)

这里不能省掉 denominator 的最后一个 p 因子。由此 μ_k 的双极首层只出现在 k=hp−1。

设 Q_X=u²+Xuv+v²。在特征 p 下

Q_X^{hp−1}=Q_X^{p−1}(Q_{X^p}(u^p,v^p))^{h−1}.

Q_X^{p−1} 中仅 u^{p−1}v^{p−1} 可贡献所需 residue class，其系数为

C_p(X)=(X²−4)^{(p−1)/2}，等式在 F_p[X] 中。

可先令 X=Z+Z^{-1}，用 binom(p−1,j)≡(−1)^j 得系数 (Z^p−Z^{-p})/(Z−Z^{-1})，再用 Frobenius 化为上式。于是

p² μ_{hp−1}(X) ≡ C_p(X)μ_{h−1}(X^p) mod p，

并且完整求和后

**p² Σ_{j=0}^{m−1}μ_j(X) ≡ C_p(X)S_{⌊m/p⌋}(X^p) mod p。** (Cartier)

右边的小和次数≤⌊L/2⌋−1，与 n 无关；其有理分母可统一列入依 M 的固定坏素数集。

## 4. 完整关系方向的 Frobenius 首系数

对 p∤2M，K 在 p 不分歧。每个素理想处均有

ν_a C_p(X_a)≡ν_{ap}=ν_p σ_p(ν_a) (mod 𝔭)，
μ_j(X_a^p)=σ_p μ_j(X_a) mod p.

这里 σ_p 是圆分 Frobenius；所有式子作用于明确定义的代数数，没有共轭任何未知 period 关系。

由 (Split)、(Cartier) 和外部负号 a(q)=−ΣqνA，得到

p² a_{n,t}(q) ≡ b_{n,t}ν_p σ_p(B_h(q)) mod p。          (Top-all)

此式对全部 t<p 成立；当 u<t 时 binom(m,t) 含一个 p 因子，右边自动0。

当 u≥t，Lucas 给 binom(m,t)≡binom(u,t)≠0，且 p>2n 使 binom(2n,n)非零。ν_p 也是局部单位。因此若 B_h(q)≠0，排掉它的固定 denominator/norm 坏素数后，有

**v_𝔭(a_{n,t}(q))=−2，对每个 𝔭|p。**                 (Exact−2)

若 B_h(q)=0，则 v_𝔭(a)≥−1，是该完整关系方向真实的首层 gcd 收益。逐坐标 S_h>0 只能保证坐标不消，不能替代此处 B_h(q) 的检验。

## 5. 固定有限代数映射的共同 kernel

S_h 的次数恰 h−1，首系数为 ((h−1)!)²/(2h)!≠0。因此

ker(B₁,…,B_H)=ker(C₁,…,C_H)，
C_j(q)=Σ_a q_aν_{ja}.

这是 sin(θ)P(2cosθ) 的三角 Chebyshev 变换，最高频率系数非零。

把 q 扩成 Z/MZ 上的 odd 函数 Q_q：在单位上 Q_q(a)=q_a、Q_q(−a)=−q_a，非单位上为0。则

Σ_{a modM}Q_q(a)ζ^{ja}=(ζ−ζ^{-1})C_j(q).

Galois 作用使 C_j=0 等价于其全部单位倍频率同时为零。这里只处理有限代数 Fourier 变换，是合法的代数共轭。

### 5.1 精确导子阈值引理

取 odd 字符 χ mod M，primitive 导子为 f，记 R_f=∏_{p|M,p∤f}p。用 Möbius 排除 f 外素因子，完整 Gauss 和为

G_M(χ,j)=τ(χ*) Σ_{d|R_f,,M/(df)|j}
 μ(d)χ*(d)·M/(df)·barχ*(jdf/M).                      (Gauss)

逐素数读此式：p|f 时非零要求 v_p(j)=v_p(M)−v_p(f)；p∤f 时要求 v_p(j)≥v_p(M)−1。因此非零必有 d_χ|j，其中

d_χ=M/(fR_f).

而在 j=d_χ，只有 d=R_f 的项存活，故

G_M(χ,d_χ)=μ(R_f)χ*(R_f)d_χ τ(χ*)≠0.

单位倍 j 上，不同 χ 由字符正交分离。因此

**ker(B₁,…,B_H)⊗C=span{odd χ mod M:d_χ>H}。**        (Kernel)

有理 kernel 是其中的 Q-Galois 稳定子空间。特别某个 q 的最早非零 B_h 出现在其 multiplicative-character 支撑中最小的 d_χ；不同字符不能在该完整 K 值的所有嵌入中混消。

### 5.2 最高移动层的唯一普遍例外

M 非2幂时，任意 odd primitive 导子 f 的 fR_f≥3（M奇），或≥6（M偶）；偶 primitive 导子若含2，则至少含4。这给 d_χ≤L/3。

M=2^e 时，odd primitive 导子至少4；唯一导子4字符 χ_{−4} 有 d_χ=M/4=L/2，其余导子≥8，故 d_χ≤L/4。

所以取 H=⌈L/2⌉−1：非2幂时 kernel=0；2幂时只有 χ_{−4} 方向（含 M=4 的全一维情形）。

该例外本身不是可能的 period 关系：令 d=M/4，逐项 Fourier 级数和 primitive Gauss 和给

Σ_{a∈I_M}χ_{−4}(a)Cl₂(2πa/M)=G/d>0，

G=Σ_{j≥0}(−1)^j/(2j+1)² 是 Catalan 常数。此处只用 G 正，不用其无理性。

## 6. 真正出现的移动素数区间及 norm 成本

对固定 h≥1，满足 h=⌊Ln/p⌋、p>2n、u≥t 的素数准确位于

max(2n,Ln/(h+1))<p≤(Ln−t)/h。                       (Interval)

取 t=⌊κn⌋，其归一化长度为

ℓ_h(κ)=max(0,(L−κ)/h−max(2,L/(h+1))).

若 B_h(q)≠0 且 ℓ_h(κ)>0，由素数定理、(Exact−2) 得真实分母理想的下界

log N d(a_{n,t}(q)) ≥ 2[K:Q]ℓ_h(κ)n+o(n).

多个互不相交 h 区间可相加。这是有限处不可消去的真实成本，不是仅因上界大而宣称失败。

κ<2、M 非2幂且 L≥5 时，最早非零 h≤L/3 总有 ℓ_h(κ)>0。2幂 M≥8 时，除 χ_{−4} 外最早 h≤L/4，同样有正区间。M=3,4,6 的目标集合只有一个正值，本身无非零有理关系。

κ=2 的边界必须保留：M=8、12 的某些最大 h 区间长度为0，不能用 κ<2 结论直接取极限声称同一正下界。更小角频率亦可能需要 p≤2n 或下一层。

## 7. carry 区域 u<t 的完整 p^{-1} 残余公式

这一节给实际下一层，尚未证明它统一非零或统一消去。设 m=hp+u、0≤u<t<p，D_{t,u}=(t−u)binom(t,u)。直接逐因子展开给

binom(m,t)/p ≡ h(−1)^{t−u−1}/D_{t,u} mod p，
γ_{t,k}≡0（k≤u），
γ_{t,k}≡binom(k−1,u)/(2D_{t,u})（k>u）。

令完整弦多项式 F_a(v)=H_L(1+(c_a−1)v,s_av)^{2n}，g_a(v)=α_a v(1−v)。定义一维 Cartier 积分泛函

𝒞_p(P)=Σ_{j≥1}[v^{jp−1}]P(v)/j mod p.

只要 degP+1<p²，就有 p∫₀¹P(v)dv≡𝒞_p(P)。所有下式先用端点消失化为多项式，才取系数。则

**p A_{n,t,a} ≡ 1/(2D_{t,u})·{
2h(−1)^u b_n C_p(X_a)S_h(X_a^p)
+𝒞_p(F_a(v)Σ_{k=u+1}^t binom(k−1,u)g_a(v)^{-k})} mod p。** (Next)

非径向 N_{n,a} 此时乘外部含 p 的 binomial 后，确不贡献此层；(Next) 已包含全部边界求和。对任意 q 再乘 −q_aν_a 求和，即为完整辅助数的 p^{-1} 首系数。

该式是全参数有限系数同余，不靠 prime 扫描。尚缺的是右侧完整 Cartier 多项式和与第一项之间的统一 gcd/非零判别；不能只看某一 B_{n,k} 来判断。

## 8. 明确剩余接口

本稿完成 p>2n 层的真实双分母判别、任意方向固定 kernel 和一块真实单分母公式。它没有得到全部有限素理想净量：

- p≤2n 时频率分母、binomial carries 和更高 p^e 层同时进入；
- 顶点坏素数及2处仍可能有随 n 线性成本，不能从当前好素数层删除；
- (Next) 的完整和可能有新共同因子，尚未证明；
- 必须把这些有限处结果与同一辅助数的所有实嵌入预算合并，不能共轭未知 period 关系消去其它嵌入主项。

新可执行任务是对 (Next) 及 p≤2n 层建立相容的 Cartier/Dwork 递推，而不是把已有的整值超同余定理直接套在未整值 moments 上。当前得到的真实分母下界也可能说明某些参数窗口无净量优势；尚未对整个族给出此类结论。
