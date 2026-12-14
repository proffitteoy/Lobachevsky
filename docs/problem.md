# 问题、记号与出处

核查日期：2026-09-22；形式关系证明入口复核：2026-09-30。原始文件为 [猜想命题.md](../猜想命题.md)，本页补充出处和研究边界。

## 1. 定义与归一化

$$
\Lambda(\theta)=-\int_0^\theta\log|2\sin u|\,du.
$$

采用 Milnor 在 Thurston 讲义第 7 章中的归一化。其他文献的 Lobachevsky 函数可能相差变量平移、符号或线性项，引用前必须核对。

两个基本关系为

$$
\Lambda(\theta+\pi)=\Lambda(\theta),\qquad
\Lambda(-\theta)=-\Lambda(\theta),
$$

$$
\Lambda(n\theta)=n\sum_{j\bmod |n|}
\Lambda\left(\theta+\frac{j\pi}{n}\right),
\qquad n\in\mathbb Z\setminus\{0\}.
$$

来源：讲义 Lemma 7.1.3、Lemma 7.1.4，[本地原文](../literature/sources/thurston-ch07.pdf)。

## 2. 猜想 A：全部关系

令 $F=\bigoplus_{t\in\mathbb Q}\mathbb Q e_t$，定义线性映射

$$
\operatorname{ev}:F\longrightarrow\mathbb R,\qquad e_t\longmapsto\Lambda(\pi t).
$$

令 $R\subset F$ 为下列元素的有理线性张成：

$$
e_{t+1}-e_t,\qquad e_{-t}+e_t,\qquad
e_{nt}-n\sum_{j\bmod |n|}e_{t+j/n},
\quad t\in\mathbb Q,\ n\neq0.
$$

基本恒等式给出 $R\subseteq\ker(\operatorname{ev})$。猜想 A 断言

$$
\ker(\operatorname{ev})=R.
$$

这里允许不同分母之间的分布关系；不能把“固定有限分母内生成的关系”未经论证地等同于整个 $R$。

## 3. 猜想 B：固定分母的线性无关性

对 $N\geq3$，令

$$
I_N=\{j\in\mathbb Z:0<j<N/2,\ (j,N)=1\},\qquad
V_N=\operatorname{span}_{\mathbb Q}\{\Lambda(\pi j/N):j\in I_N\}.
$$

猜想 B 为

$$
\dim_{\mathbb Q}V_N=|I_N|=\frac{\varphi(N)}2.
$$

Milnor 在原文明确称 A 与 B 为“completely equivalent”的表述，并指出 $N\mid M$ 时 $V_N\subseteq V_M$。[历史稿 §§1–2](../history/submissions/2026-09-24/GLOBAL_CYCLOTOMIC_RESULTS_ZH.md) 已给出有限及全局奇二阶分布模的完整证明；[独立复核与精确约化算法](../experiments/results/2026-09-30-distribution-audit/REPORT_ZH.md) 补齐 A/B 等价及包含关系的直接推论，并核对了跨分母单射性。这里得到的是形式关系层的结构与等价表述，不是猜想 A 或 B 的证明。

来源：第 7 章 §7.1，印刷页 **159**，下载的分章 PDF **第 5 页**。该页还记录了 Milnor 对小分母、小整数系数的计算搜索；未发现额外关系只是数值证据。

[当前主稿](../proof/MAIN.md)对猜想 B 给出了依赖[二维过滤的比较](../proof/MAIN.md#transfer)与实现兼容性的条件论证。上述 A/B 约化独立于这两项输入。[审读范围](../proof/BLOCKER.md)与 [Lean 已核验的结论](../formalization/README.md)分别记录。

## 4. 额外猜测与不属于本体的断言

Milnor 用“Quite likely”提出另一组候选基

$$
\Lambda(\pi/N),\ldots,\Lambda\bigl(\varphi(N)\pi/(2N)\bigr).
$$

它应作为独立的附加问题，不并入 A/B 的定义。

本猜想也不要求把常数 $1$ 加进待证无关的数族。例如 $N=4$ 时只有 $\Lambda(\pi/4)=G/2$ 一个数，线性无关只要求它非零，不要求证明 Catalan 常数 $G$ 无理。

## 5. 同名问题的区分

Chowla–Milnor 猜想研究

$$
W_k(q)=\operatorname{span}_{\mathbb Q}\{\zeta(k,a/q):1\leq a<q,\ (a,q)=1\},
\qquad \dim_{\mathbb Q}W_k(q)\stackrel{?}=\varphi(q).
$$

本仓库使用 $W_k(q)$ 指该空间，避免与 Lobachevsky 空间 $V_N$ 混淆。二者通过有限 Fourier 变换、特殊 $L$ 值等联系，但变换系数通常是代数数。它们的有理线性无关性不能仅凭“变换可逆”相互替代。详细公式见 [恒等式笔记](../notes/identities.md)。

Milnor 的模 2 范数剩余同构猜想、环面结亏格猜想和非负 Ricci 曲率基本群猜想均不是本仓库的研究对象。
