# 当前同一滤波辅助数的完整预算判定与局部抵扣边界

日期：2026-10-18。本文把新的全源解析保证率、已证明的完整标量证书、
以及最终辅助数的真实局部算术分开核对。没有新增参数扫描。
结论是：显示证书尚不能闭合范数；不能据此声称实际最小分母必有同样的增长。

## 1. 全区间解析率与 raw odd LCM 的严格比较

设 \(0<\varepsilon<1\)，并定义
\[
I(\varepsilon)=\int_0^\varepsilon
\log((1+2t)^2-\varepsilon^2)\,dt,
\]
\[
\gamma_{\rm const}(\varepsilon)
=2\varepsilon(1-\log\varepsilon)+I(\varepsilon).
\tag{1}
\]
这正是 notes-signed-kernel.md 中完整常数 Stieltjes 源的保证率，
也是新源割线估计所争取的率。下面的函数不等式在整个区间成立；
只有在完整源估计已经证明适用的参数范围内，才把它解释成辅助数误差的保证率。

直接积分给出精确闭式
\[
\boxed{
\gamma_{\rm const}(\varepsilon)
=-2\varepsilon\log\varepsilon+
\frac{(1+3\varepsilon)\log(1+3\varepsilon)
 -(1-\varepsilon)\log(1-\varepsilon)}2.
}
\tag{2}
\]
更简单而足够强的上界为
\[
\boxed{
\gamma_{\rm const}(\varepsilon)
<(1+2\varepsilon)\log3
<2(1+2\varepsilon)
\quad(0<\varepsilon<1).
}
\tag{3}
\]

**证明。** 因为
\[
I(\varepsilon)
<2\int_0^\varepsilon\log(1+2t)\,dt
=(1+2\varepsilon)\log(1+2\varepsilon)-2\varepsilon,
\]
所以
\[
\gamma_{\rm const}
<(1+2\varepsilon)\log(1+2\varepsilon)
-2\varepsilon\log\varepsilon.
\]
令 \(p_0=(1+2\varepsilon)^{-1}\)、
\(p_1=p_2=\varepsilon/(1+2\varepsilon)\)。右端为
\((1+2\varepsilon)(-\sum_{i=0}^2p_i\log p_i)\)。
由 \(\log\) 的严格凹性，三点熵至多 \(\log3\)，即得 (3)。

### 1.1 一个更紧的可核算常数

若需要最优的形如 \(c(1+2\varepsilon)\) 的上界，令 \(x_*>0\) 为唯一解
\[
x_*^3(x_*+4)=1.
\]
则
\[
\boxed{
\max_{0<\varepsilon<1}
\frac{\gamma_{\rm const}(\varepsilon)}{1+2\varepsilon}
=-2\log x_*
<2\log(5/3)<2.
}
\tag{4}
\]
这仍然是全参数解析结论，不来自有限数值优化。

**证明。** 对 (2) 求导，
\[
\frac{d}{d\varepsilon}
\frac{\gamma_{\rm const}(\varepsilon)}{1+2\varepsilon}
=\frac{1}{2(1+2\varepsilon)^2}
\log\frac{(1+3\varepsilon)(1-\varepsilon)^3}{\varepsilon^4}.
\]
代入 \(x=(1-\varepsilon)/\varepsilon\)，对数内为 \(x^3(x+4)\)，
它随 \(x>0\) 严格增加。因此唯一极大点为
\(\varepsilon_*=(1+x_*)^{-1}\)。在这个点，
\(\log(x_*+4)=-3\log x_*\)，代入 (2) 即得极大值
\(-2\log x_*\)。最后
\[
(3/5)^3(3/5+4)=621/625<1
\]
给 \(x_*>3/5\)，证明 (4)。

## 2. 这对当前完整标量证书意味着什么

对相邻起点 \(m,m+1\)、\(M=\lfloor\varepsilon m\rfloor\)，
公共最高频是 \(D=m+2M+1\)。已证明的 raw 整数证书
\(B=B_{D,M}\) 含有因子
\[
O_{2D-1}=\operatorname{odd}(\operatorname{lcm}(1,\ldots,2D-1)),
\]
完全初等地，
\[
\boxed{
\liminf_{m\to\infty}\frac{\log O_{2D-1}}m
\ge2(1+2\varepsilon)\log2
=(1+2\varepsilon)\log4.
}
\tag{5}
\]
这是这个具体显示整数的增长，不是任何实际辅助数最小分母的下界。

**不使用质数定理的证明。** 对 \(1\le j\le k\)，
\[
k\binom{k-1}{j-1}=j\binom kj\mid L_k.
\]
事实上，对每个素数幂 \(p^a\)，其阶乘估值的一层贡献为
\[
\left\lfloor\frac{k}{p^a}\right\rfloor
-\left\lfloor\frac{j-1}{p^a}\right\rfloor
-\left\lfloor\frac{k-j}{p^a}\right\rfloor\in\{0,1\};
\]
因为两个分母指标之和为 \(k-1\)，该层不可能超过 \(1\)，
且当 \(p^a>k\) 时为 \(0\)。总估值不超过
\(\lfloor\log_p k\rfloor=v_p(L_k)\)，证明上述整除。
一行 \(k\) 个二项式之和为 \(2^{k-1}\)，故最大一个至少为
\(2^{k-1}/k\)。因此
\[
L_k\ge2^{k-1},\qquad
O_k=\frac{L_k}{2^{\lfloor\log_2 k\rfloor}}
\ge\frac{2^{k-1}}k.
\]
取 \(k=2D-1\) 即得 (5)。结合 (3)，
仅这一显示因子的对数率就超过完整源保证率，
间距至少为
\[
(1+2\varepsilon)\log(4/3)>0.
\]
这个比较不调用质数定理，也不需要估计外点整数或普通积分 LCM 的大小。

相邻差计算已把旧外点构造里的多份 raw 分母降为一份。
对 \(N=12\) 的源重选 \(s=4\)，令
\[
U\in\mathbb Z[y]\ \text{primitive},\qquad
U\parallel P_{m,M}-P_{m+1,M},\qquad W=U(4)\in\mathbb Z\setminus\{0\}.
\]
设 \(V_0=BP_{m,M}\)、\(z=V_0(4)\)。同一个最终多项式为
\[
\boxed{
P=\frac{zU-WV_0}{BW},\qquad
H=P/(4-y).
}
\tag{6}
\]
因此
\[
A=12B|W|L_{2(m+2M)+1}
\tag{7}
\]
是新源全部整方向的一个完整共同 scalar 证书。
它包含全部外点新素数以及最后普通积分的费用。

若只使用 (7) 和保证误差
\(|\beta(q)|\le \exp(-\gamma_{\rm const}m+o(m))\)，
而其他嵌入保持有界，则这个整数范数判据给出的上界含有
\[
\exp\bigl([K:\mathbb Q]\log A
-\gamma_{\rm const}m+o(m)\bigr).
\]
由 \(A\ge B\ge O_{2D-1}\) 和 (3)，**这个上界不能趋于零**。
事实上，尚未乘数域次数或支付 \(W\)、最终 LCM 之前，
(5) 的单项证书成本就已经严格大于 (1) 的保证率。

准确的作用域是：现有显示证书加上这一保证率不构成范数矛盾。
它不排除同一实际对象拥有更强的 signed 误差，
也不排除其 scalar content 或分母理想有尚未证明的指数抵扣。
例如确切多项式分母仍应计算为
\[
\frac{B|W|}
 {\gcd(B|W|,\operatorname{content}(zU-WV_0))},
\]
而不能把分子 \(B|W|\) 当作它的实际大小。

## 3. 最后一次普通积分：全部素数层的准确判据

对一个 \(p\)-整系数多项式 \(F(x)=\sum a_kx^k\)，若 \(p\) 为奇素数且
\(p^2>\deg F+1\)，定义有限的模 \(p\) 泛函
\[
\mathcal C_p(F)=
\sum_{\substack{\ell\ge1\\\ell p-1\le\deg F}}
\frac{a_{\ell p-1}}{\ell}\pmod p.
\tag{8}
\]
这里 \(\ell<p\)，所以分母均为模 \(p\) 单位。直接逐项积分证明
\[
\boxed{
p\int_0^1F(x)\,dx\equiv\mathcal C_p(F)\pmod p.
}
\tag{9}
\]
因而额外的一层 \(p^{-1}\) 被退款，当且仅当 \(\mathcal C_p(F)=0\)。
这是最终普通矩的剩余类，不是端点半权矩的剩余类。

对新 \(N=12\) 源，写
\[
R_q^*(x)=C_q+\frac{D_q}{1-x/2},\qquad
C_q=\frac23(q_1+q_5),\quad
D_q=\frac{\sqrt3}{8}(q_1-q_5).
\]
设 \(p\ge5\)，并用 \(p^a\) 清整实际多项式 \(P,H=P/(4-y)\) 在 \(p\) 处
的系数。记 \(\widetilde P=p^aP\)、\(\widetilde H=p^aH\)。
则
\[
p^a\beta(q)=\int_0^1
\bigl[C_q\widetilde P(x^2)
+D_q(4+2x)\widetilde H(x^2)\bigr]dx.
\tag{10}
\]
式 (8)、(9) 对方括号内这个同一最终多项式给出完整的下一层判据。

特别地，如果 \(\deg P\le n\)、\(n<p\le2n+1\)，令 \(b=(p-1)/2\)，
则只有次数 \(p-1=2b\) 的单项式能贡献，得到
\[
\boxed{
p^{a+1}\beta(q)
\equiv C_q[y^b]\widetilde P+4D_q[y^b]\widetilde H
\pmod{\mathfrak p},
\quad \mathfrak p\mid p.
}
\tag{11}
\]
对所有整数方向同时成立、与方向无关的退款要求
\[
[y^b]\widetilde P=[y^b]\widetilde H=0\pmod p,
\]
等价于 \(\widetilde H\) 的第 \(b\)、\(b-1\) 两个系数同时为零，
因为 \(\widetilde P=(4-y)\widetilde H\)。
对一个固定方向，则只需 (11) 的那个实际代数组合为零。
现有端点半权矩消去并没有证明这些普通矩同余。

## 4. 一个真正经过端点滤波的反例：两层 \(5\) 在最终辅助数中都保留

以下不是参数扫描，而是对一个显示多项式的严格代数反例，
用来检查“由现有恒等式自动删除整层 LCM”这一命题。
它属于 \(M=1\) 的实际滤波家族，不使用 \(M=0\) 去代替 moving 家族。

取 \(m=2,M=1\)，对应
\[
\rho_{2,1}=-\frac5{16}T_2(2y-1)+\frac{21}{16}T_4(2y-1),
\]
\[
\rho_{3,1}=\frac{35}{64}T_3(2y-1)-\frac{99}{64}T_5(2y-1).
\]
由 \(\mathcal A_e[y^j]=(2j+1)y^{j+1}-2jy^j\) 直接递推，
\[
P_0=24y^3-\frac{192}{5}y^2+\frac{539}{30}y-\frac{107}{30},
\]
\[
P_1=-88y^4+\frac{1276}{7}y^3-\frac{4349}{35}y^2
+\frac{6683}{210}y-\frac{809}{210}.
\]
从而
\[
P_0-P_1=\frac17U,\qquad
U=616y^4-1108y^3+601y^2-97y+2
\]
为 primitive 整数多项式，且
\[
U(4)=96014,\qquad P_0(4)=9899/10.
\]
于是合法相邻正凸辅助多项式就是
\[
P=\frac{9899}{10}\frac{U}{96014}-P_0,\qquad H=P/(4-y).
\tag{12}
\]
由于 \(5\nmid96014\)，直接在 \(\mathbb Z_{(5)}[y]\) 中约系数得
\[
\boxed{
5P\equiv3y^4+y^3+3,\qquad
5H\equiv2y^3+2y^2+3y+2\pmod5.
}
\tag{13}
\]
第二式可再乘 \(4-y\) 立即复核。
这里实际多项式的第一层 \(5^{-1}\) 已经存在，
没有被 primitive 的 \(U\)、外点归一化或 Gauss 求商消掉。

现在 \(n=4,p=5,b=2\)。将 (13) 代入最终普通矩判据 (11)，得到
\[
\boxed{
25\beta(q_1,q_5)
\equiv8D_q
=\sqrt3(q_1-q_5)\pmod5.
}
\tag{14}
\]
若 \(5\nmid q_1-q_5\)，则第二层 \(5^{-1}\) 也没有退款：
在 \(K=\mathbb Q(\sqrt3)\) 中，\(5\) 惯性，
所以 \(\beta\) 的真实分母理想在 \(5\) 处的范数恰贡献 \(5^4\)。

此反例严格排除了“现有端点滤波恒等式对所有阶、所有整方向
都会消掉最终 raw 层或普通积分层”的断言。
这里 \(M/m=1/2\)，不属于目前具有完整解析保证的
\(0<\varepsilon\le1/10\) 子族；因此它没有排除该小参数子族内的系统性抵扣。
它不证明任何随 \(m\) 增长的指数下界，
不排除特殊方向，也不排除一条 moving 无限子列具有足够的总体抵扣。
后者仍必须对同一个最终 \(\beta(q)\) 证明，而不能由这一个反例推断。

## 5. 一般 N 短差证书的作用域复核

notes-contiguous-arithmetic.md 的一般 \(N\) 证书令最大起点间隔为
\(\ell=O_N(M+1)\)、\(w=\ell-1\)，并使用
\[
R_w=L_{w+1}/(w+1).
\]
它确为整数；更强地，
\[
\binom wt\mid R_w\quad(0\le t\le w),
\]
因为
\((w+1)\binom wt=(t+1)\binom{w+1}{t+1}\mid L_{w+1}\)。
共享证书的阶乘分母含完整的 \(w!\)，
故 \(w\) 随 \(M\) 线性增长时，
仍只有 \(O_N(M\log((m+M)/(M+1))+M+\log(m+2))\) 的附加对数费用，
没有隐藏的 \(m^{\Theta(M)}\) 未清整项。

正凸修复的 \(h\times h\) 余式矩阵只使用 primitive 短差，
所以最终显示 scalar 中只保留一份 raw \(B\)。
这里共同余式清整量可随最高次数 \(D\) 改变；
固定的是原外点多项式，不是其最高次余式的分母。
\(M=0\) 的基础恒等式单独成立，以上 moving 渐近不靠 \(M=0\) 推出。

至此，已有的算术抵扣确实减少了实际构造的重复费用，
但没有证明能与当前完整源保证率闭合的总预算。
尚需的是明确的最终 content／理想同余抵扣，
或对同一个辅助数更强的完整 signed 估计。
