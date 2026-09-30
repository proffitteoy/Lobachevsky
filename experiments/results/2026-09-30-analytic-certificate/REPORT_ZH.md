# Rodrigues 解析链独立审定及全阶有理余项展开

日期：2026-09-30。审定对象：`proffitteoy/Lobachevsky` 的 `proof/MAIN.md`、五份引理、`proof/BLOCKER.md` 及 2026-09-26 Rodrigues 原报告，读取基线为 `a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f`。

**结论：未发现主线解析结论的致命错误；完整尾项、4096^{-m}、关系假设下最终非零性均有全阶证明。本报告新增任意阶的精确有理中心—有理半径区间、显式下一阶系数、原固定证书 Δ 的精确等价式。没有证明完整分母理想的无限子列估计，也没有证明 Milnor 猜想。**

新增结果不改变原 `b_m(q)`，不偷偷更换归一化或截断长度。除特别指出外，以下为本报告直接推导；数值脚本仅是实现诊断。

## 1. 固定对象与原结论审定

令偶数 M≥4，h=M/2，r=φ(M)/2，ζ=exp(2πi/M)，K=Q(ζ+ζ^{-1})。令 I_M={a:0<a<M/2,(a,M)=1}，固定 q∈Z^{I_M}\{0}。设

\[
u_k=(\zeta^k-\zeta^{-k})/(\zeta-\zeta^{-1}),\quad
U_q(k)=\sum_aq_au_{ak},\quad
\xi_q=\sum_{k\ge1}U_q(k)/k^2.
\]

全部 a 为奇数，故 U_q(k+h)=−U_q(k)。定义 s_j=Σ_{k≤hj+r}U_q(k)/k²、C_q(t)=Σ_{k=r+1}^{r+h}U_q(k)t^{k−1}。绝对收敛允许把每个反周期完整分组，得到

\[
\xi_q-s_j=(-1)^j\int_0^1\frac{C_q(t)t^{hj}(-\log t)}{1+t^h}\,dt.
\]

取整数 n,L≥0，

\[
K_{n,L}(u)=\frac1{n!}(u^{n+L}(1-u)^n)^{(n)}
=\sum_{j=0}^n(-1)^j\binom nj\binom{n+L+j}{n}u^{L+j}.
\]

令 a_j=binom(n,j)binom(n+L+j,n)、A=Σa_j、b=A^{-1}Σa_js_{L+j}。于是精确地

\[
A(\xi_q-b)=\frac{(-1)^L}{h^2}
\sum_{k=r+1}^{r+h}U_q(k)T_{n,L}(k/h),\qquad
T_{n,L}(s)=\int_0^1\frac{u^{s-1}(-\log u)}{1+u}K_{n,L}(u)\,du. \tag{1}
\]

这里正权重 a_j 与尾项交错符号相乘，恰为 Rodrigues 的有符号核；并不存在漏掉交错符号的问题。

另令

\[
V_{n,L}(s)=\int_0^1u^{s-1}K_{n,L}(u)du
=\frac{\prod_{j=1}^n(j-s)}{\prod_{j=0}^n(L+s+j)}. \tag{2}
\]

式 (2) 可先在 Re(s)>n 分部积分，再用有理函数恒等性推广，也可从有限展开直接验证。因此 −V′ 是不含 1/(1+u) 的对数矩，**它一般不等于 T**；原文件的 R4 只是渐近比较，并没有把二者误当恒等式。

### 端点与参数求导

Rodrigues 的第 n 次分部积分中，u=0 的每个边界乘积均为 O(u^{L+Re(s)})，带参数导数时至多再乘 |log u|，当 Re(s)>0 时仍趋零；u=1 的零点足够。固定正整数之外的 s>0，可选不碰正整数的小复邻域。原高阶导数卷积在该邻域一致成立；Beta 积分的绝对值与其复值之比在 L/n 的紧区间内有界。因此其相对 O(1/n) 余项也是局部全纯且一致的，Cauchy 估计可合法求导。原 R4 的 O(|V|log n/n) 得到支持。

### 最终非零性

若一个完整反周期 U_q(r+1),…,U_q(r+h) 全零，则 U_q 恒零。由长度 M 的离散正弦正交性，所有 q_a=0，矛盾。因此最小非零 k_* 存在。r≤h/2，区间内唯一可能的 h 倍数为 h，而 U_q(h)=0，故 s_*=k_*/h 非整数。式 (1) 中不同 s 的幂 m^{-s} 严格分层，因此最小非零 s 项不可被后项消掉。其系数包含 U_q(k_*)/Γ(1−s_*)，非零。这是无穷阶论证，不依赖任何有限阶非零表格。

## 2. 新的任意阶精确展开与有理证书

**定理 1（所有阶数的精确恒等式）。** 对任意 s>0、n,L,J∈Z_{≥0}，定义空和为零，则

\[
\boxed{T_{n,L}(s)=P_{n,L,J}(s)+(-1)^JT_{n,L}(s+J)},\qquad
P_{n,L,J}(s)=\sum_{j=0}^{J-1}(-1)^j[-V'_{n,L}(s+j)]. \tag{3}
\]

证明只用有限几何恒等式

\[
\frac1{1+u}=\sum_{j=0}^{J-1}(-u)^j+\frac{(-u)^J}{1+u}
\]

乘上 u^{s−1}(−log u)K 后积分。没有把条件收敛无穷展开交换积分，也不要求 J<n。

沿用原引理的完全有理量

\[
p_j(s)=\prod_{a=1}^j(a-s)/j!,\quad
S_n(s)=\sum_{j=0}^n2^{j-n}|p_j(s)|,\quad
W_n(s)=\sum_{j=0}^n2^{j-n}|p'_j(s)|,
\]
\[
\beta_{n,L}(s)=\frac{n!}{\prod_{j=0}^n(L+s+j)},\quad
H_{n,L}(s)=\sum_{j=0}^n\frac1{L+s+j},\quad
D_{n,L}(s)=\beta_{n,L}(s)[S_n(s)H_{n,L}(s)+W_n(s)].
\]

原高阶导数恒等式逐项取绝对值后，由 Beta 积分及其导数给出 |T(s)|≤D(s)。故 (3) 立即给出

\[
\boxed{T_{n,L}(s)\in
[P_{n,L,J}(s)-D_{n,L}(s+J),\ P_{n,L,J}(s)+D_{n,L}(s+J)]}. \tag{4}
\]

对正有理 s，中心与半径均是显式有理数。这里即使某 p_j(s)=0，也用多项式导数求 p'_j，不可用 p_jΣ1/(a−s) 的未定义表达式。定义

\[
\widehat D_{n,L,J}(s)=
\min\{D_{n,L}(s),\ |P_{n,L,J}(s)|+D_{n,L}(s+J)\}
\]

便得到从不劣于原证书的有理上界。不过本报告对 BLOCKER 的等价判据仍使用原 Δ，没有把这个新证书偷偷换进去。

**定理 2（任意固定 J 的渐近阶数）。** 对固定正非整数 s 和固定 J，当 n=3m,L=m 时，

\[
T_{3m,m}(s)-P_{3m,m,J}(s)
=O_{s,J}(|V_{3m,m}(s)|m^{-J}\log m). \tag{5}
\]

证明：s+J 仍非整数，Gamma 比值给 |V(s+J)|=O(|V(s)|m^{-J})；第 4 节证明 D(s+J)=O(|V(s+J)|log m)，再应用 (4)。这给出任意固定精度的全阶结果。**没有对 J 随 m 增长作一致估计，不能由 (5) 宣称额外指数衰减。**

还可完全避免反复求 Gamma：当分母非零时有精确有理比值

\[
\frac{(-1)^jV_{n,L}(s+j)}{V_{n,L}(s)}
=R_j(s):=\frac{(s)_j(L+s)_j}{(n-s-j+1)_j(n+L+s+1)_j}. \tag{6}
\]

固定 j 时 R_j∼(s)_j(12m)^{-j}。对 (6) 求导可生成 (3) 所有项。

## 3. 一个显式的下一阶修正

以下同时给原首项常数一个独立复核。设

\[
C(s)=\frac{\sqrt5\,\pi}{12^s\Gamma(1-s)},\quad
\ell_m(s)=\log m+\log12-\psi(1-s),\quad
a(s)=\frac{13s^2-17s+3}{24}.
\]

**定理 3。** 对固定正非整数 s，

\[
\boxed{\frac{T_{3m,m}(s)}{A_m}
=C(s)m^{-s}4096^{-m}
\left[\ell_m(s)+\frac{a(s)\ell_m(s)-a'(s)}m
+O_s\!\left(\frac{\log m}{m^2}\right)\right].} \tag{7}
\]

证明分三步。

1. 系数恒等式 A_m=[z^{3m}](1+z)^{4m}(2+z)^{3m} 将 A_m/432^m 写成 m 个独立整值随机变量之和恰等于均值 3m 的概率，每个变量的分布为 Bin(4,1/2)+Bin(3,1/3)。其二、三、四累积量为 5/3、2/9、−13/18。单位圆的唯一最大模点为 1；在此点 Taylor 展开至六次并作 Gaussian 积分，其第一修正为

\[
\frac{\kappa_4}{8\kappa_2^2}-\frac{5\kappa_3^2}{24\kappa_2^3}
=-\frac5{144}.
\]

远离此点指数小，因此

\[
A_m=\sqrt{\frac3{10\pi m}}432^m
\left(1-\frac5{144m}+O(m^{-2})\right). \tag{8}
\]

2. 固定参数 Stirling 展开给

\[
V_{3m,m}(s)=
\frac{\sqrt{2\pi}3^{1/2-s}}{4^{s+1/2}\Gamma(1-s)}
 m^{-s-1/2}(27/256)^m
\left(1+\frac{v_1(s)}m+O_s(m^{-2})\right),
\]

其中 v_1(s)=(78s²−114s+13)/144。系数也可直接从 B₂(1−s)/6+B₂(s)/2−B₂(s+1)/8 得到。商 V/A 的下一阶系数是 w_1(s)=(13s²−19s+3)/24。各展开在 s 的小复邻域一致，故可求参数导数。

3. 在 (3) 取 J=2，并用 (6) 的 R₁=s(L+s)/[(n−s)(n+L+s+1)]=s/(12m)+O(m^{-2})，得到

\[
T(s)=-V'(s)[1+R_1(s)]-V(s)R_1'(s)+O_s(|V(s)|m^{-2}\log m).
\]

代入前两步，a=w₁+s/12，且常数修正恰为 −a′，得到 (7)。

完整余项仍由 (1) 的所有有限 s 值相加。若只保留最小非零 s_*，其他坐标可产生 m^{-1/h} 量级的相对修正；不能用单个矩的 O(m^{-2}) 宣称整个 q 方向有相同相对精度。若需要，保留所有有限 s 值后各自应用 (7) 即可。

## 4. 原固定有理证书 Δ 的精确等价式

**定理 4。** 对固定正非整数 s，n=3m,L=m，

\[
\boxed{D_{3m,m}(s)\sim2|V_{3m,m}(s)|\log m.} \tag{9}
\]

证明：p_n(s)=Γ(n+1−s)/[Γ(1−s)Γ(n+1)]，所以

\[
|p_n(s)|\asymp_s n^{-s},\qquad
|p_n'(s)|\sim |p_n(s)|\log n.
\]

对任意固定 k，|p_{n−k}|/|p_n|→1，|p'_{n−k}|/(|p_n|log n)→1。把几何卷积分成 k≤n/2 与 k>n/2；前段 Gamma 比值在 k/n≤1/2 上有固定常数界，后段至多多项式倍 2^{-n/2}。可支配收敛给

\[
S_n(s)\sim2|p_n(s)|,\qquad
W_n(s)\sim2|p_n(s)|\log n.
\]

H_{3m,m}(s)→log4，有 β|p_n|=|V|，故第二项主导，得到 (9)。这同时给出了式 (5) 所用的界。

定义

\[
k_{\rm cert}=\min\{k:r<k\le r+h,\ h\nmid k\},\qquad s_{\rm cert}=k_{\rm cert}/h.
\]

除 M=4 时 s_cert=3/2 外，所有偶 M≥6 均有 s_cert=(r+1)/h<1。原固定证书是

\[
\Delta_{M,m}=\frac M{4h^2A_m}
\sum_{\substack{r<k\le r+h\\h\nmid k}}D_{3m,m}(k/h).
\]

有限和中最小 s_cert 项唯一且为正。由 (9)、(8)，得到新的**精确等价式**

\[
\boxed{\Delta_{M,m}\sim c_Mm^{-s_{\rm cert}}\log m\,4096^{-m}},\qquad
c_M=\frac{M\sqrt5\,\pi}{2h^2\,12^{s_{\rm cert}}|\Gamma(1-s_{\rm cert})|}>0. \tag{10}
\]

因此原文的 O_M(m^{−(r+1)/h}log m 4096^{-m}) 是正确的；M=4 时它只是有意较松，不是错误。

## 5. BLOCKER 的准确等价预算与改进边界

令 H_fin,m(q)=log N d(b_m(q))，Q=||q||₁，使用原定义

\[
\mathcal N_m(q)=e^{H_{\rm fin,m}(q)}Q^r\Delta_{M,m}(M/2+\Delta_{M,m})^{r-1}.
\]

对固定 M,q，式 (10) 给出

\[
\log\mathcal N_m(q)=H_{\rm fin,m}(q)-m\log4096-s_{\rm cert}\log m+
\log\log m+\log c_M+r\log Q+(r-1)\log(M/2)+o(1). \tag{11}
\]

故沿任何趋于无穷的同一子列，**(B) 恰等价于**

\[
H_{\rm fin,m}(q)-m\log4096-s_{\rm cert}\log m+\log\log m\longrightarrow-\infty. \tag{12}
\]

此前 BLOCKER 只在单边 O 上界下把近似预算列为充分条件，这是谨慎且正确的。现在 (10) 的正首项补齐后，对于 M≥6，该近似预算可升级为充要条件；M=4 使用 s_cert=3/2。

这不提供任何新的 H_fin 上界。精确界 (4)、(7) 也不能消掉固定 b_m(q) 已被非零首项确定的 4096^{-m} 指数。因此仅继续改进同一固定构造的解析余项常数或有限阶展开，不能补上一个仍为正的线性算术成本差额。若要突破，必须证明完整分母理想的额外约消，或明确换用另一完整构造并支付其成本。

## 6. 可复算证据和来源

`verify_analytic.py` 使用 Python 标准库 Fraction 作精确有理运算，mpmath 作高精度诊断。它检验：Mellin 产品及导数恒等式、J=0,1,2,3,5 的有理中心和半径、A 的 −5/144 修正、T 的显式下一阶修正、M=4,6,8,10,12 的 Δ 正首项。650 项精确有理断言与 160 项高精度断言通过，输出存于 `results.json`。高精度检查使用 140 位（区间）及 10m+100 位（渐近式），对 m=8,16,32,64 做诊断。原 Δ 的首项比值趋近 1 很慢（存在 1/log m 修正及 m^{-1/h} 的次指数项）；有限数据只呈现趋势，不宣称在这些阶数已进入高相对精度区间。有限测试不代替上述全阶证明。

关键源文件：
- [引理 3](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/proof/lemmas/03-rodrigues-family.md)
- [BLOCKER](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/proof/BLOCKER.md)
- [原 Rodrigues 报告](https://github.com/proffitteoy/Lobachevsky/blob/a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f/experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)
- [NIST DLMF §5.11, Stirling 展开](https://dlmf.nist.gov/5.11)，[§5.12, Beta 积分](https://dlmf.nist.gov/5.12)，2026-09-30 核查。本文对新结论独立给出推导，不把标准公式的引用当成整条主线的外部证明。
