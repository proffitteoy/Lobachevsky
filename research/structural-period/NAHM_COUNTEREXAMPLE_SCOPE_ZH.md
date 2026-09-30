# “有理二重对数主作用量 ⇒ 模性”的明确反例及边界

日期：2026-09-30。此说明仅核查一个可能跨实现桥梁的输入，**不把一般反例套成圆分反对称乘积的反例**。

Vlasenko–Zwegers 的 *Nahm's Conjecture: Asymptotic Computations and Counterexamples*，预印本 Theorem 3.4（正式刊本 Theorem 3.2，印刷页629），讨论

\[
A_a=\begin{pmatrix}a&1/2-a\\1/2-a&a\end{pmatrix}.
\]

该定理给出：存在有理 B,C 使相应 Nahm 和为模函数，当且仅当 a∈{1,3/4,1/2}。

取 a=2。A₂ 的特征值是 1/2、7/2，所以它满足正定性。其唯一正实 Nahm 解两坐标均为 x=φ^{-2}，φ=(1+√5)/2，因为每行和为 1/2，方程成为 1−x=√x。Rogers 二重对数的经典黄金比恒等式给

\[
L(x)=\pi^2/15,\qquad L(x)+L(x)=2\pi^2/15\in\pi^2\mathbb Q.
\]

这里 2π²/15 是 Rogers 值之和，不是指数中的 α。按 Vlasenko–Zwegers Theorem 2.3 的归一化，真正 Nahm 主指数作用量为

\[
\alpha=2\cdot\frac{\pi^2}{6}-\frac{2\pi^2}{15}=\frac{\pi^2}{5}.
\]

两者均属于 π²Q，但不能混称。

然而 a=2 不在定理列出的集合中，**不存在任何有理 B,C** 使该 Nahm 和模化。因此有理主二重对数作用量并不充分，甚至优化线性项与常数归一化也不能补足这个一般例子。

同文 Corollary 3.2 把有理主作用量与全部高阶渐近相容方程分别列为必要条件，不能把前者替换后者。

### 对本题能推出与不能推出的内容

- 能排除宽泛推论：仅因 ξ_q=0 给 Li₂ 组合属于 π²Q，就宣布某个相关 q-级数自动模化
- 不能排除一个为反对称根单位组合特别构造的模性定理；上述反例的正实黄金比分支不是我们的圆分乘积
- 若要用 Calegari–Garoufalidis–Zagier 的“模性 ⇒ Bloch 类为挠”机制，必须独立提供该具体圆分对象的模性或足够替代条件，不能只核对 leading action

### 来源核对

M. Vlasenko, S. Zwegers, arXiv:1104.4008（首次提交 2011-04-20）；正式发表于 Communications in Number Theory and Physics 5 (2011), 617–642。本轮实际读取 §3 Corollary 3.2、Theorem 3.3–3.4；所下载作者 PDF 标注修订日期 2018-09-13。定理 3.4 在 PDF 第9页（印刷编号9，零起始页8）。没有把 §4 的另一个“存在模性但某个其他代数解的 Bloch 类非挠”反例方向反过来使用。
https://arxiv.org/pdf/1104.4008
https://archive.intlpress.com/site/pub/files/_fulltext/journals/cntp/2011/0005/0003/CNTP-2011-0005-0003-a002.pdf

黄金比恒等式也可由 Li₂(x)=π²/15−log²φ、(1/2)logx log(1−x)=log²φ 直接验证 Rogers 修正项。
