# 首个p≤2n窗口的实际Frobenius层：pS_n primitive与新的double-p increments

2026-10-01。已独立审读通过，范围见配套审读。直接使用原完整μ_T truncated-log source和monic Hermite remainder，保留此前p>2n窗口没有的angular贡献。本稿不假设原数值关系可作p-adic或Galois运输。

## 1. 原对象和精确范围

固定M≥3、T=2M、原角U=2+2cos(theta)、V=4−U。取odd rational prime p≥7、p∤2T，且

(p−1)/2<n<p， a=n−(p−1)/2≥1。

所有式子可在任意𝔭|p的residue field中解释；p在K不分歧，U,V均为units。记

f=X²−U，B=X²−4，Z=Bf²，
C(X)=U_(T−1)(X/2)=(z^T−z^(−T))/(z−z^(−1))，X=z+z^(−1)。

这里U_(T−1)是第二类Chebyshev polynomial，不是角参数U。C∈Z[X]是odd，且f|C；monic除法给C/f∈O_K[X]。

定义实际有限域remainder

R_(n,p)=rem((C/f)^p,Z^a)。 (R)

## 2. 原P_n的Frobenius公式

严格有

pP_n(X) ≡ −[f^p B^((p−1)/2)/(2T)] R_(n,p)(X) mod𝔭。 (Frob)

证明：原source的log截断长度2n满足p<2n<2p。乘p后只有j=p那项存活，且p为odd，所以在Laurent ring中

p Ptilde_n≡−[z^(Tp)−z^(−Tp)]/[2T(z−z^(−1))]
=−C(X)^p B^((p−1)/2)/(2T)。

这是完整μ_T source，非primitive-root替代。P_n由monic modulus f^(2n+1)B^n取余，故取余与local reduction交换。又

f^(2n+1)B^n=[f^p B^((p−1)/2)]·Z^a。

先提出共同monic因子，再对Z^a取余，即得(Frob)。2T是local unit；原系数格保证pP_n整。

令G为(Frob)右端。原D(P)=XP+B P'在modp满足D(f^p B^((p−1)/2))=0，所以

pQ_n=D(G)=−f^p B^((p+1)/2)R_(n,p)'/(2T)。 (DQ)

同一pS_n由除以W_U^n得到；该除法是已知polynomial除法，不需把f或B作为单位。

## 3. pS_n确为primitive，只有固定U+2 primes例外

再排掉Norm(U+2)的prime因子。则两个实际coefficients p s₀(n),p s₂(n)在𝔭整且不同时为0 mod𝔭。

证明：若二者同时为0，则pQ_n=0，(DQ)在residue polynomial domain中迫R'=0。

R为odd且degree<6a≤3p−3，因此characteristic p中的R'=0只能使

R=bX^p（允许b=0）。

但C/f的两个actual endpoint congruences为

C/f≡−TX/(UV) mod f，
C/f≡TX/(2V) mod B。

第一个可由C'(±√U)=−2T/V、f'=2X直接得到；第二个由C(±2)=±T得到。它们均是原K polynomial congruences，不依赖永久扩域。

因为Z^a可被f和B整除，(R)及Frobenius给

R≡−T X^p/(U^p V^p) mod f，
R≡T X^p/(2V^p) mod B。

若R=bX^p，X在两个quotient rings中都是unit，故必须同时有

b=−T/(U^pV^p)=T/(2V^p)。

这迫U^p=−2，等价于U=−2 mod𝔭，与所排固定prime集合矛盾。故pS_n primitive。

对固定M的全部本原角，只需排有限集合∏_a Norm(U_a+2)的prime因子。

## 4. 实际Beta state的下一层valuation

令z_n=β_n S_n，β_n=U^(2n)V^(3n)/B_n，B_n为已审正整数factorial ratio。n<p、p≥7时p²>6n+2，只需第一Legendre层。

远离各端点固定距离后，有

- p/2+C<n<5p/6−C：v_p(B_n)=0，故p z_n整且非零mod𝔭
- 5p/6+C<n<p−C：v_p(B_n)=1，故p² z_n整且非零mod𝔭

这些是vector的真实最小valuation，不只是lower bound。第一项用floor(6n/p)−floor(3n/p)−2floor(2n/p)=0，第二项为1；offsets +1,+2由C≥3吸收。

## 5. 所有固定非零方向的新原数据pivots

把各角states按q支持堆叠，使用已审ACTUAL_INCREMENT_OBSERVABILITY的同一个actual observation matrix O_n。它的det是非零K(n)函数，固定次数的modp exceptional-root计数与n/p窗口无关。

因此在扩大有限bad-prime集合后，对每个固定非零原方向q、每个充分大good p、每个𝔭|p：

- 任意足够长、位于 p/2+C<n<5p/6−C 的整数block中，存在真实increment满足v_𝔭(ΔA_n(q))=−1
- 任意足够长、位于 5p/6+C<n<p−C 的整数block中，存在真实increment满足v_𝔭(ΔA_n(q))=−2

block长度和C仅依赖M,q。此处不需要B₁(q)≠0。证明是在good seed上将O_n分别作用于primitive向量pZ_n、p²Z_n；各shifts留在相同窗口，modp可逆性给至少一个unit输出。

它没有声称所有indices都有该valuation，也没有忽略observation denominators在少数indices的额外pole。特别这给下一个moving-prime区域的actual double-p pivots，不只是可选generic vector的非零条件。

## 6. 完整A_n的double-layer也可直接编译，不能删掉angular项

记m=3n+1、q(v)=1−Vv(1−v)。对degree≤p²−2的polynomialF定义

C_p[F]=Σ_(k≥1)[v^(kp−1)]F/k。

这是p∫₀¹F(v)dv mod𝔭；这里实际degrees<6p<p²，故分母k<p。

若G=Σg_(2k+1)X^(2k+1)为(Frob)右端，置

R_G(v)=Σ_(k=0)^(m−1)g_(2k+1)U^k q(v)^(m−k−1)，
Phi_G(v)=(2v−1)²R_G(v)/[v(1−v)]。

G含f因子，所以R_G两个端点为0，Phi_G确为residue-field polynomial。令q^F(v)=1−V^p v(1−v)，c_p=(−UV)^((p−1)/2)。则原基本formula(3.2)给精确等式

p²A_n(U)≡−(c_p/2)Σ_(ell=1)^floor(m/p) ell^−1∫₀¹q^F(v)^(ell−1)dv −C_p[Phi_G] mod𝔭。 (Full-A)

此处floor(m/p)∈{1,2}，所以右侧小积分没有p分母。径向项的证明是q^(ell p−1)=q^F(v^p)^(ell−1)q^(p−1)，而q^(p−1)在exponent≡−1 modp类只有v^(p−1)一项，系数c_p。非径向项使用实际pP_n后再取C_p，保留了整个angular贡献。

独立 exact QA（源脚本指纹见本轮来源记录）验证三个原A实例；它们均有非零angular项，证明中没有使用这些finite checks代替上述全参数推导。

## 7. 边界

本稿补上此前p>2n论证不能涵盖的angular Frobenius层，证明实际state primitive性并给新moving-prime unit/double-unit pivots。它仍未给同时消去这些新primes的低height系数，也未控制actual Hankel numerator primes或完成原norm contradiction。

## 阅读导航

[独立审读与准确范围](BISECTOR_FROBENIUS_ANGULAR_PRIMITIVE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
