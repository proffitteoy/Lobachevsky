# 多零点 Abel 族的完整算术：独立审定

2026-10-01。结论：通过；冻结原稿不需修改。

源：`BISECTOR_POLYNOMIAL_PART_ARITHMETIC_ZH.md`。
SHA256：`8bd0d8b0bd0e9efda8ed6e4f2e7f325045dd67e7880b630dfb330ae282cd7b0e`。

本次仅认证原period、canonical Abel identity、完整系数及余项格、全部嵌入界和prime-indexed内生非零。没有认证任何n→∞小量估计。

## 1. 一手输入与原方向

已实际读取 Zudilin 作者版§1 Lemmas1–3及紧接Lemma3的解析延拓说明，印刷pp451–454：

https://wain.mi-ras.ru/PS/poplog-JCAM2007-4author.pdf

原文明确保留partial fractions的polynomial part及相应代数尾，并在单位圆除1之外使用解析延拓。本稿的step-M、独立N构造没有直接照搬其recurrence或误差率；下面的算术是重新证明的。

u_q完整保留ν_a，因此Ξ_q=(sinθ₁)^−1Σq_aCl₂(θ_a)仍是原有理关系。固定清分母后u_q(k)∈O_K，mean0且M-periodic；每个嵌入运输同一代数表达式，无需传播未知period关系。

## 2. Partial fractions及canonical Abel identity

置x=t/M后，R=M^−n−1 n!P(x)²/(x)_(n+1)。取−j处residue得到A_j=(−1)^j binom(n,j)binom(Mj+N,N)²，故t变量residue a_j=M^−nA_j。polynomial part恰为M^−n−1B(t/M)，其导数系数是M^−n−2。degree D=2N−n−1正确；D=0时导数为零。

−R′的proper部分仅有double poles。因此对ρ<1先作绝对收敛求和，再令ρ↑1：每个double-pole项由绝对收敛直接取极限，完整M倍移位给Ξ_q−H₂(Mj;q)。polynomial derivative项则按Newton基的生成函数解释，得到正文(A)，包括其负号及M幂。

对binom(k−1,j)，生成函数是z^(j+1)/(1−z)^(j+1)。把z=ρζ^a及ρζ^−a代入后，ρ=1附近无奇点，因为所有相关ζ^a≠1。因此每个固定n,N的Abel limit确实存在，polynomial part完整给(Neg)。它属于K且是代数数，没有额外Li₁、logζ·Li₁ζ或更高weight period。

## 3. Q非零与quotient integer-valued证明

f(X)=binom(MX+N,N)²的全部幂系数严格正。Σ(−1)^j binom(n,j)f(j)=(−1)^nΔ^nf(0)，而Δ^nX^r(0)=n!S(r,n)>0对r≥n成立。2N≥n保证Q≠0，signQ=(−1)^n。这里证明的是period coefficient，不是E非零。

任意Int(Z)多项式可在rising-binomial整基展开。正文的两个基项乘积公式是精确恒等式，其系数是带符号multinomial整数。除以(x)_(n+1)后，r≤n项是proper rational function；r>n项成为shifted rising polynomial。按integer-valued规范，其系数分母整除

r binom(r−1,n)=r!/[n!(r−n−1)!]。

对q=p^e，其估值贡献为floor(r/q)−floor(n/q)−floor((r−n−1)/q)，等于两个余数之和加1除q的floor，只能为0或1；q>r时为0。因此该整数整除L_r。由于r≤2N，L_(2N)B∈Int(Z)成立。

对G∈Int(Z)的Vandermonde一阶导数公式再给L_DG′∈Int(Z)，所以L_(2N)L_DB′∈Int(Z)。D=0时B′=0及L_0=1约定兼容。

## 4. t/M composition与全部conductor-prime

对binom(t/M,j)，p∤M时步长M在每个模p^e周期可逆，j项等差乘积至少有floor(j/p^e)个p^e倍数，足以抵消j!。p|M时直接用jv_p(M)+v_p(j!)的分母上界。因此

C_M(d)=M^d∏_(p|M)p^(v_p(d!))

同时清除所有j≤d，保证composition仍integer-valued。这里不是声称其单项式系数全整。

Newton展开的γ_j因此都是明确整数。单位根分母方面，Φ_M(1)/(1−ζ^a)由完整圆分范数乘积为代数整数；M/(ζ−ζ^−1)则通过ζ²的实际阶及有限几何求导恒等式为整。故M c_M^(d+1)清除(Neg)的全部cyclotomic分母。与K相交给O_K整性。M不是prime power时c_M=1，并不消掉composition中的M-smooth费用。

## 5. 整个A、period归一化与全部嵌入

第一项的分母由M^nL_(Mn)²清除。polynomial tail由

M^(n+3) C_M(d)c_M^(d+1)L_(2N)L_D

清除。H=max(Mn,2N)使上述两个LCM及L_(Mn)都整除L_H；乘积可由L_H²容纳，故正文(Den)完整有效。它包含全部pole-tail及conductor项，而非仅局部coefficient格。

M^nQ是非零整数，故D_(n,N)Q为非零整数。归一化period1时|DQ|清A/Q，未忽略Q numerator的新prime或假设gcd消去。

嵌入下ζ送primitive根，分母ζ−ζ^−1的绝对值至少s_M，所有1−ζ^a的绝对值至少b_M。先对每个正负频率项取绝对值，再对harmonic tail使用ζ(2)，恰得正文(Emb)的C_q=2||q||₁/s_M及两个完整项。γ_j是有理整数，没有未知的embedding高度。该式没有宣称conjugates有界，尤其没有删去polynomial tail。

## 6. 新族自身的全方向prime子列非零

最小非零u_q(ℓ)及其全部此前精确零沿用已审原方向Fourier论证。p≡1 modM²有无限多个，可应用同一elementary cyclotomic素因子证明。此时n−1可被M整除，N=n+(n−1)/M为整数。

2N/p→2ℓ(M+1)/M²≤1−1/M²<1；同时N+r<p、Mn<p²对充分大p成立。因此p>2N，且p∤M c_M，使polynomial tail的整个清分母整数在p处为单位。注意不能拿总Den中的L_(Mn)去判断这一步；需使用polynomial tail本身的L_(2N)L_D等因子，正文正是如此。

完整A的double-pole harmonic部分中，只有k=hp产生p²层。h<ℓ由精确u_q(hp)=u_q(h)=0消失；h=ℓ的threshold仍只保留j=n。全部polynomial tail p整，故没有竞争双层。Lucas给最后binomial等于binom(N+r,r)，而N≡η=1−ℓ(M+1)/M² modp。固定η>0，binom(η+r,r)是固定非零正有理数。

排除其分子分母、ℓ与Norm(u_q(ℓ))的固定有限素数后，完整p²A在每个𝔭|p处为单位。p完全分裂且总清分母在此恰至多p²，所以v_𝔭(A)=−2。Q在p处整且非零，归一化A/Q不会消除这个pole。

因此A在该子列无条件非零；在指定原Ξ_q=0假设下，E=A是本新Abel族自身的非零值，不需fallback。但每个固定Abel limit存在与其随n趋零完全不同，本稿未获得后者。

## 7. 核算与未证明部分

独立精确核算（辅助脚本及输出指纹见本轮来源记录；不作为正文证明的额外前提）独立核算：

- 48组完整PF、integer-valued quotient、composition和Q符号
- 4950组r binom(r−1,n)|L_r
- 12组包含完整polynomial Abel尾的实际A及全prime清分母
- 三个prime子列实际完整A： (M,p,n,N)=(3,19,7,9)、(4,17,5,6)、(6,37,7,8)，均验证polynomial tail p整和A的准确−2估值

这些有限核算辅助检错，不能代替上述全参数证明。没有从双零点推断ρ=1的普通级数收敛，也没有将proper-rational旧轮廓估计移植到当前polynomial part。canonical Abel值与任何新regularized contour的相等性、真实误差及净预算仍需另证。
