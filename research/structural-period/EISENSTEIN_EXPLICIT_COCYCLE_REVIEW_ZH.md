# Γ(4M) Eisenstein cocycle：独立审定

相关：[显式 cocycle](EISENSTEIN_EXPLICIT_COCYCLE_ZH.md)、[独立审定](EISENSTEIN_EXPLICIT_COCYCLE_REVIEW_ZH.md)。

2026-09-30。全文 §§0–7 通过。审阅 [EISENSTEIN_EXPLICIT_COCYCLE_ZH.md](EISENSTEIN_EXPLICIT_COCYCLE_ZH.md)，SHA256：`a16c0996e654f43fe02d1d4d4ba804734b740198c04b10b37115e9149c538ae7`。

本审稿独立复算双 Hurwitz 展开、两个潜在极点的消除、一次项的 Abel 修正和全部有限和规范。结论来自稿中的自足推导；未把尚未完成的 Sczech/Stevens 文献对照当作证明，也没有以一般 Eisenstein rationality 替代常数核验。

## 1. 双 Hurwitz Mellin 分解及所有相关极点

当 \(\Re s>1\)，双级数绝对收敛。\(C\) 为 \(4M\) 的倍数，故 \(\alpha(m)\) 与 \((-1)^{n-1}\) 都可按模 \(C\) 分组，精确得到
\[
 D_\gamma(s)=C^{-2s-2}\sum_{r,l=1}^{C}
 \alpha(r)(-1)^{l-1}e(arl/C)\zeta(s+2,r/C)\zeta(s,l/C).
\]
其仅有的潜在 Hurwitz 极点为 \(s=1,-1\)。在 \(s=1\)，内层根单位和仅可能在 \(r=C/2\) 非零，而 \(\alpha(C/2)=0\)。在 \(s=-1\)，先对 \(r\) 求和，支持于 \(l=jC/M\) 与 \(C-jC/M\)；两者均为偶数，\(B_2\) 偶对称，符号相反，留数消失。因此 \(D_\gamma\) 在两点都正则。

Gamma 因子在 0、−1 的简单极点给出常数与一次项。移线到 \(-1-\epsilon\)、\(0<\epsilon<1\)，不会遗漏更高 Gamma 极点。有限 Hurwitz 和的竖条多项式增长与 Gamma 指数衰减给 \(O(t^{1+\epsilon})\) 余项，并在 \(|\arg t|\le\pi/2-\delta\) 内一致。因此可以代入 \(\gamma(iY)-a/C\) 所处的闭子扇区。

## 2. 常数项的二分之一和 C² 因子

对于非奇异 residue 类，\(\zeta(0,x)=1/2-x\) 的有限 Fourier 和是
\(e(ar/C)/(1+e(ar/C))\)。减去 \(1/2\) 后，\(\beta_{C-r}=\beta_r\)，于是正整数周期和是双边和的一半：
\[
 \sum_{m\ge1}\frac{\beta_m}{m^2}
 =\frac{\pi^2}{2C^2}\sum_{r=1}^{C-1}\beta_r\csc^2(\pi r/C).
\]
因此 \(D_\gamma(0)=\eta_c+\pi^2R_\gamma\)，稿中全部归一化正确。\(r=C/2\) 的原级数项恒为零，应直接删去，不能把有限和中的形式 \(0\cdot\infty\) 当作任意极限。

## 3. 一次项必须保留 Cη 的 Abel 修正

写 \(s=-1+\epsilon\)，\(\zeta(1+\epsilon,x)=\epsilon^{-1}-\psi(x)+O(\epsilon)\)。原留数总和为零，所以 \(C^{-2\epsilon}\) 的导数不留下 \(\log C\) 项；但另一个 Hurwitz 因子的导数不能删除。

对 \(r\) 的根单位和逐项计算，利用 \(a\equiv1\pmod M\) 及支持下标均为偶数，准确得到
\[
 C\sum_jc_j\{\zeta'(-1,j/M)-\zeta'(-1,1-j/M)\}.
\]
Hurwitz Fourier 展开的奇部分为
\[
 \zeta(s,x)-\zeta(s,1-x)=
 \frac{4\Gamma(1-s)}{(2\pi)^{1-s}}
 \cos(\pi s/2)\sum_{n\ge1}\frac{\sin(2\pi nx)}{n^{1-s}}.
\]
在 \(s=-1\) 求导时，余下因子的导数都乘以零；只留下 \(\cos(\pi s/2)\) 的导数，系数为 \(1/(2\pi)\)。所以第一项为 \(C\eta_c/(2\pi i)\)，没有混入其他方向的 dilogarithm。

第二项中 \(\alpha(r)Z_r\) 为奇函数。配对 digamma 后
\[
 -\sum_r\alpha(r)Z_r\psi(r/C)
 =\frac\pi2\sum_r\alpha(r)Z_r\cot(\pi r/C).
\]
因此
\[
 2\pi iD_\gamma(-1)=C\eta_c+\pi^2S_\gamma.
\]
Gamma 在 −1 的留数为 −1，而 \(t=-2\pi i\varepsilon\)，两者合成的系数为正 \(2\pi iD_\gamma(-1)\)。文中的 (2.6) 符号正确。直接在 cusp 逐项微分而遗漏这项，会使 coboundary 错误。

## 4. 从渐近到精确多项式及 γ 的范围

\(G_c''=(2\pi i)^2(E_c-8E_c(2\tau))\) 的 weight 3 模性与 Bol 恒等式给 \(P_\gamma''=0\)。又
\(\gamma\tau-a/C=-1/[C(C\tau+d)]\)，把已核渐近代入并比较一次、常数项，精确得到
\[
 \boxed{P_\gamma(\tau)=\eta_c(C\tau+d-1)
 +\pi^2\{R_\gamma(C\tau+d)-S_\gamma/C\}.}
\]
没有未确定的解析余项。\(C<0\) 用逆元与 cocycle 恒等式覆盖；\(C=0\) 时 \(\Gamma(4M)\) 中只有 \(a=d=1\) 的允许整数平移，直接由周期性给零，不需要代入有 \(1/C\) 的公式。

在 \(\Gamma(4M)\) 上，\(A_\theta\) 的 weight 1 字符平凡。因此 \(\eta_c=0\) 时固定实际 scalar \(B=A_\theta G_c\) 当且仅当这个一次多项式为零；对于 \(C>0\) 等价于 \(R_\gamma=S_\gamma=0\)。这没有把模线丛固定性误当作 scalar 固定性。

## 5. 固定数域与一次清分母格

对 \(r\ne C/2\)，有限二次幂和给
\[
 Z_r=\frac{e(ar/C)}{C(1+e(ar/C))^2}
 =\frac1{4C}\sec^2(\pi ar/C).
\]
分母 \(C\)、\(4\) 与符号均正确。有限和先位于含 \(\zeta_{2C}\) 的域；对于固定 \(K=\mathbf Q(\zeta_{4M})\) 的自同构 \(\sigma_h\)，\(i\) 与 \(\alpha(r)\) 均固定，所有三角函数的下标变为 \(hr\)。因 \(h\equiv1\pmod M\)，有 \(\alpha(hr)=\alpha(r)\)，重标求和得到 \(R,S\in K\)。这是合法的代数 Galois 操作，与未知 \(\eta_c=0\) 的数值关系无关。

取有限生成集并清掉它们一次多项式系数的代数整数分母。slash 作用满足
\[
 (A\tau+B)|_{-1}\gamma=A(a\tau+b)+B(C\tau+d),
\]
其矩阵与逆矩阵均为整数。因此 cocycle 和逆元公式都保持同一个 \(\Delta^{-1}\mathcal O_K^2\)，不会随 word 引入新素数。稿中固定格结论成立；它不意味着 cocycle 核有有限指标，也不提供 CDT 净预算。

## 6. §7 的正逆参数化与群论边界

\(r\mapsto r+C/2\) 保持 \(\alpha\)，并将 \(\cot x\) 变成 \(-\tan x\)、\(\sec^2(ax)\) 变成 \(\csc^2(ax)\)，因为 \(a\) 为奇数。再作 \(r\mapsto ar\)，保持 \(\alpha\)，得到
\[
 S_\gamma=-CR_C(a^{-1})=-CR_C(d),\qquad
 Q_\gamma=R_C(a)(C\tau+d)+R_C(d).
\]
\(a^{-1}\equiv d\pmod C\) 来自 determinant 1。\(a=1\pmod C\) 时，\(\tan x\csc^2x=1/(\sin x\cos x)\)，半周期平移正好变号，所以 \(R_C(1)=0\)。这些是全参数恒等式，不是有限扫描。

右 cocycle 恒等式给 \(Q_{h_1\gamma h_2}=Q_\gamma|h_2\)（\(h_i\) 在已知核内），右作用可逆，故核中左右夹乘不能消除非零误差。核是 subgroup，但一般 cocycle 的零集没有自动正规性；固定域或固定格均不能推出有限商。

最终裁决：全文数学通过，可用于逐个精确计算非核群元素的原 period-cocycle。尚未证明存在 Kummer character 非零的核元素，也未证明一个更大的 scalar stabilizer 或 escape 机制。相关文献规范的后续核对不应被倒写成已使用的一手结论。
