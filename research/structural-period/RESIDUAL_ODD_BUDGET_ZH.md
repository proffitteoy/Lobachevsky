# 同一固定 minor 的全奇素数预算：严格正下界

相关：[真实半周期接口](ANTIPERIODIC_RESIDUAL_INTERFACE_ZH.md)/[审定](ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md)、[全 odd 预算](RESIDUAL_ODD_BUDGET_ZH.md)/[审定](RESIDUAL_ODD_BUDGET_REVIEW_ZH.md)、[同 p 全层优化](RESIDUAL_ALL_LEVEL_GCD_ZH.md)/[审定](RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md)。

2026-09-30。续篇，不改已冻结的 RESIDUAL_MINOR_SELBERG_ZH.md。状态：已经独立逐式审读通过，见 [RESIDUAL_ODD_BUDGET_REVIEW_ZH.md](RESIDUAL_ODD_BUDGET_REVIEW_ZH.md)。

## 0. 结论

固定真实 Catalan 残余 minor，A₀={0,…,S−1}、S=⌊B/20⌋。采用已证的完整 dyadic primitive scalar

qhat_red = 2^(−v₂(F_D)−C_S) qhat，C_S=S(S−1)+2v₂(F_S)，F_S=∏_{r=0}^{S−1}r!。

从 Sun 的原 odd prime-power 下界中恢复被丢弃的固定 V(J)=F_S 奇部。即使再乐观地暂不把新增的负分母成本截为零，其净预算仍满足

liminf(B→∞) K_opt(B)/B² ≥ L(1/20)，

0.20184182725 < L(1/20) < 0.20184182726。

因此这个全层 termwise 显示证书在恢复 V(J) 后依然严格失败；真正合法地取正部只会增大该显示预算。不恢复 V(J) 时，还多出 log(F_S/2^v₂(F_S))，含 +(1/800)B²logB 的主增长。

此结论只针对这个下界/上界证书。它不否认真正 determinant 的额外公共内容，不证明 Catalan 有理，也不否认其它归一化或其它构造可能有效。

证明不使用 Sun §§6–8 的分段数值常数，不用有限 prime/minor 表外推，不漏掉任何 odd prime power 区间。全部 prime powers 通过阶乘、奇线性乘积及 Chebyshev ψ 一次求和。

## 1. 原文、固定对象与正部

逐页重读 Sun v1 pp. 8–19：[原文](https://arxiv.org/pdf/2609.04176v1)。本篇仅使用其 §§4–5 可直接重建的精确分解/层定义；不用其 Proposition 9.5。

令 D=2B、N=2B+S+3、U=N−1、U₀=2B+S−1。对 A₀ 固定，记
\[
\lambda_Q(I)=C_Q+2\sum_{r\bmod Q}\binom{n_{Q,r}(I)}2+
\sum_{i\in I}\left(2N_{B,Q}(i)-N_{S,Q}(i)-2\mathbf1_{Q\le2i+1}
-\lfloor i/Q\rfloor-\lfloor(U-i)/Q\rfloor\right),
\]
\[
C_Q=\sum_{a=0}^{S-1}\lfloor(2B+a)/Q\rfloor,
\quad m_Q=\min_{I\subset\{0,\ldots,U\},\ |I|=S}\lambda_Q(I).
\tag{1.1}
\]
这些是 Sun 字面全行模型的同一个 $m_Q$，不是另一 minor 的层。

固定 $V(J)=F_S$ 给出每个奇素数全部层的附加内容
\[
v_p(q^Sm_{B,S})\ge v_p(F_S)+\sum_{\nu\ge1}m_{p^\nu}.
\tag{1.2}
\]
这是全参数、全 prime-power 的精确结构改进；不需要任何有限计算。其 2 部已经计入 $C_S$，不能再剥一次。

定义 $A_p=v_p(P_B)-v_p(F_D)$。用 (1.2) 的合法分母上界必须仍取正部。因此该证书的总显示量为
\[
\mathcal K_{\rm clip}=\log|m_{B,S}|-C_S\log2+
\sum_{p\text{ odd}}\left([A_p-D_p]_+-A_p\right)\log p,
\quad D_p=v_p(F_S)+\sum_\nu m_{p^\nu}.
\tag{1.3}
\]
这里整体 scalar 的 $F_D$ 的 2 部已经剥掉。定义更乐观的未截断量
\[
\boxed{\mathcal K_{\rm opt}=\log|m_{B,S}|-C_S\log2
-\sum_{p\text{ odd}}D_p\log p.}
\tag{1.4}
\]
逐素数有
\[
\mathcal K_{\rm clip}-\mathcal K_{\rm opt}
=\sum_{p\text{ odd}}[D_p-A_p]_+\log p\ge0.
\tag{1.5}
\]
所以证明 $\mathcal K_{\rm opt}$ 有正二次下界，已经足够证明这个合法显示证书不能给净量趋负无穷。没有把恢复 $V(J)$ 后可能失效的 $a_Q\ge m_Q+\lfloor S/Q\rfloor$ 当成事实。

## 2. 一个同时覆盖全部 prime powers 的测试集

取
\[
I_{\rm top}=\{2B,2B+1,\ldots,2B+S-1\}.
\tag{2.1}
\]
这个集合属于原全行允许范围；它的 Pascal minor 是单位下三角矩阵，det=1。

令 $\Phi_Q(S)=\sum_{r=0}^{S-1}\lfloor r/Q\rfloor$。连续块的 residue collision 给
\[
\sum_{r\bmod Q}\binom{n_{Q,r}(I_{\rm top})}2=\Phi_Q(S).
\]
而
\[
\sum_{i\in I_{\rm top}}\lfloor i/Q\rfloor=C_Q,
\quad
\sum_{i\in I_{\rm top}}\lfloor(U-i)/Q\rfloor
=\Phi_Q(S+3)-\Phi_Q(3).
\]
因此恢复 $V(J)$ 后，逐 $Q$ 有精确等式
\[
\lambda_Q(I_{\rm top})+\Phi_Q(S)
=2\Phi_Q(S)+\sum_{i\in I_{\rm top}}
\left(2N_{B,Q}(i)-N_{S,Q}(i)-2\mathbf1_{Q\le2i+1}\right)+\delta_Q,
\tag{2.2}
\]
\[
\delta_Q=\Phi_Q(S)-\Phi_Q(S+3)+\Phi_Q(3)\le0.
\]
$\delta_Q\le0$ 因为对 $r=0,1,2$，$\lfloor(S+r)/Q\rfloor\ge\lfloor r/Q\rfloor$。从 $m_Q\le\lambda_Q(I_{\rm top})$ 得到一个对**每个**奇 prime power 都成立的上界。

设
\[
\psi_{\rm odd}(x)=\sum_{p\text{ odd},\ p^\nu\le x}\log p.
\]
对 (2.2) 求全部奇 prime powers 的和，丢掉非正的 $\delta_Q$，得到
\[
\boxed{\sum_{p\text{ odd}}D_p\log p\le
2\log F_S-2v_2(F_S)\log2
+\sum_{i\in I_{\rm top}}\log\Pi_i
-\sum_{i\in I_{\rm top}}\sum_{j=1}^S\log(2(i+j)+1)
-2\sum_{i\in I_{\rm top}}\psi_{\rm odd}(2i+1).}
\tag{2.3}
\]
每个等式使用的对象都很直接：$2\Phi_Q(S)$ 给两份阶乘；$2N_B$ 给 $\Pi_i$；$N_S$ 给奇 Cauchy 分母；指示项给整个 $\psi_{\rm odd}$。不存在尚未加入的“外侧素数区间”。

代回 (1.4)，由于 $C_S=S(S-1)+2v_2(F_S)$，dyadic 阶乘部分精确抵消：
\[
\boxed{\mathcal K_{\rm opt}\ge
\log|m_{B,S}|-S(S-1)\log2-2\log F_S
-\sum_{i\in I_{\rm top}}\log\Pi_i
+\sum_{i\in I_{\rm top}}\sum_{j=1}^S\log(2(i+j)+1)
+2\sum_{i\in I_{\rm top}}\psi_{\rm odd}(2i+1).}
\tag{2.4}
\]
这是全 $B,S$ 的有限不等式。无需假设特定 $Q$ 的最小集合恰是 $I_{\rm top}$，因此也没有把跨层不相容的极小集合强行合并。

## 3. 完整 B²logB 抵消和正二次常数

令 $S/B\to\rho\in(0,1/20]$，$F(\rho)$ 取已独审 RESIDUAL_MINOR_SELBERG_ZH.md (7.2)。素数定理的标准形式为 $\psi(x)=x+o(x)$，见 [DLMF 25.16.3](https://dlmf.nist.gov/25.16.E3)；删去 2 的幂只改 $O(\log x)$。

定义
\[
I_P(\rho)=\int_2^{2+\rho}\int_0^1\log(x+y)\,dy\,dx,
\quad I_C(\rho)=\int_2^{2+\rho}\int_0^\rho\log(x+y)\,dy\,dx.
\]
逐项 Stirling / Riemann 和 / PNT 给出：
\[
\log|m_{B,S}|=2BS\log B+B^2F(S/B)+O(B\log B),
\]
\[
2\log F_S=\rho^2B^2\log B+
(\rho^2\log\rho-\tfrac32\rho^2)B^2+o(B^2),
\]
\[
\sum_{i\in I_{\rm top}}\log\Pi_i
=2\rho B^2\log B+[2\rho\log2+2I_P(\rho)]B^2+o(B^2),
\]
\[
\sum_{i\in I_{\rm top}}\sum_{j=1}^S\log(2(i+j)+1)
=\rho^2B^2\log B+[\rho^2\log2+I_C(\rho)]B^2+o(B^2),
\]
\[
2\sum_{i\in I_{\rm top}}\psi_{\rm odd}(2i+1)
=(8\rho+2\rho^2)B^2+o(B^2).
\tag{3.1}
\]
这些公式用于整数 $S=\lfloor\rho B\rfloor$ 时，将 $\rho$ 写为 $S/B$ 或把取整误差纳入 $O(B\log B)$ 即可。$B^2\log B$ 的系数明确相消：$2\rho-\rho^2-2\rho+\rho^2=0$。

由 (2.4)，
\[
\boxed{\liminf\frac{\mathcal K_{\rm opt}}{B^2}\ge L(\rho)},
\]
\[
\boxed{L(\rho)=F(\rho)-\rho^2\log\rho+\tfrac72\rho^2
-2\rho\log2+8\rho-2I_P(\rho)+I_C(\rho).}
\tag{3.2}
\]
设 $J(x)=x^2\log x/2-3x^2/4$，则
\[
I_P=J(3+\rho)-J(3)-J(2+\rho)+J(2),
\quad I_C=J(2+2\rho)-2J(2+\rho)+J(2).
\tag{3.3}
\]
所以 $L(1/20)$ 只含有理数和有理数的对数。由 [verify_budget_constant.py](residual-minor-constants/verify_budget_constant.py) 的纯有理 atanh 级数余项认证，
\[
\boxed{0.20184182725<L(1/20)<0.20184182726.}
\tag{3.4}
\]
证书见 [budget_constant_certificate.json](residual-minor-constants/budget_constant_certificate.json)。这是一个无限参数估计中的固定常数认证，不是 prime 或 minor 扫描。

由 (1.5)，同一个正下界也适用于真正取正部后的显示证书。未恢复 $V(J)$ 的预算等于 (1.4) 加 $\log F_S-v_2(F_S)\log2$，所以其下界还额外含 $\tfrac12\rho^2B^2\log B$；在 $\rho=1/20$ 时系数为 $1/800$。

本篇没有求出 $\mathcal K_{\rm opt}/B^2$ 的完整极限值；它证明了足够强、严格为正的 liminf。因此不能把 (3.4) 当作全部最小层密度积分的精确答案。

## 4. Pascal/Cauchy 还有哪些确定的公共内容

对于同一个 $A_0$，实际非零 Pascal minor 自动限制 $I\subset\{0,\ldots,U_0\}$，且有精确公式
\[
\det\left[\binom{2B+a}{i}\right]_{0\le a<S,i\in I}
=V(I)\frac{\prod_{a=0}^{S-1}(2B+a)!}
{\prod_{i\in I}i!(U_0-i)!}.
\tag{4.1}
\]
证明是提取阶乘后得到次数 $S-1-a$、最高系数符号相抵的连续降阶多项式。

- Pascal minors 本身包含 $I_{\rm top}$ 的值 1，所以它们的整数 gcd 为 1；任何素数、任何层都不存在仅由“整个 Pascal minor”提供的额外统一整数因子
- 用 Sun 的多 3 行分母时，(4.1) 对应
  $\Psi_{A_0}(I)=\prod_{i\in I}(U-i)(U-1-i)(U-2-i)$。其所有取值的 gcd 整除 $\Psi_{A_0}(I_{\rm top})$，后者大小的对数是 $O(B\log B)$，故这三个 surplus 因子的全部共同内容不能改变 B² 主常数
- Cauchy determinant 的固定 $V(J)=F_S$ 在每个素数的全部层都真实存在；(1.2) 已恢复它的奇部。另一份 $V(I)$ 的全层赋值已经在 (1.1) 的两个 collision 项中出现，不能再把它当作遗漏内容重复加一次
- 已用的 dyadic $C_S$ 来自 Cauchy 部分的 $2^{S(S-1)}V(I)V(J)$，其证明不需要把 Pascal 的阶乘分母当成 2 单位。没有证成 $S(S-1)+3v_2(F_S)$，不得擅自把“两份 V(I)”都当作额外 dyadic gcd

仍然可能有更强的真实内容：同一 $p$ 的不同层极小集合无法同时达到所带来的增益；真实 $qT_{i+1}$ 超过粗分母界的赋值；以及不同 Cauchy–Binet 项在 p-adic 意义下相加后的消去。这些没有被本证书排除，也没有在本篇中证明到 B² 规模。

## 5. 与一般猜想的关系

本篇关闭了一个具体问题：已证的 Selberg 实主项不会让 Sun 这套 layerwise 显示预算自动转为负。即使恢复固定 V(J)，其优化后的显示账本仍至少有正的 0.20184…B² 余量。

真正有用的下一步必须产生额外 B² 规模的真实公共内容，或改构造/改归一化并从头支付全部成本；不能再把有限实主项当成唯一缺口。一般 Milnor 猜想仍未证明。
