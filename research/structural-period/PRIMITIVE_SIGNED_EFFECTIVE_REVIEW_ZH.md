# 有效 holonomic 消去与有限 jet 判零独立复核

相关：[signed真实率主稿](PRIMITIVE_SIGNED_SADDLES_ZH.md)、[相位审定](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md)、[有效判零审定](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)、[全方向率旗标](PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md)、[旗标审定](PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md)。

2026-09-30。复核对象为 [PRIMITIVE_SIGNED_SADDLES_ZH.md](PRIMITIVE_SIGNED_SADDLES_ZH.md) 的 §5–§8；相位与推前密度的独立复核另见 [PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md)。结论：有效消去、有限首阶判据及其用于最终次数稳定的逻辑成立。原实际次数族的“恒零”须按正文修订限定为稳定后；固定次数分支才是全部非负整数 n。

## 1. 文献条件确实满足

核读 Oaku 的 [原文](https://arxiv.org/abs/1108.4853v2) Theorem 1、Algorithm 4、Algorithm 8 / Theorem 4，以及作者 [勘误](https://www.lab.twcu.ac.jp/oaku/JSC2013errata.pdf)。有效积分消去在此使用的是标准单纯形上的局部解析代数函数与可积半整数幂权，不是任意非紧积分。

- 参数限制在零点的一个足够小邻域后，积分变量支撑始终包含于同一个紧单纯形，满足勘误要求的 proper support
- 各坐标边界的指数为 −1/2，局部可积；对幂指数在该值附近的延拓也有局部可积余量
- 如果用 Algorithm 8 的捷径，应先按勘误对边界多项式作 localization / saturation。不能省略这一步，也不能直接声称原文未修正的普遍输入已经正确
- 固定代数分支通过定义方程和指定局部根给出。消去所用的代数系数域可取所有临界点、所需平方根和权系数生成的有限实代数扩张

对一个参数的 holonomic 积分，可有效取得非零常微分算子。对有限多个块取公共左倍数仍得到非零算子，能够消去任意指定的同指数组。无需最小算子或正则奇点假设。

## 2. 有限 jet 的系数没有未知 period

代数 Morse 反函数在指定正导数分支上具有可计算的代数 Taylor 系数。将平方坐标的全部符号分支相加后，奇次项消失，留下解析代数偶部。固定单纯形的归一化单项式积分为

\[
\frac{\prod_j(1/2)_{\alpha_j}}{(\beta+1)_{|\alpha|}},
\]

它是有理数。因此每个有限 jet 都可用有限代数运算生成。共同 Gamma / π 因子已在正文中单独提取，乘同一非零常数不影响 annihilator 或判零。这里没有求一个一般 period 的精确零值。

## 3. indicial 有限阈值直接成立

设非零算子 L=Σ p_j(w)∂^j，δ=min(ord₀ p_j−j)，并取

\[
I_L(z)=\sum_{\operatorname{ord}_0p_j-j=\delta}
\operatorname{lc}_0(p_j)(z)_j.
\]

参与求和的最大 j 给唯一最高次数项，所以 I_L 不可能是零多项式。若解析解 U 的首项是 u_K w^K，则 L U 中最低可能幂 w^{K+δ} 的系数为 u_K I_L(K)。所有更高 Taylor 项或更高系数阶只能贡献更高幂；K<j 时下降阶乘自动为零。因此非零解析解的首阶 K 必为 I_L 的非负整数根。

有限实代数系数多项式的实根可有效隔离，非负整数根集合也可有效求出。检查直到其中最大根的全部 jets，足以决定 U 是否恒零。集合为空时，唯一解析解就是零。此论证并不假定 L 在零点为常点或正则奇点。

## 4. 从局部判零到整个序列的范围

仅凭 D-finiteness 不能把全阶消失自动扩成整个积分为零。正文另已建立每一同指数组的推前密度在整个 (0,E) 实解析，且两端没有原子；配合解析恒等定理，局部零 germ 才推出该组全部 Mellin moments 恒零。不能略去这两项几何条件。

对系数 Cramer minors，同样的有限判据与严格正相位给出：每个系数要么整序列为零，要么有最大非零指数组和有限首阶，从而最终非零。有限多个系数遂使实际次数最终稳定。固定稳定次数分支的所有 n 与原实际次数序列稳定以前的少数项应保持区分。

## 5. 所证明的边界

这是针对同一几何辅助族的真实实指数与消失方向的有效分类。它没有证明最小分母理想的全局渐近，也没有使另一个嵌入中的原 period 消失；不能由此宣告 Milnor 猜想或完整范数矛盾成立。算法可能很大，本次没有声称多项式复杂度，也没有用样本拟合代替有效消去。

## 6. 最终正文读回

已读回最终正文 SHA-256 `35ed5b5513554f053dabfcadc0dc155758c6129e6e87d5c9ba493e17cd154417`。§6.1 采用更直接的主实现：令 z_j=t_j²，半整数幂与 Jacobian 恰好相消，被积函数成为固定正象限闭球上的光滑代数函数。因此直接使用 Algorithm 4 即可，实际主实现完全不需要 Algorithm 8；前述 saturation 提醒仅适用于被放弃的可选路线。

§8 的截面矩改写也核准：先对振幅作用 1+Euler/γ，将每个单项式乘 (γ+k)/γ，恰把闭球归一化矩的 (γ+1)_k 分母变成截面矩的 (γ)_k 分母，再作平方代换。γ=R/2>0，无除零情形。最终次数范围、E₀ 与真正 E_* 的区分及排版修正均已读回。本次有效性审查通过。
