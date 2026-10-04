# A1 在 p≡11 mod12 的第二 image：同一有理插值的末端补齐

2026-10-04。接已独审 INERT_A1_SECOND_BOUNDARY_RANK_ZH.md，保持该稿 α₀=1 的记号。此补充只处理A1，未替A7补证明。

设 p=12m+11，k=m+r，L=12k，(2L+9)/3<p≤L+1。则 r≥1、m≥2r−1，R=12r−11。仍排除241（此类本来不会出现）。正臂为

p≤U≤L，0≤n≤Y=p−R−4=12(m−r)+18，U−n≡0 mod12。

中央角的第二cross已由全类定理消失。正负臂p层相互正交；同向只有low-p pole。以下证明每臂对全部边界的第二cross为零，故A1完整第二image成立。

## 1. 实际 boundary 强迫及有理方程

对非中央 r≤ell≤m，head inverse recurrence给

B_ell(1−Qy_ell)=−B_ell t^(p−12ell+1)，

因为α₁₁=0、α₁₀=−1。其在正臂kernel向量v上的有效boundary是

−F_(12ell−2)(12ell)，
F_n(T)=Σ_(j∈J_n)v_(12j+n,n)/(T+12j)。

中央和outer boundary按原稿的严格pole排除为零，另一臂同理。原E和first-unit correction均已包括在此式。

n=12q+s时，J_n为

s0: [m+1−q,k−q]（r poles）；
s1,…,10: [m+1−q,k−1−q]（r−1 poles）；
s11: [m−q,k−1−q]（r poles）。

kernel方程仍是 S_N(12ell)=0，S_N=F_N−zF_(N−1)+F_(N−2)，合法N区间

12r−8≤N≤12m+10。

N=12q+s的节点为 s0,…,9 时 ell=q+1,…,q+r−1，s10,11 时 ell=q+1,…,q+r。因此与原稿同样按poles/zeros计数，合法区间内所有 s3,…,11 均有 S_N≡0。

## 2. 只需到 residue10 的完整传递

令 H_q=F_(12q+10)，q=r,…,q*=m−r+1。每个这样的H_q都由F_(12q+1)、F_(12q+2)经S₃,…,S₁₀生成，故最多有r−1 poles，集合为 [m+1−q,k−1−q]。

在共同节点 ell=q+1,…,q+r−1，S₀,S₁,S₂以及后续至S₁₀全部成立。写 recurrence companion

C=[[0,1],[-1,z]]。

C¹²=I，因此 C¹¹=C⁻¹=[[z,−1],[1,0]]。从(F_(12q−2),F_(12q−1))走到(F_(12q+9),F_(12q+10))恰为11步，第二坐标给

H_q(12ell)=H_(q−1)(12ell)。

注意此处完全不需要S_(12q+11)。当r1且q*=m，合法N的最后一点正是12m+10，故这一精度避免了一个实际端点越界。

终端 H_q*=F_(12(m−r)+22) 已超出 n≤Y=12(m−r)+18，所以为零。利用每块r−1 poles与r−1不同节点，逐块向后得到H_q=0，q=r,…,q*。q*≥r正是m≥2r−1。

## 3. 初始半块

最后的boundary ell=r对应 H_(r−1)=F_(12r−2)。合法区间从N=12r−8开始，即该块residue4。因此S₄,…,S₁₀已经把H_(r−1)写成F_(12r−10)、F_(12r−9)的线性组合；后两者residue2、3，只含同一组r−1 poles。

q=r的传递给H_(r−1)在 ell=r+1,…,2r−1这r−1个节点为零，故该proper rational function恒为零。r1时poles数为0，结论自动成立。

所有节点与poles不碰撞：正chain指标和≤2k<p，12为单位。于是全部原boundary列在第二image中。

## 4. 与现有各类A1结果合并

目前A1的全阶第二boundary结论为：p≡1、7、11三类全部为零；p≡5只可能支撑±r两列，rank≤2。p≡1来自另行独审的完整arm定理；7、5来自前稿；11来自本文。

这仍不是混合source全类结论，因为A7的惯性/11类需要它自己的high-2p接口。不得把单个A1结果代替整个实际共同boundary。
