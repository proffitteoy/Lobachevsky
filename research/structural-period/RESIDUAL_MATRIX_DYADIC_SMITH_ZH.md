# 完整 2-adic 矩阵条件数：Krawtchouk–Cauchy 因子与最终 determinant 赋值

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。状态：已经独立逐式审读通过，见 [RESIDUAL_MATRIX_DYADIC_SMITH_REVIEW_ZH.md](RESIDUAL_MATRIX_DYADIC_SMITH_REVIEW_ZH.md)。依赖RESIDUAL_G2_IDENTIFICATION_ZH.md的同对象识别及已知G₂无理性；不以逐entry小量代替矩阵条件数。

## 0. 主结论

令N≥2B为偶数、1≤S≤B，取同一个连续行 n=N,…,N+S−1，原Catalan消去器Π_i=∏_(h=1)^B(2(i+h)+1)²。记真实residual的period系数矩阵为A，即R(z)=Az+B₀。

首先证明一个完整、精确的2-adic系数determinant公式：
\[
\boxed{v_2(\det A)=SN+C_S,\qquad
C_S=S(S-1)+2v_2(F_S).}
\tag{0.1}
\]
更强地，把A除去显式行、列因子，再作行有限差分并除以r!，剩余矩阵属于GL_S(Z₂)。因此是完整Smith/条件数控制。

若G=a/q为固定假想有理值，令κ=v₂(a−qG₂)，由已知G₂无理性知κ有限。只要
\[
v_2(N!)-1-v_2((S-1)!)>v_2(G-G_2),
\tag{0.2}
\]
便有同一个真实minor的精确赋值
\[
\boxed{v_2(q^S\det R(G))=SN+C_S+S\kappa.}
\tag{0.3}
\]
特别是N=2B、S=⌊B/20⌋时，(0.2)最终必成立。因此全部dyadic求和消去的二次主量精确为旧C_S之外的2BS，而不是未界定的任意二次内容。

即使把这个完整2部都剥掉，同时使用所有真实odd termwise gcd，原实主项仍给剩余整数的增长下界
\[
L(1/20)-\tfrac1{10}\log2>0.1325.
\tag{0.4}
\]
所以这关闭了“仅靠更大的2-adic求和消去”修好同一证书的方向。odd primes中真正求和之后的消去仍未控制。

## 1. 同一个period系数矩阵

原T_m(z)=(-1)^m(z−Σ_(k<m)(−1)^k/(2k+1)²)。高差分消掉列递推产生的低次多项式后，G系数为
\[
A_{a,j}=(-1)^j\sum_{i=0}^{N+a}\binom{N+a}{i}
\frac{\Pi_i}{2(i+j)+1},\quad0\le a<S, 1\le j\le S.
\tag{1.1}
\]
除去列符号，记\widetilde A。令U=N+S−1、K=S(S−1)/2。定义整数多项式权
\[
\omega(i)=\frac{\Pi_i}{\prod_{j=1}^S(2(i+j)+1)}.
\tag{1.2}
\]
它作为2i的多项式，是2B−S个奇常数线性因子的乘积。

连续Pascal和Cauchy精确因子化给
\[
\det\widetilde A=
2^{2K}F_S\frac{\prod_{a=0}^{S-1}(N+a)!}{(U!)^S}\det H^\omega,
\tag{1.3}
\]
\[
H^\omega_{k,l}=\sum_{i=0}^U\binom Ui i^{k+l}\omega(i),\quad0\le k,l<S.
\]
这里仍是同一个A，不改minor。式(1.3)由Cauchy–Binet展开直接得出，因为detH^ω=Σ_I V(I)²∏_(i∈I)binom(U,i)ω(i)。

## 2. Krawtchouk正交基：全部常数自足核对

定义Krawtchouk多项式K_k(i)为
\[
(1-z)^i(1+z)^{U-i}=\sum_{k=0}^U K_k(i)z^k.
\tag{2.1}
\]
它关于i的最高系数是(−2)^k/k!。两个生成函数相乘并对i求二项式和，得到
\[
\sum_{i=0}^U\binom Ui
(1-z)^i(1+z)^{U-i}(1-w)^i(1+w)^{U-i}
=2^U(1+zw)^U.
\]
逐系数比较，
\[
\sum_{i=0}^U\binom Ui K_k(i)K_l(i)
=2^U\binom Uk\delta_{k,l}=:h_k\delta_{k,l}.
\tag{2.2}
\]
从同一个生成式求导还得乘法递推
\[
2iK_k(i)=UK_k(i)-(k+1)K_{k+1}(i)-(U-k+1)K_{k-1}(i).
\tag{2.3}
\]
端点不存在的K_(−1)、K_(U+1)取0。记这个“乘以2i”的整数矩阵为J，列k对应(2.3)右侧系数。

若Ω(X)=∏奇常数线性因子(X+c)，使ω(i)=Ω(2i)，令C为Ω(J)的前S行、前S列principal block。则加权Krawtchouk Gram矩阵为diag(h₀,…,h_(S−1))·C。

从单项式到Krawtchouk基的determinant为(−1)^K2^K/F_S，所以
\[
\det H^\omega=\frac{F_S^2}{2^{2K}}\left(\prod_{k=0}^{S-1}h_k\right)\det C.
\]
代回(1.3)，并用
\[
\prod_{k=0}^{S-1}\binom Uk=
\frac{(U!)^S}{F_S\prod_{a=0}^{S-1}(N+a)!},
\]
全部阶乘精确相消，得到
\[
\boxed{\det\widetilde A=2^{SU}F_S^2\det C.}
\tag{2.4}
\]
剩下只需判断这个整数矩阵C模2是否可逆。

## 3. C模2恰为unit：不借用实正性

由(2.3)，J模2满足J²=0，具体分两种情况：

- U偶：对偶数k，J把第k个基向量映到相邻奇数位置；对奇数k映为0。因此J²=0，任意principal截断仍平方为0
- U奇：J按(0,1)、(2,3)、…分成二维块，每个块模2为[[1,1],[1,1]]，其平方为0

Ω是L=2B−S个奇常数线性因子的乘积，所以
\[
\Omega(J)\equiv(I+J)^L\equiv I+(S\bmod2)J\pmod2.
\tag{3.1}
\]
若S偶，C≡I。若S奇，因为N偶，U=N+S−1也偶，C≡I+J_S且J_S²=0，也可逆。因此
\[
\boxed{\det C\in\mathbb Z_2^\times.}
\tag{3.2}
\]
由(2.4)，v₂detA=SU+2v₂F_S=SN+C_S，证明(0.1)。

这里只使用N偶；N奇且S奇时此mod2结论会失败，所以不能删掉N的奇偶条件。

## 4. 完整Smith控制，不使用det粗界作inverse界

对(1.1)先去列符号，再作第k次列前向差分。精确提出(−2)^k k!后，余下binomial和的多项式权为
\[
Q_k(i)=\frac{\Pi_i}{\prod_{h=1}^{k+1}(2(i+h)+1)}.
\]
该权的falling-factorial系数d_(k,l)含2^l。于是
\[
\sum_{i=0}^n\binom ni Q_k(i)=2^n M_k(n),
\quad M_k(n)=\sum_l\frac{d_{k,l}}{2^l}(n)_l\in\mathbb Z[n].
\tag{4.1}
\]
记M=[M_k(N+a)]_(0≤a,k<S)。这把A写成显式行2^(N+a)、显式列(−2)^k k!、整数三角列变换及M的乘积。

由(0.1)，M的determinant赋值恰为v₂(F_S)。对它作整数unimodular行变换，第r行改成Δ_n^rM_k(N)。因为M_k是整数系数多项式，Δ^rM_k(N)可整除r!。定义
\[
H_{r,k}=\Delta_n^rM_k(N)/r!\in\mathbb Z.
\tag{4.2}
\]
除去这些r!后，detH是奇数，故
\[
\boxed{H\in GL_S(\mathbb Z_2).}
\tag{4.3}
\]
因此M的逆矩阵条件数损失最多是v₂((S−1)!)，而不是v₂detM约S²/2。这个区别是完整矩阵扰动成立的关键。

## 5. 把factorial余项送入同一基

RESIDUAL_SUM_DYADIC_ZH.md证明，在特定2-adic值G₂处，第n行的每个entry含2^(n−1+v₂(n!))；同样的列差分还保留(−2)^k k!。

因此将R(G₂)与A施加完全相同的列变换，除同一行2^n及列(−2)^k k!后得到E₀，其每项赋值至少v₂(N!)−1。

再施加§4的整数行差分并除r!，最多损失v₂((S−1)!)；最后H⁻¹在Z₂中，不再损失。于是
\[
\boxed{V=M^{-1}E_0\in
2^{\lambda_{N,S}}\operatorname{Mat}_S(\mathbb Z_2),
\quad\lambda_{N,S}=v_2(N!)-1-v_2((S-1)!).}
\tag{5.1}
\]
这才是A⁻¹R(G₂)在一个共同列基中的真实算子界。不是从entrywise factorial下界直接相除。

原恒等式R(G)=Aδ+R(G₂)，δ=G−G₂，给出基底不变的精确determinant关系
\[
\frac{\det R(G)}{\det A}=\det(\delta I+V).
\tag{5.2}
\]
若λ_(N,S)>v₂δ，则I+δ⁻¹V≡I mod2，det是2单位。所以
\[
v_2(\det R(G))=v_2(\det A)+S v_2\delta.
\tag{5.3}
\]
G₂的已知无理性保证固定有理G时δ≠0。乘q^S即得(0.3)。

N=2B、S≤B/20时，λ_(N,S)≥2B−S−O(logB)→∞，所以条件最终成立。δ的2-adic接近度只影响初始阈值和O(B)项，不改变二次系数。

## 6. 与旧内容、termwise barrier的完整去重

先前已剥去的内容是v₂(F_D)+C_S；(0.3)说明真实determinant在2处的最终内容为C_S+2BS+Sκ。故相对于原primitive scalar新增的二次收益正好是2BSlog2，Sκ只是O(B)。

SUM_DYADIC的E_(B,S)是一个普适下界，不能再叠加到这个精确内容上；它已包含在最终式内。

RESIDUAL_TRUE_TERMWISE_GCD_ZH.md的odd部分已经证明
\[
\liminf\frac{\log|m_{B,S}|-C_S\log2-\sum_{p\text{ odd}}g_p^{\rm term}\log p}{B^2}
\ge L(1/20).
\]
现在把2处换成真实求和后的完整赋值(0.3)，并加入固定q的Slogq，得到
\[
\boxed{\liminf\frac{\log|Z_B^{(2,\mathrm{term\ odd})}|}{B^2}
\ge L(1/20)-\frac{\log2}{10}>0.1325,}
\tag{6.1}
\]
其中整数Z_B^(2,term odd)使用2处真实总和内容、奇素数处所有真实terms的gcd。这说明仅2处的最终求和消去也不能关闭该证书。

没有由此给奇素数处总和的赋值上界。最后可能的改善仍在odd primes的真正求和后消去，或另一辅助构造。一般Milnor猜想及实Catalan无理性均仍未证明。

严格常数区间由[有理数验证脚本](residual-minor-constants/verify_matrix_dyadic_constant.py)及其[证书](residual-minor-constants/matrix_dyadic_constant_certificate.json)复核：使用已审 L(1/20) 区间与 log(2) 的有理级数包络，得到 (0.13252710919, 0.13252710921)。
