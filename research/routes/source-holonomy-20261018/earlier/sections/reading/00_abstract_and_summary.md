# 线路⑥研究推进：关系敏感积分源、整数延拓与 CDT 全处预算

> 阅读维护：2026-10-20。来源：[逐字节原件](../00_abstract_and_summary.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026 年 10 月 18 日。

仓库基线：[proffitteoy/Lobachevsky，提交 c1415b65b05e3f5e670587fd0ad5226419b377ad](https://github.com/proffitteoy/Lobachevsky/tree/c1415b65b05e3f5e670587fd0ad5226419b377ad)。

**结论状态：本稿没有完成 Milnor 猜想 B 的无条件证明。** 本轮沿线路⑥完成了若干一般分母的严格推导，其中包括一个真实感知原关系的新积分源、实际整数返回词、共同全纯叶的存在性和覆盖全部有限处的明确分母证书。但尚未证明足够的全局解析收益；最简四维函数包在本稿使用的两套分母证书下，甚至被一个无条件同秩函数包严格排除。下面将这些事实与仍待证明的全局命题分别写清。

本稿中的“本轮推导”表示本次研究中给出了证明，不表示已经经过外部同行评审或完成文献优先权调查。原高三矩 Source 的推论以固定提交中的实际重构恒等式为输入；新的二重对数积分源则给出独立的完整推导。没有改动原仓库的主证明，也没有将下述条件定理登记为猜想已证。

## 0.1 原目标与严格量词

对于任意 $N\ge3$，令

$$
I_N=\{1\le a<N/2:\gcd(a,N)=1\},
\qquad
\mathcal V_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N).
$$


必须证明

$$
\forall N\ge3,\quad
\forall q\in\mathbb Q^{I_N},\quad
\mathcal V_N(q)=0\Longrightarrow q=0.
$$


这与原问题的维数等式等价。全部有限方向的数值试验、单个模数、某一条实际配对非零，都不能替代这里的两个全称量词。

## 0.2 本轮已经完成什么

| 对象 | 已证明的结果 | 适用范围 |
|---|---|---|
| 直接周期积分 $G_q$ | 原关系恰消去 $1$ 处真实对数分支 | 任意 $N\ge3$、任意原有理方向 |
| $G_q$ 的全局拉回 | 用所有 $0$、$1$ 原像处的实际整数返回条件给出充要判据 | 任意避开活跃圆分点的全纯圆盘映射 |
| 实际延拓 | 中心交换子给第二个普通原点叶；关系下存在连接两个原点叶和原支 $1$ 叶的共同全纯圆盘 | 定性存在，不含容量下界 |
| 原四维函数包 | 严格秩 $4$，全部有限处证书，费用 $17/8$ 与 $191/96$ | 两套写明的共同分母类型 |
| 四维证书限制 | 任意合法映射上有无条件同秩、同费用积分基线 | 排除上述证书的负预算，不排除新的实际约消 |
| 扩大后的直接周期包 | 严格秩 $r=t+4$，明确一般费用 $\tau(r)$ | $t$ 为非零带符号系数的个数 |
| 原高三矩 Source | 保留参数 jet 的源对 Hermite 隔离 | 固定提交的实际规范源逆像 |
| 原 Source 检测 | 固定非零实际探针下的有效有限导子下降 | 探针非零与截止仍未认证 |
| 原完整反射返回 | 有理微分输出若在任意有限局部分歧覆盖上单值，则恒为零 | 仅限指定的完整反射返回 |
| 原 raw 单源 | 坏素数的精确逐阶赋值、前缀主率及固定微分保持主率 | 已约分参数、非多项式单源输出 |

其中新积分源的整数词及共同叶结论，不能用于宣布仓库旧高维 Source 的 B 配对或 92 维运输已经完成。两套函数系统的定义、规范及费用在正文中分别保留。

## 0.3 新的关系敏感源与现在的明确终点

令 $c_a=q_a,\ c_{-a}=-q_a,\ \alpha_b=\zeta_N^b$，并置

$$
\begin{aligned}
F_q(z)&=\sum_b c_b\operatorname{Li}_2(\alpha_bz),&
C_q(z)&=\theta F_q(z),\\
G_q(z)&=\int_0^z\frac{F_q(t)}{1-t}\,dt,&
J_b(z)&=\int_0^z\frac{F_q(t)}{1-\alpha_bt}\,dt.
\end{aligned}
$$


有 $F_q(1)=4i\mathcal V_N(q)$。在原支 $1$ 的邻域，

$$
G_q(z)=-4i\mathcal V_N(q)\log(1-z)+B_q(z),
\qquad B_q\in\mathcal O_1.
$$


因此这是一条真正从原关系到额外全纯性的桥梁。原四维包 $\{1,C_q,F_q,G_q\}$ 的共同分母证书虽然完整，却在每个合法映射上都被 $\{1,C_q,F_q,J_b\}$ 这个无条件同秩包支配，不能依靠这两张费用表产生矛盾。

继续加入全部活跃 $J_b$ 后，得到严格独立的函数族

$$
\mathcal F_q=\{1,C_q,F_q\}\cup\{J_b:c_b\ne0\}\cup\{G_q\},
\qquad r=t+4.
$$


清除固定有理 $q$ 的分母后，所有有限处可由正文的整数证书共同控制。对这一扩大族，本稿计算出

$$
\begin{aligned}
\tau_{\mathrm{LCM}}(r)&=3-\frac{14}{r^2},\\
\tau_{\mathrm{fine}}(r)&=
2-\frac{13}{r^2}
+\frac{2r-1}{r^2}\sum_{j=1}^{r-1}\frac1j.
\end{aligned}
$$


设 $K=\mathbb Q(\zeta_N)$，对每个嵌入 $\sigma:K\hookrightarrow\mathbb C$ 选择同一函数族的实际合法映射 $\phi_\sigma$，并定义

$$
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\qquad
E_K=\frac1{[K:\mathbb Q]}\sum_\sigma
\iint_{\mathbb T^2}\log|\phi_\sigma(u)-\phi_\sigma(v)|\,d\mu(u)d\mu(v).
$$


这里每个复嵌入均计一次，$\mu$ 为概率 Haar 测度。直接使用已发表的数域细型形式时，安全的最终目标是

$$
\boxed{
S_K>\max\{2,\tau_{\mathrm{fine}}(r)\},
\qquad
r\bigl(S_K-\tau_{\mathrm{fine}}(r)\bigr)>E_K.
}
$$


若能为每个非零假设关系方向构造满足这些条件的同一映射元组，CDT 即给矛盾。这一存在性与定量不等式在本稿中仍未证明。一个足够小的共同树形邻域保证合法性，却不给所需的导数和能量。

采用较粗的纯 LCM 费用时，同一映射上已有秩 $r-1$ 的无条件函数包。比较两者，获胜还必须满足

$$
S_K>3+\frac{14}{r(r-1)}.
$$


所以“增加一个独立函数”本身不构成收尾。

## 0.4 阅读顺序与符号

正文 A 给出直接周期源的局部、全局和整数路径证明；其中 A.8 是新的关系敏感积分桥梁。正文 B 完整计算它的 CDT 费用及基线。正文 C、D、E 处理仓库原 Source 的谱检测、有限覆盖修复障碍与 raw 源费用。最后给出核验范围和仍未闭合的命题。

不同构造中的源系数必须区分：

- 直接周期源使用有符号的 $c_b=\pm q_a$。
- 原高三矩 Source 使用代数正弦权 $c_q(r)$。
- 正文 A 中 $H_q=F_q/(1-z)$ 是直接商；正文 B 中无下标的 $H$ 是三重对数基线。二者在各节重新定义，不能相互替代。
- 原 Source 的分母常记 $M$，新直接源常记 $N$；它们都量化到任意整数分母。

## 0.5 主要核对来源

- [项目问题与规范化](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/problem.md)。
- [当前证明地图](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/ACTIVE_PROOF_MAP_ZH.md)。
- [数学推进接口](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/research-main-direction-action.md)。
- Calegari–Dimitrov–Tang，[算术 holonomy 原论文](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf)，Theorem 2.5.1、Definition 6.0.1、Theorem 6.0.2、Proposition 2.9.3、Remark 8.2.42；并核对 [2026 年后续稿](https://arxiv.org/pdf/2510.04156) 的全处版本。
- NIST DLMF，[二重对数](https://dlmf.nist.gov/25.12)、[Gauss 和](https://dlmf.nist.gov/27.10)、[Dirichlet L 函数](https://dlmf.nist.gov/25.15)。

CDT 给出独立秩、共同解析映射及分母费用之间的不等式；本稿中函数的秩、显式费用、路径留数条件和证书之间的支配均在正文另行推导。文献中的定理不承担这些实际对象的验证。


