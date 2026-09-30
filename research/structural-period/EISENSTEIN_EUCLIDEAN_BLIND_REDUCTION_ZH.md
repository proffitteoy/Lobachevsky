# 原 forcing 的 blind family：有限 Euclidean 递推与全参数零判定

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。对象是原有理方向 c 的已审 rational cocycle。本文给固定 (M,r) 后对全部参数 q 的有限分段算法，输出对未知 c 也有效的两行系数矩阵。它不宣称已证明每个假想 relation 方向都能找到 escape，也不以原 forcing 的任何排除结论限制新增 period-neutral forcing。

输入来自 [EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)。精确数值递推实现为 [euclidean_bernoulli.py](eisenstein-cocycle-qa/euclidean_bernoulli.py)，符号 floor 证书实现为 [symbolic_blind.py](eisenstein-cocycle-qa/symbolic_blind.py)。实现校对只用于排错；以下终止与恒等式证明独立于有限参数试验。

## 1. Blind 参数与第一步的完整恒等式

令 N=4M，1≤r<N，gcd(r,N)=1，d=Nq+r，q≥0。记
\[
 C=4Nd^3,\quad D=1+2Nd,\quad A=1-2Nd+4N^2d^2.
\]
则 AD≡1 mod C。核的两条件是 R_C(A)=R_C(D)=0，Kummer character 为 1−r² mod J；在固定 residue 类中它不随 q 变化。

精确有
\[
 \lfloor C/D\rfloor=2d^2-q-1,\qquad
 C-(2d^2-q-1)D=2d(N-r)+q+1.
\]
余数为正且小于 D，因为差为 2dr−q>0。故这不是仅有 leading term 的近似。

第一步后两个量都为线性多项式：
\[
 D=(2N^2)q+(2Nr+1),\quad
 R=(2N(N-r)+1)q+(2r(N-r)+1).
\]
其系数行列式精确为 −1。后续 leading-coefficient Euclid 因而互素；但每一个实际商仍须保留完整 floor 不等式，不能只看此行列式就省略参数阈值。

## 2. Bernoulli 和缩为三个整数 floor 矩

对 0<θ=j/M<1/2、x∈[0,1)，周期 Bernoulli 恒等式为
\[
 B_2(x+\theta)-B_2(x-\theta)
 =(4\theta-2)x+2(x-\theta)_+-2(x-1+\theta)_+.
\]
设 v 为被计算 R 的逆参数，即计算 R_C(A) 时 v=D，计算 R_C(D) 时 v=A。对正偶数 n，定义
\[
 H_n=\sum_{k=0}^{n-1}(-1)^k\overline B_1(vk/C),\qquad
 K_n=\sum_{k=0}^{n-1}(-1)^kk\overline B_1(vk/C).
\]
令 a=Cj/M、b=C−a，二者均为偶数。第 j 个原方向系数精确为
\[
 \boxed{\mathcal R_j(C,v)=\frac1C\left[(4j/M-2)K_C
 +2\{K_b-K_a+(b-a)H_C+aH_a-bH_b\}\right].}
\]
于是 R_C(A)=Σc_j𝓡_j(C,D)，R_C(D)=Σc_j𝓡_j(C,A)。没有把未知方向 c 固定成某个样本。

现在令
\[
 F_{01}(n,a,b;m)=\sum_{k<n}\left\lfloor\frac{ak+b}{m}\right\rfloor,
\quad F_{11}=\sum_{k<n}k\left\lfloor\frac{ak+b}{m}\right\rfloor,
\quad F_{02}=\sum_{k<n}\left\lfloor\frac{ak+b}{m}\right\rfloor^2.
\]
拆偶奇后，记 E_i=F_i(n/2,v,0;C/2)、O_i=F_i(n/2,v,(v−1)/2;C/2)，则
\[
 H_n=-vn/(2C)-E_{01}+O_{01}+1/2,
\]
\[
 K_n=-vn(n-1)/(2C)-2E_{11}+2O_{11}+O_{01}+n/4.
\]
H 的 1/2 是 sawtooth 在整数点取零的修正，不能漏掉。偶奇拆分使用 v 为奇数；分母 C/2 的压缩是精确的整数 floor 等式。

## 3. 三矩的 Euclidean reciprocity

先写 a=αm+a₀、b=βm+b₀，0≤a₀,b₀<m。设 S₁=n(n−1)/2、S₂=n(n−1)(2n−1)/6，低位三矩为 f。则
\[
 F_{01}=\alpha S_1+\beta n+f_{01},\quad
 F_{11}=\alpha S_2+\beta S_1+f_{11},
\]
\[
 F_{02}=\alpha^2S_2+2\alpha\beta S_1+\beta^2n
 +2\alpha f_{11}+2\beta f_{01}+f_{02}.
\]
a₀=0 时低位矩全为零。否则设
\[
 Y=\lfloor(a_0(n-1)+b_0)/m\rfloor,
 \quad Z_i=F_i(Y,m,m-b_0+a_0-1;a_0).
\]
通过数格点的阈值 ceil((mj−b₀)/a₀)，直接得到
\[
 f_{01}=nY-Z_{01},\quad
 f_{11}=YS_1-(Z_{02}-Z_{01})/2,
\quad f_{02}=nY^2-2Z_{11}-Z_{01}.
\]
新的 modulus 是 a₀<m，所以对于任意具体整数输入，算法严格终止；不遍历 C 个 residue。

交替求和实际使用 C/2。写 d=2Ns+R（R=r 或 r+N），有更适合该递推的精确第一步：
\[
 \lfloor(C/2)/D\rfloor=d^2-s-1,
\quad R_1=d(2N-R)+s+1.
\]
D 与 R₁ 的线性系数行列式同样是 −1。对逆参数 A 可以直接使用三矩算法，也可以从 AD≡1 mod(C/2) 的逆 Euclidean 链得到相同的有限 modulus 链。

## 4. 固定 (M,r) 的有限分段与显式整数阈值

以下规定使“有限分段”成为可检验算法，而非只看 leading coefficients。

每次需要 floor(P(s)/Q(s)) 时，先作有理多项式长除法 P=UQ+V，deg V<deg Q。取 U 各非恒定系数分母的公倍数 h，分成 s=hz+e、0≤e<h。每段上 U 的非恒定部分为整数系数多项式，常数的小数部分 δ 固定。

- 若 δ∈(0,1)，足够大时 floor(P/Q)=U−δ。
- 若 δ=0、V 最终为正或零，floor(P/Q)=U。
- 若 δ=0、V 最终为负，floor(P/Q)=U−1。

最后一条是整数边界处的小余项修正，不可省略。对拟取的整多项式商 F，记录完整多项式 W=P−FQ，并要求 Q>0、W≥0、Q−W>0。阈值显式取这些多项式的正性阈值最大值。对于 leading coefficient 正的非零多项式 p，
\[
 z>1+\max_{i<\deg p}|p_i/p_{\deg p}|
\]
保证在全部根之外且符号为正；取大于右端的整数即可。W 恒零单独允许。符号实现逐条保存 P/Q、F 与这个整数阈值。每次进入三矩递推时，若 n 不是恒零多项式，还必须对 n>0 单独登记同样的显式整数阈值；不能仅凭符号 n≠0 排除某个参数处 n=0。恒零 n 直接返回三个零。

阈值以下只有明确有限个整数，逐个运行精确整数 Euclidean 递推处理。这是由全参数证明给出的有限例外集合，不是拿有限扫描猜测无限区间。

终止证明：同次数 modulus 对的 leading coefficients 按普通有理数 Euclid 下降，有限步后次数降低；leading ratio 恰为整数而 floor 少1 的边界情形至多再作一步就降次数。不同次数时先长除，按有限 residue 类分支；每支若保留与 divisor 同次数的余项，其 leading ratio 为固定有理小数，仍归入刚才的有限 Euclid 链。次数非负，故只有有限层、每层有限分支。三矩中的 n 与 b 只增加同一层的有限 floor 分段，不改变 modulus 次数下降。因此固定 (M,r) 后，整个分段树有限。

## 5. 两和同零的确切输出，含未知方向

每个终止段给 q=hz+e、z≥Z₀，以及一个两行、φ(M)/2 列的有理函数矩阵 𝓜(z)。其列由 §2 的公式直接输出，满足
\[
 (R_C(A),R_C(D))^T=\mathcal M(z)c.
\]
统一清掉非零的 C² 及固定有理系数分母后，得到整数多项式矩阵 P(z)，零空间不变。

- 固定原有理方向 c：计算 P(z)c 的两个多项式 gcd。若不同时恒零，全部合法整数根由该固定多项式的根界与精确代入判定；若同时恒零，整段所有 z≥Z₀ 都在 kernel。
- c 也未知：输出 P(z) 本身及其秩分层。从最大非零阶开始，分别对同一阶全部子式取 gcd；其根给该阶的有限秩跳点，再逐阶处理剩余点；在其余参数上用有理函数高斯消元给 ker P(z)。若需判断固定 c 是否在整段恒消，取 P 的所有系数矩阵的共同核。这保留了所有方向，不把 generic rank 当作统一非零。
- Kummer 条件只需另外检查 1−r²≠0 mod J。原 forcing 的 escape 问题是上述零空间与真实 relation 方向的比较；算法不预设后者。

因此已完成的是一般 (M,r,c) 的有限精确判定程序与终止证明。尚未将所有 M 的输出化成一个统一闭式，也没有证明此 blind family 覆盖每个假想 relation 方向。新增 neutral forcing 的 kernel 必须另行计算。

## 6. 实现校对范围

整数程序独立实现 §2–§3；符号程序实现 §4 的 floor 分段和完整阈值证书。M=5,r=3 的证书文件 [blind_M5_r3_certificates.json](eisenstein-cocycle-qa/blind_M5_r3_certificates.json) 仅作全参数算法的实例及实现回归，不替代一般证明。其各分段矩阵是由符号递推推导，而非数值插值；另以精确整数程序核对有限阈值以下的例外。

实例证书已完成：M=5,r=3，q=10z+e（e=0,…,9），各段完整 floor 阈值依次为 3,4,3,4,4,4,4,5,5,6。在这些无限区间上，det 𝓜 为下列常数除以 d³：
\[
 2/25,-3/25,-239/5,-23/5,87/5,
 98/25,707/25,-27/25,9/25,-7/25.
\]
全部非零。阈值以下的明确有限例外用同一整数递推精确检验也无零行列式，结果保存在 [blind_M5_r3_validation.json](eisenstein-cocycle-qa/blind_M5_r3_validation.json)。因此这个固定 (M,r) 的整个 blind family 不固定任何非零原有理方向，尽管其 Kummer character 非零。此实例不是一般 M 的 no-go，也不限制扩大后的 neutral 空间。
