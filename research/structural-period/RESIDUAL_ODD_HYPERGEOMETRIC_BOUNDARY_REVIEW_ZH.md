# 奇素数 Hankel 变形与超几何适用边界：独立审定

同一 Catalan residual：[奇素数Gram模型](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)、[精确退化因子](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md)、[无限边缘unit子族](RESIDUAL_ODD_EDGE_UNIT_ZH.md)。一般Q(1)、高层Smith及二次规模奇部收益仍未证明。

2026-09-30。全文 §§1–5 数学通过。依赖已独立核准的 ODD_PRIME_BLOCK_MODEL clean 窗归约；一般 Q(1) 仍未控制。

## 1. 两种有限和的精确常数

对 A=γ−S，Wilson 给

w₀(t)=(-1)^{h+1} binom(n,t)Ω(t)/n!。

普通截断 3F2 的第 t 项为

(n!)² h!S!/A! · (t+A)!/[t! (n−t)!² (t+h)!(t+S)!] · (-z)^t，

将相应公共因子移到外面，恰得正文 (2.2)。在 t=0 也可用 h!²=(-1)^{h+1} 检查常数：两边都是 Ω(0)=A!h!/(S!n!)。

三重 binomial 展开后，两个 Wilson 反射分别来自 (p−1−A−t)! 与 (t+h)!。两符号相乘为 (-1)^{A+h}，与外部常数相消，恰得 (2.3)。其全局符号确实不含 (-1)^t，不能直接套交错 Dixon 和。

所有 N_i 及用到的 factorial 参数均属于 [0,p−1]，由 clean 窗的 γ≥2S、d≥1 核准。本文 3F2 只是普通 factorial 有限和，不是 Greene 字符定义。

## 2. −1 处恰 S² 阶：完整矩阵证明

n<p，L=n+1−2S，r=n−L=2S−1。由 F=Ω(θ)(1+z)^n，最高项 a_L θ^L 唯一产生最低 y=z+1 次 y^r，其系数 c=a_L(-1)^L(n)_{下降L} 非零。所有阶乘参数小于p，特征 p 中该结论仍成立。

entry θ^{u+v}F 的最低阶为 r−u−v≥1，其系数 c(-1)^{u+v}(r)_{下降u+v}。逐行提出 y^{S-u}，逐列提出 y^{S−1-v}，总指数 S²。行列符号积 (-1)^{2K}=1，剩余 determinant 等于

c^S(-1)^K F_S∏_{u=0}^{S−1}(r)_{下降u}。

该值是单位：先提出每行 (r)_{下降u}，余下矩阵是以 r−u 为节点的首一多项式 Vandermonde。由此得到恰 S² 阶，而不只是逐 entry 的粗下界。

再除 z^K 时 z=-1 贡献 (-1)^K，恰消掉上式的符号，因此正文 Q(-1)=c^S F_S∏(2S−1)_{下降u} 的正号正确。

## 3. 两端、degree 与特化范围

离散 Cauchy–Binet 展开中的最低指数 K 和最高指数 Sn−K 各自只有一个节点集贡献。所有节点权、binomial 和 Vandermonde 因子在当前 p 处为单位，所以这两个系数均非零。于是 deg Q=Sn−2K−S²=S(n+1−2S)=SL，Q(0)及最高次系数为单位。

这只给 Q 非零及 Q(-1)非零。目标点为1，D=2^{S²}Q(1)，正文未由泛参数非零推出特化非零，也未利用实正权错误地排除模 p 消去。SL 可以随 B² 增长，根数论证没有自动效果。

## 4. 一手来源适用条件复核

已读文中链接的四篇原文，核到相应定义和命题：

- Greene 1987 Theorems 4.35、4.37：确为乘法字符及 Jacobi/Gauss 规范下的有限域 Saalschütz/Dixon 类公式。正文没有建立本 factorial 和到该字符对象的桥，因此不调用正确
- Evans–Greene 2009 Theorem 1.4：参数属于所列字符族，并对字符阶与 q 同余分类；不是任意参数 3F2(−1) 的非零结论
- Adolphson–Sperber §2 Theorem 2.3、Proposition 2.11：后者的 Laurent determinant 常数项为1给参数多项式不恒零，不能保证固定特化。正文对此边界表述正确
- Varchenko v2 §§2.5、7：ample 条件为 floor(ΣM_i/p)=变量数−1，完整解基的 determinant 公式依赖该条件及无碰撞点；正文没有把当前 Hankel compression 认作该完整解基，也未宣称套用其乘积公式

这些文献只用于核准适用边界；§§1–3 的证明本身是自足的有限域多项式计算。没有据此获得 Q(1)、更高 Smith 层或新的 B² 奇部收益。

数学审读版本 SHA256：a63f92a8699fa1a783407b93b2a212fe390bb9ef0d5f470b016f7b4307fe1d7c。

最终读回：正文仅更新审定状态/链接；BLOCK 另补同对象 tail-shift 差分步骤并修 (5.4) 乘法间隔，数学结论未变。最终正文 SHA256：e41ad9ea3e11a02f319d26d752fe3e91b9f21851ae070cef0203f75bdbb10ba4。全文审定通过并冻结。
