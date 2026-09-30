# 同一本原 Hermite 权重的完整大素数双层与单层入口

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。独立新稿，已通过独立审读，见 [PRIMITIVE_LARGE_PRIME_PROFILE_REVIEW_ZH.md](PRIMITIVE_LARGE_PRIME_PROFILE_REVIEW_ZH.md)。对象严格为已审截断 log 构造的唯一 P_n、Q_n=1+𝒟(P_n)=W^nS_n 及其实际次数齐次化；不借用 H_L^{2n} 族的密度结论。

## 0. 可立即使用的结果

全文固定 n≥1、整数方向 q∈Z^{I_M}；有理方向先清去一个与 n 无关的固定分母。实际 Q_n=W^nS_n 给 m≥(R+1)n≥2n，因此最终条件 p²>2m+2 自动包含系数 lift 所需 p²>2n。

对 p∤2T、p²>2m+2（deg Q_n=2m），给出同一 raw A 的完整模 p² 有限算法。系数只从一个显式截断 log 加首一取余取得；双层首项由一次 Cartier 弦提取与径向矩相加。首项消失后，下一层由同一算法精确决定，不默认为非零。

这些公式尚不证明实际单层密度有极限，也不证明所有有界 n/p 区间仅由有限固定代数零测试决定。与已审共同格 2T L_{2m}² 完全一致：最多双层，没有第三层。

## 1. P_n 的精确局部 lift

令 T=lcm(M,2)、f=f_M，原首一 Hermite 模为

𝒯_n(X)=f(X)^{2n+1}(X²−4)^n。

定义算子 Sym 将 Laurent 式按 z↦z^{-1} 平均后写为 X=z+z^{-1} 的多项式；Rem_n 是除以 𝒯_n 的首一余式。已审截断 log 公式直接给

pP_n = Rem_n Sym [−z/(T(z²−1)) Σ_{j=1}^{2n} (−1)^{j+1}(p/j)(z^T−1)^j]。 (Lift)

在 p²>2n 时，所有 p/j 都 p 整：j=ep 时 p/j=1/e，其他 j 时为 p·j^{-1}。故 (Lift) 可以原样在 Z_(p)/p² 中计算，无需给 n 依赖分母求逆。首一取余与模 p² 约化交换。

置 Θ=pP_n mod p²，Θ₀=Θ mod p。特别地

Θ₀=Rem_n Sym [−z/(T(z²−1)) Σ_{e=1}^{floor(2n/p)} (−1)^{e+1}(z^{Tp}−1)^e/e] mod p。 (Jet0)

每个分子均被 z²−1 整除；故除法不是在节点处作非法求逆。

临时未取余多项式 Π₀ 满足 𝒟(Π₀)=0：临时 Q 的显式整 Laurent 式已给 p𝒟(tilde P_n)≡0。因此

Π₀ ∈ (4−X²)^((p−1)/2) F_p[X^p]。 (KernelD)

证明：在 X=±2，微分方程 XP−(4−X²)P'=0 强制非零解的零阶均为 (p−1)/2 mod p，先提出这两个因子后，余式导数为0。反向直接微分即得。**取余后的 Θ₀ 不必仍在此核中**；减掉 𝒯_n 倍数所产生的 exact angular 边界正是后续必须保留的项。

### 1.1 未取余核分量来自有限个明确小多项式

置 E=floor(2n/p)，定义特征零多项式

A_E(s)=Σ_{e=1}^E (−1)^{e+1}(s^T−1)^e/e，
V_E(Y)=−[A_E(s)−A_E(s^{-1})]/[2T(s−s^{-1})]，Y=s+s^{-1}。

反对称 Laurent 整除表明 V_E 为奇多项式，degree≤ET−1，分母被 2T L_E 清除。E=0 时 V_E=0。将 (Jet0) 的两个逆对称项直接相减，利用 s=z^p 与 z^p−z^{-p}=(z−z^{-1})^p，得到更明确的

**Θ₀=Rem_n [(X²−4)^((p−1)/2) V_E(X^p)] mod p。** (ShortKernel)

在有界 n/p 上这里只出现有限个固定 V_E，没有未知的核系数。但 Rem_n 的模仍随 n 变化；这一式本身不证明取余后或完整 Cartier 边界只有有限固定代数值。

## 2. 完整弦算子，不把面积分母再乘到 P 上

对奇 P，按首一 Chebyshev 基唯一写

P(X)=Σ_{h=2,4,...,2m} a_h U_{h−1}(X/2)。

设 k=m+h/2、l=m−h/2，Z 为形式单位，定义

f_kl(Z,v)=(1+(Z−1)v)^k(1+(Z^{-1}−1)v)^l，
C_kl(Z,v)=[f_kl(Z,v)−1−v(Z^h−1)]/[v(1−v)]。

定义整线性算子

ℬ_m(P)(X,v)=Σ_h a_h [C_kl(Z,v)−C_kl(Z^{-1},v)]/(Z−Z^{-1})·(1−2v)， X=Z+Z^{-1}。

所有除法都在 Laurent 整多项式环中精确整除，故 ℬ_m 不增加分母，v-degree≤2m−1。由已审完整 period–log 分解，在本原 X_a 上 P_n(X_a)=0 先消去整个 (2−H_m−log(2−X_a))P_n(X_a) 后，有精确等式

A_{n,a}=−Σ_{j=0}^{m−1} μ_j(X_a)+∫₀¹ℬ_m(P_n)(X_a,v)dv。 (Raw)

这里只给非径向项一次弦积分。因 pP_n 整、2m<p²，非径向项最多双 p，径向项也最多双 p，不产生三层。

## 3. 全方向的双层首项

写 ℬ_m(Θ)=Σ_d B_d(X)v^d mod p²，并定义

𝒞_p(B)=Σ_{e≥1} B_{ep−1}/e mod p。

由于 ep≤2m<p²，e 为 p 单位。径向 Cartier 已给

p²Σ_{j<m}μ_j(X)≡(X²−4)^((p−1)/2)S_H(X^p)，H=floor(m/p)。

所以 primitive 自身的完整首层为

p²A_{n,a}≡−(X_a²−4)^((p−1)/2)S_H(X_a^p)
                  +𝒞_p(ℬ_m(Θ₀))(X_a) mod 𝔭。 (TopPrimitive)

关系方向 a_n(q)=−Σ_a q_aν_a A_{n,a} 必须在同一素理想处先完整相加。p>2n 时 Θ₀=0，才退回已审 ANGULAR_PRIMITIVE_TOP；p≤2n 时第二项一般必须保留。本文不以逐坐标单位代替方向非零。

## 4. 首项消去后的精确单层

从 (Lift) 取 Θ mod p²，而非只取 Θ₀。对 B=ℬ_m(Θ)，直接积分得到

p∫₀¹B(v)dv ≡ Σ_{p∤d+1} p B_d/(d+1) + Σ_{d+1=ep} B_d/e mod p²。 (Boundary2)

左侧恰是 p² 倍原非径向项。它同时保留 Θ 的一阶 lift 与积分的普通/Cartier 两部分，不能只留后一个求和。

径向部分也有无需未知 period 的精确式

μ_j(X)=Σ_{a+b+c=j} [j!/(a!b!c!)] X^b (2a+b)!(b+2c)!/(2j+2)!。

逐项以整数 p-valuation 提出 p 幂，余下所有单位阶乘在模 p² 中计算，乘 p² 后相加即可得到径向 R_rad mod p²。该式每项分母的 p-valuation 至多2，因为 2j+2<p²；多项式 multinomial 系数是整数。

因此

Ω_a=−R_rad(X_a)+Boundary2(ℬ_m(Θ))(X_a) mod 𝔭²

精确等于 p²A_{n,a}。完整方向 Ω_q=−Σq_aν_aΩ_a 满足：

- Ω_q mod𝔭≠0：v_𝔭(a_n(q))=−2
- Ω_q mod𝔭=0、Ω_q mod𝔭²≠0：v_𝔭(a_n(q))=−1
- Ω_q mod𝔭²=0：v_𝔭(a_n(q))≥0

第二行若写 Ω_q/p，只能在对应未分歧局部分量除，不能在全局域模 p 环中任选除法。

## 5. 新算法与尚未完成的算术压缩

(Lift) 的模 p 首项仅含 floor(2n/p) 个 Frobenius 块；但是首一余式的模本身随 n 变动，且 mod p² 中 p∤j 的项仍有约 n 个。当前没有证明这些完整项在每个有界 n/p 区间归结为有限个固定代数数。

因此本稿已经给 same-P_n 的完整两层判据与无三层证明接口，却尚未提供所需最小理想的第一层密度。下一步需要利用 𝒯_n 的 Frobenius 分块与 KernelD 将余式及完整边界相容消去；若最终留下 finite log、Fermat quotient 或有限域 period，必须另证明对应非零分布。不得将 H_L^{2n} 的 SECOND_LAYER_DENSITY 直接移植。
