# Rodrigues 完整和：局部算术与自动机接口

更新：2026-09-30。本页维护原 [MAIN](../../proof/MAIN.md) 所用固定构造的算术工具；完整目标与量词见 [BLOCKER](../../proof/BLOCKER.md)。仍需对每个固定可能关系方向，在同一无限子列控制完整有限和的真实分母理想净量。

## 完整求和后的局部式

既有材料给归一化与 LCM 重叠的精确拆分、方向算子和整基分层同余。令 $k_0=\min\{k\ge1:U_q(k)\ne0\}$、$T=4hm+r$。在 $T/(k_0+1)<p\le T/k_0$ 的充分大非坏素数上，交换完整有限和后，模平方只剩 $k_0p$ 对应尾权重；其圆分整数系数在各素理想分支为单位。

若该尾权重的赋值为 $t<2$，提交稿给出

$$
v_p\!\left(N\mathfrak d(b_m(q))\right)=r(2+v_p(A_m)-t).
$$

更高约消层不能直接沿用此等式。固定/缓增尾长结果和方向限制的原始适用范围见[完整算术报告](../../experiments/results/2026-09-26-final-arithmetic-attack/REPORT_ZH.md)、[Kummer 尾和稿](../../experiments/results/2026-09-27-kummer-tail-attack/REPORT_ZH.md)及[移动素数平方稿](../../experiments/results/2026-09-27-prime-square-attack/REPORT_ZH.md)。

若主线判据成功，记移动区间总素数权重为 $\Theta_m$、平方约消权重为 $E_{2,m}$，则同一子列必要地满足

$$
\liminf\frac{E_{2,m}}{\Theta_m}
\ge1-\frac{\log4096}{r\tau},\qquad
\tau=\frac{4h}{k_0(k_0+1)}.
$$

这是必要条件。现有尾段推导没有统一控制正比例增长尾段，也没有证明所需约消权重存在。此前具体实例只在原始证据中按其范围使用。

## 归一化因子的全阶有限状态表示

[跨领域原稿 §6](../../experiments/results/2026-09-30-crossfield/REPORT_ZH.md)给出不依赖周期关系的恒等式

$$
A_m=[x^{3m}](1+x)^{4m}(2+x)^{3m}
=\operatorname{CT}_x L(x)^m,\qquad
L(x)=x^{-3}(1+x)^4(x+2)^3.
$$

固定素数 $p$，状态 $\Phi$ 的 Laurent 支撑位于 $[-3,4]$。Cartier 抽取算子
$\mathcal C_p(\sum c_kx^k)=\sum c_{pk}x^k$
给转移 $T_d(\Phi)=\mathcal C_p(L^d\Phi)$，其中 $0\le d<p$。Frobenius 恒等式给 $f_\Phi(pn+d)=f_{T_d(\Phi)}(n)$；支撑在转移下闭合，状态数至多 $p^8$。初态为一、输出为常数项，最低位优先读取阶数便得到所有 $A_m\bmod p$。

特别 $L(x)\equiv1+x^4\bmod2$，故所有阶数的 $A_m$ 均为奇数。完整有限和是否在该处为整还取决于分子相消。

五个已生成的固定素数自动机保存全部状态、转移与输出，共140个可达状态及1,102个转移；605次直接整数对拍通过。有限检查检验实现，全阶结论来自递推与支撑闭合证明。

## 完整分子与归一化的任意精度算法

[算法整合稿 §6](../../experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md)已将同一个完整和写成统一局部输入。固定素数 $p$，令 $e=\lfloor\log_pT\rfloor$、$a=v_p(A_m)$、$c=2e+a$，并取

$$
B_{p,m}=p^{2e}A_mb_m\in\mathcal O_K\otimes\mathbb Z_p,\qquad
W_k=\sum_{j:h(m+j)+r\ge k}\binom{3m}{j}\binom{4m+j}{3m}.
$$

对任意精度 $\ell$，完整分子满足

$$
B_{p,m}\equiv\sum_{k=1}^{T}U_q(k)W_k\,
p^{2(e-v_p(k))}\bigl(k/p^{v_p(k)}\bigr)^{-2}\pmod{p^\ell}.
$$

逆元只对 $p$ 单位求取。权重递推分开跟踪赋值及单位部分，$A_m$ 的赋值用逐倍精度恢复；$A_m>0$ 保证终止。在实圆分整基中，令分子乘法矩阵的 $p$-Smith 赋值为 $s_i$，则

$$
v_pN\mathfrak d(b_m)=\sum_{i=1}^r\bigl(c-\min(c,s_i)\bigr).
$$

因此模 $p^c$ 已足够精确恢复局部分母成本，包括分裂与分歧分支、完整求和约消及归一化重叠。多层消元须对完整 Schur 余块逐层除以 $p$；精度封顶的零剩余类只说明赋值至少达到精度。[引理 5](../../proof/lemmas/05-denominator-ideal.md)给出其与主证明一般 Smith 公式的关系。

程序接口为 [algorithms.py](../../experiments/results/2026-09-30-arithmetic-integration/algorithms.py) 的 `rodrigues_local(C,q,m,p)` 与 `smith_profile(A,p,precision)`。全局支持包含所有 $p\le T$ 及 $A_m$ 的全部素因子，后者可大于 $T$。算法对每个有限阶有效；它尚未给出随 $m$ 改变的有界状态自动机。

## 距离收尾仍差什么

完整分子—归一化及素数幂相消已有有限算法。现在还需证明这些局部指数在同一无限子列上的统一总成本估计。标量归一化的模素数零集合不足以替代这一总量定理，也不能从若干固定素数推出全部移动素数的统一高度。

增长尾段平方约消权重、归一化重叠以外的层及全部其他有限处仍须共同计入。有限对拍、固定尾段定理与必要密度式未证明 BLOCKER；也未排除该构造所有可能无限子列。

原稿、代码与冻结结果的复算边界见[实验索引](../../experiments/README.md)，接收哈希见[历史记录](../../history/README.md)。新贡献直接接入[数学推进接口](../../docs/research-main-direction-action.md)，明确同一个完整有限和、全部有限处和同一无限子列。
