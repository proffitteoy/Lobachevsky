# 全周期双极点族的内生非零子列：独立审定

2026-10-01。结论：通过；冻结原稿不需修改。

源：`BISECTOR_DOUBLE_POLE_INTRINSIC_NONZERO_ZH.md`。
SHA256：`8e656fc0fa853eac49ed2edfc1f836afa4c871f123993f2003eecefdfab3d1fa`。

前置源为已修正原ν权重的`BISECTOR_FULL_PERIOD_DOUBLE_POLE_ZH.md`，SHA256 `c554b778e98406fd9b604841b5e5064ec53e82edaaaf8e9b80a3225d9d83a2ac`。本次针对完整实际A，而非孤立partial-fraction系数审定。

## 1. 原方向与最小非零系数

u_q(k)=Σq_aν_a sin(kθ_a)/sinθ_a严格给原Ξ_q=(sinθ₁)^−1Σq_aCl₂(θ_a)。有理q先固定清分母，所有u_q(k)属O_K。

乘ζ−ζ^−1后得到完整离散Fourier展开Σq_a(ζ^(ak)−ζ^(−ak))。所选上半本原角的a及−a互异；若整个周期序列为零，Fourier可逆性迫使每个q_a为零。因此非零原方向一定有非零序列。

u_q(0)=0及u_q(M−k)=−u_q(k)，并在偶M的k=M/2处为零，所以最小非零ℓ位于1,…,floor((M−1)/2)。此前的消失是K中的精确零，而不是只在某个有限域偶然为零。这涵盖B₁(q)=u_q(1)=0的方向。

## 2. 无限prime-indexed子列

p≡1 modM使n=1+ℓ(p−1)/M为整数，且Mn=ℓp+r、r=M−ℓ。ℓ<M/2保证n<p，且对充分大p有r+n<p及Mn<p²。因此floor(Mn/p)=ℓ。

正文的无限素数证明成立，确实不需要完整Dirichlet定理：若所需素数只有有限多个，取A为它们及M的充分大正倍数。M>1时Φ_M(0)=1，故Φ_M(A)>1的任何素因子p均不整除A，进而p∤M。在特征p下x^M−1可分，因此其不同圆分因子互素；A modp是Φ_M的根，只可能有准确乘法阶M，推出p≡1 modM。这又与p不整除包含旧列表的A矛盾。

后面排除任何固定有限坏素数，仍留下无限子列。没有把参数ℓ改成随p选择。

## 3. 完整余项的唯一双层贡献

p>n且p∤M，使前稿完整系数格M^(2n)a、M^(2n+1)L_nb保证所有a,b在每个𝔭|p处整。Mn<p²又保证H₁的分母至多单层p，所以p²乘全部simple-pole部分后模𝔭为零。

H₂中p²层只来自k=hp，1≤h≤ℓ；其余k项乘p²后消失。有限求和可精确交换，得到正文(1)。因为p≡1 modM，u_q(hp)=u_q(h)是原周期恒等式；h<ℓ的所有贡献精确为零。

h=ℓ时，M(n−1)=ℓp−ℓ<ℓp，而Mn=ℓp+r≥ℓp，所以threshold tail仅剩j=n。于是完整A的顶层确为−u_q(ℓ)a_(n,n)/ℓ²，所有其他partial-fraction项均已核算。这里不存在遗漏的simple-pole抵消或其它h层竞争。

## 4. 最后binomial单位与所有素理想

Mn+n=ℓp+r+n、r+n<p且n<p。Lucas给

binom((M+1)n,n)≡binom(r+n,n)=binom(r+n,r) modp。

由Mn=ℓp+r得n≡r/M modp；对充分大的p，r!和M均为单位，因此最后一项等于固定正有理数

C_(M,r)=∏_(i=1)^r(r+Mi)/(M^r r!)。

该数非零。排除其分子分母、M、ℓ及Norm(u_q(ℓ))的有限素因子后，正文(3)的每个因子均在每个𝔭|p处为单位。此排除集合不依赖p或n。

p≡1 modM在原圆分域及其实子域完全分裂，故每个v_𝔭(p)=1。完整D_n格在该p处恰只有两层，因为p≤Mn<p²且p∤M。与非零顶层同余合并，得到每个𝔭|p处准确v_𝔭(A_n)=−2，而不仅是某一个理想处或generic方向的断言。

## 5. period归一化与非零范围

Q_n是非零正有理数，且M^(2n)Q_n为正整数。因此p∤M时Q_n在全部𝔭处整，正文

v_𝔭(A_n/Q_n)=−2−v_𝔭(Q_n)≤−2

严格成立。未知Q_n numerator的prime无法消除A_n的局部pole；但其它prime处仍须按原明确整数D_nQ_n完整记账，不能据此宣称全局最小格。

实际A_n在该无限子列无条件非零。只有在指定原关系Ξ_q=0下，才有E_n=A_n，从而新族自身非零，并沿用前稿原δ_M误差率。这个结论在该子列确实取代旧bisector fallback；并未证明所有充分大整数n的E_n非零，也未证明无原关系假设时的E_n非零。

每个当前n只强制一个p≈Mn/ℓ，局部贡献量级为logn。没有从不同n的不同素数拼成单个A_n的线性n分母下界，也没有新的范数矛盾或原猜想证明。

## 6. 独立精确检查

`audit_double_pole_intrinsic_nonzero.py` / `.txt`从全部a,b及有限H₁、H₂重新计算完整A，35个合法prime-indexed实例验证：

- 所有partial-fraction系数p整
- 完整p²A residue精确等于正文(3)
- A的p估值恰为−2
- Q的p整性及A/Q的精确估值关系

实例含M=3,4,6，以及M=8原方向q=(1,−1)。后一方向B₁=0、ℓ=2，u_q(2)=2sqrt2；计算中除去sqrt2后作有理精确运算，sqrt2在这些分裂奇素数的所有理想处均为单位，故同时核验非首频方向。有限核算只用于检错，全参数证明见上。
