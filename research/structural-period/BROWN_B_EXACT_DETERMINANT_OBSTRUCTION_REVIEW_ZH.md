# 实际 B 的小阶 Smith 与大单位 minor：独立审读

2026-10-01。审读源 `BROWN_B_EXACT_DETERMINANT_OBSTRUCTION_ZH.md`，SHA-256 `e2c7320d12a6d21a4032ce87577584dc3beb11a3cfd869e1414ea2411dbe2559`。全文逐式通过，无需数学修改。下述核验始终针对原整数 B，不是 CT 系数的 Hermitian Gram。

## 1. 原 CT 与差分基

CT_xy((1+x+y)^(Ln+h)/(xy)^n) 正是原 β(h,n)。将每个 R^i 改为 (R−1)^i 是同一二维 block 上的整幺模三角变换，因此整数 Smith 和全部 finite-field ranks 不变。变换后取出 (x+y) 总次数 2n，给 central binomial ×binom(Ln,2n−h)；越界下标取 0 的规范正确。

形式分离 Λ(F(r,t))=CT_r μ(F(r,f(r)z)) 也直接在每个 r^h t^n 上成立。μ 虽可由 arcsine 正测度表示，外部 CT_r 仍非正积分，正文没有将原 B 冒充正定矩阵。

## 2. D=1 的全参数 Smith

已独立展开四阶矩阵并符号核对

\[
\det B=4L(L+1)(L^2-5L+3).
\]

第一整 pivot 后的三阶块分别出现

\[
A-u^2=L(L-1)(3L^2-7L+3),\quad
C-2Lu=2L(L-1)(3L-2),\quad
E-4L^2=2L(4L-3),
\]

全部为偶数。所列二阶 minor=2、三阶主 minor=−4 确实存在。经整消元后，所有二、三阶 minors 分别被 2、4 整除的断言方向正确；故 determinantal divisors 为 1,2,4,|detB|，得到正文完整 Smith 形。最后 invariant factor 被 2 整除，次序合法。

L²−5L+3 的两根均非整数，因此 L≥2 时 determinant 不为零。L7,p17 的真实正指数例子、p=2 的指数表、所有奇素数的完整秩分类均精确。该例只反驳从 entry factorial 单位性推出 detB 单位性的普遍方法；它不证明同一 stack 必然保留该正指数。

## 3. 原模块中的角向正交子空间

正文 Q_j 的展开为

\[
Q_j=\sum_{\ell=0}^j a_{j\ell}r^{2\ell}(1+r)^{L(j-\ell)}t^\ell.
\]

由于 L≥2，径向次数≤Lj。因此加 r^i、两个可能不同的 t-shifts 后确实都在原 full-grid 空间，未换用更宽模块。q₁≠q₂ 允许 n₀ 为奇数，只形成合法的 mixed compression P^tBQ；无需把它错误称为同一正 Gram。

代入 t=f(r)z 后，angular weight 为 z^(2J+q₁+q₂)=z^n₀，j≠k 项严格为 0。j=k 时

\[
r^{i+k+4j}f(r)^{n_0+2j}
=r^{i+k-2n_0}(1+r)^{L(n_0+2j)}.
\]

所以 radial block 恰为 h_j binom(L(n₀+2j),2n₀−i−k)，所有公共 shift 和指数正确。

## 4. determinant 乘积及 analytic continuation

中央二项式 Hankel 的 (4.1) 与已审 Beta/Selberg 公式逐项相合。一般标准化 beta moment determinant (4.3) 在正参数区可由 Selberg γ=1 得到；两侧为有理函数，故在没有 denominator pole 的地方可继续。

用于 radial block 的 α=−b、β=a+1，使 α+β=a−b+1 为正整数。虽个别高次数 Pochhammer 为 0，s≤b+1 保证 determinant 乘积不出现非法负 factorial，且分母始终不为 0；所得 (4.2) 的符号 (−1)^(s(s−1)/2) 正确。也可通过反转行、将矩阵改成 binomial Toeplitz minor 直接取得同一公式。

因此 (4.4) 是原 B 上所选压缩的真实完整乘积，不是对整个 detB 的错误乘积猜测。已重读 Krattenthaler §2.7 与 Forrester–Warnaar §1.1 的原文定理及收敛条件；具体归一在本文重新核过。

## 5. p-unit 与系数格

若 p>a_j+s_j−1，radial 乘积中最大的 numerator 参数为 a_j+s_j−1；分母最大值为 a_j−b+2s_j−2，不超过前者，因为 s_j≤b+1。因此所有 factorial 都为 p 单位。

同时 a_j=L(n₀+2j)≥2n₀+4j，足以保证 H_j(n₀)、H_(j+1)(n₀) 的全部参数小于 p。故 h_j 为 p 单位。p_j 的 monic 正交系数由整数 moments 与 determinant 为 p 单位的线性系统得到，全部 p 整。这里不能也无需把其有理 coefficients 声称为全局整数。

所以 P、Q 的 entries 在 Z_(p)，压缩 determinant 为单位。双重 Cauchy–Binet 表明它是原 B 的 R 阶 coordinate minors 的 p-整线性组合，至少一个必须是单位。不存在非幺模换基后免费约掉 determinant 的问题。

n*=max(2J,ceil(D/2)) 的选择保证 2n*≥D。又

\[
\max(q_1,q_2)\le\lceil D/4\rceil,\quad
K\le\lfloor D/2\rfloor,
\]

从而 K+max(q₁,q₂)≤D（D=0 亦直接成立）。因此全部 j≤K 的完整 radial block 均合法。阈值 T=Ln*+D+LK 及 rank R 的精确求和式正确。更细 (5.2) 的 p−a_j 正好等价于 s_j≤p−a_j，即严格参数上界，没有 off-by-one。

## 6. 真正作用于 stack 的范围

原 B 的 R 阶单位 minor 给 rank(B modπ)≥R。B 的 row module 包含于 stack row lattice 与 O^N 的交，后者 reduction rank 等于 stack 非正 Smith 指数的个数。因此正指数个数≤N−R，方向正确，即使 A 具有负指数也成立。

但本稿没有限制那些正指数的高度，不能从此直接得到正内容总量或负全范数阈值。全文最后的边界准确：小阶完整 Smith 与大单位块均可发布，一般 B 的整个 determinant 和 stack lift 仍未解决。

## 7. 审定状态版终读

2026-10-01。最终源 SHA-256 `cfec0f5022e8ca4e70367e8cc3ef79e1ccebb6a9d2dc5d88b1efa23ae8a48c47`。将首句状态及 review 链接替回原“新研究，独立于旧 R26 冻结目录”句后，SHA-256 精确复得 `e2c7320d12a6d21a4032ce87577584dc3beb11a3cfd869e1414ea2411dbe2559`。数学正文逐字未改，终版通过并冻结。
