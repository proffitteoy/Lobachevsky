# 实际 B 的 radical lift：一层猜想的精确反例与两个全参数切片

2026-10-01。已通过独立审读，见 [BROWN_RADICAL_LIFT_REVIEW_ZH.md](BROWN_RADICAL_LIFT_REVIEW_ZH.md)。只研究原 full-grid 整数矩阵 B，不修改冻结报告，不以另一个正 Gram 替换 B。本文所有新计算均为有限次精确有理数／整数运算；精确证书已独立复核，源证书指纹保留于审读中。没有以有限扫描外推一般结论。

## 0. 结论

在
\[
L\ge5,\quad a=L-2,\quad J\ge(a+1)D/2,\qquad
2a(J+D)<p\le2aJ+2(a+1)D
\tag{0.1}
\]
的原窗口内，**“B 的所有正 p-Smith 指数均等于 1”是假的**。精确反例为
\[
\boxed{(L,D,J,p)=(5,2,56,349),\qquad
\operatorname{SmithExp}_{349}(B)=(0,0,0,0,1,1,1,1,2).}
\tag{0.2}
\]
它并非小 shift 反例：J=56≥4，而且 348<349≤352。

更强地，本文给出两个完整参数切片：

- D=1、任意 L≥5、任意满足 (0.1) 的 J,p，指数恒为 (0,0,1,1)
- L=5、D=2、所有 J≥4 及窗口内素数 p，除 (J,p)=(56,349) 外，指数恒为 (0⁴,1⁵)；唯一例外为 (0.2)

一般 D 的实际下一层是 K′₀ 限制到 K₀ 的 p-整 radical 后的 Gram 判别式。该形式虽在实数上正定，其模 p 判别式确能消失；(0.2) 正好发生这种消失。本文不据此声称任意大 D 的指数高度或总质量已求出，也不把 B 的 lift 当成原 A 的剩余层。

## 1. 原矩阵的 p-整变形和真实第一 lift

记
\[
 n=2J+j+l,\quad h=i+k,\quad m=Ln+h,\quad b=an+h,
\]
并定义同一 N=(D+1)² 维矩阵族
\[
 (K_\varepsilon)_{(i,j),(k,l)}
 =\binom{2n}{n}\binom{m-p+\varepsilon}{2n}
 =\frac1{n!^2}\prod_{r=0}^{2n-1}(m-p+\varepsilon-r).
\tag{1.1}
\]
由于 2n<p，它属于 Mat_N(Z_(p)[ε])；且 **B=K_p**，所以
\[
 B\equiv K_0+pK'_0\pmod{p^2}.
\tag{1.2}
\]
在 (0.1) 中，p≤m<2p。下界来自大 shift 条件；上界由
\[
2p-m_{\max}>2(a-2)(J+D)-2D>0
\]
得到。因此 b<p 时 r₀=m−p 是 0,…,2n−1 中唯一的零因子位置，给出精确式
\[
 K_0=0,\qquad
 K'_0=(-1)^{p-b-1}\frac{(m-p)!(p-b-1)!}{n!^2}.
\tag{1.3}
\]
这里出现的所有阶乘参数都小于 p；每个 (1.3) 单独是 p 单位，但其 determinant 未必是单位。

置
\[
 w=i+aj,\quad W=(a+1)D,\quad c=p-2aJ,
\]
则 c 为奇数，2aD<c≤2W，且 b<p 等价于 w+w′<c。定义
\[
\mathcal L=\{(i,j):2w<c\},\qquad
\mathcal H=\{(i,j):2w>c\},\quad H=|\mathcal H|.
\]
K₀ 的 low×low 块精确为零，写成
\[
K_0=\begin{pmatrix}0&C\\C^t&G\end{pmatrix}.
\tag{1.4}
\]

### 1.1 饱和边界秩时的全参数判据

假设边界构造给 C 的 H 阶 p-单位 minor。于是 K₀ 在 Q 上和 F_p 上的秩都恰为 ρ=2H，且存在 p-整、饱和、支撑在 low 的 kernel 基 Z，其列数为 r=N−2H。取该单位补块作精确 Schur 消元，得到
\[
 B\sim_{Z_p}U\ \oplus\ p\bigl(R+pE\bigr),
 \qquad U\in\mathrm{GL}_{2H}(Z_p),\quad
 R=Z^tK'_0Z,\quad E\in\mathrm{Mat}_r(Z_p).
\tag{1.5}
\]
这里可先用同一个 p-整基变换把 K₀ 化成 U₀⊕0，再应用 (1.2)；非对角块均含 p，其 Schur 修正从 p² 开始。因此 (1.5) 是原 B 的实际同格等价，不是任意 lift 的模型。

特别，在 detB≠0 时：
\[
\#\{\text{B 的指数}\ge2\}
 =r-\operatorname{rank}_{F_p}(R\bmod p),
\tag{1.6}
\]
而所有正指数等于 1 **当且仅当** detR 是 p 单位。若 B 奇异，可将零 invariant factor 的指数记为 ∞，同一计数仍成立。

### 1.2 D+1 被 a 整除时，边界秩确实饱和

设 D+1=as。写 w=aq+r₀，0≤r₀<a，则
\[
\mu_D(w)=\#\{u\in[0,s-1]:q-u\in[0,D]\}.
\tag{1.7}
\]
故 μ_D(w) 在 w≥D 的区间单调不增。对任一 high 权 w，互补权 v=c−w 满足
\[
 D\le(a-1)D<v\le w\le W,
\]
所以 μ_D(v)≥μ_D(w)。按冻结报告的边界 Hankel 单位块构造，可匹配每一个 high 指标；总单位 minor 阶数正好为 2H。于是 (1.5)–(1.6) 无附加 generic 假设地适用于这个参数子族。

## 2. 正定性成立，但不能消除模 p 判别式

p 为奇数且 b=2aJ+w+w′，故 (1.3) 的符号为 (−1)^(w+w′)。令
\[
d\mu(z)=\frac{dz}{\pi\sqrt{z(4-z)}}\quad(0<z<4),
\qquad
 F_{ij}(x,z)=x^i\left(\frac{x^Lz}{(1+x)^2}\right)^j.
\]
由 beta-prime 积分与 μ(z^n)=binom(2n,n)，在 low×low 上有精确恒等式
\[
 (-1)^{w+w'}(K'_0)_{(i,j),(k,l)}
 =\int_0^\infty\int_0^4 F_{ij}F_{kl}
 \frac{x^{2LJ-p}z^{2J}}{(1+x)^{4J+1}}\,d\mu(z)\,dx.
\tag{2.1}
\]
x→0 时指数非负；x→∞ 时指数为 −c−1+w+w′<−1，故各项收敛。F_ij 在开区域上实线性无关，正权重的 Gram 为正定。对角符号变换不改变正定性，故 K′₀ 在 low 上本身正定，R=Z^tK′₀Z 也正定。

因此 detR>0 是严格的实数结论，但 detR mod p 可为零。允许 D、p 变化时，更不能把这称为仅排除一组固定坏素数。下面的实际反例正是这种判别式消失，而非 entry 的阶乘出现新的 carry。

## 3. D=1 的全 L、全 J 一层定理

D=1 时 c 的唯一可能奇数为 2a+1。四个权是 0,1,a,a+1；K₀ 的单位补块是权 a,a+1，exact radical 是权 0,1。置
\[
 \alpha=4J-2a>0,\quad\beta=2a+1,\quad
 C_0=\frac{(4J-2a-1)!(2a)!}{(2J)!^2}.
\]
取掉对角符号，radical derivative 除以 C₀ 后是 beta-prime 的前二阶 moment Gram，其 determinant 为
\[
\frac{\alpha(\alpha+\beta-1)}{(\beta-1)^2(\beta-2)}
=\frac{(4J-2a)\,4J}{4a^2(2a-1)}.
\tag{3.1}
\]
C₀ 是 p 单位；(3.1) 的各个正整数因子也都小于 p。因此 detR 是 p 单位，(1.5) 给
\[
\boxed{D=1:\quad\operatorname{SmithExp}_p(B)=(0,0,1,1).}
\tag{3.2}
\]
这是参数恒等式和明确整数范围的证明，不是小值验证。

## 4. D=a−1 的显式有理判别式

D=a−1 时，每个权 0,…,W=a²−1 恰对应一个原基向量。设
\[
 r=c-W>0.
\]
K₀ 的前 r 行列（权 0,…,r−1）精确为零；其余 2H=N−r 个指标的主块按逆序边界成为三角形，反对角线均是中央二项式单位。因此 exact radical 恰为这些前 r 个 coordinate 向量。

令 P={(i,j):i+aj<r}。置
\[
 A=4J-c+1,\quad G=2J+1,\quad
 C_0=\frac{(4J-c)!(c-1)!}{(2J)!^2}.
\]
对 (i,j),(k,l)∈P，写 q=j+l，h=i+k，u=h+aq。去掉对角符号后的 derivative 除以 C₀ 为
\[
 \frac{(-1)^u(A)_{Lq+h}}{(1-c)_u(G)_q^2}.
\tag{4.1}
\]
由于 2aJ=p−c，模 p 可把 (A,G) 换成
\[
 A_*=1-\frac{Lc}{a},\qquad G_*=1-\frac ca.
\]
定义完全显式的有理矩阵
\[
 \mathcal R_{(i,j),(k,l)}
 =\frac{(-1)^u(1-Lc/a)_{Lq+h}}
 {(1-c)_u(1-c/a)_q^2}.
\tag{4.2}
\]
所用分母在所讨论的合法 p 处为单位，因为 (4.1) 的阶乘范围小于 p。因此
\[
\det(K'_0|_{\ker K_0})\equiv C_0^r\det\mathcal R\pmod p.
\tag{4.3}
\]
这给出了原 B 的真实、可逐参数审计的 first-lift determinant。它本身没有保证 det𝓡 的分子只含小素数。

## 5. L=5、D=2 的完整 moving-window profile

现在 a=3，J≥4。窗口为 6J+12<p≤6J+16；可能的奇数为 6J+13、6J+15，后者被 3 整除。因此窗口内素数必为
\[
 p=6J+13,\qquad c=13,\quad W=8,\quad r=5.
\]
exact radical 的有序基为
\[
 (0,0),(1,0),(2,0),(0,1),(1,1).
\]
将 L=5,a=3,c=13 代入 (4.2)，即 A_*=-62/3，G_*=-10/3。精确 5×5 有理 determinant 为
\[
\begin{split}
\det\mathcal R
&=\frac{29341602689017060352224278201023}
{2820170629408650634219950000}\\
&=\frac{31^4\cdot47\cdot53^2\cdot59^3\cdot349\cdot887\cdot4451\cdot850403}
{2^4\cdot3^{35}\cdot5^5\cdot7\cdot11^5}.
\end{split}
\tag{5.1}
\]
附录脚本直接由 (4.2) 用有理消元验证 (5.1)，并用试除到平方根验证所列分子因子均为素数。

合法 p≥37 且 p≡1 mod6。分子素因子中只有 31、349 为 1 mod6；31 对应 J=3，不合法。因此只要 (J,p)≠(56,349)，(4.3) 的 determinant 为单位，由 (1.5) 得到
\[
 \operatorname{SmithExp}_p(B)=(0,0,0,0,1,1,1,1,1).
\tag{5.2}
\]
剩下的唯一点由下一节的第二 lift 完整决定。

## 6. (L,D,J,p)=(5,2,56,349) 的小整数证书

按 j 优先、i 次之排列九个原基向量，权依次为 0,…,8。令 I={0,…,4}，T={5,…,8}，把原 B 分块为
\[
 B=\begin{pmatrix}Y&X\\X^t&U\end{pmatrix}.
\]
Y、X 的全部条目都含 p。直接从原公式计算得
\[
 U\bmod349=\begin{pmatrix}
0&0&0&101\\0&0&312&104\\0&312&104&302\\101&104&302&41
\end{pmatrix},\qquad \det U\equiv283\pmod{349}.
\tag{6.1}
\]
定义原 B 的 divided Schur block
\[
 Q=\frac{Y-XU^{-1}X^t}{349}.
\]
要算 Q mod349²，只需原 entries mod349³，且可使用短式
\[
 Q\equiv\frac Y{349}
 -349\left(\frac X{349}\bmod349\right)
 (U\bmod349)^{-1}
 \left(\frac {X^t}{349}\bmod349\right)
 \pmod{349^2}.
\tag{6.2}
\]
结果为
\[
Q\equiv
\begin{pmatrix}
106863&117790&63073&41040&54688\\
117790&41784&28369&93078&6962\\
63073&28369&45618&68386&94145\\
41040&93078&68386&63953&86162\\
54688&6962&94145&86162&29958
\end{pmatrix}\pmod{121801}.
\tag{6.3}
\]
其模 349 的矩阵为
\[
\begin{pmatrix}
69&177&253&207&244\\
177&253&100&244&331\\
253&100&248&331&264\\
207&244&331&86&308\\
244&331&264&308&293
\end{pmatrix}.
\tag{6.4}
\]
(6.4) 的 kernel 是向量 (156,292,10,12,1)^t 张成的一维空间；前 4×4 主 minor determinant 为 329 mod349。

记 V 为 (6.3) 的前 4×4 主块，z 为最后一列的前四项。再次作单位 Schur 消元：
\[
 Q_{55}-z^tV^{-1}z
 \equiv108539=349\cdot311\pmod{349^2},\qquad311\not\equiv0.
\tag{6.5}
\]
故 U 给四个指数 0；349Q 给四个指数 1 和一个指数 2，严格证明 (0.2)。同时得到独立的 determinant 余数校验
\[
 v_{349}(\det B)=6,\qquad
 \frac{\det B}{349^6}\equiv283\cdot329\cdot311\equiv96\pmod{349}.
\tag{6.6}
\]
无需打印或因式分解整个 6768-bit 的 detB。

## 7. 由此能说什么，仍缺什么

本文完成了实际 B 的第一 lift 定义、一个广泛饱和秩子族的精确判据，以及 D=1 和 L=5,D=2 的全参数 profile。反例证明：即便边界 matching 完全饱和、kernel 有最简单的 coordinate 基、全部 derivative entry 阶乘参数小于 p，positive Smith 层仍可有高度 2。

一般参数仍需控制 (1.5) 的实际判别式及更高 Schur 层。实正定性只给 rational 非零，不能排除 determinant cancellation；(5.1) 显示这些额外因子确实出现。本反例不证明任意大的指数高度，不给任意大 D 的额外 valuation 渐近量，也不直接给完整 stack [A;B] 的正指数下界。原 A 的 radical lift 还有自己的修正，须单独计算。

本文没有调用某个尚未匹配假设的 Jantzen、Jacobi 或特殊函数定理；beta-prime 表示由 Euler beta 积分直接验证，其作用止于实正定性。
