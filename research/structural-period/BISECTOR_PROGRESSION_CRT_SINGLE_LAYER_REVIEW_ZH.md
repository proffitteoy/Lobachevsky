# progression pivots 与全窗口 CRT 的独立审读

2026-10-01。审读 BISECTOR_PROGRESSION_CRT_SINGLE_LAYER_ZH.md，SHA256 e59f704ddeba0fddbb758f830313eb325940f13b1ecec9de6033a05eba9ca7e9。**完整算术构造、coefficient height、全部embedding界及exact非零选择通过。** 原源未改动，

所构造v_r是原K中的代数余项；相应完整辅助式为Xi_q+v_r，period coefficient始终为1。只有指定Xi_q=0时，v_r本身才等于需要的小量。保证指数小量的条件λ_id<e^(−1)不可省略。

## 1. progression确避免所有其它窗口primes的double crossings

完整原A step residue在相邻indices k,k+1的差，仅当3k+1<p≤3k+4时可能出现double-layer。对充分大prime p≠3，这恰给p=3k+2或3k+4，即3(k+1)±1；其它位置的两个indicator相同，完整顶层消掉。

k≡1 mod35给3(k+1)−1≡0 mod5、3(k+1)+1≡0 mod7。k充分大时两数分别严格大于5、7，故均composite。于是对所有good p>2r、k+1≤r，ΔA_k在每个𝔭|p都至多single-p。若p>3r+1，本来就没有径向double-layer，结论也成立。

该论证不要求C_p(q)或B₁(q)非零；即使方向自身已有首层取消也适用。它作用于完整原A，非单个Beta估值。

## 2. primitive窗口扩大及35-step实际observability

在p/6+C<k<p/2−C中，p>2k，原S_k系数整且circle mean1使两坐标primitive。令x=(3k+1)/p；固定C≥3及p足够大使1/2<x<3/2。精确地，x∈(1/2,1)时floor(2x)−floor(x)=1；x∈[1,3/2)时同样为1，包括x=1。

所有其它factorial p层为0，所以v_p(B_k)=1、pβ_k为每个𝔭上的unit。该扩大窗口并未错误沿用只在x>1时成立的旧floor计算。

取sampled output indices k,k+35,…,k+35(D−1)。实际state transfer仍逐步乘R，而不是以R_k^35冒充真实35步transfer；仅在k→∞极限中，每段有限35步乘积趋于R_infty^35。所有完整limiting eigenvalues为正且两两不同，故其35次幂仍互异，两个eigenlines的ell投影也仍非零。M3继续使用真实一维physical state。由此sampled观测det是非零K(k)函数。

清固定linear-factor分母后，同样用非零leading coefficient norm排掉固定有限bad primes。在k≡1 mod35的B+1个连续progression seeds上，排除p=5,7且p>B后，这些seed modp互异，至少一个避免所有degree≤B的exceptional roots；该论证对每个residue field均成立。

选H₁大于固定上边缘余量及1，H₂−H₁足够容纳B+1个seeds和D个sampled outputs。对2r<p≤3r+1，J_r的最高index自动小于p/2−C；其最低index r−H₂则对r充分大大于p/6+C，因为p/6≤r/2+O(1)。所以同一个fixed-size J_r同时适用所有窗口p。每个𝔭的pivot位置可以不同，但都在J_r中。

## 3. 完整ideal residues可同时求解

base index n=floor((2r−1)/3)满足3n+1≤2r，d=r−n且d/n→1/2，故已审quadratic base精确适用。它在全部窗口𝔭上至多single-p。

pΔA_k和p u_base未必在其它primes整，但它们在所有𝔭|p整，因而属于p-localized ring O_K⊗Z_(p)，有明确的mod pO_K residue。正文在O_K/pO_K中使用这些residues是合法的，不要求它们事先在全球O_K中整。

good p不分歧，因此O_K/pO_K是其全部residue fields的直积。在每个factor上至少有一个actual pivot pΔA_k为unit，所以这些residues共同生成整个单位理想。可以逐factor选择不同pivot求解Σe_(p,k)a_(p,k)=−p u_base，再在该有限直积中合并。不能强求同一个k对所有𝔭为unit；正文没有这样要求。

不同rational p的ideals pO_K两两coprime，所以每个k的全体residues再CRT到O_K/P_rO_K，给真正e_(r,k)∈O_K。无需每个素理想principal，也不需要p完全split。

## 4. 同时height与全prime清分母

取固定Z-integral basis ω₁,…,ω_h。每个class modP_rO_K都有坐标0≤m_i<P_r的代表。因此对所有实embedding，|σe|≤P_rΣ_i|σω_i|≤C_KP_r。basis、C_K及J_r的大小均固定，不随r变化。

这一步确给coefficient height exp(r+o(r))，而不是仅CRT存在性。coefficients允许在O_K中；若另要求全部系数属于Z，会是不同且未由此证明的约束。

所选residue方程使p u_r^(0)∈pO_(K,𝔭)，所以u_r^(0)在每个窗口𝔭整。其它primes继续由D_r清：所有base indices≤r，所有increment endpoints k,k+1≤r，e_(r,k)也在O_K。

每个窗口p在D_r恰有两层，故D_r/P_r²是合法整数，并清完整u_r^(0)。finite bad集合固定，PNT给logP_r=r+o(r)，因此log Norm((D_r/P_r²)O_K)=7h r+o(r)。没有隐藏cofactor numerator primes或未计的系数分母。

## 5. exact非零选择保持同一ideal与period

任意k_r∈J_r均为r−O(1)，趋于无穷。原固定非零方向的distinct-rate渐近给ΔA_k=ΔJ_k∼−(1−λ)Cλ^k/k，故这些差最终非零。

两候选之差P_rΔA_(k_r)非零。新增项在每个窗口𝔭整，因为ΔA_(k_r)至多single-p、P_r在该处恰有一层；其它primes仍受D_r控制。所以两候选都满足同一Full格。

用原K中的exact arithmetic判断u_r^(0)=0，最多两次选择即可得到非零v_r，无需测试未知period或数值近零。该选择是一个global K选择，所有embeddings使用同一结果。新增项只是period差，故完整式Xi_q+v_r仍保持period coefficient1；它并不声称无条件的Xi_q+v_r本身也永不为0。

额外P_r项只把一个系数上界改变固定倍数，所有embedding的O(P_r)估计保持。

## 6. 全部archimedean费用与严格的小量条件

在embedding σ，运输后的固定原方向具有λ_σ∈[1/16,1)，原period常数为其真实Xi_σ，不是对未知指定关系取共轭。

quadratic base error为poly(r)λ_σ^(2r/3+O(1))。每个k∈J_r为r−O(1)，其actual增量在该embedding为O(λ_σ^r/r)乘固定常数；乘O(P_r)coefficients及有限项数，给exp[(1+logλ_σ+o(1))r]。exact非零选支不扩大这两种上界。

比较两率：1+logλ−(2/3)logλ=1+(1/3)logλ≥1−(log16)/3>0。因此正文将max简化成1+logλ_σ正确，包括最小λ=1/16。

在指定Xi_q=0时，v_r非零且有该upper bound。只有λ_id<e^(−1)时它保证指数趋零；λ_id>e^(−1)时本证书不提供小量，不能凭CRT清分母宣称所有M小量。其它embeddings须加固定Xi_σ，因此指数上界为max{0,1+logλ_σ}，不能继续一概宣称bounded。

## 7. 显示norm证书与未解决问题

将同一Full整数格与上述全部embedding上界相加，恰得

7h+1+logλ_id+Σ_(σ≠id)max{0,1+logλ_σ}。

即使principal取最有利的1/16，其余贡献为0，这个显示常数仍≥7h+1−log16>0。因此当前upper-bound证书不能给整数norm矛盾。

该正数是此明确预算的数值，不是actual norm增长的lower bound，也不排除更小CRT代表、更巧joint interpolation或更多真实算术取消。本审认证完整两层清除、明确同时height、全embedding预算与exact代数非零选择；不认证全M小量或主猜想。
