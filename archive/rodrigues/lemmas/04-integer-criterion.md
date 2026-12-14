# 引理 4：非零整数范数判据

这是 [MAIN](../MAIN.md) 采用的整数判据。来源：[Rodrigues 报告式 (21)](../../../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)。

## 非零整理想的范数下界

令 $K$ 为次数 $r$ 的全实数域。对 $0\ne b\in K$，设

$$
\mathfrak d(b)=\{x\in\mathcal O_K:xb\in\mathcal O_K\}.
$$

它是非零整理想，且 $b\mathfrak d(b)$ 也是非零整理想。理想范数的乘法性给出

$$
N\mathfrak d(b)\,|N_{K/\mathbb Q}(b)|
=N\bigl(b\mathfrak d(b)\bigr)\in\mathbb Z_{\ge1}.
\tag{I1}
$$

因此不必把 $b$ 粗略乘上共同整数分母的 $r$ 次幂；真正的乘数是完整分母理想范数。

## 对固定关系应用

沿用[引理 2](02-algebraic-approximation.md)的 $M,K,q$，反设指定实嵌入中的 $\xi_q=0$，记 $Q=\|q\|_1$。由[引理 3](03-rodrigues-family.md)，充分大的 $m$ 满足 $b_m(q)\ne0$，且

$$
|b_m(q)|\le Q\Delta_{M,m},\qquad
|\sigma b_m(q)|\le Q(M/2+\Delta_{M,m})
\quad(\sigma\ne\mathrm{id}).
$$

对全部 $r$ 个实嵌入相乘，再用 (I1)，得

$$
1\le N\mathfrak d(b_m(q))\,|N_{K/\mathbb Q}b_m(q)|
\le N\mathfrak d(b_m(q))Q^r\Delta_{M,m}
\bigl(M/2+\Delta_{M,m}\bigr)^{r-1}=\mathcal N_m(q).
\tag{I2}
$$

若在该关系假设下独立证明某一无限子列上 $\mathcal N_m(q)\to0$，就与 (I2) 矛盾。对每个固定 $M$ 及每个假定关系都完成这一点，再用[有理约化](01-rational-reduction.md)，便得到主猜想。

引理证明的是“该算术估计足以完成反证”。估计本身仍是 [BLOCKER 中的命题 B](../BLOCKER.md)。
