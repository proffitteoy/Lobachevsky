# 完整奇素数尺度纤维：独立渐近审查与自然根的稳定签名

日期：2026-10-18。本文只记录已经核证的结论。依据 `route5-multisampling-fiber-constants.md` 的显式分块及常数，结合本目录 `ARBITRARY_SAMPLING_AND_ROOT_DIVISIBILITY_ZH.md` 的同域根和整除定理。尚在研究的“所有非主常数均不为 1”命题不作为本文任何步骤的输入。

## 1. 必须保留的素数尺度条件

一般层的准确体积项是

\[
-\frac{2Nmd}{\pi b_0 v^2}\Xi_{b_0v},
\qquad v=d/\gcd(d,t).
\]

仅由 \(Q\equiv1\pmod N\)、\(d=Q^j\)，不能对复合 \(Q\) 推出 \(v\equiv1\pmod N\)。例如 \(N=4,Q=9,d=9,t=3\) 给 \(v=3\equiv-1\pmod4\)。因此将整个纤维的主项统一写作 \(H_t\Xi_{b_0}\)，须限定 \(Q=\ell\) 为满足 \(\ell\equiv1\pmod N\) 的素数，或另加足够条件。

原稿已接受并修正此量词。以下一律使用奇素数 \(\ell\equiv1\pmod N\)。这正是同域整数 \(A_m=(V_m-1)/\ell\) 已经证明合法的版本。

## 2. 分块、常数及没有 log m 的独立核查

取固定奇数 \(d\)、\((d,NA_0)=1\)，固定 \(b_0\) 及 \(t\)，并令

\[
b=b_0+2Nm t,\quad
\tau_r=\frac{r-1/2}{d},\quad
R_{a,r}=[at(2r-1)]_d,\quad
\omega_{a,r}=R_{a,r}/d,\quad c_a=ab_0/N.
\]

将中点指标写作 \(k=dh+r\)，原正弦角度恰为

\[
\omega_{a,r}+c_a(h+\tau_r)/m
\]

加一个整数；绝对对数逐项一致。全部相位遍历 \(v\) 分之一相位各 \(g=\gcd(d,t)\) 次，完整正弦乘积公式因而给出上节准确体积项。

对内部根 \(\rho\)，Gamma 反射的准确常数是

\[
B_1(\tau)\log\frac{1-\rho}{\rho}
+\log|2\sin\pi(\tau-m\rho)|.
\]

加上移去该根后的光滑函数边界常数，恢复
\(B_1(\tau)(f(1)-f(0))\)，与被审稿的式 (3.1) 一致。

原点根恰发生在 \(v\mid2r-1\)，其偏移为完整的 \(g\) 点中点网格
\(\tau_h=(h-1/2)/g\)。这些块甚至可以直接重组为一条长度 \(gm\) 的中点和，所以它们的总对数奇点常数恰为 \(\frac12\log2\)，不可能残留 \(\log m\)。等价地，

\[
\sum_hB_1(\tau_h)=0,
\qquad
\frac g2\log(2\pi)-\sum_h\log\Gamma(\tau_h)=\frac12\log2.
\]

随后乘 \(2e_a\) 并求和，正好被 \(-S\log2\) 消掉。终点不能为根，因为这会推出 \(N\mid ab_0d\)，与各因子的互素条件矛盾。

因此被审稿中的 \(K_{d,t;b_0}(\mu)\) 确实是完整实际常数，不缺少 \(\log m\)、Gamma 常数或终点奇点项。常数一般不是 0，其指数一般不是 1。

## 3. 逆幂系数审查

一般移位 Euler–Maclaurin 在 \(m^{-k}\) 上的边界项为

\[
\frac{B_{k+1}(\tau)}{(k+1)!}
\left(f^{(k)}(1)-f^{(k)}(0)\right).
\]

\(r\leftrightarrow d+1-r\) 同时把 \(\tau\) 变为 \(1-\tau\)、相位变为其负数。下端点导数取得 \((-1)^k\)，Bernoulli 多项式取得 \((-1)^{k+1}\)，乘积为负，故配对消失。零相位的原点正则部分为偶函数；当 \(k\) 奇时导数为零，当 \(k\) 偶时完整中点网格的 Bernoulli 分布和为零。因此原点组也无遗漏下端点项。

余下终点项恰为

\[
\frac{2}{(k+1)!}\left(\frac{\pi b_0}{N}\right)^k
\sum_a a^{k+1}q_a\sum_{r=1}^d
B_{k+1}(\tau_r)\cot^{(k-1)}\!\left(\pi(\omega_{a,r}+c_a)\right).
\]

该式包括一般纤维中可能出现的偶次逆幂。只在主纤维等特殊对称情形，才恢复纯逆奇次展开。任意固定参数、固定展开阶的余项合法；本文不把其常数视为对增长的 \(\ell,J\) 一致。

## 4. 整个自然平方根纤维的符号沿剩余类稳定

固定 \(D=\ell^{J+1}\)、\(b_0\)，并沿合法的奇数剩余类

\[
m\equiv\mu\pmod{L},\qquad L=A_0b_0D
\]

趋于无穷。对任意固定合法 \(t\bmod D\)，定义

\[
\eta_{t,\mu}=\operatorname{sgn}\sigma_{b_0+2Nm t}(V_m).
\]

那么 \(\eta_{t,\mu}\in\{1,-1\}\) 与所选 \(m\) 无关，可以在该剩余类任意一个合法奇数 \(m_0\) 上精确计算。

**证明。** 单个中点乘积的符号指数为

\[
E_{a,b}(dm)=\frac{dm(b-1)}2+
\sum_{k=1}^{dm}\left\lfloor
\frac{ba(2k-1)}{2Ndm}\right\rfloor.
\]

令 \(q_{a,r}=\lfloor at(2r-1)/d\rfloor\)，将第二项分块。被略去的 \(2ath\) 为偶数，因此模 2 得

\[
\sum_k\left\lfloor\frac{ba(2k-1)}{2Ndm}\right\rfloor
\equiv m\sum_rq_{a,r}
+\sum_{r}\sum_{\rho\in\mathcal Z_{a,r}}
\bigl(m-1-\lfloor m\rho-\tau_r\rfloor\bigr)\pmod2.
\]

网格不撞根，所以计数身份没有端点等号歧义。若 \(m'-m\) 为 \(L\) 的倍数，则

\[
(m'-m)\rho
=N\frac{A_0}{a}\frac Dd\frac{m'-m}{L}(dh-R_{a,r})
\]

是偶整数；又 \(m,m'\) 都奇，所以 \(m'-m\) 偶。全部右侧计数的奇偶性因此不变。

最后，在 \(V_m\) 的加权乘积中，第一个相位项合为
\(SmC(\ell)(b-1)/2\)。\(C(\ell)\) 包含 \((\ell-1)(\ell^2-1)\)，被 16 整除，所以该项恒为偶数。证明完成。

由此，若原关系 \(\Xi_1=0\)，各实际根共轭的极限为

\[
\boxed{
\sigma_{1+2Nm t}(V_m)\longrightarrow
\lambda_t:=\eta_{t,\mu}\sqrt{\kappa_t},
}\tag{1}
\]

这里 \(\sqrt{\kappa_t}\) 只表示正实根，实际符号由 \(\eta_{t,\mu}\) 决定。不能从 \(V_m^2=U_m\) 省略该符号。

真实 \(N_{E_{J+1}/E_1}(V_m)=1\) 还要求每个对应 \(\ell\) 幂子纤维的 \(\lambda_t\) 之积为 1。这既包括绝对值，也包括符号。

## 5. 已经成立的真实相对差值范数定理

设 \(E_0=\mathbb Q(\zeta_{2Nm})^+\)、\(E_D=\mathbb Q(\zeta_{2NDm})^+\)，且 \(\ell\nmid2Nm\)。在主基准嵌入上，相对 Galois 群恰对应

\[
\mathcal T_\mu=
\{t\bmod D:\gcd(1+2N\mu t,D)=1\},\qquad
h=|\mathcal T_\mu|=\varphi(D).
\]

固定 \(N,q,\ell,J,\mu\)。若原关系 \(\Xi_1=0\)，则所有实际 \(U_m\) 共轭趋于有限正数 \(\kappa_t\)，因而所有实际 \(V_m-1\) 共轭均有界。主标签 \(t=0\) 则有

\[
V_m-1\sim\frac F2m^{-2J-1},\qquad F\ne0.
\]

所以不需要预先证明任何非主常数不为 1，就已经得到

\[
\boxed{
R_m:=N_{E_D/E_0}\left(\frac{V_m-1}{\ell}\right)
\in\mathcal O_{E_0}\setminus\{0\},
\qquad |R_m|=O_{N,q,\ell,J,\mu}(m^{-2J-1}).
}\tag{2}
\]

非零性在充分大的合法 \(m\) 下由主共轭的非零首项给出；所有共轭于是都非零。整性来自对同一个实际代数整数取范数。

如果进一步独立证明所有 \(t\ne0\) 满足 \(\lambda_t\ne1\)，则才可以强化为准确首项

\[
\boxed{
R_m\sim\frac{F}{2\ell^h}
\prod_{\substack{t\in\mathcal T_\mu\\t\ne0}}
(\lambda_t-1)\,m^{-2J-1}.
}\tag{3}
\]

若已有 \(\kappa_t\ne1\)，则无论根符号如何都有 \(\lambda_t\ne1\)。相反，\(\kappa_t=1\) 并不自动产生根的小因子；还须 \(\eta_{t,\mu}=+1\)。

式 (2) 是真实域下降，导子中的固定 \(D\) 因子已经消失。但 \(E_0\) 仍随 \(m\) 变化，且上界常数依赖 \(\ell,J\)。它没有证明整个有理整数范数小于 1。

## 6. 全纤维签名的整数核验

取 \(N=4,\ell=5,J=1,q=(1),\mu=1\)，则 \(D=25\)，相对标签为模 25 的全部 \(t\)，排除 \(t\equiv3\pmod5\)。在 \(m=1,51,101\) 上直接使用原始 floor 公式，20 个标签的全部符号完全一致。

负标签恰为

\[
\boxed{t\in\{5,7,9,10,15,17,20,24\}.}
\]

特别地，\(t\in\{0,5,10,15,20\}\) 的五元子纤维有一个正号、四个负号，符号乘积仍为 \(+1\)。其他三个五元子纤维的符号乘积也都为 \(+1\)。这与真实相对范数等于 1 完全一致，同时直接排除了将整条纤维的自然平方根视作正根的错误。

该例的实际体积非零。核验只检查精确符号及相对范数结构，没有把它代入假定零关系的渐近结论。
