# 直接截断 log：本原 Hermite 权重的统一整数格

相关：[截断 log 整数格](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)/[审定](PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md)、[angular primitive 首层](PRIMITIVE_ANGULAR_TOP_ZH.md)/[审定](PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md)、[t=0 条件性最终非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)/[审定](PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md)。

2026-09-30。已通过独立全参数审读，见 [PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md](PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md)。独立新稿，不修改已经审定的安全界和 full-grid 界。本稿更强：固定坏素数不再支付随 n 线性增长的额外指数。

## 1. 全参数系数分母定理

固定 $M\ge3,n\ge1$，令
\[
T=\operatorname{lcm}(M,2)\quad(\text{偶数}),\qquad
f=f_M,\quad R=\deg f.
\]
沿用唯一的本原 Hermite 插值多项式
\[
\deg P_n<R(2n+1)+2n,\quad P_n\equiv0\pmod f,
\]
\[
Q_n=1+XP_n-(4-X^2)P_n',\qquad
f^{2n}(X)(X^2-4)^n\mid Q_n.
\]
则
\[
\boxed{2T L_{2n}\,P_n\in\mathbb Z[X],\quad
2T L_{2n}\,Q_n\in\mathbb Z[X].}
\tag{1.1}
\]
同一个因子清掉 $Q_n(2x)$ 的齐次化 $F_n$ 在 $x,y$ **以及** $z=x+iy,w=x-iy$ 中的全部系数。

特别地，每个有理素数只需
\[
v_p(2T)+\lfloor\log_p(2n)\rfloor
\tag{1.2}
\]
的系数分母指数。没有判别式幂，没有 $T^{O(n)}$，也没有固定素数的阶乘赋值成本。

## 2. 显式临时多项式

定义
\[
\boxed{R_n(z)=-\frac zT\sum_{j=1}^{2n}
\frac{(-1)^{j+1}(z^T-1)^j}{j(z^2-1)}.}
\tag{2.1}
\]
因为 $T$ 为偶数，$z^T-1$ 被 $z^2-1$ 整除；所以 (2.1) 真是普通有理多项式，且
\[
T L_{2n}R_n(z)\in\mathbb Z[z].
\tag{2.2}
\]
这一步不需要为非本原节点指定零数据，也不需要 root lift 或 Fourier idempotent。额外节点资料最后可以由目标模取余丢掉。

取逆对称平均
\[
\widetilde R_n(z)=\frac{R_n(z)+R_n(z^{-1})}{2}.
\]
由于对称 Laurent 整多项式环等于 $\mathbb Z[z+z^{-1}]$，可唯一写成
\[
\widetilde R_n(z)=\widetilde P_n(X),\quad X=z+z^{-1},
\]
且 $2T L_{2n}\widetilde P_n\in\mathbb Z[X]$。这里只多一个因子2；$z^k+z^{-k}$ 在 $X$ 中的递推为首一整数递推，不额外产生2的幂。

## 3. 局部误差阶恰好满足原 jets

对任意 $\zeta^T=1$，在 $z=\zeta$ 处按常数项0展开形式 log：
\[
\frac1T\log(z^T)=\log(z/\zeta).
\]
截断至第 $2n$ 项的误差为 $O((z-\zeta)^{2n+1})$。所以若 $\zeta\ne\pm1$，
\[
R_n(z)=-\frac{\log(z/\zeta)}{z-z^{-1}}
 +O((z-\zeta)^{2n+1}).
\tag{3.1}
\]
右侧主项在 $X$ 坐标满足 $\mathcal D(P)=-1$，并在 $X_\zeta=\zeta+\zeta^{-1}$ 取值0。因为 $dX/dz\ne0$，它给全部所需 $2n+1$ 个内点 $X$-jets。

在 $\zeta=\pm1$，分母 $z-z^{-1}$ 一阶消失，故误差降为
\[
O((z-\zeta)^{2n}).
\tag{3.2}
\]
该主项在端点可去，分别取值 $-1/2,+1/2$，且展开正是安全稿的端点递推。由于
\[
X-2=(z-1)^2/z,\quad X+2=(z+1)^2/z,
\]
误差阶 (3.2) 恰好覆盖原本要求的 $n$ 个端点 $X$-jets。这里不需要额外的第 $n$ 个端点系数，因此不多付 $L_{2n+1}$。

取逆平均仍保持这些 jets：在对应逆节点，log 与分母同时变号，主项不变。最终两边都是 $X$ 的函数，端点误差确对应 $(X\mp2)^n$。

### 3.1 不依赖 log 支的纯代数交叉核验

在 $X=z+z^{-1}$ 下直接有
\[
\mathcal D(P)=z\frac d{dz}\bigl((z-z^{-1})P\bigr).
\]
令 $\ell_{2n}(y)=\sum_{j=1}^{2n}(-1)^{j+1}y^j/j$。则 $(1+y)\ell_{2n}'(y)=1-y^{2n}$，故未平均的 (2.1) 满足
\[
1+\mathcal D(R_n)=(z^T-1)^{2n}.
\]
取逆平均后，临时权重恰为
\[
\boxed{1+\mathcal D(\widetilde P_n)
=\tfrac12\bigl((z^T-1)^{2n}+(z^{-T}-1)^{2n}\bigr).}
\tag{3.3}
\]
它的 Laurent 常数项是1，在每个内部网格节点的消失阶为至少 $2n$，在 $X=\pm2$ 处为至少 $n$。而 $\widetilde P_n$ 在内点为0。这给原 jets 的另一条完全代数验证。

后续取余等于减去 $\mathcal D(\mathcal T_nH)$ 的 exact angular 项：在内点其消失阶至少 $2n$；在端点因 $4-X^2$ 自带一阶零，消失阶仍至少 $n$。所需条件因此保留。式 (3.3) 不宣称权重非负或其积分足够小。

## 4. 首一取余回原 degree

令
\[
\mathcal T_n(X)=f(X)^{2n+1}(X^2-4)^n\in\mathbb Z[X].
\]
将 $\widetilde P_n$ 对首一多项式 $\mathcal T_n$ 取余。余式保留全部原内点/端点 jets，次数小于 $R(2n+1)+2n$，故由唯一性正是 $P_n$。

首一除法不增加任何分母。因此 (1.1) 成立。$Q_n$ 只涉及整系数微分运算，亦被同一因子清除。最后
\[
F_n=\sum_jq_j(2x)^j(x^2+y^2)^{(d-j)/2}
=\sum_jq_j(z+w)^j(zw)^{(d-j)/2},
\]
没有另外的 $2^{-d}$。

临时 $z$-degree 可以达到 $2nT-1$；它不是最后积分权重的次数。最终仍有 $d=\deg Q_n\le R(2n+1)+2n$，不可再收临时次数的积分分母成本。

## 5. 完整简单极点余项的更小整数格

写 $d=2m$。由 $Q_n=W^nS_n$、$W=(4-X^2)f^2$ 及 $\deg S_n\le R$，有
\[
m=(R+1)n+O_M(1),\qquad m\ge2n.
\tag{5.1}
\]
本原权重的 period 系数为1，故完整代数项为
\[
A_{n,0,a}=-\sum_{j=0}^{m-1}\mu_j(X_a)+N_{n,a}.
\]
径向部分已由 $L_{2m}^2$ 清除。完整 paired decomposition 中 $(2-H_m-\log(2-X_a))P_n(X_a)=0$ 已先精确消去，所以非径向只剩一次弦积分。非径向 angular primitive 恰是 $P_n$，所以其全部 paired 频率系数由 $2T L_{2n}$ 清除；一次弦积分只再付 $L_{2m}$。因为 $L_{2n}\mid L_{2m}$，得到
\[
\boxed{2T L_{2m}^2A_{n,0,a}\in\mathcal O_K}
\tag{5.2}
\]
对全部本原 $a$ 和全部共轭同时成立。这里没有机械使用“系数分母乘整个径向分母”，因对角系数本来就是1。

若 $m<p\le2m$ 且 $p\nmid2T$，$P_n$ 在 $p$ 处整，所有非径向项至多一层 $p$；径向矩的 $2j+2$ 因子是偶数且小于 $2p$，也不被这个奇素数整除。因此该整个窗口可把指数2降为1。

定义
\[
E_m=\frac{L_{2m}^2}{\prod_{m<p\le2m,\ p\nmid2T}p}.
\]
则 $2T E_m$ 是同一对象的明确共同分母，且
\[
\log E_m\le3m+o(m).
\tag{5.3}
\]
对原域固定关系方向 $a_{n,0}(q)=-\sum q_a\nu_aA_{n,0,a}$，
\[
\boxed{\limsup_{n\to\infty}\frac1n\log N\mathfrak d(a_{n,0}(q))
\le3(R+1)[K:\mathbb Q].}
\tag{5.4}
\]
这仍是共同分母上界，不是所有素数实际赋值的等号。

## 6. 高极点的同一理想界

对 $0<t\le2n$，$2L_t$ 同时清除全部 Euler–Stokes 系数。完整边界多项式的系数由 $2T L_{2n}$ 清除，一次积分最多再乘 $L_{2m}$，同样整除 $2T L_{2m}^2$。因此
\[
\delta_{n,t}=4T L_tL_{2m}^2\alpha^t,
\quad\alpha=2-\zeta_M-\zeta_M^{-1}
\]
同时清掉全部 $A_{n,t,a}$，并清任意整数关系方向。

在第5节相同外侧窗口，$p>m\ge2n\ge t$，递推系数在 $p$ 处整、顶点元素也是单位，故完整高极点代数项仍至多单层 $p$。于是可进一步取
\[
\boxed{\delta'_{n,t}=4T L_tE_m\alpha^t.}
\tag{6.1}
\]
若 $t/n\to\kappa\in[0,2]$，有
\[
\boxed{\limsup\frac1n\log N\mathfrak d(a_{n,t}(q))
\le [K:\mathbb Q]\bigl(3(R+1)+\kappa\bigr)
+\kappa\log\Phi_M(1).}
\tag{6.2}
\]
全部几何顶点理想仍通过 $\alpha_a/\alpha$ 为单位来统一；没有扩大数域，也没有丢掉 $M$ 为素数幂时的顶点成本。

## 7. 与原正幂族的可比较收益及剩余问题

由本原根取负的轨道结构，
\[
R=\begin{cases}\varphi(M)/2,&4\mid M,\\\varphi(M),&4\nmid M.\end{cases}
\]
故 $R+1\le L=M/\gcd(M,2)$，除 $M$ 为奇素数、奇素数的2倍或 $M=4$ 外通常严格较小（这三类恰是等号类）。

已审正幂族简单极点按真实 period 系数归一化后的有限预算是 $3L[K:\mathbb Q]$；本原 Hermite 权重现在给 $3(R+1)[K:\mathbb Q]$。这是**相同原数域中、同一层面的有限预算**改善，未多付高阶全网格的 degree，也未隐藏固定坏素数指数。

但一般猜想仍未证明：本原权重可能变号，尚未建立与该更小预算匹配的实衰减。对指定嵌入假设 $\xi_q=0$ 的非零关系方向，$t=0$ 代数辅助数已由 [PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md) 证明最终非零；这里是同一个唯一 $P_n$，更强清分母格保留该结论，但不推广到所有 $t$。剩余是 signed primitive 的实衰减与同一真实分母、全部实嵌入的净量。正化会新增代数矩误差，不能把原 $H_L^{2n}$ 的正测度最大率排序直接移植。因此 (5.4)/(6.2) 不是净量结论。

[check_truncated_log.py](primitive-weight-qa/check_truncated_log.py)、[truncated_log_checks.json](primitive-weight-qa/truncated_log_checks.json) 自行精确核对21例“截断log取余=原唯一Hermite插值”及 (1.1)。无限参数证明是上文局部 jets 和首一取余，不依赖这些有限结果。
