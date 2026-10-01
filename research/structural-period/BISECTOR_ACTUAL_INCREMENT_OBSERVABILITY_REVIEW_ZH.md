# 实际增量可观测性与移动 single-p pivots 独立审读

2026-10-01。审读 BISECTOR_ACTUAL_INCREMENT_OBSERVABILITY_ZH.md，SHA256 554794323b2e0f88a9ea97960854351cd8ff6d9b5bd0441502d3ae8dd3afb0d5。**所述全参数pivot定理通过，无需数学修订。** 原源保持不变，

审定对象是同一原A_n(q)和已审Beta-normalized两状态，覆盖每个固定非零原有理方向、每个充分大good rational prime及其全部上方素理想。不包括完整Hankel可逆性、最后Smith层或低height系数构造。

## 1. 完整原S-state的primitive性

p>2n且p∤2T给s₀,s₂在每个𝔭|p均整。原Q_n=W_U^n(s₀+s₂X²)的normalized full-circle mean精确为1；对单项X^(2j)，该mean是整数binom(2j,j)。因此存在O_K中的两个系数a_n(U),b_n(U)，满足a_ns₀+b_ns₂=1。

所以s₀,s₂不可能同时落入任何𝔭。这是原规范给出的代数恒等式，并不需要假定某个transcendental圈矩为p-unit，也不依赖指定period关系。

在p/3+C<n<p/2−C、C≥3且p足够大时，n<p、2n<p、p<3n+1<2p、2p<6n+2<3p，且p²>6n+2。完整factorial公式于是给

v_p(b_n)=0+0+1−0−2=−1，v_p(B_n)=1。

排除导子primes后p在K不分歧、U,V在全部𝔭|p为units，所以pβ_n在每个𝔭为unit。乘上以上primitive S-state，便得p z_a(n)在每个𝔭都为primitive非零向量。没有将一个单角selected prime性质误推广到整个pO_K。

## 2. transfer、增量行极限与两个eigenlines

独立从已审R_n四个整数分子及完整η_n分子N₀,N₂重新取极限，得到正文R_infty及ell逐项正确。独立符号复算脚本及输出指纹见本轮来源记录。

对lower-triangular R_infty，写ell=(a,b)、对角为λ₂,λ₁、左下为c，则两行det为b[a(λ₁−λ₂)−bc]。直接因式分解给正文

−U(U−4)(U−1)(U+4)(U+8)[(U−4)³+432]/71663616。

在0<U<4时最后一因子>368；其余只有U=1可能为0。λ₁−λ₂=(U−1)(U+8)²/432，故U≠1时两eigenvalues不同，单角二行det非零等价于ell对两个eigenlines均非零。不能只以输出对dominant eigenline非零替代这一检查；本稿确检查了两条。

U=1只对应primitive conductor M=3。此时R_n左下项恒为0，物理初值z₀=(2,0)使第二坐标永远为0，所以实际state必须且可以降为一维。ell₀(1)=−5/64≠0，标量observability成立；没有对退化的虚假二维系统应用Vandermonde。

## 3. 所有角的完整2k谱分离

同一branch内部，U²/16严格递增、(4−U)³/432严格递减，故不同primitive角没有同branch equality。

任意cross equality，不论该branch是否为其角的dominant rate，都给27U_a²=V_b³。对原K的纯代数恒等式取norm，得到

3^(3h)Φ_M(−1)²=Φ_M(1)³。

若Φ_M(1)=1，立即不可能；若M为奇prime power p^k，则Φ_M(1)=p、Φ_M(−1)=1，迫p=3^h，从p为prime得p=3,h=1，仅M=3；若M为2的幂，两Φ值均为2，仍不可能。这覆盖全部M≥3。

因此M>3时所有保留角的2k个eigenvalues两两不同。q_aν_a均为非零K元素，所以每个eigenline的weighted observation也非零。把固定block diagonal极限矩阵对角化，D=2k行的极限observability matrix之det确为非零Vandermonde乘各observation坐标，再乘非零change-of-basis因子。

本证明对所有2k eigenvalues成立，而非从已知最大λ两两不同直接偷推。norm只作用于U,V的代数等式，未作用于未知period关系。

## 4. 真正的n依赖observation matrix不是零rational function

第j行E_(n+j)R_(n+j−1)…R_n作用于同一真实Z_n，严格输出ΔA_(n+j)(q)。finite j下，n/(n+j)→1、每个R_(n+i)→R_infty，所以nO_n逐行趋于上述非零极限矩阵。因此detO_n∼c n^(−D)，c≠0；尤其detO_n在K(n)中不是零函数。

堆叠state可能存在来自共轭或原对象的其它关系，这不影响论证：每个primitive角的两坐标已经是实际state，整个pZ_n必非零；invertible observation matrix不可能把任何非零实际子空间向量送为零。没有假定state的各坐标数值独立。

## 5. 有限坏素数、modular异常indices和每个素理想

R_n、η_n的分母只含固定整数及明确linear integer factors；有限个shifts及固定有理q均可由一个Q(n)∈Z[n]同时清除。U_a、ν_a为代数整数，因此QO_n∈Mat_D(O_K[n])。F=det(QO_n)为非零O_K polynomial。

排除Q非零leading coefficient的prime因子、F非零leading coefficient的norm的prime因子及原固定坏集合。这是固定于M,q的有限rational-prime集合。norm排除保证F的leading coefficient在每一个𝔭|p均非零，因而QF reduction在每个residue field中都不是零polynomial，degree至多同一个固定B。

不论residue degree是多少，nonzero polynomial在该field最多B个根。连续B+1个seed只要p>B便在prime subfield中两两不同，故对每个𝔭至少有一个seed使Q(n)F(n)为local unit；seed可依赖𝔭。这同时控制rational function poles与determinant zeros，而不只是避开det numerator的零点。

在该seed，Q(n)unit且F(n)unit，使O_n的entries在local ring整、det为unit。实际Observe等式遂将primitive非零pZ_n映为一个integral非零mod𝔭的output列。至少一个entry pΔA_(n+j)(q)是unit。p在K不分歧，所以对应valuation恰为−1。

这正是所有prime ideals的结论。它不要求相同index同时为所有𝔭的pivot，也不需要B₁(q)≠0；q的固定非零weights所可能引起的坏primes已被F leading norm的固定排除覆盖。

## 6. block量词及窗口边缘

对一个完全包含于声明interior窗口的block，取前B+1个seed，并保留每个seed后面的D−1个observation indices。L≥B+D+2留有充足余量；所有这些indices仍在同一block和primitive-state窗口内。C可一次取大于3并吸收固定shifts，不随p或n变化。

p充分大时所有seed互异modp、所需factorial floor区间成立，且窗口可容纳这种block。任意更长block包含上述长度的subblock，所以命题的“每个充分长连续block”确成立，不是仅在一个p窗口找到一次pivot。

独立exact检查另核准了p<1000的11719个interior factorial valuations全部为v_p(B_n)=1；这是实现校准，非无限素数证明的替代。

## 7. 算术使用边界

该结果无条件提供实际single-p单位pivot。若允许O_K整系数tail adjustment，可利用O_K→O_K/𝔭的surjection在一个指定𝔭消去所需single layer；若另要求系数限于Z，必须另外核验相应residue可由prime subfield实现，不能从此自动推得。

即使允许完整O_K coefficients，不同primes和不同ideals上的CRT同时解仍可能有很大coefficient height。observability只给单位pivot与bounded exceptional indices，不给小系数、全部real embeddings代价、最终非零小量、Hankel lower block满秩或最后Smith层。

结论：同一原数据的全方向、全good primes、全部上方素理想和每个固定长度block的exact single-p pivot定理通过；没有global coefficient-height或主猜想反证结论。
