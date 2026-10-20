# 路线七继续推进：实际 Wronskian 阶数、完整分母与关系专属反号返回

日期：2026-10-18。接续同目录 GENERAL_N_SOURCE_ZH.md 与 GLOBAL_DISK_AND_WRONSKIAN_ZH.md 的同一归一化。仓库同一提交的 EXACT_WRONSKIAN_DIFFERENTIAL_ORDER_ZH.md 与 FULL_PERIOD_PV_AND_WRONSKIAN_INDEPENDENCE_ZH.md 已有 \(N=12\) 二次幂族的阶数公式与 full translation kernel；本文不把这些特例公式重复声明为新发现。本稿贡献是对一般 \(N\)、任意非零原关系整数方向给出源类注入的统一证明、实际自然微分基的完整全素数阵列，以及完整 PV 场内旧图单值 holonomic 有理元的分类、实际混合分母下界和全部尖点共轭的固定域定理。最后给出覆盖全部原始分母的关系专属反号返回、真实 moving 族和带符号积分身份。全程不将阶数上界冒充等号，也不预先假定原关系是否成立。

本文未得到 Milnor 猜想 B 的无条件证明。后文区分一个经过验收的自然函数基、它的指定分母阵列、真正最小分母，以及不同解析地图。

## 1. 记号

令 \(K=\mathbb Q(\zeta_N+\zeta_N^{-1})\)，令 \(U=U_c\not\equiv0\) 为原关系编码产生的奇周期整序列。取不同正整数 \(d_0<\cdots<d_{r-1}\)，定义

\[
g_j(\tau)=\sum_{m\ge1}\frac{U(m)q^{d_jm}}{m^2(1+q^{d_jm})},\qquad
x=\lambda(2\tau)/16,\quad F=\vartheta_3(2\tau)^2,\quad
s=x(1-16x),\quad D=q\frac d{dq},\quad\theta=x\frac d{dx}.
\]

设 \(H_j=Fg_j\)，\(S_j=D^2g_j/F^3\)。既有证明给出

\[
Dx=sF^2,\qquad
\mathcal L=s\partial_x^2+s'\partial_x-4,\qquad
\mathcal LH_j=S_j/s.
\]

所有 \(S_j\in x\mathcal O_K[[x]]\) 都是共同等级
\(M=\operatorname{lcm}(4,2Nd_0,\ldots,2Nd_{r-1})\)
上的代数函数。令

\[
E=K(x)(S_0,\ldots,S_{r-1}),\qquad \nu=[E:K(x)].
\]

这是 \(K((x))\) 内的有限代数微分扩张；特征零使导数自动保持 \(E\)。次数满足既有上界 \(\nu\le\mu(M)\)。可从 \(S_j\) 的单项式中选取包含 \(1\) 的 \(K(x)\) 基 \(e_1,\ldots,e_\nu\)。每个 \(e_\alpha\in\mathcal O_K[[x]]\)，在上半平面全纯，在目标尖点至多有有限阶极点。

记

\[
B_{ij}=sW_x(H_i,H_j),\qquad
B_r=s^{r(r-1)/2}W_x(H_0,\ldots,H_{r-1}).
\]

## 2. 任意阶外 Wronskian 落在双周期 Wronskian 模中

### 定理 2.1：精确行消去

对 \(r\ge2\)，令 \(k=r-2\)。对 \(i<j\)，以原順序保留所有下标不等于 \(i,j\) 的源，定义

\[
C_{ij}=s^{k(k-1)/2}W_x(S_\ell:\ell\ne i,j)
=(1-16x)^{k(k-1)/2}
\det(\theta^a S_\ell)_{0\le a<k,\,\ell\ne i,j}.
\]

当 \(k=0\) 时空行列式为 \(1\)。则

\[
\boxed{B_r=\sum_{0\le i<j<r}(-1)^{i+j+1}C_{ij}B_{ij}.}
\]

所有 \(C_{ij}\in E\cap\mathcal O_K[[x]]\)。

**证明。** 用单首项算子
\(L_0=\mathcal L/s=\partial_x^2+(s'/s)\partial_x-4/s\)
对原 Wronskian 作三角行变换。头两行仍为 \(H_j,H_j'\)，后续第 \(a+2\) 行变为

\[
\partial_x^a(L_0H_j)=\partial_x^a(S_j/s^2),\qquad 0\le a<r-2.
\]

每一步最高导数系数为 \(1\)，行列式不变。沿头两行展开，出现 \(W(H_i,H_j)\) 乘其余 \(k\) 个函数 \(S_\ell/s^2\) 的 Wronskian。共同 gauge 给
\(W(S_\ell/s^2)=s^{-2k}W(S_\ell)\)。
外面的 \(s^{r(r-1)/2}\)、\(B_{ij}=sW(H_i,H_j)\) 以及 gauge 合并，剩余指数为
\(r(r-1)/2-1-2(r-2)=(r-2)(r-3)/2\)。
这给所述公式。又因为
\(x^{k(k-1)/2}W_x(S_\ell)=\det(\theta^aS_\ell)\)，整性成立。证毕。

例如
\[
B_3=S_2B_{01}-S_1B_{02}+S_0B_{12}.
\]

增加外 Wronskian 列数没有增加其对实际 \(H_j,H_j'\) 的多项式次数；这些式子始终至多二次。

### 定理 2.2：双周期函数只有一个积分层

共同方程给

\[
\boxed{\theta B_{ij}=\frac{H_iS_j-H_jS_i}{1-16x}.}
\]

确实，\(W'=-(s'/s)W+(H_iS_j-H_jS_i)/s^2\)，乘以 \(s\) 后即得。因此 \(B_{ij}\) 的每个正阶 \(\theta\) 导数均进入代数系数的线性 \(H_j,\theta H_j\) 模，没有新二次层产生。

## 3. 非零模源的 Eichler 类注入

本节证明实际独立性所需的群论事实，避免把不同 Taylor 首项误当作函数域独立性。

令 \(\Gamma=\Gamma_1(M)\)，亦可取其任意有限指标子群。\(F\) 在 \(\Gamma\) 上为无字符权一形式，\(D^2g_j\) 为全纯权三形式。Bol 恒等式给

\[
p_j(\gamma)(\tau)
=(c\tau+d)g_j(\gamma\tau)-g_j(\tau)
\in\mathbb C\tau+\mathbb C,\quad
\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\Gamma.
\]

这些 \(p_j\) 是标准二维表示中的一余圈。

### 引理 3.1

类 \([p_0],\ldots,[p_{r-1}]\) 在
\(H^1(\Gamma,\mathbb C\tau+\mathbb C)\) 中线性无关。

**证明。** 若 \(\sum_j\alpha_jp_j\) 是余边界，则有一次多项式 \(P\)，使
\[
b(\tau)=\sum_j\alpha_jg_j(\tau)-P(\tau)
\]
是权 \(-1\) 的模形式。它在上半平面全纯，且
\(D^2b=\sum_j\alpha_jD^2g_j\) 在所有尖点全纯。

在任意尖点取变换 \(b|_{-1}\gamma\)。模性使它对该尖点宽度周期，在穿孔 cusp 圆盘上有 Laurent 展开。Bol 恒等式说明展开的二阶 \(z\) 导数没有负次数；每个非零 Fourier 次数二阶求导后仍非零，所以原展开没有负次数。于是 \(b\) 在所有尖点全纯。

权 \(-1\) 全纯模形式只能为零。直接证明：\(y^{-1/2}|b(\tau)|\) 模不变且在尖点趋零；若 \(b\ne0\)，它在内部正值处取正最大值，而远离零点
\[
\Delta\log(y^{-1/2}|b|)=\frac1{2y^2}>0,
\]
与最大值原理矛盾。

所以 \(\sum_j\alpha_jD^2g_j=0\)。令 \(m_*=\min\{m:U(m)\ne0\}\)。各 \(D^2g_j\) 的首阶为 \(m_*d_j\)，首系数非零，次数不同。依首阶逐个消去，得全部 \(\alpha_j=0\)。证毕。

本引理对任意有限指标子群同样成立，不能通过有限代数覆盖让这些非零类整体消失。

## 4. 联合单值化含全部独立平移

记 \(G=\tau F\)，则 \(sW_x(F,G)=1/(2\pi i)\)。在固定所有 \(E\) 元素的有限指标子群上，联合单值化具有形式
\[
(F,G)\longmapsto(F,G)A,\qquad
H_j\longmapsto H_j+a_jF+b_jG,\qquad A\in\mathrm{SL}_2(\mathbb C).
\]

相应单值化群的 Zariski 闭包含全部独立平移
\[
\boxed{H_j\longmapsto H_j+a_jF+b_jG,\qquad
(a_j,b_j)\in\mathbb C^2,\quad 0\le j<r.}
\]
各参数可以独立任取。这里是在 Zariski 闭中的群作用，不声称每个任意复参数均由一个整数路径字实现。

**证明。** 齐次部分来自有限指标模群，其 Zariski 闭为 \(\mathrm{SL}_2\)。联合闭群位于
\((\mathbb C^2)^r\rtimes\mathrm{SL}_2\)。
它与加法正规子群的交是一个向量子空间，对 \(\mathrm{SL}_2\) 不变，故形如 \(W\otimes\mathbb C^2\)，\(W\subseteq\mathbb C^r\)。

若 \(W\ne\mathbb C^r\)，取非零线性泛函 \(\alpha\) 消去 \(W\)。投影到
\(\mathbb C^2\rtimes\mathrm{SL}_2\) 后，其加法核为零，得到与 \(\mathrm{SL}_2\) 同构的闭子群，其图是一条代数一余圈。该余圈是余边界：相应仿射作用在紧群 \(\mathrm{SU}_2\) 上对原点轨道作 Haar 平均，得到固定点；\(\mathrm{SU}_2\) 的 Zariski 稠密性把固定点推广到 \(\mathrm{SL}_2\)。于是 \(\sum_j\alpha_jp_j\) 是余边界，与引理 3.1 矛盾。因此 \(W=\mathbb C^r\)。证毕。

这里用到的表示论事实可逐矩阵核对：对标准 \(\mathrm{SL}_2\) 稳定的 \(r\times2\) 矩阵子空间，等于公共行系数空间张量标准二维空间。加法群在特征零没有非平凡有限代数子群。

## 5. 实际独立的完整自然微分基

### 定理 5.1

以下函数在 \(E\) 上线性无关，构成一个微分封闭函数空间的基：
\[
\mathcal B_r=\{1\}\cup\{H_j,\theta H_j:0\le j<r\}
\cup\{B_{ij}:0\le i<j<r\}.
\]
其实际 \(E\) 维数为
\[
D_r=1+2r+\binom r2=\binom{r+2}2.
\]

**证明。** 微分封闭来自共同二阶方程和定理 2.2。假设有系数在 \(E\) 中的线性关系。对第 4 节的平移作用两次，取不同下标 \(i,j\) 的 \(a_i b_j\) 系数。只有 \(B_{ij}\) 项贡献，乘数为非零常数 \(sW(F,G)=1/(2\pi i)\)。故所有 \(B_{ij}\) 系数为零。

剩余关系对每个 \(H_j\mapsto H_j+aF+bG\) 比较一次系数，给
\[
A_jF+C_j\theta F=0,\qquad A_jG+C_j\theta G=0.
\]
两式行列式为
\[
F\theta G-G\theta F=\frac1{2\pi i(1-16x)}\ne0.
\]
故 \(A_j=C_j=0\)，最后常数项系数为零。证毕。

### 推论 5.2：完整 \(K(x)\) 基

函数组
\[
\{e_\alpha,\ e_\alpha H_j,\ e_\alpha\theta H_j,\
e_\alpha B_{ij}:1\le\alpha\le\nu\}
\]
在 \(K(x)\) 上实际独立，其实际维数为
\[
\boxed{m=\nu\binom{r+2}2.}
\]
这是一组实在函数，没有人为增加零行，也没有写入尚未证明的阶数。

## 6. 外 Wronskian 的最小相对微分阶数

### 定理 6.1

若不同下标的和 \(d_i+d_j\) 两两不同，则
\[
\boxed{\operatorname{rank}_{E}B_r=\binom{r+2}2.}
\]
特别适用于 \(d_j=d_0 2^j\)。

这是 \(E\) 上的最小标量微分阶数，不自动等于 \(K(x)\) 上的阶数；对后者只声称
\[
\binom{r+2}2\le\operatorname{rank}_{K(x)}B_r
\le\nu\binom{r+2}2.
\]

**证明。** 定理 2.1 和定理 5.1 给上界 \(D_r\)。源 \(S_j\) 的首阶为 \(t_j=m_*d_j\)，所以 \(C_{ij}\) 的首阶为
\[
\sum_\ell t_\ell-t_i-t_j,
\]
首系数是非零源首系数乘剩余 \(t_\ell\) 的 Vandermonde。不同和假设使所有 \(C_{ij}\) 的首阶不同，故在 \(\mathbb C\) 上线性无关。

将 \(A_{ij}=(-1)^{i+j+1}C_{ij}\) 延伸为反对称阵列。\(B_r\) 对平移参数作一次、二次差分，得到
\[
B_r;\qquad
X_i=s\sum_jA_{ij}W(F,H_j),\quad
Y_i=s\sum_jA_{ij}W(G,H_j);
\qquad C_{ij}.
\]
共有 \(1+2r+\binom r2=D_r\) 个。

它们在 \(\mathbb C\) 上线性无关。先对候选关系作两次平移，排除 \(B_r\) 的系数；再对每个 \(H_j\) 作 \(F,G\) 平移，得到所有常数系数向量 \(a,b\) 满足
\(\sum_i a_iA_{ij}=\sum_i b_iA_{ij}=0\)。
因 \(C_{ij}\) 本身常数线性独立，立得 \(a=b=0\)。最后用 \(C_{ij}\) 独立性排除剩余系数。

若 \(P\in E[\partial_x]\) 杀掉 \(B_r\)，它也杀掉在固定 \(E\) 的实际单值化下的所有 \(B_r\)。将 \(P\) 作用于有限维多项式参数表达，消失条件是闭代数条件。因此第 4 节的 Zariski 稠密性使 \(P\) 杀掉全部所列一次、二次差分函数。低于 \(D_r\) 阶的标量线性微分方程不可能有 \(D_r\) 个常数线性独立的局部解。故阶数至少 \(D_r\)。证毕。

### 定理 6.2：任意不同 dilation 的准确阶数接口

无需不同两两和假设，定义
\[
\delta_r=\dim_{\mathbb C}\operatorname{span}_{\mathbb C}
\{C_{ij}:0\le i<j<r\}.
\]
对全部不同正整数 \(d_j\)，都有
\[
\boxed{\operatorname{rank}_E B_r=1+2r+\delta_r.}
\]
特别地，
\[
\boxed{4r-2\le\operatorname{rank}_E B_r
\le\binom{r+2}{2}\qquad(r\ge2).}
\]
\(\delta_r\) 本身可由下述明确有限阶的代数系数矩阵准确求出；所以这不是把未知的微分阶数换成另一个无判定办法的独立性假设。

**证明。** 令 \(k=r-2\)，把带符号余子式
\(A_{ij}=(-1)^{i+j+1}C_{ij}\) 组成反对称矩阵 \(A\)。先证明
\[
\{v\in\mathbb C^r:Av=0\text{ in }E_{\mathbb C}^r\}=\{0\}.
\]
当 \(r=2\) 时 \(A\) 可逆。对 \(r\ge3\)，令 \(J\) 为 \(k\times r\) 源 jet 矩阵，其第 \(a\) 行是 \((\partial_x^aS_j)_j\)，\(0\le a<k\)。源在常数上独立，故 \(J\) 的行秩为 \(k\)。其最高余子式的反对称矩阵 \(A\) 在 \(E\) 上秩为 \(2\)，且核恰是 \(J\) 的行空间；可将 \(J\) 用可逆基变换化为 \((I_k,0,0)\) 直接核对，共同的非零 \(s\) 因子不改变核。

若这个行空间包含一个非零常数向量 \(v\)，以常数可逆换基令 \(v\) 成为最后一个坐标向量。投影到前 \(r-1\) 个坐标后，源 jet 矩阵的秩至多为 \(k-1\)。于是这些变换后源的任意 \(k\) 阶 Wronskian 都为零。然而变换后的全部 \(r\) 个源仍在常数上独立，其前 \(r-1\) 个中的任意 \(k\) 个也独立；特征零的 Wronskian 判据给相反结论。故不存在这样的 \(v\)。

现在考虑完整 PV 群对 \(B_r\) 的常数轨道空间。齐次 \(\mathrm{SL}_2\) 子群固定全部 \(H_j,H_j'\)，从而固定 \(B_r\)；平移参数在 \(B_r\) 中最高仅为二次。轨道空间恰由下列函数张成：

1. \(B_r\) 本身；
2. 第 6.1 节的全部 \(2r\) 个一次差分 \(X_i,Y_i\)；
3. 全部二次差分 \(C_{ij}\)。

一次差分的任意常数关系再对各 \(H_j\) 作独立 \(F,G\) 平移，其两个常数系数向量都会落入刚排除的常数核，故全部 \(2r\) 个一次差分在常数意义下模 \(E_{\mathbb C}\) 独立。二次差分张成的维数是 \(\delta_r\)；对参数次数比较，又把 \(B_r\) 本身与前两组分离。故轨道空间的常数维数恰为
\(\rho=1+2r+\delta_r\)。

有限 PV 轨道空间的维数等于最小标量微分阶数。这里可直接证明：任一系数在固定域 \(E_{\mathbb C}\) 的算子若杀掉 \(B_r\)，必杀掉整个轨道，故阶数至少为 \(\rho\)；反过来取轨道空间的一个常数基，用其非零 Wronskian 写成 \(\rho\) 阶首一算子。任一群元素只对这个基作常数可逆变换，所得首一算子不变，故其系数属于 PV 固定域 \(E_{\mathbb C}\)。这给反向上界。最后 \(B_r\) 有 \(K\) 系数，而 \(E\subset K((x))\)；把有限个算子系数在一个代数基上统一有理分母，再比较有限度数未知系数的 Laurent 线性系统，即可把最小阶关系从 \(E_{\mathbb C}\) 下降到 \(E\)，与第 14.1 节写明的下降机制相同。

为得到数值下界，每一个不同的两两和 \(d_i+d_j\) 组选一个 \(C_{ij}\)，这些函数的首阶两两不同，故
\[
\delta_r\ge\#\{d_i+d_j:i<j\}.
\]
严格递增链
\[
d_0+d_1<d_0+d_2<\cdots<d_0+d_{r-1}
<d_1+d_{r-1}<\cdots<d_{r-2}+d_{r-1}
\]
包含 \(2r-3\) 个不同和。因此 \(\rho\ge4r-2\)。上界来自
\(\delta_r\le\binom r2\)。证毕。

### 6.3 \(\delta_r\) 的有限模形式证书

令 \(f_j=D^2g_j\)，这是共同等级 \(\Gamma_1(M)\) 上的全纯权 \(3\) 模形式。令 \(w=k(k+2)\)，并定义
\[
P_{ij}=W_D(f_\ell:\ell\ne i,j),\qquad
I_M=[\mathrm{SL}_2(\mathbb Z):\Gamma_1(M)].
\]
由 \(Dx=sF^2\) 和 Wronskian 的共同 gauge 恒等式，
\[
\boxed{C_{ij}=F^{-w}P_{ij}.}
\]
直接核算为
\[
s^{k(k-1)/2}W_x(S_\ell)
=F^{-k(k-1)}W_D(F^{-3}f_\ell)
=F^{-k(k+2)}W_D(f_\ell).
\]
同时，\(D\) 微分的模变换误差都是较低导数行的组合，行列式消除这些项；对角权重之和为
\(3k+2(0+\cdots+k-1)=k(k+2)\)。因此每个 \(P_{ij}\) 是权 \(w\) 的全纯模形式，在所有尖点全纯，且 \(q\) 系数在 \(K\) 中。

取
\[
B=\left\lfloor\frac{w I_M}{12}\right\rfloor.
\]
则有准确有限式
\[
\boxed{
\delta_r=
\operatorname{rank}_{K}
\bigl([q^n]P_{ij}\bigr)_
{0\le n\le B,\ 0\le i<j<r}.}
\]
证明所需的消失界可以自足给出。若一个非零权 \(w\) 的全纯 \(\Gamma_1(M)\) 模形式在无穷远消失超过 \(wI_M/12\)，将它对全部 \(\Gamma_1(M)\backslash\mathrm{SL}_2(\mathbb Z)\) 的权 \(w\) slash 共轭相乘，得到一个非零的全级权 \(wI_M\) 全纯模形式，其无穷远消失阶至少一样大。对全级形式，若其消失阶为 \(v>wI_M/12\)，除以权 \(12\)、无上半平面零点且首项 \(q\) 的判别式 \(\Delta^v\)，将得到一个非零的全纯负权模形式，违反第 3 节的最大值论证。故消失界成立。

由于所有 \(P_{ij}\) 共乘同一个非零 \(F^{-w}\)，它们的常数线性关系与 \(C_{ij}\) 完全相同。有限系数矩阵的秩在从 \(K\) 扩到 \(\mathbb C\) 时不变；上述消失界排除截断后的虚假关系，因而得到精确公式。当 \(k=0\) 时 \(P_{01}=1,w=0,B=0\)，同样适用。

这个界可相当粗，但有限且完全明确。若在更短前缀中已找到列数大小的非零 minor，就已经证明 \(\delta_r=\binom r2\)，无需算到整个消失界；若短前缀秩不足，则不能提前把它当作全局秩。

## 7. 完整自然基的全素数 type 阵列

令 \(L_n=\operatorname{lcm}(1,\ldots,n)\)。每个基函数的分母有明确上界：

| 函数族 | 行数 | 纯 LCM type |
|---|---:|---|
| \(e_\alpha\) | \(\nu\) | \((0,0,0)\) |
| \(e_\alpha H_j,e_\alpha\theta H_j\) | 每个 \(j\) 有 \(2\nu\) 行 | \((1/d_j,1/d_j,0)\) |
| \(e_\alpha B_{ij}\)，\(i<j\) | 每对有 \(\nu\) 行 | \((1/d_i,1/d_i,1/(d_i+d_j))\) |

最后一行的含义是
\[
L_{\lfloor n/d_i\rfloor}^{\,2}
L_{\lfloor n/(d_i+d_j)\rfloor}
[x^n]B_{ij}\in\mathcal O_K.
\]

**证明。** 用 \(B_{ij}=g_iDg_j-Dg_i\,g_j\) 逐项展开。对每个素数幂 \(p^a\)，若仅一个分母指标被整除，净分母至多两层，发生时总次数至少 \(d_ip^a\)；若两个都被整除，则频率差至少消去一层，净分母至多三层，发生时总次数至少 \((d_i+d_j)p^a\)。上述 LCM 覆盖两种情况。整数坐标反演和乘整系数 \(e_\alpha\) 保持上界，包括 \(p=2\) 和圆分域分歧素数。证毕。

对每个有限自然基，统一乘足够高次的 \((1-16x)^B\) 可清掉目标有限阶极点，保持独立性和分母上界。关系 \(\xi_c=0\) 时，全部这些函数在既有 \(G_M\) 圆盘上单值全纯；其他嵌入按既有逐嵌入规定处理。

本表是完整可用、但未宣称最小的阵列。CDT 的一般 \(\tau^{\flat\flat}\) 必须按 (8.0.2) 使用；对不同 \(d_j\) 的本表，任意排序后的行和权重公式不能未经证明当作精确费用。

## 8. 原关系专属部分的精确维数

令 \(\Delta_j=H_j-H_0\)，\(1\le j<r\)。所有 \(g_j\) 在指定目标的径向极限都是 \(\xi_c/2\)，所以每个 \(\Delta_j\) 在该目标全阶全纯，且不要求 \(\xi_c=0\)。它们在原点也全纯，因此在同一 \(G_M\) 圆盘上无条件单值全纯。

相应源 \(S_j-S_0\) 仍常数线性独立。重复第 3—5 节得到无条件子空间
\[
\mathcal M_0
=E\oplus\bigoplus_{j=1}^{r-1}(E\Delta_j\oplus E\theta\Delta_j)
\oplus\bigoplus_{1\le i<j<r} E\,sW(\Delta_i,\Delta_j)
\]
的实际 \(E\) 维数为 \(\binom{r+1}2\)。整个自然空间相对于它的维数增量恰为 \(r+1\)，可由
\[
H_0,\quad\theta H_0,\quad sW(H_0,\Delta_j),\quad 1\le j<r
\]
表示。\(K(x)\) 上相应增量为 \((r+1)\nu\)。

列减法还给
\[
B_r=s^{r(r-1)/2}W(H_0,\Delta_1,\ldots,\Delta_{r-1}).
\]
因此它对唯一未修复列 \(H_0\) 的各阶导数是线性的；再用共同方程归约，对 \(H_0,\theta H_0\) 是仿射线性的，其余系数来自无条件差函数及代数源。这些系数通常不在 \(E\) 中，不能把该表达误读为 \(E\)-rank 只增加两维。

同时必须保留分母：\(\Delta_j\) 的自然上界是 \(L_{\lfloor n/d_0\rfloor}^2\)，差分不自动使它整系数。无条件空间的几何基线也须支付自己的完整阵列。

## 9. 当前地图与自然纯 LCM 阵列的严格成败判断

本节固定既有 \(G_M\) 地图、其子圆盘，以及第 7 节自然基的表或其中任一独立子集。令 \(d_{\max}=\max_jd_j\)，所选基有 \(m_0\) 个整行、\(t=m-m_0\ge1\) 个非整行。

所有非整行的前两列至少为 \(1/d_{\max}\)。CDT (8.0.2) 对阵列逐项单调，所以
\[
\tau^{\flat\flat}\ge
\frac2{d_{\max}}\left(1-\frac{m_0^2}{m^2}\right).
\]
这个下界把其他费用置零，并把前两列截断为同一常数；所得 capped 阵列的费用由 Remark 8.0.6 精确计算。

假想获胜时 \(S>\tau\ge0\)。同一组地图对 \(m_0\) 个整行给 \(E_{\rm BC}\ge m_0S\)。若 \(m_0=0\)，同一结论 \(E_{\rm BC}\ge0\) 也成立，因为常数函数 \(1\) 给 \(E_{\rm BC}\ge S>0\)。故
\[
m(S-\tau)>E_{\rm BC}
\ \Longrightarrow\
S>\frac{m\tau}{m-m_0}
\ge\frac2{d_{\max}}\left(1+\frac{m_0}{m}\right)
\ge\frac2{d_{\max}}.
\]
既有半径估计在 \(M\ge2Nd_{\max}\) 上给相反的严格界
\[
S\le\log R_M<\frac2{d_{\max}}.
\]

所以当前地图与这张自然表无法获胜。该结论覆盖已证明实际独立的完整环境基，以及从它抽取的独立子集；它不用错误的微分阶数上界，也未省略整源行的几何基线。

对于二倍族，只看首个 \(d_0\) 组还得到
\[
\tau\ge\frac{8(r+1)}{d_0(r+2)^2},\qquad
S<\frac{10}{3d_0^2\,4^{r-1}}<\tau\quad(r\ge2).
\]
第二项仅用粗界 \(\log R_M<120/M^2\)。最终比较在 \(r=2\) 已成立，之后几何衰减更快。

**范围限制。** 没有断言实际最小分母等于本表，也没有排除普通 \(n\)-分母的积分型证书、重新组合后更低的真实阵列、不同公共地图或更强的径向凸性项。子模的任意新基也不被“自然基子集”自动涵盖；必须逐项另行验收其真实 type。

## 10. 一 LCM 候选及其真实目标单值化

可降低算术费用的实际对象是
\[
Q_j=Dg_j=sW(F,H_j).
\]
它是 holonomic，且
\[
L_{\lfloor n/d_j\rfloor}[x^n]Q_j\in\mathcal O_K.
\]
分母来自 \(Dg_j\) 的逐项分母 \(m\) 与整数坐标反演；holonomicity 来自右侧两个 holonomic 函数的 Wronskian，没有假定任意倒数也 holonomic。

但即使 \(\xi_c=0\)，\(F\) 在目标仍有非零单值化差 \(F\mapsto F+\kappa G\)，其中 \(G=\tau F\)、\(\kappa\ne0\)。因而
\[
Q_j\longmapsto Q_j+\kappa sW(G,H_j).
\]
这个差不恒为零：若 \(W(G,H_j)=0\)，则 \(H_j\) 为 \(G\) 的常数倍，与原点 \(H_j\) 的 Taylor 展开和 \(G\) 的非零对数项矛盾。所以 \(Q_j\) 在目标仍有非零对数单值化，有限阶代数零点不能修复。

同样，含一个 \(F\) 列的式子
\[
s^3W(F,H_i,H_j)=S_jDg_i-S_iDg_j
\]
具有一 LCM 的源乘积上界，但单值化差为
\(\kappa s^3W(G,H_i,H_j)\)。
由 \(H_i,H_j\) 全纯不能推断这个含 \(F\) 的式子全纯。

## 11. 一 LCM 片段的有理消元可以完整分类

为避免无意义的 \(2\pi i\) 常数，令
\[
\widetilde G=2\pi i\,\tau F=F\log q,\quad
Q_j=sW(F,H_j),\quad
R_j=sW(\widetilde G,H_j)=(\log q)Dg_j-g_j.
\]
则 \(sW(F,\widetilde G)=1\)，且
\[
\boxed{Q_iR_j-Q_jR_i=B_{ij}.}
\]

### 引理 11.1

全部 \(2r\) 个 \(Q_j,R_j\) 在 \(E\) 上代数独立。

**证明。** 第 4 节的独立平移以当前归一化写成
\(H_j\mapsto H_j+a_jF+b_j\widetilde G\)，因而
\[
Q_j\mapsto Q_j+b_j,\qquad R_j\mapsto R_j-a_j.
\]
若存在非零多项式关系，平移所有变量并比较参数最高次数项，即迫使该多项式的所有系数为零。这里允许任意常数平移来自 Zariski 闭；多项式消失为闭条件。证毕。

### 引理 11.2

对有理函数域 \(E(Q_0,R_0,\ldots,Q_{r-1},R_{r-1})\)，其 holonomic 元素恰为多项式环
\[
E[Q_0,R_0,\ldots,Q_{r-1},R_{r-1}].
\]

**证明。** 多项式方向由乘积封闭性、\(E\) 代数、\(F,\widetilde G,H_j\) holonomic 立得。

反向设一个有理函数 \(f\) 满足有限阶、系数在 \(E\) 的线性微分方程。固定 \(E\) 的实际单值化产生的所有 \(f\) 分支，其常数线性张成维数不超过该阶数。这个有限维条件可以写成任意多份分支的 Wronskian 消失，再清除有理参数分母，成为 Zariski 闭条件。因此同一维数界延伸到全部独立平移 \(Q_j\mapsto Q_j+b_j,\ R_j\mapsto R_j-a_j\)。

若 \(f\) 不是多项式，在独立变量的仿射空间中它有非空极除子。一个有限维有理函数空间的全部元素，其极除子支撑包含在有限多个固定不可约除子中；这是对有限个基函数的分母取公倍式得到的。故全部平移后的 \(f\) 若仍张成有限维空间，则该有限极支撑必须在整个加法群下稳定。连通加法群对有限集合的作用恒定，所以每个不可约极除子都应在全部平移下稳定。但全平移群在仿射空间上传递，不存在非空真闭的全平移稳定除子。矛盾。于是 \(f\) 没有极除子，属于多项式环。证毕。

在这段证明中，变动的是辅助独立变量 \(Q,R\) 的除子，系数域 \(E\) 中固定的 \(x\)-极点可保留；结论是对 \(Q,R\) 多项式，没有声称系数对 \(x\) 也多项式。

### 定理 11.3：旧公共圆盘上的 holonomic 有理不变量

在关系 \(\xi_c=0\) 下，上述有理函数域中对 \(G_M=\langle T,U_M\rangle\) 单值且 holonomic 的元素，恰为
\[
\boxed{E[B_{ij}:0\le i<j<r].}
\]

**证明。** 在关系下所有 \(H_j\) 被 \(G_M\) 固定，\((F,\widetilde G)\) 则作一个与标准表示共轭的二维 \(\mathrm{SL}_2\) 作用。因此各列 \((Q_j,R_j)\) 同时作这一标准作用。\(G_M\) 含固定点不同的两个抛物元，Zariski 闭为 \(\mathrm{SL}_2\)。

引理 11.2 把 holonomic 有理元素限制为多项式。引理 11.1 保证可用独立变量的不变量理论：标准二维表示的多份拷贝，其多项式不变量由全部二阶行列式 \(Q_iR_j-Q_jR_i\) 生成。这是特殊线性群第一不变量定理，代入即为 \(B_{ij}\)。逆向每个 \(B_{ij}\) 已知在目标全纯、在 \(G_M\) 下不变，且 holonomic，故多项式组合具有这些性质；\(E\) 的系数可能有有限尖点极点，统一代数因子可清除。证毕。

第一不变量定理可在作者讲义中核对：H. Kraft、C. Procesi，Classical Invariant Theory: A Primer，§7.5 Corollary 2（印刷页79）；作者机构 PDF：
https://dmi.unibas.ch/fileadmin/user_upload/dmi/Personen/Kraft_Hanspeter/Classical_Invariant_Theory.pdf 。

这一分类明确规定了函数域，未排除域外新积分、不同解析图、或 \(B_{ij}\) 多项式内部更强的真实算术约消。它证明：在这一域中，仅把一 LCM 片段取有理商并要求 holonomicity 和旧图单值性，不能凭空得到一类新的不变量。

## 12. 环内任意非恒定多项式至少需要两列 LCM

本节继续检查环内代数源系数组合能否取消前两列成本。结论不只针对第 7 节的自然基。

### 定理 12.1：实际素数分母见证

设 \(f\in E[B_{ij}:i<j]\setminus E\)，并在原点有 Taylor 展开。把它视为独立变量 \(Q,R\) 的 \(\mathrm{SL}_2\) 不变量多项式。令 \(j_*\) 为它实际依赖的列中 \(d_j\) 最小者，记 \(a=m_*d_{j_*}\)。则存在固定整数 \(k\)，使除有限多个素数外，对每个素数 \(p\)，其 \(q\) 展开在次数 \(ap+k\) 的系数在每个 \(p\) 上方素理想处都具有严格的 rational-normalized 赋值 \(-2\)。

因此，对于 \(f\) 的任意纯 LCM 系数证书
\[
\prod_h L_{\lfloor b_hn\rfloor}[x^n]f\in\mathcal O_K
\]
（允许先乘固定非零整数），必有至少两个 \(h\) 满足
\[
\boxed{b_h\ge\frac1{m_*d_{j_*}}\ge\frac1{m_*d_{\max}}.}
\]

**证明。**

第一步，实际依赖第 \(j\) 列的不变量必须满足 \(\partial f/\partial R_j\ne0\)。若它不依赖 \(R_j\)，对同时剪切 \(Q_\ell\mapsto Q_\ell+tR_\ell\) 的无穷小不变式
\(\sum_\ell R_\ell\partial f/\partial Q_\ell=0\)
比较 \(R_j\) 的系数，便得 \(\partial f/\partial Q_j=0\)。所以“不依赖 \(R_j\)”会迫使整列不出现。

第二步，将
\(R_j=(\log q)Q_j-g_j\)
代入。因共同剪切 \(R_j\mapsto R_j+tQ_j\) 保持所有行列式，\(f\) 及 \(\partial f/\partial R_{j_*}\) 都可写成 \(Q_j,g_j\) 的无对数多项式。该偏导是非零函数：这由引理 11.1 的代数独立性保证。记
\[
\frac{\partial f}{\partial g_{j_*}}
=\beta q^k+O(q^{k+1}),\qquad \beta\ne0.
\]
这里 \(k\) 可因代数源系数的有限 Laurent 极点而为负，但它固定，与 \(p\) 无关。

第三步，系数域 \(E\) 中出现的有限多个代数函数，其 \(q\) 展开在除有限素数外全部 \(p\)-整。无需另加一般全局有界性假设：把它们写成 \(x,S_j\) 的有理式，提出分母的第一非零 \(q\) 项；该首系数只引入有限多个坏素数，而余下单位级数可在局部整数环中反演。

第四步，取 \(p\nmid N\)。有
\[
U(pm)=\eta_p\,\sigma_p(U(m)),\qquad
\eta_p=\frac{\zeta_N^p-\zeta_N^{-p}}{\zeta_N-\zeta_N^{-1}}\in\mathcal O_K^\times.
\]
其逆也是 Chebyshev 商，故 \(\eta_p\) 是单位。于是 \(U(pm)\ne0\) 的最小正 \(m\) 仍为 \(m_*\)。再排除 \(N_{K/\mathbb Q}(U(m_*)\beta)\) 的素因子，可保证相关首系数在每个 \(p\) 上方都为单位。

在 \(g_{j_*}\) 中，分母被 \(p\) 整除的首项恰为
\[
\frac{U(pm_*)}{p^2m_*^2}q^{ap}.
\]
相应 \(Q_{j_*}=Dg_{j_*}\) 的首坏项至多有 \(p^{-1}\)。任何其他实际依赖列的首坏项次数严格高于 \(ap\) 一个随 \(p\) 线性增长的量。至少两个坏项的乘积，从 \(2ap-O(1)\) 开始。因而在次数 \(ap+k\)，唯一的 \(p^{-2}\) 主项来自上述 \(g_{j_*}\) 项乘以偏导的固定首项 \(\beta q^k\)；\(Q\) 的一次坏项只有 \(p^{-1}\)，其余项 \(p\)-整或者次数更高，不能抵消它。故该系数赋值严格为 \(-2\)。

最后，\(x(q)\) 与逆 \(q(x)\) 均为整数切向恒等级数。二者保持每个有限 Taylor 前缀所生成的分母理想。因此在不超过 \(ap+k\) 的某个 \(x\) 次数已有两层 \(p\) 分母。若一个纯 LCM 行只有一个参数 \(b_h\ge1/a\)，则对充分大 \(p\)，所有较小参数的 LCM 窗口都小于 \(p\)，而任何固定参数的窗口均小于 \(p^2\)。整个证书至多支付一层 \(p\)，矛盾。至少两个 \(b_h\ge1/a\)。证毕。

该论证允许第三 LCM 在特殊组合中减少；它证明前两列的下界对环内任意非恒定多项式仍存在。没有把一个基函数的最小分母结论扩张到无关辅助对象。

### 推论 12.2：整个明确不变量环的纯 LCM 接法

设 \(r\ge2\)，取任意有限组 \(K(x)\) 线性无关函数
\(f_i\in E[B_{ij}]\)，在原点有 Taylor 展开，具有合法纯 LCM 证书，并在关系下沿既有 \(G_M\) 圆盘及逐嵌入子图全纯。允许固定代数源系数组合及任意固定多项式次数。

设其中 \(m_0\) 行属于 \(E\)，其余 \(m-m_0\) 行不属于 \(E\)。每个非 \(E\) 行按定理 12.1 至少有两列不小于 \(1/(m_*d_{\max})\)。各行内部重排 LCM 列不改变 CDT (8.0.2)，其余列截为零后给
\[
\tau\ge\frac2{m_*d_{\max}}\left(1-\frac{m_0^2}{m^2}\right).
\]
同图上的 \(\nu\) 个实际独立整代数源行给
\(E_{\rm BC}\ge\nu S\ge m_0S\)。
所以若此证书获胜，则必有
\[
S>\frac{2}{m_*d_{\max}}.
\]

可是 \(d_{\max}\ge2\)、\(m_*\le\varphi(N)/2\le(N-1)/2\)，且
\[
S\le\log R_M
<\frac{30}{N^2d_{\max}^2}
<\frac2{m_*d_{\max}}.
\]
最后一步等价于 \(15m_*<N^2d_{\max}\)，可由
\(15(N-1)/2<2N^2\) 得到。故这一整类环内纯 LCM 接法均不能闭合。

与第 9 节相比，此处不再依赖人为指定自然三列：先从实际好素数系数推出任何合法纯 LCM 行都必须有两列。第 14 节将进一步处理完整 PV 场中的固定辅助元、普通 \(n^e\) 混合分母，以及 (8.0.4)—(8.0.5) 的两种径向修正。不同全局地图、域外新积分与随阶移动的对象仍须独立研究。

## 13. 全部尖点实际分支的无损有理修复会退回代数源域

这一结论处理非线性有理修复，并明确区分“所有实际分支”与“每个尖点等价类选一个分支”。

先把常数域扩到 \(\mathbb C\)，记 \(E_{\mathbb C}=E\mathbb C\)。考虑完整 Picard–Vessiot 场
\[
\mathcal P=E_{\mathbb C}(F,\widetilde G,F',\widetilde G',H_j,H_j':0\le j<r).
\]
它是如下 \((r+2)\) 阶系统的解场：
\[
y'=z,\qquad
z'=-\frac{s'}s z+\frac4s y+\sum_j\frac{S_j}{s^2}c_j,
\qquad c_j'=0.
\]
一个基本解矩阵的头两行分别为
\((F,\widetilde G,H_0,\ldots,H_{r-1})\)
与其导数，后 \(r\) 行是 \((0,0,I_r)\)。因此其微分 Galois 群包含在
\[
\mathcal G=V\rtimes\mathrm{SL}_2,\qquad V=(\mathbb C^2)^r.
\]
第 3—4 节已经证明实际模群单值化的 Zariski 闭等于这一整个群，所以微分 Galois 群恰为 \(\mathcal G\)。这里不需把未证的额外单值化加入系统。

### 定理 13.1

设 \(f\in\mathcal P\)。固定一个实际有理尖点及其 unipotent 局部单值化 \(u\)，其齐次投影为非平凡抛物元。若对每个 \(\gamma\in\Gamma\)，都有正整数 \(e_\gamma\) 使
\[
(\gamma u\gamma^{-1})^{e_\gamma}f=f,
\]
则
\[
\boxed{f\in E_{\mathbb C}.}
\]

**证明。** unipotent 元素 \(u\) 的任意非零整数次幂与 \(u\) 具有相同的循环群 Zariski 闭。因此 \(u^e\) 固定一个有理函数即迫使 \(u\) 固定它。对每个共轭同样成立。

令 \(\mathcal N\) 为全部 \(\Gamma\) 共轭 \(\gamma u\gamma^{-1}\) 所生成子群的 Zariski 闭。实际 \(\Gamma\) 的像在 \(\mathcal G\) 中稠密，所以 \(\mathcal N\) 是 \(\mathcal G\) 的闭正规子群。其在 \(\mathrm{SL}_2\) 中的投影包含一个非中心抛物元，正规性使该投影为整个 \(\mathrm{SL}_2\)。

取 \(\mathcal N\) 中投影为 \(-I\) 的元素 \(n\)。对 \(v\in V\)，交换子 \([n,v]\) 在加法群 \(V\) 上等于 \(-2v\)（符号随交换子 convention 改变而不影响满射）。所以 \(V\subseteq\mathcal N\)。结合满投影，得到 \(\mathcal N=\mathcal G\)。

全部生成元都固定 \(f\)，其稳定子对有理函数是闭代数子群，故整个 \(\mathcal G\) 固定 \(f\)。Picard–Vessiot 固定域定理给 \(\mathcal P^{\mathcal G}=E_{\mathbb C}\)。证毕。

### 13.2 精确解析假设

下面任一条件足以触发定理 13.1：

1. 在一个固定尖点，\(f\) 的所有 \(\Gamma\) continuation 分支都在各自某个有限分歧覆盖后普通亚纯。
2. 在同一上半平面分支中，\(f(\tau)\) 在该尖点完整 \(\Gamma\) 轨道的每个实际有理 lift 都经有限分歧覆盖后普通亚纯。因此，在所有有理 \(\tau\) 尖点都具有该性质是更强的充分条件。

第二项直接给所需共轭：在 lift \(\gamma\infty\) 的真实参数中，普通亚纯意味着 \(f(\gamma(z+ew))=f(\gamma z)\)，由恒等定理得到 \(\gamma T^{ew}\gamma^{-1}f=f\)。这里的 \(w\) 是所固定尖点宽度，\(e\) 可随 lift 改变。

以下更弱陈述不足以使用本定理：

- 只对有限个模群不等价尖点各选一个标记 lift；
- 只消掉有限 Taylor 或对数前缀；
- 各尖点分别先减掉一个含周期的对数多项式；
- 先施加权重 slash 因子后再称全纯。该因子在真实参数中可能本身含 \(\log u\)，不属于允许的有限分歧覆盖。

若最终 \(f\) 仍具有 \(K\) 系数 Taylor 展开，则由常数域下降可从 \(f\in E_{\mathbb C}\) 得到 \(f\in E\)：有限代数基的函数域线性关系按 Taylor 系数展开后，其秩不因常数扩张而改变。

### 13.3 对原目标的含义

本定理排除在这个完整 PV 场内一种无条件“全部尖点无损修复”：若修复后保留一个非代数有理函数，就不能让它在同一完整尖点轨道的所有实际分支都经有限覆盖普通亚纯。退回代数源域的函数仍可保留任意给定的有限 jet，因此有限 Hankel 证书相同本身无法绕过该结论。

同时，这提供了一条精确的条件性收尾接口：若能从原关系本身推出某个已证非代数 \(f\) 满足全部共轭核条件，就立即得到矛盾，原关系被排除。现有单个目标全纯只给一个局部核，尚未给全部共轭核；不能把这两个条件合并。

PV 固定域定理的标准出处可核对 M. F. Singer，Introduction to the Galois Theory of Linear Differential Equations，§1.3：
https://singer.math.ncsu.edu/papers/LMSlectures.pdf 。

## 14. 完整 PV 场与固定混合分母的进一步验收

这一节扩大第 11—12 节的函数域，并直接在实际 \(x\) 系数中识别素数分母。所有量词均先固定有限 dilation 集合、代数源系数、辅助函数和其多项式次数，再让素数 \(p\) 趋向无穷。随 \(p\) 或 Hankel 阶改变的辅助函数不在本节定理内。

### 定理 14.1：完整 PV 场的旧图固定域

沿用第 13 节的 \(\mathcal P\)，令
\[
\mathcal P_0
=E_{\mathbb C}(F,\widetilde G,\theta F,\theta\widetilde G),
\qquad Z_j=\theta H_j.
\]
则全部 \(H_j,Z_j\) 在 \(\mathcal P_0\) 上代数独立。在原关系 \(\xi_c=0\) 下，
\[
\boxed{\mathcal P^{G_M}=E_{\mathbb C}(H_j,Z_j:0\le j<r).}
\]
在该固定域内，满足有限阶线性微分方程的有理函数恰为
\[
\boxed{E_{\mathbb C}[H_j,Z_j:0\le j<r].}
\]
若函数在原点的 Laurent 系数属于 \(K\)，上式的系数域可下降为 \(E\)。

**证明。** 全平移群固定 \(\mathcal P_0\)，并在第 \(j\) 列作用为
\[
\binom{H_j}{Z_j}
\longmapsto
\binom{H_j}{Z_j}
\begin{pmatrix}F&\widetilde G\\ \theta F&\theta\widetilde G\end{pmatrix}
\binom{a_j}{b_j}.
\]
矩阵的行列式为 \(xW(F,\widetilde G)=1/(1-16x)\ne0\)。因参数 \((a_j,b_j)\) 可独立取任意常数，任何代数关系在这些参数的多项式恒等式中都应恒为零；可逆矩阵随即排除非零关系。因此
\(\mathcal P=\mathcal P_0(H,Z)\) 是这个纯超越扩张。

在关系下，实际 \(G_M\) 固定 \(H_j,Z_j\) 和 \(E_{\mathbb C}\)，在齐次域 \(\mathcal P_0\) 上则给 Zariski 稠密的 \(\mathrm{SL}_2\) 作用。这里使用的 \(T,U_M\) 均已属于固定代数源分支的群；没有在固定域计算过程中改变 \(E\)。齐次 PV 固定域为 \(E_{\mathbb C}\)。在代数独立的固定变量 \(H,Z\) 加入后，固定域相应为 \(E_{\mathbb C}(H,Z)\)。这也可直接将一个互素分子、分母的系数在齐次群作用下比较而得。

现设 \(f\in E_{\mathbb C}(H,Z)\) holonomic。其完整 PV 群轨道在某个有限维常数解空间内，因此平移轨道也在该空间内。把系数扩到 \(\mathcal P_0\)，这一轨道仍张成有限维的 \(\mathcal P_0\) 向量空间。若 \(f\) 对 \(H,Z\) 有非空极除子，其所有平移后的极支撑必须包含在有限个基函数分母的固定支撑中。常数参数平移在扩域后的全平移群中 Zariski 稠密；上述可逆矩阵使它成为 \(H,Z\) 仿射空间的全部平移。有限极支撑因而必须全平移稳定，这与存在一个非空真除子矛盾。故 \(f\in\mathcal P_0[H,Z]\)，再与原来的 \(E_{\mathbb C}(H,Z)\) 相交，得
\[
f\in E_{\mathbb C}[H,Z].
\]
这一扩域只用于排除辅助独立变量上的极除子。允许 \(E_{\mathbb C}\) 的系数有固定 \(x\)-极点，没有把系数误当常数。

反向，所有 \(H_j,Z_j\) 和代数系数均 holonomic，有限多项式对求和、乘积封闭；在关系下这些生成元均被 \(G_M\) 固定。

最后，\(E\subset K((x))\) 的常数域为 \(K\)，常数扩张 \(E_{\mathbb C}/E\) 保留一个代数函数域基。为具体证明下降，固定已经出现的有限组 \(H,Z\) 单项式，并在该代数基上把它们的系数写成 \(\mathbb C(x)\) 中的有理式。统一分母后，得到
\[
q(x)f=\sum_{\alpha,\beta,\ell}
p_{\alpha,\beta,\ell}(x)e_\ell H^\alpha Z^\beta,
\qquad q,p_{\alpha,\beta,\ell}\in\mathbb C[x],\quad q\ne0.
\]
先固定这次表示所需的有限多项式次数上界。由于 \(f,e_\ell,H,Z\) 的 Laurent 系数全部属于 \(K\)，比较系数给未知多项式系数一个定义在 \(K\) 上的齐次线性系统；虽然形式上有无限行，未知量有限，所以其秩由有限行实现。已有复数解中 \(q\) 的某个指定系数非零，常数扩张保持核与这个坐标函数，因此也有 \(K\) 上的解保持该坐标非零。由此得到 \(q,p_{\alpha,\beta,\ell}\in K[x]\) 的表示，故 \(f\in E[H,Z]\)。这里没有把原有复系数直接视为 \(K\) 系数。证毕。

### 定理 14.2：固定多项式因子不能替代前两列 LCM

设
\[
f\in E[H_0,Z_0,\ldots,H_{r-1},Z_{r-1}]\setminus E
\]
在原点有 Taylor 展开。令 \(j_*\) 是其实际依赖的最小 dilation 列，
\(t=m_*d_{j_*}\)。给定任意固定非零多项式 \(P\in\mathbb Z[T]\)，存在固定正整数 \(k\)，使 \(P(k)\ne0\)，且对除有限多个素数外的每个 \(p\)，
\[
n_p=pt+k,\qquad
v_{\mathfrak p}([x^{n_p}]f)=-2,\qquad
v_{\mathfrak p}(P(n_p))=0
\]
对每个 \(\mathfrak p\mid p\) 成立。赋值归一化为 \(v_{\mathfrak p}(p)=1\)。

因此，若存在合法的固定混合分母证书
\[
C\,P(n)\prod_h L_{\lfloor b_hn+c_h\rfloor}[x^n]f
\in\mathcal O_K
\quad\text{对所有充分大 }n,
\]
其中 \(C\ne0\)、\(b_h\ge0\)、\(c_h\) 和 \(P\) 都固定，则必有至少两列满足
\[
\boxed{b_h\ge 1/t\ge1/(m_*d_{\max}).}
\]
特别地，这覆盖 CDT 中每个固定的 \(n^{e_i}\) 因子以及固定的 LCM 窗口平移。

**证明。** 先在独立变量 \(H,Z\) 中求偏导，定义实际 Laurent 函数
\[
A_j=F\frac{\partial f}{\partial H_j}
+(\theta F)\frac{\partial f}{\partial Z_j}.
\]
对一个实际依赖列 \(j\)，有 \(A_j\notin E\)。确实，\(1,F,\theta F\) 在 \(E_{\mathbb C}\) 上线性无关：齐次群的 \(-I\) 先消掉假定关系的常数项，再用 \(F\) 的另一个齐次共轭 \(\widetilde G\) 及非零 Wronskian 消掉另外两项。如果 \(A_j\in E_{\mathbb C}\)，在独立变量 \(H,Z\) 的每个单项式上比较系数，就迫使 \(\partial_{H_j}f=\partial_{Z_j}f=0\)，与实际依赖矛盾。

由于任何有限 Laurent 多项式都属于 \(K(x)\subset E\)，\(A_{j_*}\notin E\) 保证它有无限多个非零正次系数。因此可以选一个固定 \(k>0\)，使
\[
\beta=[x^k]A_{j_*}\ne0,\qquad P(k)\ne0.
\]
这里不要求 \(k\) 是首个非零系数；这正是使 \(n_p\) 不被 \(p\) 整除的关键。

排除有限坏素数，明确要求 \(p\nmid Nm_*\)，使本次固定函数中出现的所有代数系数在 Laurent 展开后均 \(p\)-整，使 \(\beta\) 及 \(U(m_*)/m_*^2\) 的所有相关共轭均为单位，并取 \(p\) 大于以下各个固定截断阈值。固定 \(C\)、\(P(k)\) 所涉及的素数也一并排除。对每个 \(g_j\)，把求和项分成 \(p\nmid m\) 的整部分和 \(p\mid m\) 的坏部分。Galois 恒等式
\[
U(pm)=\eta_p\sigma_p(U(m))
\]
保证第 \(j\) 列坏部分的首项恰为
\[
b_j(x)=\frac{U(pm_*)}{p^2m_*^2}q(x)^{pm_*d_j}
+\text{次数至少再增加 }p\text{ 的项}.
\]
这里所指次数间隔可以依赖固定 \(d_j,m_*\)，但有一个正的固定倍数乘 \(p\) 作为下界。\(m\) 被 \(p^2\) 整除的项从二次于 \(p\) 的次数开始，故不进入本次窗口。

这一坏项对 \(H_j,Z_j\) 的一次变化分别是
\[
F b_j,\qquad (\theta F)b_j+F\theta b_j.
\]
因为
\[
\theta(q^{pt})=pt\,\frac{xq'(x)}{q(x)}q^{pt},
\qquad \frac{xq'(x)}{q(x)}\in\mathbb Z[[x]],
\]
\(F\theta b_j\) 在当前窗口仅带一层 \(p^{-1}\)。因此把固定多项式 \(f\) 按坏部分展开，在 \(pt+O(1)\) 窗口内唯一可能的 \(p^{-2}\) 项是
\[
\frac{U(pm_*)}{p^2m_*^2}q(x)^{pt}A_{j_*}(x).
\]
较大 dilation 列的首坏项晚一个正的常数乘 \(p\)；含两个或更多坏项的乘积从 \(2pt-O(1)\) 开始。固定代数系数的 Laurent 极点只产生固定的次数位移，不能把这些项带回本窗口。偏导中若用整部分代替完整 \(H,Z\)，其固定低次系数相同，因此可直接使用上面的完整 \(A_{j_*}\)。

最后在实际 \(x\) 坐标使用 Frobenius。整数反演级数 \(q(x)=x+O(x^2)\) 给
\[
q(x)^{pt}\equiv q(x^p)^t\pmod p.
\]
右侧的首项是 \(x^{pt}\)，此后只可能相差 \(p,2p,\ldots\)。当 \(p>k-\operatorname{ord}_x A_{j_*}\) 时，其余项无法参与 \(x^{pt+k}\) 的系数。因此
\[
\boxed{
p^2[x^{pt+k}]f
\equiv\frac{U(pm_*)}{m_*^2}\,\beta
\pmod{\mathfrak p}.}
\]
右侧在每个 \(\mathfrak p\mid p\) 为单位，故赋值恰为 \(-2\)。同时
\(P(pt+k)\equiv P(k)\pmod p\)，再次排除有限素数即可令这个因子为单位。

若最多一列 \(b_h\ge1/t\)，则在 \(n=pt+k\) 处，所有较小列的窗口都小于 \(p\)，其余固定窗口又均小于 \(p^2\)。LCM 乘积至多提供一层 \(p\)，固定 \(C\) 和 \(P(n)\) 都不提供该素数，无法清除两层分母。矛盾。证毕。

这个证明不使用把 \(q\) 前缀分母转为 \(x\) 前缀分母的粗步骤，见证就是指定的非 \(p\) 倍数次数 \(n_p\)。固定 \(P(n)\) 的结论是逐项算术定理；未把一般 \(P(n)\) 擅自加入 CDT 已发表的类型定义。

### 推论 14.3：旧图上的固定 PV 证书与两种径向修正

在关系下取任意有限组、在 \(K(x)\) 上实际独立的固定 holonomic 有理辅助元
\(f_1,\ldots,f_m\in\mathcal P\cap K[[x]]\)，要求其在旧 \(G_M\) 图上单值。允许为清除有限尖点极点而先乘固定代数源系数。定理 14.1 使这些函数全部落在 \(E[H,Z]\)。

设其中恰有 \(m_0\) 行属于 \(E\)。每个其余行的任意合法 CDT 混合类型
\[
n^{e_i}\prod_h L_{\lfloor b_{i,h}n+c_{i,h}\rfloor}
\]
都有至少两列不小于 \(a=1/(m_*d_{\max})\)。于是
\[
\tau^{\flat\flat}(b)
\ge 2a\left(1-\frac{m_0^2}{m^2}\right).
\]
CDT 的总费用为 \(\tau^{\flat\flat}(b)+\tau^\sharp(e)\)，其中
\(\tau^\sharp(e)\ge0\)：定义 (6.0.5) 中被取最小值的两项都非负，所用 \(I\) 在 Definition 6.0.1 中由非负积分定义。故普通 \(n^{e_i}\) 不会降低本节已经强制的下界。

令 \(S\) 为同一组合法逐嵌入解析图的平均对数半径，\(E_{\rm BC}\) 为其几何能量。零费用的独立代数源基在这些图上存在；从中取 \(m_0\) 行并清除固定尖点极点，给
\(E_{\rm BC}\ge m_0S\)。因此基本 (8.0.3) 的严格获胜必要条件仍是
\[
S>\frac{m\tau}{m-m_0}
\ge2a\left(1+\frac{m_0}{m}\right)\ge2a
\quad(m>m_0).
\]
若 \(m=m_0\)，代数源本身的零费用不等式已阻止严格获胜。

这一比较也覆盖 (8.0.4) 的平方径向修正，但必须处理一个依赖秩的合法性条件。记
\[
\ell_k=\log r_k-\log r_{k-1},\qquad
\alpha_k=\frac{T_b(r_k)-T_b(r_{k-1})}{\ell_k},
\qquad A=\sum_k\ell_k\alpha_k^2.
\]
对原 \(m\) 行合法意味着
\(0\le\alpha_1\le\cdots\le\alpha_l\le m\)。
不能据此直接把同一组半径代入 \(m_0<m\) 行的 (8.0.4)，因为其末段斜率可能超过 \(m_0\)。下面用实际积分的截断修复这一点。

**整数基线的截断斜率引理。** 对同图上的任意 \(b\ge1\) 个独立整数 holonomic 函数，不要求 \(\alpha_l\le b\)，有
\[
E_{\rm BC}-\sum_k\ell_k g_b(\alpha_k)\ge bS,
\qquad
g_b(\alpha)=
\begin{cases}
\alpha^2/b,&0\le\alpha\le b,\\
2\alpha-b,&\alpha\ge b.
\end{cases}
\]
证明可直接沿 CDT §7.4 的零费用斜率积分进行，而把秩积分真的截在 \(b\)。为说明这个截断没有遗漏项，先写单个嵌入：
\[
\min_{0\le k\le l}\{T_b(r_k)-u\log r_k\}
=E_{\rm BC}-\sum_{k=1}^l\ell_k(\alpha_k-u)_+.
\]
它来自 \(T_b\) 的斜率递增性和望远镜求和。用完整半径的同一评价模度量，零有限处的斜率不等式给
\[
b^2S\le-bE_{\rm BC}
+2\int_0^b
\left(E_{\rm BC}-\sum_k\ell_k(\alpha_k-u)_+\right)\,du.
\]
而
\(g_b(\alpha)=(2/b)\int_0^b(\alpha-u)_+\,du\)，
所以得到上述分段式。数域情形把每个嵌入的这个同一积分相加并正规化即可；这一步只使用已经存在的整数源行，不引入新的混合有限处估计。当 \(\alpha_l\le b\) 时，它恰恢复 (8.0.4) 的零费用特例。

现在对 \(b=m_0>0\)，由 \(m\ge b\) 和 \(\alpha_k\le m\)，逐点有
\[
g_b(\alpha_k)\ge \alpha_k^2/m.
\]
其中 \(\alpha_k\le b\) 的情形显然；在 \(b\le\alpha_k\le m\) 上，用
\(\alpha_k^2/m\le\alpha_k\le2\alpha_k-b\)。
因此截断引理给
\[
E_{\rm BC}-A/m
\ge E_{\rm BC}-\sum_k\ell_k g_{m_0}(\alpha_k)
\ge m_0S.
\]
当 \(m_0=0\)，用常数函数 \(1\) 的 \(b=1\) 截断引理同样得到
\(E_{\rm BC}-A/m\ge S>0\)，而 \(\tau\ge2a\) 已使 \(S>\tau\) 无法成立。故所有合法的 (8.0.4) 平方径向修正都保留同一个必要条件 \(S>2a\)。这里比较的是同一组图和同一套子半径，并已单独支付较小整数基线秩的截断；没有把对 \(m\) 合法的半径未经检查用于 \(m_0\)。

**(8.0.5) 的优化凸组合也满足相同基线。** 令
\[
L'=\sum_{h=0}^l s_h^*L_{r_h},\qquad
s_h^*\ge0,\quad\sum_hs_h^*=1,
\]
是原 \(m\) 行候选在 (7.6.5) 中实际验收的解，并设
\[
\beta_k=\frac{L'\cdot(L_{r_k}-L_{r_{k-1}})}{\ell_k}
=m\sum_{h<k}s_h^*.
\]
所以 \(0\le\beta_1\le\cdots\le\beta_l\le m\)。
把同一个 \(L'\) 作为 \(b\) 个独立整数源的评价模度量，其零费用斜率证明给
\[
b^2S\le-b\,L'\cdot L'
+2\int_0^b\min_k
\{L'\cdot L_{r_k}-u\log r_k\}\,du.
\]
由于 \(s_h^*\) 非负，CDT 的凸性论证保证
\(L'\cdot L_r\) 对 \(\log r\) 的斜率递增。完全相同的截断计算得到
\[
bS\le
2L'\cdot L_1-L'\cdot L'
-\sum_k\ell_k g_b(\beta_k).
\]
对 \(1\le b\le m\)，有
\(g_b(\beta_k)\ge\beta_k^2/m\)。另一方面，(7.6.5) 本身及望远镜恒等式给
\[
\frac1m\sum_k\ell_k\beta_k^2
=L'\cdot\sum_k\left(\sum_{h<k}s_h^*\right)
(L_{r_k}-L_{r_{k-1}})
=L'\cdot(L_1-L').
\]
因此
\[
\boxed{
bS\le
2L'\cdot L_1-L'\cdot L'
-\frac1m\sum_k\ell_k\beta_k^2
=L'\cdot L_1.}
\]
右端恰是 (8.0.5) 的修正后几何分子。取 \(b=m_0>0\)，或者在 \(m_0=0\) 时取 \(b=1\)，便得到与前述完全相同的整数基线和必要条件。这个论证没有假设 \(s^*(m)\) 也解较小秩 \(b\) 的方程，也不需要比较不同秩各自优化的 \(s^*\)。使用的是原候选已经给出的一个合法凸组合，再在较小秩上真实截断积分。

上述交数与积分都可以在实际数域接口中按同一组嵌入度量正规化相加。如果候选的子半径或凸组合是在各嵌入分别选择，就逐嵌入使用相同的截断；如果候选使用共同的平均度量和分段参数，就对同一个平均剖面截断。只有候选本身已验收的版本才在此比较，不擅自互换最小值与嵌入平均。

既有半径界给出严格相反的不等式
\[
S\le\log R_M<120/M^2<\frac{2}{m_*d_{\max}}.
\]
当 \(d_{\max}\ge2\)，这由
\(M\ge2Nd_{\max}\) 和
\(15m_*\le15(N-1)/2<2N^2\le N^2d_{\max}\) 得到。
当 \(d_{\max}=1\)，必为单列 \(r=1\)。对 \(N\ge8\) 用
\(15(N-1)/2<N^2\)；剩余五种情形直接代入下表，即可核对严格不等式。

| \(N\) | \(M\) 下界 | \(m_*\) 上界 |
| --- | ---: | ---: |
| 3 | 12 | 1 |
| 4 | 8 | 1 |
| 5 | 20 | 2 |
| 6 | 12 | 1 |
| 7 | 28 | 3 |

因此比较覆盖全部 \(N\ge3\) 和全部有限 dilation 集合。

本结论是对这些明确预算接口的排除：若把 (8.0.3)、(8.0.4) 或 (8.0.5) 按项目既有数域平均框架接入，任何已验收的混合类型证书都不能赢。所需整数基线是把同一评价模度量用于已存在的零费用源行，再按实际较小秩截断积分；没有据此声称任意其他新判据自动具有同一数域推广。

### 14.4 量词与未覆盖的构造

“固定辅助函数”的条件不可删除。例如，选 \(a_L(x)\) 为 \(F^{-1}\) 的前 \(L\) 次截断，则
\[
f_L=a_L(x)H_0,\qquad
\frac{\partial f_L}{\partial g_0}=a_LF=1+O(x^{L+1}).
\]
每个固定 \(L\) 都受到定理 14.2 约束，但其首个正次响应可以随 \(L\) 趋于无穷。若 \(L\) 与 \(p\) 或 moving Hankel 阶一起增长，上述“先固定 \(k\)，再取 \(p\) 足够大”的窗口不再统一。不能把逐个固定对象的下界当作移动族的统一下界。

同样，本节没有排除完整 PV 场以外的新积分或新源、超出旧 \(G_M\) 圆盘的全局单值图、额外的全部共轭消去，以及此处未明确列出的其他几何评价模。第 13 节的全部尖点共轭接口仍是另一条逻辑桥梁；若原关系确能强迫它，就将直接排除原关系。

实际 \(x\) 坐标下的精确系数复核见同目录 check_pv_shifted_prime.py 与 PV_SHIFTED_PRIME_CHECKS.json。它检查 \(H,\theta H,B_{12},B_{12}^2\) 和故意延迟正次响应的 \(a_4H\)，并核对乘 \(n,n^2,n^7\) 后的赋值。有限复核用于发现公式和位移错误；上面的所有素数结论由一般证明承担。

## 15. 真实的关系专属反号返回、移动族与带符号积分

本节转向前述固定对象排除没有覆盖的正向构造。所得结论是一个全阶、全局的返回恒等式，以及实际局部包的留数消去；它还不是负范数预算。尤其不能将局部完整包未经检查地拼成全局纤维分解。

### 15.1 原始 Fourier 支撑给出明确的对偶展开

暂设 \(N\) 为偶数。仍用原关系的整数系数 \(c_a\)，定义奇 \(N\) 周期序列
\[
V(\ell)=
\begin{cases}
c_a,&\ell\equiv a\pmod N,\quad a\in I_N,\\
-c_a,&\ell\equiv-a\pmod N,\quad a\in I_N,\\
0,&\text{其余情形}.
\end{cases}
\qquad
\kappa_N=\frac1{\zeta_N-\zeta_N^{-1}}=\frac1{2i s_N}.
\]
于是 \(U(m)=\kappa_N\sum_{\ell\bmod N}V(\ell)e^{2\pi i\ell m/N}\)。
原始支撑保证 \(V(\ell)=0\) 除非 \(\gcd(\ell,N)=1\)；本节尤其使用了 \(V\) 在偶数处为零。这一性质不是任意奇周期源都具有的。

对格点 Eisenstein 和作 \(S:z\mapsto-1/z\) 变换，得到
\[
(E_U|_3S)(z)
=A+\kappa_N\sum_{\ell,m\ge1}
 V(\ell)(\ell/N)^2e^{2\pi i\ell mz/N}.
\]
这里 \(A\) 是常数，其具体值在下式相消。为核对符号，变换后的格点和为
\[
(E_U|_3S)(z)
=\frac1{(2\pi i)^3}
\sum_{(a,b)\ne(0,0)}\frac{U(b)}{(az+b)^3}.
\]
把 \(a>0\) 与 \(a<0\) 配对，再对 \(b\bmod N\) 作离散 Fourier 展开，正是上述正号的 \(\kappa_N\) 公式。绝对收敛允许这些重排。

令 \(v_d(z)=z g_d(-1/z)\)。由于
\[
(D^2g_d)|_3S(z)
=\frac1d\{(E_U|_3S)(z/d)-(E_U|_3S)(z/(2d))\},
\]
两次积分给实际收敛的等式
\[
\boxed{
v_d(z)=\frac{\xi}{2}z+dA_0+
\kappa_Nd\sum_{\ell,m\ge1}\frac{V(\ell)}{m^2}
\left(e^{2\pi i\ell mz/(Nd)}
-4e^{2\pi i\ell mz/(2Nd)}\right),}
\]
其中
\[
A_0=-\frac{i\pi^2}{4Ns_N}\sum_{a\in I_N}c_a(N-2a).
\]
两个积分常数由同目录 GENERAL_N_SOURCE_ZH.md §6 的实际尖点极限确定；它们不是通过形式积分自行置零。

设
\[
\mathcal A_V(t)=\sum_{\ell,m\ge1}\frac{V(\ell)}{m^2}t^{\ell m},
\qquad
\mathcal B_V(t)=\mathcal A_V(t^2)-4\mathcal A_V(t).
\]
则 \(\mathcal B_V\) 只有奇次数。事实上，若 \(b_n=[t^n]\mathcal A_V\)，由 \(V\) 的奇数支撑有
\(b_{2n}=b_n/4\)，故 \([t^{2n}]\mathcal B_V=b_n-4b_{2n}=0\)。
因此 \(v_d\) 的非多项式部分在 \(t=e^{2\pi iz/(2Nd)}\) 中为奇函数。这是完整 Fourier 级数的身份，不是有限系数拟合。

### 15.2 消去 Tate 常数的两膨胀组合

先取任意 \(d,d_0\)，使 \(4\mid Nd\) 且 \(4\mid Nd_0\)。令 \(M\) 为 \(4,2Nd,2Nd_0\) 的公倍数，\(e=M/4\)，并置
\[
\mathcal K_d=H_d-\frac d{d_0}H_{d_0}.
\]
两个 \(H\) 的常数 \(dA_0\) 精确抵消。因此在 \(\xi=0\) 下，\(\mathcal K_d\) 在实际目标 cusp 全纯且值为零。

更强的是其局部完整惯性迹为零。记
\[
\Phi(z)=F(-1/z)/z=-\frac i2\vartheta_3(z/2)^2.
\]
\(\Phi\) 的周期为 \(4\)，目标局部 \(x\) 纤维的 \(e\) 个分支由
\(z,z+4,\ldots,z+4(e-1)\) 给出。对 \(v_d\) 的振荡部分取平均时，只有满足
\(2n/(Nd)\in\mathbb Z\) 的次数 \(n\) 可能保留。但 \(n\) 为奇数而 \(Nd/2\) 为偶数，所以一个也不保留。于是
\[
\xi=0
\quad\Longrightarrow\quad
\sum_{j=0}^{e-1}H_d\!\left(-\frac1{z+4j}\right)
=e\,dA_0\Phi(z),
\]
从而
\[
\boxed{
\xi=0
\quad\Longrightarrow\quad
\sum_{j=0}^{e-1}\mathcal K_d\!\left(-\frac1{z+4j}\right)=0.}
\]
这是任意原关系方向的恒等式，不需要附加
\(\sum c_a(N-2a)=0\)。

为了取得可迭代的全局反号返回，作具体选择
\[
d_0=\begin{cases}1,&4\mid N,\\2,&N\equiv2\pmod4,\end{cases}
\qquad
d=3d_0,\quad
A=3Nd_0,\quad M=2A,\quad
\mathcal K=H_{3d_0}-3H_{d_0}.
\]
此时 \(4\mid A\)。将 \(z\) 平移 \(A\)，两个 \(v_d\) 的非多项式部分都反号，因为 \(A/(Nd)\) 分别为 \(1\) 和 \(3\)。由 \(\Phi(z+A)=\Phi(z)\)，得到每一列的实际返回
\[
H_d(U_{-A}\tau)
=-H_d(\tau)+\xi F(\tau)
-\left(\frac A2\xi+2dA_0\right)\tau F(\tau),
\qquad
U_{-A}=\begin{pmatrix}1&0\\-A&1\end{pmatrix}.
\]
于是
\[
\boxed{
\mathcal K(U_{-A}\tau)
=-\mathcal K(\tau)-2\xi F(\tau)\left(1-\frac A2\tau\right).}
\]
这里 \(z\mapsto z+A\) 恰对应 \(\tau\mapsto U_{-A}\tau\)，所以式中的平移号和矩阵号一致。
由于 \(F\) 不为零且 \(1-A\tau/2\) 不恒为零，
\[
\boxed{\xi=0\iff \mathcal K(U_{-A}\tau)=-\mathcal K(\tau).}
\]
\(T\) 无条件固定 \(\mathcal K\)。在关系假设下，\(\mathcal K\) 因而在
\[
\ker\{\langle T,U_A\rangle\to\{\pm1\},
\quad T\mapsto1,\ U_A\mapsto-1\}
\]
上单值。这个字符在给出的实际函数返回上定义；不能将它擅自扩成任意模群的字符。特别，旧 \(G_M=\langle T,U_{2A}\rangle\) 只是这个核的一个子群。

这也给出精确的目标零阶。令
\[
a_*=\min\{a\in I_N:c_a\ne0\},\qquad
u=e^{2\pi iz/M},\qquad e=M/4.
\]
偶 \(N\) 时 \(a_*\) 为奇数。上式的非多项式部分为
\(\kappa_N3d_0\{\mathcal B_V(u)-\mathcal B_V(u^3)\}\)，而
\(\Phi=-i/2+O(u^e)\)。在 \(\xi=0\) 下，
\[
\boxed{
\mathcal K(u)=\frac{3d_0c_{a_*}}{s_N}\,u^{a_*}
+O(u^{a_*+1}).}
\]
首项非零。它比单纯目标全纯给出了更多信息，但还没有提供任何全共轭收缩。

### 15.3 对真正移动多项式和微分组合的含义

\(x\) 被 \(U_A\) 固定，所以 \(\partial_x\) 与这个实际返回相交换。因此在 \(\xi=0\) 下，
\[
(\partial_x^j\mathcal K)(U_{-A}\tau)=-\partial_x^j\mathcal K(\tau)
\quad(j\ge0).
\]
对每个移动阶 \(s\)，任意仅含奇总次数单项式的多项式
\[
P_s(\mathcal K,\partial_x\mathcal K,\ldots,\partial_x^{r_s}\mathcal K)
\]
均反号，即使它的次数及 \(r_s\) 随 \(s\) 增长。系数可以属于 \(\mathbb Q(x)\) 或共同系数域 \(K(x)\)，因为这些系数被返回固定。这是第 14 节固定对象下界不能统一覆盖的一类真正 moving 构造。

一个不用导数极点修复的具体子族为
\[
\boxed{
\Psi_s(x)=\frac{\mathcal K(x)^{m_s}}{(1-16x)^{k_s}},
\qquad m_s\text{ 为正奇数},\quad
0\le k_se\le m_sa_*.}
\]
在关系假设下，\(\Psi_s\) 在实际目标 cusp 全纯，且继续反号。
\((1-16x)^{-k_s}\in\mathbb Z[[x]]\)，故这个固定位置的极点修复本身没有新的 Taylor 分母。这个断言没有说 \(\mathcal K^{m_s}\) 的完整移动分母免费，也没有说所有导数多项式自动在 cusp 全纯；后者仍须按实际零极阶验收。

由于 \(e\) 为偶数，局部完整 \(e\) 点包可以配成 \(z\) 与 \(z+A\) 两半；以上反号函数在这个实际包上的迹均为零。此处只断言一个 cusp 邻域内已经给出的分支包，未把它变成整张曲面的全局分区。

### 15.4 有理逆周期的带符号留数身份

令 \(R_s(x)\) 为在原点全纯的有理函数，其普通简单极点为 \(x_j\)，局部留数为 \(r_j\)。例如，可代入同目录 CONTINUATION_ADELIC_ACCELERATION_ZH.md 研究的逆周期 Padé 近似。取一个实际合法的紧域 \(\Omega\)，使所用关系专属函数 \(J\) 在其上单值且全纯；\(J\) 可以是 \(\mathcal K\) 或一个已经修好尖点极点的 \(\Psi_s\)。

设原点 \(P_\infty\) 是域内一个阶数为一的 \(x=0\) 点。若除 \(R_s\) 极点和 \(x=0\) 以外没有其他奇点，留数定理精确给
\[
\begin{aligned}
[x^n](R_sJ)_{P_\infty}
={}&\frac1{2\pi i}\int_{\partial\Omega}
\frac{R_s(x)J\,dx}{x^{n+1}}\\
&-\sum_j\frac{r_j}{x_j^{n+1}}
\sum_{\substack{P\in\Omega\\x(P)=x_j}}e_P\,J(P)
-\sum_{\substack{P\in\Omega,\ x(P)=0\\P\ne P_\infty}}
\operatorname{Res}_P\frac{R_s(x)J\,dx}{x^{n+1}} .
\end{aligned}
\]
其中 \(e_P\) 为 \(x-x_j\) 在 \(P\) 的局部阶数。对普通纤维 \(e_P=1\)；一般情形
\(x-x_j=t^{e_P}v(t)\) 直接给留数 \(e_Pr_jJ(P)/x_j^{n+1}\)。

当 \(x_j\) 的域内纤维恰由完整的、已验收的目标局部包组成，且 \(J\) 在每个包上迹零时，对应的整组极点项对每个 \(n\) 精确消失。这是真实有符号取消，发生在取绝对值之前。它可以消除一部分实际 Padé 极点的留数费用。

以下条件不能省略：

- 若一个包只有一部分在 \(\Omega\) 内，必须保留实际部分和。
- 若其他实际包没有已经证明的返回字符，不能把同一个局部证明复制过去。
- \(U_4\) 一般不正规化 \(G_M\)，所以局部惯性包不自动给出 \(X_M\) 上的全局纤维划分。
- 扩大单值曲面后新增的全部 \(x=0\) 点仍给最后一行的留数；反号分支甚至可能使未加权总迹为零，而不是原点系数。

因此上述身份不能被简写成一个尚未验收的“无极点 Heine 积分”。每个实际轮廓仍须列出它包含的所有极点分支与原点分支。

### 15.5 同一反号字符内的整数源基线

存在一个必须保留的严格校验。对上述 \(d=d_0,3d_0\)，将共同算子 \(\mathcal L\) 用于 15.2 的逐列返回。两个额外项 \(F,\tau F\) 都被 \(\mathcal L\) 消去，且 \(x,s,\mathcal L\) 被 \(U_A\) 固定。因此
\[
\boxed{S_d(U_{-A}\tau)=-S_d(\tau)}
\]
**无条件成立**。每个 \(S_d\) 都是非零代数函数，属于 \(\mathcal O_K[[x]]\)，\(T\) 固定它，而且它在目标 cusp 全纯。它具有与关系假设下的 \(\mathcal K\) 相同的反号字符和完整局部包迹零性质。

令 \(S_{\mathcal K}=S_{3d_0}-3S_{d_0}=s\mathcal L\mathcal K\)。它无条件具有相同的非零原点首阶与同一目标零阶 \(a_*\)；目标首系数为
\[
\left(\frac{a_*}{e}\right)^2
\frac{3d_0c_{a_*}}{s_N}.
\]
后一个式子可直接把 15.2 的局部首项代入 \(s\mathcal L\) 得到；\(\xi\) 对应的齐次项被算子消去，所以源结论不依赖 \(\xi=0\)。

同时
\[
S_d/F\in\mathcal O_K[[x]]
\]
且不是有理函数：\(F\) 是非代数的齐次周期，而非零 \(S_d\) 是代数函数；若商有理就迫使 \(F\) 代数。若 \(R_s\) 匹配 \(F^{-1}\) 的前 \(L_s\) 次，则 \(R_sS_d\) 的同一段 jets 正是 \(S_d/F\) 的整数 jets。因而只使用反号、目标零阶、整性和局部包迹零的统一“容量小于一”结论，若声称足以使这一段实际 Hankel 在所有所需阶数上趋于零，就会同样错误地强迫非有理整数级数 \(S_d/F\) 有理。这个检验针对完整的同一 jets 与同一评价泛函，不把不同对象的范数混合比较。

这没有否定 \(\mathcal K\) 的实际相位可能更强。它严格规定了尚须证明的新输入：必须利用这个周期积分自身的带符号核或完整共轭预算，而不能把迹零身份本身当作足够的解析小量。

### 15.6 自伴随核给出的关系专属矩恒等式

记 \(a=1/16\)。沿 \(0<x<a\) 的原实分支，有
\[
F(x)=\frac1\pi\log\frac{16}{1-16x}+o(1),\qquad
\lim_{x\uparrow a}sH_d'(x)=\frac{\xi}{2\pi}.
\]
第二式也可直接由目标展开求出：\(H_d-\xi F/2\) 在有限分歧参数中全纯，其非恒定项对 \(s\partial_x\) 的贡献趋零。原点的 \(sH_d'\) 为零。

因为 \(\mathcal L=(s\partial_x)'-4\) 自伴随，对任意多项式 \(P\)，分部积分精确得到
\[
\boxed{
\int_0^a\left(P(x)\frac{S_d(x)}{s(x)}
-H_d(x)\mathcal LP(x)\right)\,dx
=\frac{\xi}{2\pi}P(a).}
\]
两端积分都收敛。目标处 \(S_d/s=O((a-x)^{\alpha-1})\)，其中 \(\alpha>0\)；\(H_d\) 最多有对数增长。边界项
\(s(PH_d'-H_dP')\) 在 \(a\) 恰为右端，在 \(0\) 为零。

例如，令 \(P_n(x)\) 表示 \(n\) 次 Legendre 多项式在 \(1-32x\) 的值。则
\[
\mathcal LP_n=-4(2n+1)^2P_n,\qquad P_n(a)=(-1)^n,
\]
所以
\[
\boxed{
\int_0^a P_n\,S_d/s\,dx
+4(2n+1)^2\int_0^a P_nH_d\,dx
=\frac{(-1)^n\xi}{2\pi}.}
\]
对 \(\mathcal K=H_{3d_0}-3H_{d_0}\) 与 \(S_{\mathcal K}\) 的同一式，右端变成
\(-\xi P(a)/\pi\)。

另取齐次解 \(\widetilde G=F\log q\)，其目标值为 \(-\pi\)，得到
\[
\boxed{\int_0^a\widetilde G(x)S_d(x)/s(x)\,dx=-\xi/2.}
\]
这也是 \(sW(\widetilde G,H_d)\) 的两个端点值之差。

这些式子是真正关系专属的带符号积分身份。然而把多项式 \(P\) 的次数升高，并未产生独立的新周期条件：右端仅依赖于一维商
\(\mathbb Q[x]/(x-a)\)。所有满足 \(P(a)=0\) 的积分等式无条件成立。若以这些测试多项式搭建 moving Hankel，必须进一步证明实际核的相位收益；不能把同一个边界泛函的重复测试说成越来越多的独立正交条件。

### 15.7 奇数分母到偶数分母的可逆有理搬移

这节保证正向返回构造覆盖每个原始 \(N\)，不预先假设 \(N\) 为偶数。若 \(N\) 为奇数，在原始奇 Fourier 空间中定义
\[
(\mathscr PV)(m)=V(2m).
\]
在基 \(\sin(2\pi am/N)/s_N\) 中，\(\mathscr P\) 是有理的带符号置换。取 \(\ell\) 使 \(2^\ell\equiv1\pmod N\)，则
\[
\mathscr B=\frac12\mathscr P-I,\qquad
\boxed{
\mathscr B^{-1}
=-\frac1{1-2^{-\ell}}\sum_{j=0}^{\ell-1}2^{-j}\mathscr P^j.}
\]
特别 \(\mathscr B\) 可逆。给定原始非零源 \(U\)，令
\(V=\mathscr B^{-1}U\)，并定义
\[
U'(m)=\frac{s_N}{s_{2N}}(-1)^mV(m).
\]
若 \(V=\sum v_a\sin(2\pi am/N)/s_N\)，则
\[
U'(m)=
\sum_{a\in I_N}(-v_a)
\frac{\sin(2\pi(N-2a)m/(2N))}{s_{2N}}.
\]
\(a\mapsto N-2a\) 是 \(I_N\to I_{2N}\) 的双射，故 \(U'\) 由一个非零有理原关系方向编码。这没有引入非原始 Fourier 频率。整数搬移可以完全写出：令
\[
Q=2^\ell-1,\qquad
c''_{N-2a}=\sum_{j=0}^{\ell-1}2^{\ell-j}
(\mathscr P^jc)_a\in\mathbb Z.
\]
由于 \(QV=-\sum_{j<\ell}2^{\ell-j}\mathscr P^jU_c\)，这个方向恰为 \(Q\) 倍的 \(U'\) 方向，而且必非零。

绝对收敛允许按奇偶项分组：
\[
\sum_{m\ge1}\frac{(-1)^mV(m)}{m^2}
=\frac12\sum_{m\ge1}\frac{V(2m)}{m^2}
-\sum_{m\ge1}\frac{V(m)}{m^2}
=\sum_{m\ge1}\frac{U(m)}{m^2}.
\]
因此
\[
\boxed{\xi_{2N}(U')=\frac{s_N}{s_{2N}}\xi_N(U).}
\]
零关系严格等价，非零有理方向不会消失。对于上述完全显式的整数方向，
\[
\xi_{2N}(c'')=Q\frac{s_N}{s_{2N}}\xi_N(c),\qquad
\ell_{2N}(c'')=Q\,\ell_N(c).
\]
这里最后的 \(\ell_N(c)=s_N\xi_N(c)/2\) 是原 Lobachevsky 线性形式，与前文的整数 \(\ell\) 不同。

于是任意原始分母可先保留偶数 \(N\)，或将奇数 \(N\) 显式搬到 \(2N\)，再使用 15.2 的 \(d_0,3d_0\) 构造。此搬移只建立候选构造的统一覆盖，未据此证明任何非零方向的周期不为零。

### 15.8 精确复核与未闭合的量

同目录 check_signed_return.py 与 SIGNED_RETURN_CHECKS.json 的 24 组偶分母、22 组奇分母检查全部通过。它复核以下纯有理身份：偶分母原始支撑下 \(\mathcal B_V\) 的偶系数全部相消；共同 \(u\) 坐标的两膨胀振荡部分只有奇次数且具有指定非零首项；奇数 \(N\) 上 \(\mathscr B^{-1}\) 的精确带符号置换公式与原始频率搬移。所有计算使用整数或 Fraction，没有把未知的 \(\xi=0\) 当作可以数值采样到的事实。

全阶返回由 15.1 的收敛 Fourier 展开证明，真实留数由 15.4 的合法轮廓假设证明；有限复核只检查公式归一化和变换符号。最后仍须对一个明确的 moving 对象证明关系专属的足够相位消去，并控制同一个对象的全部共轭和真实分母。本节没有将这些未完成的估计写成结论。

## 16. 来源与复核范围

共同源、theta 归一化、原关系尖点等价、旧圆盘估计使用前两份同目录证明。第 2—8 节把已有 \(N=12\) 机制推广并验收到全 \(N\)；第 11—14 节给出明确有理函数域内的分类、实际混合分母下界与全部 cusp 共轭的固定域结论。第 15 节给出实际全阶反号返回、全分母搬移、moving 族、带符号留数与自伴随边界身份，并保留其未闭合的范数条件。对已有特例公式保留其原始来源，不以换记号重复计数。

CDT 分母定义及 capped 费用来自 F. Calegari、V. Dimitrov、Y. Tang，The linear independence of 1, ζ(2), and L(2,χ−3)，Theorem 8.0.1、(8.0.2)、Remark 8.0.6：
https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf 。

奇权 Eisenstein Eichler 积分的定义和变换背景可核对 B. Berndt、A. Straub，On a secant Dirichlet series and Eichler integrals of Eisenstein series，§5：
https://arxiv.org/pdf/1406.2273 。本稿所需类注入已在第 3 节自足证明。

有限系数计算只能复核行消去与分母公式；关于所有阶数和实际独立性的结论由第 3—6 节论证承担，不能以有限矩阵秩替代。

