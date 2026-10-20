# 全二次幂阶数的求积权不对称性

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_dyadic_weights.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


本节给出一个适用于全部 $n=2^s\ge4$ 的精确二进结论，用于相对共轭修正单位的字符分析。它只涉及有理求积权，不使用原 Lobachevsky 关系。

## 1. 权的定义

在节点 $j/n$，$0\le j<n$，定义偶多项式插值求积权

$$
v_j=\frac1n\int_0^n
\frac{\prod_{0\le h<n,\ h\ne j}(x^2-h^2)}
{\prod_{0\le h<n,\ h\ne j}(j^2-h^2)}\,dx.
\tag{1}
$$


它对次数至多 $2n-2$ 的偶多项式精确。仓库的权 $w_r$ 由反向排列 $v_{n-r}$、统一清分母和除去最大公因子得到，因而 $w_r=c_n v_{n-r}$，其中 $c_n$ 是同一个非零有理数。

以下用 $\nu_2$ 表示有理数的二进赋值，$\mathbb Z_2$ 表示二进整数环。模 $4$ 的有理同余只对二进整数使用。

## 2. 最低次项支配二进赋值

对 $j\ge1$，分母直接分解为

$$
D_j=\prod_{0\le h<n,\ h\ne j}(j^2-h^2)
=\frac{(-1)^{n-1-j}}2(n-1-j)!(n-1+j)!.
\tag{2}
$$


当 $n$ 为偶数、$j$ 为奇数时，式 (2) 为正，式 (1) 的分子最低非零项为

$$
\left(\frac{(n-1)!}{j}\right)^2x^2.
$$


令 $e_\ell$ 为指标集合 $\{1,\ldots,n-1\}\setminus\{j\}$ 上各个 $h^{-2}$ 的第 $\ell$ 个初等对称式。逐项积分得到准确表达式

$$
\begin{aligned}
v_j&=
\frac{2(n-1)!^2 n^2}
{3j^2(n-1-j)!(n-1+j)!}\,U_j,\\
U_j&=\sum_{\ell=0}^{n-2}
\frac{3(-1)^\ell n^{2\ell}}{2\ell+3}e_\ell.
\end{aligned}
\tag{3}
$$


由于 $n=2^s$ 且 $1\le h<n$，有 $\nu_2(h)\le s-1$，故

$$
\frac{n^2}{h^2}\in4\mathbb Z_2.
$$


式 (3) 中 $\ell\ge1$ 的每个单项都属于 $4^\ell\mathbb Z_2$，而积分分母 $2\ell+3$ 为奇数。因此

$$
\boxed{U_j\in1+4\mathbb Z_2\qquad(j\equiv1\pmod2).}
\tag{4}
$$


这里式 (4) 的括号仅表示 $j$ 为奇数。特别地，所有奇指标的 $v_j$ 均非零。

## 3. 两个权严格不同

从式 (3) 可得

$$
\frac{v_1}{v_{n-1}}
=\frac{(n-1)^3}{n}
\binom{2n-2}{n-1}\frac{U_1}{U_{n-1}}.
\tag{5}
$$


另一方面，

$$
\frac12\binom{2n}{n}
=\prod_{j=1}^{n-1}\left(1+\frac nj\right)
\equiv3\pmod4.
\tag{6}
$$


确实，$j=n/2$ 时该因子为 $3$；其余 $j$ 满足 $\nu_2(j)\le s-2$，相应因子属于 $1+4\mathbb Z_2$。同时

$$
\frac1n\binom{2n-2}{n-1}
=\frac{\binom{2n}{n}}{2(2n-1)}
\equiv1\pmod4.
\tag{7}
$$


由于 $n\ge4$，有 $(n-1)^3\equiv3\pmod4$。结合式 (4)–(7)，得到

$$
\boxed{
\frac{v_1}{v_{n-1}}\equiv3\pmod4,
\qquad v_1\ne v_{n-1},
\qquad w_1\ne w_{n-1}.
}
\tag{8}
$$


还可以精确计算差的赋值。记 $s_2(m)$ 为非负整数 $m$ 的二进位数和。对奇数 $j$，

$$
\begin{aligned}
s_2(n-1-j)&=s-s_2(j),\\
s_2(n-1+j)&=1+s_2(j-1)=s_2(j).
\end{aligned}
$$


由 $\nu_2(m!)=m-s_2(m)$ 及式 (3)–(4)，得到

$$
\boxed{
\nu_2(v_j)=s+1\quad(j\equiv1\pmod2),
\qquad
\nu_2(v_1-v_{n-1})=s+2.
}
\tag{9}
$$


## 4. 本原偶字符的推论

在 $(\mathbb Z/(2n)\mathbb Z)^\times$ 上定义偶函数 $f$，令 $f(\pm r)=w_r$，其中 $r$ 是满足 $1\le r<n$ 的奇数代表。每个 $\{r,-r\}$ 恰有一个这样的代表。

该函数通过模 $n$ 的商因子化，当且仅当

$$
w_r=w_{n-r}\qquad(1\le r<n, r\equiv1\pmod2).
$$


因为 $2n$ 是二次幂，每个非本原字符的导子都整除 $n$。有限阿贝尔群上的字符正交性于是给出等价条件：所有模 $2n$ 本原偶字符的 Fourier 系数都为零，当且仅当 $f$ 通过模 $n$ 因子化。式 (8) 排除了后一种情形。因此至少存在一个模 $2n$ 的本原偶 Dirichlet 字符 $\psi$，使

$$
\boxed{
\sum_{\substack{1\le r<n\\r\equiv1\pmod2}}
w_r\psi(r)\ne0.
}
\tag{10}
$$


式 (10) 是全二次幂阶数的结论。它为修正单位的非零字符投影提供一个因子，但还需要在实际圆分单位展开中控制其他指标与非互素剩余类，才能完成相应的单位分类。
