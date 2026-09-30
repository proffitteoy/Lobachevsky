# Odd 第二层的一个全素数边缘 unit 子族

同一 Catalan residual：[奇素数Gram模型](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)、[精确退化因子](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md)、[无限边缘unit子族](RESIDUAL_ODD_EDGE_UNIT_ZH.md)。一般Q(1)、高层Smith及二次规模奇部收益仍未证明。

状态：全文已通过独立逐式审定；审稿见 [RESIDUAL_ODD_EDGE_UNIT_REVIEW_ZH.md](RESIDUAL_ODD_EDGE_UNIT_REVIEW_ZH.md)。该结论不覆盖 S 与 B 同阶的窗口，不能据此改变现有 B² 总账本。

## 1. 精确结论

令 p≥41 为素数，B=(p+1)/2，S=1。反设 G=a/q 为固定有理数，且 p∤q。仍使用原来的同一个 Catalan residual

\[
R_{0,1}=\sum_{i=0}^{2B}(-1)^i\binom{2B}{i}
\left(\prod_{r=1}^B(2(i+r)+1)^2\right)
\frac{T_{i+1}}{2(i+1)+1}.
\]

则

\[
\boxed{v_p(qR_{0,1})=-1.}
\tag{1.1}
\]

这是全部该参数族的定理，不是有限 p 扫描。它只关闭 d=1、S=1 这一边缘族的第二层额外消去；一般 clean 窗的 Hankel determinant 仍未定。

## 2. 归约到有限卷积

沿用 `RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md` 的精确归约，令

\[
h=(p-1)/2,\quad d=1,\quad n=h-1,\quad
\gamma=h-1,\quad\alpha=h-3.
\]

p≥41 保证 B≥20、S≤B/20，且 clean 窗条件等价于 p>5。

由该稿 (6.2)，(1.1) 等价于

\[
D=\sum_{t=0}^{h-1}\binom{h-1}{t}(t+2)_{h-3}(h-t)\ne0\pmod p.
\tag{2.1}
\]

本族中 `RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md` (2.3) 的三个顶为

\[
N_1=h+2,\qquad N_2=h,\qquad N_3=p-2.
\]

所有外提常数均为 p 单位。使用全范围恒等式

\[
\binom{p-2}{m}\equiv(-1)^m(m+1)\pmod p,
\qquad0\le m\le p-2,
\]

可知 D 非零等价于

\[
E=\sum_{t=0}^{h-1}(-1)^t
\binom{h+2}{t}\binom h{t+1}(t+h+1)\ne0\pmod p.
\tag{2.2}
\]

更精确地，若 A=h−2，

\[
D=\frac{(-1)^A(h-1)!}{(h+2)!h!(p-2)!}\,E
\quad\text{in }\mathbb F_p.
\tag{2.3}
\]

因子中的每个阶乘参数都小于 p。

## 3. 不含长和的计算

以 [x^j] 表示取系数。二项卷积和一次微分给

\[
C=[x^{h-1}] (1-x)^{h+2}(1+x)^h
=[x^{h-1}] (1-x)^2(1-x^2)^h,
\]

\[
C_2=[x^{h-2}] (1-x)^{h+1}(1+x)^h
=[x^{h-2}] (1-x)(1-x^2)^h,
\]

以及

\[
E=(h+1)C-(h+2)C_2.
\tag{3.1}
\]

### h 偶，即 p≡1 (mod 4)

写 h=2k。则

\[
C=-2(-1)^{k-1}\binom h{k-1},\qquad
C_2=(-1)^{k-1}\binom h{k-1}.
\]

于是

\[
E=-(3h+4)(-1)^{k-1}\binom h{k-1}
\equiv-\frac52(-1)^{k-1}\binom h{k-1}\pmod p.
\tag{3.2}
\]

p≥41，且 0≤k−1≤h<p，所以右侧为单位。

### h 奇，即 p≡3 (mod 4)

写 h=2k+1。则

\[
C=(-1)^k\left(\binom hk-\binom h{k-1}\right),\qquad
C_2=(-1)^k\binom h{k-1}.
\]

由 \(\binom h{k-1}/\binom hk=k/(k+2)\) 得

\[
E=(-1)^k\binom hk\left((h+1)-(2h+3)\frac{k}{k+2}\right).
\]

在 F_p 中 h=−1/2、k=−3/4，因此

\[
E=\frac{17}{10}(-1)^k\binom hk\quad\text{in }\mathbb F_p.
\tag{3.3}
\]

p≥41 保证单位性；事实上唯一表面上可能的分子素数 17 也不满足本分支 p≡3 (mod 4)。两种情形都给 D≠0，由原 clean 窗归约即得 (1.1)。

## 4. 使用范围

本证明直接利用 d=1 时第三个 binomial 顶为 p−2，以及另外两顶只差 2，故卷积只剩两项。一般 d 时第三个 binomial 化为 degree d 的多项式，余下两顶相差 3d−1；此时短卷积长度随 d 增长。本稿没有从固定 d 或 S=1 推出 d、S 同步增长的 unit。

目前较宽窗口的边界项、一般 clean 窗的 Q(1)、以及 rank-deficient 时的更高 p-adic 层均保留为未解。没有使用 G 的 residue generic 假设，也没有用实正性替代模 p 非零。
