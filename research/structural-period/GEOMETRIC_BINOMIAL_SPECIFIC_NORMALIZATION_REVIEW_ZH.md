# 专用 binomial 归一化格：独立审稿

对象：[原正幂族专用binomial格](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md)、[大素数profile](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[真实第二层密度](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md)。这些属于原 H_L^(2n) 族，不自动套到 primitive W^nS_n。

2026-09-30。全文通过。[GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md) 源 SHA256：`f5140ee289883e1a1f0249ce41b317277412d1783a2d02e9c8bf853ea1508645`。

原 period 系数 \(b_{n,t}=(-1)^t\binom{Ln}{t}\binom{2n}{n}/4^n\) 对全部允许参数非零。以下两条整数化式都作用于同一个实际 \(A_{n,t,a}/b_{n,t}\)，没有改换辅助数。

第一条从已审 raw 格直接乘除实际 b 得 \(D_1=2L_{2m}^2\alpha^t C_n\binom mt\)，计算准确。

第二条采用已审 simple-pole 格 \(2L L_{2m}^2A_{n,0,a}/b_n\)。对任意素数，\(\binom{2n}{n}\) 的 Kummer 进位最多 \(\lfloor\log_p(2n)\rfloor\)，故 \(C_n\mid L_{2n}\)。因此完整 \(F_n/b_n\) 的系数由 \(L_{2n}\) 清除。端点除以 \(v^k(1-v)^k\) 是首系数为单位的整系数多项式除法，不添分母；单次弦积分另由 \(L_{2m}\) 清除。结合 \(L_{2n}\mid L_{2m}\)、\(2L_t\gamma_{t,k}\in\mathbf Z\)，得到作者的第二条 \(D_2\)。

提出共同的 \(2L_{2m}^2\alpha^t\binom mt\) 后，整数 Bezout 直接给
\[
 2L_{2m}^2\alpha^t\binom mt\gcd(C_n,LL_t)\,
 \frac{A_{n,t,a}}{b_{n,t}}\in\mathcal O_K.
\]
各顶点因子之比为整数单位，所以这是全部坐标及固定整数方向的同一个格。

\(p>t,p\nmid2M\) 时 gcd 项为单位，可能增加的保证成本只来自 \(\binom mt\) 的 carry。\(p\le t\) 时所列最小赋值公式正确；不能删除 gcd 项。证明不要求每个 carry 都在完整 A 中实际留下，文稿也没有这样声称。

固定 t 的 \(\binom mt\) 成本仅 \(O(t\log n)\)，gcd 为有界量；线性 t 则由 Stirling 与素数定理得到 \(LH(\kappa/L)\) 和 \(\min(\log4,\kappa)\) 的上界。对于 \(p>m\)，b 为单位，原完整外侧单层窗口仍适用。该窗口将 LCM 平方的 \(4L\) 改为 \(3L\)，其余专用因子和顶点范数原样保留。因此末节 (Budget) 的系数全部正确。

裁决：这是实际证明的归一化上界，没有将全部 LCM 指数盲目升至三次。它也没有证明新增因子都必需，或此归一化已赢得全范数净量；比较实估计时必须始终使用同一个 \(a/b\)。
