# 线路⑤补充定理：二次幂分母下、不限制滤波阶增长的真实高度下界

> 阅读维护：2026-10-20。来源：[逐字节原件](../route5-spectral-height-dyadic-N.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。来源基线：`c1415b65b05e3f5e670587fd0ad5226419b377ad`，`research/routes/volume-transforms-20261013/REPORT_ZH.md`。本文与 `route5-regulator-height-lower-bound.md`、`route5-audit/DYADIC_SQUARE_ROOT_ZH.md` 配套。

**结论范围。** 下面给出新推导的全阶高度下界，适用于 `N=2^e≥4`、任意二次幂滤波阶 `n≥2`，没有 `n=o(log p)` 限制。它用实际弦指数的原始特征投影，因而测量真实的全部共轭高度。它不提供全部 `Z−1` 共轭小因子的上界，没有完成 Milnor 猜想。

## 1. 精确对象与定理

固定 `N=2^e`，`e≥2`，非零整数方向 `q=(q_a)_(a∈I_N)`，并令

$$
\mathcal A=\{a\in I_N:q_a\ne0\},\quad
a_0=\min\mathcal A,\quad a_1=\max\mathcal A,\quad
A_0=\operatorname{lcm}_{a\in\mathcal A}a,\quad e_0=a_0q_{a_0}.
$$


`A_0` 为奇数。取任意 `n=2^s≥2` 和合法采样素数

$$
p\equiv\pm1\pmod{2n},\qquad p>10a_0NA_0.
\tag{1.1}
$$


令 `w_r` 为原文的本原整数滤波权，`P=2nN`、`M=Pp`、`L=Q(ζ_M)^+`。令 `Γ=Γ_(n−1,p)` 为原文实际有限乘积，并取原有限处符号 `ε`，使 `Z=Γ^ε∈O_L`。定义

$$
\mathscr H_\infty(Z;L)
=\sum_{\sigma:L\hookrightarrow\mathbb R}\log^+|\sigma Z|.
$$


### 定理 1.1

上述量满足

$$
\boxed{
\mathscr H_\infty(Z;L)
\ge \frac{|e_0|\sqrt M}{80\log M}
\left(\sum_{\substack{1\le r<n\\r\text{ 奇}}}w_r^2\right)^{1/2}
\ge\frac{|e_0|\,n^2\sqrt{Np}}{40\log M}.
}
\tag{1.2}
$$


这不依赖 `Ξ_1=0`；对原文能整化的两个符号选择均适用。`p` 的阈值仅依赖固定 `N,q`，不依赖 `n`。

## 2. 精确的弦系数与偶函数

把每项绝对值写为 `|1−ζ_M^t|`。定义整数 `c_t`，`1≤t<M`，初始均为零；对每个活跃 `a`、每个 `1≤r≤n` 和 `0≤k<p`，作更新

$$
\begin{aligned}
c_{a(2nk+r)}&\mathrel{+}=a q_aw_r,\\
c_{a(2nk+2n-r)}&\mathrel{+}=a q_aw_r.
\end{aligned}
$$


另对每对 `a,r`，作一次更新

$$
c_{Npr}\mathrel{-}=a q_aw_r.
$$


指数全部在 `1,…,M−1` 内。分子支撑实际位于

$$
0<t\le t_{\max}=a_1(2np-1)<M/2,
\tag{2.1}
$$


分母指数全部被 `p` 整除。取群 `G=(Z/MZ)^×`，并令

$$
\ell(t)=\log|1-\zeta_M^t|,\quad
x(b)=\log|\sigma_b\Gamma|=\sum_{t=1}^{M-1}c_t\ell(bt),\quad
C(u)=\frac{c_u+c_{M-u}}2\quad(u\in G).
\tag{2.2}
$$


`x`、`C` 都是 `G` 上的实偶函数。以下所有 `ℓ²(G)` 范数均用未归一化的计数测度。

## 3. 原始特征投影与精确奇异值

对每个群特征 `χ`，使用归一化 Fourier 系数

$$
\widehat f(\chi)=|G|^{-1/2}\sum_{b\in G}f(b)\overline{\chi(b)}.
$$


若 `χ` 是导子恰为 `M` 的原始偶特征，则

$$
\boxed{
\widehat x(\chi)
=-\tau(\overline\chi)L(1,\chi)\widehat C(\overline\chi).
}
\tag{3.1}
$$


**证明。** 若 `(t,M)>1`，函数 `b↦ℓ(bt)` 只依赖 `b` 在真因子 `M/(t,M)` 上的像。原始特征不通过这个真商，故该项与 `χ` 正交。若 `t` 为单位，换元 `v=bt` 给

$$
\sum_{b\in G}\ell(bt)\overline{\chi(b)}
=\chi(t)\sum_{v\in G}\ell(v)\overline{\chi(v)}.
$$


对正弦对数 Fourier 级数先作 Abel 正则化，再取半径趋于 `1`。原始 Gauss 和身份以及 `χ(−1)=1` 给

$$
\sum_{v\in G}\ell(v)\overline{\chi(v)}
=-\tau(\overline\chi)L(1,\chi).
$$


由于 `χ` 偶，`Σc_tχ(t)=ΣC(t)χ(t)`。这证明 (3.1)，包括所有非单位弦的消失，而非将它们事先丢弃。

令 `γ=1+M/2∈G`，并定义两个正交投影

$$
(Q_2f)(u)=\frac{f(u)-f(u+M/2)}2,
\qquad
Q_pf=f-\frac1{p-1}\sum_{h\in H_p}f(uh),
$$


其中 `H_p=ker(G→(Z/PZ)^×)`。因 `u` 奇，乘以 `γ` 恰是加 `M/2`。两投影交换。

写 `M=2^kp`，其中 `k=s+e+1≥4`。由 CRT，特征分解为模 `2^k` 与模 `p` 的特征。`Q_2` 留下恰在 `2` 部分有最大导子的特征；`Q_p` 留下恰在 `p` 部分非主的特征。因此，在偶函数空间上

$$
\Pi=Q_pQ_2
$$


恰为导子 `M` 的全部原始偶特征投影。

这些特征全部非实：模 `2^k` 的实特征均通过模 `8` 的商，不能在 `k≥4` 时具有最大导子。Mossinghoff–Starichkova–Trudgian 的无条件定理给出，对原始非二次特征

$$
|L(1,\chi)|\ge\frac1{9.690292\log(M/\pi)}
>\frac1{10\log M}.
\tag{3.2}
$$


出处：*Explicit lower bounds on |L(1,χ)|*，arXiv:2107.09230，Theorem 1.1，作者 PDF 第 2 页：<https://arxiv.org/pdf/2107.09230>。此处使用该已知无条件定理；未引入 GRH，也未对二次实特征使用不存在的同等有效界。

由 `|τ(χ)|=√M`、Parseval 和 (3.1)，有

$$
\boxed{
\|x\|_{\ell^2(G)}\ge\|\Pi x\|_{\ell^2(G)}
\ge\frac{\sqrt M}{10\log M}\|\Pi C\|_{\ell^2(G)}.
}
\tag{3.3}
$$


## 4. 实际系数投影的全阶下界

### 引理 4.1

在 (1.1) 下，

$$
\boxed{
\|\Pi C\|_{\ell^2(G)}^2
\ge\frac{e_0^2}{8}
\sum_{\substack{1\le r<n\\r\text{ 奇}}}w_r^2.
}
\tag{4.1}
$$


**证明。** 固定一个奇数 `1≤r<n`。因 `gcd(2n,A_0)=1`，可选

$$
0\le k_*<A_0,\qquad 2nk_*+r\equiv1\pmod{A_0}.
$$


若 `A_0=1`，取 `k_*=0`。置

$$
\Delta=NA_0/2,\qquad k_j=k_*+j\Delta\quad(j=0,1,2,3).
$$


它们满足

$$
k_j<(1+3N/2)A_0<p.
\tag{4.2}
$$


四个 `2nk_j+r` 中至多一个被 `p` 整除。否则其非零差
`nNA_0(j−i)` 被 `p` 整除；但 `p∤nNA_0`、`0<|j−i|≤3<p`。所以可选一个偶数下标 `j_e` 和一个奇数下标 `j_o`，使对应两数均不被 `p` 整除。记

$$
t_e=a_0(2nk_{j_e}+r),\qquad
t_o=a_0(2nk_{j_o}+r),\qquad u_o=t_o+M/2.
$$


`t_e,t_o,u_o` 都是 `G` 中的单位，且 `0<t_e,t_o<M/2<u_o<M`。

由于 `2nk_j+r≡1 (mod A_0)`，它与每个活跃 `a` 互素。若某个其他活跃下标 `a` 的分子指数等于 `t_e` 或 `t_o`，则 `a|a_0`；由 `a_0` 最小得 `a=a_0`。对于这个下标，模 `2n` 的余数 `r<n` 只对应第一条网格的同一个节点。分母指数被 `p` 整除，不能命中这些单位。因此

$$
c_{t_e}=c_{t_o}=e_0w_r.
\tag{4.3}
$$


另一方面，(4.2) 给

$$
t_e,t_o<a_0n\{(2+3N)A_0+1\}
\le\tfrac{15}{4}a_0nNA_0<2np.
$$


由 `N−2a_1≥2`，有

$$
M/2-t_{\max}=(N-2a_1)np+a_1\ge2np+a_1.
$$


因此 `M/2−t_e` 和 `M/2−t_o` 都超过分子支撑上端 `t_max`。它们仍为单位，故也不是分母指数。于是

$$
(Q_2C)(t_e)=e_0w_r/4,
\qquad
(Q_2C)(u_o)=-e_0w_r/4.
\tag{4.4}
$$


`j_o−j_e` 为奇数，且 `a_0,A_0,p` 均奇，所以

$$
t_o-t_e\equiv P/2\pmod P,
\qquad M/2\equiv P/2\pmod P,
\qquad u_o\equiv t_e\pmod P.
$$


两点处于同一个 `H_p` 纤维，`Q_p` 在两点减去同一个平均。因此

$$
(\Pi C)(t_e)-(\Pi C)(u_o)=e_0w_r/2.
\tag{4.5}
$$


任意两个实数满足 `x²+y²≥(x−y)²/2`，故这对点对范数平方的贡献至少 `e_0²w_r²/8`。

最后，对不同奇节点 `r`，这些选定点全部不同。所有 `t_e` 均处于下半区，所有 `u_o` 均处于上半区；同一半区中它们模 `2n` 的余数为 `a_0r`，由于 `a_0` 与 `2n` 互素而互异。逐节点求和即得 (4.1)。证毕。

这一证明使用实际整数系数的两个坐标差，不依赖随机性，也不假定一个未经证明的原始特征投影非零。

## 5. 从投影下界到实际 Mahler 测度

记实嵌入对数为 `y_σ=log|σZ|=εx_σ`。因为 `Z` 是非零代数整数，

$$
\sum_\sigma y_\sigma=\log|N_{L/\mathbb Q}(Z)|\ge0.
$$


从而

$$
\begin{aligned}
\mathscr H_\infty(Z;L)
&=\frac12\left(\sum_\sigma|y_\sigma|+\sum_\sigma y_\sigma\right)\\
&\ge\frac12\|y\|_{\ell^2(\operatorname{Emb}(L))}
=\frac1{2\sqrt2}\|x\|_{\ell^2(G)}.
\end{aligned}
$$


最后一个 `√2` 来自 `b` 与 `−b` 表示同一实嵌入。联用 (3.3) 与 (4.1) 即得 (1.2) 的第一个不等式。

独立算术报告已证明二次幂本原权的精确赋值

$$
v_2(w_r)=s+1-v_2(r)\quad(1\le r<n).
$$


因此每个奇节点均有 `|w_r|≥2n`；共有 `n/2` 个这样的节点。所以

$$
\left(\sum_{r<n,\ r\text{ 奇}}w_r^2\right)^{1/2}
\ge2n\sqrt{n/2},
$$


这给出 (1.2) 的第二个不等式。定理证毕。

## 6. 与指定嵌入及全共轭差值范数的关系

在原关系 `Ξ_1=0` 与原非零阈值 `n≥L_0(N,q)` 下，前一报告证明指定嵌入的收缩费用满足

$$
-\log(1-e^{-|\log Z|})
\le(2n-1)\log p+2n\log(2nC_q)+\log(2n(2n+1)),
\tag{6.1}
$$


其中 `C_q` 固定且为正。合法采样条件给 `n≤(p+1)/2`，所以右侧为 `O_(N,q)(n log p)`。而 (1.2) 至少给 `≫_(N,q)n²√p/log p`。因此沿任意合法增长序列，在 `N=2^e` 子族中，真实高度下界与指定嵌入收缩费用之比趋于无穷。

这严格表明仅控制指定嵌入、并把其他嵌入全部用高度支付的常规范数预算无法成功。它不表明实际差值范数必须增长，因为仍有精确身份

$$
\log|N(Z-1)|
=\mathscr H_\infty(Z;L)
-\sum_\sigma\left[-\log(1-e^{-|\log\sigma Z|})\right],
\tag{6.2}
$$


这里使用了已证 `Z` 全正及 `Z≠1`。所有其他共轭接近 `1` 的项仍可能提供额外收缩。定理 1.1 没有估计 (6.2) 的完整第二项；不能将高度下界误写为 `Z−1` 的范数下界。

平方根 `Y²=Z` 也不消除这一差别：它把高度精确减半，且 `Y−1` 的小因子只来自 `σY>0` 的嵌入，负号嵌入改为 `log(1+e^{−|logσY|})` 的正贡献。已有符号分流公式应保留。

## 7. 一般偶数 N 的明确限制

对一般偶数 `N`，式 (3.1) 对导子恰为 `M` 的原始偶特征仍成立。不过 `Q_pQ_2` 不再等于这个投影：还存在来自 `N` 的奇素因子方向。非单位弦可能在这些较小导子的特征下有非零贡献。

因此不能将定理 1.1 的结论直接推广到所有偶数 `N`。需要对实际弦系数施加这些额外局部投影，并证明其范数下界；本报告的两个坐标差没有证明额外投影后仍保留下界。这是本谱定理的准确适用范围，而非主猜想的一般障碍定理。

## 8. 独立有限核对

配套标准库脚本 `route5-spectral-coefficient-check.py` 直接形成全部整数弦系数，按 `mod P` 纤维精确计算投影，并使用整数／有理数验证：选点的单位性、原始系数 (4.3)、反射支撑消失、同纤维坐标差 (4.5)、不同节点选点互异、总投影平方下界 (4.1)。有限计算只用于实现审查；全阶证明在 §§2–5 中。
