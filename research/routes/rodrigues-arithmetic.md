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

## 距离收尾仍差什么

下一层需同时编码完整分子—归一化因子对、素数幂相消、圆分整基坐标与固定方向依赖。标量归一化的模素数零集合不足以得到完整分母理想，也不能从若干固定素数推出移动素数的统一高度。

增长尾段平方约消权重、归一化重叠以外的层及全部其他有限处仍须共同计入。有限对拍、固定尾段定理与必要密度式未证明 BLOCKER；也未排除该构造所有可能无限子列。

原稿、代码与冻结结果的复算边界见[实验索引](../../experiments/README.md)，接收哈希见[历史记录](../../history/README.md)。新贡献直接接入[数学推进接口](../../docs/research-main-direction-action.md)，明确同一个完整有限和、全部有限处和同一无限子列。
