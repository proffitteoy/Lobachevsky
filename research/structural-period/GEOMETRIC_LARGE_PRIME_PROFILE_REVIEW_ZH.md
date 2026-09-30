# 未归一化大素数 profile：独立审稿

对象：[原正幂族专用binomial格](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md)、[大素数profile](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[真实第二层密度](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md)。这些属于原 H_L^(2n) 族，不自动套到 primitive W^nS_n。

2026-09-30。全文终审通过。两处局部/范数量词已精确化并读回。最终源 SHA256：`a82f284549e264ee0ce9bb54f1aaf9686a0d85d96013ae43d2bb519a1dc9d1ef`。[GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md) 全程保留原未除 b 的 \(a_{n,t}(q)\)。

## 1. 两位 carry 与完整自动单层条件

由 \(p^2>2m+2\)，所有所用 factorial 参数小于 \(p^2\)，不发生遗漏的高位 carry。\(\binom{2n}{n}\) 与 \(\binom mt\) 的赋值分别为 \(\mathbf1_{2b\ge p}\)、\(\mathbf1_{c>u}\)。精确 Euler factorial 式给
\[
 v_p\gamma_{t,k}=
 (H-K-\mathbf1_{d>u})+(K-\mathbf1_{d=0})
 -(H-T-\mathbf1_{c>u})-T,
\]
即稿中 (GammaDigit)。\(d=0\) 与 \(d>u\) 不会同时发生，故负赋值至多为 −1，(BadK) 是精确判据。

外部 binomial 有 carry 时，原 A₀ 的双层被消一层，且全部 γ 为 p 整，给完整 (Auto1)。中央 carry 时，所有共振 \(j\equiv n\pmod p\) 的非径向二项式系数均因 Lucas 低位为零而含 p，抵消其频差分母；不是仅处理径向项。当 \(t<p\) 时所有 γ 确为 p 整，得到完整 (Auto2)。对 \(t\ge p\) 没有作无根据推广。

## 2. Top0 的共振系数

非径向项第二层只可能来自频差 \(2L(n-j)\) 中的 p。写 \(j=n-ep\)，则乘 p² 后的因子为 \(\lambda_j/(2Le)\) 乘一次 Cartier 积分，全部非共振项消失。\(e<p\) 且 \(p\nmid2L\)，系数合法。

中央无 carry 时，Lucas 与 \(4^p\equiv4\) 给
\[
 \lambda_{n-ep}\equiv
 (-1)^e\binom{2a}{a-e}\binom{2b}{b}/4^{a+b}.
\]
这和完整径向项 \(-b_nC_pS_H\) 一起给稿中 (Top0)，没有漏去与中心同阶的非径向共振和。

## 3. Dwork0 是完整代数余项的降阶

共振单项可写为
\[
 z^{L(n+ep)}w^{L(n-ep)}
 =T^{Lb}\bigl(z^{L(a+e)}w^{L(a-e)}\bigr)^p.
\]
因为 \(2L\) 是 M 的倍数，原本原顶点的插值项在反对称配对中消失，整个弦项保留的基微分正是
\[
 T^{Lb}\frac{1-2v}{v(1-v)}dv=-\frac{T^{Lb}}{1-T}dT.
\]
在 T 坐标展开为 \(-\sum_{j\ge Lb}T^jdT\)，Cartier 选择 \(j\equiv p-1\)，故下界变为 \(l=\lfloor Lb/p\rfloor\)，得到 \(-T^l dT/(1-T)\)。无 p 次根版本同时对系数作 Frobenius，所以最终使用 \(T_{X^p}\)，与稿中一致。

提出 p 次幂部分后，旧分母 \(Z-Z^{-1}\) 与新分母 \(Z^p-Z^{-p}\) 之比恰给 \(C_p(X)\)。余下的每一个低次数 angular 项都与 \(W_{a,l}=T^lH_L^{2a}\) 的对应项相同。径向部分也相同，因为 \(H=La+l\) 且 \(b_n\equiv b_ab_b\)。因此得到整个 A 的同余
\[
 p^2A_{n,0}(X)\equiv b_bC_p(X)A[W_{a,l}] (X^p).
\]
\(\varepsilon_n=1\) 时两边模 p 同为零。\(2H<p\) 保证低次数余项的所有分母为单位。

这里最终权重的原 period 系数为 \(b_a\ne0\)：在单位圆上 \(T^l=1\)，不会因这次降阶意外把 period 投影消掉。方向式使用 \(\nu_aC_p(X_a)\equiv\nu_p\sigma_p(\nu_a)\)，只作用于明确的代数数，未共轭原未知关系。

固定截断 \(x=n/p\le R\) 时仅有限个 \((a,l)\)，故非零代数 profile 的范数坏素数可作固定有限并集。不能对 R 增大后的坏素数无依据地作统一排除。尾界 \(2/R\) 是有理整数共同分母的 \(\log/n\)；使用 ideal norm 时必须乘 \([K:\mathbf Q]\)。

## 4. 高极点与模 p² 的完整判据

\(\Omega_p(N)=N!/p^{\lfloor N/p\rfloor}\) 的模 p 式正确。对 (BadK) 项，四个 factorial 的指数总和为 −1，因此所列单位比精确是 \(p\gamma\pmod p\)。乘原边界的一次 Cartier 提取后，(TopFull) 恰含全部可能的第二层。

把 \(F=G^n\) 按 \(n=ap+b\) 压缩时，高位由 \(G^{\sigma_p}(v^p)^a\) 给出。\(k=Kp+d\) 的高位端点因子同样可以提出；\(K=2a+1\) 时出现的临时简单分母，由完整低位端点消失抵消。文稿没有把该临时有理表达误作已完成的逐项多项式。

Wilson 模 p² 展开为
\[
 \Omega_p(ap+b)\equiv(-1)^aa!b!\{1+ap(H_b-W_p)\}\pmod{p^2}.
\]
整块的谐和和模 p 为零，部分块给 \(apH_b\)，\(((p-1)!)^a\) 给 \(-apW_p\)，所以符号与系数通过。完整 A 的各项最多双层，逐项按赋值 0、−1、−2 保留指定精度，确能编译 \(p^2a\pmod{p^2}\)。

若仅某个 \(\mathfrak p\) 的首层为零，\(R_2/p\) 必须在该未分歧局部分量取；其它分量未必能除 p。完成这一限定后，指数 2、1、0 的判据精确。不能由算法存在推断剩余 harmonic/Wilson/Fermat 型系数统一非零。

## 5. raw 对象的 PNT 积分预算

外侧单层窗口对应 \(x\in[1/(2L),1/L)\)，在其中两个自动 carry 指示都为零，故没有重复减项。\(\Delta_{L,\kappa}\) 是外部 binomial carry，\(C_\kappa\) 是中央 carry 且 \(t<p\)，取并集必须用 \(\Delta+(1-\Delta)C\)，作者的方向正确。

有限 x 截断上只有有限 floor 跳点，PNT 允许端点的 \(o(n)\) 变化；统一尾界后再令 R 增大。固定坏素数保留 \(4^n\alpha^t\)，其余小素数 LCM 层为 \(o(n)\)。因此
\[
 \mathfrak B(L,\kappa)=\log4+3L-
 \int_0^\infty U_{L,\kappa}(x)\frac{dx}{x^2}
\]
确为原未归一化对象的共同上界。熵积分可由 Kummer 与 Stirling 独立得到；\(\kappa=0\) 时中央积分为 \(\sum_{j\ge0}(1/(j+1/2)-1/(j+1))=\log4\)，所以 raw 上界确降到 \(3L\)。这是一组移动好素数节省的总量抵消固定 \(4^n\) 成本，并不是声称 2 处的实际分母已被逐项消去。

最终裁决：数学公式和预算全部通过。一般高极点的完整剩余系数非零性、全部最小理想及同一对象的净量仍未解决；自动 envelope 为零不表示精确双层一定存在。
