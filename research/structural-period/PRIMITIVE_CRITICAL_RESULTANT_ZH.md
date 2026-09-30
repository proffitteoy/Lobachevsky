# 全部角峰高的精确 resultant 乘积

相关：[Chebyshev实代价](PRIMITIVE_CHEBYSHEV_TRADEOFF_ZH.md)、[审定](PRIMITIVE_CHEBYSHEV_TRADEOFF_REVIEW_ZH.md)、[峰高resultant](PRIMITIVE_CRITICAL_RESULTANT_ZH.md)、[审定](PRIMITIVE_CRITICAL_RESULTANT_REVIEW_ZH.md)。

2026-09-30。独立全参数补充，已通过独立审读，见 [PRIMITIVE_CRITICAL_RESULTANT_REVIEW_ZH.md](PRIMITIVE_CRITICAL_RESULTANT_REVIEW_ZH.md)；不修改已冻结实分析主稿。不把峰点或峰高擅自视为原实圆分域的全部 Galois 嵌入。

## 1. 临界多项式

令 $f=f_M$ 为首一平方自由实多项式，degree $R$，全部根在 $(-2,2)$。置
\[
A(X)=4-X^2,\quad W(X)=A(X)f(X)^2,
\]
\[
g(X)=Xf(X)-A(X)f'(X).
\]
则
\[
W'=-2fg,\qquad\deg g=R+1,\quad\operatorname{lc}(g)=R+1.
\]
已证每个零点间区间各有唯一非退化峰 $x_i$，$0\le i\le R$。它们恰是 $g$ 的全部根；与 $f$ 的根及 $\pm2$ 都不重合。记 $M_i=W(x_i)>0$。

置
\[
V=|f(2)f(-2)|,\qquad\Delta=|\operatorname{disc}f|.
\]
由于 $f$ 的根全实且单，$\operatorname{disc}f=\Delta>0$。

## 2. Resultant 的符号核算

采用 $\operatorname{Res}(P,Q)=a_P^{\deg Q}\prod_{P(\alpha)=0}Q(\alpha)$ 的标准约定。

首先，$A$ 的首项为 $-1$，所以
\[
\operatorname{Res}(g,A)=(-1)^{R+1}g(2)g(-2).
\]
$g(2)=2f(2)$、$g(-2)=-2f(-2)$，且 $f(2)f(-2)=(-1)^RV$，故
\[
\boxed{\operatorname{Res}(g,A)=4V.}
\tag{2.1}
\]

其次，$R(R+1)$ 为偶数，所以 $\operatorname{Res}(g,f)=\operatorname{Res}(f,g)$。在 $f$ 的根 $\alpha$ 处，$g(\alpha)=-A(\alpha)f'(\alpha)$。因
\[
\prod_{f(\alpha)=0}A(\alpha)=V,
\quad\prod_{f(\alpha)=0}f'(\alpha)=(-1)^{R(R-1)/2}\Delta,
\]
得到
\[
\boxed{\operatorname{Res}(g,f)=(-1)^{R(R+1)/2}V\Delta.}
\tag{2.2}
\]
利用 resultant 的乘法性，
\[
\boxed{\operatorname{Res}(g,W)=4V^3\Delta^2>0.}
\tag{2.3}
\]

## 3. 峰高乘积恒等式

因为 $\deg W=2R+2$、$g$ 的首项为 $R+1$，(2.3) 等价于
\[
\boxed{\prod_{i=0}^R M_i
=\frac{4V^3\Delta^2}{(R+1)^{2R+2}}.}
\tag{3.1}
\]
这对全部 $M$ 成立，不由有限例拟合。于是
\[
\mu_{\min}\le
\frac{(4V^3\Delta^2)^{1/(R+1)}}{(R+1)^2}
\le\mu_{\max}.
\]
它把实际角峰率与插值中出现的 endpoint resultant / discriminant 数据直接连接起来；但粗分母中的幂次不能仅凭这条乘积式就宣称被消去。

## 4. 两个常数核对与数域边界

- $f=X$：$R=1,V=4,\Delta=1$，右端为16，两个峰高均为4
- $f=X^2-2$：$R=2,V=4,\Delta=8$，右端为 $16384/729$；峰高为 $16,32/27,32/27$

这些只是符号/归一化核对，证明已在 §2 完成。

(3.1) 是 $g$ 的全部根形成的代数 resultant product。一般不能把它读成 $N_{K/\mathbb Q}(M_*)$，其中 $K=\mathbb Q(\zeta_M+\zeta_M^{-1})$。例如 $M=12$，原域为 $\mathbb Q(\sqrt3)$，而两个外侧峰点为 $\pm\sqrt{11/3}$，不在该域内。若另引入临界点域或其分裂域，就必须单独计入扩域次数、各嵌入对应关系以及原 period 方向如何拉回；本稿没有把该扩域当作免费。

原猜想所需的同一辅助数完整实/有限处净量仍未建立。
