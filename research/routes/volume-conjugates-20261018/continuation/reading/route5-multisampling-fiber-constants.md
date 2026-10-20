# 奇数多采样单位：完整尺度纤维的精确常数与渐近系数

> 阅读维护：2026-10-20。来源：[逐字节原件](../route5-multisampling-fiber-constants.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。配套 `route5-multisampling-small-conjugates.md`。本文补充作用于实际相对范数的解析输入，不使用高度替代余下共轭。

## 1. 每一层的实际分块公式

固定偶数 `N≥4`、固定整数方向 `q≠0`，沿用 `e_a=aq_a`、`A_0=lcm{a:q_a≠0}`。取奇数 `d`，`gcd(d,NA_0)=1`，以及奇数 `m`。固定正整数 `b_0`、`gcd(b_0,N)=1`，并考察实际嵌入标签

$$
b=b_0+2Nm t,\qquad \gcd(b,2Ndm)=1.
$$


定义

$$
\tau_r=\frac{r-1/2}{d},\qquad
R_{a,r}=[at(2r-1)]_d,\qquad
\omega_{a,r}=\frac{R_{a,r}}d,
\qquad c_a=\frac{ab_0}{N}.
$$


将原中点指标写作 `k=dh+r`，可得无误差身份

$$
\boxed{
\log\sigma_b\alpha_{dm}
=-S\log2+
2\sum_a e_a\sum_{r=1}^d\sum_{h=0}^{m-1}
\log\left|2\sin\pi\left(\omega_{a,r}+c_a\frac{h+\tau_r}{m}\right)\right|.
}
\tag{1.1}

所以增长标签 `b=b_0+2Nm t` 可以转化为固定斜率、固定相位、固定偏移量的一组长度 `m` 求和；这不是套用固定 `b` 的旧渐近式。

## 2. 体积项的精确分布

置

$$

v=d/\gcd(d,t),\qquad g=d/v.

$$

由于 `d` 为奇数且 `a` 与 `d` 互素，`ω_(a,r)` 将全部 `v` 分之一相位各重复 `g` 次。正弦的完整乘积身份给

$$

\sum_{r=1}^d\log|2\sin\pi(\omega_{a,r}+c_ax)|
=g\log|2\sin\pi vc_ax|.

$$

于是 (1.1) 的积分项严格等于

$$

\boxed{
-\frac{2Nmd}{\pi b_0v^2}\Xi_{b_0v}.
}
\tag{2.1}

特别地，若 `d=ℓ^j`、`ℓ` 为素数且 `ℓ≡1 mod N`，则 `v` 是 `ℓ` 的幂，故 `Ξ_(b_0v)=Ξ_(b_0)`。原关系 `Ξ_1=0` 因此使整个 `ℓ` 尺度纤维内的线性体积项同时消失。这是周期性加有限乘积分布，不是未知周期的 Galois 运输。对一般复合 `Q≡1 mod N`，`v` 未必同余 `1`；此处不能直接推广。要求 `Q` 的每个素因子均同余 `1 mod N` 也足够，但以下下降定理只使用素数 `Q=ℓ`。

## 3. 精确的取样常数

对每个 `a,r`，令

$$
\mathcal Z_{a,r}=\{h\in\mathbb Z:\ 0<(h-\omega_{a,r})/c_a<1\},
\qquad
\rho_{a,r,h}=(h-\omega_{a,r})/c_a.
$$


这是相应分块内的全部内部根。定义显式实数

$$
\begin{aligned}
K_{d,t;b_0}(m)=2\sum_a e_a\Bigg[
&\sum_{\substack{1\le r\le d\\R_{a,r}\ne0}}
B_1(\tau_r)
\log\left|\frac{\sin\pi(\omega_{a,r}+c_a)}{\sin\pi\omega_{a,r}}\right|\\
&+\sum_{r=1}^d\sum_{h\in\mathcal Z_{a,r}}
\log|2\sin\pi(\tau_r-m\rho_{a,r,h})|
\Bigg].
\end{aligned}
\tag{3.1}

然后设 `k_(d,t;b_0)(m)=exp(K_(d,t;b_0)(m))>0`。式 (3.1) 是实际常数，没有尚未处理的 Gamma 常数或 `log m` 项。

### 3.1 内部根的 Gamma 反射公式

对 `0<ρ<1`，精确身份为

$$

\begin{aligned}
\sum_{h=0}^{m-1}\log\left|\frac{h+\tau}{m}-\rho\right|
={}&\log\Gamma(m(1-\rho)+\tau)
+\log\Gamma(m\rho+1-\tau)\\
&+\log|\sin\pi(\tau-m\rho)|-\log\pi-m\log m.
\end{aligned}

$$

常数项与光滑部分合并后恰为

$$

B_1(\tau)(f(1)-f(0))+\log|2\sin\pi(\tau-m\rho)|.

$$

### 3.2 原点的 log m 项与 Gamma 常数全部精确消失

原点为根恰当 `R_(a,r)=0`，也即 `v | 2r−1`。这些节点恰为

$$

\tau_r=\frac{h-1/2}{g},\qquad1\le h\le g.

$$

原点对数根产生的 `log m` 系数之和为

$$

\sum_{h=1}^g(\tau_h-1/2)=0.

$$

其余 Gamma 常数由乘法公式算成

$$

\frac g2\log(2\pi)-\sum_{h=1}^g\log\Gamma\left(\frac{h-1/2}g\right)
=\frac12\log2.

$$

对每个 `a` 乘 `2e_a` 后，正好与 `−S log2` 抵消。因此没有 `log m` 残留。

终点不能是根：若 `ω_(a,r)+ab_0/N` 为整数，则 `N | ab_0d`；但 `a,b_0,d` 均与 `N` 互素。这也排除了终点产生的新对数项。

沿固定的剩余类 `m≡μ mod(A_0b_0d)`，(3.1) 完全不随 `m` 变化。每个常数是正代数数，其 `d` 次幂可直接写成实圆分数域 `Q(ζ_(NA_0b_0d))^+` 中有限弦的整数幂乘积。因 `2r−1−d` 为偶数，绝对值的平方化不引入未记账的符号。

### 3.3 下端点分母还可精确消去

配对 `r↔d+1−r` 给出 `τ↦1−τ`、`R↦−R mod d`，故

$$

\sum_{R_{a,r}\ne0}B_1(\tau_r)\log|2\sin\pi\omega_{a,r}|=0,
\qquad \sum_{R_{a,r}\ne0}B_1(\tau_r)=0.

$$

所以 (3.1) 的第一行可等价改写为

$$

2\sum_a e_a\sum_{R_{a,r}\ne0}
B_1(\tau_r)\log|2\sin\pi(\omega_{a,r}+c_a)|.
\tag{3.2}

$$

这是有限和的精确抵消。它使常数的精确代数计算只涉及终点弦与内部根弦，不必先计算一对很大的分子分母。

### 3.4 非本原标签严格归并为有效层

若 `d=gv`、`t=gt′` 且 `g=gcd(d,t)`，把奇数 `u=2r−1` 写成
`u=u_0+2vh`，其中 `u_0=1,3,…,2v−1`、`0≤h<g`。此时
`ω=[at′u_0]_v/v` 不依赖 `h`，而
`τ=(h+u_0/(2v))/g`。将长度 `m` 的求和指标与 `h` 拼接，直接得到有效采样 `m′=gm` 的长度 `m′` 求和。因此不仅体积项，而且全部展开都有精确关系

$$

\boxed{
K_{d,t;b_0}(m)=K_{v,t′;b_0}(gm),\qquad
T_{k;d,t;b_0}=g^{-k}T_{k;v,t′;b_0}.
}
\tag{3.3}

$$

在 `b_0=1` 的有效层中，内部根进一步有简洁圆分表达式。因 `a/N<1/2`，每一分块至多含一个内部根；其 deficit 指标恰为

$$

1\le h\le\left\lfloor\frac{av}{N}\right\rfloor.

$$

令 `u_h` 为 `[1,2v−1]` 中唯一的奇数，满足 `at′u_h≡−h mod v`。则
`ρ_h=Nh/(av)`、`τ_h=u_h/(2v)`。由于 `a u_h−2m′Nh` 为奇数，

$$

\boxed{
|2\sin\pi(\tau_h-m′\rho_h)|
=|1+\zeta_{av}^{\gamma h}|,
}
\tag{3.4}

$$

其中由中国剩余定理唯一确定的 `γ mod av` 满足

$$

\gamma\equiv-\frac{1+2Nm′t′}{2t′}\pmod v,
\qquad \gamma\equiv-m′N\pmod a.

$$

合法嵌入及 `gcd(m,A_0)=1` 保证 `gcd(γ,av)=1`。这是后续用本原字符检验 `κ_t≠1` 时可以使用的真正截断圆分乘积。

## 4. 全部逆幂系数：可定位首个非零项

对每个整数 `k≥1`，定义

$$

\boxed{
T_{k;d,t;b_0}
=\frac{2}{(k+1)!}
\left(\frac{\pi b_0}{N}\right)^k
\sum_a a^{k+1}q_a
\sum_{r=1}^d B_{k+1}(\tau_r)
\cot^{(k-1)}\!\left(\pi(\omega_{a,r}+c_a)\right).
}
\tag{4.1}

则对固定 `N,q,d,t,b_0` 及固定 `m` 剩余类，任意固定 `K≥1` 有

$$
\boxed{
\log\sigma_b\alpha_{dm}
=-\frac{2Nmd}{\pi b_0v^2}\Xi_{b_0v}
+K_{d,t;b_0}(\mu)
+\sum_{k=1}^K T_{k;d,t;b_0}m^{-k}
+O(m^{-K-1}).
}
\tag{4.2}

这是 Gamma 根项与移位 Euler–Maclaurin 的直接结果。下端点的导数贡献成对消失：`r↔d+1−r` 同时令 `τ↦1−τ`、`ω↦−ω`；`B_(k+1)` 与 `cot^(k−1)` 的两种奇偶性乘起来为负号。原点根的正则部分也由同一配对及 Bernoulli 分布公式消去下端点贡献。因此只剩 (4.1) 的终点值。

对 `k=1`，尤其有

$$

T_{1;d,t;b_0}
=\frac{\pi b_0}{N}\sum_a a^2q_a
\sum_{r=1}^d B_2(\tau_r)
\cot\pi(\omega_{a,r}+c_a).
\tag{4.3}

对于固定参数，余项可通过上述 Gamma 公式的标准 Stirling 余项和无根光滑函数的有限阶导数积分直接计算上界。这一节不声称其常数对增长的 `d,t,b_0` 自动一致；后续若使这些参数增长，必须支付其显式导数与根距费用。

## 5. 应用于实际多采样 U

取配套报告的

$$
C(X)=\sum_{j=0}^{J+1}c_jX^j=(X-1)\prod_{\ell=1}^J(Q^{2\ell-1}X-1),
\quad D=Q^{J+1},
\quad U_m=\prod_j\alpha_{Q^jm}^{c_j},
$$


并从本节起要求 `Q=ℓ` 为素数且 `ℓ≡1 mod N`。固定合法 `t mod D` 和 `m≡μ mod(A_0b_0D)`，定义

$$
\begin{aligned}
H_t&=\sum_jc_j\frac{Q^j}{v_j^2},
\qquad v_j=Q^j/\gcd(Q^j,t),\\
K_t&=\sum_j c_jK_{Q^j,t;b_0}(\mu),
\qquad \kappa_t=e^{K_t},\\
L_{k,t}&=\sum_jc_jT_{k;Q^j,t;b_0}.
\end{aligned}
$$


则

$$
\boxed{
\log\sigma_{b_0+2Nm t}U_m
=-\frac{2Nm}{\pi b_0}H_t\Xi_{b_0}
+K_t+\sum_{k=1}^KL_{k,t}m^{-k}+O(m^{-K-1}).
}
\tag{5.1}

对素数 `Q=ℓ`，若 `ν=v_ℓ(t)`，则

$$

H_\nu=\sum_{j\le\nu}c_j\ell^j
+\ell^{2\nu}\sum_{j>\nu}c_j\ell^{-j}.

$$

`C(ℓ^(−1))=0` 给出 `H_0=0`。因此 `t` 与 `ℓ` 互素的 generic 纤维没有线性体积项，**但它通常趋于 `κ_t`，不自动趋于 `1`**。式 (3.1) 允许精确判定这个区别。

当 `J=1` 时，

$$

H_t=
\begin{cases}
0,&\ell\nmid t,\\
-(\ell^2-1),&v_\ell(t)=1,\\
(\ell-1)(\ell^2-1),&t=0\pmod{\ell^2}.
\end{cases}
\tag{5.2}

在原关系 `Ξ_1=0` 下，全部尺度纤维都具有有限正极限 `κ_t`。若 `κ_t≠1`，则 `σ_bU_m−1→κ_t−1≠0`；若 `κ_t=1`，则 (4.1) 给出其首个非零逆幂项。主标签 `t=0` 已知首个非零项为 `m^(−2J−1)`。

## 6. 真实相对差值范数的直接解析结论

设 `Q=ℓ` 为素数、`ℓ∤2Nm`，并令

$$
E_0=\mathbb Q(\zeta_{2Nm})^+,
\qquad E_D=\mathbb Q(\zeta_{2NDm})^+.
$$


父级整性报告已证明 `U_m` 为单位、`U_m−1` 非零，并在相应素数版本证明 `(U_m−1)/ℓ` 为代数整数。在主基准嵌入上，实际相对范数遍历所有

$$
\mathcal T_\mu=\{t\bmod D:\gcd(1+2N\mu t,D)=1\}.
$$


假设 `Ξ_1=0`。由 (5.1)，这个有限集合中的全部差值共轭都保持有界；主标签 `t=0` 为 `O(m^(−2J−1))`。因此得到了作用于真实差值的下降估计

$$
\boxed{
\left|N_{E_D/E_0}(U_m-1)\right|
=O_{N,q,Q,J,\mu}(m^{-2J-1}).
}
\tag{6.1}

若已精确证明全部非主 `κ_t≠1`，则更有

$$

\boxed{
N_{E_D/E_0}(U_m-1)
\sim F\prod_{\substack{t\in\mathcal T_\mu\\t\ne0}}(\kappa_t-1)\,m^{-2J-1},
}
\tag{6.2}

其中 `F` 是配套报告的非零主项系数。对 `(U_m−1)/ℓ` 的真实相对范数，仅再除以 `ℓ^[E_D:E_0]`。

## 7. 同域平方根的符号与真正差值首项

独立整性审查已构造 `V_m^2=U_m`、`V_m∈O_(E_D)^×`，并证明 `(V_m−1)/ℓ` 为代数整数。这里不能把全部共轭替换成正平方根。

对固定的奇数采样剩余类 `m≡μ mod(A_0b_0D)`，每个合法标签的符号

$$
\eta_t=\operatorname{sgn}\sigma_{b_0+2Nm t}V_m\in\{1,-1\}
$$


不随 `m` 改变。可直接从精确分块正弦的 floor 和证明：每个内部根的贡献为
`m−1−floor(mρ−τ)`；奇数采样之间的增量 `Δm` 为偶数，且 `Δmρ` 是 `N` 的整数倍，因此其奇偶性固定。共同相位在本素数尺度构造中也为 `+1`。

令 `λ_t=η_t√κ_t`，其中 `√κ_t>0`。在原关系下有

$$
\sigma_{1+2Nm t}V_m\longrightarrow\lambda_t.
$$


主标签 `λ_0=1`，首项为 `F/(2m^(2J+1))`。因此只要所有非主 `λ_t≠1`，真正的整化相对范数满足

$$
\boxed{
N_{E_D/E_0}\!\left(\frac{V_m-1}{\ell}\right)
\sim
\frac{F}{2\ell^{[E_D:E_0]}}
\prod_{\substack{t\in\mathcal T_\mu\\t\ne0}}(\lambda_t-1)
\,m^{-2J-1}.
}
\tag{7.1}
$$


若已知所有非主 `κ_t≠1`，则无论其符号如何，(7.1) 的系数均非零。即使有 `κ_t=1`，只要 `η_t=-1`，对应差值仍趋于 `−2`，也不增加零因子的阶数。

这一步将差值辅助数真实降到了 `E_0`，导子中的 `Q^(J+1)` 因子已经通过相对范数消去。`E_0` 仍随 `m` 变化，且这里的常数仍依赖 `Q,J`；要完成总体范数反证，还需控制 `E_0` 其余嵌入以及参数联动的费用。

## 7. 有限审查样本

配套脚本将 `N=4,Q=5,J=1,q=(1),μ=1` 的全部 `20` 个相对标签逐项代入 (3.1)，并在实圆分商环中计算 `κ_t^25` 以精确判定是否为 `1`。数值只是显示其大小；是否等于 `1` 由精确有理系数判定。

该实际方向的体积严格非零，故这些样本验证的是无条件展开及常数分类，不能当作已知的零关系。
