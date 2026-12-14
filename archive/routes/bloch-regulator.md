# 路径扩张与有理 Bloch 类

2026-12-14 · [主稿](../../proof/MAIN.md#nonsplit)原 §4.2，归档待审。保留式 (10a) 供核对反对称化的系数。主稿仅用扩张本身的调节子 (10)。 以下简写 $R=R_N$。

<a id="bloch"></a>

在 $B(F)_{\mathbb Q}$ 中取 $\beta_q=\sum_a q_a[\zeta^a]$。每个 $z\in\mu_N\setminus\{1\}$ 在 $F^\times\otimes\mathbb Q$ 中为零，故 $z\wedge(1-z)=0$ 在有理化后成立。取 Bloch–Wigner 归一化 $r_B([z])_b=D(\sigma_b z)$。由 [NY，§2]，$r_B$ 在有理 Bloch 群上单射，该群与 $K_3(F)\otimes\mathbb Q$ 都有维数 $r_2(F)=|I_N|$。由 [DG，§1.6、(2.1.3)]，$\mathcal E_F$ 也有这个维数。

先取单个字 $g_z=-x_{z^{-1}}$。由 (5)，$\langle1,g_z\rangle$ 同样给出一个扩张 $E(z)$，商标记由 $g_z$ 指定。§2.2 的积分是 $\operatorname{Li}_2(\sigma_b z)$，故按 §4.1 计算，

$$
r_b(E(z))=
\frac{\operatorname{Li}_2(\sigma_b z)-\operatorname{Li}_2(\sigma_{-b}z)}{2i}
=D(\sigma_b z).
$$

这里 $|z|=1$。于是 $[\zeta^a]$ 和 $[E(\zeta^a)]$ 在各自调节子下都有列矩阵 $R$。由 $R$ 可逆和上述维数，两组分别是有理基，$r_\infty$ 也单射，且两个调节子的**有理像**相同。这就确定了唯一满足 $r_\infty\Theta_N=r_B$ 的有理同构

$$
\Theta_N=r_\infty^{-1}r_B:B(F)_{\mathbb Q}\xrightarrow{\sim}\mathcal E_F,
\qquad \Theta_N([z])=[E(z)]\quad(z\in\mu_N\setminus\{1\}).
$$

由 $r_B$ 单射和 $D(z^{-1})=-D(z)$ 可知 $[z^{-1}]=-[z]$。又 $f_a=g_{\zeta^a}-g_{\zeta^{-a}}$，故由 (10) 和 $r_\infty$ 单射，

$$
\boxed{\ [W_q]=\Theta_N\!\left(\sum_a q_a([\zeta^a]-[\zeta^{-a}])\right)
                 =2\Theta_N(\beta_q).\ }
\tag{10a}
$$

系数 $2$ 来自反对称化。这个等式使用上面定义的 $\Theta_N$，没有核定其他文献中 Suslin 同构或 Chern 类映射的归一化常数。§5 对 $[W_q(2)]$ 本身作实现，不需要这种额外等同。

## 来源

* **[DG]** Deligne–Goncharov，[Groupes fondamentaux motiviques de Tate mixte](https://arxiv.org/pdf/math/0302267v2)，arXiv v2，正式发表于 2005 年。核对[§§2.9–2.13 的有理分次和共轭](https://arxiv.org/pdf/math/0302267v2#page=19)、§§3–4 的路径模型和[局部单值态射](https://arxiv.org/pdf/math/0302267v2#page=44)，以及 [§5 的作用公式](https://arxiv.org/pdf/math/0302267v2#page=58)、[积分次序](https://arxiv.org/pdf/math/0302267v2#page=62)和[命题 6.6](https://arxiv.org/pdf/math/0302267v2#page=72)。主稿符号由积分直接确定。
* **[NY]** Neumann–Yang，[Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds，§2，第 5 页](https://arxiv.org/pdf/math/9712225v1#page=5)，1995 年发表，1997-12-04 上传 arXiv v1。采用该文转述的 Bloch 群、$K_3$ 的有理维数和全调节子定理，另核对[第 9 页](https://arxiv.org/pdf/math/9712225v1#page=9)的圆分基陈述。(8a)、(10) 和 (10a) 是本稿计算。
