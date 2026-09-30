# 完整几何代数项的首层分母：独立审稿

相关：[完整代数和素数层](GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md)、[独立审定](GEOMETRIC_COMPLETE_SUM_ARITHMETIC_REVIEW_ZH.md)，前置[正几何族非零](CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md)。

状态：独立审定通过。已逐式读回 [GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md](GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md)，最终 SHA256：`c778ffa97b194e49effd872faab87c543ef2fc7b1d28011cbfa07c6cc29e660e`。以下结论不以有限数值测试为证明。

## 1. 径向矩的完整 Cartier 首层

记
\[
 P_X(v)=1+(X-2)v+(2-X)v^2,\qquad
 r_j(X)=\int_0^1P_X(v)^j\,dv,\quad
 \mu_j(X)=\frac{r_j(X)}{2j+2}.
\]
设奇素数 \(p\) 满足 \(p^2>2Ln+2\)。所有积分分母小于 \(p^2\)，故至多含一个 \(p\)；只有 \(j=mp-1\) 的外部分母才能提供第二个 \(p\)。其余 \(j\) 有 \(v_p(\mu_j)\ge-1\)。

对于 \(1\le m\le\lfloor Ln/p\rfloor\)，有 \(2m<p\)。模 \(p\) 利用
\[
 P_X(v)^{mp-1}=P_X(v)^{p-1}P_{X^p}(v^p)^{m-1}.
\]
第一因子次数 \(2p-2\)，抽取指数等于 \(-1\pmod p\) 的项只有中间系数
\[
 c_p(X)=[v^{p-1}]P_X(v)^{p-1}
       =(X^2-4)^{(p-1)/2}\pmod p.
\]
后一等式可由一般二次式的中间系数展开验证：令 \(P=a+bv+cv^2\)，中间系数为 \(\sum_r (p-1)!/(r!^2(p-1-2r)!) (ac)^r b^{p-1-2r}\)，模 \(p\) 等于 \((b^2-4ac)^{(p-1)/2}\)。因此
\[
 p r_{mp-1}(X)\equiv c_p(X)r_{m-1}(X^p),\qquad
 \boxed{p^2\mu_{mp-1}(X)\equiv c_p(X)\mu_{m-1}(X^p)\pmod p.}
\]
这些是系数逐项局部化后的同余；右侧低阶矩的分母为 \(p\)-单位。

## 2. 完整代数项，而非仅径向近似

在 \(F_n=(\operatorname{Im}z^L)^{2n}\) 中，非径向频差均为 \(2Lr\)，\(0<|r|\le n\)。条件 \(p>2n\)、\(p\nmid2M\) 保证所有 Stokes 频差分母为 \(p\)-单位。弦积分次数小于 \(p^2-1\)，故只提供一个 \(p\)。所有非径向代数项局部赋值至少 \(-1\)。

对于 \(0\le t\le2n\)，Euler 递推的系数分母也为 \(p\)-单位；\(\alpha_a=2-X_a\) 在 \(p\nmid M\) 上为单位。因此全部高极点边界项仍至多含一个 \(p\)。完整代数项 \(A_{n,t}(X_a)\) 的双分母首层仅来自径向部分：
\[
 \boxed{p^2 A_{n,t}(X_a)\equiv
 -b_{n,t}c_p(X_a)\sum_{j=0}^{h-1}\mu_j(X_a^p)\pmod{\mathfrak p},}
 \quad h=\lfloor Ln/p\rfloor,
\]
其中
\[
 b_{n,t}=(-1)^t\binom{Ln}{t}\binom{2n}{n}4^{-n}.
\]
此处采用已审几何稿的符号 \(J_{n,t}=b_{n,t}J_0+A_{n,t}\)。若把组合代数项定义为 \(a(q)=-\sum q_a\nu_aA_{n,t}(X_a)\)，相应首层符号变为正。

## 3. 全素理想 Frobenius 与坏素数量词

取 \(K=\mathbf Q(\zeta_M+\zeta_M^{-1})\)，\(\nu_a=(\zeta_M^a-\zeta_M^{-a})/(\zeta_M-\zeta_M^{-1})\)。对每个 \(\mathfrak p\mid p\)、\(p\nmid2M\)，均有
\[
 \nu_a c_p(X_a)\equiv\nu_{ap}
 =\nu_p\sigma_p(\nu_a),\qquad X_a^p\equiv X_{ap}.
\]
这是未分歧圆分域的全局 Frobenius \(\sigma_p\)，同一个自同构在每个 \(\mathfrak p\mid p\) 上实现 \(p\) 次幂。无需假设完全分裂。\(\nu_p\) 是圆分单位，其范数为 \(\pm1\)。

定义
\[
 B_h(q)=\sum_a q_a\nu_a\sum_{j=0}^{h-1}\mu_j(X_a).
\]
对于 \(A(q)=\sum_aq_a\nu_aA_{n,t}(X_a)\)，完整组合首层为
\[
 \boxed{p^2A(q)\equiv-b_{n,t}\nu_p\sigma_p(B_h(q))\pmod{\mathfrak p}.}
\]
若 \(B_h(q)=0\)，该首层确实消失；不能用各坐标正性替代此判断。

固定 \(M\) 与固定有理向量 \(q\) 后，由 \(p>2n\) 得
\(0\le h\le H:=\lfloor(L-1)/2\rfloor\)。这些是有限多个固定代数数。对非零的 \(B_h(q)\)，取整数清分母 \(D_hB_h(q)\in\mathcal O_K\)，排除 \(D_h\) 及其非零整数范数的素因子即可。有限并集独立于 \(n,t,p\)，但依赖 \(M,q\)。不能将其说成对所有 \(q\) 一致。

此外，\(p>2n\) 给出 \(\binom{2n}{n}4^{-n}\) 为单位；由于 \(t<p\)，Lucas 判据精确给出
\[
 b_{n,t}\text{ 为 }p\text{-单位}\iff Ln\bmod p\ge t.
\]
在这个单位条件、\(B_h(q)\ne0\) 和上述固定坏素数之外，所有 \(\mathfrak p\mid p\) 同时满足 \(v_{\mathfrak p}(A(q))=-2\)，赋值规范为 \(v_{\mathfrak p}(p)=1\)。若单位条件失败，不能以同一公式宣称赋值仍等于 \(-2\)，也不能直接除以 \(b_{n,t}\) 而忽略剩余项的赋值变化。

## 4. 共同核的全参数导子证明

\(\mu_j(X)\) 为次数恰 \(j\) 的有理多项式，最高项系数非零。故 \(B_h=0\) 对 \(1\le h\le H\) 等价于
\(\sum_aq_a\nu_aX_a^j=0\) 对 \(0\le j<H\)。乘以 \(\zeta_M-\zeta_M^{-1}\)，三角变换将这些条件化为频率 \(1\le m\le H\) 的正弦和。这里等式是在 \(K\) 中的代数等式，允许施加所有 Galois 自同构；这与禁止共轭未知 period 关系没有冲突。

将上半 primitive 向量延为单位群上的奇函数 \(q(-a)=-q(a)\)，再作乘法群字符分解。每个奇字符 \(\chi\) 的是否被探测由 Gauss 和
\[
 G_\chi(m)=\sum_{a\in(\mathbf Z/M\mathbf Z)^\times}
 \chi(a)e^{2\pi ima/M}
\]
决定。设 \(\chi^*\) 的本原导子为 \(f\)，令
\[
 R_f=\prod_{p\mid M,\ p\nmid f}p,\qquad d_\chi=\frac M{fR_f}.
\]
逐素数 CRT 给出：若 \(p\mid f\)，非零局部 Gauss 和要求 \(v_p(m)=v_p(M)-v_p(f)\)；若 \(p\nmid f\)，Ramanujan 和要求 \(v_p(m)\ge v_p(M)-1\)。因此一切非零频率均被 \(d_\chi\) 整除，最小正非零频率恰为 \(d_\chi\)。具体地，约化到 \(fR_f\) 的单位群每个纤维大小为 \(d_\chi\)，且
\[
 \boxed{G_\chi(d_\chi)=d_\chi\,\mu(R_f)\chi^*(R_f)\tau(\chi^*)\ne0.}
\]
这里 \(\tau(\chi^*)=\sum_{a\bmod f}\chi^*(a)e^{2\pi ia/f}\)，没有暗换共轭字符。任一字符分量被低频矩探测当且仅当 \(d_\chi\le H\)。

若 \(M\) 为奇数，则奇字符 \(f\ge3\)，故 \(d_\chi\le M/3\le H\)。若 \(M\) 为偶数，则 \(L=M/2\)，需要比较 \(d_\chi<M/4\)。奇数导子至少为 \(3\)，且 \(R_f\) 含 \(2\)，故 \(fR_f\ge6\)；偶导子若不为 \(4\)，则至少为 \(8\)。仅 \(f=4\)、\(R_f=1\) 时等于边界 \(M/4\)，这恰好是 \(M\) 为 \(2\) 的幂。

所以共同有理核为：

- \(M\) 非 \(2\) 的幂时，核为零。
- \(M=2^s\)、\(s\ge2\) 时，核恰为由 \(\chi_{-4}\) 的上半 primitive 限制张成的一维有理空间。

这是一项完整的代数核判定；不证明其中任一向量给出真实 period 关系，也不证明首层分母下界本身足以闭合范数净量。

## 5. Beta 归一化、例外方向与移动区间

作者采用二维 simplex 的证明与上面的径向复算一致。若 \(a+b+2<p^2\)，阶乘的 \(p\) 赋值为
\(\lfloor a/p\rfloor+\lfloor b/p\rfloor-\lfloor(a+b+2)/p\rfloor\)，最低为 \(-2\)，且等号要求 \(a\equiv b\equiv-1\pmod p\)。对 \(a=ip-1,b=jp-1\)，Wilson 分块中三个非 \(p\) 阶乘部分的符号恰好抵消，留下
\[
 p^2\frac{(ip-1)!(jp-1)!}{((i+j)p)!}
 \equiv\frac{(i-1)!(j-1)!}{(i+j)!}.
\]
特别分母为 \((i+j)!\)，没有遗漏最终的径向归一化因子。

对于 \(M=2^e\)，令 \(d=M/4\)，奇字符 \(\chi_{-4}\) 的 Gauss 和只在频率 \(dj\)、\(j\) 奇数时非零，值为 \(2id\chi_{-4}(j)\)。上下半群相配，使上半正弦和为 \(d\chi_{-4}(j)\)，故绝对收敛 Fourier 级数给出
\[
 \sum_{a\in I_M}\chi_{-4}(a)\operatorname{Cl}_2(2\pi a/M)
 =\frac1d\sum_{j\ge1}\frac{\chi_{-4}(j)}{j^2}
 =\frac Gd>0.
\]
作者的 Catalan 因子及符号正确。这排除例外向量作为真实关系，不需要 Catalan 的无理性。

固定 \(h\ge1\) 时，\(\lfloor Ln/p\rfloor=h\)、\(p>2n\) 及余数 \(u\ge t\) 精确等价于
\[
 \max(2n,Ln/(h+1))<p\le(Ln-t)/h.
\]
另有的 \(p^2>2Ln+2\) 对此线性增长区间在充分大 \(n\) 时自动满足。若区间的线性长度 \(\ell_h(\kappa)>0\)，素数定理的加权形式 \(\vartheta(x)=x+o(x)\) 给出作者的分母理想范数下界 \(2[K:\mathbf Q]\ell_h(\kappa)n+o(n)\)。固定坏素数不改变该主项。不同 \(h\) 区间互不相交，可相加。

\(\kappa<2\) 的正长度判定通过：非 \(2\) 幂时最早可见 \(h\le L/3\)，\(L\ge5\) 足够；\(2\) 幂除例外分量后 \(h\le L/4\)，\(L\ge4\) 足够。\(\kappa=2\) 时 \((L,h)=(4,1),(6,2)\) 的长度确为零，不能以连续取极限补成正量。

## 6. carry 区域的完整单分母残余

独立核对作者 §7。设 \(m=hp+u\)、\(0\le u<t<p\)，令 \(D=(t-u)\binom tu\)。逐因子展开确得
\[
 \frac1p\binom mt\equiv\frac{h(-1)^{t-u-1}}D.
\]
Euler 系数可写成
\[
 \gamma_{t,k}=\frac{(-1)^{t-k}\binom{m-k}{t-k}}{2k\binom tk}.
\]
若 \(k\le u\)，Lucas 给零；若 \(k>u\)，负上指标恒等式与外部符号抵消，得到
\[
 \gamma_{t,k}\equiv\frac{\binom{k-1}u}{2D}.
\]
因此径向单分母项的符号为 \(+h(-1)^u b_n C_pS_h/D\)，与稿中 (Next) 一致。

定义 \(\mathcal C_p(P)=\sum_{j\ge1}[v^{jp-1}]P/j\)，对于次数加一小于 \(p^2\) 的多项式，\(p\int_0^1P\equiv\mathcal C_p(P)\)。原完整弦多项式在两端各消失至少 \(2n\) 阶，故 \(F_a g_a^{-k}\) 在所有 \(k\le t\le2n\) 下确为多项式；\(\alpha_a\) 的分母在当前好素数上为单位。于是 (Next) 的整个边界和可一次施加 \(\mathcal C_p\)，归一化无额外 \(s_a\) 因子。

原非径向项至多 \(p^{-1}\)，而 carry 区域的外部二项式含 \(p\)，故乘以最后的 \(p\) 后不贡献模 \(p\) 首系数。这证明作者给出的 (Next) 是完整 \(A_{n,t,a}\) 的首系数，不能再遗漏其他项；但它的统一非零性没有随公式一起得到证明。

## 7. 文献范围与最终边界

已直接核读 Krattenthaler–Rivoal 作者稿 §1.1 Theorem 1：\(A,g\) 要取非零 \(\mathbf Z_p\) 值，\(A(0)\) 为单位，满足 \(A(n)\in g(n)\mathbf Z_p\)，以及对所有阶 \(s\) 的指定商同余。Delaygue 的 Lucas/factorial-ratio 定理也有相应整值及结构前提。当前矩的真实 \(p^{-2}\) 层不能被当作这些假设已满足。本稿只使用自行证明的首阶公式，其引用范围恰当。

审定结论：首层、完整方向核、固定坏素数、真实分母下界和 carry 区域的完整公式均通过。需要修正的一处书写是原 §4 把 \(\nu_aC_p(X_a)\equiv\nu_{ap}\pmod{\mathfrak p}\) 写成特征零等号；作者已直接修正文稿，并同步明确 §3 的多项式等式位于有限域；最终版本读回通过。

尚未解决：小素数和顶点处的全部成本、(Next) 完整和的进一步消去、全实嵌入与有限处的最终净量。这里的代数 Galois 运算从未共轭未知 period 关系；一般独立性猜想仍未证明。
