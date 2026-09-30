# 本原简单极点族：所有假定关系方向的最终非零

相关：[截断 log 整数格](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)/[审定](PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md)、[angular primitive 首层](PRIMITIVE_ANGULAR_TOP_ZH.md)/[审定](PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md)、[t=0 条件性最终非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)/[审定](PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md)。

2026-09-30。已通过独立全参数审读，见 [PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md](PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md)。此稿补足 primitive 权重的一个关键条件，但不证明净整数范数趋零。它只使用已审的全参数系数整性、完整双 p 首层和有限导子 kernel，不使用权重非负性。

## 1. 固定对象

固定 $M\ge3$，$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，$I_M=\{0<a<M/2:(a,M)=1\}$。本原 Hermite 权重次数写作 $2m_n$，满足
\[
m_n=(R+1)n+O_M(1),\quad R=\deg f_M.
\]
其简单极点共同 period 系数为1，完整代数项与误差满足
\[
\xi_q-a_n(q)=E_n(q),\quad
\xi_q=\sum_{a\in I_M}q_a\frac{\operatorname{Cl}_2(2\pi a/M)}{\sin(2\pi/M)}.
\]
未知关系只是假设指定嵌入的 $\xi_q=0$。

对 $p>2n,p\nmid2M,p^2>2m_n+2$，已审 angular-primitive 首层给
\[
p^2a_n(q)\equiv\nu_p\sigma_p(B_h(q))\pmod p,
\quad h=\lfloor m_n/p\rfloor,
\]
\[
B_h(q)=\sum_aq_a\nu_aS_h(X_a),\quad
S_h=\sum_{j<h}\mu_j.
\tag{1.1}
\]
这里简单极点系数为1，不存在额外二项式在该素数处变零的问题。

## 2. degree 与本原可见阈值

当 $4\mid M$，$-\zeta_M^a$ 仍为本原 $M$ 次根；当 $4\nmid M$，取负的根轨道与原轨道互不相交。因此
\[
R=\begin{cases}\varphi(M)/2,&4\mid M,\\
\varphi(M),&4\nmid M.\end{cases}
\tag{2.1}
\]
由实际次数和偶性可知在 $p>2n$ 时 $h\le H:=\lfloor R/2\rfloor$，详见 `PRIMITIVE_ANGULAR_TOP_ZH.md` §5。

固定某个 $1\le h\le H$。因为 $2h<R+1$，可以选固定常数
\[
\max\left(2,\frac{R+1}{h+1}\right)<c_1<c_2<\frac{R+1}{h}.
\tag{2.2}
\]
当 $n$ 足够大时，任意 $p\in(c_1n,c_2n)$ 都有 $p>2n$ 且 $\lfloor m_n/p\rfloor=h$。素数定理保证每个充分大的 $n$ 都有这样的素数；它们趋于无穷，自动避开任意固定有限坏素数集。

故若固定 $B_h(q)\ne0$，在每个充分大的 $n$ 都可用 (1.1) 找到一个素理想赋值恰为 $-2$ 的地方，进而
\[
a_n(q)\ne0.
\tag{2.3}
\]
本结论是全阶而不是某条未知子列。

## 3. 不可见 kernel 的完整分类

已审导子 kernel 给
\[
\ker(B_1,\ldots,B_H)\otimes\mathbb C
=\operatorname{span}\{\text{odd characters }\chi\bmod M:d_\chi>H\},
\]
其中 $\chi$ 由导子 $f$ 的本原字符 $\chi^*$ 诱导，
\[
R_f=\prod_{p\mid M,\ p\nmid f}p,\qquad d_\chi=M/(fR_f).
\]
逐素数计算给
\[
\boxed{\frac{\varphi(M)}{d_\chi}
=\varphi(f)\prod_{p\mid M,\ p\nmid f}(p-1).}
\tag{3.1}
\]
odd 本原字符的导子至少为3，其 $\varphi(f)$ 是偶整数且至少2。

### 3.1 $4\nmid M$

此时 $H=\varphi(M)/2$。由 (3.1) 的右边至少2，所有 $d_\chi\le H$；因此共同 kernel 为0，每个非零 $q$ 都可见。

### 3.2 $4\mid M$，$M>4$

此时 $\varphi(M)$ 被4整除，$H=\varphi(M)/4$。不可见要求 (3.1) 的偶整数小于4，故只能等于2。

于是 $\varphi(f)=2$，且每个 $f$ 外素因子必须满足 $p-1=1$，即只能是2。真正存在本原 odd 字符的候选仅 $f=3,4$；模6的非平凡字符导子为3，不构成导子6的新本原字符。因此仅有：

- $M=2^a$：唯一不可见方向是 $\chi_{-4}$
- $M=2^a3^b$，$a\ge2,b\ge1$：唯一不可见方向是 $\chi_{-3}$

两种情形不相交；每种情形的 kernel 至多一条有理 quadratic 字符方向。$M=4$ 的 $H=0$ 情形同样只有 $\chi_{-4}$，但单 period 的非零本来即可处理。

## 4. 例外方向不是未知 period 关系

下面直接计算 imprimitive 字符的原 Clausen 组合，不援用任何未证 irrationality。

对 odd 字符 $\chi\bmod M$，令
\[
\mathcal S_M(\chi)=\sum_{a\in I_M}\chi(a)\operatorname{Cl}_2(2\pi a/M).
\]
odd 性及 Fourier 绝对收敛给
\[
\mathcal S_M(\chi)=\frac1{2i}\sum_{k\ge1}\frac{G_M(\chi,k)}{k^2},
\quad G_M(\chi,k)=\sum_{a\bmod M}\chi(a)\zeta_M^{ak}.
\]
对 $f$ 外素因子作 Möbius 排除，并按导子 $f$ 的周期分块，精确得到
\[
G_M(\chi,k)=\tau(\chi^*)
\sum_{d\mid R_f,\ M/(df)\mid k}
\mu(d)\chi^*(d)\frac M{df}
\overline{\chi^*}\left(\frac{kdf}{M}\right).
\]
逐项写 $k=(M/(df))v$ 并绝对求和：
\[
\boxed{\mathcal S_M(\chi)=\frac{\tau(\chi^*)}{2i}
\frac fM\prod_{p\mid R_f}(1-p\chi^*(p))
L(2,\overline{\chi^*}).}
\tag{4.1}
\]
有限 Euler 因子均非零；$L(2,\chi^*)$ 的绝对收敛 Euler 乘积亦非零。

对两个实际例外，Gauss 和可直接有限计算为 $\tau(\chi_{-4})=2i$、$\tau(\chi_{-3})=i\sqrt3$，故
\[
\boxed{\mathcal S_{2^a}(\chi_{-4})=\frac4M G>0,}
\tag{4.2}
\]
\[
\boxed{\mathcal S_{2^a3^b}(\chi_{-3})
=\frac{9\sqrt3}{2M}L(2,\chi_{-3})>0.}
\tag{4.3}
\]
后一式用了 $R_f=2$ 与 $\chi_{-3}(2)=-1$。实 quadratic 字符的 $s=2$ Euler 乘积各因子均正，故这里无需 Catalan 或其它 L 值的无理性。

由于 kernel 是一条由有理字符组成的直线，任意非零有理 $q$ 落在其中时都是该字符的非零有理倍数。由 (4.2)/(4.3)，它不可能满足原数值关系 $\xi_q=0$。

## 5. 全 M 的最终结论与准确剩余缺口

固定任意 $M\ge3$、非零整数向量 $q$。若指定实嵌入中 $\xi_q=0$，则 $q$ 不在不可见 kernel 中，故至少一个 $1\le h\le H$ 有 $B_h(q)\ne0$。由 §2 的比例素数窗口和真实首层，
\[
\boxed{a_n(q)\ne0\quad\text{对每个充分大的 }n.}
\tag{5.1}
\]
当 $M=4$ 时，假定关系本身已被单个正 period 排除，结论按同样的条件性量词成立。

这补足了 primitive 简单极点族在**所有可能关系方向**的非零性；不要求权重本身正，也不要求未经证明的实最大率排序。一般非关系方向中那两条例外的辅助数行为不由本论证断言。

剩余关键是：证明同一完整辅助数在指定嵌入足够小，并把真实有限分母理想及其它嵌入中未消的 period 主项合在一起赢得整数范数预算。本稿没有完成该净量估计。
