# Chebyshev 正滤波路线

角色：保留早期一般分母构造及其适用范围。当前唯一主线见 [MAIN](../../proof/MAIN.md)，本页不作为其依赖。

## 构造与已得结果

固定偶分母 $M$，用 [代数记号](../../proof/lemmas/02-algebraic-approximation.md)中的 $h,r,K,u_k$。对 $[0,1]$ 上非负且不恒零、满足 $R(-1)>0$ 的有理多项式，Type-I 消元矩阵为

$$
\mathcal A_R=\operatorname{diag}(J_R(1),\ldots,J_R(r))S_M,
\quad J_R(v)=\int_0^1t^{v-1}(-\log t)R(t^h)\,dt>0,
\quad (S_M)_{v,a}=u_{av}.
$$

$S_M$ 的 Vandermonde 分解保证每阶正规。取 Chebyshev 正核 $R_d(t)=(1+T_d(1-2t))/2$ 和 $A_d=R_d(-1)$，得到有限代数向量 $b_{M,d}$，其严格误差为 $O_M(\rho^{-d})$，其中 $\rho=3+2\sqrt2$。奇分母经有理变换接入；有理根隔离产生可用于[整数矩阵判据](integer-matrices.md)的 $c_d,\varepsilon_d$。核次数 $d$ 对应约 $hd$ 的辅助多项式总次数，成本不能混用。

来源：[一般分母正滤波报告 §§2—3](../../history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md)。

## 范数收尾与方法边界

在固定关系假设下，充分大好素数阶的 $\beta_p=q\cdot T_Nb_{M,p}$ 非零，指定实嵌入误差为 $O_q(\rho^{-p})$，其余嵌入有界。因此若能沿无限好素数子列证明

$$
p\log\rho-H_{\mathrm{fin}}(\beta_p)\longrightarrow+\infty,
\qquad H_{\mathrm{fin}}(\beta_p)=\log N\mathfrak d(\beta_p),
$$

则可得到范数矛盾。此估计未证；单个素数处的赋值只控制高度的一部分。来源：[整数行平衡报告 §3](../../history/submissions/2026-09-25/RESULTS_ZH.md)。

[误差斜率报告](../../history/submissions/2026-09-24/ERROR_SLOPE_RESULTS_ZH.md)的全阶禁阻针对旧固定余量局部因子加逐点取模证书，在 $N\ge7$ 不能直接收尾；它不否定所有完整求和或分母理想方法。历史正文对应[旧主稿 §§3、5—6](../../archive/submissions/2026-09-26-main-proof-018.md)。
