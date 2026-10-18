# 四色 Cauchy 展开逐项取绝对值的严格方法限制

阅读维护说明（2026-10-18）：本页完整保留[METHOD_LIMIT_ZH.md](METHOD_LIMIT_ZH.md)的正文、公式、论证及原有复核陈述，只规范公式分隔符和空行。原稿字节与指纹不变。本批按用户要求只整理已有本地结果，没有复跑计算程序，也未新增独立数学审稿；范围、版本差异和证据入口见[本地成果整理记录](../../../history/docs/local-research-organization-2026-10-18.md)。

---

2026-10-18。本稿接 [真实四色能量与解析界](REPORT_READABLE_ZH.md) 和 [全部局部块与分母下界](GENERAL_BLOCKS_READABLE_ZH.md)。**主猜想仍未证明。** 本稿证明：继续仅优化该逐项绝对值积分的能量常数，不能达到同一自然矩阵所需的整数范数负预算。实际复相位取消不在排除范围。

## 1. 正实颜色在任何可能关系下确实存在

真实核可重新分解为

$$
W_q(t)=\frac{q_1}{1-\sqrt3t+t^2}+\frac{q_5}{1+\sqrt3t+t^2}.
$$

令 $\zeta=e^{i\pi/6}$。第一项的两个简单极点部分分式为

$$
\frac{q_1}{(1-\zeta t)(1-\bar\zeta t)}=
\frac{q_1\zeta}{\zeta-\bar\zeta}\frac1{1-\zeta t}
-\frac{q_1\bar\zeta}{\zeta-\bar\zeta}\frac1{1-\bar\zeta t}.
$$

故正实颜色系数 $c_1=q_1\zeta/(\zeta-\bar\zeta)$ 在 $q_1\ne0$ 时非零。若 $q_1=0$ 而方向非零，$W_q(xy)$ 在实方形上恒为 $q_5$ 的符号，故
$\xi_q=\int_0^1\int_0^1W_q(xy)\,dx\,dy\ne0$。所以任何可能原关系都满足 $q_1\ne0$；同理 $q_5\ne0$。下文使用的单色项确实出现在真实展开中。

## 2. 一个显式可行测度

取概率测度 $d\rho(x)=6x^5\,dx$，令两侧测度均为 $\rho$，全部 x 颜色取 $\zeta$。此时真实能量为

$$
\mathcal F_\rho=E_{12}(\rho)+E_1(\rho)
-\iint f_+(xy)\,d\rho(x)d\rho(y),\quad
f_+(t)=\tfrac12\log(1-\sqrt3t+t^2).
$$

对密度 $r x^{r-1}$，把二重积分限制到 $x<y$ 并令 $x=yt$，得到

$$
E_1=-\frac1{2r}+r\int_0^1t^{r-1}\log(1-t)\,dt.
$$

$r=6$ 给 $E_1(\rho)=-H_6-1/12=-38/15$。
$x\mapsto x^{12}$ 的推前密度为 $(1/2)x^{-1/2}$，即 $r=1/2$。
将 $t=u^2$，积分为
$\int_0^1\log(1-u^2)du=2\log2-2$，所以

$$
E_{12}(\rho)=-3+2\log2.
$$

令 $z=\sqrt3t-t^2\in[0,3/4]$。由正项幂级数

$$
-f_+(t)=-\tfrac12\log(1-z)\ge\tfrac12z+\tfrac14z^2.
$$

又 $\iint(xy)^k\,d\rho d\rho=(6/(6+k))^2$，逐项展开恰得

$$
-\iint f_+(xy)\,d\rho d\rho
\ge\frac{64\sqrt3}{441}+\frac{369}{1600}.
$$

因此

$$
\boxed{\mathcal F_\rho\ge-\frac{83}{15}+2\log2+
\frac{64\sqrt3}{441}+\frac{369}{1600}>-\frac{11}{3}>-\frac{48}{13}.}
$$

最后比较无须浮点：使用 $\log2>6931/10000$、$\sqrt3>433/250$，得到有理下界

$$
\mathcal F_\rho> -\frac{64653287}{17640000}
=-\frac{11}{3}+\frac{26713}{17640000}.
$$

根号比较由平方完成；对数下界由 atanh 正项级数认证，见 [精确程序](check_method_limit.py) 与 [结果](method_limit_result.json)。

## 3. 绝对值积分本身的下界

以上不只是对变分上界的观察。令 $I_n$ 为双 Andréief/Cauchy 展开中全部颜色为 $\zeta$ 的那一项，在积分前逐点取绝对值后的值，包含 $(n!)^{-2}|c_1|^n$。
因为 $|\Delta(\zeta x)|=|\Delta(x)|$，其被积函数的对数恰由两侧的 $\Delta(x^{12}),\Delta(x)$ 和真实分母势 $f_+$ 组成。

密度 $6x^5\le6$，故 Lebesgue 积分至少为对应 $\rho^{\otimes n}\otimes\rho^{\otimes n}$ 期望乘 $6^{-2n}$。对正的绝对值被积函数用 Jensen，不同点几乎必不重合，且全部对数可积，得到

$$
\begin{aligned}
\log I_n\ge{}&-2\log(n!)+n\log|c_1|-2n\log6\\
&+n(n-1)(E_{12}(\rho)+E_1(\rho))
-n^2\iint f_+(xy)\,d\rho(x)d\rho(y).
\end{aligned}
$$

因此

$$
\liminf n^{-2}\log I_n\ge\mathcal F_\rho>-11/3.
$$

所有颜色逐项绝对值积分的总和 $S_n^{\rm abs}$ 至少为 $I_n$；相同下界适用于该和。固定 $q$ 的残数及阶乘只影响 $o_q(n^2)$，没有把一个并不存在的颜色项加入展开。

## 4. 与真实分母费用合账

[全阶局部块证明](GENERAL_BLOCKS_READABLE_ZH.md)给可能关系方向的真实分母费用

$$
\liminf n^{-2}\log N\mathfrak d(\det A_n)\ge48/13.
$$

因此，用 $S_n^{\rm abs}$ 作为指定实处上界、另一嵌入使用已有 $\exp(O_q(n))$ 上界时，完整证书表达式满足

$$
\liminf n^{-2}\log\bigl(N\mathfrak d(\det A_n)\,S_n^{\rm abs}\exp(O_q(n))\bigr)
\ge\frac{48}{13}-\frac{11}{3}=\frac1{39}>0.
$$

这证明整个上述**逐项、逐点绝对值**方法不能沿任何无限子列给出小于1的整数范数证书，哪怕把对应能量极值算到精确。它没有给实际 $|\det A_n|$ 下界；原积分及颜色项之间的复相位可能发生抵消，本文刻意不作结论。

后续若继续同一自然矩阵，需要利用实际行列式中尚未取绝对值的相位取消并支付全部有限处费用，或改用另一辅助构造。只进一步优化当前四色绝对值能量常数已不足以完成目标。
