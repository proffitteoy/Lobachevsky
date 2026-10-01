# 实际整数 period 矩阵 B：完整小阶 Smith 障碍与可证明的大单位块

2026-10-01。新研究，已通过独立审读，见 [BROWN_B_EXACT_DETERMINANT_OBSTRUCTION_REVIEW_ZH.md](BROWN_B_EXACT_DETERMINANT_OBSTRUCTION_REVIEW_ZH.md)。独立于旧 R26 冻结目录。所有结论都作用于原 full-grid 的整数矩阵
\[
 B_{(i,j),(k,l)}=\binom{2n}{n}\binom{Ln+h}{2n},\qquad
 n=2J+j+l,\quad h=i+k,
\]
其中 \(0\le i,j,k,l\le D\)、\(J\ge0\)、\(L\ge2\) 为整数，\(N=(D+1)^2\)。没有把它替换成 Hermitian coefficient Gram。

## 0. 结果及边界

1. **完整精确族。** 当 \(D=1,J=0\) 时，全部 \(L\ge2\) 的整数 Smith 形为
   \[
   \boxed{\operatorname{SNF}(B)=\operatorname{diag}
   \bigl(1,2,2,|L(L+1)(L^2-5L+3)|\bigr).}
   \tag{0.1}
   \]
   特别 \(L=7,p=17\) 时所有 entry 的阶乘参数都小于 \(p\)，但 \(B\bmod17\) 的秩为 3，且有一个正 Smith 指数 1。故“entry 没有 factorial carry 就推出 det B 是单位”的捷径是假的。
2. **任意参数的大单位 minor。** 令
   \[
   K=\lfloor D/L\rfloor,\quad n_*=\max\{2J,\lceil D/2\rceil\},
   \quad T=L n_*+D+LK,
   \]
   \[
   R=(K+1)(D+1)-\frac{LK(K+1)}2.
   \]
   则对每个素数 \(p>T\)，实际 \(B\) 存在一个 \(R\times R\) 的 \(p\)-单位 minor。因此
   \[
   \boxed{\operatorname{rank}_{\mathbf F_p} B\ge R
   =\frac{D^2}{2L}+O_L(D).}
   \tag{0.2}
   \]
   对同一原 stack \([A;B]\)，其正 Smith 指数个数至多 \(N-R\)。这只控制个数，不控制正指数总量。
3. 构造中压缩矩阵的 determinant 有完整阶乘乘积式，见 (4.4)。这不是整个 \(\det B\) 的乘积式；本文不声称已求出一般 \(D,J,L,p\) 的完整 rank/Smith profile。

## 1. 保留真实 B 的 unimodular 径向差分

令形式变量
\[
 s=1+x+y,\quad r=s-1=x+y,\quad t=\frac{s^L}{xy},
\qquad \Lambda(P)=\operatorname{CT}_{x,y}P.
\]
原矩阵是基 \(s^i t^j\) 在配对
\[
 \langle F,G\rangle_J=\Lambda(t^{2J}FG)
\]
下的 Gram 矩阵。把每个 \(s^i\) 换成 \(r^i=(s-1)^i\) 是整数单位下三角基变换。因此 determinant、整数 Smith 形和全部模 \(p\) 秩均不变。变换后的矩为
\[
 \Lambda(r^h t^n)
 =\binom{2n}{n}\binom{Ln}{2n-h},
 \tag{1.1}
\]
其中越界二项式按零理解。证明只须展开
\((x+y)^h(1+x+y)^{Ln}(xy)^{-n}\)：唯一相关的总次数为 \(2n\)，其 \(x^ny^n\) 系数为 \(\binom{2n}{n}\)。

## 2. D=1,J=0 的全 L determinant、Smith 形和 p-profile

以 \((i,j)=(0,0),(1,0),(0,1),(1,1)\) 排列 (1.1)，得到
\[
 B'=
 \begin{pmatrix}
 1&0&u&2L\\
 0&0&2L&2\\
 u&2L&A&C\\
 2L&2&C&E
 \end{pmatrix},\quad
 u=L(L-1),\quad
 A=6\binom{2L}{4},\quad C=6\binom{2L}{3},\quad E=6\binom{2L}{2}.
 \tag{2.1}
\]
用第一行、第一列进行整数消元：
\[
 B'\sim 1\oplus
 \begin{pmatrix}
 0&2L&2\\
 2L&A-u^2&C-2Lu\\
 2&C-2Lu&E-4L^2
 \end{pmatrix}.
\]
后面 \(3\times3\) 块全部为偶数，且
\[
 \det B=-4L^2(E-4L^2)+8L(C-2Lu)-4(A-u^2)
 =4L(L+1)(L^2-5L+3).
 \tag{2.2}
\]
这是直接的多项式恒等式，非有限采样拟合。

- 存在 entry 1，故第一 determinantal divisor \(\Delta_1=1\)
- 第一 pivot 后其余块全偶数，所有二阶 minors 均为偶数；行 \(1,2\)、列 \(1,4\) 的 minor 为 2，故 \(\Delta_2=2\)
- 同理所有三阶 minors 均被 4 整除；主指标 \(1,2,4\) 的 minor 恒为 \(-4\)，故 \(\Delta_3=4\)
- \(L^2-5L+3\) 的根为 \((5\pm\sqrt{13})/2\)，故整数 \(L\ge2\) 时 determinant 非零

于是 (0.1) 成立。最后一个 invariant factor 是偶数，故满足 Smith 的整除次序。

精确模素数秩为
\[
 \operatorname{rank}_{\mathbf F_p}B=
 \begin{cases}
 1,&p=2,\\
 3,&p\ne2,\quad p\mid L(L+1)(L^2-5L+3),\\
 4,&\text{其它情形}.
 \end{cases}
 \tag{2.3}
\]
所有 p-adic 指数直接由 (0.1) 得出。因 \(L^2-5L+3\) 恒为奇数，在 \(p=2\) 时指数为
\(0,1,1,v_2(L(L+1))\)；奇素数时为
\(0,0,0,v_p(L(L+1)(L^2-5L+3))\)。

### 明确的大素数例子

\(L=7\) 时
\[
 \det B=3808=2^5\cdot7\cdot17,
 \qquad \operatorname{SNF}(B)=\operatorname{diag}(1,2,2,952).
\]
全部 entry 中 \(n\le2,h\le2,m=Ln+h\le16<17\)。因此没有任何 entry 阶乘含 17，但 determinant 有一次 17。这是 determinant cancellation 产生的真实内容，而不是 factorial carry。

本例只证明 \(B\) 自身的正内容；不能据此断言 stack \([A;B]\) 也有同一个正内容，因为 A 可能补秩。\(L=2\) 时 determinant 为 \(-72\)，也直接说明真实 B 不是正定的 Hermitian coefficient Gram。

## 3. 精确角向分离与正交多项式嵌入

令
\[
 f(r)=\frac{(1+r)^L}{r^2},\qquad
 \mu(z^n)=\binom{2n}{n}\quad(n\ge0).
\]
这里 \(\mu\) 可以实际取正测度
\[
 \mu(P)=\frac1\pi\int_0^4\frac{P(z)}{\sqrt{z(4-z)}}\,dz.
\]
由 (1.1)，对所有多项式 \(F(r,t)\) 有**精确形式恒等式**
\[
 \Lambda(F(r,t))
 =\operatorname{CT}_r\,\mu_z\bigl(F(r,f(r)z)\bigr).
 \tag{3.1}
\]
右边的径向操作仍是 Laurent 常数项，绝不是正积分；故此分离没有偷换原配对。

选整数 \(q_1,q_2\ge0\)，令
\[
 n_0=2J+q_1+q_2.
\]
令 \(p_j(z)=\sum_{\ell=0}^j a_{j\ell}z^\ell\)、\(a_{jj}=1\)，为正测度 \(z^{n_0}\mu\) 的 monic 正交多项式，记
\[
 \mu(z^{n_0}p_jp_k)=h_j\delta_{jk}.
\]
定义真正的双变量多项式
\[
 Q_j(r,t)=r^{2j}f(r)^j p_j(t/f(r))
 =\sum_{\ell=0}^j a_{j\ell}\,r^{2\ell}(1+r)^{L(j-\ell)}t^\ell.
 \tag{3.2}
\]
因 \(L\ge2\)，它的径向次数不超过 \(Lj\)，且最高 \(t\)-项恰为 \(r^{2j}t^j\)。因此
\[
 F_{ij}=t^{q_1}r^iQ_j,\qquad G_{ij}=t^{q_2}r^iQ_j
\]
均属于原 full-grid 空间，只要
\[
 0\le i\le D-Lj,\qquad j+\max(q_1,q_2)\le D.
 \tag{3.3}
\]

把 (3.2) 代入 (3.1)，得到所有交叉项的精确消失：
\[
 \langle F_{ij},G_{kk'}\rangle_J=0\quad(j\ne k'),
\]
而相同角向次数 \(j\) 的块为
\[
 \boxed{\langle F_{ij},G_{kj}\rangle_J
 =h_j\binom{L(n_0+2j)}{2n_0-i-k}.}
 \tag{3.4}
\]
计算中 \(r^{4j}\) 与 \(f^{n_0+2j}\) 的 \(r^{-2(n_0+2j)}\) 相抵，正是下标 \(2n_0-i-k\) 与 j 无关的原因。

## 4. 压缩块的完整乘积 determinant

记中央二项式 Hankel determinant
\[
 H_s(n_0)=\det_{0\le i,k<s}\binom{2(n_0+i+k)}{n_0+i+k},\qquad H_0=1.
\]
标准 beta/Jacobi Gram determinant 给
\[
 H_s(n_0)=\prod_{v=0}^{s-1}
 \frac{(2n_0+2v)!(2v)!}{(n_0+v)!(n_0+s+v-1)!},
 \qquad h_j=\frac{H_{j+1}(n_0)}{H_j(n_0)}.
 \tag{4.1}
\]
又对 \(a\ge b\ge0\)、\(1\le s\le b+1\)，有
\[
 E_s(a,b):=\det_{0\le i,k<s}\binom a{b-i-k}
 =(-1)^{s(s-1)/2}\prod_{v=0}^{s-1}
 \frac{(a+v)!\,v!}{(b-v)!(a-b+s-1+v)!}.
 \tag{4.2}
\]

两式可统一从精确 beta-moment identity
\[
 \det_{0\le i,k<s}\frac{(\alpha)_{i+k}}{(\alpha+\beta)_{i+k}}
 =\prod_{v=0}^{s-1}
 \frac{v!(\alpha)_v(\beta)_v}{(\alpha+\beta)_{s+v-1}}
 \tag{4.3}
\]
得到。(4.3) 在 \(\alpha,\beta>0\) 时由 beta 测度的 monic Jacobi 正交范数（或 Selberg 的 \(\gamma=1\) 情形）给出，再作有理函数恒等式延拓。取 \(\alpha=n_0+1/2,\beta=1/2\)，并抽出 \(4^{i+k}\) 与 \(\binom{2n_0}{n_0}\)，即 (4.1)。取 \(\alpha=-b,\beta=a+1\)，利用
\(\binom a{b-h}/\binom ab=(-1)^h(-b)_h/(a-b+1)_h\)，即 (4.2)。限制 \(s\le b+1\) 保证乘积没有零因子或负阶乘。

对每个使用的 j 取
\[
 1\le s_j\le\min(D-Lj+1,2n_0+1),\quad a_j=L(n_0+2j),\quad b=2n_0.
\]
令 P、Q 是上述 F、G 在原基中的系数矩阵。则
\[
 \boxed{\det(P^T BQ)
 =\prod_j h_j^{s_j}\,
 (-1)^{s_j(s_j-1)/2}
 \prod_{v=0}^{s_j-1}
 \frac{(a_j+v)!\,v!}{(b-v)!(a_j-b+s_j-1+v)!}.}
 \tag{4.4}
\]
这是实际 B 上的压缩式；当 \(q_1=q_2\) 时 P=Q。

## 5. p-整性、单位 minor 与全参数定理

若对所有使用的 j 有
\[
 p>a_j+s_j-1,
 \tag{5.1}
\]
则 (4.2) 的所有阶乘参数都小于 p：最大分母参数也不超过 \(a_j+s_j-1\)，因为 \(s_j\le b+1\)。故所有 \(E_{s_j}(a_j,b)\) 为 p-unit。

同时 \(a_j=L(n_0+2j)\ge2n_0+4j\)，故 (5.1) 强于 \(p>2n_0+2j\)。因此 (4.1) 涉及的 Hankel determinants 和范数 h_j 全为 p-unit。正交系数通过中央二项式 moment Gram 线性方程求得，该 Gram 的 determinant 为 p-unit，所以 \(p_j\) 的系数都在 \(\mathbf Z_{(p)}\)。因此 P、Q 都是 p-整矩阵，(4.4) 是 p-unit。

由 Cauchy–Binet，\(\det(P^T BQ)\) 是实际 B 的同阶 minors 的 p-整线性组合。既然该组合为单位，至少一个实际 coordinate minor 是单位；不需要假定 P、Q 是整个 N 维的 unimodular 方阵。

为取得 (0.2)，令
\[
 n_*=\max(2J,\lceil D/2\rceil),\quad
 q_1=\lfloor(n_*-2J)/2\rfloor,\quad
 q_2=\lceil(n_*-2J)/2\rceil.
\]
则 \(q_1+q_2=n_*-2J\)，并且 \(K+\max(q_1,q_2)\le D\)。又 \(2n_*\ge D\)，可对全部 \(0\le j\le K\) 取
\[
 s_j=D-Lj+1.
\]
这时
\[
 a_j+s_j-1=Ln_*+D+Lj\le Ln_*+D+LK=T,
\]
故每个 p>T 满足全部要求，证毕。

### 更细的可证明 rank 下界

不强制取满径向块。给定合法的 \(q_1,q_2\)，令 \(n_0=2J+q_1+q_2\)，
\[
 K_0=\min\{\lfloor D/L\rfloor,D-\max(q_1,q_2)\},
\]
并对每个 j 取
\[
 s_j=\max\bigl\{0,\min(D-Lj+1,2n_0+1,p-L(n_0+2j))\bigr\}.
 \tag{5.2}
\]
使用所有 \(s_j>0\) 的 j，则上面的证明逐块成立，并给
\[
 \operatorname{rank}_{\mathbf F_p}B\ge\sum_{j=0}^{K_0}s_j.
 \tag{5.3}
\]
这是真正的全参数显式下界，但不是精确 profile；当 \(p\le2LJ\) 时此构造可能不给非零下界，应与其它 Lucas/边界块方法结合。

## 6. 与原 stack 的关系、未解决内容

整数 B 若存在 R 阶 p-unit minor，则局部 DVR 上允许的列格在至少 R 个独立方向没有正 exponent。由同一个 minor 已出现在 stack 的行集中，stack 的正 Smith 指数个数至多 N−R。这里仍允许 A 产生负指数，也没有约束剩余正指数的高度。

不能从本报告推出：

- 一般 D,J,L 的整个 det B 的阶乘乘积式
- B 的满秩模 p，或 stack 没有正 Smith 内容
- 所有 moving-prime 窗口的精确 rank
- 正、负 Smith 质量已经结算，或原目标净下界成立

另一方面，(2.2)–(2.3) 明确排除了仅按 entry factorial carries 决定 determinant 内容的普遍方法。欲求完整 B 的内容，必须控制额外的 determinant cancellation 因子；而 (4.4)–(5.3) 给出一个可直接应用的、不会误认原对象的大单位块。

## 文献核对

- C. Krattenthaler, *Advanced Determinant Calculus*, Sém. Lothar. Combin. 42 (1999), B42q，特别开头的二项式 determinant 与第 2 节的因子/正交方法。作者页面：https://www.mat.univie.ac.at/~kratt/artikel/detsurv.html ；全文：https://www.mat.univie.ac.at/~slc/s/s42kratt.pdf
- P. J. Forrester and S. O. Warnaar, *The importance of the Selberg integral*, Bull. Amer. Math. Soc. 45 (2008), 489–534。这里只调用经典 \(\gamma=1\) beta Gram identity，不把 Selberg 积分直接强加到二维原 B。https://arxiv.org/abs/0710.3981

D=1 的 Smith 分解和第 3–5 节的嵌入由本文代数推导给出；不是从文献引用某个未经匹配的完整 B determinant。
