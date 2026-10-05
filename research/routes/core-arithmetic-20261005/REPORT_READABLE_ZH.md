# 直接攻击饱和商的共同理想：全阶质量必要条件、实际完整费用与截断乘法缺陷

> 项目维护的排版阅读版。原稿 [REPORT_ZH.md](REPORT_ZH.md) 保持原字节；本文保留全部数学正文，仅修正公式分隔符和纯文本公式的显示，补齐稳定锚点与证据导航。原稿的执行与查阅声明属于提交者；本机接入基线为 `a3ad423`，实际核验范围及复算布局见[接入记录](../../../history/docs/core-arithmetic-intake-2026-10-05.md)。

日期：2026-10-05。继承输入固定为仓库 `995355a9c74885918bfaeea7ea8a495dbc952b1f` 及本对话此前两份研究包。

**一般 Milnor 猜想和 N=12 的完整有理线性无关性仍未证明。** 本轮直接处理有限处算术，不增加辅助阶数，不更新远端。下文全阶命题是本轮给出的证明，尚未经外部独立审定；不声称文献优先权。

本轮没有得到所需的真实分母上界。实际产物是：

1. 对同一个饱和商给出全阶算术质量不等式；在此前明确的 N12 全方向规范下，任何达到现有解析门槛的子列，必须由小素数正 Smith 质量与大素数共同理想抵扣合计支付至少约 `4494.122046 n^2`。
2. 对原 n=1、d=19 模型补齐内部行列式、完整分子及全部小素数的算术分拆。原完整分子、分母在 p>45 上的共同理想恰为单位理想；正 Smith 小素数质量精确为 `log(2^70 5^12 11 13^7 23^4)`。
3. 证明压缩乘法不允许免费约掉公共多项式 S：对所有该规范下的 N12 方向，真实缺陷的秩位于 `96n+8` 与 `96n+40` 之间。n=1 旧模型的实际秩精确为136。

这些是必要条件、精确实例和受限接法排除；不是一个已经通过的整数范数矛盾。

<a id="fixed-object"></a>

## 1. 固定对象和算术量

令 K 为原全实数域，r=[K:Q]。固定原非零整数方向 q 及原正则化多项式

$$
G_q=R/D,\qquad RS\equiv\lambda\pmod D,\qquad
\rho=R^2S/D,\qquad W=DS\in\mathcal O_K[t].
$$

D 在每个实嵌入的 [0,1] 上严格正，S 也严格正。记 w=deg W。采用此前相同的饱和内部

$$
\frac{D(xy)}{R(xy)}K[x,y]_{\deg_x,\deg_y<d_n},\qquad
 d_n=Mn+O_{M,q}(1),
$$

边界为 (1,x^M,...,x^{Mn},y^M,...,y^{Mn})，维数 s_n=2n+1。原完整有限矩阵为 A_n^0，内部矩阵为 G_{d_n}，定义

$$
\Gamma_n=\det A_n^0,\quad \Delta_n=\det G_{d_n},\quad b_n=\Gamma_n/\Delta_n.
$$

本稿不更换 b_n。

对 d=d_n，令一变量 Hilbert 矩阵 C_d=(1/(i+j+1))_{0\le i,j<d}，参考矩阵 H_d=C_d\otimes C_d。实际内部和其左归一化为

$$
(G_d)_{(i,j),(k,l)}=
\sum_{a=0}^w\frac{W_a}{(i+k+a+1)(j+l+a+1)},\qquad
\mathscr A_d=H_d^{-1}G_d.
$$

左归一化只用于跟踪同一矩阵的算术，不把 det $\mathscr A_d$ 当成新的辅助数。

令 T_n=2d_n+w-1；取 n 充分大，使其也覆盖边界和交叉条目的显示分母。此前的饱和截断满足此条件。记 $\mathscr A_d$ 在素理想 P 处的 Smith 指数为 e_{P,i}，允许负值。定义

$$
\begin{aligned}
P_n&=\sum_{p\le T_n}\sum_{\mathfrak P\mid p}
 f_{\mathfrak P}\sum_i\max(e_{\mathfrak P,i},0)\log p,\\
G_n&=\sum_{p>T_n}\sum_{\mathfrak P\mid p}
 f_{\mathfrak P}\min(v_{\mathfrak P}\Gamma_n,v_{\mathfrak P}\Delta_n)\log p,\\
H_{\mathrm{fin},n}&=\log N\mathfrak d_K(b_n).
\end{aligned}
$$

G_n 仅在 $\Gamma_n$ 非零时使用；在原关系假设下，已有 Gram 正定性保证 $\Gamma_n$ 非零。p>T_n 时 $\Gamma_n$、$\Delta_n$ 均整，所以 G_n 非负。

**P_n 和 G_n 不是同一个东西。** P_n 是固定左归一化矩阵的小素数正 Smith 质量；G_n 是原两个行列式的大素数共同理想。不能把 P_n 改写为原 Gamma/Delta 的小素数 gcd。

<a id="upper-half-smith"></a>

## 2. 全阶上半素数带引理

### 2.1 陈述

固定避开 K 的分歧素数和 W_w 范数素因子的素数 p，取

$$
d+w<p<2d.
$$

置

$$
u=p-d-w,\qquad l=d-u=2d-p+w,\qquad l_0=2d-p.
$$

则对每个 P|p，G_d 的负 Smith 指数恰为

$$
-2:\ l^2\ \hbox{个},\qquad
-1:\ 2l(d-l)\ \hbox{个}.
$$

剩余指数非负；不假设它们为零。因此负质量为 2dl。

参考矩阵 H_d 的负质量恰为 2dl_0。由矩阵乘积的负质量次可加性，得到

$$
\boxed{E_{-,\mathfrak P}(\mathscr A_d)\ge 2wd.}\tag{2.1}
$$

这是对完整实际矩阵的断言，没有省去正 Smith 层，也没有引用实正性替代局部单位条件。

### 2.2 两层的证明

将一变量指数分成低段 0,...,u-1 和高段 u,...,d-1。因为 p>d+w，所有整数积分分母小于2p；单个分母至多含一个p。任何至少有一个低段指数的 Cauchy 条目都整，因为

$$
(u-1)+(d-1)+w+1=p-1.
$$

因此 p^{-2} 项仅位于高×高对高×高的 l^2 阶块。将高段列反向排序后，该块的模p首项为

$$
\sum_{a=0}^w W_a J^{w-a}\otimes J^{w-a},
$$

其中 J 为长度 l 的下移幂零矩阵。这是下三角矩阵，全部对角元为单位 W_w，所以模p可逆。故恰有 l^2 个指数为 -2。

消去这块时，所有耦合至它的其余项至多是 p^{-1}，其逆带 p^2，所以对其余块产生的修正均整。剩下的两个 p^{-1} 主块分别为低×高和高×低，每块维数 ul。

在高段反向列序下，低×高块的模p首项是块三角矩阵，对角块都是

$$
W_w\left(\frac1{i+j+w+1}\right)_{0\le i,j<u}.
$$

这一个变量 Cauchy 矩阵的全部分母都在1和p-1之间，Vandermonde 差也非零模p；Cauchy 行列式公式故给单位行列式。因此恰有 ul+ul 个指数为-1。其余低×低块整，消元不制造负层。证明完毕。

对于 H_d，先对一变量 C_d 使用 Cauchy 行列式：它有 l_0 个指数-1，其余为0。取张量后得到所述 2dl_0 负质量。

最后，对任意可逆矩阵 X,Y，在 DVR 的标准格 L 上定义

$$
E_-(X)=\operatorname{length}((L+XL)/L).
$$

由 L+XYL 包含于 L+XL+XYL，以及 X 给出的格同构，得

$$
E_-(XY)\le E_-(X)+E_-(Y).
$$

应用于 G_d=H_d $\mathscr A_d$，即得 (2.1)。

### 2.3 固定实际矩阵的两层核验

没有增加 n。仍取旧模型 n=1、d=19、w=8，在 p=37 的两个实际分支上，用模p^2的精确整数消元得到：

| 矩阵 | -2指数个数 | -1指数个数 | 负质量 |
|---|---:|---:|---:|
| G_d | 81 | 180 | 342 |
| H_d | 1 | 36 | 38 |
| $\mathscr A_d$ | 64 | 176 | 304 |

304=2wd，恰达到 (2.1) 的下界。该计算核验固定实例；全阶量词来自上面的证明。

<a id="arithmetic-mass"></a>

## 3. 全局算术质量不等式

为每个实嵌入选取固定 c_sigma>0，使 sigma W(t)≥c_sigma（0≤t≤1）。由 Gram 比较，

$$
\log|N_{K/\mathbb Q}\det\mathscr A_d|
\ge d^2\sum_\sigma\log c_\sigma.\tag{3.1}
$$

记完整正、负 Smith 质量为 E_+(d),E_-(d)。乘积公式精确给

$$
E_+(d)-E_-(d)=\log|N\det\mathscr A_d|.\tag{3.2}
$$

对上半带求和，并保留所有其他素数的非负贡献，得到有限形式

$$
E_+(d)\ge
2rwd\sum_{\substack{d+w<p<2d\\p\notin\mathcal S}}\log p
+d^2\sum_\sigma\log c_\sigma.\tag{3.3}
$$

$\mathcal S$ 是前述固定有限坏集。由素数定理和分部求和，带内 theta 差为 d+o(d)，从而

$$
E_+(d)\ge
\left(2rw+\sum_\sigma\log c_\sigma\right)d^2+o(d^2).\tag{3.4}
$$

这里仅使用普通素数定理，不需要素数短区间猜想；出处可查 NIST DLMF §27.12。

当 p>T_n 时，H_d 及其逆均整可逆，G_d 整。因此 $\mathscr A_d$ 没有负指数，而且该处的正质量等于 v_P $\Delta_n$。置 F_{>T}($\Delta_n$) 为这些值的范数对数和，则

$$
E_+(d)=P_n+F_{>T}(\Delta_n),\qquad
H_{\mathrm{fin},n}\ge F_{>T}(\Delta_n)-G_n.
$$

由此得到本轮的全阶结论：

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n\ge
\left(2rw+\sum_\sigma\log c_\sigma\right)d_n^2+o(d_n^2).
}\tag{3.5}
$$

有限形式同样成立，只需将右端换为 (3.3)。它是同一个饱和商的算术不等式，并非原 M-step Mellin 商的三次质量定理。

### 3.1 每个可能 N12 关系方向的明确责任

使用上一轮已经给出的规范：q=(a,b)，Q=|a|+|b|，u=a+b，v=a-b，

$$
R=u(1+t^2)+\sqrt3vt,\quad D=t^4-t^2+1,
$$

$$
S_0=u(t^2-2)+\sqrt3v(t-t^3),\quad
S=S_0+4QD,\quad \lambda=-12ab.
$$

可能关系必有 ab<0、u≠0，因此 Q≥3。两嵌入均有 S≥Q/3、D≥3/4，故 W≥Q/4。这里 w=8、r=2、d_n=12n+7。于是 (3.5) 给

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n
\ge[4608+288\log(Q/4)]n^2+o_q(n^2).
}\tag{3.6}
$$

右端对全部可能关系统一不小于

$$
[4608+288\log(3/4)]n^2+o_q(n^2)
=4525.147563133887\ldots n^2+o_q(n^2).
$$

沿任何满足现有充分目标

$$
H_{\mathrm{fin},n_j}\le(\mathscr C_{12}-\eta)n_j^2,
\quad \eta>0,\quad
\mathscr C_{12}=31.0255170968143\ldots
$$

的子列，必须有

$$
\boxed{
P_{n_j}+G_{n_j}
\ge(4494.122046037073\ldots+\eta)n_j^2+o_q(n_j^2).
}\tag{3.7}
$$

**不得删除 P_n，也不得删除 G_n。** 此结果不证明 H_fin 至少为4525 n²；它恰恰保留了可能承担该质量的小素数正层和大素数共同因子。它是必要责任，不是已完成的补偿，也不是饱和路线失败定理。

### 3.2 与旧固定实例的区别

后面的精算继续使用 q=(1,-2)、S=S_0+3D，不改成S_0+12D。该旧对象有两嵌入 W≥15/16，所以自身的质量常数为

$$
144[32+2\log(15/16)]=4589.412905912380\ldots.
$$

它自身达到31.025517门槛需要至少4558.387388815566的补偿系数。新一般规范与旧固定对象各自计费，绝不混合它们的分母和常数。

<a id="actual-common-ideal"></a>

## 4. 旧 n=1 实例：直接计算真正的共同理想

### 4.1 补算的对象

上一轮通过解线性方程得到了完整商，但没有计算两个内部行列式及其与完整分子的共同理想。本轮补算它们。

仍采用交换对称分块，内部维数分别190、171，边界维数分别2、1。L=lcm(1,...,45)^2。对每块记

$$
\delta_\pm=\det(LG_\pm),\quad
\gamma_\pm=\det(LA^0_\pm),\quad
b_\pm=\frac{\gamma_\pm}{L^{s_\pm}\delta_\pm}.
$$

所有这些行列式在 Z[sqrt3] 中。Bareiss 分数自由消元逐次验证精确整除；不使用浮点行列式。两个 det 文件提供完整整数对。另在3个素数的两个分支上重算行列式交叉核对；此前提供的解向量仍以1102个整数等式独立验收。

### 4.2 共同理想的精确公式

若 x=A+B√3、y=C+E√3 为整元素，两个乘法矩阵的横拼为

$$
\begin{pmatrix}A&3B&C&3E\\ B&A&E&C\end{pmatrix}.
$$

其列格就是理想 (x,y) 的整基格，故

$$
N(x,y)=\gcd(|A^2-3B^2|,|C^2-3E^2|,
|AE-BC|,|AC-3BE|).
$$

这是理想范数，不是一般地用 gcd(Nx,Ny) 替代共同理想。

p>45 时 L 是单位。于是这里测量的 (gamma,delta) 与原 (Gamma,Delta) 的共同理想完全相同。若采用另一套附加列清分母，其人为公共因子不计为本稿的收益。

### 4.3 结果

| 对象 | 内部行列式在p>45的正范数质量 | 共同理想的p>45部分 | 最终商的p>45分母质量 |
|---|---:|---:|---:|
| 对称块 | 7676.919606057626 | 1，故对数0 | 7676.919606057626 |
| 反对称块 | 6908.288293683455 | 1，故对数0 | 6908.288293683455 |
| 原完整商 | 14585.207899741081 | 1，故对数0 | 14585.207899741081 |

所有“大素数部分”先作为完整整数计算，表中只展示对数。两个块的大素数范数整数互素，因此也没有跨块抵扣。

这是一个严格结论：**该固定实例的每一个 p>45 内部分母素理想都存活到最终分母，没有遗漏少量约消。** 未分解大整数。

对反对称块，任一这样的素理想处，完整带一维边界的矩阵整可逆而内部矩阵奇异，所以内部模该素理想的核恰为一维，边界耦合非零。对称块的对应亏秩至多2。因此已有“只保留最后s个Smith因子”的一般引理在这些地方并不再削去成本：非单位部分已经处于这最后几个因子中。

该结论只针对该固定旧对象；不外推到所有n、所有q或未知的实际关系方向。

<a id="small-prime-ledger"></a>

## 5. 同一实例的完整小素数正 Smith 质量

$\mathscr A_d$ 的坐标分母只涉及p≤45。为每个这样的p，使用 Z_p 上的限制标量矩阵计算全部负 Smith 层；其维数为722，覆盖分裂、惰性和分歧素数。无需在p=2、3假定不分歧。

每处所需精度为 2 floor(log_p45)，足以确定所有负指数。再从精确 det($\mathscr A_d$) 的范数赋值，用 E_+−E_−=v_pNdet 恢复正质量。这没有用有限精度猜测任意高正Smith指数。

| p | 负质量 E_- | det范数的赋值 | 正质量 E_+ |
|---:|---:|---:|---:|
|2|940|-870|70|
|3|542|-542|0|
|5|524|-512|12|
|7|152|-152|0|
|11|228|-227|1|
|13|456|-449|7|
|17|0|0|0|
|19|0|0|0|
|23|304|-300|4|
|29|608|-608|0|
|31|608|-608|0|
|37|608|-608|0|
|41|380|-380|0|
|43|228|-228|0|

因此

$$
\boxed{P_{\le45}=\log(2^{70}5^{12}11\cdot13^7\cdot23^4)
=100.7280752271511\ldots,\qquad G_{>45}=0.}
$$

完整费用平衡为

$$
\begin{aligned}
E_-&=13654.986477371494\ldots,\\
\log|N\det\mathscr A_d|&=1030.949497596739\ldots,\\
E_+&=P_{\le45}+F_{>45}(\Delta)
=14685.935974968232\ldots.
\end{aligned}
$$

程序把 E_+−E_−=log|Ndet| 还原成整数乘积恒等式验证。浮点的约10^-12差只是展示舍入，不用于验收。

该表给出了实际补偿通道的位置；不能把n=1的100.728当作所有n的增长常数。第3节的渐近责任也不能去掉低阶误差直接套在n=1上。

<a id="compression-defect"></a>

## 6. 为什么公共多项式 S 不能直接约掉

### 6.1 精确等式

在标准 L²([0,1]^2) 中，令 V_d 为两个变量次数均小于d的多项式空间，P_d 为正交投影，Q_d=I−P_d。记 mu_F 为乘以F(xy)的算子，压缩乘法为 M_F=P_d mu_F|V_d。

原内部的 Hilbert 左归一化恰为 M_{DS}。原交叉列具有 M_S f 的形式，其中 f=RB_j 属于V_d。希望先把S消掉，需要处理下列真实等式：

$$
\boxed{
M_{DS}=M_S M_D+E_d,\qquad
E_d=P_d\mu_S Q_d\mu_D|_{V_d}.
}\tag{6.1}
$$

E_d 来自截断后丢失的多项式分量，不等于零。原线性方程准确为

$$
(M_SM_D+E_d)x=M_S f,
$$

而不是M_Dx=f。由于M_S在实嵌入正定可逆，也可写成

$$
(M_D+M_S^{-1}E_d)x=f.
$$

这保留了余项，不能把M_S^{-1}的算术成本删除。

### 6.2 全阶秩定理

假设degD=degS=a，d≥a。令 A=Q_d mu_D|V_d、B=Q_d mu_S|V_d。由于最高次项不能被较低次项取消，

$$
\ker A=\ker B=V_{d-a},\qquad
\operatorname{rank}A=\operatorname{rank}B=2ad-a^2.
$$

两者的像都位于 V_{d+a}⊖V_d，后者维数为2ad+a²。E_d=B^*A。由该空间的非退化正定内积以及秩不等式，

$$
\boxed{
\max(0,2ad-3a^2)\le\operatorname{rank}E_d\le2ad-a^2.
}\tag{6.2}
$$

证明也可直接数维：B^*的核在该外部空间中维数为2a²，故A的像最多损失2a²维。

在此前N12全方向规范及旧固定模型中，a=4，d=12n+7。因此

$$
\boxed{96n+8\le\operatorname{rank}E_{d_n}\le96n+40.}\tag{6.3}
$$

这对每个固定方向、每个n≥1成立。原边界只有2n+1维，所以无法把整个E_d当作一个秩≤2n+1的内部修正。这只排除该低秩接法；通过更大空间、不同算术结构或完整余项继续处理并未被排除。

中途曾得到更弱的24n+7下界，最终采用(6.3)。

### 6.3 原n=1矩阵的准确秩

在p=1009的一个合法sqrt3分支上，对全部361维实际矩阵计算E_d，得到模p秩136。所有分母在该处是单位，所以特征零秩至少136；(6.2)同时给上界136，故

$$
\operatorname{rank}_K E_{19}=136.
$$

该核验保留实际D、S，未用任意随机矩阵代替。225个本来就处于V_{15}的输入列精确为零；其余136个方向全部活跃。

**秩本身不提供共同理想的大小。** 本节排除免费消S和过小的内部修正，不将非零秩转写成分母增长下界。

<a id="open-arithmetic"></a>

## 7. 这次没有完成什么

没有证明足够的 P_n 或 G_n 的上下界来形成整数范数矛盾。第3节是必要质量定理，不能倒过来当作已获得巨大抵扣。

没有将固定n=1的G_{>45}=0外推成所有n的G_n=0。也没有将该测试方向当作实际存在的周期关系。

没有证明其他构造全部失败；没有把本稿饱和商的算术转借给原M-step、Jacobi、tensor或source。原作者本轮没有修改MAIN或BLOCKER；项目接入仅补充MAIN导航，数学正文及BLOCKER原命题保持。

<a id="evidence"></a>

## 8. 复算与证据

继承的原矩阵和解在项目中复用[前包](../continuation-20261005/README.md)，原字节未改动。运行时按[覆盖收据](INTAKE_REPLAY.json)恢复 `input/Lobachevsky_continuation_20261005/`，步骤见[接入记录](../../../history/docs/core-arithmetic-intake-2026-10-05.md#replay-layout)。

复算本轮证据：

```bash
python core_checks.py
python local_mass_check.py
for p in 2 3 5 7 11 13 17 19 23 29 31 37 41 43; do
  python small_prime_audit.py "$p"
done
python verify_ledger.py
```

`core_checks.py` 读取提供的两个精确det文件、原矩阵和原解，验证共同理想、实际缺陷秩及原整数方程。

需要从头重算内部行列式时：

```bash
g++ -O3 -std=c++17 det_quadratic.cpp -lgmpxx -lgmp -o det_quadratic
./det_quadratic input/Lobachevsky_continuation_20261005/minus.matrix minus.det
./det_quadratic input/Lobachevsky_continuation_20261005/plus.matrix plus.det
```

程序按短的同步计算段保存checkpoint。退出码2表示已保存部分状态，需要再次执行同一命令；退出码0表示完成，其他非零值表示错误。每一步都在Z[sqrt3]内验证整除；两块合计验证1,943,985次二次域精确除法，合3,887,970个整数整除。

以上执行说明来自原稿。本机四个Python程序、全部14个小素数及账本核验均通过；另以维护者新增的[Python全量验证器](verify_determinants.py)重算两个内部行列式，3,887,970次整数整除全部通过，与冻结det逐项一致。原C++因本机缺少GMP头文件未编译成功；环境与完整验收范围见[接入记录](../../../history/docs/core-arithmetic-intake-2026-10-05.md)。未进行外部独立数学审稿、完整仓库重放、无限阶计算或更高n的扫描。

<a id="sources"></a>

## 9. 来源

- 本对话此前的 `Lobachevsky_continuation_20261005/REPORT_ZH.md` §§2–4：同对象解析估计、全N12方向规范、固定n=1原矩阵及解。
- 仓库固定提交的 `research/routes/method-fusion-20261004/INTEGRATION_REPORT_ZH.md`：原饱和构造。
- 仓库固定提交的 `research/routes/parity-denominator-20261004/BORDER_DETERMINANT_IDEAL_CANCELLATION_ZH.md`：已有一般边界阶Smith约消；本稿没有将它登记成新引理。
- NIST DLMF §27.12：普通素数定理，https://dlmf.nist.gov/27.12 。本稿第2节实际局部两层证明与第3节饱和商的组合估计在本文给出。

另查阅了 Ariznabarreta–Mañas 的多变量Darboux/Christoffel论文元数据及摘要（arXiv:1503.04786），没有援引其未审读的正文定理来证明本文算术结论。
