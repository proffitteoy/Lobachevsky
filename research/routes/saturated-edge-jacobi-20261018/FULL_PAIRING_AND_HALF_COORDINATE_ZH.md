# 线路③：半周期与坐标 Jacobi 的合并，以及原完整局部核的精确配对

2026-10-18。本稿完成两项直接检验：在 N12 中把已证零 $\eta$ 修正与新坐标族合并，支付新增的真实 2 进费用；把原饱和商的全部边界源与完整局部核的配对准确化为截断 carry，并在原 $n=1$ 对象的 $\mathfrak P,\mathfrak P^2$ 上重算。

没有得到足量共同理想下界。后半部的非零剩项来自实际原矩阵，不是一般正定矩阵反例。

## 1. 原域内的合法半周期修正

令原方向为 $q=(q_1,q_5)$，原域仍为 $K=\mathbb Q(\sqrt3)$。沿用已证映射
$$
\widetilde q=
\bigl(-3(3q_1+q_5),\;4(5q_1+q_5),\;3(q_5-5q_1)\bigr)
\tag{1.1}
$$
到指标 $1,3,5$。记三项为 $A,B,C$。已有精确关系为
$$
10A+6B+2C=0,\qquad
\xi_{\widetilde q}=6\xi_q,\qquad
\eta_{\widetilde q}=0.
\tag{1.2}
$$
该映射在原两维方向上单射。这里使用已证明的分布恒等式，没有假定任何新的未知周期关系。

### 1.1 对尚可能成立的关系，三个新分量均非零

已知分布关系
$$
3\Lambda(\pi/12)+3\Lambda(5\pi/12)=4\Lambda(\pi/4).
$$
函数 $\log(2\sin t)$ 在 $[\pi/4,\pi/2]$ 严格递增，而末段 $[5\pi/12,\pi/2]$ 的长度恰为全段的三分之一。因此
$$
\Lambda(5\pi/12)>
\frac13\Lambda(\pi/4),
\qquad
0<\Lambda(\pi/12)<3\Lambda(5\pi/12).
\tag{1.3}
$$
所以非零原关系不可能具有 $q_5=-3q_1$ 或 $q_5=-5q_1$。$q_5=5q_1$ 又由两个原值的正性排除。于是任何尚可能成立的关系在 (1.1) 下都有 $ABC\ne0$，其约分后的真实分母统一为
$$
\widetilde D=(1+t^2)(1-t^2+t^4)=1+t^6,\qquad
\deg\widetilde D=6.
\tag{1.4}
$$
这不是给已被约掉的极点人为加回分母。

写 $G_{\widetilde q}=\widetilde R/\widetilde D$。选取新的合法 Bézout 多项式
$$
\widetilde R\widetilde S\equiv\widetilde\lambda
\pmod{\widetilde D},
\qquad \widetilde S=\widetilde S_0+c\widetilde D,
$$
使其在两个实嵌入上严格正。可取
$$
\deg\widetilde S=6,\qquad
\widetilde W=\widetilde D\widetilde S,\qquad
\deg\widetilde W=12.
\tag{1.5}
$$
这是针对新源重新选择的 $\widetilde S$。它既不是原 $q=(1,-2)$ 的 $S_0+3D$，也不是现行全方向规范在该原方向的 $S_0+12D$。

## 2. 与新坐标族准确合并

取
$$
t=xy,\qquad u=1-t,\qquad v=\frac{1-x}{1-t},
$$
$$
x=1-uv,\qquad y=\frac{1-u}{1-uv},\qquad
dx\,dy=\frac{u}{1-uv}\,du\,dv.
\tag{2.1}
$$
这是开单位方形之间的有理双射，不改变系数域。

对非负整数 $b,m$，在 $K[t]/(\widetilde D)$ 中定义
$$
\widetilde R_{b,m}
=\operatorname{rem}_{\widetilde D}
\bigl(\widetilde R\,t^{-b}(1-t)^{-m}\bigr).
$$
以有理多项式 $\widetilde R_{b,m}$ 本身定义密度
$$
\widetilde\rho_{b,m}
=
\frac{\widetilde R_{b,m}^{\,2}\widetilde S}{\widetilde D}
t^{2b}(1-t)^{2m}.
\tag{2.2}
$$
不乘任何额外的 $2^m$ 改变密度。准确有
$$
\widetilde R_{b,m}^{\,2}\widetilde S\,t^{2b}(1-t)^{2m}
\equiv \widetilde R^2\widetilde S
\equiv\widetilde\lambda\widetilde R
\pmod{\widetilde D}.
\tag{2.3}
$$
因而
$$
\widetilde\rho_{b,m}
=\widetilde\lambda G_{\widetilde q}+P_{b,m},
\qquad P_{b,m}\in K[t].
\tag{2.4}
$$
唯一未知关系仍是原 $\xi_q=0$。

采用半周期边界
$$
\mathcal B_{n,6}=(1,x^6,\ldots,x^{6n},y^6,\ldots,y^{6n})
$$
以及内部
$$
\frac{\widetilde D}{\widetilde R_{b,m}}\,
x\,u^iv^j,
\qquad 0\le i<d_u,\quad 0\le j<d_v,\quad m\ge d_v-1.
\tag{2.5}
$$
指数 $x^1$ 是合法的最小选择，不需要 $x^3$ 或 $x^6$。

交叉与内部矩在原 $x,y$ 坐标下都仍是多项式积分。例如交叉密度的多项式部分为
$$
\widetilde R_{b,m}\widetilde S\,t^{2b}
x\,(1-t)^{2m+i-j}(1-x)^j B_\ell(x,y),
$$
内部两列的乘积则含
$$
\widetilde W\,t^{2b}x^2
(1-t)^{2m+i+k-j-l}(1-x)^{j+l}.
\tag{2.6}
$$
条件 $m\ge d_v-1$ 确保这里的指数非负。

在 $u,v$ 坐标中，内部参考权正好为
$$
u^{2m+1}(1-u)^{2b}\,du\,dv,
$$
而固定乘法多项式为
$$
\widetilde P(u,v)
=\widetilde W(1-u)(1-uv).
\tag{2.7}
$$
它的两个次数为 $(13,1)$。原未作半周期修正的 $w=8$ 坐标族在同样 $x^1$ 选择下为 $(9,1)$。参考是实际的一维 Jacobi 与 Legendre 张量，其整逆可直接使用已证两参数 Jacobi 公式。

### 2.1 非零性与其他嵌入

内部列在 $x,y$ 中可能有 $(1-xy)$ 的负幂。若存在列关系，乘上 $(1-xy)^{d_v-1}\widetilde R_{b,m}$ 即可清掉这些分母。由于
$$
\gcd(\widetilde D,1-t)
=\gcd(\widetilde D,\widetilde R_{b,m})=1,
$$
仍得 $\widetilde D\mid B_0$。在 $xy=\zeta$、$\zeta^6=-1$ 上，边界化为
$$
a_0+\sum_{j=1}^n a_jx^{6j}
+\sum_{j=1}^n(-1)^jb_jx^{-6j}.
$$
各 Laurent 幂不同，故所有边界系数为零；有理坐标的单射性再给内部系数全零。正权在开方形除有限零集外为正，故关系下的 Schur 商严格正。

只在指定嵌入使用 $\xi_{\widetilde q}=6\xi_q=0$ 和已知 $\eta_{\widetilde q}=0$。其他嵌入保留
$$
\widetilde\lambda\xi_{\widetilde q,\sigma}C_\xi
+\widetilde\lambda\eta_{\widetilde q,\sigma}C_\eta.
\tag{2.8}
$$
$\eta$ 的指定零值不能传播到另一嵌入。

两个系数矩阵的算子范数都可取与 $n$ 无关的上界。对 $C_\eta$，同轴块是
$(H-JHJ)/6$，其中 $H_{ij}=1/(i+j)$、$J_{ii}=(-1)^i$；异轴块是离散 Hilbert 矩阵 $T_{ij}=1/(i-j)$ 与 $J$ 的交换子除以 $6$。Hilbert 矩阵用权 $i^{-1/2}$ 的 Schur 检验得范数不超过 $\pi$，离散 Hilbert 矩阵则是 Fourier 乘子 $i(\theta-\pi)$ 的有限压缩，范数也不超过 $\pi$。常数列只增添平方可和的 $1/i$ 向量。因此 $\|C_\eta\|=O(1)$，而 $\|C_\xi\|=1$。

## 3. 新增的真实 2 进费用

旧 $\Phi_{12}=1-t^2+t^4$ 满足 $D(1)=1$，新分母却满足
$$
\widetilde D(1)=2.
$$
在 $\mathbb Z[t]/(1+t^6)$ 中，
$$
t^{-1}=-t^5,\qquad
(1-t)^{-1}=\frac{1+t+\cdots+t^5}{2}.
\tag{3.1}
$$
更精确的全阶清整来自
$$
\boxed{
2(1-t)^{-2}=-2-t+t^3+2t^4+3t^5
\pmod{1+t^6}.
}
\tag{3.2}
$$
令 $k_m=\lceil m/2\rceil$。偶数次用 (3.2) 的幂，奇数次再乘 (3.1)，得到
$$
2^{k_m}\widetilde R_{b,m}\in\mathcal O_K[t].
\tag{3.3}
$$
无需粗略使用 $2^m$。

这不是纯属某种清整方法的假象。模 $\Phi_4=t^2+1$ 有
$$
\widetilde R\equiv 6B,\qquad
\widetilde R_{b,m}\equiv
6B\,t^{-b}(1-t)^{-m}.
\tag{3.4}
$$
在 $t^2=-1$ 中，
$$
(1-t)^{-2j}=\frac{t^j}{2^j},
\qquad
(1-t)^{-(2j+1)}
=\frac{t^j(1+t)}{2^{j+1}}.
\tag{3.5}
$$
由 $B\ne0$，该单首余式映射显示 $\widetilde R_{b,m}$ 的 2 进系数分母至少为
$$
2^{\max(0,k_m-\nu_2(6B))}
$$
所对应的理想；(3.3) 给同一线性斜率的上界。在固定方向上常数 $\nu_2(6B)$ 只影响低阶费用。

$2^{2k_m}$ 可清掉密度的多项式有限部分 $P_{b,m}$ 的全部系数分母。理由是 (2.3) 的差可被单首 $\widetilde D$ 整除，先清分子系数再作单首除法不会增加分母。

以上因子只用于实际矩阵的清整，不改变 (2.2) 的密度、$\widetilde\lambda$ 或任何共轭周期系数。

## 4. 指定率与同一参数下的完整源费用

### 4.1 最近极点没有改善

新极点比原 $\Phi_{12}$ 多了 $\pm i$，最近的 $\exp(\pm i\pi/6)$ 没有被删除。因此两个嵌入都仍有
$$
\delta=\min_{\widetilde D(\zeta)=0}|1-\zeta|
=\sqrt{2-\sqrt3}.
\tag{4.1}
$$
固定根插值给
$$
\|\sigma\widetilde R_{b,m}\|_{[0,1]}
\le C_{q,\sigma}\delta^{-m}.
\tag{4.2}
$$
根上的 $\zeta^{-b}$ 模长为一；这里已经计入变动分子的全部实高度。

对于
$$
b=m=d_u=d_v=n,\qquad c=1,
\tag{4.3}
$$
有
$$
\|\sigma\widetilde\rho_{n,n}\|_\infty
\le C_{q,\sigma}\delta^{-2n}16^{-n}
=C_{q,\sigma}e^{-2gn},
\quad
g=2\log2+\log\delta>0.
$$
由 (2.8) 的统一范数界，其他嵌入仍仅付 $\exp(O_q(n))$。指定嵌入保留完整边界 Gram 行列式后，同一个商的保证率是
$$
\boxed{
C_0=4g+4\log2
=12\log2-2\log(2+\sqrt3)
=5.6838503729\ldots .
}
\tag{4.4}
$$
它与原 $12$-步坐标族的同一参数率相同。

这个结论也不只是忽略了保留 $t^{\kappa n}$ 的可能改进。固定 (4.3)，其相应保证为
$$
C_h(\kappa)
=2F(2-\kappa,2)+4\log\delta+\mathcal J(\kappa/h),
\quad 0\le\kappa\le2.
$$
这里 $F$ 与 $\mathcal J$ 采用坐标稿和边界行列式稿的定义。对 $\kappa<2$，
$$
C_h'(\kappa)
=-2\log\frac{4-\kappa}{2-\kappa}
+\frac1h\mathcal J'(\kappa/h)
\le-2\log2+\frac{4\log2}{h}<0
$$
当 $h=6$ 或 $12$ 时成立；用到了 $\mathcal J'$ 递减及 $\mathcal J'(0)=4\log2$。所以在这一固定参数族内，$\kappa=0$ 已给最大的所写保证，半周期没有额外解析增益。

### 4.2 全部源行列的明确清整

以下给出具体充分清整，不把新 2 进费用留作未定符号。设
$\mathcal L(T)=\operatorname{lcm}(1,\ldots,\lceil T\rceil)$，
$k=\lceil n/2\rceil$。常数 cutoff 统一取只依赖新固定数据的一个整数；固定系数分母纳入 $c_q$。

对第 $\ell$ 个 $x^6$ 轴或 $y^6$ 轴源，取
$$
c_\ell
=2^k c_q
\mathcal L(5n+6\ell+O_q(1))
\mathcal L(5n+O_q(1)).
\tag{4.5}
$$
它清掉原交叉矩以及整 Jacobi 逆作用后的源列。对 $x$ 侧，若
$$
6\ell+\deg(\widetilde R_{n,n}\widetilde S)<n,\qquad 6\ell<n,
$$
则参考源已是内部多项式，可把 (4.5) 的两个 LCM 因子换为 $1$。仍保留 $2^k c_q$，因为多项式系数本身存在 (3.3) 的分母。这样的源有 $n/6+O_q(1)$ 个。不能把这项减免复制到通常为有理函数的 $y$ 侧源。

顶部第 $\ell$ 行可取
$$
a_\ell
=2^kc_q
\mathcal L(10n+6\ell+O_q(1))
\mathcal L(4n+\max(n,6\ell)+O_q(1)).
\tag{4.6}
$$
这里使用了整个矩阵的真实清整：顶部边界块的系数分母为 $2^{2k}$，每个边界列已在 (4.5) 中乘 $2^k$，顶部再乘 $2^k$ 即可；上侧交叉块本来只需 $2^k$。无需在顶部重复支付完整 $2^{2k}$。两个 LCM 覆盖多项式 $P_{n,n}$ 产生的两个矩分母、上侧交叉矩，以及原周期的全部有限移位。后一项的核查使用
$$
\frac{(1+t^6)\widetilde R}{\widetilde D}=\widetilde R,
$$
从 $t^6\equiv-1$ 作有限交错几何和。非对角项的指数差除去固定因子 $6$ 后不超过 $2n$，由较小 LCM 清掉；对角移位产生的平方矩分母在两个 LCM 中各有一份。新的 $\eta$ 项在形成代数有限部分时已经明确移除，并未遗留超出 $K$ 的条目。

沿用坐标 Jacobi 稿对实际 $(13,1)$ 宽度的内部清整矩阵 $T$。令 $H$ 为该稿的参考矩阵、$Q=H^{-1}G$，并取
$$
U=\det(QT),\qquad
V=\det\left[
\operatorname{diag}(A_{\rm top},H^{-1})A^0
\operatorname{diag}(C_{\rm src},T)\right],
$$
$$
\Gamma=\det A_{\rm top}\det C_{\rm src}.
$$
则 $U,V\in\mathcal O_K$，且
$$
\boxed{
b=\frac{V}{\Gamma U},\qquad
\mathfrak d(b)=(\Gamma U)(V,\Gamma U)^{-1}.
}
\tag{4.7}
$$
这保留所有源、全部有限处与同一个完整标量共同理想。

### 4.3 完整充分费用的二次系数

两个实嵌入的顶部 LCM 费用为
$$
4\int_0^1(10+6t+4+\max(1,6t))\,dt=\frac{241}{3}.
$$
源 LCM 费用为
$$
4\int_0^1(10+6t)\,dt
-2\int_0^{1/6}(10+6t)\,dt
=\frac{97}{2}.
$$
新增的 $2$ 幂不能漏掉，也不应重复收费：顶部每行和源每列各乘 $2^k$，共 $s=2n+1$ 行列。因此
$$
\frac{\log N(2^{2ks})}{n^2}\longrightarrow4\log2.
$$
于是完整边界费用为
$$
\frac{773}{6}+4\log2.
\tag{4.8}
$$

内部的真实 Jacobi 列清整给
$$
\lim\frac{\log N(\det T)}{n^2}
=2\{13F(1,5)+2\log2\}.
$$
取任何明定的上界
$$
C_\sigma\ge \sup_{[0,1]}\sigma\widetilde W,\qquad C_\sigma\ge1;
$$
例如可用 $1+\sum_\nu|\sigma\widetilde W_\nu|$。从 $G_\sigma\le C_\sigma H$ 得
$$
\log|N\det Q|\le n^2\sum_\sigma\log C_\sigma.
$$
没有在有角点零值的 $\widetilde P$ 上假定统一正下界或移动 Szegő 渐近。

综合所得合法充分系数为
$$
\boxed{
A_{\rm half,coord}
=\frac{773}{6}
+26F(1,5)+8\log2
+\sum_\sigma\log C_\sigma .
}
\tag{4.9}
$$
它已包含真实 2 进增长、全部源及内部新素数的所写上界；没有使用共同理想抵扣。仅第一项 $773/6$ 就大于 $128$，而 (4.4) 小于 $12$。所以这一组完整核算的半周期组合仍不能闭合范数。

这不等于它的全部费用一定比旧坐标族更高：半周期确实降低显示矩指数与一部分源费用，而新 $D,S$、内部宽度和 2 进费用也实际变化。能够严格判断的是：既有 supremum 与边界行列式率没有提高，新费用不能忽略，所写完整证书仍为正。不能把该判断改写成真实分母的下界。


### 4.4 顶部与已清源列共享后的最终改进

保留 (4.5) 的全部源列因子，包括免费 $x$ 源上的真实 $2^k$，则顶部 (4.6) 可进一步改为

$$
a_\ell^{\rm sh}
=2^k c_q
\mathcal L(10n+6\ell+O_q(1))
\mathcal L(5n+O_q(1)).
\tag{4.10}
$$

这是对同一个完整左右清整矩阵的改进。异轴矩的行侧分母由顶部高 LCM 支付，非免费源的列侧分母由该源已有的高 LCM 支付。若源免费，其 $6\ell\le n+O_q(1)$，列侧分母由顶部低 LCM 支付。同轴矩和上侧交叉矩仍由顶部两个 LCM 清掉。对角周期的平方分母必须逐份支付：非免费列用顶部高与源高，免费列用顶部高与低。共享素数的重复赋值由两个真实乘数相加支付，没有换成一个不够大的 LCM。

系数分母仍由行 $2^k$ 与列 $2^k$ 共同清掉，因此 (4.7) 继续准确成立，额外 $2$ 幂费仍为 $4\log2$。顶部 LCM 费现在为

$$
4\int_0^1(10+6t+5)\,dt=72,
$$

源费保持 $97/2$，边界 LCM 总费降为 $241/2$。最终合法充分系数为

$$
\boxed{
A_{\rm half,coord}^{\rm sh}
=\frac{241}{2}
+26F(1,5)+8\log2
+\sum_\sigma\log C_\sigma.
}
\tag{4.11}
$$

式 (4.9) 保留为先前独立顶部清整的合法比较。这次共享没有更换辅助数，也没有增加解析率；仅新的第一项 $241/2=120.5$ 已超过 (4.4)，故当前完整证书仍不闭合。此结论仍然不是实际标量分母的下界。

## 5. 原完整局部核的 carry 配对恒等式

以下恢复原固定矩形饱和商，不再使用上述新半周期对象。

设
$$
V=K[x,y]_{\deg_x,\deg_y<d},\qquad P=P_V,\qquad
H=G_1,\qquad M_A=P\mu_A|_V.
$$
保留原 $R,D,S,W=DS$、原边界列 $B$，且 $RB,RSB\in V$。定义
$$
Q=M_{DS},\quad f=RB,\quad F=M_Sf=RSB,\quad
E=P\mu_D(1-P)\mu_S|_V.
\tag{5.1}
$$
实际压缩乘法满足
$$
Q=M_DM_S+E.
\tag{5.2}
$$
这是已知截断缺陷公式的此顺序版本。下面是它对全部原源、完整局部核的准确推论。

### 5.1 不作任何分母省略的全阶等式

各 $M_A$ 都关于 $H$ 自伴。故
$$
F^{\mathsf T}H=f^{\mathsf T}HM_S.
$$
置 $\delta_D=\det M_D$。由伴随矩阵恒等式，
$$
\boxed{
\delta_D F^{\mathsf T}H
=f^{\mathsf T}H\operatorname{adj}(M_D)Q
-f^{\mathsf T}H\operatorname{adj}(M_D)E.
}
\tag{5.3}
$$
这是特征零的整式矩阵恒等式，因此在所有条目合法整化后、每一个素理想和每一层商环中均成立。

在 $p>2d+\deg D+\deg S-1$ 且 $\delta_D$ 为局部单位的地方，$H,M_D,M_S,Q,E$ 都是合法局部整矩阵，$M_D^{-1}$ 也局部整。对任意 $v$ 满足
$$
Qv=0\pmod{\mathfrak P^h},
$$
全部原边界源准确给出
$$
\boxed{
F^{\mathsf T}Hv
=-f^{\mathsf T}HM_D^{-1}Ev
\pmod{\mathfrak P^h}.
}
\tag{5.4}
$$
这里没有要求 $M_Sv=0$，也没有将完整核替换成一个充分不可见子模。全部 $2n+1$ 个输出条件都已保留。

若把 $Ev$ 删去，将错误地推出原边界对整个局部核不可见。式 (5.4) 给出了这个企图的确切剩余项。

### 5.2 直接保留完整标量共同理想

令
$$
U_D=M_D^{-1}f.
$$
原未归一化的完整有限矩阵为
$$
\mathcal A=
\begin{pmatrix}
A_B&F^{\mathsf T}H\\
HF&HQ
\end{pmatrix}.
$$
在 $\delta_D$ 为局部单位的地方，同时对边界作内部剪切，即按矩阵
$$
\begin{pmatrix}I&0\\-U_D&I\end{pmatrix}
$$
作合同变换，得到
$$
\mathcal A'=
\begin{pmatrix}
A_B'&-U_D^{\mathsf T}HE\\
-E^{\mathsf T}HU_D&HQ
\end{pmatrix},
\tag{5.5}
$$
其中
$$
A_B'
=A_B-F^{\mathsf T}HU_D-U_D^{\mathsf T}HF
+U_D^{\mathsf T}HQU_D.
\tag{5.6}
$$
该变换的行列式为 $1$，在局部整数环上可逆。因而它完整保持原分子、内部分母以及两者的标量共同理想。新的上边界块 (5.6) 也必须保留，不能只研究 (5.4) 的不可见模。

这给出了实际全阶消去身份：直接的 $D$ 通道被消去，全部原边界耦合转移到真实 carry $E$，没有虚增任何共同因子。

在 $\delta_D$ 非单位的地方，不能免费使用这次剪切，必须回到 (5.3)，或者完整支付 $M_D^{-1}$ 的分母。全局新增的 determinant $\det M_D$ 也不能重复当成原共同理想的抵扣。该公式目前没有给出这些移动素理想的充分总质量。

## 6. 原 $n=1$ 的实际素理想与平方层重算

本节严格采用旧固定对象
$$
N=12,\quad q=(1,-2),\quad n=1,\quad d=19,
$$
$$
R=-1+3\sqrt3\,t-t^2,\qquad D=1-t^2+t^4,
$$
$$
S=5+3\sqrt3\,t-4t^2-3\sqrt3\,t^3+3t^4=S_0+3D.
\tag{6.1}
$$
不把此计算移用于 $S_0+12D$ 的全方向规范。

取
$$
\mathfrak P=(3121,\sqrt3-2421).
$$
完整 $361\times361$ 的 $G_W$ 模 $\mathfrak P$ 秩为 $360$，且
$$
\det M_D\equiv2559\ne0\pmod{3121}.
$$
对脚本标准化的完整核向量 $v_0$，边界顺序为 $(1,x^{12},y^{12})$，得到
$$
F^{\mathsf T}Hv_0
\equiv(438,3076,3076)
\equiv-U_D^{\mathsf T}HEv_0
\pmod{3121}.
\tag{6.2}
$$
三项并不全零。

这里的 $Ev_0$ 独立通过真实尾多项式计算：
$$
\tau=S v_0-P(Sv_0),\qquad Ev_0=P(D\tau).
$$
程序没有通过把 (5.2) 右侧定义为剩项来伪造这次核对。它还对全部 $3\times361$ 源行检验 (5.3) 的单位形式，并保留全部原边界条件。

在平方层，Hensel 根为
$$
\sqrt3\equiv1968651\pmod{9740641},\qquad
9740641=3121^2.
$$
程序独立重建所有实际矩阵及 $M_D^{-1}f$，得到
$$
\det M_D\equiv3476232\pmod{9740641},
$$
并核对完整源行恒等式。另取真实平方层核向量
$$
v_2=3121\,\widehat v_0\pmod{3121^2},
$$
则直接有 $Qv_2=0$，且
$$
F^{\mathsf T}Hv_2
\equiv(1366998,9600196,9600196)
\pmod{9740641}.
\tag{6.3}
$$
它恰为 (6.2) 的 $3121$ 倍，仍非零。

**平方层范围必须区分。** 全部源行矩阵恒等式确实是在 $\mathfrak P^2$ 上重建并核对的；所用核向量 $v_2$ 则是残差核向量一个提升的 $p$ 倍，其模 $\mathfrak P$ 约化为零。它不是 $v_0$ 的 primitive kernel lift，不证明第二个正 Smith 层，也没有从模 $\mathfrak P$ 的核维数猜高层长度。

这次直接尝试的结论是：原完整边界可见性确实由 (5.4) 的 carry 剩项承载；在实际原素理想上它非零，不能消去。完整标量共同理想仍须在 (5.5)–(5.6) 保留的边界块与 carry 配对之间证明额外约消。

## 7. 文件、依赖与来源

- check_full_boundary_pairing.py：使用 Python、NumPy 和原包中的 rank_null 消元函数。其外部本地依赖为 ../saturated-carry-20261018/check_actual_local.py；不读取或使用原包的预计算核向量。
- full_boundary_pairing_checks.json：上述两个模数的完整结果和核向量类型标记。
- check_half_coordinate.py、half_coordinate_checks.json：用 Python 标准库 fractions 验证 (3.1)–(3.2)、移动余式的原模同余、N12 样本的真实二次幂系数分母。不借助浮点数判定整性。

构造来源是本地已审阅的 HALF_PERIOD_ZH.md、CROSS_AND_COORDINATE_JACOBI_ZH.md §§11–15，以及 BOUNDARY_DETERMINANT_ZH.md。原固定对象和压缩缺陷身份见冻结版本 [mellin-constructions](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/mellin-constructions.md) 的 saturated-compression-defect 段及其引用。半周期分布与完整 $\xi,\eta$ 型沿用该项目既有 half-step 原稿；本稿没有将这些既有身份重新宣称为新定理。

最后的数学状态没有改变：完成了所列合法合并和完整局部核消去检验，得到了精确的非零剩项；尚未证明足量的真实共同理想抵扣，尚未证明 Milnor 猜想 B。
