# 实际双状态的可观测性：所有原方向都有移动 single-p 增量 pivot

2026-10-01。已独立审读通过，准确范围见配套审读。使用已审 Beta state transfer、精确增量行和原角谱分离。本稿是原序列上无条件的全参数 next-layer 定理，不是一般矩阵的条件判据。仍不提供完整 Hankel 最后 Smith 层。

## 1. 结果

固定 M≥3 和非零有理原方向 q（清固定分母后可取整数）。存在有限 rational-prime 坏集合 S_(M,q) 和常数 C,L>0，使每个足够大的 p∉S、每个 𝔭|p 都满足：

在区间 p/3+C<n<p/2−C 内，任意长度至少L的连续整数 block 中，存在一个 n，使

v_𝔭(ΔA_n(q))=−1。 (Pivot)

同一block的pivot位置可依赖𝔭。本定理不要求B₁(q)≠0；即使原A_n(q)的double-p首层因方向抵消，本结论仍适用。

因此不是仅有“至多single-p”的上界：对每个固定非零方向，在每个充分大good prime都能找到原数据的真实single-p增量。没有声称某个完整lower Hankel在modp可逆。

## 2. 单角state在窗口内确实非零

对每个角a，记 U_a=2+2cos(theta_a)，V_a=4−U_a，
z_a(n)=β_n(U_a)(s₀(n,U_a),s₂(n,U_a))^t。

排除导子和2T的固定primes。若 p/3+C<n<p/2−C（C≥3足够本节），则 p>2n，已审 2T L_(2n) S_n∈O_K[X] 说明两个S系数都在𝔭整。

更强的是它们不可能同时落入𝔭。因为 Q_n=W_U^n S_n 的圆周平均精确为1，而

average_circle X^(2k)=binom(2k,k)∈Z。

W_U的系数整，所以这个平均是S系数的O_K线性组合；若二者均在𝔭，平均1也在𝔭，矛盾。

又在该窗口，且p足够大，p²>6n+2，Legendre精确给

v_p(B_n)=floor((6n+2)/p)−floor((3n+1)/p)=2−1=1，

其中 B_n=1/b_n，β_n=U^(2n)V^(3n)/B_n，U,V在𝔭为units。因此pβ_n是𝔭-unit，且

p z_a(n)∈O_(K,𝔭)²\𝔭O_(K,𝔭)²。 (Primitive)

这是真实state的primitive性，不是只知道它满足一个rank2 recurrence。

## 3. limiting transfer和increment row都显式可核

已审z_(n+1)=R_n(U)z_n以及ΔA_n(U)=η_n(U)z_n。直接取已给rational matrix/row的n→∞极限：

R_infty(U)= [[V³/432,0],[(U−1)(U+8)/144,U²/16]]，
ell(U):=lim nη_n(U)
=[(U³−24U²−198U−184)/5184, −U(U+4)/32]。

因此单角的limiting两行观测det为

det [ell;ell R_infty]
=−U(U−4)(U−1)(U+4)(U+8)(U³−12U²+48U+368)/71663616。 (Obs2)

该恒等式由显式polynomial乘法可核；补充符号复算的来源指纹见本轮来源记录。

当0<U<4且U≠1时，(Obs2)非零。最后cubic=(U−4)³+432>368，故未漏掉某个真实角的零因子。两个eigenvalues正是

lambda_1(U)=U²/16，lambda_2(U)=V³/432。

它们只有U=1时相同。对本原角U=1只发生于M=3。

## 4. 固定方向的整个block system可观测

先取M>3。只保留q_a≠0的角，数目k；将这些2-state堆成Z_n∈K^(2k)，并令R_n为block diagonal，输出行

E_n=(q_aν_a η_n(U_a))_a，ν_a=sin(theta_a)/sin(theta_1)∈O_K。

于是 ΔA_n(q)=E_n Z_n。令D=2k，并构造真正的D行观测矩阵

O_n=[ E_n;
       E_(n+1)R_n;
       E_(n+2)R_(n+1)R_n;
       ...;
       E_(n+D−1)R_(n+D−2)…R_n ]。

它是K(n)矩阵，并满足

(pΔA_n(q),…,pΔA_(n+D−1)(q))^t=O_n(pZ_n)。 (Observe)

已审原角谱分离的norm论证实际上排除了任意cross equality lambda_1(U_a)=lambda_2(U_b)，不只排除实际最大分支：该等式给27U_a²=V_b³，norm迫3^(3h)Φ_M(−1)²=Φ_M(1)³，只能M3。每一branch内部不同U的值也严格不同。

所以当M>3时，全部2k个limiting eigenvalues两两不同。由(Obs2)，每个角的ell行在两个eigenlines上都非零；权q_aν_a非零。将block limiting矩阵对角化后，

lim n O_n = [ell_q;ell_q R_infty;…;ell_q R_infty^(D−1)]

的det是非零Vandermonde乘各非零eigenline投影。因此det O_n不是零rational function。

M=3单独处理：U=1且物理初值z_0=(2,0)。R_n的左下项恒0，故第二坐标恒0，只需真实一维state；ell_0(1)=−5/64≠0，D=1的output同样有非零rational observation determinant。

本证明只对代数谱作Galois/norm操作，没有共轭任何假设的period关系。

## 5. 从有理函数满秩到所有good primes的实际pivot

R_n和η_n的分母均是固定整数乘n的linear integer factors；固定方向清分母后同样如此。选择非零Q(n)∈Z[n]，使Q(n)O_n∈Mat_D(O_K[n])。令

F(n)=det(Q(n)O_n)∈O_K[n]，F≠0。

排掉Q的leading coefficient及F的非零leading coefficient norm的prime因子，以及§2固定坏集合。对每个剩余p、每个𝔭|p，QF mod𝔭是非零polynomial，次数至多某个固定B=B(M,q)。它在n modp中至多B个零点。

任取B+1个连续seed整数n，使n,…,n+D−1全部在§2窗口。p足够大使这些seed互不相同modp。至少一个seed满足Q(n)F(n)≠0 mod𝔭，故O_n在local ring上可逆。

(Primitive)保证pZ_n非零mod𝔭；由(Observe)，至少一个pΔA_(n+j)(q)非零mod𝔭。而Observe各项均在local ring整，故该增量valuation精确为−1。

取C足够大吸收D个shifts，取L≥B+D+2，即得§1任意长block的(Pivot)。所有常数固定于M,q，p和n可无限增长；证明没有依赖finite test输出。

## 6. 它给尾滤波什么、不提供什么

该结果提供原序列中可实际使用的single-p单位pivot。因此当shift interval跨过double-layer阈值且在阈值后留有固定长度时，可以在一个指定𝔭上以integral tail adjustment取消剩余single-p，而不是只写一个假定nonzero的局部方程。

但是不同primes的tail调整互相影响。CRT存在性本身可能让coefficient height指数增长；本稿没有证明能同时控制所有primes的coefficients和全部实嵌入。因此不能把局部pivot升级为完整低height滤波，更不能升级为原Hankel C_N的last Smith公式。

## 阅读导航

[独立审读与准确范围](BISECTOR_ACTUAL_INCREMENT_OBSERVABILITY_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
