# 齐次化 actual 第一 Schur 层：独立审定

2026-10-01。结论：通过；原稿保持不变。

源：`BROWN_HOMOGENIZED_ACTUAL_FIRST_SCHUR_ZH.md`。
SHA256：`16e33e5f26b0832701dd7fcb51a81db0f06a3fa4e54840180fa60073bfd89007`。

## 1. 实际原窗口与 lift

保留前稿T=2D、J≥D/2的合法原空间及全部显示prime条件。R^b saturated radical lift使m′=m+2b=Hp+b，2b≤t≤2D。原p>4(J+D)给2n<p、2D<p，且p∤L。原p²>2[m+4(J+D)]+2又给p²>2m′+2；无需增加新expanded-degree窗口。H<p，所以H为单位。

已审Schur消元说明pZᵗÃZ确是实际第一剩余层，而不是仅一块随意压缩；A高块消元对pA_rad的修正模p消失，B低块的一阶reduction仍为单位。以下公式严格针对这个同一lift。

## 2. 全部 boundary Cartier 项

对r≥b+1，实际商F′/X^r在good prime处整且为多项式，degree≤2Hp−2<p²。故p倍其完整积分的reduction为

Σ_(a=1)^(2H−1) a^−1[v^(ap−1)](F′/X^r)。

所有a<p，均可逆；不能只取p−1系数。对r≤b，积分仍至多一层p，但可能有更高的a索引；它们应在证明降阶系数含p后才整体丢掉，正文的论证顺序正确。

## 3. simple-pole anchor 无需扩大窗口

F′的harmonic展开中非中央k=Lr，0<|r|≤n<p，因p∤L而为单位。去除R幂后，harmonic simple-pole项由旋转Stokes得到次数≤2|k|−1<p²的chord积分，外部除数k也是单位，故至多单层p。

余下polynomial moment的径向分母是2(d+|k|+1)，至多含一层p。若它不含p，boundary最多单层已足够。若d+k+1≡0，则chord单项的A+1≡k、B+1≡−k，给

∂_v[z^(A+1)w^(B+1)]≡k(z′w−zw′)z^Aw^B。

k和z′w−zw′在good prime处均为单位。因此该单项模p是精确导数，所有v^(ap−1)系数都为零。boundary此时本身p整，即使径向分母含p也不产生p²。

只剩中央β_nR^(m′)/X，其n=0 scalar residue只需p²>2m′+2，已由原条件涵盖，floor(m′/p)=H。因此p²A₀(F′)=γ_Hβ_n mod𝔭。γ_H不是原pivot的γ_(H−1)，可以为零；原稿没有额外假设它为单位。

## 4. 降阶系数、B₁与实际A₁

使用已修正的完整有效pole公式，必须保留1/[r binom(t,r)]。在整数根m′=b处，t>b给

[(-1)^t binom(m′,t)]/p≡H(−1)^(b+1)/[t binom(t−1,b)]。

由此得正文B₁ entry。t及所有相关factorial小于p，因此w_t为单位。

r≤b时binom(m′−r,t−r)由Lucas含p，整个boundary项对pA_t无贡献。r>b时，通过binom(m′,t)/binom(m′,r)的根上一阶比，连同外部符号得到精确系数binom(r−1,b)/w_t，未留下额外H或负号。结合anchor及全部Cartier项，正文(3)成立。

B₁为unit来自同一radical完整Smith profile，也可由后续Jacobi补充独立验证；不能从A的weighted numerator秩猜测。

## 5. 截断恒等式与rank边界

正文的有限负二项式求和恒等式精确成立。它只是完整forcing值的重新表达。entrywise乘w_t的算子虽在矩阵空间可逆，却不保持矩阵rank：本family自身的B₁满radical rank，而加权后变为全1径向矩阵张量angular H，rank只有D+1。b<D且radical维数增长时产生严格rank放大。

因此不能从求和前若干forcing项的低rank，经逐项除w_t或inverse-Cauchy操作推出实际A₁低rank或小kernel。Jacobi对角化已知unit部分，也不能自动对角化Cartier perturbation。本稿没有作这些非法推断。

## 6. 独立核算

配套独立精确核算（辅助脚本及输出指纹见本轮来源记录；不作为正文证明的额外前提）包含21个实际原窗口chord reduction检查：M=10、L=5、D=J=3、p=31、b=2、H=2。逐个n及t提取全部Cartier系数，核对root上的B₁ derivative、r≤b的消失及r>b系数，并与后续完整相消式比较。此实例满足原条件，未增加prime窗口。

同时完成42组截断二项式/incomplete-beta恒等式及25组Jacobi norm determinant检查。有限核算仅辅助检错，全窗口证明如上。实际A₁ rank仍未获证。
