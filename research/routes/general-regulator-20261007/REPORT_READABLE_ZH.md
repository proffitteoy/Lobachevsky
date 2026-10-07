# 一般圆分分母的 regulator 攻坚：完整谱、锥障碍与复体积冗余

> 维护说明（2026-10-07）：完整阅读副本保留全部提交正文，只补说明、稳定锚点与数学分隔符规范。原件为 [REPORT_ZH.md](REPORT_ZH.md)。原稿中的“已读取”和“上一条回复”表示提交者来源审读及提交过程，不自动代表维护者本机复算或当前排序；维护者正文、程序与选定一手来源核对见[统一接入记录](../../../history/docs/general-three-intake-2026-10-07.md)，指纹及实际执行见[统一收据](../general-regulator-20261007/INTAKE_REPLAY.json)。主猜想及 N12 完整无关性仍未证明；当前对象见[证明地图](../../structural-period/ACTIVE_PROOF_MAP_ZH.md)。


日期：2026-10-07。对象：每个固定整数 $N\ge3$ 的 Milnor–Lobachevsky 猜想，覆盖每个固定非零有理方向。本文不把数个分母的实验替代一般量词。

**结论状态：主猜想未证明。** 本轮对上一条回复提出的 regulator 锥、complex volume / Chern–Simons 和 Galois 传递三个接口进行了实际推导。得到一般分母完整 regulator 的显式谱和定量下界；统一闭锥及统一角间隙方案受到严格排除；复 regulator 在原圆分类上没有新增独立的实部；一般线性 Galois 滤波不能自动传播单坐标零点。

完整 regulator 的定性非退化和圆分 Bloch 基是既有理论。本轮谱公式、显式常数、整数方向构造和接口限制均在下文推导，不主张首创性，尚未经外部独立审定。它们没有被标为主猜想的剩余缺口已经缩小。

## 0. 本轮输入与未改动的对象

承接上一轮 `lobachevsky_general_volume_20261007/REPORT_ZH.md`，SHA-256 为

`b3061bae4c965c524f386218ee65be925027aa2858196072ff9ffd47a1d302c5`。

重新读取远端 `proffitteoy/Lobachevsky/research/status.md`，文件 blob SHA 为

`3823b5f4989fa8a46cf4fe456bd72288fa4946c8`。

该状态页仍区分指定嵌入的实周期关系、全部嵌入的代数辅助数以及各方法的真实算术费用。本轮没有替换原 Rodrigues 辅助数，没有改写 MAIN 或 BLOCKER，也没有修改远端仓库。

## 1. 固定目标、Bloch 类与完整体积矩阵

令

$$
G_N=(\mathbb Z/N\mathbb Z)^*,\qquad
I_N=\{a:0<a<N/2,\ (a,N)=1\},\qquad r=\varphi(N)/2,
\qquad \zeta=e^{2\pi i/N}.
$$

取 $F_N=\mathbb Q(\zeta)$。$D$ 表示 Bloch–Wigner 函数。对 $a\in I_N$，

$$
d_N(a)=D(\zeta^a)=2\Lambda(\pi a/N)>0,
\qquad d_N(-a)=-d_N(a).
\tag{1.1}
$$

单位根在 $F_N^*\otimes\mathbb Q$ 中为零，故 $[\zeta^a]$ 的 Bloch 边界在有理化后为零。写

$$
\beta(q)=\sum_{a\in I_N}q_a[\zeta^a],\qquad
R_N=\bigl(d_N(ab)\bigr)_{b,a\in I_N}.
\tag{1.2}
$$

$R_Nq$ 就是这个类在所有复嵌入对上的体积向量。第一坐标为原始目标数族的两倍线性组合。

**不能混淆两种断言。** $R_N$ 在实数域可逆，说明整个体积向量不消失。主猜想要求第一行作为 $\mathbb Q^r\to\mathbb R$ 的映射单射。前者不蕴含后者。Neumann–Yang [S1, §4，PDF 第9页] 明确将 Milnor 猜想表述为圆分域上的单嵌入 regulator 单射性。

<a id="full-spectrum"></a>

## 2. 任意分母完整谱：诱导特征的全部因子

### 命题 2.1

令 $\chi$ 是模 $N$ 的奇 Dirichlet 特征，导子为 $f$，由 primitive 特征 $\chi^*$ 诱导。定义

$$
E_N(\chi)=\sum_{a\in G_N}\chi(a)d_N(a),\qquad
\tau(\chi^*)=\sum_{c\bmod f}\chi^*(c)e^{2\pi ic/f}.
$$

则

$$
\boxed{
E_N(\chi)=
\frac{f}{iN}\,\tau(\chi^*)L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p)).
}
\tag{2.1}
$$

这里保留了 $N/f$ 中的全部素数幂费用。乘积只对 $p\mid N,p\nmid f$ 的不同素数取一次；不能误写成仅对 primitive 模数成立的 Gauss 公式。

### 证明

先设

$$
S_N(\chi)=\sum_{a\in G_N}\chi(a)\operatorname{Li}_2(\zeta^a).
$$

由 $\chi(-1)=-1$ 及 $D(\zeta^a)=(\operatorname{Li}_2(\zeta^a)-\operatorname{Li}_2(\zeta^{-a}))/(2i)$，有 $E_N(\chi)=S_N(\chi)/i$。

写 $N=fm$，令 $h$ 为 $N$ 中不整除 $f$ 的不同素数的乘积。把 $\chi^*$ 延拓为在非单位上取零的周期函数，容斥给出

$$
S_N(\chi)=\sum_{d\mid h}\mu(d)\chi^*(d)
\sum_{b\bmod N/d}\chi^*(b)\operatorname{Li}_2(e^{2\pi ib/(N/d)}).
\tag{2.2}
$$

对内和，令 $m'=m/d$ 并写 $b=c+fk$。绝对收敛的二重对数级数给出分布恒等式

$$
\sum_{k=0}^{m'-1}\operatorname{Li}_2(e^{2\pi i(c+fk)/(fm')})
=\frac1{m'}\operatorname{Li}_2(e^{2\pi ic/f}).
$$

在 $c$ 为非单位时系数已经为零，因而不存在对 $c=0$ 的歧义。于是 (2.2) 等于

$$
\frac1m\sum_{d\mid h}\mu(d)d\chi^*(d)
\sum_{c\bmod f}\chi^*(c)\operatorname{Li}_2(e^{2\pi ic/f}).
$$

primitive Gauss 恒等式对每个整数 $n$ 给出

$$
\sum_{c\bmod f}\chi^*(c)e^{2\pi icn/f}
=\overline{\chi^*}(n)\tau(\chi^*).
$$

当 $(n,f)=1$ 时这是换元。当 $(n,f)>1$ 时，利用 $\chi^*$ 不经过 $f/(n,f)$ 因子化，取该约化映射核上一个特征值非一的单位；换元迫使左侧为零。故该恒等式覆盖所有 $n$。与 $n^{-2}$ 的绝对收敛求和交换顺序，便得到 (2.1)。$\square$

### 命题 2.2：半群代表矩阵的奇异值

$R_N$ 的奇异值，计重数，正好是

$$
\left\{\frac12|E_N(\chi)|:\chi(-1)=-1\right\}.
\tag{2.3}
$$

**证明。** 在 $G_N$ 上的奇函数空间考虑

$$
(Tu)(b)=\sum_{a\in G_N}d_N(ba)u(a).
$$

$T$ 是以 $d_N$ 为核的乘法卷积再复合反演置换。反演是酉算子，卷积在特征正交基上的特征值为 $E_N(\chi)$，至多有复共轭重标号；其奇异值绝对值不变。

把 $q\in\mathbb C^{I_N}$ 奇延拓为 $\widetilde q$，则

$$
\|\widetilde q\|_2^2=2\|q\|_2^2,
\qquad \|T\widetilde q\|_2^2=8\|R_Nq\|_2^2.
$$

因此半代表矩阵的奇异值带有准确的因子 $1/2$。$\square$

### 定理 2.3：一般分母的显式全体积下界

对每个 $N\ge3$ 和每个 $q\in\mathbb R^r$，

$$
\boxed{
\|R_Nq\|_2\ge\frac{\pi^2\sqrt3}{10N}\|q\|_2.
}
\tag{2.4}
$$

等价地，

$$
\sum_{b\in I_N}\left(\sum_{a\in I_N}q_aD(\zeta^{ab})\right)^2
\ge\frac{3\pi^4}{100N^2}\sum_{a\in I_N}q_a^2.
\tag{2.5}
$$

**证明。** primitive Gauss 和满足 $|\tau(\chi^*)|=\sqrt f$。也可直接由有限 Fourier Parseval 恒等式和上一节的 Gauss 恒等式证明：两边在 $n\bmod f$ 上平方求和，得到 $\varphi(f)|\tau|^2=f\varphi(f)$。

Euler 乘积 [S3, 25.15.2] 给出

$$
|L(2,\overline{\chi^*})|
\ge\prod_p(1+p^{-2})^{-1}
=\frac{\zeta(4)}{\zeta(2)}=\frac{\pi^2}{15}.
$$

遗漏的素数因子为一，不会破坏此下界。另有 $|1-p\chi^*(p)|\ge p-1\ge1$，且奇 primitive 特征的导子 $f\ge3$。结合 (2.1)—(2.3)，

$$
\frac12|E_N(\chi)|
\ge\frac{f^{3/2}}{2N}\frac{\pi^2}{15}
\ge\frac{\pi^2\sqrt3}{10N}.
$$

即得结论。$\square$

**该结果可复用的确切范围。** 它提供一般 $N$ 的全体积定量非退化，以及 $\|R_N^{-1}\|_2\le10N/(\pi^2\sqrt3)$ 的明确常数。它没有给指定坐标 $|(R_Nq)_1|$ 的非零下界，也没有给原辅助数的分母理想增加约消。

<a id="orthants-and-hyperplane"></a>

## 3. 对 regulator 锥方案的实际检验

### 定理 3.1：每一种符号模式都由整数类实现

对任意 $s\in\{-1,1\}^r$，存在 $q\in\mathbb Z^r$，使 $(R_Nq)_b$ 的符号严格等于 $s_b$，并且

$$
\|q\|_\infty
\le \frac{10N}{\pi^2\sqrt3}(r+1)\sqrt r+\frac12.
\tag{3.1}
$$

**证明。** 令 $y=(r+1)s$，把 $R_N^{-1}y$ 逐坐标舍入到最近整数 $q$。每个舍入误差的绝对值至多 $1/2$。由于

$$
|d_N(a)|\le\sum_{n\ge1}n^{-2}=\zeta(2)<2,
$$

每一行的像误差严格小于 $r$。所以每个坐标都与 $y_b$ 同号，绝对值严格大于一。高度界由 (2.4) 得到。$\square$

### 定理 3.2：从两侧任意靠近坐标超平面

假定 $r\ge2$。对每个 $T>r$ 和每个 $\epsilon\in\{-1,1\}$，令

$$
y_T=\epsilon(r+1)e_1+Te_2,
\qquad q_T=\operatorname{round}(R_N^{-1}y_T)\in\mathbb Z^r.
$$

则

$$
1<\epsilon(R_Nq_T)_1<2r+1,
\qquad (R_Nq_T)_2>T-r,
\tag{3.2}
$$

从而

$$
0<\frac{|(R_Nq_T)_1|}{\|R_Nq_T\|_\infty}
<\frac{2r+1}{T-r}\longrightarrow0.
\tag{3.3}
$$

证明就是同一舍入误差估计。由于第二坐标随 $T$ 无界增长，得到无穷多个整数方向。两种 $\epsilon$ 分别从超平面的两侧趋近；构造的第一坐标明确非零，**这些类不是 Milnor 猜想的反例**。

### 排除的方案与没有排除的方案

由 $R_N$ 实可逆，

$$
\overline{R_N\mathbb Q^r}=\mathbb R^r.
\tag{3.4}
$$

因此不存在包含全部有理 regulator 像的真闭区域；尤其不存在一个统一的闭锥，将所有非零有理类的方向与坐标超平面隔开。一个凸锥若包含全部 $R_N\mathbb Q^r$，甚至不需要闭性：它已经包含一组基及其负向，故等于整个实空间。

(3.3) 进一步排除任何与方向无关的正常数 $c_N$ 满足

$$
|(R_Nq)_1|\ge c_N\|R_Nq\|_\infty
\qquad (q\in\mathbb Z^r\setminus\{0\}).
\tag{3.5}
$$

**没有被排除的是带有真正算术依赖的非接触命题**：一个稠密的有理向量空间仍可能完全避开某个实超平面，除了原点。准确证明这种避开正是原猜想。把它称为“不闭的算术锥”，不会自动提供新证明。

因此，上一条回复将“一般 regulator 的符号／锥结构”列为最高希望，没有充分依据。可以存在对部分方向有效的正锥，不能将它外推到全部有理方向。

<a id="complex-volume"></a>

## 4. 复体积与 Chern–Simons：已有实部是否新增信息？

记 $c$ 为 $F_N$ 的复共轭。标准有理预 Bloch 对称关系给出

$$
c[\zeta^a]=[\zeta^{-a}]=-[\zeta^a].
\tag{4.1}
$$

所以每个原始圆分类 $\beta(q)$ 都属于共轭的负特征空间。事实上圆分域为 CM 域，其整个有理 Bloch 群都是负特征空间；这是 Neumann–Yang [S1, Corollary 3.2] 的既有结论。

取 Bloch 复 regulator，采用虚部为 $D$ 的归一化，

$$
\rho:B(F_N)\otimes\mathbb Q\longrightarrow\mathbb C/(\pi^2\mathbb Q).
$$

其共轭自然性给出 $\rho(c\beta)=\overline{\rho(\beta)}$。由 (4.1)，

$$
\overline{\rho(\beta)}=-\rho(\beta),
\qquad\Re\rho(\beta)=0\pmod{\pi^2\mathbb Q}.
$$

因此

$$
\boxed{\rho(\beta(q))=iD(\beta(q))\pmod{\pi^2\mathbb Q}.}
\tag{4.2}
$$

这已经是 [S1, §4, Proposition 4.3] 的内容，不是本轮新定理。在 CM 情形，复 regulator 的相应单射猜想与单体积坐标单射猜想等价。

**实部模有理格为零不等于每种 flattening 的 Chern–Simons 数值严格等于零。** 整数扩展 Bloch 群仍可能保留扭信息。固定类的扭信息可以被某个整数倍杀掉，故它没有自动增加目标的有理维数。仅仅扩大到另一个圆分／CM 域，再自然包含原类，也不会改变原类的负共轭性质。

为了在普通二重对数层面独立核对这一点，[S2, 25.12.8] 给出

$$
\operatorname{Li}_2(e^{2\pi ia/N})
=\pi^2\left(\frac16-\frac aN+\frac{a^2}{N^2}\right)
+iD(e^{2\pi ia/N}).
\tag{4.3}
$$

对任意有理 $q$，实部从一开始就是已知的有理倍 $\pi^2$。假定原体积关系为零，只把该组合变成一个已知的有理倍 $\pi^2$；其自身不产生矛盾。

**结论：上条回复提出“再用对称性使 Chern–Simons 落入有理格，就多得到一个独立约束”，在原圆分类上不能成立；落入有理格本来就已成立。**

<a id="galois-filter"></a>

## 5. 继续测试 Galois 传递：一般线性滤波的障碍

令 $v$ 为 $R_N$ 的第一行。$G_N$ 在 $[\zeta^a]$ 基上作用为带符号置换矩阵 $P_g$，并有

$$
(R_N)_g=vP_g
$$

（选择半代表时采用对应的正负符号）。尝试通过平均、trace、群代数投影把一个零体积条件变成其他零体积条件，需要额外的保零性质。

### 定理 5.1：普遍实系数保零的群代数滤波只能是标量

若 $T\in\mathbb Q[G_N]$ 在这个奇表示上满足

$$
\forall x\in\mathbb R^r,\quad vx=0\Longrightarrow vTx=0,
\tag{5.1}
$$

则 $T=\lambda I$，其中 $\lambda\in\mathbb Q$。

**证明。** 实超平面 $\ker v$ 包含在 $\ker(vT)$ 中，故 $vT=\lambda v$。由于群是交换群，$T$ 与每个 $P_g$ 交换，于是

$$
vP_gT=vTP_g=\lambda vP_g.
$$

这些行组成可逆矩阵 $R_N$，所以 $R_NT=\lambda R_N$，即 $T=\lambda I$。$T$ 有理，故 $\lambda$ 有理。$\square$

这覆盖“仅凭线性、连续、群对称性的通用保零操作”，没有覆盖利用系数为有理数的额外算术论证。

若只要求原有理核

$$
H_N=\{q\in\mathbb Q^r:vq=0\}
$$

在全部 $P_g$ 下稳定，那么这个条件与主猜想等价：稳定性使 $q\in H_N$ 满足 $R_Nq=0$，由 (2.4) 得 $q=0$；反之零核当然稳定。该等价表述不是独立突破。

### 复核边界

这里的实系数反例不声称是有理系数反例。当 $r\ge2$ 时 $R_N^{-1}e_2$ 是一个第一体积坐标为零、另一坐标非零的实方向；尚未证明它含有非零有理倍。这正是实线性结构与有理点问题的区别。

<a id="small-values"></a>

## 6. 一个有限高度的必付尺度

任何希望得到的单坐标下界都必须实质使用整数高度，不能是统一角间隙。一个不依赖猜想的抽屉原理给出必要尺度。

固定实行 $v=(v_1,\ldots,v_r)$，令 $H\ge1$ 为整数。考察 $(H+1)^r$ 个值

$$
v\cdot m,\qquad m\in\{0,\ldots,H\}^r.
$$

它们落在长度不超过 $H\sum|v_a|$ 的区间。相邻两个值之差给出 $0\ne q\in\mathbb Z^r$，$\|q\|_\infty\le H$，使

$$
|v\cdot q|\le\frac{H\sum_a|v_a|}{(H+1)^r-1}.
\tag{6.1}
$$

若两个值相等，这里直接得到零；该可能性没有被排除。如果主猜想为真，这些构造的非零值仍能处在 $H^{-(r-1)}$ 的尺度。因此不能从全 regulator 的良态条件数推出指定坐标具有与高度无关的间隙。

此处没有给出与 (6.1) 配套的下界。给出覆盖全部非零整数方向的严格下界，仍需要新的算术输入。

<a id="interval-evidence"></a>

## 7. 实际程序、精确证书与范围

程序分为三层：

- `rigorous_clausen.py`：整数 dyadic 区间，所有四则运算向外取整；Machin 公式认证 $\pi$，对数使用有显式尾界的 atanh 级数。
- `regulator_experiments.py`：枚举 Dirichlet 特征并精确确定导子；用高精度诊断检查 (2.1)；浮点线性代数只提出整数候选，最终坐标与符号使用前述严格区间核验。
- `verify_evidence.py`：从已经保存的整数方向重建严格坐标，不需要相信候选生成器的浮点求逆。

### 7.1 Clausen 区间的数学尾界

由正弦乘积 [S4]，对 $0<x\le1/2$、$\theta=2\pi x$ 有

$$
D(e^{i\theta})=\theta\left(1-\log\theta+
\sum_{n\ge1}\frac{\zeta(2n)x^{2n}}{n(2n+1)}\right).
\tag{7.1}
$$

截到 $n=K$ 后，正尾项不超过

$$
\frac{2\theta x^{2K+2}}{(K+1)(2K+3)(1-x^2)}.
\tag{7.2}
$$

程序使用 $K=112$、256 位 dyadic 精度。偶 zeta 值采用精确 Bernoulli 系数乘以已认证的 $\pi$ 幂；对每一步向外取整。对数级数截到 100 项，余项单独加回。因此坐标符号检查不是“高精度小数看起来非零”。

### 7.2 本次运行记录

运行环境：Python 3.13.5、SymPy 1.14.0、NumPy 2.3.5、mpmath 1.3.0。版本来自实际运行，不要求用户采用最新版本。

3000 项随机有理四则操作包含性检查通过。谱公式的有限诊断覆盖 $3\le N\le48$、共355个奇特征，包含 primitive 与 imprimitive 情形；75位计算中最大残差约 $2.5783\times10^{-74}$。这些只是谱公式及因子 $1/2$ 的程序交叉诊断，不替代 §2 的一般证明。

对 $N=17,35,105,256$，共生成44个整数方向，其中20个检查预定正负号模式，24个检查从两侧趋近坐标超平面。全部1800项严格区间不等式通过。这些样本复核 §3 构造的实现，不是逐个分母的猜想证明。

还检查 $3\le N\le200$ 的12230项 Bernoulli 共轭有理恒等式；它们只检查 (4.3) 的系数对称性，不用于证明 Chern–Simons 单射性。

完整整数向量、每个 Clausen 值和每个体积坐标的有理包络，保存在 `regulator_direction_certificates.json`。分母统一为 $2^{256}$，大整数以字符串保存。

<a id="source-boundary"></a>

## 8. 查过但没有当作桥接定理的文献

He–Lee 的 *Mahler measure, motivic regulators and Dirichlet L-values*，arXiv:2510.21515v2（2026-01-07）确实提供圆分多项式 Mahler measure 与 regulator 的联系。但其提取相应单个特征分量的 Theorem B 明确假定 Conjecture 1.3；§1.2 也明确指出建立所需 Galois 结构用了线性无关假设。本轮没有把该条件性步骤作为主猜想的无条件输入。[S5]

另一次检索得到有关 cyclotomic Iwasawa pseudomeasure 的摘要，但未取得可审读全文；因此没有从摘要引入任何有限处到实处的保零断言。

<a id="scope"></a>

## 9. 本轮结束时的准确状态

完成了 §2 的全分母谱推导和显式全 regulator 下界，§3 的任意符号／双侧趋近整数构造，§4 的复体积冗余核对，以及 §5 的一般群代数保零滤波限制。所有这些范围都写清了系数域和量词。

没有证明 $(R_Nq)_1\ne0$ 对所有非零有理 $q$ 成立，也没有给原 Rodrigues 分母理想或其他辅助数建立新的净负预算。上一条回复对 regulator 锥和 complex volume 两条支路的乐观排序必须撤回；不能把 §2 的全向量非零性重新包装成单坐标无关性。

几何类非零与指定体积不为零之间，仍缺依赖有理系数的真实机制。把它称作“零体积剪拼刚性”或“有理核的 Galois 稳定性”只是等价重述，本文不将其登记为已完成的引理。

## 来源

[S1] Walter D. Neumann, Jun Yang, *Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds*, arXiv:math/9712225v1，1997-12-04。已读取 §§2–5；重点为 PDF 第5页 Borel 定理、第9页圆分基与 Milnor 表述、第10页 Proposition 4.3。https://arxiv.org/pdf/math/9712225

[S2] NIST DLMF §25.12，公式25.12.1、25.12.5、25.12.7—9。https://dlmf.nist.gov/25.12

[S3] NIST DLMF §25.15，公式25.15.1—3、25.15.6。Euler 乘积和 Hurwitz zeta 表达式为实际输入。https://dlmf.nist.gov/25.15

[S4] NIST DLMF §4.22，公式4.22.1；§25.6 的偶整数 zeta 值公式。https://dlmf.nist.gov/4.22 ；https://dlmf.nist.gov/25.6

[S5] Wei He, Jungwon Lee, *Mahler measure, motivic regulators and Dirichlet L-values*, arXiv:2510.21515v2，2026-01-07；Theorem B、Conjecture 1.3 与 §1.2。仅使用实际读到的假设边界，不引用其后续猜测为定理。https://arxiv.org/pdf/2510.21515

[P1] 项目当前状态：https://github.com/proffitteoy/Lobachevsky/blob/main/research/status.md 。本轮读取的 blob SHA 见 §0。
