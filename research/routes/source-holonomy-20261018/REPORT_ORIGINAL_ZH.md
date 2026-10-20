# 线路⑥续算：完整运输、一般方向检测、整数返回及同一对象的 CDT 预算

2026 年 10 月 18 日。研究对象为 Lobachevsky 项目的 Source / Holonomy / CDT 路线。原仓库输入固定在提交 c1415b65b05e3f5e670587fd0ad5226419b377ad；正文保留原尺度、实际源、完整 moment 提升和原鞍点标签。

## 当前结论与交付范围

原先未结束的两路运输现已全部完成：92 维原支和 93 维反射支各完成同一冻结路径的 299 段。最后的 canonical 成对标量区间严格不含零，已从两份精确 dyadic 检查点独立重建。运输过程中使用的“截至审查仍在运行”说明是历史证据；本文前部的完成状态及最终 JSON 才是本轮结论。

在此基础上，本轮进一步证明了实际 cot 原语探针的 \(10\pi+\epsilon\) 参数型、最高五次 Fourier 截止，以及任意 \(M\) 下全部可能原非零零关系方向的双探针检测。实际 B 鞍点的循环空间已精确确定为 23 维；消去其中三个明确的初等方向后，得到 20 维不可约商。通过这个商上的秩一配对与整数余子式构造，现已证明真正的整数返回词存在：它使固定 Euler 输出回到原点 Taylor 叶、保持 B 全纯且确实改变函数。三个鞍点的坏行还被制成三个独立的整数坐标平移。

同一原算术芽的前 21 个 Euler 导数已证明独立；经一个固定五阶算子和完整整数变量缩放后，它们的所有有限处分母有同一两列 LCM 证书。真实整数返回也已接到实际的多叶共同映射。最后的解析预算则得到一个严格排除定理：若每个嵌入的映射仍整体遗漏至少一个有限登记点，这套 21 行证书不可能产生 CDT 负预算。这一结论允许任意多叶，不能通过增加同类返回叶的个数绕过。

**这不是 Milnor 猜想 B 的完整证明。** 本文完整给出本轮能够证明的定理、所用计算的误差证书，以及仍未成立的最终蕴含。一般原关系方向“能被继续后的 B 行检测”与“原周期不为零”是两个不同命题。最后仍缺少能够在必要嵌入上填入其余奇点、并满足严格导数／能量不等式的实际共同映射；本轮已不把实际独立秩、整数好返回和全部有限处分母继续列为同一个未完成项。

原目标始终为

\[
I_M=\{1\le a<M/2:(a,M)=1\},\qquad
\mathcal V_M(q)=\sum_{a\in I_M}q_a\Lambda(\pi a/M),
\]

\[
\mathcal V_M(q)=0,\quad q\in\mathbb Q^{I_M}
\quad\Longrightarrow\quad q=0.
\tag{F.1}
\]

在本卷中，编号属于各个独立分篇；引用某一公式时同时保留分篇名称。附带复现包保存原始输入、冻结代码、两个完整检查点、全路径 majorant 缓存、最终数值证书和各个精确代数核验程序。没有用程序输出替代其对应的数学论证。

## 一、已经跑完的 canonical 非零配对

原完整状态中的两个最高 derivative-source jet 均按首系数一归一化。令

\[
\eta=e_{102}+\frac1{32}e_{143},
\qquad
\mathcal F_\eta=\mathcal F_{102}+\frac1{32}\mathcal F_{143}.
\tag{F.2}
\]

两个独立运输均使用 4096 位 Arb 和 3072 阶 Frobenius 初始展开。第一支的局部相对 Taylor 截断目标为 3000 位，第二支为 3072 位；两支分别用时约 2111 秒、2184 秒。它们的路径、系统输入、规范基和最终标量恢复行均逐项匹配。

最终标量采用原规范 \(R_3=-81\theta^4U_2\)，而不是一个临时状态分量。独立重建读取精确二进制有理中点与误差上端点，重新从 Newton 基恢复该行，按两个独立误差矩形的 Minkowski 和组合。因此没有假设两支误差会因反射而抵消。

得到严格有理不等式

\[
\boxed{
1.2306133058143733607669374818341247\,10^{-11}
<
\Re\mathcal F_\eta
<
1.2306133058143733607669374818341248\,10^{-11}.
}
\tag{F.3}
\]

\[
\boxed{|\Im\mathcal F_\eta|<1.78\,10^{-238}.}
\tag{F.4}
\]

保存的两个分量的实际 dyadic 半径均小于 \(1.78\,10^{-238}\)。有限位十进制显示的较宽区间只是打印舍入；虚部与零相容也不证明虚部恰为零。实部严格为正已经给出非零。

最关键的数值证据身份为：

| 对象 | SHA-256 |
|---|---|
| 原完整系统 JSON | cd25983f94fabd04d1eaba26cc28c52917c95ef4be24a8b67cef0ab319e7ab0f |
| canonical 成对最终结果 | a9a9e45cf9323ec01888c5e350f3fad653eb1f221f92a69cb8433f0c022598f4 |
| 严格有理包围及 15 项依赖清单 | d2eff9177c286391bb8caf5410f309d91aa4866b36bc4a561d75aaec2c04b96f |

结果严格证明原 canonical core 配对
\(\widehat\ell_{B,2}(Y_\eta)\ne0\)。实际 Pearson circuit 的参数导数结构进一步给出

\[
K_J(1/3)=\frac{\gamma_{1/3}}2
\widehat\ell_{B,2}(Y_\eta)\ne0,\qquad
\gamma_{1/3}=
\frac{4\Gamma(33/2)}{\sqrt{2\pi}}
\left(\frac{\sin(\pi/3)}{\pi/3}\right)^5>0.
\tag{F.5}
\]

这个等式包含两个源的反射权 \(1/32\)、原 unit-\(M\) 与 \(M^4\) 标量尺度，以及完整半整数提升的唯一性。它不把一个 ambient 源种子直接认作原 \(q\)。

## 二、一般 \(M\) 的实际方向检测定理

定义原 cot 参数原语 \(J_d\)，使
\(\partial_\xi J_d=G_d\)、\(J_d(0)=0\)。完整 Pearson forcing 的两列严格为
\[
B_d(k,\xi)=(b_d'(k,\xi),b_d(k,\xi)).
\]
因此 \(EJ_d\) 的实际 moment 提升只需两个 value 源，权为 \(1/2,1/2\)。设
\[
E=\frac{I-T_{16}}2,\quad A=EB_0E,\quad
\mu(\xi)=6(1-\cos 2\pi\xi),\quad P=A-9E.
\]
原三个配对函数满足
\[
\boxed{
K_E=K_J',\qquad K_P=((\mu-9)K_J)'.
}
\tag{F.6}
\]
\(K_J\) 是 entire、偶、1 周期函数，在参数原点至少六阶消失。

本轮新的定量证明从实际 Gamma 比出发，把分母参数统一移位两阶，构造一个显式 Beta 乘积密度。对同一 simplex 同时旋转全部对数变量，积分本体在负实段不增加参数虚部的指数费用。唯一固定指数费用来自 Gamma 比：
\[
\sum |a_j'|=12,\qquad
\sum |b_j'|=2,\qquad
\sum |\delta_j'|=10,
\]
\[
\frac\pi2(12+10-2)=10\pi.
\]
全部原 Euler 链沿正轴薄邻域的额外费用可小于任意 \(\epsilon>0\)，而齐次 moment 传播不依赖参数。实际匹配路径在同一同伦类内变薄，未附加原点绕行，也未改变 B 基点。

由此对每个 \(\epsilon>0\) 有
\[
|K_J(\xi)|\le
C_\epsilon(1+|\Im\xi|)^{A_\epsilon}
e^{(10\pi+\epsilon)|\Im\xi|},
\qquad 0\le\Re\xi\le1.
\tag{F.7}
\]
结合 (F.5)，Fourier 移线给出
\[
\boxed{
K_J(\xi)=(1-\cos2\pi\xi)^3Q(\cos2\pi\xi),
\quad 0\le\deg Q\le2,\quad Q\ne0.
}
\tag{F.8}
\]
这是最高五次的截止，不能把它加强成尚未证明的精确三次公式。

令
\[
c_q(r)=
\frac{\sum_{a\in I_M}q_a\sin(2\pi ar/M)}
{\sin(2\pi/M)}.
\]
在 \(0<\xi<1/2\) 内，\(\mu'(\xi)\ne0\)，故
\[
K_E(\xi)=K_P(\xi)=0
\iff Q(\cos2\pi\xi)=Q'(\cos2\pi\xi)=0.
\tag{F.9}
\]
如果所有承载非零 Fourier 权的源对都对两个探针同时盲，每个支撑导子 \(D\) 的全部 primitive 半角余弦就都必须是 \(Q\) 的二重根。这里使用的是已知代数 Fourier 权的 Galois 协变，没有对未知周期关系作 Galois 传递。

二次以下的 \(Q\) 于是要求 \(\varphi(D)\le2\)，只留下 \(D=3,4,6\)。其三个半角余弦不同，只能留下其中一个导子。原单位支撑的 Fourier 反演把关系降到该导子，且保留
\[
\mathcal V_M(q)=\frac{D}{M}\mathcal V_D(q_D).
\]
三个低导子都只有一个正的 Lobachevsky 值，非零有理 \(q_D\) 不可能给零。因此得到：

\[
\boxed{
q\ne0,\quad\mathcal V_M(q)=0
\ \Longrightarrow\
\exists r:\ 
c_q(r)K_E(r/M)\ne0
\quad\hbox{或}\quad
c_q(r)K_P(r/M)\ne0.
}
\tag{F.10}
\]

这是真正覆盖一般 \(M\) 的定理。它证明假定的零关系方向仍有可检测的 Source 变化；它没有单独否定该假定。

## 三、已经闭合的实际整数好返回定理

短 Hermite 隔离保留实际参数的一阶 jet。其谱
\[
\mu_r=6(1-\cos(2\pi r/M))
\]
为互不相同的代数整数。利用
\[
A^kE=E(B_0E)^k
\]
展开有限个 \(E=(I-T_{16})/2\)，可从非零隔离测量的有限支持中选出一个真正的整数继续词 \(w\)，其长度至多 \(2M-1\)，而相应 B 测量不为零。

更强的实际相对平移使用
\[
T_i=I+h_i\ell_i,\qquad E|_H=0,\quad h_i\in H,
\]
\[
\boxed{
C_i=T_{16}T_iT_{16}T_i^{-1}
=I-2h_i\ell_iE.
}
\tag{F.11}
\]
所有共轭差算子都属于 \(\operatorname{Hom}(V/H,H)\)，两两乘积为零。所以这些真实继续词严格交换，整数幂线性相加。由 (F.10) 可选出一个长度至多 \(4M\) 的真实词，确实改变原 scalar，同时保留全部 raw source，并在 \(H\) 上恒等。

对任何给定有限生成族，存在既改变 scalar、又返回 Taylor 叶并保留 B 正则的词，等价于一个准确的整数核条件：
\[
\exists n\in\mathbb Z^r:\quad
\mathsf A(q)n=0,\qquad \mathsf T(q)n\ne0.
\tag{F.12}
\]
矩阵的行分别检测原点 monodromy、有限 Laurent 主部与 B 对数系数。一个非零复核向量不能充当这里的整数解。

原先的实际可达性条件现在可以严格兑现。完整 38 维可观测系统的原点整数 Jordan 块为 \(14,9,6,5,2\)，但它的最高伴随行是全局守恒行，会消去所有鞍点像。必须先找出真正可达的循环空间，而不能从 ambient 最大块抽取一个未经认证的非零向量。

完整 first-order adjoint 的 Laurent-log 搜索由原点、无穷远和全部鞍点的指数严格封闭。解空间维数为 15，所以全部三鞍点生成空间恰为 23 维，原点结构为 \(12,6,4\) 加一条 \(i\) 线。其最高 \(N^{11}\) 像是原有理周期 \(b_0\)。对规范代数 Frobenius 芽的唯一最小有理微分算子作 Galois 下降，证明每个鞍点单独都生成这同一个空间，特别是
\[
\boxed{C=\operatorname{span}_{\mathbb C}\rho(\Gamma)h_B,\qquad \dim C=23.}
\tag{F.13}
\]
这里的共轭只作用于已知代数级数和最小算子，不作用于未知周期关系。

实际 B 轨道配对的退化核进一步被完全识别为
\[
\boxed{J=\operatorname{span}_{\mathbb C}
\{z^{-1},z^{-1}\log z,z^{-3/4}\}.}
\tag{F.14}
\]
用
\[
D=(\theta+1)^2(4\theta+3),\qquad
\overline D=(\theta+1)^3(4\theta+3)
\]
处理，得到 \(DC\simeq C/J\) 的 20 维不可约商，原点 Jordan 块恰为 \(12,6,2\)，所以有三条实际固定线。这个商没有非零 Laurent 多项式；最后的 \(\theta+1\) 删除原点极点而不损失独立性。

现在可以用实际 B 变分自行产生所需连接系数。记 \(N_B=T_B-I=h_B\ell_B\)、\(a_g=\ell_B\rho(g)h_B\)。恒等式
\[
N_Bg_1N_B\cdots g_sN_B
=(a_{g_1}\cdots a_{g_s})N_B
\]
表明，连接值的每个整数多项式乘 \(N_B\)，都由整数群代数实现。长度至多 19 的有限词集同时张成 20 维商及其对偶；在其配对矩阵上取余子式，可不作除法地构造三个整数算子，其 \(\overline D\) 输出是独立的原点 Taylor 芽。

从中选择 \(P,Q\)，令 \(p=Ph_B,q_*=Qh_B\)，并且 \(\ell_B(p)\ne0\)。定义
\[
\boxed{
\bigl(P(T_B-I)Q-Q(T_B-I)P\bigr)h_B
=p\,\ell_B(q_*)-q_*\,\ell_B(p).
}
\tag{F.15}
\]
右侧 B 行严格为零，其 \(\overline D\) 输出严格非零。它不要求原 \(p,q_*\) 已单值，只要求在除去 \(J\) 后原点固定。相对平移群再把这个整数群代数元素转为一条真正的整数继续词 \(W_q\)。最终得到
\[
\boxed{
f_q=\overline D a_q,\qquad
W_qf_q=f_q+\nu(q)g,\qquad
\nu(q)\ne0,\quad g\ne0,
}
\tag{F.16}
\]
其中 \(f_q,g\) 都在原点为 Taylor 芽，且新叶保留原初始 B 行。假定的原周期零关系恰使这条行等于零，故新叶也在 B 全纯。

一个完整的保守词长界为
\[
\boxed{|W_q|\le4H^2(8M+2878),\qquad H=18\cdot17!\cdot2^{35}.}
\tag{F.17}
\]
选择规范只在固定有限词集合中认证非零子式；存在性和终止性已由循环性、对偶循环性及原点三条固定线证明。这里没有以复系数作为回路次数，也没有把一个尚未认证的行列式非零留作额外假设。这个巨大界不是短路径优化结果。

指定算术初始函数的系数满足
\[
[f_q]_n=(n+1)^3(4n+3)[a_q]_n,
\]
故原数域和全部前缀分母理想保持可用。整数返回还给出两两不同的无限族
\[
W_q^nf_q=f_q+n\nu(q)g,\qquad n\in\mathbb Z.
\]
它们全在原点和 B 全纯；另两个鞍点的坏行却为 \(\alpha_i+n\beta_i\)，至少一个 \(\beta_i\ne0\)。对于这样的鞍点，最多一个整数 \(n\) 可给好叶。因此无限返回族仍不自动是一张能填补全部鞍点的共同解析叶。

## 四、实际几何与算术的完成范围

本轮没有只从有理微分方程推断整数 monodromy，而是构造了原函数的具体周期模型。

- 原齐次标量 \(\bar b\in z\mathbb Z[[z]]\) 有全阶二项式公式和一个明确的 13 维闭 torus 积分。
- 原 \(G_d(r/M,z)\) 有共同的 Beta / Cauchy 代数相对周期表示，覆盖是 \(Y^M=Q\)，保留原 \(M^{2d}\) 与 \(M^{2d+2}\) 尺度。
- cot 原语有核 \(D_Q^{2d+1}(Y^r-1)/(Y^M-1)\)，不需要对数代数化的额外区间。
- 在同一个 \(G\) 模型的 \(Q=1\) 上，临界方程直接给出
  \[
  2U^3-5U^2-12U-1=0,\qquad
  \lambda=\frac{256(1-U)^6}{(4-U)^2}.
  \]
  其三个倒数恰为原系统的三鞍点。
- 约束 Hessian 的十四维行列式为
  \[
  \frac{(h^2-1)^5(2h^2-11)}{h^{10}}\ne0,\qquad U=h^2.
  \]
  闭 torus 的对应整数局部 tube 也有非零首项及完整 Tate 常数。

这些结果提供实际的 ambient 整数相对同调。它们还没有证明某个 38 维标量商带有已识别的 Betti 整格，也未算出原相对链在所有极点和紧化边界上的交数。

共同覆盖的 deck 不能直接代替 \(z\) 的继续路径：原 \(G_r+G_{M-r}=0\) 被所有真正的共同 \(z\) 延拓保持，但 deck \(j\) 后变成
\[
(\zeta_M^{jr}-\zeta_M^{-jr})G_r.
\]
取 \(r=1\)，严格正积分保证 \(G_{1/M}\ne0\)。因此只要
\(2j\not\equiv0\pmod M\)，该 deck 在完整共同周期向量上的作用就不可能等于任何 \(z\) 继续词。偶数 \(M\) 的二阶 deck 只是未被这一检验排除，尚未被证明可实现。

另一方面，原齐次 63 维 moment 连接的整个标量 observable 阶数严格为 38：25 维有理零输出核给上界，一个精确有限域 38 阶非零子式给下界。常数有理商不增加极点，规范配对纯半部相容地得到 56 维实现上界。**38 或 56 都不能直接当成 CDT 中独立标量函数的数量。**

raw Source 的所有坏素数和好素数也已单独核算。对既约 \(\xi=a/m\)，坏素数的精确前缀费用为
\[
B_m=8\log m+
8\sum_{p\mid m}\frac{\log p}{p-1}.
\]
完整 value 前缀率另有好素数项
\[
b_2=4,\qquad
b_m=\frac{4m}{\varphi(m)}
\sum_{a\in I_m}\frac1a\quad(m>2),
\]
以及 \(e_d=(2d-12)_+\) 的原幂分母费用。有限个坏素数的赋值仍随阶数线性增长；将原变量缩放以清除它们，会同时改变 archimedean 容量，不能把这一项删除。

## 五、同一个原算术芽的 21 行与全部有限处

固定最终五阶算子
\[
\widehat D=(\theta+1)^4(4\theta+3).
\]
其额外一个 \(\theta+1\) 在上面的 20 维齐次像中单射，故保留实际非零返回。它又恰好消掉原系数中最后一份 \((n+1)^{-1}\)。

设
\[
Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil},\qquad
C_M=\prod_{p\mid M}p^{B_p},
\]
\[
B_p=
\begin{cases}
2a-1,&M=p^a,\\
2\lceil\log_p(2m)\rceil,&M=p^am,\ m>1.
\end{cases}
\]
这些是全部 conductor primes 的明确费用。取
\[
L_t=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor),\quad
A_M=C_M L_{\max(10M,65)}^2,\quad B_M=\max(2M,13),
\]
\[
\boxed{F_q(x)=A_M(\widehat D a_q)(Q_Mx).}
\tag{F.18}
\]
固定头部因子 \(A_M\) 支付原下标 \(\max(2Mn,12n+5)\) 的前五项；对 \(n\ge5\)，该下标不超过 \(B_Mn\)。因此不能把原来的 \(+5\) 无代价删去，也不需要让它永久增加线性费用。

原实际 good-prime 内容、pure/mixed conductor 分解及系数规范的完整复核给出：对每个 \(j\ge0\)、所有 \(1\le k\le n\)，
\[
\boxed{L_{B_Mn}^2[x^k](\theta_x^jF_q)\in\mathcal O_K,
\qquad K=\mathbb Q(\zeta_M+\zeta_M^{-1}).}
\tag{F.19}
\]
该式同时控制所有素数及其上方素理想。\(p=2\)、混合导子的零余类及正弦归一化均已在同一原对象上处理。这里是完整上界，未声称为最优分母。

关系假设下，实际源保持词给
\[
(C_*-I)\widehat D a_q=\nu(q)\widehat Dh_B\ne0.
\]
其齐次继续轨道张成 20 维。原点和 B 都固定初始函数，故若 \(T_{16}\) 也固定它，构成 \(C_*\) 的所有生成元就都固定它，矛盾。另一方面 \(T_{16}\) 在齐次 20 维像上恒等。因此原函数不属于这 20 维空间，它的完整 monodromy 轨道至少 21 维。

任一有理系数微分方程都湮灭一个解的全部继续，故最小标量阶数至少为 21。这证明实际函数族
\[
\boxed{F_q,\theta_xF_q,\ldots,\theta_x^{20}F_q
\ \text{在 }K(x)\text{ 上线性无关}.}
\tag{F.20}
\]
这里已经给出实际 21 行；没有把 38 维或 56 维状态空间当作算术秩。

任何使 \(F_q\circ\phi\) 全盘单值亚纯的同一映射，也使其全部 Euler 导数单值亚纯，因为
\[
(\theta_xF_q)\circ\phi
=\frac{\phi}{\phi'}(F_q\circ\phi)'.
\]
原数域 CDT 的印刷版本要求全盘全纯。令
\[
\Delta(z)=1-385277200z+707092545536z^2-17592186044416z^3,
\]
\[
P_M(x)=\bigl[x(1-16Q_Mx)\Delta(Q_Mx)\bigr]^{42}.
\]
正文证明完整状态的最低局部指数，连同新增最多 25 阶 Euler 微分，使这个同一整数多项式清除所有可能极点；任意分歧度会把两者的阶数同比例相乘。最终 21 行为
\[
H_{q,j}=P_M\theta_x^jF_q,\qquad 0\le j\le20.
\]
独立性及 (F.19) 的完整前缀分母界均保持。不能直接把原数域定理未经说明地改写为亚纯版本；这里实际满足了它的全纯条款。

21 个相同行的 profile 都是 \((B_M,B_M)\)，所以
\[
\boxed{\tau=2B_M.}
\tag{F.21}
\]
令 \(d_K=[K:\mathbb Q]\)，各嵌入分别选择实际合法映射，定义
\[
S_K=\frac1{d_K}\sum_\sigma\log|\phi_\sigma'(0)|,\qquad
E_K=\frac1{d_K}\sum_\sigma E(\phi_\sigma),
\]
\[
E(\phi)=\iint_{\mathbb T^2}
\log|\phi(u)-\phi(v)|\,d\mu(u)d\mu(v).
\]
现在原 CDT 数域定理的入口与欲得矛盾已落实为同一函数包上的两个明确不等式：
\[
\boxed{S_K>2B_M,\qquad 21(S_K-2B_M)>E_K.}
\tag{F.22}
\]

## 六、已证的共同映射及其严格预算障碍

真实整数返回的有限多个好原点／B 芽，可沿实际继续路径接入继续曲面的有限树。在其薄 Jordan 邻域上作 Riemann 映射，确实得到同一个 scalar 及其导数族的共同映射。增加叶数不要求假定这些新芽的 Taylor 系数仍在原数域，因为算术输入始终是 (F.18) 的原芽。

但若映射仍遗漏另外两个鞍点，twice-punctured plane 的双曲度量给出原变量中的严格界
\[
|\phi'(0)|<0.01.
\]
它适用于多叶映射；仅增加这种返回叶，连正的入口都不能满足。

更强的限制只要求遗漏一个点。对
\[
\tau_{\log}(r)=H_{r-1}-\frac{r-1}{2r},
\]
无条件对数族 \(1,L,\ldots,L^{r-1}\)、\(L(x)=-\log(1-x)\) 的完整分母阵列给出：凡 \(\phi\) 遗漏 \(a\ne0\)，
\[
\boxed{E(\phi)-r\log|\phi'(0)|
\ge-(r-1)\log|a|-r\tau_{\log}(r).}
\tag{F.23}
\]
正文从严格递降多重和证明其每行分母为
\(\prod_{j=1}^kL_{\lfloor n/j\rfloor}\)，再用 CDT 及入口外的两次 Jensen 公式证明 (F.23)。这一界不假设单射，不限制叶数，也不要求各嵌入遗漏同一个点。

原三个鞍点和 \(1/16\) 都在 \((0,1/16]\)；算术缩放后为这些值除以 \(Q_M\)。取 \(r=21\)。若每个嵌入的映射整体遗漏其中至少一点，则
\[
\boxed{E_K-21S_K
\ge\kappa_M:=20\log(16Q_M)-21H_{20}+10
>\frac{16}{15}>0.}
\tag{F.24}
\]
因此这整个映射类无法满足 (F.22)，即使把同一尺度下的分母费用进一步降为任意非负值也无济于事。若只有部分嵌入遗漏，正文给出其余嵌入必须额外补偿的明确平均预算；没有错误地要求每个嵌入都具有同样的叶。

## 七、其余奇点的实际整数纤维条件

原点固定的 20 维商有三维 Taylor 子空间，三个鞍点坏行在其上恰好构成坐标。把其它鞍点的秩一行也用整数群代数实现后，二阶余子式给出三个实际整数平移 \(W_{B,q},W_{1,q},W_{2,q}\)。它们严格交换；对 \(n\in\mathbb Z^3\)，三个坏行分别为
\[
\boxed{\alpha_i+n_i\delta_i,\qquad
\delta_i\ne0,\quad i=B,1,2.}
\tag{F.25}
\]
所以在这个明确返回族中，鞍点 \(i\) 存在好纤维，当且仅当
\[
\boxed{-\alpha_i/\delta_i\in\mathbb Z.}
\tag{F.26}
\]
原关系只给 \(\alpha_B=0\)。其余两式不能由复线性可解、维数计算或轨道稠密性推出，也尚未由原关系证明。

若这些整数条件另外成立，就能把三个鞍点各自的真实好纤维接到同一有限树中；\(1/16\) 的实际二阶局部分歧则由完整系统的半单留数单独处理。这类条件性全点映射确实超出 (F.24) 的遗漏值排除范围。但是相关整数条件、各嵌入的可用性和同一映射的足够强导数／能量估计仍须证明。

因此当前结果是：**旧运输已全部结束；一般方向检测、23／20 维结构、真实整数好返回、实际 21 行及全部有限处已接通；已经构造的受限共同映射被严格预算排除，而能够完成 (F.22) 的一般实际映射尚未得到。** 这说明最后未完成的是具体的全局解析与算术矛盾，不能把它写成已证引理。

---

# 证明正文

以下收录本轮各分篇的完整推导。较早冻结审查中仍采用条件语气的地方，由相邻的时序说明标明已经完成的输入；其原始代码与证据哈希保持不变。

---

# 第 1 篇：完整成对运输结果

独立原稿：route6-work/transport-canonical-paired-result.md。

# 原 canonical 成对 Source 的完整区间认证

2026-10-18。固定原始系统 SHA-256 为
cd25983f94fabd04d1eaba26cc28c52917c95ef4be24a8b67cef0ab319e7ab0f。

## 已完成的实际结果

两个原 Source 最高 jet 首系数均为一。第一支为原坐标 \(e_{102}\)、参数 \(1/3\)，第二支为 \(e_{143}\)、参数 \(2/3\)。它们分别在精确不变的 92、93 维系统上，沿完全相同的 299 段固定路径完成运输。

两支都用 4096 位 Arb 和 3072 阶 Frobenius 起始。局部 Taylor 的相对截断目标分别为 3000、3072 位。第一支运行 2111.03 秒，第二支运行 2184.28 秒；两支均以完整 phase 9 和非零认证状态结束。没有未结束的 transport 进程。

原输出是 \(R_3=-81\theta^4U_2\)。独立组合程序在 8192 位精度下重新读取两个 checkpoint 的精确二进制有理中点与误差上端点，独立从 Newton 基变换重建输出行，并核验系统、路径、基、缓存和脚本身份。它取两个独立复矩形误差的 Minkowski 和，没有利用任何假定的误差相关性。

对反射兼容的原 canonical 种子

\[
\eta=e_{102}+\frac{e_{143}}{32}
\]

得到的 scalar 变化 \(\mathcal F_\eta\) 满足严格有理不等式

\[
\boxed{
1.2306133058143733607669374818341247\times10^{-11}
<
\Re\mathcal F_\eta
<
1.2306133058143733607669374818341248\times10^{-11}.
}
\]

\[
\boxed{|\Im\mathcal F_\eta|<1.78\times10^{-238}.}
\]

保存的实部、虚部实际 dyadic 半径均小于 \(1.78\times10^{-238}\)。有限位十进制显示中的较大半径只是显示截断的包围，不能将它和传播误差混淆。虚部与零相容；本证书没有声称虚部在数学上恰等于零。实部严格为正已经证明整个复变化非零。

## 同一原规范中的数学含义

由精确反射、压缩原点 Jordan 及非零半部系数，

\[
PEV_2^{1/3}=3\pi\sqrt3\,\gamma_{1/3}Y_\eta,
\qquad
\gamma_{1/3}>0,\qquad
P=EB_0E-9E.
\]

实际 scalar 变化是 canonical B 的 image 值和 core 配对的乘积。因此上面的非零证书证明 \(\widehat\ell_{B,2}(Y_\eta)\ne0\)，进而证明实际短词探针 \(K_P(1/3)\ne0\)。

独立审查通过的 cot 原语还有

\[
K_J(1/3)=\frac{\gamma_{1/3}}2\widehat\ell_{B,2}(Y_\eta),\qquad
K_J(0)=0,\qquad K_E=K_J'.
\]

由此 \(K_J\) 不恒定，旧实际探针 \(K_E\) 也不恒零。这个转移使用的是原完整 Pearson forcing 的精确参数导数结构及唯一半整数提升，不是把新的 P 探针直接改名为旧探针。

本结果不证明 \(K_E(1/3)\ne0\)，不为整数词附加原点全纯性，不单独给出共同好叶或 CDT 负预算，也不构成 Milnor 猜想的证明。

## 原始证据

- 完整成对证书：[transport-canonical-paired-complete.json](route6-work/transport-canonical-paired-complete.json)。SHA-256：
  a9a9e45cf9323ec01888c5e350f3fad653eb1f221f92a69cb8433f0c022598f4。
- 严格有理包围及 依赖清单：[transport-canonical-paired-rational-enclosure.json](route6-work/transport-canonical-paired-rational-enclosure.json)。SHA-256：
  d2eff9177c286391bb8caf5410f309d91aa4866b36bc4a561d75aaec2c04b96f。
- 镜像完整结果：[transport-mirror-complete.json](route6-work/transport-mirror-complete.json)；其精确 checkpoint、256 位逐元素向上取整缓存、预算和独立 wrapper 的 SHA 均在上述清单与 provenance 中。
- 独立重建程序：[combine_source_pair.py](route6-work/combine_source_pair.py)。
- 数学与误差证明：[transport-independent-audit.md](route6-work/transport-independent-audit.md)、[canonical-paired-source-reduction.md](route6-work/canonical-paired-source-reduction.md)、[source-pairing-cross-audit.md](route6-work/source-pairing-cross-audit.md)。

---

# 第 2 篇：冻结运输的数学误差审查

**时序与范围说明。** 本篇是运输运行期间冻结的数学审查，其‘截至本审查’保留原时间点。两路运输随后都已完成，最终状态见前篇；本篇的误差推导和代码身份保持原样。

独立原稿：route6-work/transport-independent-audit.md。

# 92 维 Source 运输的独立证书审查

审查日期：2026-10-18。审查对象是冻结的 \(M=3,d=2\) ambient derivative-source 系统，
不是原关系 \(q\) 的实际源芽。本文只读审查运行代码，没有修改正在运行的脚本。

## 0. 审查结论与证据范围

没有发现需要中止当前 4096 位、Frobenius 阶数 3072、局部相对尾界 3000 位、
299 段冻结路径运行的数学错误。下列机制均有有效的区间证明：

1. 固定精确 dyadic 平衡后的分量误差传播；
2. 256 位 Arb majorant 到逐元素向上取整 binary64 的缓存；
3. Frobenius 初值、Taylor 截断及区间舍入误差；
4. 相同路径、基及精度下的精确 dyadic 检查点恢复；
5. 对恢复后的实际标量行计算最终区间，而不是只查看状态变化。

截至本审查，完成的先验预算只证明这些参数具有可行的误差余量。
只有完整运输输出中的最终标量区间不含零，才能把本次运输升级为非零配对证书。
即使该证书成功，它证明的仍是指定 ambient 导数源方向的非零配对；
不自动证明某个 canonical \(q\) 配对，更不自动证明原周期关系不可能。

### 0.1 固定版本

| 对象 | SHA-256 |
|---|---|
| `transport_componentwise.py` | `5e07c6153360829529572c735d5dd7fa77131e5e458b1a1d62b3a4f0fb3415c2` |
| `transport_budget.py` | `e830f993b4c84f4ecb88446727ee4b1d3ceacf9df76828ccf398b0a862f6050f` |
| 继承的 `certify_uniform_source_orbit.py` | `96514dd9f67b90b9d9c5a5976f22c0855fe63550df2ecbb751db5d8e788c86f0` |
| `full-companion-M3-d2.json` | `cd25983f94fabd04d1eaba26cc28c52917c95ef4be24a8b67cef0ab319e7ab0f` |
| `transport-majorants-256.npz` | `d988dcd5fb20ec97b433a5a773a2bdee0836b6bf913423628df59919b7f24de0` |

缓存含 299 个 \(92\times92\) 矩阵，所有元素有限且非负。
生成脚本对每个元素执行向上比较，共 \(299\cdot92^2=2\,530\,736\) 次。
审查核对了实现与成功输出记录；本文没有把一次新的浮点扫描冒称为独立数学证明。

## 1. 固定的数学系统与坐标

原稀疏系统保留的下标为

\[
\{0,\ldots,62\}\cup\{83,\ldots,102\}
\cup\{156,\ldots,164\}.
\]

它含 63 个矩坐标、20 个 \(\xi=1/3\) 导数源坐标和 9 个相应 inverse-Euler 坐标。
`exact_data` 用有理运算核对每个被舍弃行，证明没有从保留列流入舍弃行的项。
因此这确实是原 188 维系统的闭合不变子系统。

Newton 基为精确有理基。三个矩模态的代数特征值分别由
\((25,26),(1810,1811),(385275364,385275365)\) 三个有理区间固定。
每个特征向量首分量归一为 1，根的区间细化及模态逆矩阵都由 Arb 包含。
随后平衡只使用缓存中的固定整数幂：

\[
R_{ij}\longmapsto 2^{p_j-p_i}R_{ij}.
\]

浮点优化器提出整数 \(p_i\) 没有问题；整数幂一旦固定，所有证明均在该精确基下重新建立。
高精度运行必须复用缓存的这组幂，当前加载器已经这样做。
256 位与 4096 位根区间无需彼此嵌套，只需都包含由相同有理隔离区间指定的同一个精确根。

### 1.1 非零极点秩一的精确证书

新脚本先把有理分子矩阵对三次极点多项式取余。
它找到与该多项式互素的非零主元，并验证全部

\[
A_{ij}A_{i_0j_0}-A_{ij_0}A_{i_0j}\equiv0.
\]

这同时证明三个代数极点处的秩为一。
在 \(z=1/16\) 又直接在 \(\mathbb Q\) 上验证同一组等式。
四个极点均为单根，分母导数非零，故结论适用于留数。
常量可逆坐标变换保持秩。

因此用非零主元列 \(u\) 和主元行除以主元所得的 \(v\) 替代 \(R=uv\)
是经过精确证明的矩阵恒等式，不是把近似低秩当作精确低秩。
Arb 的主元区间不含零保证实际除法合法。

## 2. 分量 majorant 的证明

一段直线写为 \(z=c+th\)，\(0\le t\le1\)。同一初值问题的误差满足

\[
e'(t)=A(t)e(t),\qquad
A(t)=\sum_p\frac{f_pR_p}{1+tf_p},\qquad
f_p=\frac h{c-p}.
\]

取 \(\eta_p\ge |f_p|\)，并经区间比较确认 \(\eta_p<1\)。则

\[
\left|\frac{f_pR_{p,ij}}{1+tf_p}\right|
\le\frac{|f_pR_{p,ij}|}{1-\eta_p},
\]

且对角项满足

\[
\Re A_{ii}(t)\le
\sum_p\left(\Re(f_pR_{p,ii})
+|f_pR_{p,ii}|\frac{\eta_p}{1-\eta_p}\right).
\]

令 \(B\) 的对角为右式的向上端点，非对角为相应绝对值上界。
于是 \(B\) 为 Metzler 矩阵，且向量绝对值的上 Dini 导数满足

\[
D^+|e(t)|\le B|e(t)|.
\]

正系统比较定理给出

\[
|e(1)|\le e^B|e(0)|.
\]

Arb 的矩阵指数包含精确 \(e^B\)。因为精确矩阵逐元素非负，
对每个区间取 `abs_upper()` 是合法上界，即使精确零附近的区间有微小负下端点。
若本步局部误差逐分量不超过 \(\delta\)，则

\[
E_{\rm next}=M E_{\rm old}+\delta\boldsymbol1,
\qquad M\ge e^B
\]

按分量向上取整即可。当前 `propagate` 正是此式。
这里保留负的对角中心项是合法且决定性的一步，并未要求 \(B\) 本身非负。

## 3. 低精度缓存为何可用于高精度运输

`upper_float` 先将 Arb 的非负精确上端点 \(x\) 转为 binary64 候选 \(d\)，
然后不断执行 `nextafter(d,+inf)`，直到 Arb 确认

\[
\operatorname{arb}(d)\ge x.
\]

Python binary64 在这里按其精确 dyadic 值转换为 Arb。
比较成功是严格的区间谓词，不是比较两个近似十进制打印值。
因此生成后的每个 binary64 元素确实是数学上的上界；
后续 `arb_mat(cached.tolist())` 恢复同一精确 dyadic 矩阵。
使用 256 位建立上界并不要求以后也以 256 位计算状态。

另外，缓存冻结了每一步的 phase 和精确 rate \(2^k\)。
高精度运行逐步要求 phase 相同并复用同一 rate，所以得到同一精确代数路径。
它没有用不同精度重新运行步长选择，从而避免了把另一条路径的传播矩阵拿来使用。

### 3.1 两个应准确记录的边界

第一，缓存内部目前绑定 source JSON 哈希、平衡幂和路径列表，
但未内嵌构造时的 helper/继承脚本哈希。
所以这个缓存不是可以脱离构造代码任意重用的通用自验证证书。
当前固定实例应与 §0.1 的代码及生成输出一起保存、审查；
不能仅凭加载器认可同一 source JSON，就允许将来替换模态基或路径公式后继续使用。
本次运行这些对象没有改变，因而不存在数学失配。

第二，`upper_float` 在首次转换后检查有限性，没有在每次 `nextafter` 后重复检查。
任意极端输入理论上可能向无穷溢出。
本次缓存全部有限且加载器也执行有限性检查，故这个通用输入边界不影响当前证书。

## 4. Frobenius 初值与尾界

令 \(t=1-16z\)，\(\lambda=-33/2\)。写

\[
y(t)=t^\lambda g(t),\quad g(t)=\sum_{n\ge0}v_nt^n,
\quad
\frac{dy}{dt}=\frac{R_*}{t}y+
\sum_{p\ne1/16}\frac{R_p}{t-\tau_p}y,
\quad\tau_p=1-16p.
\]

精确有理检查已经证明种子为 \(R_*\) 的 \(\lambda\)-特征向量。
§1.1 的秩一结果和 \(\lambda\ne0\) 进一步给出

\[
R_*^2=\lambda R_*.
\]

因此对正整数 \(n\)，

\[
((n+\lambda)I-R_*)^{-1}
=\frac{I+R_*/n}{n+\lambda}.
\]

这证明原脚本使用的简化递推是精确的。
仅检查某个区间残差包含零本来不足以证明这个恒等式；
这里有额外的精确有理特征向量检查及新的秩一证书，补足了所需前提。

代码取 \(r=1/4\)、\(t_0=1/16\)。所有正则极点满足 \(|\tau_p|>r\)：
最近者由 \(25<\lambda_1<26\) 给出
\(\tau=1-16/\lambda_1>9/25>1/4\)，其余更远。

令 \(a_n\) 为计算得到的 \(\|v_n\|_\infty\) 上界，
\(d_p\le|\tau_p|\)、\(r_p\ge\|R_p\|_\infty\)，并令

\[
A_*(r)=\sum_{p\ne1/16}\frac{r_p}{d_p-r}.
\]

从递推的三角不等式得到，对足够大 \(n\)，

\[
(n-|\lambda|-\|R_*\|)a_n
\le\sum_{p\ne1/16}r_p
\sum_{j<n}\frac{a_j}{d_p^{n-j}}.
\]

对有限尾和 \(T_{N,L}=\sum_{n=N+1}^L a_nr^n\) 求和，
把已知前缀 \(j\le N\) 和未知尾部 \(j>N\) 分开，可得

\[
\begin{split}
&(N+1-|\lambda|-\|R_*\|-rA_*(r))T_{N,L}\\
&\quad\le
\sum_{p\ne1/16}\frac{r r_p/d_p}{1-r/d_p}
\sum_{j=0}^N a_jr^j(r/d_p)^{N-j}=:\mathcal N_N.
\end{split}
\]

代码确认左侧括号严格正，故可令 \(L\to\infty\) 并推出收敛与尾界。
这一步没有先假定未知无穷尾绝对收敛，因此不存在循环论证。
在 \(t_0\) 处的尾界是

\[
\left(\frac{t_0}{r}\right)^{N+1}
\frac{\mathcal N_N}
{N+1-|\lambda|-\|R_*\|-rA_*(r)}.
\]

最后乘上精确 \(t_0^\lambda=2^{66}\)，并加入前缀区间的舍入半径。
初值误差因此覆盖了源系数、代数基和全部数值舍入误差。

## 5. Taylor 尾界与自适应阶数

本步以精确 dyadic 中点 \(y_c\) 为新的初值。
在一个通过区间比较确认满足

\[
|h|<\rho<\min_p|c-p|
\]

的圆盘内，取

\[
M(\rho)=\sum_p\frac{\|R_p\|}{|c-p|-\rho}.
\]

沿半径积分给出 \(\|y(z)\|\le\|y_c\|e^{\rho M(\rho)}\)。
Cauchy 估计因此证明 Taylor 的 \(N\) 阶截断误差不超过

\[
\boxed{\quad
\|y_c\|e^{\rho M(\rho)}
\frac{(|h|/\rho)^{N+1}}{1-|h|/\rho}.
\quad}
\]

自适应实现只用浮点估计提出整数 \(N\)，随后在 Arb 中逐项验证

\[
e^{\rho M(\rho)}
\frac{(|h|/\rho)^{N+1}}{1-|h|/\rho}
\le 2^{-b}.
\]

因此浮点估计即使不准确，也只会影响运行成本，不会影响证书有效性。
在有限个测试半径中挑选最小的已认证阶数，不应称为所有半径中的全局最优阶数。

旧误差没有进入 \(\|y_c\|\) 并非遗漏：本步 Taylor 求解的是以中点为初值的精确解；
上一段的误差另外由 §2 的 majorant 传播。
`midpoint` 以每个复分量的实部半径加虚部半径为误差上界，
这大于其欧氏半径，是安全的包围。局部尾界与此舍入误差相加后逐分量加入。

先验预算脚本中的 `rho=2|h|` 估算本身没有对所有可能输入单独断言 `rho<dist`。
当前正式运输的自适应半径每步重新严格验证所需圆盘条件，
所以先验估算不是最终尾界的逻辑前提。
未来不能把一个未验证圆盘条件的预算打印值单独当作截断证书。

## 6. 检查点恢复

中点状态的每个实部、虚部，以及每个误差上端点，
均保存为整数尾数和整数指数 \([m,e]\)，表示精确 \(m2^e\)。
误差没有通过有限位十进制打印往返，因此没有悄然缩小。

恢复要求以下 identity 字典完全相同：

- 工作精度、Frobenius/Taylor 默认阶数、局部相对尾位数；
- 主脚本与继承脚本哈希；
- source JSON 与冻结缓存哈希。

保存的 dyadic 数来自相同精度下的精确中点/端点，在相同精度恢复时可精确表示。
当前中心从初始点按前缀 phase/rate 列表重放。
因而保存状态仍对应同一个精确代数中心；
对根与中心的区间包围即使有不同的冗余宽度，也不改变所对应的精确路径。
绕圈之前的 `before` 状态及其误差也一并保存。

检查点写入使用临时文件加原子替换，避免正常进程中断留下半份 JSON。
恢复仍重新计算一次初值只是成本冗余，没有逻辑问题。
若以后优化，可在完整核验 identity 后跳过这次重算；本次不需要改动正在运行的脚本。

## 7. 最终输出与应保留的限制

最终使用精确恢复行 \(-81\theta^4 U_2\)；
在模态基中求和的系数来自三个特征向量首分量都为 1 的固定归一化。
对圈前、圈后状态误差求

\[
E_{\rm scalar}\le
\sum_j|\ell_j|(E_j^{\rm after}+E_j^{\rm before}),
\]

并将其加入标量区间。
只有有限区间不含零，输出才为 `CERTIFIED_NONZERO`。
这可证明指定的实际路径、实际恢复标量、指定 ambient Frobenius 种子配对非零。

以下推论仍然不成立：

- 不能因源块 92 维计算成功，就把它当成所有原 \(q\) 的 canonical 配对；
- 不能因某个源方向可检测，就把被 Source 投影消掉的原周期值重新恢复；
- 不能因本路径合法，就认定它满足算术 holonomy 所需的共同原点叶或整数 continuation word；
- 不能因运输得到非零，就认定全部有限处和负预算已经支付。

因此这份运输证书的数学价值是消除一个具体 ambient 配对的不确定性，
并可用于检验宣称在整个相应像空间都成立的统一消去条件。
它与一般 Milnor 猜想之间仍需另外建立原关系专属的全局与算术桥梁。

---

# 第 3 篇：canonical 配对与实际源降阶

**时序与范围说明。** 本篇中以成对非零为前提的接口，已由本卷第一篇的完整证书兑现。它本身不承担 Fourier 截止或全局共同叶结论。

独立原稿：route6-work/canonical-paired-source-reduction.md。

# 原奇配对的导数源：无 Γ 归一化、精确反射与降阶

本稿讨论原 raw Source 系统；它没有把新的直接积分源 \(G\) 与原 Source 混为一谈。
基线是提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad` 的
`ACTUAL_FULL_SOURCE_CLOSURE.md` 和 `full-companion-M3-d2.json`。
以下所有局部半部都位于 \(z=1/16\)，沿与现有运输相同的连接路径延拓。

本文的三个无条件结论是：原 value 源的半部系数严格非零；
反射两源之间存在明确的有理 Euler 恒等式；
指定反射导数源有至多 81 维的有理实现。
把该种子从原关系方向提取出来，使用第 4 节单独列明的 \(EB_0E\) 恒等式。
81 维是一个已构造性证明的上界，不是最小微分秩的断言。

## 1. 原 source 的系数及不需要 Γ 数值的非零半部

固定 \(d=2\)、\(0<\xi<1\)，令

\[
S_\xi(z)=\sum_{k\ge0}a_k(\xi)z^k,
\qquad
a_k(\xi)=\frac{(4k+1)!}{(k!)^{12}(k+1)^4}
\frac{\prod_{j=1}^{k}(j^2-\xi^2)^6}
{\prod_{j=1}^{2k}(j^2-\xi^2)}.
\]

写

\[
P_k(\xi)=\prod_{j=1}^{k}\left(1-\frac{\xi^2}{j^2}\right),
\qquad
P_\infty(\xi)>0.
\]

直接约去阶乘便得到

\[
a_k(\xi)=
\frac{(4k+1)!}{((2k)!)^2(k+1)^4}
\frac{P_k(\xi)^6}{P_{2k}(\xi)}.
\]

有限乘积的正性及 \(\sum_j\xi^2/j^2<\infty\) 说明极限乘积严格正。
中央二项式系数的渐近式给出

\[
\frac{a_k(\xi)}{16^k}
\sim C_\xi k^{-7/2},
\qquad
C_\xi=\frac4{\sqrt{2\pi}}P_\infty(\xi)^5>0.
\tag{1.1}
\]

原 source 的 \(z=1/16\) 留数有一个非整数特征值 \(-33/2\)，
其余部分解析。对应标量 source 的唯一非整数局部项为
\(t^{5/2}\)，其中 \(t=1-16z\)。因而有

\[
S_\xi(z)=A_\xi(z)+\mathcal A_\xi t^{5/2}H_\xi(t),
\qquad H_\xi(0)=1,
\tag{1.2}
\]

其中 \(A_\xi\) 与 \(H_\xi\) 在 \(t=0\) 解析。
这里不预设 \(\mathcal A_\xi\ne0\)。

令 \(x=16z\)。由 (1.1)，对正实 \(x\uparrow1\)，

\[
\frac{d^3}{dx^3}S_\xi(x/16)
\sim C_\xi\sqrt\pi\,(1-x)^{-1/2}.
\tag{1.3}
\]

例如置 \(x=e^{-u}\)，将求和乘以 \(u^{1/2}\)，
就得到 \(\int_0^\infty v^{-1/2}e^{-v}\,dv=\sqrt\pi\) 的 Riemann 和；
有限前缀消失，尾部由指数衰减控制。
另一方面，(1.2) 的解析项三阶导有界，而半部三阶导的首项为

\[
-\frac{15}{8}\mathcal A_\xi(1-x)^{-1/2}.
\]

比较即得精确的非零常数

\[
\boxed{\quad
\mathcal A_\xi=-\frac{16\sqrt2}{15}P_\infty(\xi)^5\ne0.
\quad}
\tag{1.4}
\]

使用 Euler 正弦乘积，可另写成
\(P_\infty(\xi)=\sin(\pi\xi)/(\pi\xi)\)。
证明半部非零和数值运输都不需要计算任何 Γ 连接系数。
运输可直接用最高 Euler jet 首系数为 1 的代数 Frobenius 种子，
因为 (1.4) 只留下一个已知非零的共同标量倍。

## 2. 反射两源的精确有理 Euler 关系

令 \(\eta=1-\xi\)。对
\(P^{\rm raw}_m(x)=\prod_{j=1}^{m}(j^2-x^2)\)，有限乘积消去给出

\[
\frac{P^{\rm raw}_m(x-1)}{P^{\rm raw}_m(x)}
=\frac{x}{1-x}\frac{m+1-x}{m+x}.
\]

利用偶性 \(P^{\rm raw}_m(1-x)=P^{\rm raw}_m(x-1)\)，得到

\[
a_k(1-\xi)=r_\xi(k)a_k(\xi),
\quad
r_\xi(X)=
\left(\frac\xi{1-\xi}\right)^5
\left(\frac{X+1-\xi}{X+\xi}\right)^6
\frac{2X+\xi}{2X+1-\xi}.
\tag{2.1}
\]

该式连 \(k=0\) 的常数项也满足，因为 \(r_\xi(0)=1\)。
令 \(\theta=z\partial_z\)，先在原 Taylor 芽按系数定义有理 Euler 算子，便有

\[
S_{1-\xi}=r_\xi(\theta)S_\xi,
\qquad
T_{1-\xi}=-r_\xi(\theta)T_\xi
-(\partial_\xi r_\xi)(\theta)S_\xi.
\tag{2.2}
\]

第二式中的 \(T_{1-\xi}\) 是在自己的源位置参数 \(\eta\) 上求导，
负号来自 \(d\eta/d\xi=-1\)。

可以先清除 (2.1) 的分母，得到多项式 Euler 恒等式，再做解析延拓。
这样不需要把多值的 inverse-Euler 运算假定为一个任意全局单值算子。
在 \(z=1/16\) 的纯非整数半部中，各分母 Euler 算子的齐次核都解析，
所以清分母恒等式唯一确定相应半部。本文的 \(r_\xi(\theta)\) 在半部上即按此理解。

在 \(\xi=1/3\) 时，

\[
\boxed{\quad
r(X)=\frac{(X+2/3)^6(X+1/6)}{32(X+1/3)^7}.
\quad}
\tag{2.3}
\]

其分子分母同为七次，因此在纯半部的最高 Euler jet 上的首系数比是
\(r(\infty)=1/32\)。这也与 (1.4) 的反射比完全一致。

## 3. 参数 jet 与 \(EB_0E\) 的精确身份

本节给出不依赖数值运输的源块证明。
令 \(B_0\) 为原点单圈 monodromy，\(B_{16}\) 为 \(1/16\) 的单圈 monodromy，
并令 \(E=(I-B_{16})/2\) 为半部投影。
在单个 value-source 的 20 阶系统中，\(E\) 秩一。

原点指数为

\[
0\ (12\text{ 次}),\quad -1\ (4\text{ 次}),\quad
\frac{1+\xi}{2},\frac{1-\xi}{2},\frac\xi2,-\frac\xi2.
\]

因此 \(\operatorname{tr}B_0=16\)。无穷远指数对应参数

\[
\frac12,\frac34,1,\frac54,\quad
1\ (4\text{ 次}),\quad
1+\xi\ (6\text{ 次}),\quad1-\xi\ (6\text{ 次}),
\]

故
\(\operatorname{tr}B_\infty^{\pm1}=4+12\cos(2\pi\xi)\)。
monodromy 积关系与 \(B_{16}=I-2E\) 给出

\[
\operatorname{tr}(B_0E)=6(1-\cos(2\pi\xi))=:\mu_\xi.
\]

秩一投影满足 \(EB_0E=\operatorname{tr}(B_0E)E\)，所以

\[
\boxed{EB_0E=\mu_\xi E\quad\text{在单 value-source 上}.}
\tag{3.1}
\]

上述迹只依赖局部指数；指数之间即使共振也不改变迹。
由于两端迹在取逆后相同，单圈方向的相反选择也给出同一个 \(\mu_\xi\)。

对参数族应用一阶 jet 函子。在与参数求导相匹配的局部框架中，
\(J(A)=\left(\begin{smallmatrix}A&0\\ A'&A\end{smallmatrix}\right)\)，
它保持乘法。因此在 \(J(E)\) 的像上，

\[
\boxed{\left.EB_0E\right|_{\operatorname{im}E}
=\begin{pmatrix}\mu_\xi&0\\ \mu_\xi'&\mu_\xi\end{pmatrix},
\qquad \mu_\xi'=12\pi\sin(2\pi\xi).}
\tag{3.2}
\]

这里的框架是 source 值及其参数导数的匹配框架，不能随意换成互不相关的两个种子。
全系统的 moment 与 inverse-Euler 商在 \(1/16\) 普通，
故 source 投影在全系统 \(E\) 像上单射。
因此 (3.2) 可唯一提升到全系统的相应半部像。

## 4. 原奇配对的合法导数种子

原反射两通道权重为 \(+c\) 与 \(-c\)。在原芽上，(2.2) 表明它们满足

\[
S_2=-r_\xi(\theta)S_1,
\qquad
T_2=r_\xi(\theta)T_1+(\partial_\xi r_\xi)(\theta)S_1.
\tag{4.1}
\]

对两通道的 \(E\) 像应用
\(N_\xi=EB_0E-\mu_\xi I\)。
注意 \(\mu_{1-\xi}=\mu_\xi\)，而
\(\mu'_{1-\xi}=-\mu'_{\xi}\)。
由 (3.2)，输出的 value 源为零，导数源满足

\[
T_1^{\rm out}=\mu'_\xi S_1^{\rm half},
\qquad
T_2^{\rm out}=r_\xi(\theta)T_1^{\rm out}.
\tag{4.2}
\]

若 \(c\ne0\)、\(\xi\ne1/2\)，由 (1.4) 与 \(\mu'_\xi\ne0\)，输出严格非零。
中点 \(\xi=1/2\) 本来就在原奇配对中消失。

对于 \(M=3\) 的这一反射对，最高 Euler-jet Frobenius 种子因此可精确取为

\[
\boxed{e_{102}+\frac1{32}e_{143}.}
\tag{4.3}
\]

这里下标是原 188 维 JSON 的零基下标。
两个单独种子都以其最高导数源 jet 的首系数 1 归一化。
只有这两个已归一化对象才能按 \(1/32\) 相加。
单独计算 \(e_{102}\) 的非零配对并不能取代 (4.3) 的非零配对。

这一提取仍然只位于 Source 的半部及 monodromy 模块内。
它没有重新获得被 \(E\) 消掉的齐次周期值，也没有证明原点 continuation word
具有 holonomy 定理所需的共同叶或负预算。

## 5. 20 阶源的精确降阶

记原源算子为

\[
L_{20}=q(\theta-1)-zp(\theta),
\]

\[
\begin{split}
q(X)&=(X+1)^{12}(X+2)^4
((2X+1)^2-\xi^2)((2X+2)^2-\xi^2),\\
p(X)&=\prod_{i=2}^{5}(4X+i)(X+1)^4((X+1)^2-\xi^2)^6.
\end{split}
\]

它们对所有 \(\xi\) 都有共同因子 \((X+1)^5\)。
利用 \(\theta z=z(\theta+1)\)，得到精确 Ore 因式分解

\[
L_{20}=\theta^5L_{15}.
\]

原完整 value Taylor 芽满足 \(L_{15}S=0\)，因为取消后的分母仍在 \(X=-1\) 为零；
一阶参数导数满足相应的 15 阶非齐次方程。

在 \(\xi=1/3\) 时，\(p,q\) 还共享 \(X+2/3\)，故

\[
\boxed{L_{20}=\theta^5(\theta-1/3)L_{14},\quad
L_{14}=Q(\theta)-zP(\theta),}
\tag{5.1}
\]

\[
Q(X)=16X^7(X+1)^4(X-2/3)(X-1/6)(X+1/6),
\]

\[
P(X)=256(X+1/2)(X+3/4)(X+5/4)(X+2/3)^5(X+4/3)^6.
\]

若 \(f\) 是 20 阶系统的纯半部，则 \(L_{14}f\) 仍是纯半部，
同时位于 \(\theta^5(\theta-1/3)\) 的核。
该 Euler 算子在 \(z=1/16\) 普通，其核在该点解析。
解析部与非整数半部交为零，故 \(L_{14}f=0\)。
这说明指定导数源只需 14 个 source jet；
它没有断言整个原 20 维 ambient 解空间都降到 14 维。

## 6. 反射后的真实强迫与至多 86 维实现

原 moment 方程写为

\[
L_dU=z(D_1(\theta)T_1+D_2(\theta)T_2).
\]

原 JSON 中 \(Q_d\) 的最高 \(\theta\) 系数为 1。
因此最后三个 moment 方程的 source 列在 \(z=0\) 的值，
正好给出 \(D_r\) 的多项式与 inverse-Euler 系数。
`paired-source-reduction.py` 由这个恒等关系直接提取精确有理函数，
随后计算 \(D_1+rD_2\)，没有进行浮点拟合。

对三个分量，取消后的分母分别为非零有理常数乘以

\[
\begin{array}{c|c}
\text{分量}&\text{分母}\\\hline
1&X^4(X+1/3)(X+5/6)\\
2&X^4(X+1)(X+1/3)(X+5/6)\\
3&X^4(X+1)^3(X+1/3)(X+5/6).
\end{array}
\tag{6.1}
\]

三个多项式商的次数均为 17。
尤其，单看 \(r\) 出现的七重 \(X+1/3\) 分母，在真实强迫求和中发生了精确约消；
不能按其未约消形式增加七层算术或状态成本。

由 (5.1) 可把所有高于 13 的 source 导数化为 14 个 jet 的有理线性组合。
按 (6.1) 保留四个 \(\theta^{-1}\) 层、三个 \((\theta+1)^{-1}\) 层、
各一个 \((\theta+1/3)^{-1}\)、\((\theta+5/6)^{-1}\) 层，便得到

\[
63+14+9=86
\]

维有理实现。这个实现可能在所用坐标中具有较高阶的极点；
降维并不自动产生更小的 Frobenius 或误差预算。

## 7. 用 Bézout 恒等式去掉五个非零 Euler 层

以下消去只用于 \(1/16\) 处的纯半部及其唯一纯半部提升，
不适用于任意加入 Euler 齐次核的 ambient 状态。

### 7.1 一般消去引理

设 \((Q(\theta)-zP(\theta))f=0\)，令 \(h(X)=(X-\alpha)^m\)。
若 \((X+1-\alpha)^m\mid P(X)\)，写
\(P=(X+1-\alpha)^mP_0\)，并有

\[
A(X)Q(X)+B(X)h(X)=1,
\]

则

\[
R=B(\theta)+zA(\theta+1)P_0(\theta)
\quad\Longrightarrow\quad h(\theta)Rf=f.
\tag{7.1}
\]

证明只需把 \(h(\theta)\) 移过 \(z\)，然后用 \(zPf=Qf\)。
类似地，若 \((X-1-\alpha)^m\mid Q(X)\)，写
\(Q=(X-1-\alpha)^mQ_0\)，且

\[
A(X)P(X)+B(X)h(X)=1,
\]

则

\[
R=B(\theta)+z^{-1}A(\theta-1)Q_0(\theta)
\quad\Longrightarrow\quad h(\theta)Rf=f.
\tag{7.2}
\]

所有系数在 \(z=1/16\) 解析，所以 \(Rf\) 仍为纯半部。
它与指定的 \(h(\theta)^{-1}f\) 的差属于 \(h(\theta)\) 的解析核，
因此在纯半部中两者相同。

### 7.2 对本源应用

`paired-source-bezout.py/json` 完整记录并用有理运算验证了三个 Bézout 证书：

| \(\alpha\) | \(m\) | 使用的可整除因子 | 方式 |
|---|---:|---|---|
| \(-1\) | 3 | \(X^3\mid Q\) | (7.2) |
| \(-5/6\) | 1 | \(X-1/6\mid Q\) | (7.2) |
| \(-1/3\) | 1 | \(X+4/3\mid P\) | (7.1) |

每一行所需的另一个多项式都与 \((X-\alpha)^m\) 互素。
因此 (6.1) 的五个非零 Euler 层可全部写成 source 的有理微分输出。
剩下四个 \(\theta^{-1}\) 层，得到

\[
\boxed{63+14+4=81\text{ 维的有理实现上界}.}
\tag{7.3}
\]

这只证明存在一个可显式输出的较小系统。
目前完整区间运输仍沿直接从原 JSON 得到的不变子系统进行：
\(e_{102}\) 使用 92 维，\(e_{143}\) 使用 93 维。
这样先完成对原规范的认证，再评估新的 81 维有理坐标是否实际降低成本。

## 8. 当前认证与原猜想之间的边界

镜像系统由原 JSON 的依赖图从 \(e_{143}\) 求闭包，恰为
63 个 moment、20 个 derivative-source 和 10 个 inverse-Euler 状态。
其 Newton 源根是
\(-1/3,1/3,1/6,5/6,-1\times4,0\times12\)。
有理计算验证局部第 82 个坐标仍对应原 \(e_{143}\)，
且留数作用精确为 \((-33/2)e_{143}\)。

完整配对证书须在两个单独运输都完成后，从 exact dyadic 检查点重建误差球，
再按 (4.3) 取 Minkowski 和。
任何有限小数相减、假定两份区间误差相关而抵消、
或只证明其中一个单通道非零，都不足以代替这一步。

即使得到 (4.3) 的非零标量证书，它仍只完成一个具体的 canonical 配对检测。
一般 \(N\) 的所有原关系方向、整数 continuation word 的原点合法性、
共同可用叶及完整负预算，必须分别由相应全局定理完成。
本文没有将这份局部/全局运输证书改称为 Milnor 猜想的证明。

---

# 第 4 篇：实际压缩原点算子

独立原稿：route6-work/source-compressed-origin-reconstruction.md。

# 完整 Source 反射像的短谱重构与实际成对 jet 种子

2026-10-18。本轮精确推导及独立交叉核。输入是仓库实际完整 raw Source 方程和完整高三矩/Euler 扩张；这里不把有理微分连接自动认作有理 monodromy 表示。

**结论。** 对原固定整数 $d\ge2$、每个 $M\ge3$，完整反射像 $W=\operatorname{im}E_{16}$ 上的压缩原点算子 $A=E_{16}B_0E_{16}$ 具有显式代数整数特征值 $6(1-\cos(2\pi r/M))$，每个参数一阶 jet 块至多二阶。它给出次数 $O(M)$ 的群代数重构恒等式：任一 $v\in W$ 可由其原点变分 $(B_0-I)v$ 重构。因此，任何与实际解析继续交换的标量微分输出，若把 $v$ 变成原点单值芽，就必把它变成零芽。这个结论覆盖完整 ambient 反射像，且不要求 unknown connection constants 属于原数域。

此外，$M=3,d=2$ 的原 canonical 奇源对在压缩算子下精确给出代数 Frobenius 种子 $e_{102}+e_{143}/32$。它是成对 derivative-only 种子；单独 $e_{102}$ 的运输不能代替它。

本文没有证明原周期非零、没有构造删去全部坏点的一个整数词，也没有得到 CDT 负预算。

## 1. 已建立输入和所用规范

原 raw 源为

\[
S_{\xi,d}(z)=\sum_{k\ge0}
\frac{(4k+1)![(1-\xi)_k(1+\xi)_k]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}}z^k,
\qquad T_{\xi,d}=\partial_\xi S_{\xi,d}.
\]

参数导数只作用于源参数；原方向权 $c_q(r)$ 在该导数中保持固定。使用同一个基点、同一组匹配的原点及 $1/16$ lollipop。记实际继续算子为 $B=B_0$、$T=T_{16}$、$E=(I-T)/2$。下面的算子乘积遵循同一个继续次序。

仓库来源：

- `research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md`，§§4–6：完整 raw 方程、所有固定参数下的实际 rational companion、moment/Euler 核在 $1/16$ 普通及完整耦合。
- `research/structural-period/source-retraction-20261004/PROOF_ZH.md`：旧的规范 Source 返回与 $O(M^2)$ 长度群代数重构。该旧稿处理规范源商；本文的新压缩公式直接作用于完整 raw 反射像。
- `research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md`，§3.3：实际 raw 反射首系数，用于第 6 节的 canonical 种子规范。
- `research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md`：现有 full $M=3,d=2$ 残基种子及与原点修复问题的接口。

以下局部论证直接使用完整实际方程，不依赖只在不可约非共振情形适用的 Levelt companion 等价。

## 2. 完整 raw 方程的两个全参数特征多项式

置 $n=2d+16$、$\theta=z\,d/dz$。实际方程是

\[
L_\xi=q_\xi(\theta-1)-zp_\xi(\theta),
\]

\[
\begin{aligned}
q_\xi(k)&=(k+1)^{12}(k+2)^{2d}
          ((2k+1)^2-\xi^2)((2k+2)^2-\xi^2),\\
p_\xi(k)&=\prod_{j=2}^{5}(4k+j)(k+1)^{2d}
          ((k+1)^2-\xi^2)^6.
\end{aligned}
\]

两者次数都是 $n$，首项系数分别为 $16,256$。在原点的指数为

\[
0^{\times12},\quad (-1)^{\times2d},\quad
\frac{1-\xi}{2},\frac{1+\xi}{2},-\frac\xi2,\frac\xi2.
\]

因而，包括所有共振 Jordan 情形在内，特征多项式严格为

\[
\boxed{P_B(X)=(X-1)^{12+2d}
 (X^4-2\cos(2\pi\xi)X^2+1).}\tag{2.1}
\]

在无穷远的指数为

\[
\tfrac12,\tfrac34,1,\tfrac54,
1^{\times2d},(1-\xi)^{\times6},(1+\xi)^{\times6}.
\]

实际回路乘积 $BT$ 或 $TB$ 与无穷远回路的逆共轭。上述特征值集合在取逆下保持，因此

\[
\boxed{P_{BT}(X)=(X-1)^{2d+1}(X+1)(X^2+1)
 (X^2-2\cos(2\pi\xi)X+1)^6.}\tag{2.2}
\]

这些等式只要求正则奇点的指数给出 monodromy 特征值；不要求 monodromy 可对角化。

在 $t=1-16z=0$ 处，完整 raw companion 残基秩为 $1$，唯一非零特征值是

\[
\lambda=(2d-\tfrac32)-(n-1)=-\tfrac{33}{2}.
\]

秩一残基满足 $R^2=\lambda R$，故半单；其两个特征值 $0,\lambda$ 的差不是非零整数。标准 Frobenius 递推的每一步因此可逆，存在全纯可逆 gauge 把局部系统化成该常系数残基。于是

\[
T^2=I,\qquad \operatorname{rank}(I-T)=1.\tag{2.3}
\]

这里 $\lambda$ 与 $d,\xi$ 均无关，故 $\xi=1/3,1/2,2/3$ 的其他点共振没有破坏 (2.3)。

## 3. 压缩原点算子的精确值及参数 jet

先取一个 raw value 系统。$W_\xi=\operatorname{im}E$ 为一维，所以必有

\[
EBE=\mu(\xi)E.
\]

利用 $E^2=E$ 及迹的循环性，

\[
\begin{aligned}
\mu(\xi)
 &=\operatorname{tr}(EBE)=\operatorname{tr}(BE)\\
 &=\tfrac12\{\operatorname{tr}B-\operatorname{tr}(BT)\}\\
 &=\tfrac12\{12+2d-(2d+12\cos(2\pi\xi))\}.
\end{aligned}
\]

因此

\[
\boxed{\mu(\xi)=6(1-\cos(2\pi\xi)),\qquad
\mu'(\xi)=12\pi\sin(2\pi\xi).}\tag{3.1}
\]

这比只列出谱数据更强：秩一性质使上述迹差确定整个压缩算子。

现在加入实际一阶参数导数。选择在参数邻域内解析变化的非零反射解 $f_\xi$。在完整 value/derivative 源上采用

\[
e_{v,\xi}=(f_\xi,\partial_\xi f_\xi),\qquad
e_{t,\xi}=(0,f_\xi).
\]

实际 jet 继续由对固定回路的继续等式微分得到。等式 (3.1) 在参数邻域中恒成立，而非只在离散采样点成立，故合法地给出

\[
A e_{v,\xi}=\mu e_{v,\xi}+\mu'e_{t,\xi},\qquad
A e_{t,\xi}=\mu e_{t,\xi},\qquad A=EBE.
\tag{3.2}
\]

所以在这一规范基中矩阵为

\[
\boxed{A|_{\operatorname{im}E}=\begin{pmatrix}\mu&0\\\mu'&\mu\end{pmatrix}.}\tag{3.3}
\]

若导数坐标使用 $\partial_\xi/M$，非对角项同时变成 $\mu'/M$；不能丢掉这一固定 gauge 因子。中心参数 $\xi=1/2$ 时 $\mu'=0$，块为 $12I$，仍被 $(X-12)^2$ 消去。

## 4. 向完整高三矩/Euler 系统的无损提升

令 $V$ 为实际完整系统的解空间，$\pi:V\to V_s$ 取出全部保留的 raw value/一阶 jet 块。它是实际 monodromy 等变映射。其核 $N$ 包括全部 moment 齐次解、边界常数及 source inverse-Euler 齐次核。

完整闭合稿证明 $N$ 在 $1/16$ 普通，故 $T|_N=I$。由 (2.3)、(3.2)，商 $V_s$ 上的 $T$ 是半单的 involution。完整系统在该点的 ordinary 部分和半整数部分没有共振，因而完整 $T$ 也满足 $T^2=I$；它的 $-1$ 空间就是 $W=\operatorname{im}E$。

更直接地，局部强迫方程对每个给定半整数 source 解存在唯一的半整数 moment/Euler 提升：齐次 ordinary 解不能改变该提升。由此

\[
\boxed{\pi|_W:W\overset{\sim}{\longrightarrow}\operatorname{im}E_s}\tag{4.1}
\]

为同构。单射性也可直接看出：若 $w\in W\cap N$，则同时有 $Tw=-w$、$Tw=w$，所以 $w=0$。满射性由半整数局部提升成立。

因为 $\pi$ 与 $B,T,E$ 交换，这个同构还严格交织压缩算子 $EBE$。因此第 3 节的全部压缩块作用式原样提升到完整 $W$；没有把非对角 moment/source 耦合丢掉。

这里的 $W$ 是完整 ambient 反射像，通常不对整个 monodromy 群保持不变；只需 $EBE$ 保持 $W$。

## 5. 线性于 M 的群代数重构

先考虑原奇方向所用的非中心源。置

\[
s=\lfloor(M-1)/2\rfloor,\qquad
\mu_r=6(1-\cos(2\pi r/M)),\qquad
G_M(X)=\prod_{r=1}^{s}(X-\mu_r).
\]

这些特征值互异。它们都是代数整数，且 Galois 群置换全部 $r,-r$ 对，故 $G_M\in\mathbb Z[X]$。此外

\[
\mu_r=3(2-\zeta_M^r-\zeta_M^{-r})\ne1:
\]

否则代数整数 $2-\zeta_M^r-\zeta_M^{-r}$ 等于非整数有理数 $1/3$。因此 $G_M(1)\ne0$。

若完整 ambient 系统还保留非零中心源块，应把 $G_M$ 换成 $(X-12)G_M$。原 canonical 奇方向的中心权为零，故可在其相容子系统中不加该块；不能一面保留任意中心 ambient seed，一面漏掉这个因子。

以下记所用多项式为 $G$、$g=\deg G$，并置

\[
P(X)=G(X)^2,\qquad
Q(X)=\frac{P(X)-P(1)}{X-1}\in\mathbb Z[X].
\]

第 3–4 节严格给出 $P(A)=0$ 于 $W$，故

\[
(A-I)Q(A)=-P(1)I\quad\hbox{于 }W.
\]

对 $v\in W$，$E(B-I)v=(A-I)v$。于是得到本节主恒等式

\[
\boxed{v=-\frac{Q(EBE)E(B-I)v}{G(1)^2}.}\tag{5.1}
\]

它是实际基点 monodromy 群代数中的有限等式，不是假定的有理 monodromy 坐标。

### 5.1 整数支持和真实固定分母

$\deg Q=2g-1$。利用 $E^2=E$，有

\[
(EBE)^kE=E(BE)^k.
\]

右侧只有 $k+1$ 个 $E=(I-T)/2$。所以乘以

\[
D_M=2^{2g}G(1)^2
\]

即可把 (5.1) 写成整数群代数组合；每个支持词的长度至多 $4g$。由于 $g=O(M)$，词长上界也是 $O(M)$。这改进的是重构的有限支持长度；它没有把组合本身变成一个群词。

新增分母 $G(1)$ 的素因子一般不只来自 $2M$。例如

\[
M=4:\ G(X)=X-6,\ G(1)=-5;\qquad
M=5:\ G(X)=X^2-15X+45,\ G(1)=31.
\]

因而使用此较短重构时必须支付这些固定有限处。旧重构的 $2M$ 素数支撑结论不能照搬到本公式。

### 5.2 完整 ambient 反射像的原点单值障碍

**定理。** 令 $\mathcal R$ 为完整系统的固定单值 meromorphic 标量输出，$D$ 为任意固定系数单值 meromorphic 微分算子。对 $v\in W$，若标量解 $D\mathcal Rv$ 在原点单值，则

\[
\boxed{D\mathcal Rv=0.}\tag{5.2}
\]

特别，任何 $D\in K(z)[\partial_z]$ 或 $\mathbb C(z)[\partial_z]$ 都不能把非零的完整反射输出修成非零原点 Taylor/meromorphic 芽。

**证明。** 固定单值输出与微分算子同实际解析继续交换。原点单值给

\[
D\mathcal R(B-I)v=(B-I)D\mathcal Rv=0.
\]

零标量芽沿任何实际路径继续仍为零。对它施加 (5.1) 中的有限群代数算子 $Q(EBE)E$，便得 $-G(1)^2D\mathcal Rv=0$。因 $G(1)\ne0$，结论成立。证明不需要 $\mathcal R$ 对状态可观测，也不需要将任何连接常数降到 $K$。

此定理的输入是先取 $Ev$，再要求微分输出原点单值。它不排除对原 Taylor 芽 $a_q$ 构造 $D$ 满足 $DEa_q=0$、$D\varphi_B\ne0$；后者仍是另一个必须实际检验的接口。

## 6. M=3 的实际 canonical 成对 derivative seed

此处固定仓库 $M=3,d=2$ 的 188 维 coordinate gauge，并取 $t=1-16z$。raw 每块最高 value/derivative jets 的全局坐标分别为

\[
(82,102)\quad(\xi=1/3),\qquad(123,143)\quad(\xi=2/3).
\]

完整残基的半整数特征值为 $-33/2$，相应标准 Frobenius seeds 正是 $e_{82},e_{102},e_{123},e_{143}$。其后所有源、moment、Euler 系数由非共振递推唯一决定。

写 $\beta=2d-3/2$，并把 raw 半整数解规范成

\[
f_{\xi,d}(t)=t^\beta(1+O(t)).
\]

仓库实际 Stirling/Frobenius 配对给

\[
ES_{\xi,d}=\kappa_{\xi,d}f_{\xi,d},\qquad
\kappa_{\xi,d}=\frac4{\sqrt{2\pi}}\Gamma(\tfrac32-2d)
 \left(\frac{\sin\pi\xi}{\pi\xi}\right)^5.\tag{6.1}
\]

因此

\[
\frac{\kappa_{2/3,d}}{\kappa_{1/3,d}}=\frac1{32},\qquad
\frac{\kappa'_{\xi,d}}{\kappa_{\xi,d}}=5\pi\cot(\pi\xi)-\frac5\xi.\tag{6.2}
\]

最高 raw jet 是 $\theta^{n-1}S$，其中 $n=2d+16$。由于
$\theta=-(1-t)d/dt$，其半整数首系数为

\[
\begin{aligned}
\gamma_\xi
 &=\kappa_{\xi,d}(-\beta)_{n-1}\\
 &=\frac{4\Gamma(33/2)}{\sqrt{2\pi}}
    \left(\frac{\sin\pi\xi}{\pi\xi}\right)^5>0.
\end{aligned}\tag{6.2a}
\]

这里使用 $\Gamma(-\beta)(-\beta)_{n-1}=\Gamma(n-1-\beta)
=\Gamma(33/2)$，所以 $\gamma_\xi$ 完全不依赖 $d$。
(6.1) 的 Gamma 恒等式来自 $\Gamma(1-\xi)\Gamma(1+\xi)
=\pi\xi/\sin(\pi\xi)$。其连接首系数不是形式猜测：仓库 §3.3
通过对实际系数渐近取 $2d-1$ 阶导数，在正实侧匹配唯一
$t^{-1/2}$ 项得到；这也避免在共振参数处直接使用未经验证的逆向
transfer 断言。

原奇源权满足 $c_q(2)=-c_q(1)$。剥去两块共同的非零标量
$c_q(1)\gamma_{1/3}$ 后，canonical 完整 $Ev_a$ 的初始 seed 为

\[
\begin{aligned}
v_{\rm can}
={}& e_{82}-15e_{102}-\frac1{32}e_{123}+
\frac{15}{64}e_{143}\\
 &+\frac{5\pi}{\sqrt3}\left(e_{102}+\frac1{32}e_{143}\right).
\end{aligned}\tag{6.3}
\]

理由是 $\beta$ 不依赖参数；规范 $f$ 的参数导数没有最高 jet 的首项。因此 value seed 的参数导数首系数只来自 (6.2)。moment/Euler 在该点普通，不能产生额外同指数自由 seed。

更有用的是无需将 (6.3) 当作算术初值来运输。由

\[
\mu(1/3)=\mu(2/3)=9,\qquad
\mu'(1/3)=6\pi\sqrt3=-\mu'(2/3),
\]

压缩算子直接给

\[
\boxed{(A-9I)v_{\rm can}
 =6\pi\sqrt3\left(e_{102}+\frac1{32}e_{143}\right).}\tag{6.4}
\]

这是原 canonical 方向的真实群代数提取；右侧两通道的正号来自参数反射导数的负号与奇权的负号相乘。若省掉其中任何一个通道，就不再是这条原 canonical 提取等式。

用 $Y_v$ 表示以 $v$ 为最高 jet seed 的唯一完整半整数 Frobenius 解，
并恢复原方向的标量，(6.4) 严格成为

\[
\boxed{(EBE-9E)Ev_a(q)=
c_q(1)\,6\pi\sqrt3\,\gamma_{1/3}\,
Y_{\,e_{102}+e_{143}/32}.}\tag{6.5}
\]

原 $M=3$ 时 $c_q(1)=q_1$。前因子显式非零；检测右侧解的
saddle 配对时无需把 Gamma 值数值化，也无需把它纳入代数初值。

可执行的下一项严格任务是对 $e_{102}+e_{143}/32$ 的完整提升评价 B saddle 变分。若该实际标量变分被区间认证非零，那么任何与继续交换、杀掉实际 $Ev_a$ 的微分算子也杀掉这一 seed；由 rank-one saddle 变分，随即杀掉 $\varphi_B$。这将排除 $M=3$ canonical 方向的这类 period-preserving filter，而不只排除四个 ambient seeds 的统一消去子。

这一后续结论仍需要成对 seed 的实际非零配对；当前单通道 $e_{102}$ 的结果，无论数值精度多高，都不能取代它。

## 7. 与“整数路径”和 conjecture 的逻辑距离

重构式 (5.1) 给出的是有限整数词的线性组合。可以从某个非零群代数测量中提取至少一个测量非零的支持词，但这不保证该词返回原点 Taylor 叶，也不保证同时删去所有 saddle。

原 Source 的实际收益仍必须由同一个原方向、同一个合法 continued germ 及所有 embeddings 下的解析映射支付。本文缩短并强化了返回的结构控制，明确了一个真正 canonical 的有限运输输入；它没有把继续出现坏点当作原周期零关系的矛盾。

---

# 第 5 篇：原探针和固定继续词接口

**时序与范围说明。** 本篇建立规范与探针接口；其中尚待完成的非零输入和定量截止，分别由完整成对证书及后文的 10π 型定理完成。

独立原稿：route6-work/source-fixed-word-probe-interface.md。

# 固定短词探针、canonical 成对种子与有限导子归约

2026-10-18。本文独立核对 `source-compressed-origin-reconstruction.md` 的全部压缩谱、最高 jet 规范与成对种子，并把待认证的实际 B 运输接到已建立的有限 Fourier／有限导子定理。所有继续使用仓库同一基点和匹配路径；原始系统与原有理方向不作替换。

**本轮后续已经兑现的输入。** `transport-canonical-paired-complete.json` 已严格认证 (2.4) 的成对配对非零。`source-cot-primitive-and-cutoff.md` 构造规范原语；`source-beta-type-cutoff.md` 已证明其 $10\pi$ 型和五次 Fourier 截止，并通过同时使用 $K_E,K_P$ 检测全部可能的原零关系方向。因此本文原先以“若认证非零”书写的有限导子接口现已有实际认证输入；下面保留其推导的条件形式以明确依赖次序。

**结论的精确层级。** 下文构造一个固定六项群代数探针，其实际 B 配对是 entire、奇、1 周期的有限 Fourier 多项式，并在整数参数处至少五阶消失。若实际成对种子 $e_{102}+e_{143}/32$ 的 B 配对被认证非零，就得到一个实际非恒零 universal 探针，从而把所有完全检测盲方向降到有限个导子。这个结论不需要证明原周期关系在 Galois 作用下保持。它仍不提供共同好叶、一个消去全部坏点的整数词或 CDT 负预算；非零检测不是原周期关系的反证。

## 1. 短重构及最高 jet 规范的独立复核

令 $B=B_0$、$T=T_{16}$、$E=(I-T)/2$。完整 raw value 方程的两个特征多项式是

\[
\begin{aligned}
P_B(X)&=(X-1)^{12+2d}\bigl(X^4-2\cos(2\pi\xi)X^2+1\bigr),\\
P_{BT}(X)&=(X-1)^{2d+1}(X+1)(X^2+1)
\bigl(X^2-2\cos(2\pi\xi)X+1\bigr)^6.
\end{aligned}
\]

在 $1/16$ 处的唯一非零残基特征值为 $-33/2$，秩为一且非共振，因此 value 反射像是一维。迹差严格给出

\[
EBE=\mu(\xi)E,
\qquad \mu(\xi)=6(1-\cos(2\pi\xi)).
\]

对参数解析族微分，在 value／一阶 jet 的解析基中，压缩矩阵为

\[
\begin{pmatrix}\mu&0\\\mu'&\mu\end{pmatrix},
\qquad \mu'=12\pi\sin(2\pi\xi).
\]

完整 moment／Euler 核在 $1/16$ 普通。因此 raw 源投影在完整 $\operatorname{im}E$ 上单射且满射到 raw 反射像：每个半整数源具有唯一半整数完整提升。压缩公式由此保持，包括实际非对角耦合。

对 $\mu_r=6(1-\cos(2\pi r/M))$ 取全部非中心参数对的乘积多项式 $G(X)=\prod_r(X-\mu_r)$；若保留任意中心 ambient 块，另乘 $X-12$。有 $G\in\mathbb Z[X]$、$G(1)\ne0$、$G(EBE)^2=0$ 于完整反射像。故令 $Q(X)=(G(X)^2-G(1)^2)/(X-1)$，则

\[
v=-\frac{Q(EBE)E(B-I)v}{G(1)^2},\qquad v\in\operatorname{im}E.
\]

幂的正确约简为 $(EBE)^kE=E(BE)^k$；若 $g=\deg G$，乘 $2^{2g}G(1)^2$ 后得到整数群代数组合，最长词长 $4g$。$G(1)$ 的素因子不能删去。原点单值的固定单值微分输出必为零的结论也成立，其证明仅需输出与实际继续交换；不需要 monodromy 矩阵属于原数域。

raw 解在 $t=1-16z$ 处规范为 $f_{\xi,d}=t^{\beta}(1+O(t))$，其中 $\beta=2d-3/2$。仓库已给出

\[
ES_{\xi,d}=\kappa_{\xi,d}f_{\xi,d},\qquad
\kappa_{\xi,d}=\frac4{\sqrt{2\pi}}\Gamma(-\beta)
\left(\frac{\sin\pi\xi}{\pi\xi}\right)^5.
\]

最高 raw jet 为 $\theta^{n-1}$，$n=2d+16$。因为 $\theta=-(1-t)\partial_t$，其首系数为

\[
\boxed{\gamma_\xi=\kappa_{\xi,d}(-\beta)_{n-1}
=\frac{4\Gamma(33/2)}{\sqrt{2\pi}}
\left(\frac{\sin\pi\xi}{\pi\xi}\right)^5.}
\]

这里 $n-1-\beta=33/2$，所以 $\gamma$ 不依赖 $d$。在实区间 $(0,1)$ 上 $\gamma>0$，并且

\[
\frac{\gamma_{2/3}}{\gamma_{1/3}}=\frac1{32},\qquad
\frac{\gamma'_\xi}{\gamma_\xi}=5\pi\cot(\pi\xi)-\frac5\xi.
\]

由此独立复核压缩重构稿的 canonical 四个坐标及其符号均正确。其原点修复结论是原点单值的原表述；本文不把它无证明地推广到所有有限原点覆盖。

## 2. 一个固定六项的实际探针

固定 $d=2$，定义

\[
\boxed{P=EBE-9E.}
\]

$E^2=E$ 给出 $PE=EP=P$。直接展开得到

\[
\boxed{4P=B-BT-TB+TBT-18I+18T.}\tag{2.1}
\]

因此它由六个真实整数继续词支持，最长长度为 $3$，且系数是整数。这个算子是词的线性组合；(2.1) 本身不是一个单独的 continuation word。

采用仓库 universal 完整族 $V_2^\xi$；在两个实际源位置 $\xi,1-\xi$ 的 value／自身参数导数通道中，权为 $+1/2,-1/2$。令

\[
\boxed{K_P(\xi)=\widehat\ell_{B,2}(P E V_2^\xi)
=\widehat\ell_{B,2}(P V_2^\xi).}\tag{2.2}
\]

完整 canonical 源在 $M=3$ 的权是 $q_1,-q_1$。由半整数完整提升的唯一性，

\[
Ev_a(q)=2q_1 EV_2^{1/3}.
\]

记 $\eta=e_{102}+e_{143}/32$，$Y_\eta$ 为以这个最高 jet seed 确定的完整半整数 Frobenius 解。由 $\mu(1/3)=\mu(2/3)=9$、$\mu'(1/3)=6\pi\sqrt3=-\mu'(2/3)$，有

\[
P Ev_a(q)=6\pi\sqrt3\,q_1\gamma_{1/3}Y_\eta.
\]

所以确切的待认证接口是

\[
\boxed{P EV_2^{1/3}=3\pi\sqrt3\,\gamma_{1/3}Y_\eta,}
\tag{2.3}
\]

\[
\boxed{K_P(1/3)=3\pi\sqrt3\,\gamma_{1/3}
\widehat\ell_{B,2}(Y_\eta).}\tag{2.4}
\]

前因子显式非零，故认证右侧的成对 B 配对非零足以认证 $K_P$ 非恒零；不需要对 Gamma 常数作浮点运输。单独 $e_{102}$ 的非零测量不能代替 (2.4)。

### 2.1 scalar 与 core 配对的固定因子

在 $d=2$ 的共同规范中，universal scalar 输出为 $\mathcal R_1=-\theta^4U_2$，原分母 $M$ 的输出是 $\mathcal R_M=M^4\mathcal R_1$。canonical source-free saddle 像满足

\[
\mathcal R_M\widehat h_{B,2}=-\frac{M^4}{2}t_B^2+O(t_B^3).
\]

若 $\lambda_M(Y)$ 是 $\mathcal R_MY$ 的 $t_B^2\log t_B$ 系数，则

\[
\boxed{\widehat\ell_{B,2}(Y)=-\frac{4\pi i}{M^4}\lambda_M(Y).}
\tag{2.5}
\]

令 $G_2(\xi,z)=\mathcal R_1V_2^\xi$、$H_2=EG_2$，则同一探针也可写成

\[
K_P(\xi)=-4\pi i\,[t_B^2\log t_B]\,P H_2(\xi,z).
\]

因此使用原 $M=3$ scalar 输出时要保留 $3^4=81$，而 canonical 原方向与 universal 两位置族之间另有因子 $2q_1$。若证书在普通点测量实际 saddle 变分，所得量是 $\mathcal R_M\widehat h_{B,2}$ 在该点的值乘以 core 行。这个 scalar 变分被认证非零时，秩一乘积本身已经同时证明共同像值与 core 行非零，无须另行认证共同像值。反过来，若只知道 core 行非零而要在预选普通点断言 scalar 变分非零，才须另外知道那个共同像值非零。

## 3. 所有固定词保持的全局参数结构

**定理 3.1。** 对 (2.2) 中固定且匹配的路径，$K_P$ 是 entire、1 周期且奇的有限 Fourier 多项式。存在有限 $N_P$ 使

\[
K_P(\xi)=\sum_{\nu=1}^{N_P}\kappa_\nu\sin(2\pi\nu\xi),
\qquad K_P(\xi)=O(\xi^5).
\tag{3.1}
\]

$N_P$ 不依赖采样分母 $M$、原有理方向 $q$ 或原先允许的 $d$；它可以依赖这组固定路径与固定有限词。目前不提供 $N_P$ 的数值上界。

**证明。** 仓库的实际 Cauchy 族给出

\[
H_2(\xi+1)-H_2(\xi)=\partial_\xi[\xi^5 ES_{\xi,2}],
\qquad H_2(1-\xi)=-H_2(\xi).
\tag{3.2}
\]

$H_2$ 在整数参数处可能的全部 principal part 来自有限个 $z$ 系数，故在取 $E$ 后消失；它是 entire 参数族。固定有限 $z$ 路径的实际继续保持这种 entire 依赖。这里是对实际函数族施加相同路径；不把随参数变化的 monodromy 坐标矩阵当作常矩阵微分。

(3.2) 右侧属于 raw value／一阶 jet 模块。这个模块在所有 saddle 普通；其任意固定 $0,1/16$ 词继续仍属于同一模块，故 saddle 对数系数为零。先施加 $P$ 再取 B 对数系数便得 $K_P(\xi+1)=K_P(\xi)$。反射恒等式同样保持，故 $K_P(1-\xi)=-K_P(\xi)$，结合周期性得到奇性。

仓库有限型证明对实际有限 source／Euler／moment／scalar 块三角系统作参数多项式 gauge，沿任意固定有限路径得到 $O(1+|\xi|)$ 的系统矩阵上界。小圆盘的实际 Cauchy 图册给出参数初值的有限指数型；固定路径 Grönwall 因而仍给出某个有限 $C_P$ 的

\[
|K_P(\xi)|\le C(1+|\operatorname{Im}\xi|)^A
e^{C_P|\operatorname{Im}\xi|},\qquad 0\le\operatorname{Re}\xi\le1.
\]

添加 (2.1) 的固定有限词仅改变有限常数。提取对数行可通过实际 saddle 变分除以一个固定非零 source-free 像值完成，所以无需假定 adjoint 连接行的参数高度上界。entire 周期函数的 Fourier 积分可竖直移动，故 $2\pi|\nu|>C_P$ 的 Fourier 系数全部为零。奇性给出 (3.1) 的正弦形式。

最后，仓库实际 scalar 参数展开满足 $[\xi]H_2=[\xi^3]H_2=0$，是函数恒等式而非仅 saddle 行数值。固定路径继续与解析参数系数提取交换，故同样有 $K'_P(0)=K'''_P(0)=0$。结合奇性便得 $O(\xi^5)$。原 $d$ 与 $d=2$ 的实际 core crosswalk 沿同样固定词继续，保持 canonical source-free B 像；所以使用 $d=2$ 只作解析连接规范，并没有删去原 $d$ 的算术费用。证毕。

**五阶零的代数形式。** 若 $K_P\ne0$，则 $N_P\ge3$，而且

\[
\boxed{K_P(\xi)=\sin(2\pi\xi)(1-\cos(2\pi\xi))^2
R_P(\cos(2\pi\xi)),\qquad \deg R_P\le N_P-3.}
\tag{3.3}
\]

这是正弦的 Chebyshev 展开及在 $\xi=0$ 的两矩条件的直接结果。不能由 raw 局部首系数的 $5\pi$ 型直接断言 $C_P\le5\pi$ 或 $N_P\le2$：固定跨奇点继续会改变已有的型上界。

## 4. 对所有原方向的实际隔离公式

采用 `SOURCE_SPECTRAL_FINITE_CONDUCTOR_ZH.md` 的实际 source Hermite 投影 $\Pi_r$；它保留 $r,M-r$ 的 value／jet 对而杀掉其余源。两份相同源的完整提升之差属于 $N$ 并被 $E$ 杀掉。故对全部原 $M,q,d$，

\[
\boxed{\widehat\ell_{B,d}(P E\Pi_r v_a(q))
=2c_q(r)K_P(r/M).}\tag{4.1}
\]

若使用避免投影系数分母的 $J_r(\Omega)=a_r^2\Pi_r$，右侧另乘非零代数整数 $a_r^2$。$P$ 不必与 $\Pi_r$ 交换：先隔离、再取 $E$、再施加固定 $P$ 的次序就是 (4.1) 的定义。

若 (2.4) 已获严格非零认证，(4.1) 因而是一个实际非恒零探针的无跨源相消公式。原谱归约稿第 5 节此前需要的“存在一个实际非恒零固定探针”输入将得到兑现；它不要求探针必须为原先列举的纯 $B_0^{2k}$，只要求本节及第 3 节已证明的结构。

## 5. 有限导子归约及其准确量词

假设 (2.4) 非零，并假设某原 $q\ne0$ 对 (4.1) 的全部 $r$ 都盲，即 $c_q(r)K_P(r/M)=0$。若某约分导子 $D\ge3$ 承载非零 $c_q(r)$，原有理 $q$ 的有限 Fourier 权满足

\[
c_q(ur)=\frac{\sin(2\pi u/M)}{\sin(2\pi/M)}\,
\sigma_u(c_q(r)),\qquad u\in(\mathbb Z/M\mathbb Z)^\times.
\]

前因子非零。因此该导子上所有 primitive 半角都是真实 $K_P$ 的零点。此处使用的是已知代数 Fourier 权的 Galois 作用，没有对未知周期零关系作任何 Galois 传递。由 (3.3)，

\[
\boxed{\varphi(D)\le2(N_P-3).}\tag{5.1}
\]

因此盲方向的可能频率阶落在一个有限导子集。粗界 $D\le8(N_P-3)^2$ 也成立。由于 $K_P(1/3)\ne0$，导子 $3$ 不在其实际盲支撑内；但在不知道 $N_P$ 与其余有理零点时，不宣称任何具体的统一数值截止。

令 $L_*$ 为这些有限可能导子的最小公倍数，$L=\gcd(M,L_*)$。现有有限 Fourier 反演及单位支撑引理严格给出：非零盲方向的奇延拓有周期 $L$，$L\ge3$、$\operatorname{rad}(L)=\operatorname{rad}(M)$，它下降为唯一非零 $q_L\in\mathbb Q^{I_L}$，且

\[
\boxed{\mathcal V_M(q)=\frac LM\mathcal V_L(q_L),
\qquad \mathcal V_M(q)=\sum_{a\in I_M}q_a\Lambda(\pi a/M).}
\tag{5.2}
\]

因此全部完全盲的可能周期零关系下降到有限问题；这没有先验排除下降后仍有未知零关系。若未来另外得到 $N_P\le4$，现有谱稿 §5.4 利用 (3.3) 的次数至多一及 $D=3,4,6$ 的已知正周期，可排除全部零周期盲方向。但这个数值截止是另一个尚须证明的解析输入。

## 6. 保持的结构限制

因为 $PE=P$，这个探针仍消去完整 ordinary 核 $N$，包括全部原齐次周期方向。它没有恢复在齐次周期上非零的原周期行。非零有限群代数测量可抽取一个非零测量的真实整数支持词；这不保证该词返回原点 Taylor 叶或同时删去其他 saddle。

特别，在原 B 周期为零的假设下，认证继续后的 B 配对非零只说明该继续词产生了新的 B 坏点，完全可与原假设相容。原猜想的后续反证仍需同一原方向、同一实际函数、所有嵌入下的共同解析收益及全部有限处的完整负预算。

## 原始来源

- [实际 universal Cauchy 族、整参数延拓与周期约束](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md)，§§1–5：实际参数族、$\xi$ 移位、反射、整数 principal part 消去以及 raw 源在 saddle 普通。
- [实际固定路径配对的有限 Fourier 性](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/FINITE_FOURIER_SUPPORT_OF_ACTUAL_PAIRING.md)，§§1–5：完整块三角系统、参数 gauge、初值图册与固定路径增长控制。
- [scalar 首对数与 canonical core 的规范交叉表](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/SCALAR_LEADING_LOG_AND_CANONICAL_CORE_CROSSWALK.md)，§§1–3：$M^{2d}$、$-4\pi i$、原 $d$ 与解析 $d=2$ 的实际规范。
- [Source 的实际全局连接](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md)，§§3、7：实际 scalar 的一次、三次参数系数恒零。
- 本轮完整独立推导：`source-compressed-origin-reconstruction.md`，§§2–6；`SOURCE_SPECTRAL_FINITE_CONDUCTOR_ZH.md`，§§3–5。本文保留这两稿的全系统作用次序、实际原源权与下降量词。

---

# 第 6 篇：cot 原语及完整 value 源提升

**时序与范围说明。** 本篇第 6.1 节的严格 8π 型仍是更强的条件目标。第 6.2 节所需的低于 12π 型已由下一篇的 10π+ε 定理兑现；末节所列这一解析任务已有明确完成结果。

独立原稿：route6-work/source-cot-primitive-and-cutoff.md。

# 实际 cot 原语、value-only Source 及 Fourier 截止的单一接口

2026-10-18。使用仓库原 ray、原 source 两通道和原 canonical core 规范。本文把一个新的参数原语完整接入实际 Pearson circuit；它不是对 raw 源形式积分后猜测 moment 提升。

**后续完成情况。** 成对 seed 的实际 B 配对已在 `transport-canonical-paired-complete.json` 认证非零；新稿 `source-beta-type-cutoff.md` 已证明同一 $K_J$ 的参数型至多 $10\pi$，故 $3\le m\le5$，并兑现本文 §6.2 的全关系方向双探针检测。本文 §6.1 的更强 $8\pi$ 型和三次精确公式仍未证明，不能用后续的 $10\pi$ 上界替代。

**已证明的新结构。** 原 universal scalar $G_2$ 有一个规范 cot 原语 $J_2$。其完整半部只需两个 value 源，因此压缩原点算子严格满足 $EB_0E(EJ_2)=\mu(\xi)EJ_2$，$\mu=6(1-\cos2\pi\xi)$。相应 B 探针 $K_J$ 是 entire、偶、1 周期的有限 Fourier 多项式，且 $K_J=O(\xi^6)$。旧探针 $K_E$ 和本轮短词探针 $K_P$ 满足

\[
\boxed{K_E=K_J',\qquad K_P=((\mu-9)K_J)'.}
\]

实际成对种子非零不仅认证 $K_P\ne0$，也认证旧 $K_E\ne0$。若另外证明 $K_J$ 的指数型严格小于 $8\pi$，则这一个非零探针的全部原有理角采样都非零；目前本稿没有证明这个数值型上界。

## 1. 规范参数原语及全部端点

固定 $d\ge2$，仍用仓库实际 scalar

\[
G_d(\xi,z)=\frac\pi{2i}\int_{-i\infty}^{i\infty}
x^{2d+1}\csc^2\!\pi(x-\xi)\bigl(S_{x,d}(z)-1\bigr)\,dx.
\]

初始取 $0<\operatorname{Re}\xi<1$ 和足够小的 $|z|$。定义

\[
\boxed{J_d(\xi,z)=\frac1{2i}\int_{-i\infty}^{i\infty}
x^{2d+1}\bigl(\cot\pi(x-\xi)-\cot\pi x\bigr)
\bigl(S_{x,d}(z)-1\bigr)\,dx.}\tag{1.1}
\]

两个 cot 在每个虚轴无穷端有相同极限，故其差指数衰减。原点的固定 cot 极点被 $x^{2d+1}$ 消除；积分中完整乘积在 $x=0$ 可去。原源小圆盘的参数指数型可以选得小于 $2\pi$，所以 (1.1) 与固定次数的所需局部微分均收敛。对参数微分得

\[
\partial_\xi J_d=G_d.
\tag{1.2}
\]

当 $\xi\to0$，移动极点向原点靠拢不会留下非零常数：局部可直接使用
$\cot\pi(x-\xi)-\cot\pi x=O(\xi/(x(x-\xi)))$，再乘 $x^{2d+1}$；端点之外有一致收敛控制。因此 $J_d(0,z)=0$。下面的系数公式也独立固定了这个规范，不依赖跨极点的形式积分。

### 1.1 完全系数化的合法延拓

采用原多项式除法数据 $p_{k,d,e},\beta_{k,d,j}$、$C_{k,d}=(4k+1)!/((k!)^{12}(k+1)^{2d})$ 和 $\varepsilon=(-1)^{d+1}$。置

\[
\begin{aligned}
\mathcal B_{2e+2}(\xi)
&=\frac{B_{2e+2}(\xi)-B_{2e+2}(0)}{2e+2},\\
\mathcal D_j(\xi)
&=\frac{\psi(j+\xi)+\psi(j+1-\xi)-\psi(j)-\psi(j+1)}2.
\end{aligned}
\]

其中 $\psi$ 为 digamma 函数。则对 $k\ge1$，

\[
\boxed{[z^k]J_d=\varepsilon C_{k,d}
\left\{\sum_e p_{k,d,e}(-1)^{e+1}\mathcal B_{2e+2}(\xi)
+\sum_{j=k+1}^{2k}\beta_{k,d,j}\mathcal D_j(\xi)\right\}.}
\tag{1.3}
\]

它在 $\xi=0$ 为零，且其导数正是原 Bernoulli／trigamma 系数公式。全部参数极点在整数处且至多一阶；每个固定整数只能来自有限多个 $k$，所以完整 principal part 是有限 $z$ 多项式。它被 $E=(I-T_{16})/2$ 消去。

令 $\mathcal J_d=EJ_d$、$H_d=EG_d$。实际参数延拓保持上述有限多项式 principal part，故

\[
\mathcal J_d\quad\hbox{对 }\xi\hbox{ entire},\qquad
\partial_\xi\mathcal J_d=H_d,\qquad \mathcal J_d(0)=0.
\tag{1.4}
\]

这里没有把 $E$ 或后续 B 继续移进 (1.1) 的非紧积分。该交换此前已知在低频方向产生真实发散；本文只对合法初始系数族作继续。

### 1.2 精确移位与反射

由 (1.3)，$J_d(1)=0$ 且 $J_d(1-\xi)=J_d(\xi)$。对原 $G_d$ 移位恒等式积分，再在 $\xi=0$ 固定常数，得到

\[
\boxed{J_d(\xi+1)-J_d(\xi)=\xi^{2d+1}(S_{\xi,d}-1),
\qquad J_d(1-\xi)=J_d(\xi).}\tag{1.5}
\]

取 $E$ 后，

\[
\boxed{\mathcal J_d(\xi+1)-\mathcal J_d(\xi)
=\xi^{2d+1}ES_{\xi,d},
\qquad \mathcal J_d(1-\xi)=\mathcal J_d(\xi).}\tag{1.6}
\]

这表明 $\mathcal J_d$ 自身一般不是周期函数；只有其 saddle 对数配对因右侧属于 ordinary raw 源而周期。固定参数整性也不应从这个超越参数原语自动推出。

## 2. 完整 Pearson circuit 的一个精确微分恒等式

写原归一化 ray 的实际 moment forcing 为

\[
U_{k+1}=A_d(k)U_k+B_d(k,\xi)
\binom{S_{\xi,d,k}}{T_{\xi,d,k}}.
\]

**定理 2.1。** 对仓库实际完整两列 forcing，有一个有理列 $b_d(k,\xi)$，使

\[
\boxed{B_d(k,\xi)=\bigl(\partial_\xi b_d(k,\xi),\ b_d(k,\xi)\bigr).}\tag{2.1}
\]

而且对每个 $k\ge1$，$b_d(k,\xi)=O(\xi^5)$，并且 $b_d(k,\xi)$ 在 $\xi=0,1$ 都无极点。

**证明。** 实际源行是

\[
\sigma_\phi(\xi)=(\phi(\xi)+\xi\phi'(\xi),\xi\phi(\xi))
=((\xi\phi(\xi))',\xi\phi(\xi)),
\]

其中每个实际 $\phi$ 都被 $\xi^4$ 整除。Geronimus 源更新是
$\operatorname{Jet}(\tau)=\begin{pmatrix}\tau&0\\\tau'&\tau\end{pmatrix}$，$\tau=((J+1)^2-\xi^2)^{-1}$；Christoffel 更新同样是 $\operatorname{Jet}(\tau)$，此时 $\tau=((N+1)^2-\xi^2)^6$。有

\[
(a',a)\operatorname{Jet}(\tau)=((a\tau)',a\tau).
\]

moment 齐次矩阵不依赖 $\xi$。若两个完整 step 的 moment/source 块分别为 $(A_j,b_j',b_j)$、源更新为 $\operatorname{Jet}(\tau_j)$，则其乘积的 forcing 仍是

\[
((A_2b_1+b_2\tau_1)',\ A_2b_1+b_2\tau_1).
\]

高矩 Pearson 补齐的每步只做参数无关系数的加法，保留这个形式。原 ray 的全部规范矩阵和 $g_d(k)$ 也不依赖 $\xi$，所以 (2.1) 适用于完整三步 circuit，未删去任何中间源。

每个初始 $\xi\phi$ 都至少五阶消失；源更新乘子在 $\xi=0$ 正则，故 $b=O(\xi^5)$。对 $k\ge1$，真实 circuit 的参数分母仅来自 $2k+1\pm\xi,2k+2\pm\xi$ 以及更后面的非零整数位移；在 $\xi=1$ 无零分母。参数无关分母也在原合法 $k$ 非零。结论成立。

证明使用实际未拆分的 rational circuit；不依赖可能在 $\xi=0,1$ 引入可去极点的某个 partial-fraction gauge。

## 3. 原语确实只需要 value 源

universal 高三矩的实际递推是

\[
\mathbf G_{k+1}(\xi)=A_d(k)\mathbf G_k(\xi)
+\frac12 B_d(k,\xi)V_k(\xi)
-\frac12 B_d(k,1-\xi)V_k(1-\xi),
\]

其中 $V_k(\eta)=(S_{\eta,k},\partial_\eta S_{\eta,k})^t$；两个 $1/2$ 权不参与参数导数。由 (2.1)，两项 forcing 之和恰为

\[
\partial_\xi\left\{\frac12 b_d(k,\xi)S_{\xi,k}
+\frac12 b_d(k,1-\xi)S_{1-\xi,k}\right\}.
\]

定义 $\mathbf J_k(\xi)=\int_0^\xi\mathbf G_k(s)\,ds$，与 (1.3) 同一原语规范。对 $k\ge1$，$b_d(k,0)=0$ 且 $S_{1,k}=0$；后者来自原 raw 系数在 $\xi=1$ 的五阶零。积分的端点常数因此恰为零，得到全 $k$ 恒等式

\[
\boxed{\mathbf J_{k+1}(\xi)=A_d(k)\mathbf J_k(\xi)
+\frac12 b_d(k,\xi)S_{\xi,k}
+\frac12 b_d(k,1-\xi)S_{1-\xi,k}.}\tag{3.1}
\]

这是两个 value-only raw 源的实际完整 moment 递推，权为 $+1/2,+1/2$。无须加入一阶参数 jet。“value-only”指这个新实现只把 $S$ 当作一个独立值源使用；若把同一个 forcing 嵌回原来的两通道系统，它位于原 derivative-only 通道 $S=0,T=S_{\xi,d}$，而不是原 $S$-only 通道。初始 moment 系数由 (1.3) 给出；有限边界坐标须按真实系数保留，它们在 $1/16$ 普通。

必要的有理 $k$ 乘子可由有限 inverse-Euler 链实现。这些链在 $1/16$ 普通，moment 齐次核也普通。因此对每个给定的两个半整数 value 源仍有唯一的完整半整数 moment／Euler 提升。

## 4. 压缩 monodromy 的实际参数微分关系

固定 $d=2$，令 $\mathcal A=EB_0E$。每个 raw value 反射线的特征值为 $\mu(\xi)=6(1-\cos2\pi\xi)$；两个源位置 $\xi,1-\xi$ 具有相同 $\mu$。由 (3.1) 的 value-only 提升，

\[
\boxed{\mathcal A\mathcal J_2(\xi)=\mu(\xi)\mathcal J_2(\xi).}\tag{4.1}
\]

这首先是完整实际 moment 状态的等式，再经原 scalar 输出得到函数等式。不能由只知 raw 商谱而直接忽略提升；本节用到普通核和半整数唯一性。

对同一固定路径的解析参数族微分合法。因此 (1.4) 给出

\[
\mathcal A H_2=\mu H_2+\mu'\mathcal J_2.
\]

令 $P=EB_0E-9E$，则

\[
\boxed{P H_2=\partial_\xi\bigl((\mu-9)\mathcal J_2\bigr).}\tag{4.2}
\]

此处没有把参数依赖 monodromy 矩阵当成常矩阵：固定路径继续是作用于实际函数族的操作，参数微分与这个操作交换；坐标 gauge 的参数导数已由完整源 jet 自动承担。

## 5. 三个实际 B 探针之间的精确关系

定义 $K_J(\xi)$ 为 $\mathcal J_2$ 的 canonical core B 行，等价地是其 unit-$M$ scalar 的 $t_B^2\log t_B$ 首系数乘 $-4\pi i$。定义

\[
K_E(\xi)=\widehat\ell_{B,2}(EV_2^\xi),\qquad
K_P(\xi)=\widehat\ell_{B,2}(PEV_2^\xi).
\]

由 (1.4)、(4.2)，

\[
\boxed{K_J'=K_E,\qquad K_P=((\mu-9)K_J)'.}\tag{5.1}
\]

(1.6) 的移位差在 B 普通，故 $K_J$ 1 周期；反射与周期合起来给出偶性。它 entire 且 $K_J(0)=0$。旧 $K_E$ 已是 entire 奇周期的有限 Fourier 多项式，故积分 (5.1) 得到同样有限的 cosine 展开，没有线性项。仓库实际 $K_E=O(\xi^5)$ 因而进一步给出

\[
\boxed{K_J(\xi)=O(\xi^6).}\tag{5.2}
\]

若 $K_J$ 非零，记其最高频率为 $m$。偶 Fourier 多项式是 $\cos(2\pi\xi)$ 的多项式，(5.2) 等价于

\[
\boxed{K_J(\xi)=(1-\cos(2\pi\xi))^3Q(\cos(2\pi\xi)),
\qquad \deg Q=m-3.}\tag{5.3}
\]

所以 $m\ge3$。由 $\mu-9=-3-6\cos(2\pi\xi)$，最高频率不会在乘法中相消，微分也不会消掉这个非零频率。因此

\[
\boxed{\deg_{\rm Fourier}K_E=m,\qquad
\deg_{\rm Fourier}K_P=m+1.}\tag{5.4}
\]

这是比 $K_P=O(\xi^5)$ 单独给出的 $\deg K_P\ge3$ 更强的约束：这个实际短词探针一旦非零，最高频率至少为 $4$。

### 5.1 成对种子给出的规范值

令 $\eta=e_{102}+e_{143}/32$，并保持

\[
\gamma_{1/3}=\frac{4\Gamma(33/2)}{\sqrt{2\pi}}
\left(\frac{\sin(\pi/3)}{\pi/3}\right)^5>0.
\]

在 $\xi=1/3$，(3.1) 的两个 value-only forcing 与原完整系统中两个 derivative-only 通道的 forcing 完全相同，权为 $1/2,1/2$。唯一半整数提升遂给出

\[
\boxed{K_J(1/3)=\frac{\gamma_{1/3}}2
\widehat\ell_{B,2}(Y_\eta).}\tag{5.5}
\]

也可由 $\mu(1/3)=9$、$\mu'(1/3)=6\pi\sqrt3$ 及已核的
$K_P(1/3)=3\pi\sqrt3\gamma_{1/3}\widehat\ell_{B,2}(Y_\eta)$ 直接核验。

因此实际成对运输一旦认证非零，$K_J$ 非零且因 $K_J(0)=0$ 不恒定，从而旧探针 $K_E=K_J'$ 也必非恒零。这不要求在 $\xi=1/3$ 直接证明 $K_E(1/3)\ne0$；导数在该点仍可能为零。

## 6. 一个精确且可检验的绝对截止终点

**条件定理 6.1。** 假设实际成对配对已认证非零，并证明在完整参数竖直条带中存在 $\tau<8\pi$、固定 $A,C$ 满足

\[
|K_J(\xi)|\le C(1+|\operatorname{Im}\xi|)^A
e^{\tau|\operatorname{Im}\xi|}.
\tag{6.1}
\]

则存在 $c\ne0$ 使

\[
\boxed{K_J(\xi)=c(1-\cos(2\pi\xi))^3,}\tag{6.2}
\]

\[
\boxed{K_E(\xi)=6\pi c\sin(2\pi\xi)(1-\cos(2\pi\xi))^2,}\tag{6.3}
\]

\[
\boxed{K_P(\xi)=-6\pi c\sin(2\pi\xi)(1-\cos(2\pi\xi))^2
(1+8\cos(2\pi\xi)).}\tag{6.4}
\]

而且 $K_E,K_P$ 在每个 $0<\xi<1/2$ 的有理参数处均非零。因此实际 source 谱隔离检测全部非零原方向；甚至不必先假设该方向的周期和为零。

**证明。** Fourier 竖直移线由 (6.1) 给出 $m\le3$；(5.3) 及非零性给 $m\ge3$，所以 $m=3$ 并得到 (6.2)。两次精确微分给出 (6.3)–(6.4)。在内部区间，$\sin(2\pi\xi)$、$1-\cos(2\pi\xi)$ 均非零。若 (6.4) 的最后因子在有理参数处为零，则
$2\cos(2\pi\xi)=-1/4$。左侧是单位根与其逆的和，是代数整数；一个有理代数整数必须是整数，矛盾。因此全部有理参数采样非零。原 Fourier 权不可能全部为零，实际隔离公式就检测所有非零方向。证毕。

这个截止目标严格强于已知“存在某个有限型”的 Grönwall 结论；后者只给一个未经计算的常数。局部 source 首系数的 $5\pi$ 型也没有证明 (6.1)。本稿不以有限采样或高精度拟合确定这些 Fourier 系数。

### 6.2 同时使用两个实际探针，可把足够的截止放宽到 $12\pi$

上一小节的单探针精确形式不是完成原关系方向检测的最弱要求。在每个内部参数 $0<\xi<1/2$，有 $\mu'(\xi)\ne0$，故 (5.1) 给出

\[
\boxed{K_E(\xi)=K_P(\xi)=0
\iff K_J(\xi)=K_J'(\xi)=0.}\tag{6.5}
\]

所以可以对每个原源对同时使用真实的 $E$ 测量与 $PE$ 测量。令非零 $K_J$ 的频率为 $m$，仍写成 (5.3)。内部参数中 $x=\cos(2\pi\xi)$ 是局部坐标，而 $(1-x)^3$ 非零，因而 (6.5) 等价于

\[
Q(x)=Q'(x)=0.
\]

若某原有理 $q$ 的这个双探针在全部源对上都盲，每个承载非零源权的约分导子 $D$ 就使 $Q$ 在全部 $\varphi(D)/2$ 个 primitive 半角余弦处各至少二重为零。原代数 Fourier 权的 Galois 协变给出这些真实零点，不需要对未知周期关系作 Galois 传递。因此

\[
\boxed{\varphi(D)\le\deg Q=m-3.}\tag{6.6}
\]

这比只检测 $K_E$ 或 $K_P$ 的单零计数多出一倍重数。具体得到：

- 若 $m\le4$，$\deg Q\le1$，内部不可能有共同零，所以每个非零原有理方向都被这两个探针检测。
- 若 $m\le5$，$\deg Q\le2$，共同盲点只能来自 $Q$ 的一个双根。由 (6.6)，实际非零 Fourier 支撑的导子只能是 $3,4,6$；它们的 primitive 半角余弦 $-1/2,0,1/2$ 各不相同，所以至多有其中一个导子 $D_0$ 承载非零权。

在第二种情况下，若 $q$ 还满足原周期零关系，旧有限 Fourier 反演与单位支撑下降把它唯一降到 $D_0$，并给出

\[
\mathcal V_M(q)=\frac{D_0}{M}\mathcal V_{D_0}(q_{D_0}).
\]

三个可能 $D_0$ 都只有一个 primitive 半角，$\Lambda(\pi/D_0)>0$；非零 $q_{D_0}$ 的右侧不为零，矛盾。因此 $m\le5$ 已经足够检测全部可能的非零原周期零关系。

**更宽的确切解析终点。** 实际配对非零已认证时，只要用同一实际路径证明某个竖直条带上界的型严格小于 $12\pi$，就有 $m\le5$，从而全部原关系方向得到双探针检测。若型严格小于 $10\pi$，则 $m\le4$，还能检测全部非零原方向。这些是解析型上界的条件结论，当前有限但未知的型没有兑现任何一个数值门槛。

## 7. 已推进的部分与尚须完成的部分

规范原语、源 forcing 的精确导数结构、value-only 完整提升、三探针恒等式及非零认证转移均已由全参数恒等式闭合。它们给出一个较明确的后续解析任务：对同一实际 $K_J$、同一原匹配路径证明型严格小于 $12\pi$，或以其他方式把其 cosine 多项式次数控制到 $5$。更强的 $8\pi$ 门槛还会确定全部 Fourier 系数的比例。

即使第 6 节截止成功，它仍完成源方向检测，未自动制造原点共同好叶、全部 saddle 的整数消去或 CDT 负预算。原 $d$ 和所有有限处分母仍须按原函数支付；参数原语的非有理初始值不能直接作为新的 CDT 算术输入。

## 原始依据

- [实际完整 source closure](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md)，§§2–4、8.1：完整 Pearson circuit、所有中间源、universal 两位置及自身参数导数规范。
- [实际 universal Cauchy 族](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md)，§§2–5：实际 coefficient Formula、移位、反射、整数参数可去结构。本文 (1.3) 是其公式的带固定零常数原语。
- [实际低参数系数与两矩条件](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md)，§§3、7：原 forcing 在参数原点的四阶零、一次及三次参数系数进入普通齐次系统。
- 本轮已独立交叉核的 `source-compressed-origin-reconstruction.md`、`source-fixed-word-probe-interface.md`：实际 $\mu$、完整反射提升、$\gamma$、成对 seed、$2$ 与 $M^4$ 规范。

---

# 第 7 篇：10π 型、五次截止与全部原关系方向

独立原稿：route6-work/source-beta-type-cutoff.md。

# 实际反射源的 $10\pi$ 型、五次 Fourier 截止与全关系方向检测

2026-10-18。本稿给出新的定量解析证明；原参数表、密度续支、完整提升及匹配路径已完成本轮独立交叉审读。对象是原实际 source、规范 cot 原语 $J_2$、原 B saddle 行及已认证的 canonical 成对种子；不更换原 Taylor 方向。参数密度法避开了 WKB turning point 的近似估计。

**主结论。** 对本轮实际匹配路径的 cot 原语 B 探针 $K_J$，对每个 $\epsilon>0$ 都有

\[
|K_J(\xi)|\le C_\epsilon(1+|\operatorname{Im}\xi|)^{A_\epsilon}
e^{(10\pi+\epsilon)|\operatorname{Im}\xi|},
\qquad 0\le\operatorname{Re}\xi\le1.
\tag{0.1}
\]

因此其有限 cosine 多项式次数至多 $5$。实际成对运输已经严格认证 $K_J(1/3)\ne0$。结合 $K_J=(1-\cos2\pi\xi)^3Q(\cos2\pi\xi)$，得到 $\deg Q\le2$。两个固定真实探针 $K_E=K_J'$、$K_P=((\mu-9)K_J)'$ 从而检测全部可能的非零原周期零关系。源谱隔离把某个非零测量提取为长度至多 $2M-1$ 的实际整数继续词。

这完成的是原关系方向的源检测及一个非零测量词的存在性。它没有证明该词返回原点 Taylor 叶、没有同时消去全部 saddle，也没有取得 CDT 负预算；本稿不据此声称 Milnor 猜想已证。

## 1. 完全明确的 Gamma 参数表

固定 $d\ge2$，令 $p=2d+16$、$\beta_0=2d-3/2$、$w=16z$。实际源写成

\[
S_{\xi,d}(w/16)=\sum_{k\ge0}h_\xi(k)w^k,
\qquad
h_\xi(s)=\prod_{j=1}^{p}\frac{\Gamma(s+a_j)}{\Gamma(a_j)}
\frac{\Gamma(b_j)}{\Gamma(s+b_j)}.
\tag{1.1}
\]

两个带重数的列表为

\[
\begin{aligned}
\{a_j\}&=\left\{\tfrac12,\tfrac34,1,\tfrac54,
1^{\times2d},(1-\xi)^{\times6},(1+\xi)^{\times6}\right\},\\
\{b_j\}&=\left\{1^{\times12},2^{\times2d},
\tfrac{1-\xi}{2},\tfrac{2-\xi}{2},
\tfrac{1+\xi}{2},\tfrac{2+\xi}{2}\right\}.
\end{aligned}\tag{1.2}
\]

Gamma 倍角／四倍角公式把 (1.1) 精确化为仓库原式

\[
h_\xi(s)=\frac{\Gamma(4s+2)\Gamma(s+1-\xi)^6\Gamma(s+1+\xi)^6}
{16^s\Gamma(s+1)^{12}(s+1)^{2d}
\Gamma(2s+1-\xi)\Gamma(2s+1+\xi)
(\Gamma(1-\xi)\Gamma(1+\xi))^5}.
\tag{1.3}
\]

特别 $h_\xi(0)=1$，没有额外的 $16^s$ 或 Gamma 规范因子。参数和满足

\[
\sum_j(b_j-a_j)=2d-\tfrac12=\beta_0+1,
\tag{1.4}
\]

完全不依赖 $\xi$。

以下按同号配对：两个 $1+\xi$ 分别配 $(1+\xi)/2,(2+\xi)/2$，两个 $1-\xi$ 配对应负号项；剩余八个 $1\pm\xi$ 配八个常数 $b=1$；四个特殊常数 $a$ 配其余四个 $b=1$；$2d$ 个 $a=1$ 配 $b=2$。

取固定整数 $L=2$，置

\[
\delta_j=b_j+L-a_j,\qquad
\Delta=\sum_j\delta_j=pL+\beta_0+1.
\tag{1.5}
\]

在闭条带 $0\le\operatorname{Re}\xi\le1$ 上，这个配对给出的所有 $\operatorname{Re}\delta_j$ 有统一正下界。具体四个变半参数分别为 $L-1/2\pm\xi/2$、$L\pm\xi/2$；另八个为 $L\pm\xi$；其余为 $L+1-a$ 或 $L+1$。同时 $\Delta$ 是与参数无关的正实常数。

## 2. Beta 对数密度及其实际半部支

先在 $0<\operatorname{Re}\xi<1$ 工作，使所有 $\operatorname{Re}a_j>0$。设

\[
h_{L,\xi}(s)=\prod_j\frac{\Gamma(s+a_j)}{\Gamma(a_j)}
\frac{\Gamma(b_j+L)}{\Gamma(s+b_j+L)}.
\]

每个因子是 Beta 矩。令 $v=-\log r$，把各 Beta 变量换成 $v_j=-\log t_j>0$；乘积变量的对数密度是这些密度的卷积。对 $v>0$，精确得到

\[
g_{L,\xi}(v)=C_{L,\xi}\,I_\xi(v),\qquad
C_{L,\xi}=\prod_j\frac{\Gamma(b_j+L)}{\Gamma(a_j)\Gamma(\delta_j)},
\tag{2.1}
\]

\[
I_\xi(v)=v^{\Delta-1}
\int_{\Sigma_{p-1}}\prod_{j=1}^{p}
t_j^{\delta_j-1}e^{-a_jvt_j}
q(vt_j)^{\delta_j-1}\,dt,
\qquad q(u)=\frac{1-e^{-u}}u,
\tag{2.2}
\]

其中 $\Sigma_{p-1}=\{t_j\ge0,\sum t_j=1\}$，$dt$ 为标准 simplex 测度，$q(0)=1$。这个式子的 Laplace 变换为 $h_{L,\xi}(s)$。

### 2.1 撤销分母参数移位，不遗漏任何常数

令 $(X)_L=X(X+1)\cdots(X+L-1)$。原密度为

\[
\boxed{g_\xi(v)=C_\xi\,\mathcal D_\xi I_\xi(v),
\qquad C_\xi=\prod_j\frac{\Gamma(b_j)}{\Gamma(a_j)\Gamma(\delta_j)},
\quad \mathcal D_\xi=\prod_j(\partial_v+b_j)_L.}\tag{2.3}
\]

理由是先对 $g_L$ 作用
$\prod_j(\partial_v+b_j)_L/(b_j)_L$，其 Laplace 矩乘以
$\prod_j(s+b_j)_L/(b_j)_L$，恰好恢复 (1.1)。由于
$\Gamma(b_j+L)/(b_j)_L=\Gamma(b_j)$，常数已经精确合并成 (2.3)；不能额外再收一次移位的 Gamma 费用。

在 $v=0$，$I_\xi$ 从 $v^{\Delta-1}=v^{pL+\beta_0}$ 起。撤销的微分总阶数为 $pL$，最终从 $v^{\beta_0}$ 起，而 $\beta_0>0$。所有分部积分边界因此合法，没有人为增加 delta 分布。原点 $r=0$ 端的可积性由原分子参数正实部给出；先在合法竖直 $s$ 半平面作矩计算，再作解析延拓。

定义 $\rho_\xi(r)=g_\xi(-\log r)/r$。于是

\[
S_{\xi,d}(w/16)=\int_0^1\frac{\rho_\xi(r)}{1-wr}\,dr,
\tag{2.4}
\]

且 $w>1$ 的跳跃为 $2\pi i\rho_\xi(1/w)/w$。这是实际 source 系数的密度表示，不是另一条辅助 source。

### 2.2 从 $r<1$ 延拓到 $r>1$

对 $v$ 从正实轴绕 $0$ 到负实轴，在 (2.2) 中令所有 $v_j=vt_j$ 同时旋转。只需继续一个整体幂 $v^{\Delta-1}$；其指数 $\Delta-1$ 与 $\xi$ 无关。$q(u)$ 在实轴上没有零且在 $u=0$ 可去，所以沿这个局部旋转再沿整个负实轴，积分中的 $q(vt_j)$ 具有一致解析对数。它的负实边值严格为正：

\[
q(-x)=\frac{e^x-1}{x}>0\quad(x\ge0).
\tag{2.5}
\]

simplex 端点仅由 $t_j^{\delta_j-1}$ 控制，其实部统一正，所以该表达是合法的解析继续。

仓库已经匹配的半部规范是：将 $\rho$ 从 $r<1$ 在 $r=1$ 下侧继续到 $r>1$，则

\[
\boxed{ES_{\xi,d}(w/16)=\frac{i\pi}{w}\rho_\xi^{\rm lower}(1/w),
\qquad 0<w<1.}\tag{2.6}
\]

在 $v=-\log r$ 中这是相应的上侧续支；反侧会改变固定符号，不改变以下模估计。这个规范亦可由 (2.3) 的 $v^{\beta_0}$ 首项直接核对：其首系数为
$\prod\Gamma(b_j)/\Gamma(a_j)\,/\Gamma(\beta_0+1)$，与原
$\kappa_{\xi,d}=4\Gamma(-\beta_0)/\sqrt{2\pi}\,(\sin\pi\xi/(\pi\xi))^5$
的反射首项相符。这里半部支由正 $t_{16}=1-16z$ Frobenius 种子固定；未声称任意额外原点绕行后的所有 raw 支都有同一个型上界。

## 3. $10\pi$ 指数完全来自一个 Gamma 比

写 $\xi=x+iy$、$0\le x\le1$。在负实 $v$ 的任意固定紧区间，(2.2) 的所有底数 $t_j$、$q(vt_j)$ 均为非负实数，后者处处正。因而

\[
|t_j^{\delta_j-1}|=t_j^{\operatorname{Re}\delta_j-1},
\qquad |q(vt_j)^{\delta_j-1}|=q(vt_j)^{\operatorname{Re}\delta_j-1},
\]

且 $|e^{-a_jvt_j}|$ 不含 $y$。整体幂 $v^{\Delta-1}$ 的支相位也不含 $y$。所以这个 simplex 积分在该区间的绝对值有独立于 $y$ 的上界。对 $v$ 作任意固定有限阶微分只产生参数多项式与有界解析因子，仍无新的指数费用。

对 (2.3) 的 Gamma 比用固定竖直条带 Stirling 公式。若写 $a'_j,b'_j,\delta'_j$ 表示这些仿射参数对 $\xi$ 的实斜率，则指数为

\[
\frac\pi2\sum_j\bigl(|a'_j|+|\delta'_j|-|b'_j|\bigr)|y|.
\]

本配对的三个总和恰为

\[
\sum|a'_j|=12,\qquad \sum|b'_j|=2,\qquad
\sum|\delta'_j|=10.
\]

因此

\[
\boxed{|C_\xi|\le C(1+|y|)^A e^{10\pi|y|}.}\tag{3.1}
\]

参数的实部都在固定紧区间中，这个估计对整个 $0\le x\le1$ 一致。取 $|y|\ge1$ 时不存在整数参数共振问题；其余紧集由已建立的整个半部参数全纯性处理。微分算子 $\mathcal D_\xi$ 的有限阶系数仅为参数多项式，所以恢复原移位后仍保持这个型。

**薄复邻域版本。** 固定 $0<z_-<1/16$。在正区间 $[z_-,1/16]$ 的任意充分薄复邻域，(2.2) 的 $v=-\log(1/(16z))$ 和各 $q(vt_j)$ 的虚部／辐角偏离其实边值可任意小。它们的对数在 $t_j=0$ 也一致可控，因为 $q(0)=1$。故对每个 $\epsilon>0$ 可以把该邻域取到使全部额外参数指数之和小于 $\epsilon|y|$。

对每个固定导数阶 $j$，因 $\Delta-1=pL+\beta_0$ 而 $\mathcal D$ 阶数为 $pL$，得到某个固定 $A_j$ 的

\[
\boxed{|\partial_z^j ES_{\xi,d}(z)|
\le C_\epsilon(1+|y|)^{A_j}
e^{(10\pi+\epsilon)|y|}|1-16z|^{\beta_0-j}.}\tag{3.2}
\]

远离 $1/16$ 时最后一个因子可以并入常数。近 $1/16$ 的一小圈也允许在两个半部支图册中使用此式：整体半整数幂的旋转费用与参数无关。参数反射 $1-\xi$、有限参数微分和有限 $z$ 微分同样保持这个 $10\pi+\epsilon$ 型，前两者只改变多项式因子或任意小的型余量。

本节没有把原 Taylor 支的 $5\pi$ 上界转移给返回支。真正的返回支被 (2.6) 和 simplex 同时旋转重新控制；$10\pi$ 是这个实际推导的费用。

## 4. inverse-Euler 链的参数费用可以任意小

原 raw forcing 的所有参数相关分母都来自 $2k+j\pm\xi$（含反射参数），另有 $k$-only 分母。对固定 finite circuit，用部分分式或直接逐因子求逆，可把所需辅助链写成

\[
(\theta-\alpha(\xi))u=f,
\qquad \alpha(\xi)=a+b\xi,\quad a,b\in\mathbb R,
\tag{4.1}
\]

和有限次迭代、参数有理系数及固定 $\theta$ 多项式。可能由 partial fraction 引入的有限参数例外只发生在有界参数集；在竖直无穷端这些系数仅有多项式增长。也可始终保留未拆 circuit，避免把可去参数点当成新奇点。

令 $z_{16}=1/16$。对一个在该点消失的半整数源，唯一没有 ordinary 齐次项的解为

\[
\boxed{u(z)=z^{\alpha(\xi)}
\int_{z_{16}}^z t^{-\alpha(\xi)}f(t)\,\frac{dt}{t}.}\tag{4.2}
\]

先把有理函数写成 $p(\theta)q(\theta)^{-1}$，让各逆因子直接作用于 $ES$，最后施加固定 $p(\theta)$；这些算子交换，且选择同一个唯一半部。因为 $ES$ 从 $(1-16z)^{\beta_0}$ 起、$\beta_0>0$，逐次原语均收敛，不需要把不可积的高阶 raw 导数直接放进 (4.2)。

沿正实轴，$|(z/t)^{\alpha(\xi)}|=(z/t)^{\operatorname{Re}\alpha}$，没有 $|y|$ 指数。沿任意薄的复路径，选择同一零绕原点的 $\log z$，其额外指数至多

\[
|b|\,|y|\,|\arg z-\arg t|.
\]

完整系统只有固定有限条 Euler 链，所以把全部正轴绕行取薄后，这些费用总和可小于任意预先指定的 $\epsilon|y|$。它们在所有 saddle 普通，绕 saddle 的小弧不会产生绕原点的 $2\pi$ 增量。

因此所有实际 value-only source 辅助坐标、其所需固定微分及 scalar-restoration Euler 坐标都满足同样的 $10\pi+\epsilon$ 型，允许改变参数多项式次数。这里控制的是纯半整数提升；不是给任意带 $z^{\alpha(\xi)}$ 齐次项的 ambient 初值免费作估计。

## 5. 完整 cot 原语的 moment 半部不增加固定指数费用

`source-cot-primitive-and-cutoff.md` 已从完整 Pearson circuit 严格证明

\[
B_d(k,\xi)=(b_d'(k,\xi),b_d(k,\xi)),
\]

并构造实际规范 $\mathbf J_d$，其高三矩递推的 forcing 为

\[
\frac12b_d(k,\xi)S_{\xi,d,k}
+\frac12b_d(k,1-\xi)S_{1-\xi,d,k}.
\tag{5.1}
\]

所以本节使用的确是该 $J_d$ 的两个 value 源，不是未知参数积分带出的另一个 moment 系统。其 $E\mathbf J_d$ 在 $1/16$ 是唯一半整数提升，ordinary 齐次分量为零。原 jet 坐标中的等效表示是 $S=0,T=ES$ 的 derivative-only forcing。

把实际有限 Euler 辅助接入后，moment 齐次一阶块

\[
Y'=A_m(z)Y+F(z,\xi)
\tag{5.2}
\]

完全不依赖 $\xi$，$F$ 是第 3–4 节已经控制的固定有限输出。$A_m$ 在 $1/16$ 普通；它的有限奇点是原三个 saddle 与原点。

### 5.1 $1/16$ 的唯一半部初值：有限部的明确含义

有些实现中 $F$ 含固定阶 raw 微分，在 $1/16$ 的形式可能为
$t^{\beta_0-J}\sum_{n\ge0}f_n(\xi)t^n$，$t=1-16z$，其中固定整数 $J$ 与参数无关。令 $\Phi$ 为 (5.2) 的参数无关全纯基本矩阵。唯一半部解为

\[
Y(z,\xi)=\Phi(z)\,\operatorname{FP}\int_{z_{16}}^z
\Phi(t)^{-1}F(t,\xi)\,dt.
\tag{5.3}
\]

这里 $\operatorname{FP}$ 是一个确切局部操作：从被积式的半整数展开中减去有限多个使其不可积的项；把余项作普通积分；再加回每个被减项的唯一半整数原语。其分母是
$\beta_0-J+n+1$，均非零并且与 $\xi$ 无关。不给原语加入任何 ordinary 常数。

减项系数可由固定小圈 Cauchy 提取得到，(3.2) 给它们相同的 $10\pi+\epsilon$ 型；余项积分也受同型控制。故实际半部在靠近 $1/16$ 的一个固定普通点有同型初值。此构造只含半整数幂。若另一提升具有相同源，两者之差是此处 ordinary 的 moment 齐次解；一个 ordinary 解又是纯半整数解只能为零。因此 (5.3) 与实际 $E\mathbf J_d$ 完全相同，没有遗漏自由齐次常数或其未知参数增长。这个构造保留可能不可积的 forcing，未用未经证明的“零初值普通积分”跳过它。

### 5.2 匹配的 B 路径与任意薄绕行

本轮已认证的运输从 $z_0=15/256$ 的正 $t_{16}$ Frobenius 种子出发，经过 $1/20+i/80$、$1/40+i/40$、$2r_B+2ir_B$，到达固定右基点 $z_*=5r_B/4$。其 B 回路是包围 B 的原矩形；它不绕原点或 $1/16$。原程序把三个倒数根分别严格隔离在 $(25,26)$、$(1810,1811)$、$(385275364,385275365)$，B 使用最后一根的倒数，故是最左 saddle。该 stem 在右半平面上方越过另两个正 saddle。

这个匹配同伦类可用正实区间加绕过两个中间 saddle 的任意薄上侧小弧表示，始终保留同一端点 $z_*$。原 B 矩形也可同伦为以 $z_*$ 为基点的任意薄 oval：取固定正实左端点 $r_B-\rho>0$，在 B 的上、下侧以任意小高度往返，仍只绕 B 一次。它不是另选一个新基点的小圆；源和所有 Euler 核沿整条路都具有零绕原点的同一 $\log z$。

对每个给定 $\epsilon>0$ 先固定这样一条充分薄的路径。第 3–4 节的全部 forcing 和初值在该路径上有 $10\pi+\epsilon$ 型。(5.2) 的基本矩阵与传播核不依赖 $\xi$，所以变参数积分只乘以一个与参数无关的有限常数。这些常数可以随绕行半径趋零而变大，但它们不进入参数指数型。

由匹配同伦不变性，所有这些变薄路径评价的是同一个实际 $EJ_2$ 及同一个 B 行，而不是随 $\epsilon$ 更换探针。因此该 B 变分在任意固定普通提取点满足

\[
|(T_B-I)EJ_2(\xi,z_*)|
\le C_\epsilon(1+|y|)^{A_\epsilon}e^{(10\pi+\epsilon)|y|}.
\tag{5.4}
\]

用实际秩一分解，将 (5.4) 除以在同一个固定 $z_*=5r_B/4$ 的参数无关共同 source-free B 像值，就得到主式 (0.1)。这个像值的非零性也由第 6 节已经认证的成对 scalar 变分乘积分解直接保证；不需要另选提取点或假设一个尚未验证的 adjoint 连接行上界。

额外的 $B_0$ 词不适用本节的零绕原点费用估计。这里先控制原 cot 探针 $K_J$，然后用精确恒等式求 $K_P$；并未声称所有全词探针均有 $10\pi$ 截止。

## 6. 实际非零输入与五次 cutoff

本轮 exact interval 文件 `transport-canonical-paired-complete.json` 给出
`CERTIFIED_CANONICAL_PAIRED_SEED_NONZERO`，并独立组合原两通道的矩形包围，未假设误差相消。规范种子是

\[
\eta=e_{102}+e_{143}/32.
\]

实际普通点 scalar 变分的实部约为 $1.23061330581437336076\times10^{-11}$，严格区间不含零。原秩一分解因此证明
$\widehat\ell_{B,2}(Y_\eta)\ne0$。已逐项核过的 canonical 规范给出

\[
\boxed{K_J(1/3)=\frac{\gamma_{1/3}}2\widehat\ell_{B,2}(Y_\eta)\ne0.}\tag{6.1}
\]

这里 $\gamma_{1/3}=4\Gamma(33/2)/\sqrt{2\pi}\,(\sin(\pi/3)/(\pi/3))^5>0$；raw $M=3$ scalar 与 universal unit-$M$ scalar 之间的 $3^4$ 因子已由原 crosswalk 保留。

$K_J$ 已是 entire、偶、1 周期且 $O(\xi^6)$ 的有限 Fourier 多项式。若其最高频率 $m\ge6$，选择 $\epsilon<2\pi$，(0.1) 与 Fourier 竖直移线便使该最高系数为零，矛盾。故

\[
\boxed{3\le m\le5,\qquad
K_J(\xi)=(1-\cos2\pi\xi)^3Q(\cos2\pi\xi),\quad
0\le\deg Q\le2.}\tag{6.2}
\]

这不把 (0.1) 声称为严格小于 $10\pi$；第五频率可能存在。相应 $K_E$ 的次数至多 $5$，$K_P$ 的次数至多 $6$。不以局部型或有限采样进一步断言 $m=3$。

## 7. 全部可能原零关系的双探针检测

仍令 $\mu=6(1-\cos2\pi\xi)$，有

\[
K_E=K_J',\qquad K_P=(\mu-9)K_J'+\mu'K_J.
\]

在 $0<\xi<1/2$ 中 $\mu'\ne0$，所以

\[
K_E(\xi)=K_P(\xi)=0
\iff Q(\cos2\pi\xi)=Q'(\cos2\pi\xi)=0.
\tag{7.1}
\]

固定任意原 $M\ge3$、$q\in\mathbb Q^{I_M}\setminus\{0\}$，并假设原周期和 $\mathcal V_M(q)=0$。反设全部源对对两个实际隔离测量均为零。原源权为

\[
c_q(r)=\frac{\sum_{a\in I_M}q_a\sin(2\pi ar/M)}{\sin(2\pi/M)}.
\]

若某约分导子 $D$ 承载非零 $c_q(r)$，其已知代数 Galois 协变使所有 primitive 半角的 $c_q$ 都非零。因此 (7.1) 使 $Q$ 在 $\varphi(D)/2$ 个不同余弦处各有至少二重零。由 $\deg Q\le2$，

\[
\varphi(D)\le2,
\qquad D\in\{3,4,6\}.
\]

这三个导子的 primitive 半角余弦为 $-1/2,0,1/2$；一个非零二次以下多项式至多有一个双根，所以非零 Fourier 支撑只能落在至多一个 $D_0\in\{3,4,6\}$。如果一个也没有，有限 Fourier 反演给 $q=0$，矛盾。否则原单位支撑下降给唯一非零 $q_{D_0}$，且

\[
\mathcal V_M(q)=\frac{D_0}{M}\mathcal V_{D_0}(q_{D_0}).
\]

每个 $I_{D_0}$ 只有一个元素且 $\Lambda(\pi/D_0)>0$，所以右侧不为零，仍矛盾。由此

\[
\boxed{\mathcal V_M(q)=0,\ q\ne0
\Longrightarrow\exists r:\quad
c_q(r)K_E(r/M)\ne0\quad\hbox{或}\quad c_q(r)K_P(r/M)\ne0.}\tag{7.2}
\]

整个论证只使用原有理方向的代数 Fourier 权，不对未知周期零关系作 Galois 传递。它证明的是该关系方向可以被检测；(7.2) 本身与假设并不矛盾。

## 8. 一个真实整数继续词的线性长度界

应用 `source-short-isolation.md` 的实际压缩算子 $A=EB_0E$。令
$s=\lfloor(M-1)/2\rfloor$，$J_r(X)=a_r^2e_r(X)\in\mathcal O_{K_M}[X]$
为保留参数一阶 jet 的未归一化 Hermite 投影，多项式次数至多 $2s-1$。两个实际隔离测量为

\[
\begin{aligned}
\widehat\ell_{B,d}(J_r(A)Ev_a(q))&=2a_r^2c_q(r)K_E(r/M),\\
\widehat\ell_{B,d}(P J_r(A)Ev_a(q))&=2a_r^2c_q(r)K_P(r/M).
\end{aligned}\tag{8.1}
\]

原 $d\to2$ crosswalk 先对实际 moment/source 芽及其继续作用，再在同一 reference 半部空间使用唯一提升；不需要任意 ambient Euler 坐标间的分量恒等式。

对第二式，$P J_r(A)E=((A-9)J_r(A))E$ 的多项式次数至多 $2s$。
由 $A^kE=E(B_0E)^k$，乘 $2^{2s+1}$ 后是整代数系数的有限实际整数词组合，支持词长至多

\[
\boxed{4s+1\le2M-1.}\tag{8.2}
\]

第一式的界更短。由 (7.2)，至少一个对应测量非零，故它的有限支持中至少有一个实际词 $w$ 满足

\[
\boxed{\widehat\ell_{B,d}(\rho(w)v_a(q))\ne0,
\qquad |w|\le2M-1.}\tag{8.3}
\]

这是真实完整回路构成的整数词，未使用分数次 monodromy。它只是一个非零测量词；没有因此取得原点 Taylor 条件或共同好叶。

## 9. 一般原关系方向的固定微分 filter 限制

**推论 9.1。** 固定一个满足 $q\ne0$、$\mathcal V_M(q)=0$ 的可能原方向。若一个单值 meromorphic 系数的固定标量微分算子 $D$ 满足

\[
D\,\mathcal R E v_a(q)=0,
\]

则它也满足

\[
\boxed{D\,\mathcal R\widehat h_{B,d}=0.}\tag{9.1}
\]

特别，这包括任何 $D\in K_M(z)[\partial_z]$ 或 $\mathbb C(z)[\partial_z]$。这种算子不能同时消去原 $16$ 半部而保留 B 的非零周期像。

**证明。** 固定单值微分输出与全部实际解析继续交换。它既然消去 $\mathcal R E v_a$，就消去 (8.1) 两种有限群代数组合的标量输出；系数是固定代数数，亦与 $D$ 交换。(7.2) 保证其中某一个状态 $Y$ 的 B 行 $c=\widehat\ell_{B,d}(Y)$ 非零。对 $D\mathcal RY=0$ 作实际 B 变分，得到

\[
0=D\mathcal R(T_B-I)Y=c\,D\mathcal R\widehat h_{B,d}.
\]

所以 (9.1) 成立。这里没有假定 $D$ 对完整状态可观测，也没有将 unknown connection constants 放进原系数域。

这个结论严格限于先消去同一原方向的 $16$ 半部、再尝试保留 B 周期像的固定线性微分类。它不排除新的非线性辅助函数、变化阶算子、其他关系专属解析结构或整个 Source 路线。

## 10. 证明范围

本稿把原路线列出的第一项缺口——全部可能原关系方向的实际配对检测——接成一个无条件结构定理。它也给出非零测量的一个实际整数支持词和显式线性词长。

还没有完成的接口是：把原关系专属的一个好叶同检测到的方向接成所需的一个整数消去词，保持原点合法性，并在同一个实际函数包的所有嵌入与有限处付完算术 holonomy 预算。继续后 B 配对非零通常正说明该词重新产生了 B 坏点，不能将它误读为原零周期假设的反证。

## 来源与独立检查接口

- [仓库原 universal Cauchy／Meijer-G 规范](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md)，§7，公式 (15)–(18)：原 $h_\xi$、实际密度矩、源跳跃与半部支匹配。本稿给出其分母移位密度的显式 simplex 继续及新参数型估计。
- [完整 source closure](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md)，§§3–5、8：实际 forcing、inverse-Euler 参数、参数无关 moment 齐次块和 generic universal 对。
- [NIST DLMF 5.11.9](https://dlmf.nist.gov/5.11.E9)：Gamma 在固定竖直条带的绝对值渐近，对有界实部一致。本稿仅用它核算 (3.1) 的 $10\pi$。
- [NIST DLMF §5.12](https://dlmf.nist.gov/5.12)：Beta 积分及 Gamma 规范。乘积密度、对数卷积和同一 simplex 的继续由第 2 节直接推导。
- 本轮文件：`source-cot-primitive-and-cutoff.md`、`source-fixed-word-probe-interface.md`、`source-short-isolation.md`、`transport-canonical-paired-complete.json`。前两稿的原语、全 circuit 导数结构和 canonical 因子已独立交叉核；本稿的新增责任是密度续支、$10\pi$ 型和薄路径上的完整提升。

---

# 第 8 篇：短 Hermite 隔离与实际词长

独立原稿：route6-work/source-short-isolation.md。

# 压缩原点算子的短谱隔离与实际整数支持词

2026-10-18。本稿以已独立核验的
\(A=EB_0E\) 实际源 jet 作用式为输入，直接替换旧
\((B_0^{2M}-I)^{10}(I-T_{16})\) 的谱隔离。
结论不要求 monodromy 矩阵在原数域有坐标。
它给出可实际解释的短整数支持词，而不证明这些词保持原点 Taylor 叶。

## 1. 对象与谱

固定 \(M\ge3\)，令 \(s=\lfloor(M-1)/2\rfloor\)，
\(K_M=\mathbb Q(\zeta_M+\zeta_M^{-1})\)。
使用原匹配路径的 \(B=B_0,T=T_{16},E=(I-T)/2\)。
在原奇方向的相容系统中去掉权恒零的中心通道。
令 \(W=\operatorname{im}E\)、\(A=EBE|_W\)，并置

\[
\mu_r=6(1-\cos(2\pi r/M)),\qquad 1\le r\le s.
\]

这些数互异，属于 \(\mathcal O_{K_M}\)。
在第 \(r,M-r\) 对的完整 value/parameter-derivative 块上，
\(A-\mu_r I\) 平方为零。完整 moment/Euler 核在 \(1/16\) 普通，
所以 source 投影在 \(W\) 上为等变同构。
故

\[
F_M(A)^2=0,\qquad F_M(X)=\prod_{r=1}^s(X-\mu_r)\in\mathbb Z[X].
\tag{1.1}
\]

这里 \(W\) 通常不对 \(B\) 本身保持不变；只需要 \(EBE\) 保持 \(W\)。
完整 ambient 若保留任意中心种子，应另外加入 \(\mu=12\) 因子；
本稿的原奇方向不含该种子。

## 2. Hermite 投影

定义

\[
H_r(X)=\prod_{j\ne r}(X-\mu_j)^2,\qquad
a_r=H_r(\mu_r)\ne0,
\]

\[
e_r(X)=\frac{H_r(X)}{a_r}
\left(1-\frac{H_r'(\mu_r)}{a_r}(X-\mu_r)\right).
\tag{2.1}
\]

当 \(s=1\) 时 \(H_1=e_1=1\)。
一般 \(\deg e_r\le2s-1\)，且

\[
e_r(\mu_j)=\delta_{rj},\qquad e_r'(\mu_j)=0
\quad(1\le j\le s).
\tag{2.2}
\]

因为 \(F_M^2\) 的每个根恰有二重，(2.2) 给出

\[
e_r(A)e_j(A)=\delta_{rj}e_r(A),\qquad
\sum_{r=1}^s e_r(A)=I_W.
\tag{2.3}
\]

令 \(\mathcal P_r=e_r(A)E\)，把它视为完整解空间上的算子。
它杀掉 \(E\) 的核；在 \(W\) 上保留第 \(r,M-r\) 源对，并将
该对的 value 和参数导数一起完整保留。
式 \(e_r'(\mu_r)=0\) 是必要的：若只插值 \(e_r(\mu_j)\)，
其一阶 jet 可能被改变。

由于 source 投影在 \(W\) 上单射，投影后的完整半部提升由其
保留的源对唯一确定，不能额外添加任意齐次周期解。

## 3. 清掉全部固定投影分母

使用未归一化多项式

\[
J_r(X)=H_r(X)\bigl(a_r-H_r'(\mu_r)(X-\mu_r)\bigr)
      =a_r^2e_r(X)\in\mathcal O_{K_M}[X].
\tag{3.1}
\]

因此 \(J_r(A)E\) 在所选对上作用为 \(a_r^2\)，并杀掉其余各对。
若只关心非零检测，不必倒置 \(a_r\)。
若使用归一化投影，分母理想必须包括 \(a_r^2\)，不能只列 \(2M\)。

对 \(k\ge0\)，实际群代数中有

\[
(EBE)^kE=E(BE)^k.
\tag{3.2}
\]

右侧只含 \(k+1\) 个 \(E=(I-T)/2\)。
所以对任何 \(H\in\mathcal O_{K_M}[X]\)、\(\deg H\le D\)，

\[
2^{D+1}H(EBE)E
\tag{3.3}
\]

是系数属于 \(\mathcal O_{K_M}\) 的有限实际群词线性组合；
每个支持词的长度至多 \(2D+1\)。
词中的每个 \(B,T\) 都是一次完整实际回路，
不涉及分数次 monodromy。

特别 \(2^{2s}J_r(A)E\) 有长度至多 \(4s-1\) 的支持词。
这是非零检测所用群代数组合的整系数表示，
不是把一个线性组合认作单一 continuation word。
其代数系数高度和随后改变的 Taylor 系数仍须在算术应用中另行支付。

## 4. 接入新固定探针

令

\[
P=EBE-9E,\qquad
K_P(\xi)=\widehat\ell_{B,2}(P E V_2^\xi).
\tag{4.1}
\]

此处 \(V_2^\xi\) 是仓库实际 universal 源对，
两位置 \(\xi,1-\xi\) 的权为 \(+1/2,-1/2\)。
新固定词探针的 entire、奇、周期、有限 Fourier 及五阶零性质，
在 source-fixed-word-probe-interface.md 独立证明。
它不是把旧 \(K_{i,k}=\widehat\ell_i B_0^{2k}EV^\xi\) 换一个名称。

记原代数源权为

\[
c_q(r)=\frac{\sum_{a\in I_M}q_a\sin(2\pi ar/M)}
{\sin(2\pi/M)}.
\]

完整源对的权分别为 \(c_q(r),-c_q(r)\)。
原 canonical scalar/core crosswalk 的同一规范给出

\[
\boxed{\quad
\widehat\ell_{B,d}\bigl(PJ_r(A)Ev_a(q)\bigr)
 =2a_r^2c_q(r)K_P(r/M).
\quad}
\tag{4.2}
\]

证明如下：先用原 canonical crosswalk 把固定 \(d\) 的输出与
reference \(d=2\) 的完整实现对应。这个交织与实际继续、\(B,T,E\)
及其多项式交换，并保留 canonical saddle 像与源对权。
在同一 reference 实现中，\(J_r(A)Ev_a(q)\) 的源恰好是 universal
\(EV_2^{r/M}\) 的 \(2a_r^2c_q(r)\) 倍。
这时两者的差在 source 核内，又都在 \(W\)，故为零。
施加同一个固定算子 \(P\) 和同一 canonical saddle 行即得式(4.2)。
这个证明保留实际提升和参数 jet，且不对未知周期关系作 Galois 变换。

在 \(W\) 上 \(P=A-9I\)，且 \(P E=E P=P\)。所以左侧的完整算子是

\[
P J_r(A)E=((A-9I)J_r(A))E.
\]

多项式 \((X-9)J_r(X)\) 的次数至多 \(2s\)。
由(3.3)，乘 \(2^{2s+1}\) 后得到整代数系数群代数组合，
每个支持词的长度至多

\[
\boxed{4s+1\le2M-1.}
\tag{4.3}
\]

当 \(M=3\) 时 \(J_1=1\)，实际只需要

\[
4P=B-BT-TB+TBT-18I+18T,
\tag{4.4}
\]

六个支持词，最长为 3。

## 5. 真正能提取出的单一整数词

如果式(4.2)非零，展开式(3.3)对应的有限群代数组合，
其所有支持词不可能都被 \(\widehat\ell_{B,d}(\rho(w)v_a(q))\)
测成零。因此至少存在一个真正的群词 \(w\)，使

\[
\widehat\ell_{B,d}(\rho(w)v_a(q))\ne0,\qquad
|w|\le4s+1.
\tag{5.1}
\]

系数属于 \(\mathcal O_{K_M}\) 不影响这一纯线性存在性论证：
若每个实际测量都是零，任意有限代数系数组合也为零。
但要选出具体非零的那个词，需要对支持中的实际测量认证。

本结论精确解决的是“从一个非零隔离测量，提取一个实际整数支持词”。
它不同时保证

\[
B_0\rho(w)v_a=\rho(w)v_a
\]

或继续后没有负幂；也不保证其他 saddle 行为零。
尤其在原关系假设下初始 B 行为零时，(5.1) 表示继续之后
重新产生 B 分支。这与原关系相容，不能直接当作矛盾。

## 6. 有限导子下降与较短路径的兼容

若完整区间证书给出 \(K_P(1/3)\ne0\)，则 \(K_P\) 非恒零。
它的内部有理零点只有有限个。对每个 \(M\) 同时使用全部
(4.2) 的隔离测量，旧有限导子下降证明逐字适用：
完全不可见的原方向必须从固定有限集合的导子周期提升而来。

本稿的改进是该下降可使用(4.3)的线性词长界，
不再需要旧 \(\Omega\) 的二次于 \(M\) 的支持长度。
未知 Fourier 截止、余下有限导子的全部关系、原点共同叶及负预算
没有被词长改进自动证明。

## 7. 核验责任

Hermite 身份和词长由本稿给出的全参数多项式证明承担。
具体程序可以检查任意有限 \(M\) 的恒等式实现，但不能替代(2.2)–(3.3)。
实际 \(\mu_r\) 及 jet 作用式的来源、完整反射像提升和非零首系数
见 source-compressed-origin-reconstruction.md。
新固定探针的规范见 source-fixed-word-probe-interface.md。

---

# 第 9 篇：实际相对平移与整数消去条件

**时序与范围说明。** 本篇早期接口中所列的可达性和整数核条件，已由后文的23维单鞍点循环、完整初等核及整数合成定理兑现。新构造只要求除去初等核后原点固定，不能倒过来把原始向量也称为单值。

独立原稿：route6-work/source-relative-translation-word-criterion.md。

# 从全方向检测到实际相对平移：多整数词的精确验收

2026-10-18。接续本轮已经证明的 $10\pi$ 截止和全部可能原零关系方向检测。本稿研究真正的整数继续词，保留实际完整 monodromy、原点条件与 B 正则条件；不把群代数投影认作一个单独路径。

**本轮新推进。** 对每个可能的原非零零关系方向，可以构造性地从一个有限支持中选出一个长度至多 $4M$ 的实际整数词：它确实改变原解，同时保持全部 raw source，并在完整 source-free 模块上恒等。所有这样的词属于一个严格交换的相对平移群，因此任意多个整数幂的原点／B 条件化成一个明确的有限整数线性系统。

下面先给出这一大类实际多参数词的必要充分条件，以及一个不靠复参数连续插值的原点单值构造。本轮后续的 `integer-holomorphic-return-synthesis.md` 已进一步闭合一个固定四阶 Euler 输出的实际整数好返回存在性；准确升级见 §8.6。原始未微分 scalar 的更强整数条件仍应按 §5 单独验收。

## 1. 实际 source-free 扩张和秩一 saddle

固定原 $M,q,d$、共同基点和匹配路径。令 $V$ 为完整实际解空间，$H\subset V$ 为仓库已建立的 monodromy 不变 source-free 齐次模块。所有 saddle 像 $h_i$ 属于 $H$，而 $E=(I-T_{16})/2$ 满足 $E|_H=0$。记

\[
T_i=I+h_i\ell_i,\qquad \ell_i(h_i)=0,
\qquad T=T_{16}=I-2E.
\]

特别 $T_i^n=I+n h_i\ell_i$ 对所有整数 $n$ 成立，$T^2=I$。定义真实四字 commutator

\[
C_i=T T_i T T_i^{-1}.
\]

因为 $Th_i=h_i$、$Eh_i=0$，精确乘法给出

\[
\boxed{C_i=I-2h_i\ell_iE.}\tag{1.1}
\]

这不是近似 Baker–Campbell–Hausdorff 展开；所有二次项恰为零。

对任意真实群词 $g$，令

\[
\boxed{C_{i,g}=\rho(g)^{-1}C_i\rho(g)
=I-2h_{i,g}\lambda_{i,g},}
\quad h_{i,g}=\rho(g)^{-1}h_i,\quad
\lambda_{i,g}=\ell_iE\rho(g).
\tag{1.2}
\]

$h_{i,g}\in H$ 且 $\lambda_{i,g}|_H=0$。所以 $C_{i,g}$ 在 $H$ 和 $V/H$ 上均为恒等；它不改变完整 raw source。由此对任意两个这样的差算子 $N_{i,g}=C_{i,g}-I$，都有

\[
\boxed{N_{i,g}N_{j,u}=0.}\tag{1.3}
\]

因此全部 $C_{i,g}$ 在实际 monodromy 表示中的像严格交换，任意正、负整数幂都线性相加。并不声称这些路径在未取表示的基本群中也交换。这是实际相对扩张中一个正规交换子群，嵌入加法群 $\operatorname{Hom}(V/H,H)$。没有假定任何实际 monodromy 矩阵在原数域中有坐标。

## 2. 全方向检测保证一个非平凡的真实 source-preserving 词

原零关系假设为 $q\ne0$、$\mathcal V_M(q)=0$，等价于原指定 B 行 $\ell_B(v_a)=0$。本轮双探针检测给出某个非零测量

\[
\ell_B J_r(A)Ev_a\ne0
\quad\hbox{或}\quad
\ell_B P J_r(A)Ev_a\ne0,
\qquad A=EB_0E, P=A-9E.
\]

这里 $J_r$ 为实际短 Hermite 隔离多项式，$s=\lfloor(M-1)/2\rfloor$。两种算子都可写成 $H(A)E$，$\deg H\le2s$。利用

\[
A^kE=E(B_0E)^k,
\]

并只展开最左 $E$ 之后的各 $E=(I-T)/2$，得到一个有限恒等式

\[
H(A)E=E\sum_g a_g\rho(g),\qquad |g|\le4s.
\]

既然该测量非零，支持中至少有一个实际词 $u$ 满足

\[
\boxed{c_u(q):=\ell_BE\rho(u)v_a(q)\ne0,
\qquad |u|\le4s.}\tag{2.1}
\]

将其代入 (1.2)，得到

\[
\boxed{C_{B,u}v_a=v_a-2c_u(q)\rho(u)^{-1}h_B\ne v_a.}\tag{2.2}
\]

其标量输出也确实改变，因为 $\mathcal R\rho(u)^{-1}h_B$ 是已知非零标量模式的实际继续，不会成为零芽。完整 source 不变，且该词在 $H$ 上恒等。词长有明确界

\[
\boxed{|C_{B,u}|\le2|u|+4\le8s+4\le4M.}\tag{2.3}
\]

这比只抽取一条 B 测量非零的支持词更强：现在得到的是一个非平凡的实际 source-preserving 变换。仍不能因此断言它保持原点 Taylor 或原 B 正则；这两个责任如下分开精确处理。

## 3. 任意多个整数参数的闭式作用

固定任意有限集合 $\mathcal F=\{(i_j,g_j):1\le j\le r\}$。定义

\[
\nu_j(q)=-2\ell_{i_j}E\rho(g_j)v_a(q),
\qquad h_j=\rho(g_j)^{-1}h_{i_j}.
\]

对任何 $n=(n_1,\ldots,n_r)\in\mathbb Z^r$，真实词

\[
W(n)=\prod_{j=1}^{r}C_{i_j,g_j}^{n_j}
\]

由 (1.3) 严格满足

\[
\boxed{W(n)v_a=v_a+v(n),\qquad
v(n)=\sum_{j=1}^{r}n_j\nu_j(q)h_j.}\tag{3.1}
\]

这些并非复数幂；每个 $n_j$ 都是一个完整回路的真实整数重复。乘积次序不影响这个相对平移子群。词长至多

\[
|W(n)|\le\sum_j|n_j|(2|g_j|+4).
\tag{3.2}
\]

所有初始 B 正则条件的变化为

\[
\boxed{\ell_B(W(n)v_a)=
\sum_jn_j\nu_j(q)\ell_B(h_j),}\tag{3.3}
\]

因为 $\ell_B(v_a)=0$。这包含了任意多个实际源反射共轭、任意多个 saddle 以及所有整数幂；不再局限于旧的一个整数 $n$ 的共线条件。

## 4. 原点 Taylor 条件是一个有限矩阵条件

只保留真正被原 scalar 输出观测的齐次空间

\[
\overline H=\mathcal R(H).
\]

它是有限维标量解空间。核 $\ker(\mathcal R|_H)$ 对实际 monodromy 保持不变，所以 $B_0$ 在 $\overline H$ 上良定义；B 行也下降，因为 $\mathcal R h_B\ne0$。令其原点 monodromy 为 $M_0$。

这是一个正则奇点微分模块的实际输出。因而每个芽具有有限指数集的收敛 Frobenius 展开，日志次数有限。选一个从原方程／输出极点阶得到的固定整数 $J\ge0$，使所有标量 Frobenius 幂的实部不小于 $-J$。

对选定分支，把有限个负整数无日志系数写成

\[
\operatorname{pp}_0(f)=
([z^{-1}(\log z)^0]f,\ldots,[z^{-J}(\log z)^0]f).
\]

定义有限线性映射

\[
\boxed{\mathcal B_0(f)=((M_0-I)f,\operatorname{pp}_0(f)).}\tag{4.1}
\]

第一分量只需在 $\overline H$ 的任意基中用有限坐标表示。Frobenius 行和 $M_0$ 都是原实际系统的固定连接数据；可以从原点规范解及已有的全局运输求得，不由浮点“接近整数”判定。

**命题 4.1。** 对 $f\in\overline H$，有

\[
\boxed{f\in\mathbb C\{z\}\iff\mathcal B_0(f)=0.}\tag{4.2}
\]

**证明。** Taylor 芽显然满足右侧。反过来，$(M_0-I)f=0$ 表示实际 scalar 在原点单值。正则奇点的单值芽是 meromorphic：所有非整数幂和非零日志部分都被这个 monodromy 条件排除，剩余 Laurent 幂有下界 $-J$。再消去全部有限负幂，便是 Taylor 芽。没有用完整状态单值替代可能较弱的 scalar 单值。

## 5. 精确的整数格点验收定理

在 $\overline H$ 中记 $f_j=\mathcal R h_j$，并固定一组有限坐标。令

\[
\mathsf T(q)=\bigl[\nu_1(q)f_1\ \cdots\ \nu_r(q)f_r\bigr],
\]

\[
\boxed{\mathsf A(q)=
\begin{bmatrix}\mathcal B_0\\\ell_B\end{bmatrix}
\mathsf T(q).}\tag{5.1}
\]

**定理 5.1。** 在第 3 节指定的实际多参数词族中，存在一个确实改变原 scalar、保持原点 Taylor 且保留原 B 正则的词，当且仅当

\[
\boxed{\exists n\in\mathbb Z^r:
\mathsf A(q)n=0,\qquad \mathsf T(q)n\ne0.}\tag{5.2}
\]

给出这样的整数向量后，(3.1)–(3.2) 就是该词的完整、可审核构造及长度上界。反过来，族中任何满足要求的词都给出 (5.2) 的一个整数向量。

等价地，若

\[
\Lambda_{q,\mathcal F}=\sum_{j=1}^{r}\mathbb Z\,\nu_j(q)f_j,
\]

则该条件是

\[
\Lambda_{q,\mathcal F}\cap\ker\mathcal B_0\cap\ker\ell_B
\ne\{0\}.
\tag{5.3}
\]

这是一条真正的整数格点条件，不是复线性 rank 条件。即使 $\ker_\mathbb C\mathsf A$ 非零，也不能把其一个复向量当作合法继续参数；即使许多个非零 $\nu_j$ 已经认证，也还须核实这个整数交点。

允许全部有限集合 $\mathcal F$ 时，(5.2) 给出整个上述正规相对平移子群的必要充分判据，因为每个群元素本来就只使用有限多个生成元。本稿不把该子群等同于所有 source-preserving monodromy 词：后者还可能在 $H$ 上有非平凡对角作用。

### 5.1 只有把新叶另作算术输入时，才增加系数域验收

若共同拉回的原点输入仍是原来的 $a_q\in K[[z]]$，其余 $0$ 纤维上的继续芽只需满足实际局部全纯条件；它们的 Taylor 系数没有另外必须属于 $K$ 的要求。CDT 的系数算术性施加在指定原点的原函数族上，不能把它错误地加到每一张返回叶上。

只有当计划把新的返回芽重新选为算术初始函数时，才需验收它在 $K[[z]]$ 中。在指定的原 $K$-有理 Taylor 扇区，取其真实有理基表示 $\mathsf T(q)n$，并要求坐标属于 $K$。这个条件由有限初值判定：一组可逆的有限 Taylor 系数矩阵在 $K$ 中，所以坐标属于 $K$ 当且仅当全部 Taylor 系数属于 $K$。对于另一个完整 ambient Taylor 子空间，应先由它的 $K$ 上正则奇点递推构造有限自由初值和 $K$ 基，不能直接借用第 7 节的三维基。

回到 Taylor 叶本身不保证这个额外域条件；实际继续可能新增超越的常数倍齐次解。即使域条件成立，新选算术初始芽的固定或随参数变化的分母费用仍须重新核算。

## 6. 仅用真实原点共轭，可以先构造单值的平移

第 2 节给出的一个非平凡 $C$ 可写成 $I+h\lambda$，其中 $h\in H$、$\lambda|_H=0$。令 $\nu=\lambda(v_a)\ne0$。因为原 canonical Taylor 芽满足 $B_0v_a=v_a$，对任意整数 $j$，

\[
B_0^j C B_0^{-j}v_a=v_a+\nu B_0^jh.
\]

这些词仍两两交换。因此任何整数 Laurent 多项式 $R(X)=\sum_j n_jX^j$ 都对应一个真实有限词，使

\[
\boxed{v_a\longmapsto v_a+\nu R(B_0)h.}\tag{6.1}
\]

所有平移共享同一个 $\nu$，所以这种构造没有要求未知连接常数之间出现偶然的整数比值。

假设已经从原正则奇点模块核定 $L,s$ 使 $M_0^L$ 为幂零阶至多 $s$ 的 unipotent。置

\[
U(X)=(1+X+\cdots+X^{L-1})^s\in\mathbb Z[X].
\]

$U(M_0)$ 杀掉所有非 $1$ 特征值的广义特征空间，并在 $1$ 主空间上可逆。若 $U(M_0)f\ne0$，其中 $f=\mathcal Rh$，选择最大的 $k\ge0$ 使
$ (M_0-I)^kU(M_0)f\ne0$。有限幂零性给出

\[
g=(M_0-I)^kU(M_0)f\ne0,
\qquad (M_0-I)g=0.
\tag{6.2}
\]

多项式 $(X-1)^kU(X)$ 的整数系数通过 (6.1) 构造一个非平凡、原点单值的实际相对平移词。

这个构造仍有两个必须实际测试的条件：$\operatorname{pp}_0(g)=0$，以及 $\ell_B(g)=0$。若有非零负幂，它只得到原点 meromorphic 叶；若 B 行不为零，它重新产生 B 坏点。也不能自动假定 $U(M_0)f\ne0$。因此它推进了原点 monodromy 的整数控制，尚未替代第 5 节的完整验收。

### 6.1 原参考 $d=2$ 给出实际四次原点谱和唯一可能极点

这一步可以在原参考 $d=2$ 的 source-free moment 循环模块上具体化。所有 $\rho(g)^{-1}h_B$ 的 source/Euler 源坐标为零，它们属于原 $63$ 维齐次 moment 方程

\[
[Q_2(\theta-1)I_3-zP_2(\theta)]U=0,
\qquad
Q_2(k)=\frac{k^2(k+1)^{12}(k+2)^5(4k+7)(4k+9)}{16}.
\]

在 $0$ 的 residue 是 $Q_2(\theta-1)$ 的三重复 companion，故其指数及各指数的代数重数是

\[
1\ (6),\qquad0\ (36),\qquad-1\ (15),\qquad
-3/4\ (3),\qquad-5/4\ (3).
\tag{6.3}
\]

两个非整数指数彼此及与整数指数之差均不是整数，而且各自的 residue 特征空间有维数 $3$。因此它们没有 logarithmic Jordan 部；其 monodromy 特征值分别为 $i,-i$。全部特征值 $1$ 的主空间维数为 $57$，故真实原点算子满足

\[
\boxed{(M_0-I)^{57}(M_0^2+I)=0.}\tag{6.4}
\]

这是足够的全空间界，不声称 $57$ 为最小幂零阶。因 $X^2+1$ 在 $X=1$ 处取值 $2$，在 (6.2) 中可直接改取 $U(X)=X^2+1$，无需未知的准幺幂指数。若相应 $1$ 主分量非零，最多再乘 $(X-1)^{56}$ 即得到非零单值平移。

本稿固定原 $M$，在参考 $d=2$ 仍使用其原恢复尺度 $\mathcal R_2U=-M^4\theta^4U_2$；unit-$M$ 输出需再除以 $M^4$。Euler 微分不降低 Frobenius 幂。因此单值 scalar 最低可能的整数幂是 $-1$，必有

\[
\boxed{g(z)=a_{-1}z^{-1}+g_0(z),\qquad g_0\in\mathbb C\{z\}.}\tag{6.5}
\]

指数 $-5/4$、$-3/4$ 的各非整数幂在单值条件下全被排除。这里不需要假定完整状态单值；即使 scalar 输出消掉某些日志，所有剩余标量幂仍来自 (6.3) 加非负整数。

### 6.2 一个固定 Euler 输出删除该极点，同时保留 B 检测

对参考 $d=2$ 定义固定算术输出

\[
\boxed{D_0=\theta+1,\qquad f_q=D_0\mathcal R_2v_a(q).}\tag{6.6}
\]

若一个返回差 $g$ 满足原点单值，则 (6.5) 立即给 $D_0g\in\mathbb C\{z\}$。原 Taylor 输入仍是 Taylor。其第 $n$ 系数只是原系数乘整数 $n+1$，所以完整前缀分母理想不会增加，固定 LCM 指数无新增费用。

记 $\varphi_B=\mathcal R_2h_B$。原局部规范给

\[
\varphi_B(t_B)=-\frac{M^4}{2}t_B^2+O(t_B^3).
\]

因 $\theta=-(1-t_B)\partial_{t_B}$，有

\[
\boxed{D_0\varphi_B(t_B)=M^4t_B+O(t_B^2)\ne0.}\tag{6.7}
\]

因而对任何实际继续状态，$D_0\mathcal R_2v$ 在 B 全纯仍当且仅当 $\ell_B(v)=0$。这个固定输出清除的是一个已经单值的 source-free 返回差的有限极点，并没有消掉 $Ev_a$，所以不在已证 fixed-$D$ 半部消去障碍中。

设 $\mathsf T$ 如第 5 节。在这些参考 $d=2$ 真实平移词上，得到一个更小的精确条件：存在确实改变新 scalar $f_q$、保持原点 Taylor 及 B 正则的词，当且仅当存在整数 $n$ 满足

\[
\boxed{
(M_0-I)\mathsf T(q)n=0,\qquad
\ell_B\mathsf T(q)n=0,\qquad
D_0\mathsf T(q)n\ne0.
}\tag{6.8}
\]

这里的必要性限于本节选择的、先要求原返回差单值的词族；若只要求 $D_0g$ 单值，可能有额外的 $z^{-1}\log z$ 输出方向，需要另核，不能由 (6.8) 排除。该限定族内不再有独立的 principal-part 方程。最后的非零条件不能删除，因为 $g=a_{-1}z^{-1}\ne0$ 仍可能被 $D_0$ 杀掉。

原 $d$ 与参考 $2$ 的比较只在原实际 core/source 芽及其继续循环模块上使用既证 $(\theta+1)^{2d-4}$ 交织；不把它扩大为所有 ambient Euler 坐标之间的同一变换。若采用新 $f_q$ 进入算术 holonomy，仍须按它的实际独立函数族重算秩和全嵌入预算；分母不增加并不自动给出负预算。

## 7. 原三维 Taylor 扇区中的实际 B 条件

仓库在原 $d=2$、零常数、由原 rational moment recurrence 生成的三维齐次 Taylor 扇区中，已经构造有理基 $b_1,b_2,b_3$，B 行按原周期解归一化为

\[
(1,2\zeta(3),4\zeta(5)).
\]

因此，如果一个候选平移确实被另外核实属于这个指定扇区，并写成
$x_1b_1+x_2b_2+x_3b_3$，它的 B 正则条件就是

\[
\boxed{x_1+2\zeta(3)x_2+4\zeta(5)x_3=0.}\tag{7.1}
\]

这给出一个现成的实际行验收，不需要重新数值运输该三维行。其作用范围必须保留：任意完整 ambient Taylor 解未必属于这个原零常数扇区；(7.1) 不能替代整个 $\overline H$ 的 B 行。也不能从这些特殊值的数值大小推断所需的精确有理或整数关系。

## 8. 用实际 B 变分自动生成所需系数：整数反对称构造

第 5 节的多整数格点条件不能由复 rank 直接代替。不过，实际 rank-one B 变分还提供了一种产生正确连接系数的方法：把它作为继续算子使用，而不把连接值放进路径指数。下面把这个机制完全写成整数群词。

### 8.1 同一个非零源系数乘整个齐次 monodromy 轨道

令

\[
\Gamma=\langle B_0,T_B,T_1,T_2\rangle.
\]

原 source 类 $\overline a\in V/H$ 被 $\Gamma$ 固定：它在原点为 Taylor，所以 $B_0\overline a=\overline a$；全部 source/Euler 子系统在三个 saddle 普通，所以每个 $T_i$ 在这个商上恒等。这不要求完整 $a$ 被 $T_1,T_2$ 固定，也不假定其它 saddle 的周期为零。

第 2 节选出的 $u$ 只使用 $B_0,T_{16}$。因 $T_{16}|_H=I$，它在 $H$ 上是某个 $B_0$ 整数幂。因此把 $C_{B,u}$ 再用相应 $B_0$ 幂共轭，得到一个实际有限词

\[
\boxed{C_*=I+h_B\lambda,\qquad \lambda|_H=0,
\qquad\nu(q)=\lambda(a)\ne0.}\tag{8.1}
\]

这里 $\lambda$ 吸收原来的 $-2$ 因子。该原点共轭不改变 $\nu$，因为 $B_0a=a$。记这个已经明确构造的词长为 $L_*$。

对每个 $g\in\Gamma$，有 $\rho(g)^{-1}a-a\in H$，故

\[
g C_* g^{-1}a
=a+\rho(g)h_B\lambda(\rho(g)^{-1}a)
=a+\nu(q)\rho(g)h_B.
\tag{8.2}
\]

这些共轭仍属于第 1 节的平方零相对平移群。因此对任意有限整数群代数元素

\[
R=\sum_{g\in\Gamma}r_g g\in\mathbb Z[\Gamma]
\]

都有一个真正的整数词

\[
\boxed{\mathscr W(R)=\prod_g(g C_*g^{-1})^{r_g},
\qquad \mathscr W(R)a=a+\nu(q)\rho(R)h_B.}\tag{8.3}
\]

作用于其它 source 类时，不声称所有共轭仍共享同一个标量；(8.3) 正是原实际类 $\overline a$ 的固定性给出的结论。所有整数幂和群代数系数均为真正整数，不是未知连接值。

### 8.2 两个原点单值轨道向量足以自动保留 B 正则

取 $P,Q\in\mathbb Z[\Gamma]$，令

\[
p=\rho(P)h_B,\qquad q_*=\rho(Q)h_B.
\]

假设其实际标量 $\mathcal R_2p,\mathcal R_2q_*$ 在原点单值，并且两个已修补标量

\[
D_0\mathcal R_2p,\qquad D_0\mathcal R_2q_* 
\tag{8.4}
\]

在 $\mathbb C$ 上线性无关。这里只要求可认证的两个真实向量，不把原 ambient 维数当成这个性质的证明。

若 $\ell_B(p)=\ell_B(q_*)=0$，在 (8.3) 直接用 $R=P$ 就已得到非平凡、原点 Taylor 且 B 正则的 $f_q$ 返回词。

否则定义完全整数的算子

\[
\boxed{R=P(T_B-I)Q-Q(T_B-I)P\in\mathbb Z[\Gamma].}\tag{8.5}
\]

由原秩一恒等式 $T_B-I=h_B\ell_B$，有精确作用

\[
\boxed{\rho(R)h_B
=p\,\ell_B(q_*)-q_*\,\ell_B(p).}\tag{8.6}
\]

其 B 行严格等于零。两个 scalar 都原点单值，所以 (8.6) 的 scalar 也单值；第 6.2 节的 $D_0$ 删除它唯一可能的原点极点。又由 (8.4) 及两个系数不同时为零，

\[
D_0\mathcal R_2\rho(R)h_B\ne0.
\]

所以 (8.3) 给出真正非平凡的整数继续词，同时保持新算术输入 $f_q=D_0\mathcal R_2a_q$ 的原点 Taylor 和初始 B 正则。这里连接值 $\ell_B(p),\ell_B(q_*)$ 是由实际 $T_B-I$ 自己生成的，路径本身的系数和重复次数仍全部是整数。

记 $\|P\|_1=\sum|p_g|$、$\ell(P)=\max\{|g|:p_g\ne0\}$，对 $Q$ 同样定义。则 (8.5) 的整数系数范数和支持词长分别满足

\[
\|R\|_1\le4\|P\|_1\|Q\|_1,
\qquad\ell(R)\le\ell(P)+\ell(Q)+1.
\]

因此一个无需约消的实际长度界是

\[
\boxed{|\mathscr W(R)|\le
4\|P\|_1\|Q\|_1
\bigl[L_*+2\ell(P)+2\ell(Q)+2\bigr].}\tag{8.7}
\]

### 8.3 剩余秩条件被约化到一个固定齐次模块

可先从实际原点 Jordan 结构构造整数多项式 $F(B_0)$，使它的像在 $1$ 特征值不变空间中；(6.4) 是一个无需数值的安全界。然后选择实际齐次路径 $g_1,g_2\in\Gamma$，尝试

\[
P=F(B_0)g_1,\qquad Q=F(B_0)g_2.
\tag{8.8}
\]

最关键的实际剩余检查，是证明两个 $D_0\mathcal R_2F(B_0)\rho(g_j)h_B$ 非零且线性无关。这个问题只涉及固定参考 $d=2$ 的齐次连接和已规范的 $h_B$，与 $M,q$ 无关。原 source 的检测只负责提供 (8.1) 的同一个非零 $\nu(q)$。如果一个固定的 $F,g_1,g_2$ 通过该检查，(8.5)–(8.7) 就对每个可能原零关系方向给出合法的好返回词。

事实上只用 $\langle B_0,T_B\rangle$ 仍不足以产生两个方向：$T_Bv=v+h_B\ell_B(v)$ 使这个轨道的线性包包含在单生成模块 $\mathbb C[B_0,B_0^{-1}]h_B$ 中。其原点 $1$ 主循环块的固定空间至多一维，微分输出不会提高此维数。所以增加这两个生成元的词长仍不能证明 (8.4)。真正的新方向必须由其它 saddle 的实际齐次运输产生，或证明一个更大的整数群代数像有至少二维可观测不变部分。尚未评价的 cross-saddle 连接数据不由三维 Taylor 扇区的维数自动给出。

同一字可以用于各嵌入的原 source 类：它们同样在 $\Gamma$ 下固定，齐次 $p,q_*$ 及其单值条件相同，只是 $\nu_\sigma(q)$ 可能不同或为零。因此该构造保持每个嵌入已有的 B 行；只在原关系实际为零的嵌入得到 B 好叶，没有把原周期关系作 Galois 传递。

### 8.4 顶层只有一维时的整数降阶式

以下是一个条件性的实际构造接口。令 $C$ 为已确认的齐次 monodromy 不变候选子空间，包含 $h_B$；$U(X)\in\mathbb Z[X]$ 杀掉其非 $1$ 主空间，并在 $1$ 主空间上可逆。假设该空间的最大幂零阶为 $t\ge2$，且

\[
P_0=U(B_0)(B_0-I)^{t-1}
\]

在 $C$ 上秩一，$p=P_0h_B\ne0$。取另一实际 saddle $T_i$，置 $w=T_ih_B$；必有 $P_0w=c p$，其中 $c$ 不需要先求出。若 $\ell_B(p)\ne0$，定义整数群代数元素

\[
R_i=(T_B-I)P_0T_i-T_i(T_B-I)P_0.
\tag{8.9}
\]

其精确作用为

\[
R_ih_B=\ell_B(p)(c h_B-w),\qquad P_0R_ih_B=0.
\]

因此

\[
\boxed{q_i=U(B_0)(B_0-I)^{t-2}R_ih_B,
\qquad (B_0-I)q_i=0.}\tag{8.10}
\]

若实际输出 $D_0\mathcal R_2q_i$ 与 $D_0\mathcal R_2p$ 独立，就可将它们代入 (8.5)。若 $\ell_B(p)=0$ 且 $D_0\mathcal R_2p\ne0$，$p$ 已直接给好字，不需要降阶。式 (8.9) 中仍没有未知连接值作为整数系数；$c$ 由真实 rank-one 操作自动出现。这里不保证 $q_i\ne0$，也不保证它与 $p$ 独立。

特别要记录本轮已经发现的一个实际排除：完整 $38$ 维可观测模块的原点 $1$ Jordan 块为 $14,9,6,5,2$，完整 ambient 的顶像是原周期线 $\mathbb Cv_B$；但其最高 $\log^{13}$ 的规范 adjoint 行是全局水平的一次多项式行。故它消去所有 saddle 像及其全局轨道，严格有

\[
\boxed{(B_0-I)^{13}(B_0^2+I)\rho(g)h_i=0}
\tag{8.11}
\]

对全部实际齐次词 $g$ 成立。因此这个 ambient 顶块不能用来提供上面的非零 $p$。下一层必须先限制到已认证的全局行核，再重新核定可达 Jordan 块。这个结论不是关于 $h_B$ 循环模维数的猜测。

### 8.5 三个 saddle 不能在同一非平凡返回中免费保留

式 (8.6) 只自动消去 B 行。在其它 saddle $i$ 上，其实际变化为

\[
\ell_i(p)\ell_B(q_*)-\ell_i(q_*)\ell_B(p),
\]

一般并不为零。因此 B 好字不能被当作同时填满三个 saddle 的共同叶。

`homogeneous-entire-obstruction.md` 已进一步证明，原齐次 scalar 的 Laurent 多项式核恰为 $\mathbb C+\mathbb Cz^{-1}$。可以将本节所有 $D_0$ 一致改为
$D_*=\theta(\theta+1)$，其算术分母同样不增加，三个 saddle 的模式仍非零；只须把 (8.4) 换为相应 $D_*$ 输出的独立性。原点单值的齐次差若还保持全部三 saddle 好叶，它必属于这个初等核，因而被 $D_*$ 杀掉。故非平凡 $D_*$ 好 B 返回必至少在另两个 saddle 中新增一个坏行，后续共同映射与能量预算必须支付这个实际分支代价。

### 8.6 已闭合的商版本：固定四阶输出后存在真实好字

`homogeneous-saddle-generated-module.md` 已证明全部三个 saddle 像各自循环生成同一个 $23$ 维实际可观测空间 $C$。其中 B 轨道配对的完整根基为

\[
J=\operatorname{span}_{\mathbb C}
\{z^{-1},z^{-1}\log z,z^{-3/4}\}.
\]

取 $D=(\theta+1)^2(4\theta+3)$，则 $C/J\simeq DC$ 为 $20$ 维，原点 Jordan 块为 $12,6,2$。在这个非退化配对商上，`integer-holomorphic-return-synthesis.md` 用

\[
N_Bg_1N_B\cdots g_sN_B
=\left(\prod_j\ell_Bg_jh_B\right)N_B
\]

和无除法 cofactor，实际构造出三个整数群代数算子 $P_j$。它们满足模 $J$ 的原点不变性，而不声称未微分的 $P_jh_B$ 原点单值。固定输出

\[
D_+=(\theta+1)^3(4\theta+3)
\]

把这些向量送到三个独立的 Taylor 芽。由原周期 $b_0$ 的非零 B 行，可选其中一个 $P$ 有非零 B 配对，再取另一个 $Q$；同一反对称式 (8.5) 给出 $D_+Rh_B\ne0$ 的原点／B 好平移。

因此，对每个可能原非零零关系方向，(8.3) 现在确实给出一个非平凡的实际整数词 $W_q$，使原算术输入 $D_+a_q$ 回到原点 Taylor 叶并保持初始 B 正则。其全部整数幂同样给好叶。系数只乘 $(n+1)^3(4n+3)\in\mathbb Z$，不增加原前缀分母。

此结论是原点条件的**商版本**；没有用它冒充 §8.2 中未微分 $p,q_*$ 本身单值的更强假设。有限选择规范、实际夹乘、真实路径展开及显式长度界全部在上述新稿中给出。

## 9. 当前结论

全方向检测已经保证非平凡 source-preserving 整数词存在，并给出 $4M$ 的长度上界。对任意多个共轭 saddle commutator，完整作用是一个交换的相对平移格；原点单值、负幂、B 正则、非平凡性以及原系数域都有明确且分开的有限验收。仅要求原点 monodromy 不变时，还可使用共享同一连接系数的整数多项式轨道构造。

固定 $D_0=\theta+1$ 还删除了参考 $d=2$ 单值返回差的唯一可能极点，保留实际 B 行且不增加原 Taylor 阵列的分母。更进一步，第 8 节的整数反对称算子能够由实际 B 变分自动生成连接系数，因而将一类真正好字的存在问题缩减为固定齐次模块上的两个可观测原点不变向量。

最新 §8.6 已通过实际 $23$ 维循环空间、完整初等根基及 $20$ 维非退化商，闭合了固定四阶输出的真正整数好字。这里没有另外证明未微分 (8.4) 或原始 (5.2) 的更强条件。共同延拓映射和完整 CDT 负预算仍须另行完成；特别无限原点／B 好叶仍不能同时免费填满另外两个 saddle。

## 原始依据

- `source-beta-type-cutoff.md`，§§6–8：实际五次截止、全部原零关系方向检测与短 Hermite 支持。
- `source-short-isolation.md`：$A^kE=E(B_0E)^k$、整系数支持及线性长度界。
- [原周期行、source-free 盲区与 commutator](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/target-observability-20261003/ACTUAL_PERIOD_ROW_AND_SOURCE_BLINDNESS_ZH.md)，§§1–5：完整 $H$、实际 rank-one B 行、$E|_H=0$、原零周期条件及四字 commutator。
- [原 source 的实际全局连接](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md)，§§1、3–4：仅在指定三维原齐次 Taylor 扇区中的 $(1,2\zeta(3),4\zeta(5))$ 行。

---

# 第 10 篇：齐次标量的精确 38 阶

**时序与范围说明。** 这里 56 维只是规范配对纯半部的实现上界。原 92/93 维运输已经完成；低维实现没有替换或修改这些冻结证书。

独立原稿：route6-work/moment-observable-order.md。

# 原 d=2 齐次矩标量的精确 38 阶与无新极点的强迫商

2026-10-18。精确有理数和有限域证书，非浮点猜测。

**已证明。** 仓库实际 63 维 dimensionless 齐次矩连接，对标量输出 $-\theta^4U_2$ 的最小共同微分阶数恰为 **38**。一个常数有理 $38\times63$ 投影给出不增加极点的 38 维实现。完整强迫系统可沿同一个核取商；所以 canonical paired 纯半部的 $63+18=81$ 维实现相容地得到 **56 维实际标量实现上界**。

38 是整个 ambient homogeneous scalar family 的精确阶数。它不自动等于某个特定 $b$ 周期、某个 saddle image 或原三维 Taylor 扇区的循环微分阶数，也不建立该商上的 Betti 整格。56 的 source 范围只限 paired 稿已证明的纯半部，不能把它当作任意 Euler 核的 ambient 维数。

## 1. 固定输入和矩阵算子

输入是仓库 full-companion-M3-d2.json 的前 $63\times63$ 块，完整路径为：

research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json

其状态按 $Y=(U_2,U_3,U_4,\theta U_2,\ldots,\theta^{20}U_4)^t$ 排列，故 $\theta^4U_2=e_{12}^tY$，下标从 0 起。原 $M=3$ 标量的固定非零因子 $-81$ 不影响阶数或核。完整闭合稿 §2 已证明 dimensionless $A_d$ 的 $M$ 因子精确消去，所以本稿 $d=2$ 齐次结论适用于任意原 $M$；未将原 $d>2$ 的费用免费换成 $d=2$。

精确恢复的矩阵方程是

\[
\{Q_*(\theta)I-zP(\theta)\}U=0,\qquad
Q_*(X)=(X-1)^2X^{12}(X+1)^5(4X+3)(4X+5)/16.
\tag{1.1}
\]

两者为 21 次，$Q_*$ 首一，$P$ 的最高系数为

\[
A_\infty=
\begin{pmatrix}
2135104&26151808&17177664\\
8588832&105201088&69095968\\
34547984&423164640&277941008
\end{pmatrix}.
\tag{1.2}
\]

全部 $P$ 系数保存在 moment-P-polynomial.json。恢复不是有限插值认定：把原连接最后三行乘 $z$，记第 $k$ 个 $3\times3$ 块为 $C_k(z)$，程序对每个 $0\le k\le20$ 完整核验

\[
(I-zA_\infty)C_k(z)=-[X^k]Q_*(X)I+z[X^k]P(X).
\tag{1.3}
\]

乘共同三次分母后，两侧在 $\mathbb Q[z]^{3\times3}$ 中逐系数相等。

## 2. 显式 25 维零输出 Euler 核

对 $Q_*$ 的根 $\alpha$ 及重数 $m_\alpha$，取

\[
U(z)=z^\alpha\sum_{j=0}^{m_\alpha-1}v_j
\frac{(\log z)^j}{j!},\qquad v_j\in\mathbb Q^3.
\tag{2.1}
\]

它自动满足 $Q_*(\theta)U=0$。满足 $P(\theta)U=0$ 等价于有限有理方程

\[
\sum_{j=i}^{m_\alpha-1}
\frac{P^{(j-i)}(\alpha)}{(j-i)!}v_j=0
\quad(0\le i<m_\alpha).
\tag{2.2}
\]

再加 $\theta^4U_2=0$：$\alpha\ne0$ 时要求每个 $(v_j)_2=0$；$\alpha=0$ 时只要求 $j\ge4$ 的 $(v_j)_2=0$。精确 RREF 得：

| $\alpha$ | $m_\alpha$ | 未知量 | 约束秩 | 零输出维数 |
|---|---:|---:|---:|---:|
| $1$ | 2 | 6 | 6 | 0 |
| $0$ | 12 | 36 | 20 | 16 |
| $-1$ | 5 | 15 | 10 | 5 |
| $-3/4$ | 1 | 3 | 1 | 2 |
| $-5/4$ | 1 | 3 | 1 | 2 |
| 合计 |  |  |  | **25** |

moment-invisible-euler-basis.json 保存全部有理基。每个自由列取 1，精确回代以后再次乘原约束矩阵核验为零。不同指数的有限对数幂族独立，相同指数内由系数向量基独立，所以这些确为 25 个独立原系统解。整个标量 observable module 至多为 38 维。

## 3. 38 维的严格下界

在普通点 $z_0=7$，设 $A_h(7+x)=\sum A_jx^j$，基本矩阵 $\mathcal Y(7+x)=\sum Y_nx^n$、$Y_0=I$。精确递推为

\[
(n+1)Y_{n+1}=\sum_{j=0}^n A_jY_{n-j}.
\tag{3.1}
\]

观测第 $n$ 行为 $e_{12}^tY_n$。在好素数 $p=1009$ 下，取行 $0,\ldots,37$ 和列

\[
\begin{gathered}
0,3,6,9,12,15,18,19,21,22,24,25,27,28,30,31,32,33,34,35,\\
36,37,38,39,40,41,42,43,44,45,46,47,48,49,51,54,57,60 .
\end{gathered}
\]

所得 $38\times38$ 子式的行列式严格为 $1\bmod1009$。所有使用的原点特化分母和 $n!$ 都为单位。证书保存在 moment-observability-1009-7-64.json。

若存在阶数不超过 37 的共同有理微分关系，这些观测行作为 $\mathbb Q(z)$ 上的行向量必相关，所有对应有理子式恒零。非零有限域特化否定该可能性，故阶数至少38。另一个算术复核在 $p=1013,z_0=11$ 的同一子式上给出 $1011\bmod1013$。结合第2节：

\[
\boxed{\operatorname{ord}_{\min}(\text{原 ambient homogeneous scalar family})=38.}
\tag{3.2}
\]

## 4. 常数有理商，不增加极点

第2节各系数核在 $D=d/d(\log z)$ 下保持不变；$P(\alpha+D)$ 和输出条件均与 $D$ 交换。因此 $z^\alpha\exp((\log z)D)$ 只改变核内基。将完整 $\theta$-jet 在 $\log z=0$ 求值：

\[
(\theta^jU)_c=\sum_{h=0}^{\min(j,m_\alpha-1)}
\binom jh\alpha^{j-h}(v_h)_c
\tag{4.1}
\]

给25个常数有理列，组成秩25矩阵 $N$，在每个普通点张成整个不可观测纤维。

由 $N^t$ 的 RREF 构造常数 $L$，使 $\ker L=\operatorname{im}N$；选自由坐标给常数右逆 $R$，则 $LR=I_{38}$。置 $A_{38}=LA_hR$，程序在清分母后的每个多项式系数上精确核验

\[
\boxed{LA_h=A_{38}L,\qquad e_{12}^t=e_0^tL.}
\tag{4.2}
\]

所以新第一坐标就是 $\theta^4U_2$。投影、右逆、连接的全部精确条目保存在 moment-38-quotient.json。其共同分母仍为

\[
z(1-385277200z+707092545536z^2-17592186044416z^3).
\tag{4.3}
\]

故有限处只有0和三个原saddle；无穷远仍为Fuchsian。这里没有通过高阶scalar消元引入新apparent poles。

## 5. 纯半部 paired source 的 56 维相容商

在已建立的强迫系统

\[
\begin{pmatrix}U\\Z\end{pmatrix}'=
\begin{pmatrix}A_h&B\\0&A_s\end{pmatrix}
\begin{pmatrix}U\\Z\end{pmatrix}
\]

中，$\{(n,0):n\in\operatorname{im}N\}$ 总是不变且输出为零。因此严格可取

\[
\begin{pmatrix}\widetilde U\\Z\end{pmatrix}'=
\begin{pmatrix}A_{38}&LB\\0&A_s\end{pmatrix}
\begin{pmatrix}\widetilde U\\Z\end{pmatrix},\qquad \widetilde U=LU.
\tag{5.1}
\]

canonical-paired-source-reduction.md §§5–7 的81维实现只针对 $E_{16}$ 纯半部、zero value-source、反射配对 $T_2=rT_1$。实际 forcing 的9层Euler链，经Bézout恒等式精确去掉5层，剩14阶source加4层规范 $\theta^{-1}$。对这个 $63+14+4$ 对象，(5.1) 给 $38+14+4=56$ 维实现上界。

source 已有 rational gauges 可能提高0和1/16的极点阶；本稿常数 moment 商不额外增加任何极点。56尚未证明为最小阶，也不替代已经完成或正在运行的92/93维证书。

## 6. 重放

两个程序都只读取固定原JSON，使用精确有理数或有限域运算：

~~~bash
python route6-work/moment_euler_kernel.py
python route6-work/moment_observability_modp.py
~~~

前者恢复原矩阵算子、生成25维核、构造常数商并验证(4.2)；后者重放(3.1)及所列非零子式。

---

# 第 11 篇：原点共振与精确 Jordan 结构

独立原稿：route6-work/moment-origin-jordan.md。

# 原齐次矩系统的共振原点、精确 Jordan 型及最高层守恒障碍

2026-10-18。本文所有矩阵秩、核、系数恒等式均在有理数域精确计算。原点 monodromy 的 Jordan 型由真实 Frobenius 共振递推求出，没有用留数矩阵的 Jordan 型代替它。

## 1. 结论和对象范围

令 \(\theta=z\,d/dz\)。对原 Source 路线的 \(d=2\) dimensionless 齐次矩系统，固定标量输出为

\[
f=\theta^4U_2.
\]

原标量恢复中的固定负号及 \(M^4\) 因子不影响以下解空间、核或 monodromy 结论。原 63 维系统的全部标量像有精确维数 38，见 `moment-observable-order.md`。本稿证明：

| 解空间 | 原点特征值 1 的 Jordan 块 | 其他原点块 |
|---|---|---|
| 原 63 维矩系统 | \(17,14,12,5,5,2,2\)，合计 57 | \(i\) 和 \(-i\)，各 3 维、半单 |
| 全部 38 维可观测标量像 | \(14,9,6,5,2\)，合计 36 | \(i,-i\)，各 1 维 |

38 维空间中最大 14 阶块的顶层像，是原有理 Taylor 周期的一条线。但是其顶层对偶函数恰由一个**全局一次多项式水平行**表示。因此，它在每个齐次 saddle 变分及其全部 monodromy 轨道上恒为零。特别地，在这一最高层继续做数值非零测试必定失败。

真正由 saddle 生成的空间在 `moment-saddle-generated-module.md` 中证明恰为 23 维，原点块为 \(12,6,4\) 加一个 \(i\)。这个进一步结论不与上表的 38 维 ambient 结论混淆。

## 2. 固定原矩阵算子

输入是仓库文件

`research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json`

的前 63 维块。状态为

\[
Y=(U_2,U_3,U_4,\theta U_2,\ldots,\theta^{20}U_4)^t.
\]

从原连接逐系数恢复，并对共同分母清除后的完整多项式恒等式核验，得到

\[
\mathcal LU=\{Q_*(\theta)I-zP(\theta)\}U=0,
\qquad
Q_*(X)=\frac{(X-1)^2X^{12}(X+1)^5(4X+3)(4X+5)}{16}.
\tag{2.1}
\]

\(P\) 为 \(3\times3\) 的 21 次矩阵多项式，全部系数见 `moment-P-polynomial.json`。其行列式为

\[
\begin{aligned}
\det P(X)={}&256X^{18}(X+1)^{17}(X+2)^2(2X+1)^2(2X+3)^{14}\\
&\quad\cdot(4X+3)^3(4X+5)^3(4X+7)^2(4X+9)^2.
\end{aligned}
\tag{2.2}
\]

这是完整精确因式分解，保存在 `moment-P-determinant.json`。特别地，\(P(n)\) 在每个正整数 \(n\ge1\) 可逆。

既有常数有理投影 \(L_\theta:\mathbb Q^{63}\to\mathbb Q^{38}\) 给出

\[
\theta Y_{38}=\frac{H(z)}{d(z)}Y_{38},
\qquad H(z)=\sum_{j=0}^3H_jz^j,
\tag{2.3}
\]

\[
d(z)=1-385277200z+707092545536z^2-17592186044416z^3.
\tag{2.4}
\]

第一坐标为 \(f\)。投影、右逆、\(H_j\) 全在 `moment-38-quotient.json`。本文用于原点自由参数的 \(L_{36}\) 与这个状态投影 \(L_\theta\) 是两个不同矩阵。

## 3. 三个共振系数决定整个整数指数类

令 \(t=\log z\)，全部对数多项式采用 \(t^j/j!\) 基，故 \(D=d/dt\) 就是系数左移。写

\[
U(z)=\sum_{n=-1}^{\infty}z^nU_n(t).
\]

代入 (2.1) 得真实递推

\[
Q_*(n+D)U_n=P(n-1+D)U_{n-1},\qquad U_{-2}=0.
\tag{3.1}
\]

只有 \(n=-1,0,1\) 共振。若

\[
Q_*(n+D)=D^m q_n(D),\qquad q_n(0)\ne0,
\]

先在有限对数多项式空间上求 \(q_n(D)^{-1}\)，再积分 \(m\) 次并把最低 \(m\) 个系数置零，得到唯一规范特解；最低 \(m\) 个系数另作自由变量。具体为：

| \(n\) | 共振重数 \(m\) | 自由系数 | 数量 |
|---|---:|---|---:|
| \(-1\) | 5 | \([t^j/j!]U_{-1}\)，\(0\le j<5\) | 15 |
| 0 | 12 | \([t^j/j!]U_0\)，\(0\le j<12\) | 36 |
| 1 | 2 | \([t^j/j!]U_1\)，\(0\le j<2\) | 6 |

所以整数指数类有 57 个独立参数。程序保留 \(0\le j\le18\) 的对数系数，足够容纳三次连续共振；实际求出的最高次数为 16。

对 \(n\ge2\)，\(Q_*(n+D)\) 在这个有限对数空间上可逆，(3.1) 唯一给出其余系数。因为 \(P,Q_*\) 同为 21 次，且它们的第 \(h\) 个移位导数系数为 \(O(n^{21-h})\)，这些有限维递推算子的范数在大 \(n\) 一致有界。因此 \(\|U_n\|\le C^n\)；得到的有限对数 Frobenius 级数在某个穿孔圆盘收敛。有限参数计算确实描述解析局部解，而非仅形式候选。

`moment_origin_jordan.py` 保存三个 \(3\times57\) 系数矩阵族 \(V_{-1,j},V_{0,j},V_{1,j}\)。它逐系数核验 (3.1) 的三个共振等式。令 \(N_{57}\) 为 \(D\) 在规范自由参数上的作用，则再次完整核验

\[
V_{n,j}N_{57}=V_{n,j+1}
\quad(n=-1,0,1),
\tag{3.2}
\]

越界系数视为零。唯一尾递推保证 (3.2) 对全解成立。因此原点 monodromy 在该类上为

\[
M_0=\exp(2\pi iN_{57}).
\tag{3.3}
\]

这一步显式包含共振造成的跨指数耦合。

## 4. 消去零输出核后的实际 Jordan 型

`moment-invisible-euler-basis.json` 中的 25 维零输出核，有 21 维位于整数指数类：指数 0 的 16 维和指数 \(-1\) 的 5 维。将它们写入上述 57 参数，得到秩 21 的矩阵 \(K\)。精确 RREF 构造

\[
L_{36}K=0,\quad L_{36}R_{36}=I_{36},
\qquad N_{36}=L_{36}N_{57}R_{36},
\tag{4.1}
\]

并核验

\[
L_{36}N_{57}=N_{36}L_{36}.
\tag{4.2}
\]

幂秩给出完整 Jordan 型。\(N_{36}^k\) 的秩，按 \(k=0,\ldots,14\) 为

\[
36,31,26,22,18,14,11,9,7,5,4,3,2,1,0.
\tag{4.3}
\]

由

\[
\#\{\text{大小恰为 }k\text{ 的块}\}
=r_{k-1}-2r_k+r_{k+1}
\]

得到 \(14,9,6,5,2\)。对 \(N_{57}\) 同算得到 \(17,14,12,5,5,2,2\)。\(\exp(2\pi iN)-I\) 是 \(N\) 乘以可逆多项式，故 nilpotent 与 monodromy 的块大小相同。

另两个指数类分别为 \(-3/4\) 和 \(-5/4\)，互不同余且非共振，各有 3 个半单方向。各自两个方向属于已知零输出核，故可观测空间各剩一个，特征值分别为 \(i\) 和 \(-i\)。

## 5. 顶层像的有理周期规范

在原 38 维空间中，\(N_{36}^{13}\) 秩为 1。定义

\[
b_0(z)=\frac{\bar b(z)}{29160}=z+O(z^2),
\tag{5.1}
\]

其中 \(\bar b=-\theta^4\sum_{k\ge1}V_{B,k}z^k\) 是 `b-algebraic-period.md` 固定的原齐次周期。对应本稿正号输出 \(\theta^4U_2\) 的 moment 代表为 \(U=-V_B/29160\)，其首项为

\[
U(z)=(1,4,16)^t z+O(z^2).
\tag{5.2}
\]

精确矩阵乘法显示，\(N_{36}^{13}\) 的每个像的 \(z^{-1}\)、\(z^0\) 系数及所有对数系数为零，\(z^1\) 系数沿 (5.2)。\(n\ge2\) 的唯一递推遂证明整个像为 \(\mathbb Cb_0\)，不限于有限个 Taylor 系数。

若自由参数按第 3 节表的次序排列，则

\[
N_{36}^{13}f=w(f)b_0,
\]

\[
w=-2721600\,u_{-1,3,2}
 +14515200\,u_{-1,4,2}
 +29160\,u_{0,11,0}.
\tag{5.3}
\]

这里最后一个下标 \(0,1,2\) 分别是 \(U_2,U_3,U_4\)，不另含阶乘。

## 6. 最高层对偶恰为全局一次多项式

令 \(Y_{38}\) 为 (2.3) 的状态。存在唯一满足本规范的多项式行

\[
\ell(z)=\ell_0+z\ell_1\in\mathbb Z[z]^{1\times38}
\]

使

\[
\ell(z)Y_{38}(z)=w(f),
\qquad
d(z)\theta\ell(z)+\ell(z)H(z)=0.
\tag{6.1}
\]

全部 76 个系数存于 `moment-top-adjoint.json`。例如 \(\ell_0\) 的非零下标和值为

\[
\begin{array}{c|rrrrrrrrrr}
j&8&11&14&17&20&23&26&29&32&35\\ \hline
(\ell_0)_j&29160&149688&246888&9720&-425736&-437400&-5832&246888&155520&31104.
\end{array}
\]

证书并非先算若干零 Taylor 系数再猜截断。`moment_top_adjoint.py` 对 (6.1) 的全部 \(z^0,\ldots,z^4\) 系数逐项核验为零；同时将 \(\ell Y_{38}\) 与第 3 节全部 57 个参数的常数及所有对数项配对，精确得到 (5.3)。因此高阶尾**恒等于零**。

设 \(T_i=I+h_i\ell_i\) 是任一原齐次 saddle 的非平凡 rank-one monodromy。全局单值水平行 \(\ell\) 在每条路径返回自身，故

\[
\ell(T_i-I)=0,\qquad \ell h_i=0.
\]

对任意 monodromy word \(g\) 同样有 \(\ell g h_i=0\)。结合 (5.3)：

\[
\boxed{N_{36}^{13}g h_i=0.}
\tag{6.2}
\]

用实际整数群代数表示，可写为

\[
\boxed{(M_0-I)^{13}(M_0^2+I)g h_i=0.}
\tag{6.3}
\]

因为在整数类上该算子等于 \(2(2\pi i)^{13}N_{36}^{13}\)，在 \(\pm i\) 类上为零。这条恒等式同时排除所有三鞍及其全部轨道的最高层非零，不是某条数值路径上的偶然抵消。

## 7. 显式常数和 pole：避免错误的多项式核结论

原系统确有非零常数 scalar。取 \(t=\log z\)，

\[
\begin{aligned}
U_2&=-\frac{31}{10}-\frac15t+\frac32\frac{t^2}{2!}
-\frac85\frac{t^3}{3!}+\frac{t^4}{4!},\\
U_3&=-\frac1{10}\frac{t^6}{6!},\qquad U_4=0.
\end{aligned}
\tag{7.1}
\]

完整代入 \(Q_*(D)U=P(D)U=0\)，且 \(\theta^4U_2=1\)。另有 \(U=z^{-1}e_1\)，因为 \(P(-1)e_1=0\)，其 scalar 为 \(z^{-1}\)。因此不能把 ambient scalar 的全纯多项式核称为零。

`homogeneous-entire-obstruction.md` 独立证明全部 Laurent 多项式 scalar 恰为 \(\mathbb C+\mathbb Cz^{-1}\)。随后 `moment-primal-elementary.md` 和 `moment-primal-radical.json` 进一步表明，常数线不在实际 saddle 模中，而该模的全部 elementary 子空间为

\[
\operatorname{span}_{\mathbb C}\{z^{-1},z^{-1}\log z,z^{-3/4}\}.
\tag{7.2}
\]

## 8. 证书和独立复核

主体重放程序是 `moment_origin_jordan.py`、`moment_top_adjoint.py`。它们只读取原精确矩阵和已核的零输出核，不使用数值 continuation。

| 文件 | 完整内容 |
|---|---|
| `moment-origin-jordan.json` | Jordan 型、幂秩、显式常数解、验证标志 |
| `moment-origin-jordan-certificate.json` | 57 参数三次共振系数、\(N_{57},L_{36},N_{36}\) 全部非零条目 |
| `moment-top-adjoint.json` | 全局 \(\ell_0+z\ell_1\)、顶层规范、全部多项式恒等式验证 |
| `moment-global-adjoint-audit.json` | 独立重算一次多项式/有限 Laurent 水平行及全部配对核验 |

这些结论不声称 monodromy 在所选有理 de Rham 坐标下本身是有理或整数矩阵。整数路径构造需要另外证明实际群代数可达性；相关后续使用的是 (6.3) 这类具有整数系数的真实 monodromy 多项式。

---

# 第 12 篇：全局守恒行的独立核验

**时序与范围说明。** 本篇给出几个明确全局守恒行及其核；完整鞍点循环空间由下一篇的全部伴随族分类确定。

独立原稿：route6-work/moment-global-adjoint-audit.md。

# 原 moment 核心的全局伴随守恒行：独立精确审查

2026-10-18。本文独立读取原 38 维常数商及有限 Frobenius 证书，直接在有理数上验算；不导入会重写输入的构造程序，不修改已冻结的运输材料。

**结论。** 原点最高 \(\log^{13}\) 系数对应一条一次多项式全局水平行。它严格消去每一个齐次 saddle 变分及其全部 monodromy 轨道，因此不能再把该系数非零作为数值认证目标。此外，一次多项式水平行共有两维；允许 \(z^{-1},1,z\) 后共有三维。它们给出实际 saddle 循环模的一个更小、已认证的上界。

## 1. 同一个 38 维实际连接

原状态是已经逐系数验证的常数商 \(Y_{38}=LY_{63}\)，满足

\[
\theta Y_{38}=\frac{H(z)}{d(z)}Y_{38},\qquad
H(z)=\sum_{j=0}^3H_jz^j,
\]

\[
d(z)=1-385277200z+707092545536z^2
-17592186044416z^3.
\]

这里 \(\theta=z\,d/dz\)。矩阵和常数商来自
`moment-38-quotient.json`；第一坐标是 \(\theta^4U_2\)。乘原非零尺度 \(-M^4\) 不改变本文任何零性、核或 Jordan 块结论。

对行函数 \(\ell(z)\)，精确伴随方程为

\[
\boxed{d(z)\theta\ell(z)+\ell(z)H(z)=0.}
\tag{1.1}
\]

它保证每一个水平解的配对 \(\ell(z)Y(z)\) 是常数。若 \(\ell\) 是全局单值的有理行，这个常数泛函在所有实际 monodromy 下不变。

## 2. 最高对数行的完整多项式核验

`moment-top-adjoint.json` 给出的 \(\ell(z)=\ell_0+z\ell_1\) 已由独立程序在 (1.1) 的全部次数 \(0,1,2,3,4\) 上核验。这里没有从两个 Taylor 系数符合推断全局恒等式。

同时，利用原点 \(z^{-1},z^0,z^1\) 三组有限 factorial-log 系数，独立重建完整 \(\theta\)-jet、左乘常数 \(L\)，得到该行对原 57 个整数 Frobenius 自由参数的配对：

\[
\boxed{
w=-2721600\,u_{-1,3,2}
+14515200\,u_{-1,4,2}
+29160\,u_{0,11,0}.
}
\tag{2.1}
\]

下标依次为 \(z\) 指数、\((\log z)^j/j!\) 的次数及从零起的 moment 分量；即证书自由坐标 \(11,14,48\)。常数项恰为 (2.1)，所有非零对数项的系数均精确为零。

在整数 observable 主空间的 36 维坐标中，(2.1) 恰等于 \(N_{36}^{13}\) 的第 30 行。独立验算有

\[
\operatorname{rank}N_{36}^{13}=1,\qquad N_{36}^{14}=0.
\]

所以该行确实抽取唯一最长块的最高对数系数，而不是另一条无关守恒行。

## 3. 为什么全部 saddle 轨道的最高系数必为零

设 \(\mathcal L(v)\) 是 (1.1) 给出的常数配对。因为 \(\ell(z)\) 为单值有理行，对任意实际 monodromy \(\rho(g)\) 都有

\[
\mathcal L\rho(g)=\mathcal L.
\]

原 saddle 作用为 \(T_i-I=h_i\ell_i\)，且这项变分非零。因此

\[
0=\mathcal L(T_i-I)=\mathcal L(h_i)\ell_i
\quad\Longrightarrow\quad \mathcal L(h_i)=0.
\]

再由全局不变性，

\[
\boxed{\mathcal L\bigl(\rho(g)h_i\bigr)=0
\quad\text{对所有 }g,i.}
\tag{3.1}
\]

这排除了任何针对 \(h_B\) 的最高 \(\log^{13}\) 非零认证；增加数值精度或更换实际路径都不会改变 (3.1)。已有 Source/B 配对的非零证书仍成立，因为它测量的是另一条泛函。

单独限制到 (2.1) 的核以后，整数主空间的 Jordan 块精确变为

\[
\boxed{[13,9,6,5,2].}
\]

独立程序直接构造核的有理基、限制 \(N_{36}\)，再由全部幂的秩计算这些块；没有只根据维数猜测。

## 4. 所有低次有理水平行的完整搜索

对固定次数范围 \(a\le r\le b\)，写
\(\ell(z)=\sum_{r=a}^b z^r\ell_r\)。把 (1.1) 在全部次数上展开，即有限有理线性方程

\[
\sum_{r=a}^b\ell_r\bigl(H_{k-r}+r d_{k-r}I\bigr)=0
\quad(a\le k\le b+3),
\]

范围外的系数取零。程序求其完整核，并将每一条行重新代入全部系数恒等式。结果为：

| 允许的 \(z\) 次数 | 全局水平行维数 | 整数主空间共同核的 Jordan 块 |
|---|---:|---|
| \(0,1\) | 2 | \([13,9,5,5,2]\) |
| \(-1,0,1\) | 3 | \([13,9,5,5,1]\) |

全部基行的非零条目和对应原点参数行都保存在 JSON 中。每一条行均核验其原点常数配对、全部 log 系数为零以及向 36 维 observable 坐标的准确下降。

单值水平行消去原点 \(i,-i\) 两条特征线，故这两条线仍在共同核中。最后一行给出的完整共同核维数为

\[
13+9+5+5+1+1+1=35.
\]

每一个实际 saddle 循环模都包含于该 35 维空间。这只是上界：更一般的 Euler-log 伴随族及其全局保持的子空间可能给出进一步约束；本文没有把共同核等同于 \(h_B\) 的真实循环模。

## 5. 可复核材料与边界

`moment_global_adjoint_audit.py` 只依赖 `python-flint` 和标准库；运行后生成 `moment-global-adjoint-audit.json`。后者记录全部输入 SHA-256、脚本 SHA-256、完整核基和 Jordan 幂秩。

本次没有启动新的数值运输，也没有重跑原 299 段路径。原冻结区间证书及其清单均保持不变。下一项非零认证应在这些全局约束之后选定实际可达的行；不能再次把已被 (3.1) 消去的 ambient 坐标当作候选。

---

# 第 13 篇：精确23维鞍点循环模块

独立原稿：route6-work/moment-saddle-generated-module.md。

# 原齐次 saddle 模的精确 23 维、单鞍循环性及三维 elementary 核

2026-10-18。本文接续 `moment-origin-jordan.md`。结论适用于原 \(d=2\) dimensionless 齐次 moment 系统；不把其他 \(d\) 或整个非齐次 source 系统的维数视为相同。

## 1. 主定理

令 \(V\) 为原 38 维可观测标量解空间，\(\Gamma\) 为由原点和三个 saddle 的实际 monodromy 生成的群。三个 saddle 点记为 \(r_i\)，局部 rank-one 变分写作

\[
T_i-I=h_i\ell_i\ne0.
\]

定义全部 saddle 生成空间

\[
C=\sum_i\operatorname{span}_{\mathbb C}\{\rho(g)h_i:g\in\Gamma\}.
\tag{1.1}
\]

则有：

\[
\boxed{\dim C=23.}
\tag{1.2}
\]

其原点 monodromy 的整数指数部分为 22 维，Jordan 块恰为

\[
\boxed{12,6,4,}
\tag{1.3}
\]

另有一个半单特征值 \(i\)；没有 \(-i\) 部分。更强地，每个单独 saddle image 都循环生成这个相同空间：

\[
\boxed{C_i:=\operatorname{span}_{\mathbb C}\rho(\Gamma)h_i=C\quad\text{对全部 }i.}
\tag{1.4}
\]

记原有理周期 \(b_0=\bar b/29160=z+O(z^2)\)。整数群代数算子

\[
P_0=(M_0-I)^{11}(M_0^2+I)
\tag{1.5}
\]

在 \(C\) 上秩为 1，且

\[
\operatorname{im}(P_0|_C)=\mathbb Cb_0.
\tag{1.6}
\]

\(C\) 内在全部 saddles 单值的最大 \(\Gamma\)-不变子空间为

\[
J=\operatorname{span}_{\mathbb C}\{z^{-1},z^{-1}\log z,z^{-3/4}\}.
\tag{1.7}
\]

因此 \(\dim J=3\)，\(C/J\) 为 20 维，原点块恰为 \(12,6,2\)，原点固定维数为 3。整数 Euler 算子

\[
D=(\theta+1)^2(4\theta+3)
\tag{1.8}
\]

在 \(C\) 上的核恰为 \(J\)。这些是实际复解析 monodromy 模的结论；它们本身不把 \(C\) 的全部连接值改成代数数。

## 2. 为什么求完整伴随 elementary 族可以精确求出 \(C\)

记 \(C^\perp\subset V^*\) 为对偶解空间中的湮灭子。由 (1.1)，它是所有 saddle 在其整个群轨道上作用平凡的最大对偶子模。

在原 63 维连接上，每个 saddle 的实际留数秩为 1、非零特征值为 \(-14\)。38 维常数商的相应留数仍为秩 1、迹 \(-14\)。所以伴随连接在该点的指数只有 0 和 \(+14\)。一个单值的伴随局部解不能有负 Laurent 首项，因为把负首项代入 Fuchsian 方程，会要求负整数是留数特征值。因而它在那里全纯。

于是 \(C^\perp\) 的每个解只可在 0 和 \(\infty\) 分支。在原点把有限 monodromy 的幂和有限对数多项式显式提出，剩余系数在 \(\mathbb C^*\) 单值；所有 finite saddles 均已可去。正则奇异性又给两端多项式增长。因此这些系数是 Laurent 多项式。这个论证将 \(C^\perp\) **完整地**归入一个有限 Laurent-log ansatz，并不只产生一个可能不满的子族。

实际指数给出精确搜索范围。原点伴随最低整数指数为 \(-1\)，分数类最低指数为 \(3/4,5/4\)。由 `moment-P-determinant.json` 的完整因式分解，原系统在 \(\infty\) 的增长指数最小为 \(-9/4\)，故伴随最大增长为 \(9/4\)。结合已证明的 38 维原点最大块 14，完整范围是：

| 类别 | 允许的 \(z\) 幂 | 最高 \(\log z\) 次数 |
|---|---|---:|
| 整数 | \(-1,0,1,2\) | 13 |
| \(3/4\bmod\mathbb Z\) | \(3/4,7/4\) | 0 |
| \(5/4\bmod\mathbb Z\) | \(5/4,9/4\) | 0 |

这里使用的是已知 Fuchsian \(\theta\)-frame 的实际端点指数。没有把 formal adjoint 的幂范围未经检查直接当作 first-order 伴随行的范围。

## 3. 完整 first-order ansatz 的有限线性代数

写原 38 维方程为

\[
\theta Y=H(z)Y/d(z),\qquad\deg H=\deg d=3.
\]

伴随行方程为

\[
d(z)\theta\ell+\ell H(z)=0.
\tag{3.1}
\]

对整数类，令

\[
\ell=\sum_{j=0}^{13}\ell_j(z)\frac{(\log z)^j}{j!},
\qquad
\ell_j(z)=\sum_{p=-1}^{2}z^p v_{p,j}.
\tag{3.2}
\]

每个 \(\ell_j\) 用 152 个系数表示。(3.1) 等价于

\[
A v_j+B v_{j+1}=0,
\tag{3.3}
\]

其中 \(A,B\) 为 \(266\times152\) 有理矩阵，\(B\) 是乘以 \(d(z)\) 的系数嵌入，满列秩。因 \(d(0)=1\)，先用最低四组幂系数逐项相除，得到强制的下一对数系数

\[
v_{j+1}=Nv_j.
\]

其余三组幂系数构成余数约束 \(Rv_j=0\)。令

\[
K_\infty=\bigcap_{m\ge0}\ker(RN^m).
\tag{3.4}
\]

在 152 维空间中，反复对约束空间加上其右乘 \(N\) 的像，精确 RREF 在秩 110 时稳定。因此 \(\dim K_\infty=42\)。有限对数条件还要求 \(N^{14}v_0=0\)，其交空间恰为 14 维，\(N\) 的块为

\[
9,2,2,1.
\tag{3.5}
\]

程序对每个选定基列和 \(0\le j<14\) 再次核验完整 (3.3)，包括末端 \(A N^{13}v_0=0\)。因此没有把有限阶截断当作全局解。

两个分数类的 ansatz 各有 76 个系数。直接求 (3.1) 的全部系数核，分别得维数 0 和 1。总之，完整伴随族维数为

\[
\dim C^\perp=14+0+1=15.
\tag{3.6}
\]

第 2 节已经证明穷尽性，故

\[
\dim C=38-15=23.
\]

脚本 `moment_full_adjoint.py` 保存完整系数基、对数作用和所有 primal 配对，文件为 `moment-full-adjoint.json` 与 `moment-full-adjoint-certificate.json`。JSON 中保留了计算与解析穷尽性分开的 scope；本节给出使其成为等号的完整理由。

## 4. 独立的 27 维 formal-adjoint 约束及交叉核验

对矩阵算子 \(\mathcal L=Q_*(\theta)I-zP(\theta)\)，相对于 \(dz/z\) 的 formal adjoint 是

\[
\mathcal L^*=Q_*(-\theta)I-zP(-\theta-1)^t.
\tag{4.1}
\]

对原 \(Q_*\) 根 \(\beta\) 及其重数 \(m\)，取

\[
V=z^{-\beta}\sum_{j=0}^{m-1}v_j\frac{(\log z)^j}{j!}.
\]

注意实际伴随指数是 \(-\beta\)。第一项自动为零；第二项为零等价于

\[
P(\beta-1-D)^t\sum_jv_jt^j/j!=0.
\tag{4.2}
\]

精确核维数如下：

| 原根 \(\beta\) | 实际伴随指数 | 维数 |
|---|---:|---:|
| 1 | \(-1\) | 4 |
| 0 | 0 | 17 |
| \(-1\) | 1 | 2 |
| \(-3/4\) | \(3/4\) | 2 |
| \(-5/4\) | \(5/4\) | 2 |
| 合计 | | 27 |

令 \(\mathcal L=\sum_{k=0}^{21}A_k(z)\theta^k\)。Lagrange concomitant 为

\[
\mathcal B(V,U)=\sum_{k=1}^{21}\sum_{j=0}^{k-1}
(-1)^j\bigl[\theta^j(A_k^tV)\bigr]^t\theta^{k-1-j}U,
\tag{4.3}
\]

满足

\[
\theta\mathcal B(V,U)=V^t\mathcal LU-(\mathcal L^*V)^tU.
\]

这把 27 个解送到原 63 维系统的水平伴随行。它们全在三个 saddles 普通；其整体在原点 monodromy 下保持。因此每个齐次 saddle 轨道都在其共同核。

这 27 行的 fiber 秩为 27。它们在原 25 维零输出核上的限制秩为 12，故共同核的 38 维标量投影维数为

\[
(63-27)-(25-12)=23.
\tag{4.4}
\]

这先给一个严格的 23 维不变上容器。第 3 节完整 first-order ansatz 证明它已经等于 \(C\)。`moment_euler_container_audit.py` 另从反向 concomitant 递推重建全部行，独立核验 71,190 个有理多项式/对数系数恒等式，并与保存的 fiber 及原点配对逐项一致。

## 5. \(C\) 的原点作用及顶层实际周期

完整伴随族与 `moment-origin-jordan.md` 的 57 参数 Frobenius 解配对，先消去 21 维整数零输出核，得到一个 \(14\times36\) 满秩矩阵。其核给 \(C\) 的 22 维整数部分。精确基 \(Z\) 和矩阵 \(N_C\) 满足

\[
N_{36}Z=ZN_C.
\tag{5.1}
\]

\(N_C^k\) 的秩为

\[
22,19,16,13,10,8,6,5,4,3,2,1,0.
\tag{5.2}
\]

因此块为 \(12,6,4\)。分数配对表明只剩原指数 \(-3/4\) 的一个方向，即 \(M_0\) 特征值 \(i\)。

`moment_primal_radical.py` 另对顶层做完整规范核验。取 \(N_C^{11}\) 的一个非零列并提升回 57 个原 moment 参数，得到：

\[
U_{-1}=U_0=0,\qquad
U_1=\frac{31973940}{869}(1,4,16)^t,
\tag{5.3}
\]

全部对数系数为零。唯一尾递推将此精确识别为 \((31973940/869)b_0\)。所以

\[
\operatorname{rank}N_C^{11}=1,
\quad\operatorname{im}N_C^{11}=\mathbb Cb_0,
\quad N_C^{12}=0.
\tag{5.4}
\]

在整数类上，(1.5) 等于 \(2(2\pi i)^{11}N_C^{11}\)；在 \(i\) 类上为零。这证明 (1.6)。常数系数 \((2\pi i)^{11}\) 仅用于识别同一像，实际路径算子 (1.5) 的系数仍全为整数。

完整 witness 存于 `moment-primal-radical-certificate.json` 的 `top_N11_input_column`、`top_N11_output_in_saddle22`、`top_N11_output_in_parameters57`、`top_N11_scale`。这不是根据若干近零数值推断循环性。

## 6. 局部代数规范与最小标量算子的下降

本节只对归一化局部形式 germ 使用 Galois 作用，不对延拓路径或连接周期任意施加 Galois。

设 \(K_i=\mathbb Q(r_i)\)，局部坐标 \(t_i=1-z/r_i\)。原连接系数在 \(K_i\)，留数 rank 1、非零特征值 \(-14\)。从该特征向量开始的 Laurent-Frobenius 递推和共振计算均为 \(K_i\) 上线性代数。共振产生非零 log 系数，其解析部分张成唯一 monodromy image line。原 scalar 的首项为固定非零代数倍 \(t_i^2\)；将这个系数归一为 1 后得到

\[
h_i^{\mathrm{loc}}\in t_i^2K_i[[t_i]].
\tag{6.1}
\]

\(2\pi i\) 可全部放入行 \(\ell_i\)，不必放入归一化的 \(h_i^{\mathrm{loc}}\)。这一局部下降只用实际 Fuchsian 共振和原 scalar 非零首项，不依赖 torus 周期的全局交数。

下面证明 \(C_i\) 的维数等于 \(h_i\) 的最小有理 scalar 微分阶数。取 \(C_i\) 的函数基 \(f_1,\ldots,f_s\)，用 Wronskian 构造首一阶数 \(s\) 的共同湮灭算子。解析延拓把基乘以常数可逆矩阵，因此 Wronskian 及替换一行所得的各个行列式同乘其行列式；算子系数单值。

还需要端点有理性，而不只是单值性。局部每个行列式均为正则奇异解及其有限导数的有限乘积和，具有中等增长；其局部 monodromy 是同一个标量 character。提出相应 \(t^\rho\) 后成为单值中等增长函数，故为亚纯函数。分子与分母的比值遂在每个 puncture 亚纯。普通点只可能有 Wronskian 零点造成的极点。因此算子系数为 \(\mathbb P^1\) 上的亚纯函数，即属于 \(\mathbb C(z)\)。

反过来，任何 \(\mathbb C(z)\) 上湮灭 \(h_i\) 的算子都湮灭它的全部解析延拓，故阶数至少 \(s\)。于是存在唯一首一最小算子

\[
L_i\in\mathbb C(z)[\partial_z],\qquad
\operatorname{ord}L_i=\dim C_i.
\tag{6.2}
\]

由 (6.1)，对每个 \(\sigma\in\operatorname{Aut}(\mathbb C/K_i)\)，\(\sigma(L_i)\) 仍首一、同阶并湮灭同一个形式 germ。唯一性给 \(\sigma(L_i)=L_i\)，故

\[
L_i\in K_i(z)[\partial_z].
\tag{6.3}
\]

三个 saddle 点是同一个不可约有理三次多项式的根。对三个 \(K_i\) 的嵌入，归一化局部 germ 互为共轭，因此三个 \(L_i\) 互为共轭，并有

\[
\dim C_i=\dim C_j.
\tag{6.4}
\]

## 7. 从顶层 \(b_0\) 推出每个单 saddle 都循环生成 23 维

由于 \(C=\sum C_i\)，(1.6) 非零且每个 \(C_i\) 在整数群代数下稳定，至少有一个 \(C_i\) 包含 \(b_0\)。等价地，该 \(L_i\) 湮灭 \(b_0\)。

而 \(b_0\in\mathbb Q[[z]]\)。所以 \(L_i b_0=0\) 是一个系数域中的形式恒等式，对 (6.3) 施加各嵌入仍成立。三个 \(L_j\) 都湮灭 \(b_0\)，故

\[
b_0\in C_j\quad\text{对全部 }j.
\tag{7.1}
\]

原 B saddle 的已有非零坏支结论给

\[
\ell_B(b_0)\ne0.
\tag{7.2}
\]

因此 \((T_B-I)b_0\) 是 \(h_B\) 的非零倍数。每个 \(C_j\) 包含 \(h_B\)，继而包含 \(C_B\)。结合 (6.4) 的等维，得到

\[
C_B=C_j\quad\text{对全部 }j,
\qquad C=C_B,
\]

完成 (1.4)。这里 (7.2) 使用的是原齐次周期本身的 B 非零首项/原 target-observability 结论；已认证的 source probe 非零并不替代这一输入。

## 8. 三维 elementary 子模和实际 20 维商

由 (1.4)，\(C\) 的任意真 \(\Gamma\)-不变子空间 \(W\) 必被三个 \(T_i\) 全部固定。否则某个 \((T_i-I)W\ne0\)，其像就是 \(\mathbb Ch_i\)，从而 \(W\) 包含 \(C_i=C\)，矛盾。

全部 saddles 单值的 primal 解，在该处确实全纯：原 63 维留数的负特征值为 \(-14\)，但其普通解空间维数 62，正好等于非平凡 rank-one monodromy 的固定空间维数；递推 \(nI-R_i\) 对 \(n\ge1\) 可逆，故这 62 维固定空间就是全纯空间。常数可观测商继承相同结论。去掉 0 的有限幂和对数后，再由两端正则奇异性得到 elementary Laurent-log 分类。

完整分类见根端独立稿 `moment-primal-elementary.md`。本稿的独立精确检查为：在第 3 节所用 57 参数 Frobenius 递推中，要求 \(U_1=0\)。此时 \(P(D)U_0=0\)，全尾也自动为零。有限 Laurent-log full 解族维数 28，标量像维数 7。将其与 (5.1) 的 22 维整数空间求交，得二维，规范标量基恰为

\[
z^{-1},\quad z^{-1}\log z.
\tag{8.1}
\]

原指数 \(-3/4\) 的纯 Euler 解另给 \(z^{-3/4}\)；\(-5/4\) 不在 \(C\)。这证明 (1.7)。`moment_primal_radical.py` 对有限递推、交空间、实际 scalar 及 Euler 算子逐项核验。

在 \(C/J\) 上，整数幂秩为

\[
20,17,14,12,10,8,6,5,4,3,2,1,0,
\tag{8.2}
\]

故 Jordan 型为 \(12,6,2\)，固定维数为 3。商去整个 \(i\) 方向后没有分数原点特征值。算子 (1.8) 的标量解核在任意穿孔单连通域正好是 (1.7)，所以在 \(C\) 上无其他核。

这为实际整数群代数构造提供一个确定的 20 维非退化候选商。把复数余子式系数变成可实现的整数 words，仍须使用单独证明的 rank-one 乘积/系数环机制，不能从“固定维数为 3”直接选复系数线性组合并称为整数路径。

## 9. 文件、验证范围和研究接口

| 文件 | 用途 |
|---|---|
| `moment_full_adjoint.py` | 完整 first-order Laurent-log ansatz、稳定核和精确配对 |
| `moment-full-adjoint-certificate.json` | 14 个整数伴随基、分数伴随基、\(Z,N_C\) 全部条目 |
| `moment_adjoint_euler.py` | 独立 27 维 formal-adjoint / concomitant 构造 |
| `moment_euler_container_audit.py` | 71,190 项独立反向递推与原连接恒等式核验 |
| `moment_primal_radical.py` | 顶 \(N_C^{11}\) 的原 \(b_0\) 规范、三维 elementary 交、20 维商 |
| `moment-primal-radical-certificate.json` | 顶层 57 参数 witness、规范 \(J\) 基及商作用 |

从 38 维 ambient 到 23 维单鞍循环模，再到 20 维 elementary 商，均为已证维数。它们减少了原点单值与实际整数路径问题的有限线性代数规模，并识别出应使用的固定整数 Euler 算子。本文没有由此声称已有 CDT 负预算：仍须对同一个算术初始 germ、各嵌入的共同合法映射、全部有限处以及解析能量给出同一份验收。

---

# 第 14 篇：单鞍点循环的最小算子下降复核

独立原稿：route6-work/homogeneous-saddle-generated-module.md。

# 三个 saddle 的生成空间与单一 B 像的完整循环性

2026-10-18。本稿只处理原参考 $d=2$ 的实际齐次标量模块；不把完整 source 的 ambient 维数用于原关系方向。它为下一步整数群代数构造提供一个确定的、与 $M,q$ 无关的 $23$ 维空间。

**结论。** 原 $38$ 维可观测齐次空间中，全部三个 saddle 像及其实际 monodromy 轨道生成的空间恰为 $23$ 维。任意一个规范 saddle 像已经循环生成同一个空间。原点 monodromy 在其中的整数 Jordan 块是 $12,6,4$，另有一个特征值 $i$ 的一维块。

前半结论由完整的正则奇点分类和有理线性代数证书给出；后半结论只对具有代数系数的最小微分算子作 Galois 下降。没有把任何超越的连接常数、周期值或原有理关系作 Galois 传递。

## 1. 原连接、规范像与定义

令 $H_{38}$ 为原 $63$ 维 moment 实现经固定标量输出得到的 $38$ 维可观测解空间。原 moment 方程及固定 $M$ 的输出为

\[
[Q_2(\theta-1)I_3-zP_2(\theta)]U=0,
\qquad f=-M^4\theta^4U_2,
\qquad \theta=z\frac d{dz}.
\]

这个连接在 $0$、三个实际 saddle 及 $\infty$ 正则奇异。$T_{16}$ 在齐次模块上恒等。固定共同基点和实际生成路径，写

\[
\Gamma=\langle B_0,T_B,T_1,T_2\rangle,
\qquad T_i=I+h_i\ell_i,
\qquad \ell_i(h_i)=0.
\tag{1.1}
\]

定义

\[
C_i=\operatorname{span}_{\mathbb C}
\{\rho(g)h_i:g\in\Gamma\},
\qquad H_{\rm sad}=C_B+C_1+C_2.
\tag{1.2}
\]

每个 $h_i$ 取原规范的实际标量像。若 $r_i$ 为该 saddle、$t_i=1-z/r_i$，则

\[
h_i(t_i)=-\frac{M^4}{2}t_i^2+O(t_i^3).
\tag{1.3}
\]

原 full closure 的 residue 满足 $R_i^2=-14R_i$。在 $38$ 维商上，直接的有理矩阵计算同样给出 residue 秩一、trace 为 $-14$。所以其局部指数为 $-14,0$，dual 指数为 $14,0$。这两个明确指数用于下节的全纯性，不引入未知的局部增长常数。

## 2. 全部 saddle 的消去子是一个完整的有限 Euler/log 族

设 $J^\vee=H_{\rm sad}^{\perp}\subset H_{38}^{\vee}$。对一个 dual 初值 $\lambda$，下列条件等价：

\[
\lambda\in J^\vee
\iff
\lambda\rho(g)h_i=0\quad\hbox{对全部 }g,i
\iff
\lambda\hbox{ 的全部实际继续在三个 saddle 无 monodromy}.
\tag{2.1}
\]

最后一个等价由实际秩一式 (1.1) 及其全部共轭给出。由于 dual 的 saddle 指数只有 $0,14$，其中局部单值的分支必为全纯：非零日志项不能单值，剩余整数幂均非负。因此这些 dual 解只有 $0,\infty$ 两个可能的分支端点。

**有限 Euler/log 分类。** 一个有限维正则奇点解族若在 $\mathbb C^*$ 的每个点均可填补，而其 monodromy 仅来自绕 $0$，则其每个分量是有限和

\[
\sum_{\alpha,n,j}c_{\alpha,n,j}
z^{\alpha+n}(\log z)^j.
\tag{2.2}
\]

证明如下。按原点 monodromy 的特征值及广义特征空间分解，分别除去相应的 $z^\alpha$ 和有限 unipotent 对数矩阵。剩余函数在 $\mathbb C^*$ 单值。正则奇点性在 $0,\infty$ 给出至多幂次增长；所以剩余函数在这两个点至多有极点，是 Laurent 多项式。最后把已除去的有限矩阵乘回，即得 (2.2)。这个论证也适用于一个解在原点循环产生的有限维族，不要求单个解原先就在原点单值。

原连接的端点指数进一步把 (2.2) 限为以下完整范围：

| 原点特征类 | 允许的 dual 幂 | 日志次数上界 |
| --- | --- | --- |
| $1$ | $-1,0,1,2$ | $13$ |
| $-i$ | $3/4,7/4$ | $0$ |
| $i$ | $5/4,9/4$ | $0$ |

这里 $0$ 端的界来自原 primal 指数 $1,0,-1,-3/4,-5/4$。$\infty$ 端的界来自原因式

\[
\begin{aligned}
\det P_2(x)={}&256x^{18}(x+1)^{17}(x+2)^2(2x+1)^2
(2x+3)^{14}\\
&\cdot(4x+3)^3(4x+5)^3(4x+7)^2(4x+9)^2,
\end{aligned}
\tag{2.3}
\]

故 dual 最大幂为 $9/4$。原 $38$ 维的最大原点整数 Jordan 块为 $14$，故日志次数至多 $13$；两个非整数块均为半单一维。使用原 $63$ 维实现时可取更宽的日志次数 $16$，但没有必要。

反过来，任何在这个有限范围内、严格满足原 dual 水平方程的行，显然在三个 saddle 全纯；其全部绕 $0$ 继续也仍是同类函数。因此它消去每个 $\rho(g)h_i$。于是这个有限 ansatz 的解空间**恰为** $J^\vee$，不只是它的一个已知子空间。

## 3. 精确计算闭合维数与 Jordan 结构

`moment_full_adjoint.py` 对原有理 $38$ 维连接逐项代入上表范围，清掉原共同多项式分母，进行精确有理线性代数。证书 `moment-full-adjoint-certificate.json` 保存全部系数基和与原 Frobenius 初值的配对。各等式均在有理数上检查为零。

结果为：整数类 dual 解维数 $14$；$3/4$ 类维数 $0$；$5/4$ 类维数 $1$。因此

\[
\boxed{\dim J^\vee=15,\qquad \dim H_{\rm sad}=38-15=23.}
\tag{3.1}
\]

这里的等号依赖第 2 节的完整分类，不能单凭找到 $15$ 个消去子便推出。

在 $H_{\rm sad}$ 上，原点的整数主空间维数为 $22$。其对数幂零算子的秩依次为

\[
22,19,16,13,10,8,6,5,4,3,2,1,0.
\]

所以整数 Jordan 块为 $12,6,4$，并且还保留一个 $i$ 特征值块。特别

\[
\boxed{\dim\ker(B_0-I)|_{H_{\rm sad}}=3.}
\tag{3.2}
\]

令

\[
\Pi=(B_0-I)^{11}(B_0^2+I).
\tag{3.3}
\]

其像是一维非零原点 Taylor 方向，恰是原有理周期解的直线 $\mathbb Cb_0$。这也已由原 Frobenius 的有限自由初值精确确定：证书的一条非零顶像在 $z^{-1},z^0$ 上全部为零，$z^1$ 上的三个 moment 初值是

\[
\frac{31973940}{869}(1,4,16),
\tag{3.4}
\]

其全部日志系数为零。原递推在后续阶唯一，故这与原 $b_0(z)=z+\cdots\in\mathbb Q[[z]]$ 是同一方向。以 $\log B_0$ 代替 $B_0-I$ 只改变该顶像的非零标量。

这与先前的 ambient 顶块严格不同。完整 $38$ 维的 $\log^{13}$ 顶投影被全局水平的一次多项式 dual 行消灭，对全部 saddle 轨道恒为零；这里是在已经正确限制的 $23$ 维空间中使用实际可达的 $\log^{11}$ 顶像。

## 4. 代数 saddle 芽的最小算子

令 $K_i=\mathbb Q(r_i)$。原连接在 $K_i(t_i)$ 上，且原 rank-one Frobenius/log 递推在 $K_i$ 上进行。把实际像按 (1.3) 的非零首项归一，得到

\[
h_i\in K_i[[t_i]].
\tag{4.1}
\]

这是局部像的代数性；$2\pi i$ 与全局连接常数仍属于相应的行 $\ell_i$，不据此声称 $\ell_i$ 在 $K_i$ 上。

三个 saddle 是同一个三次多项式

\[
1-385277200z+707092545536z^2-17592186044416z^3
\tag{4.2a}
\]

的根。它模 $3$ 化为 $1+2z+2z^2+2z^3$，在 $0,1,2$ 的值分别为 $1,1,2$，所以没有一次因子，是不可约三次式。Gauss 引理给出其在 $\mathbb Q$ 上不可约。

对任一把 $r_i$ 送到 $r_j$ 的代数闭包自同构，原递推及归一首项给出

\[
\sigma(h_i)=h_j
\tag{4.2}
\]

作为在各自局部坐标中的形式芽。此式不涉及选定 stem 上的超越连接值。

**引理 4.1。** $C_i$ 存在唯一最小首一标量微分算子 $L_i\in\mathbb C(z)[\partial_z]$，其全部局部解空间就是 $C_i$；而且

\[
L_i\in K_i(z)[\partial_z],\qquad
\operatorname{ord}L_i=\dim C_i.
\tag{4.3}
\]

**证明。** 取 $C_i$ 的一个基，用 Wronskian 构造首一的 $\dim C_i$ 阶算子。因为这个空间在全部 monodromy 下不变，分子、分母 Wronskian 在每次继续时都乘同一个行列式特征，故算子系数单值。

在每个正则奇点，Wronskian 及其替代分子具有有限的收敛 Frobenius 展开。它们只带同一个一维 monodromy 特征；因此其共同幂因子除去后没有日志，余下为 meromorphic 芽。于是系数之比在该点至多有极点；$\infty$ 同样成立。普通点的 Wronskian 零点只产生亚纯系数，所以全部系数是 Riemann 球面上的亚纯函数，即属于 $\mathbb C(z)$。

任何有理系数算子若杀掉 $h_i$，也杀掉它的全部 monodromy 继续，故其阶数至少为 $\dim C_i$。这证明了最小性、阶数等式和首一唯一性。

现在对 $\sigma\in\operatorname{Aut}(\mathbb C/K_i)$，系数形式恒等式 $L_i h_i=0$ 由 (4.1) 保持。$\sigma(L_i)$ 也是同阶首一湮灭算子，因此由唯一性等于 $L_i$。每个系数有理函数遂固定于所有这些自同构，属于 $K_i(z)$。证毕。

因此 (4.2) 给出

\[
\sigma(L_i)=L_j,
\qquad \dim C_i=\dim C_j.
\tag{4.4}
\]

## 5. 单一 saddle 已经循环生成全部 $23$ 维

**定理 5.1。** 对三个实际 saddle，均有

\[
\boxed{C_B=C_1=C_2=H_{\rm sad}.}
\tag{5.1}
\]

**证明。** 由 $H_{\rm sad}=\sum_iC_i$ 及 (3.3)，存在至少一个 $i$ 使 $\Pi C_i\ne0$。各 $C_i$ 对 $B_0$ 不变，所以 (3.4) 迫 $b_0\in C_i$，亦即 $L_i b_0=0$。

这里 $b_0\in\mathbb Q[[z]]$。对这条**代数系数形式微分恒等式**应用 (4.4)，得到 $L_jb_0=0$，故 $b_0\in C_j$ 对全部 $j$ 成立。没有把任何特殊周期值的关系作 Galois 传递。

原 B 行已知 $\ell_B(b_0)\ne0$。因此

\[
(T_B-I)b_0=h_B\ell_B(b_0)
\]

使 $h_B$ 属于 $b_0$ 的 monodromy 循环空间。由此

\[
C_B\subset C(b_0)\subset C_j
\]

对全部 $j$ 成立。另一方面 (4.4) 已给 $\dim C_j=\dim C_B$，故这些包含全是等号。最后结合 (3.1)，即得 (5.1)。证毕。

## 6. 后续整数实现所需的准确范围

定理 5.1 提供的是实际 monodromy 循环性。它本身没有把复线性核向量变成整数群代数向量，也不保证 $B$ 的轨道配对在整个 $23$ 维空间非退化。事实上其中存在全局 $z^{-1}$ 等初等方向，必须先处理配对根基。

`integer-holomorphic-return-synthesis.md` 使用原 $23$ 维空间中的完整 Euler/log 子模块、一个固定整数 Euler 微分算子，以及实际 rank-one 乘法 $N_BgN_B$，完成这个整数步骤。两份证明的责任分开：本稿不宣称从三条原点固定方向直接得到三条整数返回路径。

## 证书与原始依据

- `moment-full-adjoint.json`、`moment-full-adjoint-certificate.json`、`moment_full_adjoint.py`：完整有限 dual ansatz 及所有有理等式。
- `moment-origin-jordan.json`、`moment-origin-jordan-certificate.json`：原点 $38$ 维商及完整 Frobenius 自由初值。
- `moment-primal-radical.json`、`moment-primal-radical-certificate.json`：$23$ 维空间的顶像、原周期方向与后续初等商。
- `moment-P-determinant.json`：原因式 (2.3)。
- 原 `ACTUAL_FULL_SOURCE_CLOSURE.md` §6，特别 (6.2)–(6.3)：$R_i^2=-14R_i$、规范像及 Fuchsian 性。
- 原 `ACTUAL_PERIOD_ROW_AND_SOURCE_BLINDNESS_ZH.md`：规范 B 行和 $\ell_B(b_0)\ne0$。

本稿的全局量词由第 2、4、5 节的证明承担；精确有限计算只负责已显示的固定代数矩阵与初值。

---

# 第 15 篇：完整初等核与20维不可约商

独立原稿：route6-work/moment-primal-elementary.md。

# 实际齐次模块的完整初等核、三阶消去与 20 维不可约商

2026-10-18。本稿接续精确的 38 维可观测商、完整 dual Laurent-log 计算及三个实际鞍点生成空间的 23 维定理，把整数返回构造中造成配对退化的部分完全识别出来。

记原可观测齐次标量空间为 \(V_{\rm obs}\)，原点 monodromy 为 \(M_0\)，三个实际鞍点算子为
\[
T_i=I+h_i\ell_i,\qquad \ell_i(h_i)=0,\qquad h_i\ne0.
\]
令
\[
C=\operatorname{span}_{\mathbb C}\{\rho(g)h_i:g\in\Gamma,\ i=B,1,2\},
\quad \Gamma=\langle M_0,T_B,T_1,T_2\rangle.
\]
完整 adjoint 分类给出 \(\dim C=23\)，原点整数主空间有 Jordan 块 \(12,6,4\)，另有一条特征值 \(i\) 的线。代数最小算子下降进一步证明每个 \(h_i\) 单独生成 \(C\)。这些输入见 homogeneous-saddle-generated-module.md；不以未知周期关系的 Galois 稳定性为前提。

**确定结论。** 在这个真实循环模块内，最大鞍点平凡不变子空间恰为
\[
\boxed{J=\mathbb C z^{-1}\oplus\mathbb C z^{-1}\log z
\oplus\mathbb C z^{-3/4}.}\tag{1}
\]
固定整数 Euler 算子
\[
\boxed{D=(\theta+1)^2(4\theta+3),\qquad \theta=z\,d/dz}\tag{2}
\]
在 \(C\) 上的核恰为 \(J\)。其像 \(DC\) 是 20 维不可约实际 monodromy 模块，原点 Jordan 块恰为 \(12,6,2\)。它没有非零 Laurent 多项式，B 轨道配对在这个商上严格非退化。

## 1. 在实际鞍点，单值等价于全纯

这一步必须先证，因为 Fuchsian 系统有整数负指数时，一般的单值解仍可能有极点。

原 63 维状态在每个实际鞍点的留数 \(R_i\) 满足
\[
\operatorname{rank}R_i=1,\qquad R_i^2=-14R_i.
\tag{3}
\]
所以 \(\ker R_i\) 维数为 62，其余特征值为 \(-14\)。以局部坐标 \(t=0\) 写状态方程。每个 \(Y_0\in\ker R_i\) 都给唯一全纯形式解 \(Y(t)=\sum_{n\ge0}Y_nt^n\)：从 \(n=1\) 起，递推矩阵为 \(nI-R_i\)，其特征值 \(n,n+14\) 均非零。正则奇点收敛定理使这些形式解收敛。因此全纯状态子空间恰为 62 维。

真实鞍点 monodromy 已证非平凡且为秩一幺幂，故固定空间也恰为 62 维。全纯状态显然单值，两个子空间因而相等。例外 Frobenius 分支的高阶状态分量虽有极点，但它不是单值解。

25 维不可观测核全部由 Euler/log 芽组成，在非零鞍点局部全纯；常数有理投影后得到 37 维全纯可观测状态。可观测商的鞍点 monodromy 仍秩一，其固定空间也为 37 维。该表示对标量芽忠实，因而
\[
\boxed{\ell_i(f)=0
\iff T_if=f
\iff f\text{ 在该实际鞍点分支全纯}.}\tag{4}
\]
这也证明 (4) 在 \(C\) 的所有继续分支上成立。

## 2. 全局分类必须保持不变子空间这一量词

定义 \(\mathcal E\subset V_{\rm obs}\) 为最大的 \(\Gamma\)-不变子空间，使三个鞍点算子在其上全为恒等。等价地，其中每个标量的每一条实际继续分支在所有鞍点单值。只在一个基点检查三个行同时为零，不足以给这个全局性质。

由 (4)，\(\mathcal E\) 中所有继续分支在三个鞍点全纯，其 monodromy 只经过原点，因子化通过 \(\pi_1(\mathbb C^\times)\)。准幺幂性与正则奇点增长给出有限展开
\[
f(z)=\sum_{\alpha,j}z^\alpha(\log z)^j p_{\alpha,j}(z),
\qquad p_{\alpha,j}\in\mathbb C[z,z^{-1}],
\tag{5}
\]
指数 \(\alpha\) 为有理数。具体地，先取四次覆盖消去有限阶半单部分，再按原点 Jordan 分解提出有限对数多项式。剩余系数在 \(\mathbb C^\times\) 单值；在 \(0,\infty\) 的正则奇点增长使其至多有极点，所以是 Laurent 多项式。下降得到 (5)。

这一结论也可提升到原 63 维状态。若可观测 scalar 在某鞍点固定，则任意原状态提升的变分既在不可观测核，又在 \(\mathbb C h_i\)。\(h_i\) 的可见像非零，所以这个交为零，原状态本身固定。对所有继续分支重复，状态提升也只有 \(0,\infty\) 分支。因此它也有有限 Euler/log 展开，可以直接用原矩阵方程分类；没有假设任意有理商都自动具有初等提升。

## 3. 两端指数严格封闭有限搜索范围

原方程为
\[
\bigl[Q_*(\theta)I_3-zP(\theta)\bigr]U=0,\quad
Q_*(X)=\frac{(X-1)^2X^{12}(X+1)^5(4X+3)(4X+5)}{16}.
\tag{6}
\]
原点指数为 \(1,0,-1,-3/4,-5/4\)。整数主空间的真实最大 Jordan 块为 17；两个非整数指数与其它指数不共振，且半单。因此整数部分的日志次数至多 16，非整数部分没有日志。

无穷远的 \(\theta\) 指数由完整有理恒等式
\[
\begin{aligned}
\det P(k)={}&256k^{18}(k+1)^{17}(k+2)^2(2k+1)^2(2k+3)^{14}\\
&\quad\cdot(4k+3)^3(4k+5)^3(4k+7)^2(4k+9)^2
\end{aligned}\tag{7}
\]
给出，全部非正。因此整数 Laurent-log 解的幂支撑只能是 \(\{-1,0\}\)。也可直接看最大幂 \(N\)：最高方程为 \(P(N+\partial_t)v_N(t)=0\)。若 \(N\ge1\)，\(P(N)\) 可逆，且 \(\partial_t\) 幂零，迫使 \(v_N=0\)，矛盾。

非整数 \(-3/4\) 类只能出现 \(z^{-3/4}\)。\(-5/4\) 类的粗端点范围还允许 \(z^{-1/4}\)，但 \(-1/4\) 不是 (7) 的根，最高幂方程迫使该系数为零。因此非整数候选恰为
\[
z^{-3/4}v,\qquad z^{-5/4}w.
\tag{8}
\]
以下有限运算遂覆盖全部 \(\mathcal E\)，并非有限截断后的推测。

## 4. 完整递推与两份独立精确交空间证书

原点整数 Frobenius 解以 \(z^{-1},z^0,z^1\) 三个共振系数的 57 个自由参数表示，日志基为 \(t^j/j!\)。记已经精确验证的 \(3\times57\) 系数矩阵为 \(V_{-1,j},V_{0,j},V_{1,j}\)。由第 3 节，初等状态恰由
\[
\boxed{V_{1,j}v=0\quad\text{对所有 }j}\tag{9}
\]
给出。原递推随后给 \(P(\partial_t)V_0v=0\)，所有正幂尾部严格为零；程序也逐项再核这个终端恒等式。

约束 (9) 的核为 28 维。投影到实际可观测商后为 7 维，整数 Jordan 块为 \(5,2\)。对 (8)，直接核验
\[
P(-3/4)=P(-5/4)=0_{3\times3}.
\tag{10}
\]
每一类有三维原状态解，其中两维不可见，各留下一个标量方向。完整 \(\mathcal E\) 因而为 9 维。

与完整 adjoint 证书中的 \(C\) 精确相交，得到：

| 部分 | 原状态初等维数 | 可见初等维数 | 与 \(C\) 的交维数 |
|---|---:|---:|---:|
| 整数幂 \(-1,0\) | 28 | 7 | 2 |
| 幂 \(-3/4\) | 3 | 1 | 1 |
| 幂 \(-5/4\) | 3 | 1 | 0 |

整数交的实际标量基可取
\[
z^{-1},\qquad z^{-1}\log z.
\tag{11}
\]
根端独立 RREF 的第二基为 \(z^{-1}(\log z-4)\)，跨度相同。两份程序分别提升回原 57 参数和原方程核验，并非只比较维数。整数交的对数算子为
\[
N_J=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
\tag{12}
\]
非整数交恰为 \(\mathbb Cz^{-3/4}\)。结合前面的全局完备性，得到 (1)。

独立证据分别为：

- moment_primal_elementary.py、moment-primal-elementary.json、moment-primal-elementary-certificate.json：以完整 terminal 核投影，再用全 adjoint 行取交，保存每个实际 scalar 日志系数。
- moment_primal_radical.py、moment-primal-radical.json、moment-primal-radical-certificate.json：以两个子空间的联合矩阵取交，规范化为 (11)，另给 20 维商和最高 \(N^{11}\) 像的证书。

全部运算在 \(\mathbb Q\) 上进行；没有用浮点近似判定零或整数关系。

## 5. B 轨道配对退化核恰为这个初等子模块

每个实际 \(h_i\) 已知生成整个 \(C\)。故任何真不变子空间 \(W\subsetneq C\) 上，所有鞍点算子都必须平凡。否则
\[
(T_i-I)w=\ell_i(w)h_i\ne0
\]
使 \(h_i\in W\)，继而 \(W=C\)，矛盾。因此
\[
\boxed{W\subsetneq C,\quad W\text{ 不变}\quad\Longrightarrow\quad W\subset J.}\tag{13}
\]

令 B 轨道配对退化核为
\[
J_B=\bigcap_{g\in\Gamma}\ker(\ell_B\rho(g)|_C).
\tag{14}
\]
它是一个真不变子空间：B 行若在 \(C\) 上恒为零，就与原有理周期 \(b\in C\) 的非零 B 变分矛盾。所以 (13) 给 \(J_B\subset J\)。反之 \(J\) 上所有鞍点变分为零且 \(J\) 不变，故 \(J\subset J_B\)。于是
\[
\boxed{J_B=J.}\tag{15}
\]
这证明商配对非退化，同时保留原 23 维配对确有退化核这一事实。

## 6. 三阶整数消去与原点三条固定线

算子 \(D\) 的完整标量解核就是 (1)，所以
\[
\ker(D|_C)=J,\qquad DC\simeq C/J.
\tag{16}
\]
固定有理微分算子与实际继续交换。式 (13) 因而证明这个 20 维表示不可约。

商投影、右逆与对数矩阵的完整精确交织已保存。其幂秩为
\[
20,17,14,12,10,8,6,5,4,3,2,1,0,
\]
故原点结构恰为
\[
\boxed{12,\ 6,\ 2,\qquad \dim(DC)^{M_0}=3.}\tag{17}
\]
这三条固定线属于实际单鞍点循环商，已经不是 ambient 维数上界。

商中没有非零 Laurent 多项式。若 \(Df\) 为 Laurent 多项式，某个非零 Euler 多项式 \(A(\theta)\) 会将其消掉，于是 \(A(\theta)D(\theta)f=0\)。常系数方程在变量 \(\log z\) 中迫使 \(f\) 为有限 Euler/log 组合；由 \(f\in C\) 及 (1)，得 \(f\in J\)，所以 \(Df=0\)。同一证明也排除 \(DC\) 的所有非零 Euler/log 向量。

为把商中原点单值的返回差变为 Taylor 芽，可再使用
\[
\boxed{\overline D=(\theta+1)D=(\theta+1)^3(4\theta+3).}\tag{18}
\]
原标量整数幂下界为 \(-1\)，Euler 微分不改变幂；故先经 \(D\) 后单值的标量至多有一个简单极点。最后的 \(\theta+1\) 删除它。由于 \(DC\) 无非零 Laurent 多项式，该最后一步在 \(DC\) 上单射，保留固定空间的独立性。

对原算术 Taylor 输入 \(a(z)=\sum a_nz^n\)，有
\[
\boxed{[\overline Da]_n=(n+1)^3(4n+3)a_n.}\tag{19}
\]
乘数为整数，所以全部前缀分母理想不增加。这一结论只负责固定输出的有限处费用，并不声称 CDT 的全部条件已经成立。

每个 \(h_i\notin J\)，故 \(Dh_i\ne0\)；它也不会被最后的 \(\theta+1\) 杀掉，因为 \(DC\) 无非零 Laurent 多项式。因此
\[
\overline D(T_i-I)f=(\overline Dh_i)\ell_i(f),
\qquad \overline Dh_i\ne0,
\tag{20}
\]
保留全部实际鞍点坏系数的检测。

## 7. 对实际返回词及最终预算的作用

本稿完成了实际循环空间内的全部初等配对核及不增分母的输出分类。结合整数群代数 cofactor 和秩一 sandwich 恒等式，可把商中的原点固定向量实现为真实整数返回词；完整构造见 integer-holomorphic-return-synthesis.md。

非平凡返回在原点和 B 全纯，不会自动填满另两个鞍点。若同一 source-free 差在原点单值并在全部鞍点全纯，原 Laurent 多项式分类使它成为初等方向；在上述没有初等向量的商上只能为零。因此共同映射及 CDT 全部嵌入、有限处预算仍必须保留真实的其它分支。

---

# 第 16 篇：全部结构恒等式的独立审计

独立原稿：route6-work/moment-full-structure-audit.md。

# 完整伴随、单鞍循环与整数好返回的独立范围审计

2026-10-18。使用原参考 $d=2$ 的实际齐次 moment 方程、常数 $38\times63$ 可观测商和本轮精确证书。本文与 `moment_full_structure_audit.py` 是独立审计，不修改原构造文件、两路运输、冻结清单或旧交叉审计。

**审计结论。** 完整伴随有限搜索、实际单鞍 $23$ 维循环性、三维初等配对核，以及通过实际秩一乘法合成整数返回词，这四段逻辑均成立。因而这里确实从原有的上容器推进到实际循环空间，再推进到一个原点固定空间为三维的 $20$ 维非退化商。固定四阶 Euler 输出能够将所构造返回送到原点 Taylor 叶，并保持 B 行、非平凡性及原算术输入的全部分母上界。

这没有完成共同 holonomy 映射、所有嵌入上的解析预算或 CDT 的负不等式。下面所有维数都属于所明确指定的齐次 monodromy 空间，不能直接当成 CDT 算术函数包的秩。

## 1. 鞍点的“单值”在实际标量上确实等于全纯

在原 $63$ 维 first-order 状态中，三个非零 saddle 的留数分别满足

\[
\operatorname{rank}R_i=1,\qquad R_i^2=-14R_i.
\]

其全纯解由 $Y(0)\in\ker R_i$ 参数化。正次递推矩阵 $nI-R_i$ 对所有 $n\ge1$ 可逆，正则奇点收敛定理给出恰 $62$ 维全纯状态。已证明的非平凡秩一幺幂 monodromy，其固定空间也恰为 $62$ 维。两空间因此相等。

这一步解决了负整数留数可能引入极点的顾虑：这里不能额外出现一个单值而有极点的状态，因为全部固定维数已由全纯状态占满。唯一例外的负幂／对数 Frobenius 方向不固定。

不可见 $25$ 维核由 Euler/log 状态组成，在每个非零 saddle 全纯。常数投影后，原 $38$ 维商有 $37$ 维全纯状态；其非平凡秩一 monodromy 固定空间也是 $37$ 维。可观测商对 scalar 忠实，故对全部继续分支均有

\[
\ell_i(f)=0\quad\Longleftrightarrow\quad T_i f=f
\quad\Longleftrightarrow\quad f\text{ 在所指定 saddle 分支全纯}.
\tag{1.1}
\]

所需原输入可定位到 `ACTUAL_FULL_SOURCE_CLOSURE.md` §6，尤其其留数式 (6.2)、非平凡 rank-one monodromy 及解析解计数；无需单独假定全部例外状态分量都没有极点。

## 2. 完整伴随搜索的量词与两端范围

令 $V$ 为原 $38$ 维可观测解空间，并令

\[
C=\sum_i\operatorname{span}_{\mathbb C}\rho(\Gamma)h_i,
\qquad \Gamma=\langle M_0,T_B,T_1,T_2\rangle.
\]

要分类的是 $C^\perp$：这是最大的、在**全部群轨道上**被三个 saddle 固定的对偶子模。仅在一个基点分别被三个 $T_i$ 固定的交空间，未必在 $M_0$ 下保持，不能直接代替这个对象。

对正确的不变子模，所有 saddle 继续均平凡，表示只经过 $\pi_1(\mathbb C^\times)$。伴随 first-order saddle 留数的指数只有 $0,+14$；单值正则奇点解若有负 Laurent 首幂，该幂必须是留数特征值，矛盾。因此所有这些伴随分支在 saddle 全纯。

提出原点有限阶半单因子和有限对数多项式后，剩余系数在 $\mathbb C^\times$ 单值。两端的正则奇点增长使它们在 $0,\infty$ 至多有极点，故是 Laurent 多项式。原系统为准幺幂，因此只需有限次覆盖，有限对数次数由实际原点 Jordan 长度控制。

独立程序直接对实际 $\theta$-frame 的 $H(0)/d(0)$ 及 $H_3/d_3$ 计算特征多项式，得到如下幂范围输入：

| 位置 | 原 $38$ 维 $\theta$ 指数及重数 |
|---|---|
| $0$ | $0^{(20)},(-3/4)^{(1)},(-5/4)^{(1)},1^{(6)},(-1)^{(10)}$ |
| $\infty$ 的 $z$-增长幂 | $0^{(2)},(-3/4)^{(1)},(-5/4)^{(1)},(-2)^{(2)},(-1/2)^{(2)},(-7/4)^{(2)},(-9/4)^{(2)},(-1)^{(12)},(-3/2)^{(14)}$ |

原点可观测整数 Jordan 最大长度为 $14$，两个非整数类均为简单块。因此伴随行的完整范围恰可取

\[
\begin{array}{c|c|c}
\text{类}&z\text{ 幂}&\log z\text{ 次数上界}\\\hline
\mathbb Z&-1,0,1,2&13\\
3/4+\mathbb Z&3/4,7/4&0\\
5/4+\mathbb Z&5/4,9/4&0.
\end{array}
\tag{2.1}
\]

这里伴随在无穷远的最大增长为 $9/4$，而原点对应类的最低幂分别为 $-1,3/4,5/4$。这验证的是 first-order 行的实际规范，没有将 formal adjoint 的另一种幂账本直接搬用。

## 3. 独立有限线性代数确证了完整维数

整数族按

\[
\ell(z)=\sum_{j=0}^{13}\sum_{p=-1}^{2}
z^p v_{p,j}\frac{(\log z)^j}{j!}
\]

写入 $d\theta\ell+\ell H=0$，每一日志层有 $152$ 个未知量，完整系数方程为

\[
A v_j+Bv_{j+1}=0,
\qquad A,B\in\mathbb Q^{266\times152}.
\]

本次独立核验没有导入原构造模块。先直接逆最低四组系数中的三角矩阵，得到强制关系 $v_{j+1}=Nv_j$，再令 $R$ 为其余三组幂的余数矩阵。有限日志解的充要条件为

\[
RN^jv_0=0\ (0\le j\le13),\qquad N^{14}v_0=0.
\tag{3.1}
\]

这种一次有限条件与原构造“先求全部稳定空间、再取幂零部分”的算法不同。精确合并约束的秩为 $138$，所以完整解空间维数为 $152-138=14$。保存的 $14$ 列全部满足这些条件，并有满列秩。

另外，程序对全部 $14$ 列、全部 $14$ 个日志层及全部 $7$ 个 $z$ 幂，共核验 **52,136 个有理系数恒等式**。与原 $57$ 参数 Frobenius 解配对时，常数配对逐项与保存的 $14\times36$ 矩阵相同，所有正日志系数也为零。

两个分数类分别直接计算 $190\times76$ 方程的全部核，维数为 $0,1$。总伴随维数为 $15$，结合第 2 节的穷尽性得

\[
\boxed{\dim C=38-15=23.}
\]

整数部分的 $22$ 维核及其原点对数算子，与先前 $27$ 个 formal-adjoint/concomitant 所给上容器的列空间完全相同，实际 Jordan 块为 $12,6,4$；另有一个 $i$ 方向。这里的等号由完整伴随分类承担，不能仅由两个上容器维数相同推出。

## 4. 顶层 $b$ 与单鞍循环性：没有使用未知关系的 Galois 稳定性

独立程序复核了 `moment-primal-radical-certificate.json` 中的顶层 witness。对 $22$ 维整数作用 $N_C$，有

\[
\operatorname{rank}N_C^{11}=1,\quad N_C^{12}=0,
\]

且其非零列提升回原 $57$ 参数后严格满足

\[
U_{-1}=U_0=0,\qquad
U_1=\frac{31973940}{869}(1,4,16)^t,
\]

全部日志系数为零。原 $n\ge2$ 尾递推唯一，所以它就是已知有理 Taylor 周期线。原 $V_B$ 的首向量为 $-29160(1,4,16)^t$，因而正输出 $\theta^4U_2$ 对应

\[
b_0=\bar b/29160=z+O(z^2).
\]

固定原输出 $-M^4\theta^4U_2$ 只改变同一条线的非零公共尺度。整数算子

\[
(M_0-I)^{11}(M_0^2+I)
\]

在 $C$ 上的像恰为 $\mathbb Cb_0$：其在整数部分等于 $2(2\pi i)^{11}N_C^{11}$，并杀掉唯一的 $i$ 部分。

现令 $C_i=\operatorname{span}_{\mathbb C}\rho(\Gamma)h_i$。以下最小算子论证的三个环节都必要。

**局部代数规范。** 原连接在 $K_i=\mathbb Q(r_i)$ 上。负指数 $-14$ 的 Laurent-Frobenius 递推及唯一共振处的解析 log 系数都由 $K_i$ 上线性代数给出。按非零 scalar 首项 $t_i^2$ 归一后，局部像属于 $t_i^2K_i[[t_i]]$。$2\pi i$ 与全局连接尺度可以放入行 $\ell_i$，不需要把它们当成代数初值。三个规范局部芽由不可约三次方程的共轭严格置换。

**最小阶数等于循环维数。** 对 $C_i$ 的 $s$ 个独立函数作 Wronskian，得到唯一首一 $s$ 阶共同算子。继续只使各行列式同乘基变换的行列式，故算子系数单值。不能仅凭两个中等增长函数的比值就断言中等增长；正确理由是每个 Wronskian 行列式都有一个标量 monodromy character。原局部 monodromy 准幺幂，所以有限覆盖上该行列式单值并有中等增长，遂在 puncture 亚纯。非零分母的倒数也亚纯，故比值在所有 puncture 亚纯；普通点仅可能有 Wronskian 零点带来的极点。算子系数因此在整个 $\mathbb P^1$ 亚纯，即属于 $\mathbb C(z)$。反过来，任何有理算子杀掉 $h_i$ 就杀掉全部继续 $C_i$，故阶数至少 $s$。

**最小算子下降与循环合并。** 首一最小算子 $L_i$ 唯一。对任意 $\sigma\in\operatorname{Aut}(\mathbb C/K_i)$，其在 $K_i[[t_i]]$ 上的形式恒等式保持，故 $\sigma L_i=L_i$，即 $L_i\in K_i(z)[\partial_z]$。三个 $L_i$ 共轭且等阶。因 $C=\sum_i C_i$ 且上述顶像非零，至少一个 $C_i$ 含 $b_0$。$b_0\in\mathbb Q[[z]]$ 使 $L_i b_0=0$ 可按系数共轭，故每个 $L_j$ 都杀掉 $b_0$，即每个 $C_j$ 都含它。原已证 $\ell_B(b_0)\ne0$，故每个 $C_j$ 包含 $h_B$ 及 $C_B$。等维给出

\[
\boxed{C_i=C_B=C\quad\text{对全部三个 saddle}.}
\tag{4.1}
\]

这里 Galois 仅作用于已知代数局部系数、已下降最小算子及已知有理 $b_0$ 系数。没有作用于任意解析路径，也没有假定待证原有理关系的空间 Galois 稳定。原 $b$ 的 B 非零是必要输入；成对 source probe 的非零不能替代它。

## 5. 完整初等核及原点修补

原点／无穷远分类必须保持“全部续支都在全部 saddle 固定”的量词。任意原 $63$ 维提升也满足它：其每次 saddle 变分同时位于不可见核和非零可见像线 $\mathbb Ch_i$，二者交零。因此提升只有 $0,\infty$ 分支，并有有限 Euler/log 展开。

原点幂及实际 $\det P(k)$ 的完整因式分解限制整数幂支撑为 $-1,0$。分数类 $-3/4$ 只可含该幂；$-5/4$ 类的粗界虽允许 $-1/4$，但 $P(-1/4)$ 可逆，最高幂方程严格排除它。非整数原点块半单，没有日志。因此完整 primal 搜索范围是有限的，不是对若干 Taylor 系数作猜测。

独立程序核验了整数 terminal 核 $V_{1,j}v=0$ 恰为 $28$ 维，并直接逐项检验原方程在 $-1,0,1$ 三个幂的完整日志系数；后续正幂尾部严格为零。可见整数初等空间为 $7$ 维，与 $C$ 相交恰为

\[
\mathbb Cz^{-1}\oplus\mathbb Cz^{-1}\log z.
\]

实际 scalar 两个系数行被规范为单位矩阵，故不只是比较维数。原 $P(-3/4)=P(-5/4)=0$ 也经完整有理计算核验；可见分数类与 $C$ 相交恰为 $\mathbb Cz^{-3/4}$。所以

\[
J=C\cap\{\text{有限 Euler/log 和式}\}
=\operatorname{span}_{\mathbb C}\{z^{-1},z^{-1}\log z,z^{-3/4}\}.
\tag{5.1}
\]

每个真 $\Gamma$-不变子空间 $W\subsetneq C$ 必被三个 saddle 平凡作用；否则 $(T_i-I)W\ne0$ 使 $h_i\in W$，由 (4.1) 强迫 $W=C$。故 B 轨道行的退化核恰为 $J$。这也使 $C/J$ 不可约。

令

\[
D=(\theta+1)^2(4\theta+3),\qquad
D_+=(\theta+1)^3(4\theta+3).
\]

$\ker(D|_C)=J$。精确商交织给 $20$ 维 $DC\simeq C/J$，整数 Jordan 块为 $12,6,2$，原点固定维数为 $3$。

若 $Df$ 是 Laurent 多项式，另取整数 Euler 多项式消去它，则 $f$ 满足一个常系数 Euler 方程，故本身初等，属于 $J$，从而 $Df=0$。所以 $DC$ 没有非零 Laurent 多项式，$\theta+1$ 在其上单射。商中固定的任意 lift 经 $D$ 后单值，最多剩 $z^{-1}$ 简单极点；最后的 $\theta+1$ 删除它，同时保留全部三维独立性。这里没有错误地要求 lift 自己先在原点单值；它可含 $z^{-1}\log z$。

每个 $h_i\notin J$，所以 $D_+h_i\ne0$，实际坏行仍被检测。对原算术 Taylor 输入，系数仅乘整数 $(n+1)^3(4n+3)$，全部逐阶及前缀分母理想不增加。

## 6. 整数系数环与 cofactor 合成审查

记 $N_B=T_B-I=h_B\ell_B$，并令

\[
a_g=\ell_B\rho(g)h_B,\qquad
\mathscr A=\mathbb Z[a_g:g\in\Gamma].
\]

核心恒等式为

\[
N_B\rho(g_1)N_B\cdots\rho(g_s)N_B
=\Bigl(\prod_{j=1}^s a_{g_j}\Bigr)N_B.
\tag{6.1}
\]

因此每个 $cN_B$、$c\in\mathscr A$，都能由实际整数群代数实现。不能直接把两个 $cN_B$ 相乘，因为 $N_B^2=0$；保留夹乘中的群词是这一步的关键。

在 $20$ 维非退化商上，长度至多 $19$ 的词已使 orbit 列及 orbit 行分别张成全部空间：逐长张成空间一旦不再增长，就对生成元稳定，循环性迫它已经满维。选出非零 $20\times20$ 配对矩阵，并将 $M_0-I$ 夹在同一组行列基中，得秩 $17$ 的矩阵 $B\in\mathscr A^{20\times20}$。一个非零 $17$ 阶子式，通过无除法 adjugate/Cramer 公式给出三个 $\mathscr A$ 系数的独立 kernel 列。

固定一个 $a_{g_0}\ne0$，每个列 $(c_l)_l$ 可由

\[
P=\sum_l v_l\,\mathcal P(c_l)\,g_0\in\mathbb Z[\Gamma],
\quad \rho(\mathcal P(c_l))=c_lN_B,
\]

实现为 $a_{g_0}\sum_l c_l\rho(v_l)h_B$。故三个整数算子的 $D_+$ 输出是原点 Taylor 且独立。复连接值由真实 rank-one 运算产生，没有被当作路径重复次数。

因为商中的 $b_0$ 原点固定且 $\ell_B(b_0)\ne0$，三个所得 fixed 基中至少一个 B 行非零。取它为 $p=Ph_B$，另取一个 $q=Qh_B$，则

\[
R=P(T_B-I)Q-Q(T_B-I)P
\]

严格给

\[
Rh_B=p\ell_B(q)-q\ell_B(p),\quad
\ell_B(Rh_B)=0,\quad D_+Rh_B\ne0.
\tag{6.2}
\]

最后由实际 source-preserving commuting translations，把整数群代数 $R$ 逐支持项变为真正的有限整数继续词。共享源平移系数仅在原 source 类被 $\Gamma$ 固定的范围使用；不把这一性质推广到所有 source 类。

`integer-holomorphic-return-synthesis.md` 的粗界逐项核验为

\[
\ell(P_j)\le719,\qquad
\|P_j\|_1\le H=18\cdot17!\cdot2^{35},
\]

\[
\ell(R)\le1439,\quad \|R\|_1\le4H^2,
\quad |W_q|\le4H^2(8M+2878).
\]

有效选择不能按顺序无限等待可能为零的候选。正确方式是在有限候选集合上并行提高严格区间精度，直到某个已知必存在的非零子式被认证；同样处理三个 B 行中的非零者。数学存在性和长度界无需把这些巨大候选逐一实际运输。

## 7. 文件与冻结范围

新增独立证据：

- `moment_full_structure_audit.py`：只读 JSON 的完整有限审计。
- `moment-full-structure-audit.json`：全部输入及审计脚本 SHA-256、核维数、Jordan、规范检查与范围。
- 本文：有限搜索的解析穷尽性、Galois 最小算子下降、初等 lift 及整数系数环的独立论证。

输入为 `moment-38-quotient.json`、`moment-origin-jordan-certificate.json`、`moment-full-adjoint-certificate.json`、`moment-adjoint-euler-certificate.json`、`moment-primal-radical-certificate.json`、`moment-P-polynomial.json`。所有旧运输证据保持不动；两路全路径运输均已完成。本次没有启动任何新的数值运输。

交叉审查正文包括 `moment-saddle-generated-module.md`、`moment-primal-elementary.md` 及 `integer-holomorphic-return-synthesis.md`。以上工作闭合实际整数原点／B 好返回的存在性；共同全局映射、其它真实坏叶、所有嵌入及完整 CDT 预算仍需独立证明。

---

# 第 17 篇：实际整数原点与B好返回的合成

独立原稿：route6-work/integer-holomorphic-return-synthesis.md。

# 用实际秩一配对合成整数原点／B 好返回

2026-10-18。接续 `homogeneous-saddle-generated-module.md`、完整双探针检测及实际 source-free 相对平移公式。

**本稿结论。** 对每个可能的原非零零关系方向，存在一个真正的有限整数继续词，使一个固定四阶 Euler 输出回到原点 Taylor 叶、保持初始 B 正则，并且确实改变该标量芽。路径构造只使用实际回路的整数幂；所有需要的连接系数由秩一 monodromy 的乘法自己产生。

这里的存在性不再以某个未知配对行列式非零作为额外假设：循环性和商上的对偶循环性已经保证一个指定有限词集合中存在所需非零子式。由此得到一个有限、可终止的选择规范及显式词长界。该界很大；本稿没有给出一条经过数值优化的短路径。

此结论仍不包含共同 holonomy 映射的定量容量或 CDT 的完整负预算。特别，下面的 $20$ 维齐次商不是可以直接代入 CDT 的算术函数族秩。

## 1. 固定的实际齐次商与初等根基

令

\[
C=\operatorname{span}_{\mathbb C}\rho(\Gamma)h_B,
\qquad \Gamma=\langle B_0,T_B,T_1,T_2\rangle.
\]

`homogeneous-saddle-generated-module.md` 已证明

\[
\dim C=23,\qquad
\operatorname{span}_{\mathbb C}\rho(\Gamma)h_i=C
\quad(i=B,1,2).
\tag{1.1}
\]

其原点整数 Jordan 块为 $12,6,4$，另有一个 $i$ 块。记 $N_B=T_B-I=h_B\ell_B$；$\ell_B(h_B)=0$。

定义 B 轨道配对的根基

\[
J=\{v\in C:\ell_B\rho(g)v=0\quad\hbox{对所有 }g\in\Gamma\}.
\tag{1.2}
\]

**引理 1.1。** $J$ 恰为 $C$ 中全部有限 Euler/log 函数的空间。

**证明。** $J$ 是一个真 $\Gamma$ 不变子空间，因为 $\ell_B$ 不在 $C$ 上恒为零。若某个 $T_i-I$ 在 $J$ 上非零，秩一式使 $h_i\in J$，再由 (1.1) 得 $C\subset J$，矛盾。因此三个 saddle 在 $J$ 的每个实际继续分支上均恒等。

原可观测 scalar 在 saddle 的 monodromy 不变条件恰为局部全纯。故 $J$ 中的函数只有 $0,\infty$ 两个可能分支端点。正则奇点分类于是给出有限 $z^\alpha(\log z)^j$ 和式。反过来，这样的函数及其全部继续在每个非零有限点全纯，所以被全部 $\ell_B\rho(g)$ 消去。证毕。

原 finite Euler/log ansatz 和原点配对的两次独立精确计算给出

\[
\boxed{J=\operatorname{span}_{\mathbb C}
\{z^{-1},\ z^{-1}\log z,\ z^{-3/4}\}.}
\tag{1.3}
\]

整数部分是一条长度 $2$ 的 Jordan 块；非整数部分是一维 $i$ 块。原 $C$ 中没有非零常数。完整 primal 分类证明见 `moment-primal-elementary.md`，有理证书由 `moment-primal-elementary.json`、`moment-primal-radical.json` 及各自的 certificate 保存。

因此取固定的整数 Euler 多项式

\[
\boxed{D=(\theta+1)^2(4\theta+3),
\qquad D_+=(\theta+1)D=(\theta+1)^3(4\theta+3).}
\tag{1.4}
\]

有 $\ker(D|_C)=J$。于是

\[
\overline C=C/J\simeq D C,
\qquad \dim\overline C=20.
\tag{1.5}
\]

原点在 $\overline C$ 上的 Jordan 块精确为

\[
\boxed{12,6,2,\qquad
\dim\overline C^{B_0}=3.}
\tag{1.6}
\]

这个商上的 B 轨道配对严格非退化，正是定义 (1.2) 除去其全部根基的结果。不能在除商之前把原 $23$ 维空间当作非退化配对空间。

### 1.1 微分修补不会再次丢掉需要的方向

有一个对后续很有用的严格事实：

\[
\boxed{D C\cap\mathbb C[z,z^{-1}]=\{0\}.}
\tag{1.7}
\]

若 $Dv$ 是 Laurent 多项式，再选一个整数 Euler 多项式 $A(\theta)$ 消去它的有限整数幂，则 $A(\theta)Dv=0$。常系数 Euler 方程的解都是有限 Euler/log 和式，故 $v\in J$。但 $D$ 消去 $J$，所以 $Dv=0$。这证明 (1.7)。

特别，$\theta+1$ 在 $D C$ 上单射。若 $Dv$ 原点单值，则原点指数下界使其至多有一个简单极点 $z^{-1}$；乘 $\theta+1$ 后是 Taylor 芽。因此

\[
\boxed{\overline v\in\overline C^{B_0}
\Longrightarrow D_+v\in\mathbb C\{z\},}
\tag{1.8}
\]

且 $D_+$ 在这个固定空间上不损失维数。这里不错误地要求 $v$ 本身在原点单值：它可能只在模 $J$ 后单值。

每个 $h_i$ 都不属于 $J$，否则由 (1.1) 会有 $C=J$。于是由 (1.7)

\[
D_+h_i\ne0.
\tag{1.9}
\]

$D_+$ 的系数在每个 saddle 普通，故该输出保留实际坏行：$D_+v$ 在 saddle $i$ 全纯，当且仅当 $\ell_i(v)=0$。必要性来自其非零 monodromy 变分 $\ell_i(v)D_+h_i$；充分性来自 $v$ 本来全纯时普通微分算子保持全纯。

## 2. 实际 rank-one 乘法产生全部所需系数

对 $g\in\Gamma$，定义真实连接标量

\[
a_g=\ell_B\rho(g)h_B,
\qquad \mathscr A=\mathbb Z[a_g:g\in\Gamma]\subset\mathbb C.
\tag{2.1}
\]

$\mathscr A$ 不必是数域，也没有声称这些连接值是代数数。关键是精确的实际乘法

\[
\boxed{N_B\rho(g_1)N_B\rho(g_2)N_B\cdots
\rho(g_s)N_B
=\left(\prod_{j=1}^s a_{g_j}\right)N_B.}
\tag{2.2}
\]

空乘积对应 $N_B$。由于 $N_B=T_B-I$，右侧的每个系数单项式乘 $N_B$ 都由一个实际整数群代数元素实现。再作有限整数求和，得到：

**引理 2.1。** 对每个 $c\in\mathscr A$，可以按其一个整数多项式表达构造

\[
\mathcal P(c)\in\mathbb Z[\Gamma],
\qquad \rho(\mathcal P(c))=cN_B.
\tag{2.3}
\]

这里不把两个 $cN_B$ 直接相乘；$N_B^2=0$ 会使那种乘法无效。实际生成系数乘积的是 (2.2) 中带群词的夹乘。这也是为什么整个构造仍使用整数系数而不是复参数的原因。

## 3. 有限词上的非退化配对与无除法 kernel

在 $\overline C$ 中记 $\overline h$ 为 $h_B$ 的像，$\overline\ell$ 为下降后的 B 行，$M=B_0$。这是一个同时具有循环向量和对偶循环行的 $r=20$ 维表示。

取对称生成集 $B_0^{\pm1},T_B^{\pm1},T_1^{\pm1},T_2^{\pm1}$。长度至多 $r-1=19$ 的词已经使 $\rho(g)\overline h$ 张成全部空间。证明是逐长增长：一旦相邻两阶张成空间相同，就被所有生成元保持；循环性迫其已是全空间。对行 $\overline\ell\rho(g)$ 同样成立。

因此可在这个**固定有限词集合**中选择 $u_1,\ldots,u_r$、$v_1,\ldots,v_r$，使

\[
\mathsf A_{ij}=a_{u_iv_j}
=\overline\ell\rho(u_i)\rho(v_j)\overline h,
\qquad \det\mathsf A\ne0.
\tag{3.1}
\]

又可选择一个长度至多 $19$ 的词 $g_0$ 使 $a_{g_0}\ne0$。这些存在性均已由循环／对偶循环性证明，不是另一个未经认证的全局配对假设。

设列基矩阵为 $S=[\rho(v_j)\overline h]$，行基矩阵为 $U=[\overline\ell\rho(u_i)]$。定义

\[
\boxed{\mathsf B=U(M-I)S,
\qquad \mathsf B_{ij}=a_{u_iMv_j}-a_{u_iv_j}\in\mathscr A.}
\tag{3.2}
\]

由 (1.6)，$\operatorname{rank}\mathsf B=k=17$。选择一个非零 $17\times17$ 子式

\[
\Delta=\det\mathsf B_{I,J}\ne0.
\]

对每个 $j\notin J$，定义 $c^{(j)}\in\mathscr A^r$：

\[
c^{(j)}_j=\Delta,\qquad
c^{(j)}_J=-\operatorname{adj}(\mathsf B_{I,J})\mathsf B_{I,j},
\qquad c^{(j)}_l=0\ (l\notin J\cup\{j\}).
\tag{3.3}
\]

每个分量都是 (3.2) 各标量的 $17$ 次整数多项式。选定的 $17$ 行使 $\mathsf Bc^{(j)}=0$；其它行也为零，因为它们在分式域中由这 $17$ 行张成。三个向量在不同自由坐标上有同一个非零 $\Delta$，因而线性无关。整个步骤没有除以连接值。

以 (2.3) 定义三个真正的整数群代数元素

\[
\boxed{P_j=\sum_{l=1}^r
v_l\,\mathcal P(c_l^{(j)})\,g_0
\in\mathbb Z[\Gamma].}
\tag{3.4}
\]

实际作用精确满足

\[
\rho(P_j)h_B
=a_{g_0}\sum_l c_l^{(j)}\rho(v_l)h_B.
\tag{3.5}
\]

故其三个商像就是同一个非零标量 $a_{g_0}$ 乘上述独立 kernel 基。由 (1.8)，得到

\[
\boxed{D_+\rho(P_j)h_B\in\mathbb C\{z\},
\quad j=1,2,3,\quad
\hbox{三者线性无关}.}
\tag{3.6}
\]

这完成了此前“复维数不推出整数格点”的缺口：整数算子 $P_j$ 由已写出的群词、差算子和子式多项式组成；任何连接值都没有作为路径重复次数使用。

### 3.1 明确的有限选择规范与大小界

可预先按长度和字典序排列所有长度至多 $19$ 的词，并对一个有限候选集合同时提高严格运输精度，选择该轮已经认证非零的第一个满秩子式。对 $a_{g_0}$ 及后续的 $17$ 阶子式同样处理。上述证明保证各集合中至少有一个非零值，故每一步终会认证成功。不逐个等待某个可能恰为零的早先候选，也不要求通过浮点数判断精确等于零。

在 (3.2) 中，各 $a$ 的词长至多 $2r-1=39$。一个 $k$ 次单项式的夹乘支持词长至多 $k(2r-1)+k+1=2rk+1$。再加 (3.4) 两侧的词，得到

\[
\boxed{\ell(P_j)\le2r(k+1)-1=719.}
\tag{3.7}
\]

每个 $k$ 阶 determinant 最多有 $k!$ 项，每个 $\mathsf B$ 项是两个 $a$ 的差，每次 $N_B$ 展开贡献至多 $2$。每个向量只有 $k+1$ 个非零坐标，因此

\[
\boxed{\|P_j\|_1\le H,
\qquad H=(k+1)k!2^{2k+1}=18\cdot17!\cdot2^{35}.}
\tag{3.8}
\]

这个粗界足以证明有限性，不是实际运输的复杂度建议。

## 4. 反对称算子精确消去 B 行

原 $b_0$ 属于原点固定空间，且 $\ell_B(b_0)\ne0$。故下降后的 B 行在 $\overline C^{B_0}$ 上不为零；(3.6) 的三个基向量中，至少一个满足 $\ell_B\rho(P_j)h_B\ne0$。可对这三个候选同时提高严格精度，认证选出这样的 $P$，再任取另一个为 $Q$。写 $p=\rho(P)h_B$、$q_* =\rho(Q)h_B$，于是 $\ell_B(p)\ne0$。定义

\[
\boxed{R=P(T_B-I)Q-Q(T_B-I)P\in\mathbb Z[\Gamma].}
\tag{4.1}
\]

实际秩一乘法给

\[
\rho(R)h_B=p\ell_B(q_*)-q_*\ell_B(p).
\tag{4.2}
\]

因此

\[
\boxed{\ell_B\rho(R)h_B=0,
\qquad g:=D_+\rho(R)h_B\in\mathbb C\{z\},
\qquad g\ne0.}
\tag{4.3}
\]

非零性由 (3.6) 的独立性及 $\ell_B(p)\ne0$ 给出。实际 B 行由 (1.9) 保留。这个选择规范无需判定两个未知连接值是否同时恰为零。

统一的保守界为

\[
\|R\|_1\le4H^2,
\qquad \ell(R)\le2\cdot719+1=1439.
\tag{4.4}
\]

## 5. 从整数群代数变成一条真实继续词

原双探针已经检测每个可能的非零零关系方向。`source-relative-translation-word-criterion.md` §§2、8.1 因而给出一个实际源保持词

\[
C_*=I+h_B\lambda,
\qquad \lambda|_H=0,
\qquad \nu(q)=\lambda(a_q)\ne0.
\tag{5.1}
\]

其中 $a_q$ 是原实际算术 Taylor 输入，$H$ 是完整 source-free 齐次空间。原 source 类被 $\Gamma$ 固定，所以对任意 $w\in\Gamma$

\[
wC_*w^{-1}a_q=a_q+\nu(q)\rho(w)h_B.
\tag{5.2}
\]

这些相对平移的差算子两两乘积为零，故它们在实际表示中严格交换。若 $R=\sum r_w w$，定义真正的整数词

\[
\boxed{W_q=\prod_w(wC_*w^{-1})^{r_w}.}
\tag{5.3}
\]

每个 $r_w\in\mathbb Z$；负指数是反向绕行，绝不使用复指数。精确作用为

\[
\boxed{W_qa_q=a_q+\nu(q)\rho(R)h_B.}
\tag{5.4}
\]

取原固定四阶算术输出

\[
\boxed{f_q=D_+a_q.}
\tag{5.5}
\]

由于有理微分与继续交换，(4.3)–(5.4) 给出

\[
\boxed{W_qf_q=f_q+\nu(q)g,
\qquad g\ne0.}
\tag{5.6}
\]

两边都是原点 Taylor 芽，并保持原初始 B 行。指定原关系假设正使该初始行等于零，因此新叶也在 B 全纯。这是一个实际非平凡的原点／B 好返回词。

原检测支持词长至多 $4s$，$s=\lfloor(M-1)/2\rfloor$。把其齐次像用一个原点幂规范到 $h_B$ 后，可取 $|C_*|\le16s+4\le8M$。由 (4.4)，得到完整实际长度界

\[
\boxed{|W_q|\le4H^2(8M+2878),
\qquad H=18\cdot17!\cdot2^{35}.}
\tag{5.7}
\]

$P,Q,R$ 只取决于固定参考齐次系统。$q,M$ 只影响从有限双探针支持中选取 (5.1) 的非零源平移及其 $\nu(q)$。该巨大界说明这里是一项全阶存在性定理；实际构造短词可以在此后另作优化。

### 5.1 算术性和嵌入范围

若 $a_q(z)=\sum_{n\ge0}a_nz^n\in K[[z]]$，则

\[
f_q(z)=\sum_{n\ge0}(n+1)^3(4n+3)a_nz^n.
\tag{5.8}
\]

所以指定算术初始芽仍在原 $K[[z]]$ 中，每阶及前缀分母理想均不增加。这里没有把新返回芽重新指定为算术原点；其它原点纤维的 Taylor 系数允许包含继续产生的连接常数。

同一个实际整数词对各嵌入仍保持原 source，并保持各自已有的 B 行；源平移系数可变为 $\nu_\sigma(q)$，也可能等于零。只有真正满足相应原周期关系的嵌入才因此获得 B 好叶。没有声称一个指定嵌入的关系在其它嵌入成立。

## 6. 无穷多个好返回叶，以及它的严格几何限制

$W_q$ 在完整 $H$ 上恒等，故对每个 $n\in\mathbb Z$

\[
\boxed{W_q^nf_q=f_q+n\nu(q)g.}
\tag{6.1}
\]

这些芽两两不同，且全部在原点和 B 全纯。因此已经产生一个真正的无限整数返回族，而非依赖连续复参数的形式插值。

但在另外两个 saddle $i=1,2$，实际坏行是

\[
\boxed{\ell_i(W_q^na_q)
=\alpha_i+n\beta_i,
\quad\alpha_i=\ell_i(a_q),
\quad\beta_i=\nu(q)\ell_i\rho(R)h_B.}
\tag{6.2}
\]

其中至少一个 $\beta_i$ 非零。否则 $g$ 在原点和三个 saddle 全部全纯；各有限生成回路对 $g$ 均无 monodromy。无穷远正则奇异给出多项式增长，故 $g$ 是多项式。可是 $D_+C$ 同样没有非零 Laurent 多项式：若 $D_+v$ 是 Laurent 多项式，仍可用第 1.1 节的 Euler 消去论证迫 $v\in J$。因此 $g=0$，与 (4.3) 矛盾。

对于任何 $\beta_i\ne0$，至多一个整数 $n$ 能使第 $i$ 个 saddle 在这族叶上全纯。若原关系还使其初始 $\alpha_i=0$，那么这唯一可能整数就是 $n=0$。

所以，无穷多个原点／B 好叶并不自动给出无穷容量。一个共同 holonomy 映射仍必须在每个其它 saddle 的实际纤维上落到 (6.2) 允许的叶，或者遗漏该值；同样必须处理 $1/16$ 的实际 source 分支、所有嵌入以及所有其它返回纤维。本稿没有用几个不同叶的局部好值拼成一张全局好叶。

## 7. 本轮闭合与仍须完成的接口

原先悬而未决的这一项，现在已有完整证明：在全部可能原零关系方向被检测后，确实存在一个保持原点 Taylor、保留初始 B 正则且改变实际函数的有限整数 word。它只需固定四阶 Euler 输出，原算术分母没有新增费用；群代数系数到真正路径的转换也已明确给出。

接下来的量化责任是为这个实际返回族构造共同 holonomy 映射，并对同一个实际算术函数族证明完整的 CDT 严格不等式。$C/J$ 的 $20$ 维是在上述整数合成中使用的齐次 monodromy 维数；不能把它直接当作该算术函数族的独立性秩，也不能由无限好叶直接推断容量收益。

## 依赖和核验

- `homogeneous-saddle-generated-module.md`：三个实际像各自循环生成同一个 $23$ 维空间。
- `moment-primal-radical.json`、`moment-primal-radical-certificate.json`、`moment_primal_radical.py`：$J$ 的三个确切函数、商 Jordan $12,6,2$。
- `moment-primal-elementary.json` 及 certificate：同一 $J$ 的第二次独立有理计算。
- `source-relative-translation-word-criterion.md` §§1、2、8：完整 source-free 相对平移、共享同一 $\nu(q)$、真实整数群词。
- `source-beta-type-cutoff.md`：$10\pi$ 截止和所有可能原零关系方向的实际双探针检测。
- `homogeneous-entire-obstruction.md`：原可观测 Laurent 多项式核及所有有限点全纯的准确限制。

全部连接值只在实际乘法 (2.2) 中使用；本稿不要求知道它们的算术类型，也不在任何一步把它们当作整数参数。

---

# 第 18 篇：三个鞍点的整数坐标平移与好纤维

独立原稿：route6-work/integer-multisaddle-return-lattice.md。

# 三个 saddle 的整数坐标平移与实际好纤维条件

2026-10-18。作为 `integer-holomorphic-return-synthesis.md` 的附节。本稿把“同时保持 B 和另一 saddle”进一步闭合为三个坐标方向的真实整数平移。它同时指出一般非零坏行仍需满足的整数条件，不能由稠密性或复线性消去代替。

沿用

\[
D_+=(\theta+1)^3(4\theta+3),\quad
C/J\simeq D_+C,\quad \dim(C/J)=20,
\]

以及已构造的三个整数群代数算子 $P_1,P_2,P_3$。令 $v_j=P_jh_B$，则 $D_+v_j$ 构成三维原点固定 Taylor 空间

\[
F=(D_+C)^{B_0}.
\tag{1}
\]

## 1. 三条 saddle 行在 $F$ 上恰好组成坐标

因为 $D_+$ 在 $C$ 上的核正是 $J$，而每条 $\ell_i$ 消去 $J$，可在 $D_+C$ 上定义下降的行

\[
\ell_i^+(D_+v)=\ell_i(v).
\]

**命题 1.1。** 联合映射

\[
\boxed{F\longrightarrow\mathbb C^3,
\qquad f\longmapsto
(\ell_B^+(f),\ell_1^+(f),\ell_2^+(f))}
\tag{2}
\]

是同构。

若其 kernel 中有 $f$，则 $f$ 在原点和三个 saddle 全纯。齐次部分在 $1/16$ 普通，故 $f$ 是全复平面单值 entire 函数；无穷远的正则奇点增长使其为多项式。但 $D_+C$ 不含非零 Laurent 多项式，故 $f=0$。两边维数均为 $3$，遂得同构。

这一步使用的是全部三个真实坏行和全局 Laurent 核；没有把任意三个局部测量的线性独立性当作显然事实。

## 2. 把其它 saddle 行也制成实际整数 rank-one 算子

记 $N_i=T_i-I=h_i\ell_i$。令

\[
A_B=N_B,\qquad b_B=1.
\]

对 $i=1,2$，由于 $h_i$ 在 $20$ 维商中循环且 $\ell_B$ 是非零行，存在长度至多 $19$ 的实际词 $u_i$ 使

\[
b_i=\ell_B\rho(u_i)h_i\ne0.
\]

它可从固定有限词集合中同时增精度认证选出。定义完全整数的群代数元素

\[
\boxed{A_i=N_Bu_iN_i\in\mathbb Z[\Gamma],
\qquad \rho(A_i)=h_B\lambda_i,
\qquad \lambda_i=b_i\ell_i.}
\tag{3}
\]

该等式在原完整表示中成立。取 $\lambda_B=\ell_B$，形成矩阵

\[
\boxed{T=(t_{ij})_{i=B,1,2;\,j=1,2,3},
\qquad t_{ij}=\lambda_i(v_j).}
\tag{4}
\]

由 (2)、$b_i\ne0$ 和三个 $D_+v_j$ 的独立性，$\det T\ne0$。

## 3. 二阶 cofactor 无需除法地合成三个坐标方向

令

\[
c_{jk}=(\operatorname{adj}T)_{jk}.
\]

每个 $c_{jk}$ 是一个二阶子式，由两个 $t$ 的乘积之差组成。这些乘积也可以由实际整数算子直接生成：

\[
(A_iP_l)(A_mP_n)h_B
=t_{il}t_{mn}h_B.
\tag{5}
\]

因此，逐项按照 cofactor 的符号构造 $\mathcal C_{jk}\in\mathbb Z[\Gamma]$，使
$\mathcal C_{jk}h_B=c_{jk}h_B$。置

\[
\boxed{R_k=\sum_{j=1}^3P_j\mathcal C_{jk}
\in\mathbb Z[\Gamma].}
\tag{6}
\]

由 $T\operatorname{adj}T=(\det T)I$，精确得到

\[
\boxed{\ell_iR_kh_B=
\begin{cases}
0,&i\ne k,\\
\det T/b_i,&i=k.
\end{cases}}
\tag{7}
\]

分式 $\det T/b_i$ 只描述实际作用的结果。构造 (3)、(5)、(6) 中没有除以 $b_i$，更没有把这个复数用作回路的重复次数。

三个

\[
g_k=D_+R_kh_B
\]

均为非零 Taylor 芽，并且由 (7) 线性无关。每一个只改变一个 saddle 行，同时保持另两个行。

若沿用前稿 $\ell(P_j)\le719$、$\|P_j\|_1\le H$，$H=18\cdot17!\cdot2^{35}$，则可统一取

\[
\ell(A_i)\le21,\quad\|A_i\|_1\le4,
\]

\[
\boxed{\ell(R_k)\le2199,\qquad
\|R_k\|_1\le96H^3.}
\tag{8}
\]

这些只是完全展开的保守上界。

## 4. 真正的整数平移格与每个好纤维的判据

原源保持词 $C_*$ 满足 $\nu(q)\ne0$。把每个 $R_k$ 按前稿的真实路径乘积转换成 $W_{k,q}$，得

\[
W_{k,q}f_q=f_q+\nu(q)g_k.
\]

它们在完整齐次空间上均为恒等，故在实际表示中严格交换。对任意 $n=(n_B,n_1,n_2)\in\mathbb Z^3$，

\[
\boxed{W_q(n)f_q
=f_q+\nu(q)\sum_{k=B,1,2}n_kg_k.}
\tag{9}
\]

全部是原点 Taylor 芽，而且不同的整数三元组给出不同的芽。三个实际坏行分别为

\[
\boxed{\ell_i(W_q(n)a_q)
=\alpha_i+n_i\delta_i,
\quad\alpha_i=\ell_i(a_q),
\quad\delta_i=\nu(q)\frac{\det T}{b_i}\ne0.}
\tag{10}
\]

于是，在这个具体、完全整数的返回族中，第 $i$ 个 saddle 存在好纤维的准确条件是

\[
\boxed{-\frac{\alpha_i}{\delta_i}\in\mathbb Z.}
\tag{11}
\]

同时指定若干 saddle 全纯，当且仅当它们各自的 (11) 全部成立；所需坐标被唯一确定，其余坐标可任取整数。这不是复线性方程可解便足够，也不由轨道的 Zariski 稠密性推出。

如果原使用情形已经证明三个初始行 $\alpha_B,\alpha_1,\alpha_2$ 都为零，那么第 $i$ 个 saddle 的好叶恰为整数平面 $n_i=0$。特别，任选两个 saddle 都有一条无限整数线同时保持；三个同时好只剩 $n=0$。若只知道原 B 行为零，则仅 B 的好平面无条件为 $n_B=0$，其它两个仍须验收 (11)。

每个坐标词可取显式界

\[
|W_{k,q}|\le96H^3(8M+4398).
\tag{12}
\]

## 5. 为什么这仍不能自动消掉一般的非零 $\alpha_i$

所有当前相对平移的源行 $\lambda$ 均消去完整 $H$，因而它们只看到 source 商。相反，$\alpha_i=\ell_i(a_q)$ 一般不能下降到该商。

这在目前的标量原点／B 条件下有一个精确的线性代数见证。在固定 source 的仿射解族中，增加任意 $u\in F$ 不改变 source，并保持经 $D_+$ 的原点 Taylor 性。若再要求 $\ell_B^+(u)=0$，仍有一个二维空间；由 (2)，其另外两条 saddle 行可以独立变化。因此这些局部条件并不能把 $\alpha_1,\alpha_2$ 变成 source 商上的函数，而所有 $\lambda|_H=0$ 在这些变化下保持不变。

所以，不能仅从 source 商、当前目标的原点 Taylor 条件与 B 条件，推出一个固定源行自动等于所需的 $\alpha_i$。若再使用原 canonical 全状态的其它特殊初值，必须证明那些额外规范怎样消掉这里的齐次自由度；本稿没有把未验收的规范当成恒等式。

对本稿的具体平移格，完整剩余接口就是 (11)。它没有被无除法 cofactor、无限叶数或不可约性自动解决。

## 6. 条件性的全点映射，以及无条件的 $1/16$ 二重局部图册

**先保留尚未证明的条件。** 当前指定原关系只提供 $\alpha_B=0$；本稿没有证明 $\alpha_1=\alpha_2=0$，也没有证明对应的两个比值 (11) 为整数。以下纳入全部三个 saddle 的构造，只有在这些实际整数条件已另外证明时才可使用。

例如，在额外证明三个 $\alpha_i$ 都为零的指定嵌入中，可以从有限整数格点集合中选择各个平面 $n_i=0$ 上的点，并沿真实 $W_q(n)$ 后的相应 stem 加入 saddle $i$ 的好芽。更一般地，若三个 (11) 成立，就使用相应的三个平移整数平面。于是同一解析继续曲面中的一棵有限树能够同时包含三个 saddle 的真实好纤维；这些好纤维不必属于同一个整数格点。

### 6.1 完整系统在 $1/16$ 没有被漏掉的共振日志

源点的有限分歧条件可从完整原系统独立证明。原 raw value 方程的阶数为 $n=2d+16$，其 $t=1-16z$ residue $R_\xi$ 秩一，唯一非零特征值为

\[
\lambda=(2d-3/2)-(n-1)=-33/2,
\qquad R_\xi^2=\lambda R_\xi.
\tag{13}
\]

$\lambda$ 与 $d,\xi$ 均无关。在真实参数 value/一阶 jet 系统中，residue 是

\[
\mathcal R_\xi=
\begin{pmatrix}R_\xi&0\\ \partial_\xi R_\xi&R_\xi\end{pmatrix}.
\]

对 (13) 微分，得到
$R_\xi\partial_\xi R_\xi+(\partial_\xi R_\xi)R_\xi
=\lambda\partial_\xi R_\xi$，因此

\[
\mathcal R_\xi^2=\lambda\mathcal R_\xi.
\tag{14}
\]

所以即使加入完整参数导数，也没有产生 $-1$ 特征值的非平凡 Jordan 块。

原 `ACTUAL_FULL_SOURCE_CLOSURE.md` §6.1 把全部 moment←source 耦合写成 $(I-zA_\infty)^{-1}G$，其中 $G$ 为常矩阵，而 $1/16$ 不是任何 saddle。全部 source inverse-Euler 链的耦合只有 $1/z$。边界常数保留为独立普通坐标，moment forcing 中读出 $S_r-c_r$；其多项式 Euler 部分的阶数小于已有 raw companion 阶数，因而无需引入额外 $1/(1-16z)$ 极点。

故在这份实际完整 realization 中，$1/16$ 的 residue 除了各个 (14) raw 块外，其余块及耦合 residue 均为零。整个 residue 仍满足 $R_{\rm full}^2=\lambda R_{\rm full}$，半单且仅有特征值 $0,-33/2$。

它们之间没有非零整数差。将局部系统化成常 residue 的全纯 gauge 递推，其第 $m\ge1$ 步分母算子为 $mI-\operatorname{ad}R_{\rm full}$；后者的可能特征值为 $m,m\pm33/2$，全部非零。因此该递推合法且收敛，局部解没有任何被共振引入的日志。于是

\[
\boxed{T_{16}^2=I}
\tag{15}
\]

在原实际完整系统上成立，而不只是在 source 商上成立。其它 stems 对应其共轭，仍满足相同平方恒等式。

因此任一继续分支的局部 monodromy 周期为 $1$ 或 $2$。在相应的一阶或二阶局部覆盖上，该分支及任何固定有限 Euler 导数族都是 meromorphic：例如半整数状态幂 $t^{-33/2}$ 在 $t=u^2$ 后变为整数幂 $u^{-33}$。可能的有限阶极点仍然保留；本稿没有声称二重分歧会使它们全纯。

### 6.2 只有已验收的实际纤维才可放入同一曲面

把这种实际 $1/16$ 覆盖点也加入上述有限树，取足够薄的 Jordan 邻域，再作 Riemann 映射。投影得到一个全纯 $\phi:\mathbb D\to\mathbb C$，在 $1/16$ 的预像处允许二阶分歧，使当前 $f_q$ 及固定有限导数族全盘单值亚纯。所选 $0$ 纤维是已证明的 Taylor 芽，三个 saddle 纤维是各自真实好叶；没有用其它叶的局部值替代当前继续历史。

这种映射确实可以同时取到全部三个 saddle 和 $1/16$，所以不属于“投影完全遗漏某一个实际奇值”的基线排除类。缩盘可保留全部选定点并得到有限边界能量。然而其 $\phi'(0)$、能量及全部嵌入的平均仍未获得所需定量控制；其它嵌入若没有相应的 $\alpha_i=0$，仍必须使用它们自己的条件 (11)。

这给出一个合法的下一步映射族，同时保留两个尚须实际证明的责任：各嵌入允许哪些整数纤维，以及这些同一映射的完整 CDT 预算。它没有宣称已自动填满所有叶上的四个奇值。

## 依赖

- `integer-holomorphic-return-synthesis.md`：三个 $P_j$、相对平移转换、固定 $D_+$ 和前缀分母不增。
- `homogeneous-saddle-generated-module.md`：三个 saddle 各自的实际循环性。
- `moment-primal-elementary.md`：完整初等核以及 $D_+C$ 没有非零 Laurent 多项式。
- `source-compressed-origin-reconstruction.md` §2：原 raw residue 的全参数数值 $-33/2$；§§3–4：实际参数 jet 及完整普通 kernel。
- 原 `ACTUAL_FULL_SOURCE_CLOSURE.md` §§4–6.1：完整 source、Euler、边界与 moment 耦合的实际方程。

---

# 第 19 篇：整数多叶的共同映射与容量界

独立原稿：route6-work/integer-return-cover-budget.md。

# 无限整数好叶之后的实际映射与一个统一容量上界

2026-10-18。输入为 `integer-holomorphic-return-synthesis.md` 已证明的固定四阶输出

\[
f_q=(\theta+1)^3(4\theta+3)a_q
\]

及一个实际整数返回词 $W_q$。本稿给出这族返回的真实全纯映射解释，并严格计算一类映射的导数上界。

**确定结论。** 若一个任意多叶全纯映射 $\phi:\mathbb D\to\mathbb C$ 满足 $\phi(0)=0$，并且同时遗漏 B 以外的两个实际 saddle，则

\[
\boxed{|\phi'(0)|<\frac1{100}.}
\tag{A}
\]

这个结论不要求 $\phi$ 单射，且不随它包含多少个原点／B 好返回叶而改变。对标准有限处单位盘，如果全部嵌入都使用这类映射，CDT 的正入口因此失败。

这个严格范围很关键：若映射在某个其它 saddle 的实际好叶上填补该值，便不属于两值完全遗漏的这一类。本稿没有排除这种更宽的共同映射。

## 1. 已经有的实际叶及其坏行

存在固定非零齐次输出 $g$ 和实际非零 $\nu(q)$，使

\[
W_q^nf_q=f_q+n\nu(q)g,
\qquad n\in\mathbb Z.
\tag{1.1}
\]

这些是互不相同的实际继续芽，全部在原点和初始 B 点全纯。固定一套实际 stems，另外两个 saddle 的坏行则为

\[
\alpha_i+n\beta_i,
\qquad
\alpha_i=\ell_i(a_q),\qquad
\beta_i=\nu(q)\ell_i\rho(R)h_B.
\tag{1.2}
\]

至少一个 $\beta_i$ 非零。否则 $g$ 在所有有限奇点全纯，在 $\infty$ 具有多项式增长，于是是多项式；而实际 $D_+C$ 没有非零 Laurent 多项式，矛盾。

当 $\beta_i\ne0$ 时，至多一个整数 $n$ 能填补第 $i$ 个 saddle；若初始 $\alpha_i=0$，这唯一可能整数就是 $0$。如果 $\beta_i=0$，则这个返回族在该 saddle 要么全部好、要么全部坏，依初始 $\alpha_i$ 而定。

这些结论在各嵌入中须分别使用。一个指定嵌入中的原周期关系不保证其它嵌入也在 B 好；整数词只保持它们各自原有的 B 行。

## 2. 有限返回树确实给合法多叶映射

固定一个有限集合 $F\subset\mathbb Z$，含 $0$。考虑 $f_q$ 的实际解析继续曲面：在所有普通点使用原微分方程的继续芽，并在 (1.1) 指定的原点和 B 好芽处补入相应全纯坐标盘。暂不补入另外两个 saddle 或 $1/16$。

在这个曲面上，$(1.1)$ 的不同原点芽是不同的点；即使函数值偶然相同，它们作为全纯芽仍因 $g\ne0$ 而不同。实际 $W_q$ 路径把这些点连接起来。取一个连接所选有限原点和 B 点的紧嵌入树，再取足够薄的 Jordan 邻域 $U_F$。其投影

\[
\pi:U_F\longrightarrow
\mathbb C\setminus\{r_1,r_2,1/16\}
\]

是全纯且局部双射，但一般不是全局单射。可以使邻域只碰到已验收的原点／B 填补点；其它潜在纤维是局部离散的，紧树附近只须避开有限多个。

把 $U_F$ 作 Riemann 映射，令 $\psi_F:\mathbb D\to U_F$ 把 $0$ 送到原初始点，定义

\[
\phi_F=\pi\circ\psi_F.
\tag{2.1}
\]

则 $\phi_F(0)=0$、$\phi_F'(0)\ne0$，而实际继续的 $f_q\circ\phi_F$ 在全盘全纯。这不是把各点的好值任意拼接：每个局部图都属于同一个实际解析继续曲面，连接由真实整数词给出。

同一映射对任何固定有限阶 Euler 导数族亦合法。这里投影在 $U_F$ 处处局部双射，所以这些导数作为该曲面上的函数也是全纯的。若改用更一般有临界点的映射，仍可通过链式法则得到亚纯拉回，但必须保留那些临界点的实际费用。

有限集合中的所有指定点在参数盘中有有限多个已选原像。取足够接近 $1$ 的共同 $0<\rho<1$，使它们均落在 $|u|<\rho$；再用 $\phi_F(\rho u)$。这样仍保留全部选定叶，映射与函数在闭盘邻域有定义，所需有限边界能量可合法核算。此步只把导数再乘一个小于 $1$ 的因子。

因此有限、任意多叶的合法映射确实存在。但它们全部属于下面的统一容量上界。

## 3. 两值遗漏的 Landau 上界

在曲率 $-1$ 的规范中，$\mathbb D$ 的双曲密度为 $2/(1-|u|^2)$。记 $\lambda_{01}$ 为 $\mathbb C\setminus\{0,1\}$ 的密度。Hempel–Jenkins 下界是

\[
\lambda_{01}(z)\ge
\frac1{|z|\bigl(|\log|z||+K\bigr)},
\qquad
K=\frac{\Gamma(1/4)^4}{4\pi^2}.
\tag{3.1}
\]

由 Schwarz–Pick，它等价地给出：若 $F:\mathbb D\to\mathbb C\setminus\{0,1\}$ 全纯，则

\[
|F'(0)|\le2|F(0)|\bigl(|\log|F(0)||+K\bigr).
\tag{3.2}
\]

可直接核查的原研究论文来源是 Kim–Ma–Ma，*Estimates of the hyperbolic metric on the twice punctured plane*，Ann. Acad. Sci. Fenn. Math. **40** (2015), 875–887，式 (1.2)–(1.3)：[论文 PDF](https://www.acadsci.fi/mathematica/Vol40/vol40pp875-887.pdf)。它明确使用上述曲率及导数规范。

现设 $0<a<b$、$b>2a$，且 $\phi(0)=0$、$\phi$ 遗漏 $a,b$。对

\[
F(u)=\frac{\phi(u)-a}{b-a}
\]

应用 (3.2)，其中 $F(0)=-a/(b-a)$。得到

\[
\boxed{|\phi'(0)|\le
2a\left(\log\frac{b-a}{a}+K\right).}
\tag{3.3}
\]

这是对全部全纯多叶映射的界，不依赖单射的四分之一定理。

## 4. 原三个 saddle 给出严格 $1/100$ 门槛

原 saddle 是同一精确三次式

\[
1-385277200z+707092545536z^2-17592186044416z^3=0
\tag{4.1}
\]

的三个正根，依次记 $r_B<a<b$。直接的有理符号检查给出三个不相交隔离区间

\[
\frac1{400000000}<r_B<\frac1{380000000},
\quad
\frac1{2000}<a<\frac1{1800},
\quad
\frac1{26}<b<\frac1{25}.
\tag{4.2}
\]

每组端点的三次式值异号；因为总次数为 $3$，三组各恰有一个根。这些是有理精确隔离，不依赖浮点根的排序。

因此 $b>2a$，且

\[
\frac{b-a}{a}<\frac ba<80.
\]

严格的常数界为 $K<9/2$、$\log80<9/2$。代入 (3.3) 得

\[
|\phi'(0)|<\frac2{1800}\left(\frac92+\frac92\right)
=\boxed{\frac1{100}}.
\tag{4.3}
\]

`integer_return_cover_bound.py` 保存了 (4.2) 全部有理端点值，并以 $160$ 位 Arb 包围核验上述两个常数界。证书 `integer-return-cover-bound.json` 还给出一个稍小的统一上界

\[
\frac{K+\log80}{900}
\in 0.00973211762791870543327025300051980333\ldots,
\tag{4.4}
\]

其严格区间半径小于 $9\cdot10^{-50}$。主结论只使用 (4.3) 的简单有理界。

## 5. 对共同算术 holonomy 预算的实际影响

若各嵌入 $\sigma:K\hookrightarrow\mathbb C$ 的合法映射都遗漏上述两个实际 saddle，则

\[
\boxed{S_K=\frac1{[K:\mathbb Q]}
\sum_\sigma\log|\phi_\sigma'(0)|
<-\log100.}
\tag{5.1}
\]

在当前标准有限处单位盘及非负分母费用的 CDT 证书中，所需正入口 $S_K>\tau\ge0$ 已不成立。增大有限返回集合 $F$、增加同一 $W_q$ 的整数幂，或者在这些映射中增加分歧，都不能跨过 (5.1)，只要投影仍完全遗漏这两个值。

因此后续一个明确且可检验的必要改变，是让至少某些嵌入的共同映射实际填补 $a$ 或 $b$ 的某个合法纤维，或者同时改变有限处图册并计入其完整费用。前一种改变必须在那些纤维上满足 (1.2) 以及所有函数的真正局部条件，不能用“另一个整数 $n$ 的叶在此处好”替换当前纤维的实际继续历史。

本稿没有把 (5.1) 推广到任意 Source 映射，也没有把 $20$ 维齐次商当作算术族秩。已经解决的是实际整数好返回；这个统一容量界进一步说明最直接的“填 0 和 B，完全避开另外两个 saddle”的映射族仍不能完成最终负预算。

---

# 第 20 篇：原算术芽全部有限处的独立审计

独立原稿：route6-work/ray-arithmetic-certificate-audit.md。

# 原实际 a_q 的全有限处分母及四阶、五阶 Euler 输出

2026-10-18。独立审查冻结的 good-prime、pure-conductor、mixed-conductor 与 Hermite 有限处原稿，并补写一个只用有限 Newton 泛函的 good-prime 证明。所有赋值均直接作用于原代数系数；不使用任何真实或 p-adic 周期的零关系。

**结论。** 本轮构造的原 $a_q=-M^4\theta^4U_2$ 与 ray 报告的算术对象完全相同。四阶输出

\[
f_4=(\theta+1)^3(4\theta+3)a_q
\]

把其原 $(k+1)^{-4}$ 分母精确约掉三次；五阶输出

\[
f_5=(\theta+1)^4(4\theta+3)a_q
\]

将该因子完全约掉。经下述整数变量缩放及固定清除后，$f_5$ 的任意多个 Euler 导数都共享两列 LCM 证书 $(B_*,B_*)$。这给出了实际原输入的完整有限处上界；不是实际最小分母的断言，也不包含 holonomy 能量预算。

## 1. 对象同一性和固定尺度

固定 $M\ge3$、原整数方向 $q$，令

\[
c(r)=\sum_{a\in I_M}q_a\frac{\sin(2\pi ar/M)}{\sin(2\pi/M)}
\in\mathcal O_K,\qquad K=\mathbb Q(\zeta_M+\zeta_M^{-1}).
\]

$c$ 是奇的 $M$ 周期序列，$c(0)=0$、$\sum_{r=1}^{M-1}c(r)=0$。设

\[
D_k(t)=\prod_{j=1}^k(t+(Mj)^2),\qquad
A_k=\mathcal M_0\left(t^2\frac{D_k(t)^6}{D_{2k}(t)}\right),
\]

\[
\gamma_k=\frac{(4k+1)!}{M^{8k}(k!)^{12}(k+1)^4},
\qquad a_k=-\gamma_kA_k\quad(k\ge1),\qquad a_0=0.
\tag{1.1}
\]

这里 $\mathcal M_0$ 是原 Bernoulli／有限 harmonic 泛函，不是另选的比例相同对象。原 Pearson 记号满足 $u_{d,k}=(-1)^dA_k$；`ACTUAL_FULL_SOURCE_CLOSURE.md` §2 (2.2) 给

\[
U_{d,k}=\frac{\gamma_k u_{d,k}}{(Mk)^{2d}},
\qquad -M^{2d}k^{2d}U_{d,k}=(-1)^{d+1}\gamma_kA_k.
\]

在 $d=2$，这正是本轮使用的

\[
\boxed{a_q(z)=-M^4\theta^4U_2(z)=\sum_{k\ge1}a_kz^k.}
\tag{1.2}
\]

没有剩余的 $M^2$、正弦归一化或 Tate 常数可另行省略。原关系 $a_q+\Xi(q)b=g_q$ 与这里的同一性相容，但以下算术证明不需要 $\Xi(q)=0$。

## 2. good primes 的有限 Newton 泛函：自含的整性输入

令 $\mathfrak p\mid p$，规范 $v_{\mathfrak p}(p)=1$。对 $p\nmid M$ 定义形式级数

\[
\mathscr A_q(T)=
\frac{\sum_{r=1}^{M-1}c(r)(1+T)^r}{1-(1+T)^M}.
\tag{2.1}
\]

分子因奇性被 $T$ 整除；分母除去 $T$ 后常数项为 $-M$，在该有限处为单位。因此

\[
[T^j]\mathscr A_q(T)\in\mathcal O_{K,\mathfrak p}
\quad\text{对全部 }j\ge0.
\]

在多项式空间上定义线性泛函

\[
\eta_q\binom{x}{j}=[T^j]\mathscr A_q(T).
\]

任一在 $\mathbb Z_p$ 上整数值的多项式，其有限 Newton 系数由有限差分给出，全部在局部整数环中。因此 $\eta_q$ 将这种多项式送到局部整数。这里仅需要有限线性组合，无须先建立对全部连续函数的测度理论。

由 Bernoulli 生成式直接有

\[
\mathscr A_q(e^t-1)=\sum_{n\ge0}\mu_n\frac{t^n}{n!},
\quad
\mu_n=-\frac{M^n}{n+1}
\sum_{r=1}^{M-1}c(r)B_{n+1}(r/M).
\]

所以 $\eta_q(x^n)=\mu_n$，并且原 polynomial 泛函恰为

\[
\boxed{\mathcal M_0(F)=\eta_q\left(\frac d{dx}[xF(-x^2)]\right).}
\tag{2.2}
\]

特别，任何原整数系数多项式 $F$ 的 $\mathcal M_0(F)$ 在 good prime 整。对一般整数值多项式仍须支付求导损失；不能把 (2.2) 的一阶 distribution 错当有界测度。下节完整支付这项费用，包括 good $p=2$。

## 3. 同一个实际 A_k 的 factorial 内容与两次 LCM 损失

记

\[
F_k(t)=t^2D_k(t)^6,\quad E=6k+2,\quad C_k=(k!)^{12},
\quad T_k=\max(2Mk,12k+5).
\]

平方节点恒等式

\[
D_k(-M^2x^2)=M^{2k}(k!)^2
\binom{k-x}{k}\binom{k+x}{k}
\]

证明 $F_k(-M^2x^2)/C_k$ 在所有整数 $x$ 上取整数值。先做实际多项式除法

\[
F_k(t)=D_{2k}(t)Q_k(t)+U_k(t),\qquad\deg U_k<2k.
\]

不能在这一步把有真实 poles 的 $F_k/D_{2k}$ 放入 (2.2)。

令 $W(x)=xF_k(-M^2x^2)$，用连续节点多项式

\[
(x+2k)_{4k+1}=x\prod_{j=1}^{2k}(x^2-j^2)
\]

除它，所得 quotient 恰为 $M^{4k}Q_k(-M^2x^2)$。余式 $xU_k(-M^2x^2)$ 次数小于 $4k+1$，所以没有额外修正。

一般的有限 Newton 除法恒等式为：若 $W/C$ 整数值、$\deg W\le L$，则除以 $(x-b)_s$ 的 quotient 为

\[
\sum_{j=s}^{L}
\frac{\Delta^jW(b)}{s!\binom js}
\binom{x-b-s}{j-s}.
\tag{3.1}
\]

Legendre 公式中每层 floor 差是 $0$ 或 $1$，故 $v_p\binom js\le\lfloor\log_pj\rfloor$。对本对象取 $L=12k+5$、$s=4k+1$，并使用 $M$ 在 good prime 为单位，得到

\[
v_pQ_k(-x^2)\ge
12v_p(k!)-v_p((4k+1)!)-\lfloor\log_p(12k+5)\rfloor
\quad(x\in\mathbb Z_p).
\]

Newton 导数恒等式

\[
\frac d{dx}\binom{x}{j}
=\sum_{a=1}^{j}\frac{(-1)^{a-1}}a\binom{x}{j-a}
\]

使 degree 至多 $L'$ 的整数值多项式求导至多损失 $\lfloor\log_pL'\rfloor$。这里 $xQ_k(-x^2)$ 的次数至多 $8k+5$。结合 (2.2)，polynomial part 因而满足

\[
v_{\mathfrak p}\mathcal M_0(Q_k)\ge
12v_p(k!)-v_p((4k+1)!)
-\lfloor\log_p(12k+5)\rfloor-\lfloor\log_p(8k+5)\rfloor.
\tag{3.2}
\]

剩余 poles 逐项处理。对 $s_j=-(Mj)^2$，直接相乘有

\[
D_{2k}'(s_j)=
\frac{(-1)^{j-1}M^{4k-2}(2k-j)!(2k+j)!}{2j^2}.
\]

其整除 $M^{4k-2}(4k)!$。由于 $F_k(s_j)\in C_k\mathbb Z$，residue $\rho_j=F_k(s_j)/D_{2k}'(s_j)$ 满足

\[
v_p\rho_j\ge12v_p(k!)-v_p((4k)!).
\]

有限端点 $H_{Mj}=\sum_{n\le Mj}c(n)/n^2$ 满足
$v_{\mathfrak p}H_{Mj}\ge-2\lfloor\log_p(2Mk)\rfloor$。实际常数分解是

\[
A_k=\mathcal M_0(Q_k)-\sum_{j=1}^{2k}\rho_jH_{Mj}.
\]

这同时支付所有未消去 poles，包括邻近 pole 的余类。与 (3.2) 合并，得到完整 entry 结论

\[
\boxed{v_{\mathfrak p}(A_k)\ge
12v_p(k!)-v_p((4k+1)!)-2\lfloor\log_pT_k\rfloor
\quad(p\nmid M).}
\tag{3.3}
\]

这是原 good-prime 内容稿 §§4–5 对实际 entry $i=j=0,N=k,J=2k,d=2$ 的特化。没有把矩阵阶 $h=k$ 的统一最坏 degree 错加到该单 entry 上。

## 4. conductor primes 的常数界

本节复核原 pure/mixed 桥对同一 $A_k$ 的适用性。置 $r=2+4k>0$。对 $p^a\Vert M$，令

\[
B_p=
\begin{cases}
2a-1,&M=p^a,\\
2\lceil\log_p(2m)\rceil,&M=p^am,\ m>1.
\end{cases}
\tag{4.1}
\]

则对全部 $k\ge1$、全部 $\mathfrak p\mid p$ 有

\[
\boxed{v_{\mathfrak p}(A_k)\ge-B_p.}
\tag{4.2}
\]

### 4.1 pure conductor

当 $M=p^a$，$c$ 在 $\mathbb Z_p$ 上是按模 $M$ 定义的局部常函数，且在 $M\mathbb Z_p$ 恒零。对 poles $j\in M\mathbb Z$，函数 $c(x)/(x-j)$ 在非零余类使用该表达式，在零余类定义为零；它确实局部解析。

Volkenborn 积分的有限 translation 恒等式给出精确 pole assignment

\[
X_p-H_j,\qquad X_p=I_V[c(x)/x].
\]

两个相反 poles 的积分相等，所以在 $p=2$ 的 partial fraction 中出现的 $1/2$ 精确消去。polynomial part 由 Bernoulli 定义给
$\mathcal M(F)=-I_V[xc(x)F(-x^2)]$，因此在整个指定 rational 定义域

\[
\mathcal M_{X_p}(R)=A(R)+X_pB(R).
\tag{4.3}
\]

在余类 $b+M\mathbb Z_p$，$v_p(b)\le a-1$。展开参数 $M/b$ 至少有一阶正赋值；由 $pB_n\in\mathbb Z_p$，逐项积分合法且规范后的内和整，得到

\[
v_{\mathfrak p}(X_p)\ge-2a+1,
\qquad v_{\mathfrak p}\mathcal M_{X_p}(R_k)\ge-a
\quad(r>0).
\]

所需基本 Bernoulli 界本身可由整数幂和归纳证明：$\sum_{x=0}^{p^n-1}x^j$ 被 $p^{n-1}$ 整除，归一化后趋于 $B_j$。它包含 $p=2,j=1$，不需要假定额外约消。

全部 residues 的和 $B(R_k)$ 是 $R_k$ 在无穷远的 $t^{-1}$ 系数。因

\[
R_k(t)=t^r\frac{\prod_{j\le k}(1+M^2j^2/t)^6}
{\prod_{j\le2k}(1+M^2j^2/t)},
\]

它属于 $\mathbb Z$，甚至被 $M^{2r+2}$ 整除。用 (4.3) 返回实际代数常数 $A_k$，即得安全下界 $-2a+1$。整个证明不将 $X_p$ 等同于真实 $\Xi(q)$。

### 4.2 mixed conductor，包括 m=2

写 $M=P m$、$P=p^a$、$(p,m)=1$、$m>1$。原 primitive Fourier 字母的 prime-to-p 阶均为 $m$。根权 ball weights

\[
\nu_z(b+p^n\mathbb Z_p)=\frac{z^b}{1-z^{p^n}}
\]

由有限几何和兼容，分母为局部单位。对原反字母配对，即使 $\delta=\zeta_M-\zeta_M^{-1}$ 不是单位，也先通分：分子是两个 $z^j-z^{-j}$ 的和，各自除以 $\delta$ 后为整数 Chebyshev 值。因此原配对测度 $\eta_q$ 范数至多 $1$。这一步包括 $m=2$；不能先粗除非单位 $\delta$ 就宣称失去整性。

令 $\Omega=\mathbb Z_p\setminus P\mathbb Z_p$。所有 poles 均在被删去的余类中，故

\[
I_\Omega(R)=\int_\Omega\frac d{dx}[xR(-x^2)]\,d\eta_q,
\quad Y=\int_\Omega x^{-2}\,d\eta_q
\]

合法，且 $v(Y)\ge-2(a-1)$。有限 translation 给 pole 值 $Y-H_j^\Omega$，包括相反 poles 的 $p=2$ 精确配对。

把原反对称整数权按模 $m$ 求准确 fiber sums，得到下层整数方向 $q'$。$m\ge3$ 时，令

\[
\alpha=\frac{\zeta_M^P-\zeta_M^{-P}}{\zeta_M-\zeta_M^{-1}},
\qquad v_{\mathfrak p}(\alpha)=0.
\]

在 $P\mathbb Z_p$ 的测度拉回给 $\alpha\eta_{m,q'}$；逐 polynomial 与 simple-pole 基核对，得到精确等式

\[
A_k^{(M,q)}=\alpha P^{2r}A_k^{(m,q')}+E_k,
\quad E_k=I_\Omega(R_k)-YB(R_k).
\tag{4.4}
\]

在每个非零余类，$R_k(-x^2)=b^{2r}U((x-b)/b)$ 的系数全整；求导只乘整数，且展开参数至少有一阶正赋值。因 $r>0$，$I_\Omega(R_k)$ 整。由 $B(R_k)\in M^{2r+2}\mathbb Z$，$YB(R_k)$ 也整。因此 $E_k$ 整。

$m=2$ 时反对称 fiber sums 自动为零，(4.4) 的下层项直接省去，故原常数已经整。对 $m\ge3$，下层是 good-prime 问题：其 polynomial quotient 是整数系数，(2.2) 给整性；对 simple poles 直接清 derivative denominator 与 finite harmonic endpoints，得

\[
v(A_k^{(m,q')})\ge-v_p((4k)!)-2\lfloor\log_p(2mk)\rfloor.
\]

于是

\[
v(A_k^{(M,q)})\ge
\min\{2a(4k+2)-v_p((4k)!)-2\lfloor\log_p(2mk)\rfloor,0\}.
\]

使用

\[
v_p((4k)!)\le\frac{4k}{p-1},\quad
\lfloor\log_p(2mk)\rfloor
\le\lceil\log_p(2m)\rceil+\lfloor\log_pk\rfloor,
\]

以及 $8a-4/(p-1)\ge4$、$\lfloor\log_pk\rfloor\le k$，便得到 (4.2)。该常数界不要求 $q'=0$，也不扩大原实关系的 Galois 范围。

## 5. 归一化后精确取消 (k+1) 分母

由 (1.1)、(3.3)，good prime 的原系数满足

\[
v_{\mathfrak p}(a_k)\ge
-2\lfloor\log_pT_k\rfloor-4v_p(k+1).
\]

对 conductor prime，整数 multinomial 系数给

\[
12v_p(k!)-v_p((4k+1)!)\le8v_p(k!)\le\frac{8k}{p-1}.
\]

因此原系数的坏处费用由 $B_p$、$M^{8k}$、$p^{\lceil8k/(p-1)\rceil}$ 以及 $(k+1)^4$ 支付。

现在直接在实际系数上运算：

\[
[f_4]_k=(k+1)^3(4k+3)a_k
=-\frac{(4k+3)(4k+1)!}{M^{8k}(k!)^{12}(k+1)}A_k,
\tag{5.1}
\]

\[
[f_5]_k=(k+1)^4(4k+3)a_k
=-\frac{(4k+3)(4k+1)!}{M^{8k}(k!)^{12}}A_k.
\tag{5.2}
\]

所以不是仅继承旧上界，而是对全部有限处精确删除了这些分母。令 $L_x=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$，并令

\[
C_M=\prod_{p\mid M}p^{B_p},\quad
E_n=C_MM^{8n}\prod_{p\mid M}p^{\lceil8n/(p-1)\rceil}.
\]

则对所有 $1\le k\le n$，

\[
\boxed{E_n L_{T_n}^2 L_{n+1}\,[f_4]_k\in\mathcal O_K,}
\tag{5.3}
\]

\[
\boxed{E_n L_{T_n}^2\,[f_5]_k\in\mathcal O_K.}
\tag{5.4}
\]

这是全部前缀的共同清除，不是每个 $k$ 各自找到一个互不相容的分母。原 $a_k$ 的旧证书则在 (5.3) 中将 $L_{n+1}$ 换成 $L_{n+1}^4$。

## 6. 实际 CDT 两列输入及导数族

定义整数

\[
Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil},
\qquad B_*=\max(2M,17),
\]

并采用实际算术初始函数

\[
\boxed{F_q(z)=C_M f_5(Q_Mz).}
\tag{6.1}
\]

因为 $k\lceil8/(p-1)\rceil\ge\lceil8k/(p-1)\rceil$，变量缩放逐项支付全部 conductor 线性增长。又 $T_k\le B_*k$，所以对任意 $j\ge0$、所有 $1\le k\le n$，

\[
\boxed{L_{B_*n}^{2}\,[\theta^jF_q]_k\in\mathcal O_K.}
\tag{6.2}
\]

这里 $\theta^j$ 只把第 $k$ 系数乘 $k^j$；可对任何固定有限导数族同时使用同一个证书，特别包括本轮后续选取的 $21$ 个 Euler 导数。每行 profile 为

\[
\boxed{(B_*,B_*).}
\]

若保留四阶输出 $C_Mf_4(Q_Mz)$，安全 profile 为 $(B_*,B_*,2)$，因为 $k+1\le2k$。两个版本的输出名称与费用必须分开；不能将五阶费用标到未额外微分的四阶对象上。

额外的 $\theta+1$ 保持此前整数好返回：已证四阶 source-free 输出空间没有任何非零 Laurent 多项式，故该算子在其中单射，保留返回差的非零及独立性；它在原点和 B 都普通，保持全纯。算术缩放将对应路径整体缩放，不改变其整数回路词。新增这一阶并不自动产生共同 holonomy 容量。

## 7. 来源绑定与审计范围

以下四份原始文件已经本地逐字节核 SHA-256，均来自固定仓库提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad`：

| 原文 | SHA-256 |
|---|---|
| ACTUAL_SQUARE_BASIS_CONTENT_AND_GLOBAL_BUDGET_ZH.md | e04a398b8d3db314a5d8fd6d8829b25088944c85ab197873feca6bbecb08cbdb |
| PURE_CONDUCTOR_POLE_ASSIGNMENT_AND_CONSTANT_CLEARING_ZH.md | aaa29b5789b4fe967af8305772dfe51710687fd7d6562f03f784bca23915a75e |
| MIXED_CONDUCTOR_SUPPORT_AND_ACTUAL_CONSTANT_CORE_ZH.md | f3cc4b17cdec3ed7ffaf2ed8f315656787a4d3ff853f5bd19f538eb072f233bb |
| PADIC_HERMITE_MOMENTS_CONTENT_AND_POLE_BOUNDARY_ZH.md | 45fab2b04e1e7e885c60131fadc49c233202b51a8a11df02205227e772af948e |

审计另核 `ACTUAL_FULL_SOURCE_CLOSURE.md` §2 的原源／矩尺度及 ray 重建稿 §§2、4、10；第 2 节有限 Newton 泛函使 good-prime 输入不依赖历史 p-adic 测度的未展示细节。pure 和 mixed 的正确零余类、$m=2$、$p=2$、原常数减去局部 $X_pB/YB$ 的项均已保留。

本稿没有重复旧有限 QA，也没有用数值扫描证明无穷阶整性。一般性来自上面的全阶多项式、局部余类与精确系数恒等式。已经处理的是原 $F_q$ 及其导数的全部有限处分母上界；尚待证明的是实际共同映射及其完整 CDT 不等式，二者不能再混称为同一未处理项。

---

# 第 21 篇：实际21行、完整分母及单遗漏值能量障碍

独立原稿：route6-work/source-derivative-cdt-budget.md。

# 实际 Source 的 21 项导数包、完整有限处和单遗漏值能量障碍

2026-10-18。本稿把已经得到的真实整数好返回接到一个明确的算术函数包；同时给出比单叶或双遗漏值容量限制更广的 CDT 能量排除。它仍未声称完成 Milnor 猜想。

## 1. 固定最终算术对象

固定 \(M\ge3\) 及已清为整数的非零原方向 \(q\)。采用原周期关系和 Cauchy 源的固定规范：

\[
a_q+\Xi(q)b=g_q,\qquad
a_q\in K[[z]],\quad K=\mathbb Q(\zeta_M+\zeta_M^{-1}),
\]

\[
\Xi(q)=\frac{2\mathcal V_M(q)}{\sin(2\pi/M)}.
\tag{1.1}
\]

不把 \(\Xi\) 当作一个可逐嵌入施加 Galois 的代数数。假设只为指定嵌入的 \(\Xi(q)=0\)。

`integer-holomorphic-return-synthesis.md` 已用实际有限整数 words 证明：

\[
D_+=(\theta+1)^3(4\theta+3)
\]

作用后的原函数有一个非平凡返回 \(W\)，保持原点 Taylor 及指定 B 正则；全部 \(W^n\)、\(n\in\mathbb Z\)，仍具有这两个性质。为精确清掉原 \(d=2\) 系数中的剩余 \((n+1)^{-1}\)，现在再使用一个固定 Euler 因子，定义

\[
\boxed{\widehat D=(\theta+1)^4(4\theta+3),\qquad
\widehat f_q=\widehat D a_q.}
\tag{1.2}
\]

这个增加不损失已合成的非零返回。确切地，\(D_+C\) 的任何非零函数不是 Laurent 多项式，见该稿 §1.1；所以 \(\theta+1\) 在这个空间上单射。它在 B 普通，亦保留全纯性。因此同一个实际 \(W\) 给

\[
W^n\widehat f_q=\widehat f_q+n\nu(q)\widehat g,
\quad \widehat g\ne0,
\tag{1.3}
\]

其中 \(\widehat g\) 在 0 和 B 全纯。没有再增加整数路径假设。

设

\[
Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil}.
\tag{1.4}
\]

最终算术输入为

\[
\boxed{F_q(x)=A_M\,\widehat f_q(Q_Mx),}
\tag{1.5}
\]

其中明确的固定正整数 \(A_M\) 在第 3 节给出。固定乘数影响初始高度常数，不改变 Taylor 前缀的指数率。变量缩放 \(Q_M\) 则必须在全部 maps 和能量中保留。

## 2. 真正的算术标量秩至少 21

这是实际标量函数的结论，不把一个状态实现的维数直接用作 CDT 的行数。

`moment-saddle-generated-module.md` 已证明，原 \(h_B\) 的 monodromy 循环模为 23 维；其 elementary 核为

\[
J=\operatorname{span}_{\mathbb C}\{z^{-1},z^{-1}\log z,z^{-3/4}\}.
\]

\(\widehat D\) 在该模上的核仍恰为 \(J\)，所以

\[
\dim\widehat DC=20.
\tag{2.1}
\]

全方向检测提供真实 source-preserving commutator \(C_*\)，只由 \(M_0,T_B,T_{16}\) 构成，且

\[
C_*a_q-a_q=\nu(q)h_B,\qquad \nu(q)\ne0.
\tag{2.2}
\]

固定单值微分算子与继续交换，故 \(\widehat f_q\) 的 monodromy 轨道张成空间包含 \(\nu\widehat DC\)，已经有 20 维。

再证明 \(\widehat f_q\) 不在这个 20 维空间中。关系假设和 canonical Taylor 输入给

\[
M_0\widehat f_q=T_B\widehat f_q=\widehat f_q.
\]

若 \(T_{16}\widehat f_q=\widehat f_q\)，则构成 \(C_*\) 的三个生成元都固定它，故 \(C_*\) 也固定它，矛盾于 (2.2) 的非零微分像。因此

\[
T_{16}\widehat f_q\ne\widehat f_q.
\tag{2.3}
\]

另一方面，\(T_{16}\) 在整个 source-free \(\widehat DC\) 上恒等。所以轨道张成空间的维数至少为 21。

任何系数在 \(\mathbb C(x)\) 的 scalar 微分算子若湮灭 \(F_q\)，亦湮灭它的全部 monodromy 延拓；其解空间维数不超过算子阶数。因此最小阶至少 21。\(\partial_x\) 与 \(\theta_x=x\partial_x\) 给同一阶数过滤，得到实际独立函数族

\[
\boxed{F_q,\ \theta_xF_q,\ \ldots,\ \theta_x^{20}F_q
\quad\text{在 }\mathbb C(x)\text{ 上线性无关}.}
\tag{2.4}
\]

它们都在 \(K[[x]]\)，都是 holonomic。独立性已在指定嵌入证明，因实际 Taylor 系数及有理关系的系数下降，等价的 \(K(x)\) 独立性在每个嵌入保持。此处没有要求其它 \(\Xi_\sigma\) 为零。

## 3. 同一个函数包的全部有限处：两列 LCM

### 3.1 原对象与原内容证书的精确匹配

沿用 ray 原规范

\[
a_n=(-1)^{d+1}\gamma_n\,\mathcal M_0
\left(t^d\frac{D_n(t)^6}{D_{2n}(t)}\right),
\quad
\gamma_n=\frac{(4n+1)!}{M^{8n}(n!)^{12}(n+1)^{2d}}.
\tag{3.1}
\]

完整 Source 闭合稿中 \(u_{d,n}=(-1)^d\mathcal M_0(\cdots)\)，归一 moment 为 \(U_{d,n}=\gamma_nu_{d,n}/(Mn)^{2d}\)。所以

\[
-M^{2d}n^{2d}U_{d,n}=a_n.
\tag{3.2}
\]

在 \(d=2\) 时这正是 (1.1) 中的 \(a_q=-M^4\theta^4U_2\)，没有遗漏或新增一个 \(M\) 因子。

原实际 good-prime 内容证书是仓库

`research/structural-period/good-prime-actual-content/ACTUAL_SQUARE_BASIS_CONTENT_AND_GLOBAL_BUDGET_ZH.md`

的 §§4–5，配合原 pure/mixed conductor 证书和 ray 稿 §4。其版本已按登记 SHA 精确取回，本轮进行了独立检查。它给出所有有限处的统一前缀上界：若 \(D_n^{\rm lcm}=\operatorname{lcm}(1,\ldots,n)\)，

\[
T_n=\max(2Mn,12n+5),
\]

\[
C_M M^{8n}\prod_{p\mid M}p^{\lceil8n/(p-1)\rceil}
\bigl(D_{T_n}^{\rm lcm}\bigr)^2
\bigl(D_{n+1}^{\rm lcm}\bigr)^4
\tag{3.3}
\]

清掉 \(a_1,\ldots,a_n\) 的全部分母。其中

\[
C_M=\prod_{p\mid M}p^{B_p},\quad
B_p=\begin{cases}
2a-1,&M=p^a,\\
2\lceil\log_p(2m)\rceil,&M=p^am,\ m>1.
\end{cases}
\tag{3.4}
\]

关键不是仅把 (3.3) 当作不透明的大整数：原逐项证明把 \((n+1)^{-4}\) 精确定位在 (3.1) 的 \(\gamma_n\)。因此乘 (1.2) 的系数因子

\[
(n+1)^4(4n+3)
\tag{3.5}
\]

后，那四次分母全部消去。坏素数的指数部分由 \(Q_M^n\) 支付，因为

\[
n\lceil8/(p-1)\rceil\ge\lceil8n/(p-1)\rceil.
\]

故逐项有完整整性

\[
\boxed{C_M Q_M^n\bigl(D_{T_n}^{\rm lcm}\bigr)^2
[z^n]\widehat f_q(z)\in\mathcal O_K.}
\tag{3.6}
\]

这同时处理 \(p\mid M\)、\(p\nmid M\) 和每个上方素理想，不是只处理 raw Source 的有限坏素数。

### 3.2 把仿射下标改成标准 CDT 两列

任取固定 \(\varepsilon>0\)，令

\[
B_{M,\varepsilon}=\max(2M,12+\varepsilon),
\quad n_0=\lceil5/\varepsilon\rceil,
\quad A_M=C_M\bigl(D_{T_{n_0}}^{\rm lcm}\bigr)^2.
\tag{3.7}
\]

\(n\ge n_0\) 时，\(T_n\le B_{M,\varepsilon}n\)；较小的有限系数由 \(A_M\) 清除。所以 (1.5) 满足

\[
\boxed{\bigl(D_{\lfloor B_{M,\varepsilon}n\rfloor}^{\rm lcm}\bigr)^2
[x^n]F_q(x)\in\mathcal O_K\quad(n\ge1).}
\tag{3.8}
\]

\(\theta_x^j\) 只把第 \(n\) 个系数乘整数 \(n^j\)，故 (3.8) 同时清除第 2 节的全部 21 个函数。完整 CDT 阵列恰为 21 个相同行：

\[
(B_{M,\varepsilon},B_{M,\varepsilon}).
\tag{3.9}
\]

例如可取 \(\varepsilon=1\)、\(B=\max(2M,13)\)。也可取 \(\varepsilon=1/M\)，此时 \(n_0=5M\)，明确得到 \(B=\max(2M,12+1/M)\)。进一步令 \(\varepsilon\) 任意小，表示的是一族各自合法的固定证书，不能把未支付的 \(+5\) 直接删除。

这些是已证上界，未声称等于 \(F_q\) 的最优方向专属分母率。

## 4. 21 个导数与同一真实全盘 map

### 4.1 从一个实际 scalar 到全部亚纯导数

若某个全纯 \(\phi:(\mathbb D,0)\to(\mathbb C,0)\)、\(\phi'(0)\ne0\)，使指定分支 \(F_q\circ\phi\) 全盘单值亚纯，则其全部导数也在同一 map 上亚纯。确切地，初始局部恒等式

\[
(\theta_xF_q)\circ\phi
=\frac{\phi}{\phi'}\,(F_q\circ\phi)'
\tag{4.1}
\]

的右侧是全盘亚纯函数，并给出该导数芽的唯一继续。迭代 (4.1) 处理全部 20 阶。因此不再需要对 21 个导数分别寻找共同叶。在 \(\phi'=0\) 而 \(\phi\) 的值为原方程普通点时，(4.1) 表面的分母必可去：实际 ODE 解在该基点仍有全纯芽，其实际导数亦全纯。真正的极点只能位于原有限登记点的原像上。

反之，21 个函数共同合法当然包含第一个 \(F_q\) 合法。所以这个包的共同 map 条件精确等于原 scalar 的全盘亚纯条件。

### 4.2 用同一个整数多项式满足数域原印的全纯要求

这里必须区别两条原文条款：Theorem 2.5.1 在 \(\mathbb Q\) 上明确允许全盘**亚纯** pullback；作者的数域 Remark 8.2.42 原印要求全部 pullback 的 Taylor 芽在 \(|z|<1\) 收敛，即全盘**全纯**。本稿不把后者未经证明地改写成亚纯版本。下面给出一个固定的、全参数有效的多项式修补，恰好满足原印条件。

原完整 \(d=2\) realization 在 `ACTUAL_FULL_SOURCE_CLOSURE.md` §6.1 的现有 \(\theta\)-companion 坐标中就是 Fuchsian，且 \(a_q=-M^4\theta^4U_2\) 是这个完整状态的常数输出行。全部有限残基的最低特征值有如下统一界：

| 基点 | 完整状态的最低实指数 | \(\theta^j\widehat D a_q\)、\(0\le j\le20\)，的最低实指数界 |
| --- | ---: | ---: |
| \(0\) | \(-9/4\) | \(-9/4\) |
| 任一 saddle | \(-14\) | \(-39\) |
| \(1/16\) | \(-33/2\) | \(-83/2\) |

各项可直接由原矩阵核验。原点 moment 块最低为 \(-5/4\)，raw value/jet 块最低为 \(-1\)，常数边界为 \(0\)；inverse-Euler 链的指数就是原强迫有理函数的分母根。§7 的显式安全分母 (7.2) 列出这些根，全部不小于 \(-9/4\)。原点残基按这些块三角排列，所以谱是其并集。每个 saddle 的完整残基秩一、非零特征值为 \(-14\)。在 \(1/16\)，每个 raw value 块的谱为 \(0,-33/2\)，一阶参数 jet 是这两个块的下三角扩张；其余完整块和耦合在此普通，故最低仍为 \(-33/2\)。这最后一个谱界本身不需要先使用半单性或无日志结论。

\(\widehat D\theta^j\) 总 Euler 次数最多 \(25\)。在非零有限点，每次 Euler 微分使局部幂指数至多下降 \(1\)；在原点则不使幂指数下降。这证明表中最后一列。正则奇点的局部 Frobenius 展开只附加有限次 \(\log t\) 因子，因此选择严格大于 \(83/2\) 的整数就同时控制每条继续分支。此界与 \(M,q\)、路径及原像的分歧阶数无关。

令

\[
\Delta(z)=1-385277200z+707092545536z^2-17592186044416z^3,
\]

\[
\boxed{P_M(x)=\bigl[x(1-16Q_Mx)\Delta(Q_Mx)\bigr]^{42}
\in\mathbb Z[x].}
\tag{4.1a}
\]

四个非零登记点及 \(0\) 在方括号内均是简单零点。若 \(\phi(u_0)=s\) 是其中之一，且 \(\phi(u)-s\) 在 \(u_0\) 的零点阶数为 \(e\ge1\)，上表中的最坏幂与 \(P_M\circ\phi\) 的零点阶数同时乘 \(e\)。于是

\[
(P_M\theta^jF_q)\circ\phi
=O\!\left(|u-u_0|^{e/2}(1+|\log|u-u_0||)^c\right),
\]

可以用某个依赖这条局部解的有限 \(c\)；任何更弱的严格正幂界也足够。由于这些 pullback 已是单值亚纯函数，它们在 \(u_0\) 有可去奇点。这个论证对每个原像分别成立，允许无穷多个原像；没有假定极点数有统一上界。

因此最终用于数域 CDT 的**实际全纯函数包**为

\[
\boxed{H_{q,j}(x)=P_M(x)\theta^jF_q(x),\qquad 0\le j\le20.}
\tag{4.1b}
\]

同乘一个非零有理函数保持 \(K(x)\) 线性无关性和 holonomicity。它也保持 (3.8) 的两列证书：整数多项式卷积的第 \(n\) 项只涉及旧系数的下标 \(k\le n\)，而 \(D_{\lfloor Bk\rfloor}^{\rm lcm}\) 整除 \(D_{\lfloor Bn\rfloor}^{\rm lcm}\)。\(P_M\) 在原点的固定消失阶既不减少秩，也不增加有限处指数率。

最后，这个修改没有把共同叶条件变弱或变成另一个待证条件。若 \(F_q\circ\phi\) 亚纯，上述证明使全部 \(H_{q,j}\circ\phi\) 全纯；反之，由第 \(j=0\) 行除以非恒零的 \(P_M\circ\phi\)，可得 \(F_q\circ\phi\) 全盘亚纯。因此两者严格等价。相同的谱界和同一个 \(P_M\) 对全部 \(K\) 嵌入同时有效。

### 4.3 原数域定理及开圆盘的边界解释

对 \(K\) 的全部嵌入 \(\sigma\)，各自选一个实际合法 \(\phi_\sigma\)。定义

\[
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\qquad
E_K=\frac1{[K:\mathbb Q]}\sum_\sigma E(\phi_\sigma),
\]

\[
E(\phi)=\iint_{\mathbb T^2}
\log|\phi(u)-\phi(v)|\,d\mu(u)d\mu(v).
\tag{4.2}
\]

纯 LCM 阵列 (3.9) 的行和全相同，所以原 CDT 费用正好为

\[
\boxed{\tau=2B_{M,\varepsilon}.}
\tag{4.3}
\]

把全纯包 (4.1b) 代入作者版数域 Remark 8.2.42。其原印入口 \(S_K>\sigma_{21}\) 与 \(S_K>\tau\) 相同；\(e_i=0\) 使 sharp 项为零。不需要另行使用数域亚纯推广或 relaxed 入口。最终要证明的严格矛盾是

\[
\boxed{S_K>2B_{M,\varepsilon},\qquad
21(S_K-2B_{M,\varepsilon})>E_K.}
\tag{4.4}
\]

若 maps 只在开圆盘定义，(4.2) 的能量按径向耗尽解释。确切地令 \(\phi_\rho(u)=\phi(\rho u)\)、\(0<\rho<1\)，先在圆盘邻域中应用定理。每个 \(E(\phi_\rho)\) 有限：闭圆盘上的函数有界，给出有限上界；先对 \(u\)、再对 \(v\) 应用 Jensen，给出有限下界 \(E(\phi_\rho)\ge\log|\rho\phi'(0)|\)。积分次序可先对“一个固定上界减去对数核”的非负函数使用 Tonelli，因此这个下界也严格保证对数零点可积。分别对两个变量使用次调和圆均值，\(E(\phi_\rho)\) 随 \(\rho\) 非减，所以极限存在于 \(\mathbb R\cup\{+\infty\}\)。定义该极限为 \(E(\phi)\)，而 \(\log|\phi_\rho'(0)|\to\log|\phi'(0)|\)。若 (4.4) 的严格负预算在有限极限成立，同取充分接近 \(1\) 的 \(\rho\)，它就在这些闭圆盘邻域 maps 上成立；无限能量不能使 (4.4) 成立。这与作者 Lemma 7.4.1 证明明确给出的径向缩盘步骤一致，并未假设边界点有未经证明的解析继续。

本节已把算术 germ、实际秩、全部有限处、同一导数包和合法定理入口放到同一个对象上。未证的是满足 (4.4) 的实际 maps。

## 5. 单个遗漏值就给一个无条件能量下界

下面的判准不要求 \(\phi\) 单射，不限制圆盘内有多少原点原像，也不要求各嵌入遗漏同一个点。

令

\[
L(x)=-\log(1-x),\qquad m\ge2,
\quad \tau_{\log}(m)=H_{m-1}-\frac{m-1}{2m},
\tag{5.1}
\]

其中 \(H_k=\sum_{j=1}^k1/j\)。无条件 \(\mathbb Q\) 函数族

\[
1,L,L^2,\ldots,L^{m-1}
\tag{5.2}
\]

在 \(\mathbb C(x)\) 上独立；理由是 \(L\) 绕 1 的非零加性 monodromy 使其超越于 \(\mathbb C(x)\)。每个幂都 holonomic，因为微分把它送到较低次幂的有理倍数。

其算术费用只有调和数增长。确切展开为

\[
L(x)^k=k!\sum_{n_1>\cdots>n_k\ge1}
\frac{x^{n_1}}{n_1\cdots n_k}.
\tag{5.3}
\]

这个恒等式可直接求导归纳：右侧去掉 \(k!\) 后记为 \(A_k(x)\)，严格链求和给 \(A_k'(x)=A_{k-1}(x)/(1-x)\)，\(A_1=L\)、\(A_k(0)=0\)；因而 \(A_k=L^k/k!\)。所有运算先在 \(|x|<1\) 的绝对收敛级数中进行。

对每个素数 \(p\)，把严格链中的 \(p\)-赋值递减排列为 \(e_1\ge\cdots\ge e_k\)。至少 \(j\) 个**互不相同**的正整数可被 \(p^{e_j}\) 整除，且都不超过 \(n_1\)，所以

\[
jp^{e_j}\le n_1.
\]

因此第 \(k\) 个幂的前缀分母由

\[
\prod_{j=1}^{k}D_{\lfloor n/j\rfloor}^{\rm lcm}
\tag{5.4}
\]

完整清除。这是全素数、全阶证明；不把粗糙的 \(D_n^k\) 当作真实必需费用。第 \(j\) 列值 \(1/j\) 从第 \(j+1\) 行开始，故 CDT 费用为

\[
\frac1{m^2}\sum_{j=1}^{m-1}\frac{m^2-j^2}{j}
=H_{m-1}-\frac{m-1}{2m}.
\tag{5.5}
\]

**命题 5.1（单遗漏值）。** 若 \(\phi\) 全盘遗漏 \(a\ne0\)，则

\[
\boxed{E(\phi)-m\log|\phi'(0)|
\ge-(m-1)\log|a|-m\tau_{\log}(m).}
\tag{5.6}
\]

**证明。** 取 \(\psi=\phi/a\)。因为 \(1-\psi\) 无零点，圆盘单连通，所以 (5.2) 全部在 \(\psi\) 上全纯。若 \(\log|\psi'(0)|>\tau_{\log}(m)\)，直接用 \(\mathbb Q\) 上 CDT 得

\[
E(\psi)\ge m(\log|\psi'(0)|-\tau_{\log}(m)).
\tag{5.7}
\]

入口外同一不等式也成立。两次 Jensen 公式给任意这样的非退化 map

\[
E(\psi)\ge\int_{\mathbb T}\log|\psi(v)|\,d\mu(v)
\ge\log|\psi'(0)|.
\tag{5.8}
\]

若右端不超过 \(\tau_{\log}(m)\)，则它不小于 (5.7) 的右端。最后使用

\[
E(\psi)=E(\phi)-\log|a|,
\quad \log|\psi'(0)|=\log|\phi'(0)|-\log|a|
\]

即得 (5.6)。对只在开圆盘给定的 maps，先用 \(\phi(\rho z)\)、\(\rho<1\)，再取定义边界预算的极限；无限能量不能产生严格负预算。证毕。

这里 \(a\) 可以是任意复常数，因为它只出现在测试 map \(\psi\) 中；算术函数族 (5.2) 仍在 \(\mathbb Q[[x]]\)。所以逐嵌入使用不同遗漏值不产生额外系数域或 Galois 匹配问题。

## 6. 对新 21 项 Source 包的明确排除

原 \(d=2\) 系统的四个非零有限登记点是三个 saddle 和 \(1/16\)。三个 saddle 是

\[
1-385277200z+707092545536z^2-17592186044416z^3=0
\]

的正根；其倒数分别位于 \((25,26)\)、\((1810,1811)\)、\((385275364,385275365)\)。所以全部四点都满足 \(0<a\le1/16\)。在最终变量 \(x\) 中，它们位于 \(a/Q_M\)。

如果某个 \(\phi_\sigma\) 整体遗漏四点中的任何一个，由命题 5.1 取 \(m=21\)，得到

\[
E(\phi_\sigma)-21\log|\phi_\sigma'(0)|
\ge20\log\frac{Q_M}{a}-21\tau_{\log}(21).
\tag{6.1}
\]

其中

\[
\tau_{\log}(21)=H_{20}-\frac{10}{21}
\approx3.121549181.
\]

记

\[
\boxed{\kappa_M=20\log(16Q_M)-21H_{20}+10>0.}
\tag{6.2}
\]

事实上仅用 \(Q_M\ge2\)、\(H_{20}<18/5\) 和 \(\log2>2/3\)，就有 \(\kappa_M>16/15\)。实际 \(Q_M\) 远大于 2，所以这只是一个很弱的统一下界。

**推论 6.1。** 若每个嵌入的 map 至少整体遗漏一个有限登记点，允许不同嵌入遗漏不同点，则

\[
\boxed{E_K-21S_K\ge\kappa_M>0.}
\tag{6.3}
\]

所以不仅 (4.4) 不能成立，对同一 21 项包采用任何非负费用 \(\tau\) 也不可能通过同一套 maps 得到 CDT 负预算。该排除允许任意多叶，且不依赖 (3.8) 是否是最优分母上界；这里只保留当前已付的变量尺度 \(Q_M\)。

若仅一部分嵌入 \(O\) 有遗漏值，其余嵌入记为 \(T\)，则获胜的严格必要条件为

\[
\sum_{\sigma\in T}
\bigl(21\log|\phi_\sigma'(0)|-E(\phi_\sigma)\bigr)
>[K:\mathbb Q]\,21\tau
+\sum_{\sigma\in O}\left(20\log\frac{Q_M}{a_\sigma}
-21\tau_{\log}(21)\right).
\tag{6.4}
\]

不能把这个平均预算要求改写成每个嵌入都必须具有相同好叶。

对 \(M=3\) 的单嵌入情形，若希望当前实际包获胜，map 必须同时命中四个非零有限登记点，并在每个原像上满足原 scalar 的真正局部亚纯条件。一般数域中，至少必须有一个嵌入达到这一要求，且它的额外收益还需支付 (6.4)。

## 7. 无限好返回实际推进了什么，尚未提供什么

真实 \(W^n\) 提供无穷多个不同的 0/B 好芽。它们足以把有限多个这些芽沿相应真实 continuation 路径接入解析延拓曲面的有限树形邻域，再 uniformize，得到真正共同合法的 maps。可是它们本身不保证这些 maps 命中另外两个 saddle 或 \(1/16\)。凡仍整体遗漏其中一点的模板，都受第 6 节限制。

对另一 saddle \(i\)，在这些固定 \(W\)-叶上的实际坏行是

\[
\alpha_i+n\beta_i,\qquad
\beta_i=\nu(q)\widehat\ell_i(\widehat g).
\tag{7.1}
\]

这里 \(\widehat g\) 正是 (1.3) 的最终微分返回；\(\widehat\ell_i\) 是在最终 \(\widehat D\) 输出空间上、按 \(\widehat h_i=\widehat Dh_i\) 归一的实际 rank-one 坏行，\(\alpha_i\) 也使用这同一归一。等价地，可以全部回到未微分的 \(g_0=Rh_B\) 和原行 \(\ell_i\)，因为单值微分算子与继续交换且 \(\widehat Dh_i\ne0\)。这里不把原行直接作用在一个未经说明的微分后标量上。

至少一个 \(\beta_i\ne0\)，否则非平凡返回经固定 Euler 修补后会在全部有限点及原点全纯，落入已消掉的 elementary 核。对这样的 \(i\)，只有至多一个整数 \(n\) 能使该叶的 \(i\) 分支可去。这个“至多一个叶”陈述**不等于** map 必须整体遗漏 \(i\)：一个更复杂 map 仍可能只在那个特殊好叶命中它。第 6 节没有越过这个区别。

同样，单遗漏值并不提供统一 conformal radius 上界。例如

\[
\phi_T(z)=a(1-e^{Tz})
\]

全盘遗漏 \(a\)，但 \(|\phi_T'(0)|=|a|T\to\infty\)。这只是几何反例，不声称它使原 Source 合法。能量会同时增大：Jensen 公式在 \(1-e^{Tz}\) 的零点 \(2\pi in/T\) 给

\[
E(\phi_T)\ge\log(|a|T)
+2\sum_{1\le n<T/(2\pi)}\log\frac{T}{2\pi n}.
\tag{7.2}
\]

由 Stirling，该和为 \(T/\pi+O(\log T)\)，所以固定秩 \(m\) 时
\(E(\phi_T)-m\log|\phi_T'(0)|\to+\infty\)。这说明单看导数变大不能判断 CDT 有利。

`integer-return-cover-budget.md` 另给两个剩余 saddle 同时被遗漏时的绝对导数界 \(|\phi'(0)|<0.01\)，不要求单射。本文补的是只遗漏一个点时的能量障碍，范围更广，但不伪称有相同的绝对导数界。

## 8. 目前精确的剩余任务

本稿已建立实际 21 项独立算术包、全部有限处两列证书、同一 scalar 等价的共同 map 条件，以及合法原始数域 CDT 入口。真实整数好返回的存在亦已由独立稿完成。

现在要改变 (4.4) 的结果，必须在某些嵌入上构造会真正命中全部有限登记点的合法多叶 map，并同时给出足以超过 (6.4) 的导数与能量估计；或者改变同一对象的变量尺度/算术构造，使本节的遗漏值基线比较不再适用。仅增加 \(W^n\) 的个数，继续保持其它点整体遗漏，已被明确排除。

本稿不把“实际整数好字存在”宣布为“共同覆盖的负预算已经成立”。但后者现已是同一个明确函数包上的具体不等式，且一整类常见多叶域已经由 (6.3) 严格裁掉。

## 来源与复核

- 原对象及 finite content：仓库 `good-prime-actual-content/ACTUAL_SQUARE_BASIS_CONTENT_AND_GLOBAL_BUDGET_ZH.md`、pure/mixed conductor 原稿，以及 ray 稿 §§2、4、10；本轮逐项全有限处独审见 `ray-arithmetic-certificate-audit.md`，SHA-256 为 `7e02353f8e42f0a9bdea51c8c9963bfc4984a64d4e2a6e8889dd779ea13ed49d`。本稿第 3 节保留了原规范和全部尺度。
- 原 21 项秩：`moment-saddle-generated-module.md`、`integer-holomorphic-return-synthesis.md`、`source-beta-type-cutoff.md`。
- CDT：Calegari–Dimitrov–Tang 作者稿 <https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>，Theorem 2.5.1、Remark 8.2.42，以及 Lemma 7.4.1 证明的径向缩盘步骤。原印的亚纯／全纯差别已在 §4.2 用同一个整数多项式处理。第 5 节另对廉价对数族完整证明其特定分母阵列，因此没有借用未支付的粗略“log 幂费用”。

---

# 第 22 篇：最终全纯函数包与定理条款审计

独立原稿：route6-work/source-derivative-cdt-budget-audit.md。

# 实际 Source 21 行 CDT 入口：冻结审计摘要

2026-10-18。审计对象为 `source-derivative-cdt-budget.md`，SHA-256：

`1593636afdd84fc7db9b075090e69d77e2e0e4e490c9952f7b935f441b46e97d`。

## 固定的实际函数包

记

\[
\widehat D=(\theta+1)^4(4\theta+3),\qquad
F_q(x)=A_M(\widehat Da_q)(Q_Mx),
\]

\[
P_M(x)=[x(1-16Q_Mx)\Delta(Q_Mx)]^{42},\qquad
H_{q,j}=P_M\theta^jF_q\quad(0\le j\le20).
\]

全部符号、固定整数 \(A_M\)、尺度 \(Q_M\) 及 \(\Delta\) 的明确系数均在正文给定。此处不把实现状态数当作算术独立行数。

## 已审查的闭合项目

| 项目 | 已核理由及范围 |
| --- | --- |
| 21 行实际独立性 | 真实 source-preserving commutator 的差及其继续张成 20 维 \(\widehat DC\)；原 scalar 被 \(T_{16}\) 改变而此 20 维空间被固定，故至少再有一维。最小 scalar 算子阶数至少 21。 |
| 全部有限处 | 原 good-prime 与 pure/mixed conductor 内容证书已独审；\(\widehat D\) 逐项清掉 \((n+1)^4\)，\(Q_M\) 支付全部坏素数指数。固定头部乘数把仿射 LCM 下标改成两列 \((B,B)\)。 |
| 原数域全纯条款 | Theorem 2.5.1 允许亚纯 pullback，但 Remark 8.2.42 原印要求全纯。本稿使用 \(P_M\) 修补，未把两条原文混同。 |
| 统一次数 42 | 原完整 Fuchsian 状态的最低有限指数分别为 \(-9/4,-14,-33/2\)；总追加 Euler 次数不超过 25，最坏为 \(-83/2\)。每个 \(e\) 重原像的极点界与 \(P_M\) 零点阶数同乘 \(e\)，故 42 次清除全部亚纯极点。 |
| 同一 maps 与费用 | \(F_q\circ\phi\) 亚纯，当且仅当全部 \(H_{q,j}\circ\phi\) 全纯。整数多项式卷积保持前缀 LCM 两列；同乘非零 \(P_M\) 保持独立性。 |
| 合法原印入口 | 21 行都为 \((B,B)\)，所以 \(\sigma_{21}=\tau=2B\)、\(e_i=0\)。可直接用原数域 Remark，不需新的 relaxed 或亚纯推广。 |
| 边界能量 | 先用 \(\phi(\rho z)\)、\(\rho<1\)；双 Jensen、Tonelli 和次调和圆均值给有限径向能量及单调极限。严格负预算若在有限极限成立，必已在充分大 \(\rho<1\) 成立。 |
| 单遗漏值排除 | 严格链求导归纳及所有素数的赋值排序给 \(\tau_{\log}(m)=H_{m-1}-(m-1)/(2m)\)；CDT 入口外由 Jensen 补齐。因此每个嵌入都遗漏至少一个登记点的所有多叶 maps 均满足 \(E_K-21S_K\ge\kappa_M>0\)。 |

正文 (6.4) 的加号已修复；(5.3) 已补求导归纳；(7.1) 已按最终微分返回统一坏行归一，(7.2) 加号已核。

## 独立复核及精确来源

- 根代理独立读原 `ACTUAL_FULL_SOURCE_CLOSURE.md` §§4–7，逐项核准上述残谱、常数输出行、追加 25 次 Euler 及统一 42。原 git blob 为 `cd9b505f92e7a7676edd3d14346f0d7601e28d5c`；当前本地正文与固定版本一致，仅末尾多一个空行。
- 算术独审：`ray-arithmetic-certificate-audit.md`，SHA-256 为 `7e02353f8e42f0a9bdea51c8c9963bfc4984a64d4e2a6e8889dd779ea13ed49d`。
- 对单遗漏值、严格链费用、入口外 Jensen 和数域平均的独立审查已通过；本稿保留遗漏点与单片坏叶的区别。
- 一手 CDT 作者稿：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>，Theorem 2.5.1、Remark 8.2.42、Lemma 7.4.1 的证明。已直接重开原文核对亚纯／全纯条件及径向缩盘。

## 尚未证明的单一终点

对这个精确函数包，仍须在全部嵌入的真实共同 maps 上证明

\[
S_K>2B,\qquad 21(S_K-2B)>E_K.
\]

目前没有建立该负预算。整数好返回存在、无限返回叶以及 21 行独立性均不能替代这个不等式。本审计冻结的是上述已证接口和明确排除，不是 Milnor 猜想的无条件证明。

---

# 第 23 篇：齐次 Laurent 多项式核与三个鞍点的共同限制

**时序与范围说明。** 本篇末节当时尚未确定的h_B可达性，现已由23维循环及20维商定理完成；常数与简单极点的完整ambient分类仍按本篇保留。

独立原稿：route6-work/homogeneous-entire-obstruction.md。

# 原齐次标量的完整 Laurent 多项式核与三 saddle 同时保持的限制

2026-10-18。使用原参考 $d=2$ 的实际 source-free moment 方程及其原标量恢复，固定原 $M$。本稿分类的是该实际 $63$ 维实现的全部可观测标量 Laurent 多项式，不把 ambient 原点维数当作 $h_B$ 循环模的维数。

**确定结论。** 这个标量空间中的 Laurent 多项式恰好是 $\mathbb C+\mathbb Cz^{-1}$；其中常数方向确实存在。因此，“所有有限点全纯便强迫齐次 scalar 为零”是不正确的。正确结论是常数，若另要求原点常数为零则才是零。

对已经原点单值的 source-preserving 返回差，固定算子 $D_*=\theta(\theta+1)$ 同时清掉这两个初等方向、不增加原 Taylor 分母，并保留三个真实 saddle 的非零坏模式。因此这类返回若还保持全部三个 saddle 好叶，其 $D_*$ 输出必为零。只保持 B 的非平凡构造仍可能存在，但必须在另外两个 saddle 中至少产生一个坏分支。

## 1. 原实际方程和两个精确代数输入

令 $\theta=z\,d/dz$，$U=(U_2,U_3,U_4)^t$，并使用

\[
\mathcal L U=[Q_2(\theta-1)I_3-zP_2(\theta)]U=0,
\]

\[
Q_2(k)=\frac{k^2(k+1)^{12}(k+2)^5(4k+7)(4k+9)}{16},
\qquad
\mathcal R_2U=-M^4\theta^4U_2.
\tag{1.1}
\]

$P_2$ 是原 Pearson transfer 的既定分子矩阵，并非重新选择的消去算子。对其实际二十一次矩阵多项式逐项计算，精确得到

\[
\boxed{
\begin{aligned}
\det P_2(k)={}&256k^{18}(k+1)^{17}(k+2)^2(2k+1)^2
(2k+3)^{14}\\
&\cdot(4k+3)^3(4k+5)^3(4k+7)^2(4k+9)^2.
\end{aligned}}\tag{1.2}
\]

因此 $P_2(n)$ 对全部整数 $n\ge1$ 可逆。原递推矩阵 $A_2(k)=P_2(k)/Q_2(k)$ 的三个连续观测行组成

\[
O(k)=\begin{pmatrix}
e_1^t\\e_1^tA_2(k)\\e_1^tA_2(k+1)A_2(k)
\end{pmatrix}.
\]

原有理计算给出

\[
\boxed{\det O(1)=-\frac{90775130157850578125}{708588}\ne0.}\tag{1.3}
\]

所以 $O(k)$ 的有理行列式不是零函数，除有限个 $k$ 外可逆。这里所需的只是所有充分大正整数 $k$，并没有假定其在每个复数 $k$ 可逆。

(1.2)、(1.3) 以及第 3 节的常数、简单极点证书已由 `homogeneous_polynomial_kernel_check.py` 在有理数和有理多项式环上独立复核。输入为同一个冻结的 `moment-P-polynomial.json`。

## 2. 全部标量 Laurent 多项式的分类

**定理 2.1。** 若一个实际齐次解满足 $f=\mathcal R_2U\in\mathbb C[z,z^{-1}]$，则

\[
\boxed{f\in\mathbb C+\mathbb Cz^{-1}.}\tag{2.1}
\]

**证明。** 原点正则奇点指数为 $1,0,-1,-3/4,-5/4$。$f$ 是单值函数；用真实原点 monodromy 的 $1$ 主空间谱投影替换 $U$，不会改变它的 scalar $f$。理由是 $\mathcal R_2$ 与继续交换，而任一该谱投影多项式在 $1$ 处取值 $1$。这样可去掉所有对 scalar 不可见的非整数指数分量。

剩余真实 Frobenius 展开具有形式

\[
U(z)=\sum_{j=0}^{J}(\log z)^j V_j(z),\qquad
V_j(z)=\sum_{n\ge-1}v_{n,j}z^n,
\tag{2.2}
\]

其中 $J$ 有限，全部级数在一个穿孔圆盘收敛。以 $t=\log z$ 记日志变量。由 $\theta^4U_2=-f/M^4$，第一个 moment 分量本身是一个有限 Laurent 多项式加上至多四次的 $t$ 多项式：每个非零整数幂的 Euler 积分仍为同一整数幂，常数项才产生 $t^4$。所以对每个 $j$，$V_j$ 的第一坐标在所有充分大 $n$ 上为零。

先取最高日志次数 $J$。因 $\theta(z^nv(t))=z^n(n+\partial_t)v(t)$，在最高日志系数上没有参数微分余项；原方程给出通常的齐次递推

\[
v_{n+1,J}=A_2(n)v_{n,J}
\qquad(n\ge1).
\tag{2.3}
\]

对充分大 $n$，连续三个第一坐标均为零，故
$O(n)v_{n,J}=0$。由 (1.3) 的有理非零性，$v_{n,J}=0$ 对全部充分大 $n$ 成立。因此 $V_J$ 是一个有限 Laurent 多项式。

依次下降日志次数。较低次数的递推除原齐次部分外，只包含已经处理的更高日志系数及其有限阶 Euler 导数；这些 forcing 只有有限个 $z$ 幂。因此在充分大 $n$ 上重新得到 (2.3)，同一连续观测论证使该次数的尾部也全部为零。有限归纳后，整个 $U$ 属于

\[
\mathbb C[z,z^{-1},t]^3,
\]

并且最低 $z$ 幂仍为 $-1$。

若这个向量的最大 $z$ 幂为 $N\ge1$，写其非零最高系数为 $z^Nv_N(t)$。原方程的 $z^{N+1}$ 系数恰是

\[
-P_2(N+\partial_t)v_N(t)=0.
\tag{2.4}
\]

但 $P_2(N)$ 可逆。作用在任何固定有限次数的多项式空间上，$P_2(N+\partial_t)$ 是可逆常矩阵 $P_2(N)$ 加一个关于幂零算子 $\partial_t$ 的无常数项矩阵多项式，所以它可逆。式 (2.4) 迫 $v_N=0$，矛盾。

故 $U$ 只有 $z^{-1}$ 和 $z^0$ 两种幂。$\theta^4$ 不改变 $z$ 幂，而原 $f$ 没有日志。因此 $f$ 必有 (2.1) 的形式。证毕。

本证明允许不可见的 Euler/logarithmic 方向，先在真实 scalar 商上做单值投影，再用全阶递推和原观测矩阵消去尾部；没有把三维 Taylor 扇区直接等同于完整解空间。

## 3. 两个方向都确实存在

第一，原精确矩阵满足

\[
P_2(-1)(1,0,0)^t=0.
\]

所以 $U=z^{-1}(1,0,0)^t$ 是原齐次解，给出
$\mathcal R_2U=-M^4z^{-1}$。

第二，令 $t=\log z$，取

\[
\boxed{
\begin{aligned}
U_2&=-\frac{31}{10}-\frac t5
+\frac32\frac{t^2}{2!}-\frac85\frac{t^3}{3!}
+\frac{t^4}{4!},\\
U_3&=-\frac1{10}\frac{t^6}{6!},\qquad U_4=0.
\end{aligned}}\tag{3.1}
\]

直接的有理多项式运算给 $P_2(\partial_t)U=0$。另一方面，
$Q_2(\partial_t-1)$ 含因子 $\partial_t^{12}$，也杀掉这个向量。因此 (3.1) 是真实齐次解，并且

\[
\theta^4U_2=1,\qquad \mathcal R_2U=-M^4.
\tag{3.2}
\]

结合定理 2.1，得到准确等式

\[
\boxed{\mathcal R_2(\ker\mathcal L)
\cap\mathbb C[z,z^{-1}]
=\mathbb C\oplus\mathbb Cz^{-1}.}\tag{3.3}
\]

常数 scalar 的完整 moment 提升含日志；不能以完整状态不单值为理由把这个真实可观测方向删掉。

## 4. 所有有限点同时全纯的准确结论

**推论 4.1。** 若一个 source-free scalar 在原点及全部三个 saddle，沿同一套生成路径均为全纯，则它是常数。若其原点常数还为零，则它恒为零。

**证明。** $T_{16}$ 在齐次模块上恒等；其它有限奇点只有原点和这三个 saddle。各生成回路对 scalar 均无 monodromy，因而该 scalar 在全复平面单值并可在所有有限奇点填补。原齐次系统在无穷远正则奇异，所以这个 entire scalar 具有多项式增长，必为多项式。定理 2.1 随即给出常数结论。证毕。

更一般地，若只要求原点单值，允许其中一个 $z^{-1}$ 项，而全部三个 saddle 仍全纯，则全复平面的唯一可能有限极点在原点，阶数至多一。无穷远仍正则奇异，因此它是 Laurent 多项式，定理 2.1 给出

\[
g(z)=a_0+a_{-1}z^{-1}.
\tag{4.1}
\]

这里的三个 saddle 条件必须属于同一真实继续分支和同一套路径；不能把三个不同分支的局部好值拼成上述全局条件。

## 5. 零费用的固定修补及其严格范围

令

\[
\boxed{D_*=\theta(\theta+1).}\tag{5.1}
\]

它把任何已经原点单值的齐次 scalar 变为原点 Taylor 芽，并去掉其常数项。对原 $K[[z]]$ 输入，第 $n$ 系数只乘整数 $n(n+1)$，所以前缀分母理想不增加。

对每个实际 saddle $i$，原参考 $d=2$ 的标量像满足

\[
\varphi_i(t_i)=-\frac{M^4}{2}t_i^2+O(t_i^3),
\qquad t_i=1-z/r_i.
\]

于是

\[
\boxed{D_*\varphi_i(t_i)=-M^4+O(t_i)\ne0.}\tag{5.2}
\]

因此这个固定输出保留三个实际坏系数的检测；其 B 全纯条件仍恰为 $\ell_B=0$。

结合 (4.1)，可得一条针对真实返回词的严格限制：若原点单值的 source-free 返回差 $g$ 还使全部三 saddle 坏行保持零，则

\[
\boxed{D_*g=0.}\tag{5.3}
\]

因而对 `source-relative-translation-word-criterion.md` 第 8 节的整数反对称机制，若选择 $D_*$ 后确实非平凡并保持 B 正则，就必须在另两个 saddle 中至少产生一个非零坏行。这不排除 B-only 好返回，也不排除能够避开其它坏叶的共同 holonomy 映射。它排除的是把同一非平凡原点单值齐次平移同时延拓填满全部三个 saddle 的策略。

本节不声称“只要 $D_*g$ 原点单值，就有 $g$ 原点单值”。例如 Euler 输出可能改变某些 logarithmic 初等方向；若允许这些更宽的返回，须按它们自己的完整局部条件验收。

## 6. 对后续整数构造的作用

已经独立计算的原 $38$ 维可观测模块在原点有五条特征值 $1$ 的固定方向。上面的两个显式初等 scalar 占其中两维。因此，$D_*$ 在这个原点固定空间上的像恰为三维。这个结论仍不说明 $h_B$ 的真实全局循环模到达其中几维。

两向量整数反对称构造仍需认证它在这三维可观测像中到达至少二维。若成立，它给出非平凡的 B 好返回；(5.3) 同时准确说明另外两个 saddle 的代价无法被略去。后续共同覆盖与 CDT 预算应使用这套实际分支信息。

## 核验与依赖

- `moment-P-polynomial.json`：原 $P_2$ 全部有理系数。
- `moment-P-determinant.json`：原因式分解证书。
- `moment-origin-jordan.json`、`moment-origin-jordan-certificate.json`：实际可观测原点 Jordan 结构及常数解初始证书。
- `homogeneous_polynomial_kernel_check.py`、`homogeneous-polynomial-kernel-check.json`：本稿两个有限代数输入、显式常数解及简单极点解的独立精确复核。
- 原 `ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md` §§1–3、5：实际 moment 方程、有限奇点、三个 saddle 的非零像。
- 原 `ACTUAL_FULL_SOURCE_CLOSURE.md` §6.1：在显示规范中的 Fuchsian 性，包含无穷远。
- 原 `source-global-connection-20261006/REPORT_READABLE_ZH.md` §4.1：实际三步观测行列式。

有限计算验证的是固定显式代数恒等式；所有 Laurent 多项式及全部继续分支的量词由第 2、4 节证明承担。

---

# 第 24 篇：原齐次周期的全阶整性与闭 torus

独立原稿：route6-work/b-algebraic-period.md。

# 原齐次周期的全阶整性与显式闭 torus 几何

2026-10-18。本文处理原 Source / Holonomy 路线中的齐次函数，不与路线⑤的圆分乘积构造混名。所有式子均为全阶恒等式；有限递推核对只检查原对象的符号、尺度和坐标。

## 1. 原对象及结论

沿用仓库 research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md §§3.1、3.3 的规范。令

\[
\mathcal R_{k,e}(t)
=t^e\frac{\prod_{r=1}^{k}(t+r^2)^5}
              {\prod_{r=k+1}^{2k}(t+r^2)}
=P_{k,e}(t)+\sum_{j=k+1}^{2k}\frac{\beta_{k,e,j}}{t+j^2},
\]

\[
\gamma_{k,2}=\frac{(4k+1)!}{(k!)^{12}(k+1)^4},\qquad
(V_{B,k})_e=\gamma_{k,2}k^{-2e}(-1)^e
                    \sum_{j=k+1}^{2k}\beta_{k,e,j}.
\]

定义原标量

\[
\bar b(z)=-\theta^4\sum_{k\ge1}(V_{B,k})_2z^k,
\qquad \theta=z\frac{d}{dz}.
\tag{1.1}
\]

这正是从原第一矩坐标恢复的通用齐次周期；若使用仓库含 \(M\) 的 \(b_d\) 记号，应再按原定义保留固定尺度，而不能在中途更改它。

本文证明：

\[
\boxed{\bar b(z)\in z\mathbb Z[[z]].}
\tag{1.2}
\]

此外，\(\bar b\) 是一个明确的 13 维闭 torus 有理积分，经有限 Euler 微分恢复。其标准常数项归一化是 \((2\pi i)^{-13}\)，应理解为同一个固定 Tate 归一化。该表达式给出实际的有限秩 ambient Betti 整格与整数 monodromy；它本身不证明整格降到此前构造的 38 维最小标量商。

## 2. 全阶留数公式

对 \(k+1\le j\le2k\)，直接分离因子：

\[
\prod_{r=1}^k(r^2-j^2)
=(-1)^k\frac{(j+k)!}{j(j-k-1)!},
\tag{2.1}
\]

\[
\prod_{\substack{k+1\le r\le2k\\r\ne j}}(r^2-j^2)
=(-1)^{j-k-1}
 \frac{(j-k-1)!(2k-j)!(2k+j)!}{2j(k+j)!}.
\tag{2.2}
\]

代入 \(\beta_{k,e,j}\) 的留数定义，得到

\[
\boxed{
\beta_{k,e,j}
=2(-1)^{e+j+1}j^{2e-4}
  \frac{(k+j)!^6}
       {(j-k-1)!^6(2k-j)!(2k+j)!}.}
\tag{2.3}
\]

这里的符号包括 \((-j^2)^e\)，没有把 \(e\) 或外部标量恢复的负号省去。

特别地，由 (1.1)：

\[
\bar b_k
=-\gamma_{k,2}\sum_{j=k+1}^{2k}\beta_{k,2,j}.
\tag{2.4}
\]

令 \(j=k+1+\ell\)，其中 \(0\le\ell\le k-1\)。把阶乘组成二项式，得到

\[
\begin{aligned}
\bar b_k
={}&\frac{2(-1)^{k+1}(2k+1)^6}{(k+1)^4}
 \binom{2k}{k}^{\!6}\\
&\quad{}\cdot\sum_{\ell=0}^{k-1}(-1)^\ell
(3k+2+\ell)
\binom{4k+1}{k-1-\ell}
\binom{2k+\ell+1}{\ell}^{\!6}.
\end{aligned}
\tag{2.5}
\]

例如，关键阶乘抵消为

\[
\begin{aligned}
&(2k+1)^6\binom{2k}{k}^{6}
\binom{2k+\ell+1}{\ell}^{6}
(3k+2+\ell)\binom{4k+1}{k-1-\ell}\\
&\hspace{1cm}=
\frac{(4k+1)!(2k+\ell+1)!^6}
{(k!)^{12}(\ell!)^6(k-1-\ell)!(3k+1+\ell)!}.
\end{aligned}
\]

由于

\[
\operatorname{Cat}_k=\frac1{k+1}\binom{2k}{k}\in\mathbb Z,
\]

(2.5) 等价于

\[
\boxed{
\begin{aligned}
\bar b_k={}&2(-1)^{k+1}(k+1)^2(2k+1)^6
\operatorname{Cat}_k^6\\
&\quad{}\cdot\sum_{\ell=0}^{k-1}(-1)^\ell
(3k+2+\ell)
\binom{4k+1}{k-1-\ell}
\binom{2k+\ell+1}{\ell}^{\!6}.
\end{aligned}}
\tag{2.6}
\]

这直接证明每个 \(\bar b_k\) 是整数，且原来可见的 \((k+1)^{-4}\) 已经在完整求和之前由同一个 Catalan 因子消去。这里的整性不是从有限阶分母实验猜测出来的。

## 3. 13 个变量的常数项表达式

取变量 \(x,u_1,\ldots,u_6,y_1,\ldots,y_6\)，共 13 个，定义

\[
R=x\prod_{i=1}^{6}\frac{1+y_i}{y_i},
\]

\[
F=\frac{(1+x)^4}{x}
\prod_{i=1}^{6}\frac{(1+u_i)^2}{u_i}
\prod_{i=1}^{6}(1+y_i)^2,
\]

\[
P=x(1+x)\prod_{i=1}^{6}(1-u_i)(1+y_i).
\tag{3.1}
\]

令

\[
J_0(z)=\operatorname{CT}
       \frac{P}{(1+R)(1+zF)},\qquad
J_1(z)=\operatorname{CT}
       \frac{PR}{(1+R)^2(1+zF)}.
\tag{3.2}
\]

常数项的展开约定是先展开 \(1/(1+R)\)，再在 \(z=0\) 展开 \(1/(1+zF)\)。这一约定可由第 4 节的固定真 torus 实现，无形式展开歧义。

对任意 \(k,\ell\ge0\)，三个变量组分别给出：

\[
\operatorname{CT}_{u_i}
(1-u_i)\frac{(1+u_i)^{2k}}{u_i^k}
=\binom{2k}{k}-\binom{2k}{k-1}
=\operatorname{Cat}_k,
\tag{3.3}
\]

\[
\operatorname{CT}_{x}
x^{1-k+\ell}(1+x)^{4k+1}
=\binom{4k+1}{k-1-\ell},
\tag{3.4}
\]

\[
\operatorname{CT}_{y_i}
y_i^{-\ell}(1+y_i)^{2k+\ell+1}
=\binom{2k+\ell+1}{\ell}.
\tag{3.5}
\]

因此 (3.4) 自动使 \(\ell\le k-1\)，而在 \(k=0\) 时没有常数项，故 \(J_0(0)=J_1(0)=0\)。

又因为

\[
\frac1{1+R}=\sum_{\ell\ge0}(-1)^\ell R^\ell,\qquad
\frac{R}{(1+R)^2}=\sum_{\ell\ge1}(-1)^{\ell-1}\ell R^\ell,
\]

\((3\theta+2)J_0-J_1\) 的第 \(k\) 项恰含因子 \(3k+2+\ell\)。与 (2.6) 逐项比较，即得

\[
\boxed{
\bar b(z)=
-2(\theta+1)^2(2\theta+1)^6
\big[(3\theta+2)J_0(z)-J_1(z)\big].}
\tag{3.6}
\]

这一步只有有限阶 Euler 微分；没有新增不定积分、任意积分常数或逐阶分母。

## 4. 真 torus、解析性和实际 Betti 整格

先固定 \(|u_i|=|y_i|=1/2\)，再取有理数 \(\varepsilon>0\) 足够小，使在 \(|x|=\varepsilon\) 上一致有 \(|R|<1/2\)。随后选 \(\rho>0\)，使 \(|zF|<1/2\) 对整个 torus 及 \(|z|<\rho\) 一致成立。

故 (3.2) 中所有几何级数在一个固定紧 torus 上绝对且一致收敛：

\[
\operatorname{CT}H
=\frac1{(2\pi i)^{13}}
\int_\Gamma H\,
\frac{dx}{x}\prod_{i=1}^{6}\frac{du_i}{u_i}\frac{dy_i}{y_i}.
\tag{4.1}
\]

\(\Gamma\) 是乘积取向的整数 13-cycle。定义

\[
U_z=(\mathbb G_m)^{13}
\setminus\big(\{1+R=0\}\cup\{1+zF=0\}\big).
\]

式 (3.2) 的被积式是 \(U_z\) 上定义于 \(\mathbb Q(z)\) 的代数有理 13-form。有限 Euler 微分只改变同一 polar divisor 的阶数，因此 (3.6) 仍是同一实际代数族的周期。

在除去该代数族的有限个拓扑异常参数后，整数同调
\(H_{13}(U_z(\mathbb C),\mathbb Z)\) 的自由部分给出有限秩整格，实际路径继续通过拓扑运输作用于这个整格。每个 continuation word 因而在一个整数基下作用为整可逆矩阵。这来自明确的空间、form 和 cycle，而非从原 rational differential equation 反推未证明的有理 monodromy。

归一化 \((2\pi i)^{-13}\) 必须保留：它等价于固定 Tate 归一化，对全部 cycle 统一作用，故不会改变同调上的整数 monodromy。本文不把 \(1/(2\pi i)\) 称作未经证明的 effective Kontsevich–Zagier period。

## 5. 对已有 38 维商的准确接口

第 4 节提供的是一个可能很大的 ambient 几何整格。原三矩系统和本文周期之间已有明确函数等式，故可以比较它们的微分子商，但以下两件事不能混同：

1. 原 63 维 moment 实现的输出可观测商精确为 38 维；
2. ambient Betti 整格的像在该商的完整复解空间中是满秩离散整格。

第一项由 moment-observable-order.md 中的精确核和 minor 证书证明。第二项还需证明比较投影的核定义于 Betti 的 \(\mathbb Q\) 结构，或者直接保留实际 ambient 同调模型。一个整数格通过任意复线性投影的像可以不离散，因此“有实际周期表达式”本身不足以删除这个步骤。

同样，\(\bar b\) 的全阶整数系数不会自动成为原 \(a_q\) 的同映射零费用基线：必须先证明该映射也允许 \(\bar b\) 的相同芽全盘单值延拓。原关系可能正是用来取消 \(\bar b\) 的某个鞍点分量。

## 6. 可重放证据及来源

b_period_geometry_check.py 直接用原 residue 定义与已恢复的原 \(3\times3\) recurrence 比較了 8 阶；三个 moment 坐标及标量的 binomial 规范全部一致。前三项为

\[
\bar b_1=29160,\qquad
\bar b_2=7556976000000,\qquad
\bar b_3=1662220176886269000000.
\]

这些核对记录于 b-period-geometry-check.json。第 2–4 节的证明覆盖所有阶数，并经另一研究代理逐因子独立复核。

所用一般几何事实可核对：

- P. Lairez, *Computing periods of rational integrals*, arXiv:1404.5069，导论及 Example 1：有理形式的 torus 周期、Picard–Fuchs 系统，以及“消去全部 cycle 的算子”和“只消去某一个周期的算子”的区别。原文 https://arxiv.org/pdf/1404.5069 。
- N. Katz、T. Oda, *On the differentiation of de Rham cohomology classes with respect to parameters*, J. Math. Kyoto Univ. 8 (1968)，Theorem 1：相对 de Rham 上的规范可积 Gauss–Manin connection。原作者论文扫描 https://www.its.caltech.edu/~matilde/GaussManinKatzOda.pdf 。

这些一般定理只负责已展示代数族的几何接口；式 (2.3)、(2.6)、(3.6) 是本文针对原对象的直接推导。

---

# 第 25 篇：原 G 的共同代数相对周期

独立原稿：route6-work/original-cauchy-relative-period.md。

# 原 Cauchy Source 的显式代数相对周期与共同 Betti 整格

2026-10-18。本稿给出原 \(G_d(\xi,z)\) 的实际积分几何，保留原 \(S_x-1\)、原参数反射及原 \(M\) 尺度。构造对每个固定 \(d\ge2\)、\(M\ge3\) 成立，所有 \(r/M\) 共用一个有限代数覆盖和一条相对整数链。

**已证明的主结论。** 原 \(G_d(\xi,z)\) 在 \(0<\xi<1\) 的小 \(z\) 芽等于下文 13 个 torus 变量、\(2d+3\) 个单位区间变量上的一个绝对收敛代数积分，统一带有 \((2\pi i)^{-13}\) 的固定 Tate 归一化。固定 \(\xi=r/M\) 时，所需唯一非有理代数函数由 \(Y^M=Q\) 明确给出。因此这是一个实际的相对 Gauss–Manin / Betti 接口，不能再仅把它称作“有理微分方程可能来自几何”。

**仍未证明的收尾。** 本稿不计算该 ambient 相对同调的全部秩、整数 monodromy 矩阵或所需 continuation word；不自动把整格投影到已知的 38 / 56 维微分实现；也没有给出 CDT 负预算。特别是，\(\Xi(q)=0\) 不能被当作未知 period comparison 的一般单射性定理。

## 1. 原函数与固定规范

仓库来源：
research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md §2；
原含 \(M\) 的系数与符号见
research/structural-period/ray-sheet-research/ray-recovery/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH_RECONSTRUCTED.md §2。

令

\[
S_{x,d}(z)=\sum_{k\ge0}
\frac{(4k+1)![(1-x)_k(1+x)_k]^6}
{(k!)^{12}(k+1)^{2d}(1-x)_{2k}(1+x)_{2k}}z^k.
\tag{1.1}
\]

原通用函数为

\[
G_d(\xi,z)=\frac{\pi}{2i}
\int_{-i\infty}^{i\infty}
x^{2d+1}\csc^2\pi(x-\xi)\,[S_{x,d}(z)-1]\,dx.
\tag{1.2}
\]

积分线向上取向。先在 \(0<\xi<1\) 和充分小的 \(z\) 上证明。所有 primitive 参数 \(r/M\) 均在这个区间内；参数移过整数时不能不支付移动极点的留数而继续使用同一固定积分线。

记 \(\theta=z\,d/dz\)。原通用齐次函数满足

\[
\mathcal B_d(z)=b_d(z)/M^{2d+2},\qquad
\mathcal A_d(\xi,z)
=G_d(\xi,z)-\Psi_0(\xi)\mathcal B_d(z),
\tag{1.3}
\]

\[
\Psi_0(\xi)=\frac12\bigl[\psi_1(\xi)-\psi_1(1-\xi)\bigr].
\]

\(\mathcal A_d\) 的各 \(z\)-系数是 \(\xi\) 的有理函数。本文从 (1.2) 本身出发，不把反射算子 \(E_{16}\) 先移入这个非紧积分。

## 2. 不损失指数衰减的两重 Beta 分解

对 \(k\ge1\)，把 (1.1) 的 Pochhammer 比分成

\[
\frac{[(1-x)_k(1+x)_k]^6}
{(1-x)_{2k}(1+x)_{2k}}
=
[(1-x)_k(1+x)_k]^5
\frac{\Gamma(k+1+x)\Gamma(k+1-x)}
{\Gamma(2k+1+x)\Gamma(2k+1-x)}.
\tag{2.1}
\]

在 \(\Re x=0\) 上，最后一个 Gamma 比恰为

\[
\frac1{[(k-1)!]^2}
\int_0^1\!\!\int_0^1
u^{k+x}v^{k-x}(1-u)^{k-1}(1-v)^{k-1}\,du\,dv.
\tag{2.2}
\]

这只使用通常的 Euler Beta 积分，端点指数实部均合法。

余下五对 Pochhammer 用 Cauchy 系数表示：

\[
(1+x)_k=k!\,[a^k](route6-work/1-a)^{-1-x},\qquad
(1-x)_k=k!\,[b^k](route6-work/1-b)^{-1+x}.
\tag{2.3}
\]

取 \(a_1,\ldots,a_5,b_1,\ldots,b_5\) 十个变量，均在半径
\(\varepsilon=1/100\) 的正向小圆上；对 \(1-a_i,1-b_i\) 用在这些圆盘上唯一的规范对数。定义

\[
Q=\frac uv\prod_{i=1}^{5}\frac{1-b_i}{1-a_i},\qquad
W=\prod_{i=1}^{5}\frac1{(1-a_i)(1-b_i)}.
\tag{2.4}
\]

全部 \(x\)-依赖现在正好是 \(Q^x\)。由于

\[
|\arg Q|\le10\arcsin(1/100)<\pi/2,
\tag{2.5}
\]

这一依赖在 \(x=i\eta\) 上只花费
\(e^{|\arg Q|\,|\eta|}\)，严格小于原 \(\csc^2\) 提供的
\(e^{-2\pi|\eta|}\) 衰减。

这一步不展开 \(\sin^5\pi x\)，所以没有把一个绝对收敛的 Barnes 积分拆成各自不收敛的五重相位积分。

## 3. Cauchy 核的精确 Mellin 变换

对 \(0<\xi<1\)、\(|\arg Q|<2\pi\)，在 \(\log Q\) 的相应条带上有

\[
\boxed{
\frac{\pi}{2i}\int_{i\mathbb R}
\csc^2\pi(x-\xi)\,Q^x\,dx
=\frac{Q^\xi\log Q}{Q-1}.}
\tag{3.1}
\]

右端在 \(Q=1\) 可去，值为 1。

**证明。** 先令 \(Q>1\) 为实数，将向上的虚轴闭向左方。位于左侧的极点为 \(x=\xi-n\)，\(n\ge1\)，且

\[
\operatorname{Res}_{x=\xi-n}
\bigl(\csc^2\pi(x-\xi)Q^x\bigr)
=\frac{Q^{\xi-n}\log Q}{\pi^2}.
\]

固定左边界后令上下边界趋于虚无穷；横边由 \(\csc^2\) 的指数衰减消失。再将左边界取为
\(\xi-m-\tfrac12\)，其积分由 \(Q^{-m}\) 消失。乘以
\(\pi/(2i)\) 后，所得留数系数为 1，几何级数和就是右端。

当 \(0<Q<1\) 时闭向右方，取向为顺时针；极点 \(x=\xi+n\)，\(n\ge0\)，同样给出右端。最后令 \(w=\log Q\)。两边均在
\(|\Im w|<2\pi\) 全纯：左边有一致指数衰减，右边
\(e^{\xi w}w/(e^w-1)\) 在该条带中仅有 \(w=0\) 的可去点。由恒等定理得 (3.1)。证毕。

设 \(D_Q=Q\,d/dQ\)，\(r_d=2d+1\)。对 (3.1) 做有限次 \(D_Q\) 微分合法，故

\[
H_{\xi,d}(Q):=
D_Q^{r_d}\!\left(\frac{Q^\xi\log Q}{Q-1}\right)
=
\frac{\pi}{2i}\int_{i\mathbb R}
x^{2d+1}\csc^2\pi(x-\xi)Q^x\,dx.
\tag{3.2}
\]

在任一闭子扇形 \(|\arg Q|\le\eta<\pi\) 内，\(H_{\xi,d}\) 有界。更精确地，当 \(q=|Q|\) 趋于 0、无穷时分别为

\[
O\!\left(q^\xi(1+|\log q|)\right),\qquad
O\!\left(q^{\xi-1}(1+\log q)\right).
\tag{3.3}
\]

这里 \(0<\xi<1\) 同时保证两个端点衰减。所有 \(D_Q\) 次数都保持这两种指数，不会由微分把 \(u=0\) 或 \(v=0\) 变成不可积端点。

## 4. 13 维常数项和原 \(z\) 芽的全阶恒等式

另取 \(c_1,c_2,c_3\) 三个 torus 变量，令

\[
L(c)=\frac{(1+c_1+c_2+c_3)^4}{c_1c_2c_3}.
\]

于是

\[
\operatorname{CT}_{c_1,c_2,c_3}L(c)^k
=\frac{(4k)!}{(k!)^4}.
\tag{4.1}
\]

定义

\[
\Phi
=L(c)\frac{uv(1-u)(1-v)}
{\prod_{i=1}^{5}a_i b_i},
\qquad
P_0=\frac{W}{(1-u)(1-v)}.
\tag{4.2}
\]

常数项 \(\operatorname{CT}_{13}\) 对全部 \(a_i,b_i,c_j\) 取。由 (2.1)–(3.2) 得，对每个 \(k\ge1\)：

\[
\boxed{
[z^k]G_d(\xi,z)
=
\frac{(4k+1)k^2}{(k+1)^{2d}}
\operatorname{CT}_{13}\int_{[0,1]^2}
P_0\,\Phi^k\,H_{\xi,d}(Q)\,du\,dv.}
\tag{4.3}
\]

此处唯一的阶乘规范计算是

\[
\frac{(4k+1)!(k!)^{10}}
{(k!)^{12}[(k-1)!]^2(k+1)^{2d}}
=
\frac{(4k+1)k^2}{(k+1)^{2d}}
\frac{(4k)!}{(k!)^4}.
\tag{4.4}
\]

没有剩余 Gamma 常数。

令

\[
J_{\xi,d}(z)=
\operatorname{CT}_{13}
\int_{[0,1]^2}
P_0\,\frac{z\Phi}{1-z\Phi}\,H_{\xi,d}(Q)\,du\,dv.
\tag{4.5}
\]

则 (4.3) 的全阶和为

\[
\boxed{
G_d(\xi,z)
=(4\theta+1)\theta^2(\theta+1)^{-2d}J_{\xi,d}(z).}
\tag{4.6}
\]

\((\theta+1)^{-2d}\) 在这里严格指 \(z^k\) 系数除以
\((k+1)^{2d}\) 的规范 Euler 原语，没有可自由选择的齐次项。

### 4.1 交换积分与求和的完整合法性

取 \(|c_j|=1\)。有 \(|L(c)|\le256\)，从而在全部积分域上

\[
|\Phi|\le16\varepsilon^{-10}.
\]

例如 \(|z|<\varepsilon^{10}/64\) 就保证 \(|z\Phi|<1/4\)。

对固定 \(k\)，十个小圆上的 Pochhammer Cauchy 式与两重 Beta 式在 \(x=i\eta\) 上有同一个
\(C_k(1+|\eta|)^{2d+1}
 e^{-(2\pi-10\arcsin\varepsilon)|\eta|}\)
型可积控制。\(u^{i\eta}v^{-i\eta}\) 的模为 1，故可先交换 \(x,u,v\) 及 torus 积分。

全 \(k\) 求和时，外部因子只有 \(O(k^{3-2d})\)；
\((4k)!/(k!)^4\) 的指数增长已包含在 \(\Phi^k\) 中。上述小圆盘使几何级数及有限次 Euler 微分一致收敛。

最后，虽然 \(P_0\) 写成了带 \((1-u)^{-1}(1-v)^{-1}\) 的形式，但 \(z\Phi\) 恰好消去这两个因子：

\[
P_0\Phi
=
W\,L(c)\,\frac{uv}{\prod_i a_i b_i}.
\tag{4.7}
\]

结合 \(H_{\xi,d}\) 的有界性，这给出对全部 \(u,v\) 端点一致可积的控制。故 (4.5) 是绝对收敛的解析芽，而 (4.6) 与仓库初始系数定义确实为同一个芽。

原 \(S_x-1\) 的作用没有省去：它正是 \(k\ge1\)，即 (4.5) 中的 \(z\Phi/(1-z\Phi)\)。本构造从未对 \(k=0\) 使用非法的 \(\Gamma(k)\) Beta 分解。

## 5. 一个额外单位区间把整个核代数化

由于 (2.5) 保证 \(\Re Q>0\)，有

\[
\frac{\log Q}{Q-1}
=\int_0^1\frac{dt}{1-t+tQ}.
\tag{5.1}
\]

故

\[
H_{\xi,d}(Q)
=
\int_0^1
D_Q^{r_d}\left(\frac{Q^\xi}{1-t+tQ}\right)\,dt.
\tag{5.2}
\]

令 \(a_{0,0}=1\)，区间外的下标均视为 0，并递推

\[
a_{r+1,j}=(\xi+j)a_{r,j}-j\,a_{r,j-1}.
\tag{5.3}
\]

则显式有

\[
D_Q^r\left(\frac{Q^\xi}{1-t+tQ}\right)
=
Q^\xi
\sum_{j=0}^r
a_{r,j}(\xi)
\frac{(tQ)^j}{(1-t+tQ)^{j+1}},
\qquad a_{r,j}\in\mathbb Q[\xi].
\tag{5.4}
\]

这可直接对右边微分验证。尤其没有留在被积式中的指数函数、Gamma 函数或对数函数。

### 5.1 代数化之后仍绝对收敛

令 \(q=|Q|\)，并固定 (2.5) 的闭扇形。存在统一 \(c>0\) 使

\[
|1-t+tQ|\ge c(1-t+tq),\qquad
\frac{|tQ|}{|1-t+tQ|}\le c^{-1}.
\]

因此 (5.4) 各项的绝对值积分之和至多为常数乘

\[
q^\xi\int_0^1\frac{dt}{1-t+tq}
=
q^\xi\frac{\log q}{q-1}.
\tag{5.5}
\]

此式在 \(q=1\) 可去，在 \(q\to0,\infty\) 都趋于0，故全域有界。于是将新增 \(t\) 积分与 (4.5) 交换仍完全合法；这比仅证明相消后的 \(H_{\xi,d}\) 有界更强。

规范 Euler 原语也由代数积分实现：

\[
(\theta+1)^{-2d}J(z)
=\int_{[0,1]^{2d}}J(z\,s_1\cdots s_{2d})\,
ds_1\cdots ds_{2d}.
\tag{5.6}
\]

积分区间固定，且没有新增常数。最后的
\((4\theta+1)\theta^2\) 只对
\(z\Phi/(1-z\Phi)\) 作有限微分，仍保留 (4.7) 的端点消因子和同一小圆盘内的绝对收敛。

因此 (4.6) 是下列实际链上的代数积分：

\[
\Gamma_{13}\times[0,1]^{2d+3},
\tag{5.7}
\]

其中 13 个 torus 变量、2 个 Beta 变量 \(u,v\)、1 个核变量 \(t\)、\(2d\) 个 Euler 变量 \(s_i\) 均已明确。

## 6. 全部有理角共用的一个代数覆盖

固定 \(M\ge3\)。定义有限覆盖

\[
\boxed{
Y^M=Q=
\frac uv\prod_{i=1}^{5}\frac{1-b_i}{1-a_i}.}
\tag{6.1}
\]

对 \(\xi=r/M\)，(5.4) 中 \(Q^\xi\) 直接替换为 \(Y^r\)。在初始积分链的内部取

\[
Y=\exp\!\left(\frac1M\log Q\right).
\tag{6.2}
\]

该分支在整个初始 torus 上单值：每个 \(1-a_i,1-b_i\) 均绕 1 而不绕0；\(u/v>0\) 沿开单位区间变化。于是 \(\Gamma_{13}\times(0,1)^{2d+3}\) 有一个规范 lift，而不是每个参数各自选择不相容的叶。

在 (6.1) 的代数覆盖上，(5.4) 是定义于
\(\mathbb Q(z)\) 的代数有理 form，系数 \(a_{r_d,j}(r/M)\) 为有理数。全部原参数 \(r/M\) 因此属于同一个覆盖、同一个整数链，只改变被积 form 的 \(Y^r\) 分量。

严格的相对同调模型可以这样取得：把 (6.1) 紧化，并保留 \(u,v,t,s_i=0,1\) 及 torus 坐标零极点的边界；去除实际 form 的 polar divisor，再对边界和极点作特征零的嵌入消解。上面的绝对收敛保证原积分属于一个实际相对 period pair。该“收敛代数积分到光滑相对 pair”的一般过程见 Kontsevich–Zagier §4.1；它不使用 period conjecture。

由于所有方程代数地依赖 \(z\)，可在一个去掉有限个异常值的非空参数开集上完成同一个相对族。其整数相对同调的自由部分

\[
\Lambda_z=
H_{16+2d}(X_z(\mathbb C),D_z(\mathbb C);\mathbb Z)/
\text{torsion}
\tag{6.3}
\]

给出实际有限秩 Betti 格；若消解或分块引入额外相对模型，取它们的有限直和。初始 lifted chain 在该格中给出一个固定的整数类；若所选一般比较使用有理链，只需先统一清除一个固定整数分母。

实际 continuation word 在这个格上按拓扑运输作用，故在整数基下为整数可逆矩阵。本文并未求出这些矩阵，也未声称初始微分系统的未知 connection matrix 已因此变为原数域矩阵。

常数项归一化统一是 \((2\pi i)^{-13}\)，不是依赖 \(M,r,q\) 的新周期常数。这对应固定 Tate 归一化；它不会改变 (6.3) 上的整数 monodromy。参见 Kontsevich–Zagier §2.2 对 \(1/(2\pi i)\) 与扩展 period ring 的说明。

## 7. 原反射、半权和 \(q\) 的尺度

### 7.1 原参数反射没有被破坏

从 (3.1) 可见

\[
J_{1-\xi}(Q)=J_\xi(Q^{-1}),
\]

其中本节仅把 Mellin 核记为 \(J_\xi\)。因 \(r_d=2d+1\) 为奇数，

\[
H_{1-\xi,d}(Q)=-H_{\xi,d}(Q^{-1}).
\]

对两重 Beta 变量交换 \(u,v\)，同时交换全部 \(a_i,b_i\)，则
\(Q\mapsto Q^{-1}\)，\(P_0,\Phi\) 保持不变。因此

\[
G_d(1-\xi,z)=-G_d(\xi,z).
\tag{7.1}
\]

这与原 Cauchy 核的反射完全一致。仓库 actual 高三矩 forcing 中
\(+\tfrac12 B_d(k,\xi)V_\xi-\tfrac12 B_d(k,1-\xi)V_{1-\xi}\)
的两项仍是同一原函数的源项；本构造既没有删除一半，也没有把参数微分错误地作用到方向权上。

### 7.2 含 \(M\) 的原实际系数

令 \(q\) 先清分母，并采用仓库的原奇周期权

\[
c_q(r)=\sum_{a\in I_M}q_a
\frac{\sin(2\pi ar/M)}{\sin(2\pi/M)}\in\mathcal O_K,
\qquad K=\mathbb Q(\zeta_M+\zeta_M^{-1}),
\]

\[
\Xi(q)=\sum_{n\ge1}\frac{c_q(n)}{n^2}.
\tag{7.2}
\]

准确地，令 \(\mathcal V_M(q)=\sum_aq_a\Lambda(\pi a/M)\)，则
\(\Xi(q)=2\mathcal V_M(q)/\sin(2\pi/M)\)；本文始终使用仓库 (7.2) 的规范。

奇性 \(c_q(M-r)=-c_q(r)\) 给出

\[
\boxed{
\sum_{r=1}^{M-1}c_q(r)\Psi_0(r/M)=M^2\Xi(q).}
\tag{7.3}
\]

证明只需把
\(\psi_1(r/M)=M^2\sum_{\ell\ge0}(M\ell+r)^{-2}\)
逐个残余类求和，再利用反射项的奇性。

按原 \(t=M^2T\) 的 moment 缩放，原函数恰为

\[
\boxed{
g_q(z)=M^{2d}\sum_{r=1}^{M-1}c_q(r)G_d(r/M,z),}
\tag{7.4}
\]

\[
a_q(z)=M^{2d}\sum_{r=1}^{M-1}c_q(r)\mathcal A_d(r/M,z),
\qquad
b_d(z)=M^{2d+2}\mathcal B_d(z).
\tag{7.5}
\]

为直接核对固定尺度，原 \(D_k^6/D_{2k}\) 在 \(t=M^2T\) 下贡献 \(M^{8k}\)，\(t^d\) 贡献 \(M^{2d}\)，简单极点的 residue 另贡献 \(M^2\)；原 \(\gamma_k\) 正好含 \(M^{-8k}\)。在有理极点部分，恒等式

\[
\sum_r c_q(r)\bigl[\Psi_j(r/M)-\Psi_0(r/M)\bigr]
=-M^2H_{Mj}
\]

与原 \(\mathcal M_0((t+(Mj)^2)^{-1})=-H_{Mj}\) 一致。多项式部分由原 Bernoulli 矩定义给出同一个 \(M^{2d}\) 因子。因此 (7.4)–(7.5) 包括原符号 \((-1)^{d+1}\)，并非另选的比例相同函数。

由 (1.3)、(7.3) 得

\[
\boxed{a_q=g_q-\Xi(q)b_d.}
\tag{7.6}
\]

把 (7.4) 代入第 6 节，\(q\) 只出现在同一覆盖上的代数 form

\[
M^{2d}\sum_{r=1}^{M-1}c_q(r)\,
D_Q^{2d+1}\!\left(\frac{Y^r}{1-t+tQ}\right).
\tag{7.7}
\]

这里 \(D_QY^r=(r/M)Y^r\)。整数链本身与 \(q\) 无关；原中心权为零时自动不贡献。原方向权始终固定，不参与源参数导数。

因此，当且仅当本次反证假定的指定实嵌入满足 \(\Xi_{\rm id}(q)=0\) 时，原代数 Taylor 芽 \(a_q\) 与 (7.4) 这条具体 Cauchy relative period 芽相等。其他嵌入仍保留其各自 \(-\Xi_\sigma(q)b_d\) 项，不能被同时设零。

## 8. 真正新增的接口和仍需验证的量

本构造给出了以下可执行的对象：固定 \(M,d\) 的方程 (6.1)，显式 polar divisor，统一初始 lifted chain，\(q\)-线性的代数 form (7.7)，以及原芽等式 (7.6)。因此，下一步的 Betti 计算可以作用于一个真实的代数相对族，而非一个仅由 rational differential system 猜测的几何来源。

但以下推论不自动成立：

- **最小实现的整格。** 一个 ambient 整格经任意复线性投影可以不离散。若改用已取得的 38 维 moment 商或 56 维 canonical paired 实现，必须证明相应比较核定义于 Betti 的有理结构，或保留完整几何格。
- **特定整数词。** 知道全部拓扑 monodromy 矩阵为整数，并不等于已求出能同时修复原点及保留目标鞍点收益的 word。新的有限相对模型使该问题可明确表述，但还需要实际矩阵和 cycle 标识。
- **关系的算术收益。** \(a_q\) 无条件也可能被写成一个更大 tensor period：\(\Xi(q)b_d\) 本身是 period 的乘积。故 (7.6) 的收益是指定恒等式中该具体常数周期项的消失，以及由原解析定理赋予 \(g_q\) 的可用叶；不能仅以“关系下成为 period”就宣布得到了新超越性结论。
- **CDT 的全部费用。** 相对族的存在不支付 Taylor 分母、数域各嵌入的解析尺寸、能量或系数域扩张。此前 raw Source 的真实分母定理、全部同域 baseline 排除和 number-field entry 条件仍适用。
- **周期比较单射性。** 一个非零 Betti 类或非零 de Rham 类与另一个类的单个 pairing 可以为零。不能把一般 period conjecture、Hodge conjecture 或未知 comparison kernel 单射性暗中加入本证明。

本稿的结论是原 Cauchy–Source 的实际几何桥梁；它不是一般 Milnor 猜想 B 的无条件证明。

## 9. 一般理论的原始来源

- M. Kontsevich、D. Zagier, *Periods* (2001)，§1.1、§2.2、§4.1。§4.1 明确说明收敛的代数积分可用限制标量与特征零消解转成光滑 variety / normal-crossing boundary 的相对 period；§2.2 解释扩展 period ring 与 Tate 归一化。原作者稿：https://www.ihes.fr/~maxim/TEXTS/Periods.pdf 。
- N. Katz、T. Oda, *On the differentiation of de Rham cohomology classes with respect to parameters*, J. Math. Kyoto Univ. 8 (1968)，Theorem 1 给出相对 de Rham 上的规范可积 Gauss–Manin connection。原论文：https://www.its.caltech.edu/~matilde/GaussManinKatzOda.pdf 。
- P. Lairez, *Computing periods of rational integrals*, arXiv:1404.5069，导论说明 rational integral 的 Picard–Fuchs 计算，并区分“对全部 cycles 有效”与“只对一个指定 period 有效”的消去算子。原作者稿：https://arxiv.org/pdf/1404.5069 。

第 2–7 节的显式 Beta / Cauchy / Mellin 变换及规范计算是本稿对原项目对象的直接推导。一般来源只用于所展示代数积分的标准几何实现，不用于替代任何尚未评价的具体 period pairing。

---

# 第 26 篇：cot 代数周期及 deck 不可实现定理

独立原稿：route6-work/actual-cot-algebraic-period.md。

# 实际 cot 原语的代数周期、deck 操作与可核对的全局余项

2026-10-18。本文使用原 Cauchy 函数的规范，接续 original-cauchy-relative-period.md 和 source-cot-primitive-and-cutoff.md。所有结论对固定整数 \(d\ge2\)、\(M\ge3\) 成立。

**确定结论。** 原 cot 参数原语有一个不含对数、也不需要新增核区间的明确代数相对周期表示。同一有限覆盖上的 deck 是实际整数拓扑操作，但对于原 \(G_d\) 的完整共同 period vector，除恒等及至多一个二阶候选外，这些 deck 严格不能等于任何 \(z\) 基底 continuation word 的作用。其证明只用原反射关系和一个直接的严格正积分，不假定 period comparison 单射。

**作用范围。** 这不是排除所有 continuation word，也不是排除某个指定 scalar 与某个 deck period 偶然相等。下文把共同 cycle / period-vector 的作用、单片代数 form 的可积性和原关系下的 Taylor 算术条件分别列出。

## 1. 原函数与完整积分核

置 \(R_d=2d+1\)、\(\theta=z\,d/dz\)，并采用

\[
S_{x,d}(z)=\sum_{k\ge0}s_{x,d}(k)z^k,\qquad
s_{x,d}(k)=
\frac{(4k+1)![(1-x)_k(1+x)_k]^6}
{(k!)^{12}(k+1)^{2d}(1-x)_{2k}(1+x)_{2k}}.
\tag{1.1}
\]

原两个 scalar 为

\[
G_d(\xi,z)=\frac{\pi}{2i}\int_{i\mathbb R}
x^{R_d}\csc^2\pi(x-\xi)(S_{x,d}(z)-1)\,dx,
\tag{1.2}
\]

\[
J_d(\xi,z)=\frac1{2i}\int_{i\mathbb R}
x^{R_d}\bigl(\cot\pi(x-\xi)-\cot\pi x\bigr)
(S_{x,d}(z)-1)\,dx.
\tag{1.3}
\]

积分线向上取向，初始 \(0<\xi<1\)，\(|z|\) 充分小。已经逐系数证明的规范是

\[
\partial_\xi J_d=G_d,\qquad J_d(0,z)=0,\qquad
J_d(1-\xi,z)=J_d(\xi,z),\qquad
G_d(1-\xi,z)=-G_d(\xi,z).
\tag{1.4}
\]

参数移过整数时必须保留实际移动极点的有限 Taylor principal part；本文只在上述初始参数条带构造同一芽。

沿用十个半径 \(\varepsilon=1/100\) 的 Cauchy 圆变量
\(a_1,\ldots,a_5,b_1,\ldots,b_5\)，三个单位圆变量 \(c_1,c_2,c_3\)，以及两个 Beta 变量 \(u,v\in[0,1]\)。定义

\[
Q=\frac uv\prod_{i=1}^{5}\frac{1-b_i}{1-a_i},\qquad
W=\prod_{i=1}^{5}(1-a_i)^{-1}(1-b_i)^{-1},
\]

\[
L(c)=\frac{(1+c_1+c_2+c_3)^4}{c_1c_2c_3},\qquad
\Phi=L(c)\frac{uv(1-u)(1-v)}{\prod_i a_i b_i},
\qquad P_0=\frac{W}{(1-u)(1-v)}.
\tag{1.5}
\]

在这条具体链上，

\[
|\arg Q|\le10\arcsin\varepsilon<\pi/2,\quad
|\Phi|\le16\varepsilon^{-10},\quad
P_0\Phi=W L(c)\frac{uv}{\prod_i a_i b_i}.
\tag{1.6}
\]

特别是，取 \(|z|<\varepsilon^{10}/64\) 时，所有几何级数都一致收敛，两个 Beta 端点的显示分母都被 \(z\Phi\) 消掉。

## 2. 去掉对数的精确 cot 核

令 \(D_Q=Q\,d/dQ\)，以及

\[
\mathcal O_d=(4\theta+1)\theta^2(\theta+1)^{-2d},
\]

其中 Euler 原语严格按 \([z^k]\mapsto(k+1)^{-2d}[z^k]\) 规范。

**定理 2.1。** 对 (1.1)–(1.3) 的同一个原芽，有

\[
\boxed{
J_d(\xi,z)=
\mathcal O_d\,\operatorname{CT}_{13}
\int_{[0,1]^2}
P_0\frac{z\Phi}{1-z\Phi}\,
D_Q^{R_d}\!\left(\frac{Q^\xi-1}{Q-1}\right)
\,du\,dv.}
\tag{2.1}
\]

这里 \(\operatorname{CT}_{13}\) 正好是上述十三个正向圆上的
\((2\pi i)^{-13}\) 归一化积分，没有新增 \(\pi\)、Gamma 或参数相关常数。

**证明。** 已经精确核对的原 \(G_d\) 表示为

\[
G_d(\sigma,z)=
\mathcal O_d\,\operatorname{CT}_{13}\int
P_0\frac{z\Phi}{1-z\Phi}
D_Q^{R_d}\left(\frac{Q^\sigma\log Q}{Q-1}\right)\,du\,dv.
\]

在固定的规范 \(\log Q\) 上直接积分：

\[
\int_0^\xi \frac{Q^\sigma\log Q}{Q-1}\,d\sigma
=\frac{Q^\xi-1}{Q-1}.
\tag{2.2}
\]

有限次 \(D_Q\) 微分与这个参数积分交换合法。为包括 \(\sigma=0\) 的端点，在原虚轴积分中写 \(x=i\eta\)。当 \(0\le\sigma\le\xi<1\) 时，原点附近统一有

\[
|\eta|^{R_d}
|\csc^2\pi(i\eta-\sigma)|
\le C|\eta|^{R_d-2}.
\tag{2.3}
\]

右端可积，因为 \(R_d\ge5\)。虚轴无穷端保留
\(e^{-(2\pi-10\arcsin\varepsilon)|\eta|}\) 的统一指数控制。两重 Beta 的 \(u^{i\eta}v^{-i\eta}\) 模为 1，故同一控制也允许交换这些积分。式 (2.2) 因而确实是原规范 \(J_d(0)=0\) 的参数原语，没有遗漏移动极点常数。

还可直接检查代数核

\[
K_{\xi,d}(Q)=D_Q^{R_d}\left(\frac{Q^\xi-1}{Q-1}\right).
\]

在 (1.6) 的闭扇形上，\(Q=1\) 是可去点；当 \(q=|Q|\) 趋于 0、无穷时，

\[
K_{\xi,d}(Q)=O(q^\xi),\qquad
K_{\xi,d}(Q)=O(q^{\xi-1}),
\tag{2.4}
\]

分别成立。第一式中常数项 1 被至少一次 \(D_Q\) 微分消掉；第二式的指数对全部有限微分保持不变。故 \(K_{\xi,d}\) 全域有界。结合 (1.6)，全部端点和全 \(k\) 求和都有绝对可积控制，证明 (2.1)。证毕。

### 2.1 明确的同一覆盖和整数相对链

对 \(\xi=r/M\)，置

\[
Y^M=Q,\qquad Y=\exp\left(\frac1M\log Q\right)
\]

为初始链上的规范 lift。此时

\[
\boxed{
K_{r/M,d}(Q)=
\left(\frac YM\frac d{dY}\right)^{R_d}
\frac{Y^r-1}{Y^M-1}.}
\tag{2.5}
\]

被积 form 是有限覆盖上的有理 form。用

\[
(\theta+1)^{-2d}H(z)=
\int_{[0,1]^{2d}}H(zs_1\cdots s_{2d})\,ds_1\cdots ds_{2d}
\]

实现 Euler 原语，就得到明确的 lifted chain

\[
\Gamma^{\rm cot}
=\Gamma_{13}\times[0,1]^{2d+2},
\tag{2.6}
\]

总实维数为 \(15+2d\)。原 \(G_d\) 的对数代数化需要额外一个 \(t\) 区间，而 (2.5) 不需要它。

本稿仍采用 original-cauchy-relative-period.md §6 所述的标准相对模型：紧化、保留区间边界及坐标边界、删除实际极点，再作特征零消解；绝对收敛保证该链定义一个实际整数相对类，至多先统一清除一个与 \(q,z\) 无关的固定链分母。有限覆盖及形式均已具体给出，不能把“有理微分方程”单独当作这一步的替代。

## 3. cot 的 deck 极点：精确的单片链验收式

记 \(\zeta=\zeta_M\)，deck 为
\(\delta_j:Y\mapsto\zeta^jY\)。在 \(Q=1\) 的 sheet \(Y=\omega\)、\(\omega^M=1\) 上，\(Y\) 是 \(Q\) 的局部解析函数。因而：

- 若 \(\omega^r=1\)，则 \((Y^r-1)/(Q-1)\) 可去；
- 若 \(\omega^r\ne1\)，则 (2.5) 的最高 pole 精确为

\[
\boxed{
(-1)^{R_d}R_d!(\omega^r-1)
(Q-1)^{-R_d-1}.}
\tag{3.1}
\]

较低 pole 系数也由有理微分 (2.5) 唯一给出，无未知周期常数。

**命题 3.1。** 对一个 \(r\in\{1,\ldots,M-1\}\)，把 (2.6) 的全部底层变量保持不动，只把初始 lift 改为 \(\delta_j\Gamma^{\rm cot}\)。这条未经任何变形的同参数链给出 (2.5) 的绝对收敛积分，当且仅当

\[
\boxed{\zeta^{jr}=1.}
\tag{3.2}
\]

**证明。** 若 (3.2) 成立，所有 \(Q=1\) 交点仍是可去点，其余极点及端点估计不变，所以充分性成立。

若 (3.2) 不成立，初始实链确实在某些内部点横穿 \(Q=1\)：取
\(a_i=b_i=\varepsilon\)、\(c_j=1\)、\(u=v=1/2\)。变动 \(u/v\) 给出 \(Q-1\) 的一个实法向；变动 \(a_1\) 的圆周角给出非零虚法向。因此该限制映射到 \(Q-1\in\mathbb C\) 的实秩为 2，且该点的 \(P_0\Phi\ne0\)。在充分小的正实 \(z\) 及内部 Euler 参数上，其余有理因子仍非零。

(3.1) 的绝对值在这两个实法向上至少含
\(|Q-1|^{-R_d-1}\)，其横向积分含
\(\int_0^\epsilon r^{-R_d}\,dr=\infty\)。所以未经变形的链不是合法绝对收敛 cycle。证毕。

约分后的参数 \(r/M\) 若分母为 \(D\)，条件 (3.2) 恰为 \(D\mid j\)。在该参数的最小覆盖上，只有恒等 deck 通过此项检验。

### 3.1 任意线性组合及确切余项

对固定代数权 \(w_r\)，令

\[
N_w(Y)=\sum_{r=1}^{M-1}w_r(Y^r-1),\qquad
J_w=\sum_r w_rJ_d(r/M).
\]

同一未经变形的 deck 链合法，当且仅当

\[
\boxed{N_w(\zeta^j)=0.}
\tag{3.3}
\]

这是整个组合 form 的判据，因为所有项共用 \(R_d\)、\(\Phi\) 和链；可以在微分前先合并分子。其精确 deck 余项是

\[
\boxed{
\delta_j^*K_w-K_w
=
D_Q^{R_d}\left[
\frac{\sum_r w_r(\zeta^{jr}-1)Y^r}{Q-1}
\right].}
\tag{3.4}
\]

这提供了明确需要消除的 meromorphic form，而不是未定义的“额外周期”。在经消解的相对模型中，若要把穿过新 polar divisor 的 deck 链改成合法链，必须实际解决其与该 divisor 的整数相对交类／边界的消除问题。式 (3.4) 既没有提供这一消除，也没有允许忽略交类而直接填补穿孔。

**必要范围限制。** 命题 3.1 和 (3.3) 只检验所显示的同参数积分链与单片 form。一个已经完成别处相消的 scalar germ 可能沿更大的域延拓；不能由某个特定积分表示的 pole，倒推出该 scalar 的所有解析延拓都不合法。

### 3.2 原奇权的零周期必须保留

采用原方向权

\[
c_q(r)=\sum_{a\in I_M}q_a
\frac{\sin(2\pi ar/M)}{\sin(2\pi/M)},\qquad
c_q(M-r)=-c_q(r).
\tag{3.5}
\]

因为 \(J_d\) 是反射偶函数，

\[
\boxed{\sum_{r=1}^{M-1}c_q(r)J_d(r/M,z)=0}
\tag{3.6}
\]

无条件恒等成立。因此不能把这个完整奇权 cot 和当成原 \(g_q\) 的非零新候选。原非零 \(G\) 方向来自固定权下的参数导数，例如

\[
\left.\frac d{d\epsilon}
\sum_{r=1}^{M-1}c_q(r)J_d(r/M+\epsilon,z)\right|_{\epsilon=0}
=\sum_r c_q(r)G_d(r/M,z).
\tag{3.7}
\]

另一方面，若明确使用半区间 cot 组合
\(2\sum_{1\le r<M/2}c_q(r)J_d(r/M)\)，它的链判据仍是 (3.3)，但对应的分子必须只按这个半区间求和，不能误用完整 Fourier 和。

完整奇权多项式本身仍给出一个可核对的 form 恒等式。令
\(P_q(Y)=\sum_{r=1}^{M-1}c_q(r)Y^r\)，则

\[
\boxed{
P_q(\zeta^j)=
\frac{M}{2i\sin(2\pi/M)}
\sum_{a\in I_M}q_a
\left(\mathbf1_{j\equiv-a\!\!\!\pmod M}
-\mathbf1_{j\equiv a\!\!\!\pmod M}\right).}
\tag{3.8}
\]

证明是有限几何级数求和。式 (3.6) 说明：即使这样一个组合 form 在某个 sheet 有非零 pole，其原指定 period 仍可恒为零。这是必须区分 form 与单个 pairing 的直接实例。

## 4. 原 \(G_d\) 每阶系数的严格非零性

下一节排除 deck shortcut 需要一个无数值误差的非零测试。以下正积分直接来自原 (1.3)，与任何 saddle 运输无关。

当 \(\eta>0\) 时，(1.1) 给出 \(s_{i\eta,d}(k)>0\)。令

\[
A=\cosh(2\pi\eta),\quad c=\cos(2\pi\xi),\quad
B(\eta,\xi)=
\coth(\pi\eta)-\frac{\sinh(2\pi\eta)}{A-c}.
\]

有

\[
B(\eta,\xi)=
\frac{\sinh(2\pi\eta)(1-c)}{(A-1)(A-c)}>0
\quad(0<\xi<1).
\tag{4.1}
\]

将 (1.3) 的 \(x=i\eta\) 与 \(x=-i\eta\) 配对，注意
\(i^{2d+1}=i(-1)^d\)，恰得

\[
[z^k]J_d(\xi,z)
=(-1)^{d+1}\int_0^\infty
\eta^{2d+1}s_{i\eta,d}(k)B(\eta,\xi)\,d\eta,
\qquad k\ge1.
\tag{4.2}
\]

积分绝对收敛；对固定 \(k\)，\(s_{i\eta,d}(k)\) 只有多项式增长，cot 差则指数衰减。对固定 \(\xi\) 的一个紧邻域可对参数微分。因为

\[
\partial_\xi B(\eta,\xi)
=\frac{2\pi\sin(2\pi\xi)\sinh(2\pi\eta)}
{(\cosh(2\pi\eta)-\cos(2\pi\xi))^2},
\]

得到

\[
\boxed{
[z^k]G_d(\xi,z)
=(-1)^{d+1}2\pi\sin(2\pi\xi)
\int_0^\infty
\frac{\eta^{2d+1}s_{i\eta,d}(k)\sinh(2\pi\eta)}
{(\cosh(2\pi\eta)-\cos(2\pi\xi))^2}
\,d\eta.}
\tag{4.3}
\]

除显示的 \(\sin(2\pi\xi)\) 外，被积因子严格为正。因此对全部

\[
0<\xi<1,\qquad \xi\ne1/2,\qquad k\ge1,
\]

\([z^k]G_d(\xi,z)\ne0\)。尤其 \(G_d(1/M,z)\not\equiv0\) 对每个 \(M\ge3\) 成立；在充分小的正实 \(z\) 上该整个芽也非零。

这只证明这些原 auxiliary functions 的非零性；它不对原 Lobachevsky 线性关系作任何循环假设。

## 5. 合法的 \(G\) deck 不能被当作 base continuation word

本节使用原 \(G\) 的共同代数模型，**保留**
\(\log Q/(Q-1)=\int_0^1(1-t+tQ)^{-1}dt\) 的一个额外区间。因此其 lifted chain 为
\(\Gamma^G=\Gamma_{13}\times[0,1]^{2d+3}\)，与第 2 节 cot 的链不同。

令 \(\omega_r(z)\) 表示 \(G_d(r/M,z)\) 在该共同模型中的代数 top form，包含全部 Euler 层和外微分，采用固定 Tate 归一化。实际 form 的 poles 只依赖 \(Q,\Phi,t\) 及底层坐标，对 \(Y\mapsto\zeta^jY\) 不变。所以每个 deck 是该相对族的真实代数自同构，它在 ambient 整数相对同调上给出一个整数可逆操作；\(\delta_j\Gamma^G\) 确为合法链。

由于所有 \(r\) 依赖的非有理因子都是 \(Y^r\)，有精确公式

\[
\delta_j^*\omega_r=\zeta^{jr}\omega_r,\qquad
\int_{\delta_j\Gamma^G}\omega_r
=\zeta^{jr}G_d(r/M,z).
\tag{5.1}
\]

记 \(\rho(w)\) 为同一相对族沿一个合法 \(z\)-base loop word \(w\) 的拓扑继续。所有 \(\omega_r\) 都是基底上的单值代数 form。

**定理 5.1（共同 period vector 的 deck 不可实现）。** 若
\(2j\not\equiv0\pmod M\)，则对任何 \(z\)-base continuation word \(w\)，

\[
\left(\int_{\delta_j\Gamma^G}\omega_r\right)_{r=1}^{M-1}
\ne
\left(\int_{\rho(w)\Gamma^G}\omega_r\right)_{r=1}^{M-1}
\tag{5.2}
\]

作为共同原点邻域的解析继续芽成立。特别是这些两条相对 cycle 的类不相等；甚至模掉全部显示 forms 的共同 period kernel 后仍不相等。

**证明。** 固定一个 \(r\)。由原反射关系，

\[
\int_{\Gamma^G}(\omega_r+\omega_{M-r})
=G_d(r/M)+G_d(1-r/M)=0
\]

是整个初始 \(z\) 芽的恒等式。解析继续保持零芽，因此每个 word 都满足

\[
\int_{\rho(w)\Gamma^G}(\omega_r+\omega_{M-r})=0.
\tag{5.3}
\]

另一方面，(5.1) 给出

\[
\int_{\delta_j\Gamma^G}(\omega_r+\omega_{M-r})
=(\zeta^{jr}-\zeta^{-jr})G_d(r/M,z).
\tag{5.4}
\]

取 \(r=1\)。第 4 节保证 \(G_d(1/M)\ne0\)；而
\(\zeta^j-\zeta^{-j}\ne0\) 恰等价于 \(2j\not\equiv0\pmod M\)。
式 (5.3)–(5.4) 矛盾，证明 (5.2)。证毕。

### 5.1 必须保留的范围限定

本定理排除的是：把整个共同 cover 的一个 deck 对初始 cycle 的作用，直接识别为某个 base word 对该 cycle 的作用；它不是说两个操作不能在某个单独 scalar 上偶然具有相同值。

若 \(M\) 为奇数，所有非恒等 deck 都被排除。若 \(M\) 为偶数，仅
\(j=M/2\) 这个二阶 deck 尚未被本测试排除；本文没有证明它实际可由任何 word 实现。

也没有使用“任意非零 cycle 对任意 form 的 period 非零”。证明只测试两个已经明确给出的 forms，其初始零关系与 deck 后的非零值都已直接计算。

## 6. 即使保留合法 deck，原 Taylor 算术仍有精确余项

令 \(K=\mathbb Q(\zeta_M+\zeta_M^{-1})\)，原 \(q\) 先清分母，方向权仍为 (3.5)。采用原精确分解

\[
\mathcal A_d(\xi,z)
=G_d(\xi,z)-\Psi_0(\xi)\mathcal B_d(z),\qquad
\Psi_0(\xi)=\frac{\psi_1(\xi)-\psi_1(1-\xi)}2.
\tag{6.1}
\]

各 \([z^k]\mathcal A_d(\xi,z)\) 是 \(\xi\) 的有理函数。
\(\mathcal A_d,\Psi_0\) 均反射奇。原尺度为

\[
b_d=M^{2d+2}\mathcal B_d,\qquad
g_q=M^{2d}\sum_r c_q(r)G_d(r/M),\qquad
a_q=g_q-\Xi_0(q)b_d,
\]

\[
\Xi_0(q)=\sum_{n\ge1}\frac{c_q(n)}{n^2}
=\frac{2}{\sin(2\pi/M)}
\sum_{a\in I_M}q_a\Lambda(\pi a/M).
\tag{6.2}
\]

对合法的 \(G\) deck，定义

\[
g_{q,j}=M^{2d}\sum_r c_q(r)\zeta^{jr}G_d(r/M).
\]

逐项应用 (6.1)，得到全阶恒等式

\[
\boxed{g_{q,j}=a_{q,j}+\Xi_j(q)b_d,}
\tag{6.3}
\]

其中

\[
a_{q,j}=M^{2d}\sum_r c_q(r)\zeta^{jr}\mathcal A_d(r/M)\in K[[z]],
\tag{6.4}
\]

\[
\boxed{
\Xi_j(q)=M^{-2}\sum_r c_q(r)\zeta^{jr}\Psi_0(r/M)
=\sum_{n\ge1}\frac{c_q(n)\cos(2\pi jn/M)}{n^2}.}
\tag{6.5}
\]

式 (6.4) 确实位于实数域 \(K\)：将 \(r,M-r\) 配对后，权是
\(c_q(r)(\zeta^{jr}+\zeta^{-jr})\)。式 (6.5) 则把 trigamma 展开为各残余类的绝对收敛级数，再用 \(c_q(M-r)=-c_q(r)\) 即得。

原 \(\mathcal B_d\) 不为零。事实上其第一个系数对所有 \(d\ge2\) 都是 \(29160\)：在 \(k=1\) 的唯一原有理极点 \(x^2=4\) 上，增加 \(d\) 带来的乘子是
\((x^2/4)^{d-2}=1\)，所以原 \(\Psi_0\) 系数与已经全阶核验的 \(d=2\) 规范相同。故 (6.3) 严格给出

\[
\boxed{
g_{q,j}\in K[[z]]
\quad\Longleftrightarrow\quad
\Xi_j(q)\in K.}
\tag{6.6}
\]

只需比较第一个非零 \(b_d\) 系数即可证明必要性；充分性显然。

原反证假设仅是 \(\Xi_0(q)=0\)，从而 \(g_{q,0}=a_q\) 有代数 Taylor 系数。它不提供其他 \(\Xi_j(q)\) 的消失或代数性。若把一个变换后的芽重新选作 CDT 的算术初始函数，就必须处理 (6.5)–(6.6) 的这个明确余项；“整数 monodromy”不能代替这一算术验收。

**这不是每张返回叶的额外要求。** 若 CDT 的算术初始芽始终是原 \(a_q\in K[[z]]\)，共同映射的其他 \(0\) 纤维只需满足所用定理要求的单值／亚纯／全纯条件，其返回 Taylor 系数不需要逐张属于 \(K\)。式 (6.6) 只在重新选取算术初始芽时提供域判据。

## 7. 同一对象的收尾接口与尚未支付的费用

本稿把两个容易混淆的问题落实成了可检查的式子：

1. cot 代数表示给出 (2.5)、同一初始 lift 和全部 \(Q=1\) pole；若改用 deck 链，必须检查 (3.3) 及实际相对交类，而非仅对局部 numerator 作形式相消。
2. 原 \(G\) 的 deck 确是整数 cycle 操作，但定理 5.1 排除了将绝大多数 deck 直接当作 base word 的 shortcut；即使只看某个 scalar，(6.3)–(6.6) 仍留下精确的 Taylor 常数。
3. 原 \(\Xi_0=0\) 使特定 \(a_q\) 等于实际 Cauchy relative period。它没有使半区间 cot 原语的 Taylor 系数自动落入 \(K\)；其原逐系数 digamma 项必须另行处理。对参数积分得到代数 period，不等于得到可直接用于 CDT 的代数系数芽。
4. 本轮完整成对运输和有限 Fourier 截止提供了全原关系方向的实际 B 检测，以及有界长度的非零检测 word 存在性。该结论还没有提供同一个 word 的原点 Taylor 返回、其他已填孔的共同合法性，或全部嵌入的一个可用共同映射。
5. raw Source 的精确分母定理和已有完整整化尺度仍适用；本几何没有消除那些有限处成本。即使改用新的 moment quotient 或相对 period 包，也必须对最终实际标量 / 独立函数族重新控制真实完整 Taylor 分母。
6. CDT 最后需要同一数域、同一实际函数族、同一组各嵌入共同映射的严格预算。ambient 整数相对同调、单个局部 vanishing tube 的 Tate 常数或一个正的指定嵌入解析收益，都不单独提供该预算。

因此现在的下一条具体整数桥梁是：在已给出的原相对族中计算实际 base word 对初始链的作用及边界，比较其 Source 返回部分与原 \(b_d\) 的闭 cycle 图像，先完成实际返回叶的解析验收。若另行把新叶选作算术初始芽，再使用 (6.6) 检验其 Taylor 常数。它是一个已经有具体方程、具体 chains、具体余项的计算问题；当前仍未得到能让一般 \(M\) 的 CDT 预算严格为负的同一对象。

## 8. 依赖与审计文件

- original-cauchy-relative-period.md：原 \(G_d\) 的完整 Beta/Cauchy/Mellin 规范、Fubini、共同 cover 和原 \(M\) 尺度。
- source-cot-primitive-and-cutoff.md：原 cot 的参数规范、反射和实际 value-only Pearson 提升。
- b-algebraic-period.md：原 \(\mathcal B_2\) 的全阶整数系数与真实闭 torus。
- b-torus-vanishing-geometry.md、b_torus_vanishing_check.py、b-torus-vanishing-check.json：原三个 saddle 的局部 Morse / tube 常数及精确符号证书；不含尚未知的全局交数。
- source-beta-type-cutoff.md、transport-canonical-paired-complete.json：实际全参数型上界与完整成对非零认证。

本稿第 2–6 节是对上述原积分的直接推导，不额外假定 period conjecture、Betti comparison 单射、未算出的整数交数或新的超越性定理。

---

# 第 27 篇：闭 torus 的实际 Morse 点与整数局部 tube

独立原稿：route6-work/b-torus-vanishing-geometry.md。

# 原齐次 torus 的三个 Morse 临界值与非零整数 vanishing tube

2026-10-18。输入为 b-algebraic-period.md 的全阶实际恒等式。本稿把原三个 moment saddle 识别为该具体 torus polar divisor 上的六个非退化临界点，并计算每个局部整数 vanishing tube 的标量首项。它不假定原全局 torus 链的交数，也不把局部 cycle 自动认作原 38 维商的本原 Betti 基。

## 1. 原 torus 与约束极点

沿用 13 个变量 \(x,u_1,\ldots,u_6,y_1,\ldots,y_6\)，以及

\[
R=x\prod_{i=1}^{6}\frac{1+y_i}{y_i},\qquad
F=\frac{(1+x)^4}{x}
\prod_{i=1}^{6}\frac{(1+u_i)^2}{u_i}
\prod_{i=1}^{6}(1+y_i)^2,
\]

\[
P=x(1+x)\prod_{i=1}^{6}(1-u_i)(1+y_i).
\]

原标量为

\[
\bar b=-2(\theta+1)^2(2\theta+1)^6
\big[(3\theta+2)J_0-J_1\big],
\]

\[
J_0=\operatorname{CT}\frac{P}{(1+R)(1+zF)},\qquad
J_1=\operatorname{CT}\frac{PR}{(1+R)^2(1+zF)}.
\tag{1.1}
\]

在 \(D_1=\{R=-1\}\) 上置

\[
v_i=\frac{y_i}{1+y_i},\qquad T=\prod_{i=1}^{6}v_i,\qquad x=-T.
\]

于是

\[
\boxed{
F|_{D_1}
=-\frac{(1-T)^4}{T}
\prod_{i=1}^{6}\frac{(1+u_i)^2}{u_i}
\prod_{i=1}^{6}(1-v_i)^{-2}.}
\tag{1.2}
\]

下面只在有限且所有显示分母非零的开集上求临界点；边界 compactification 的全部临界层并未在本稿分类。

## 2. 全部内部临界点及原 cubic

对 \(\log F\) 微分，六个 \(u_i\) 方程均给 \(u_i=1\)。对 \(\log v_i\) 微分给

\[
-\frac{4T}{1-T}-1+\frac{2v_i}{1-v_i}=0.
\]

右端的 \(T\) 与下标无关，因此所有 \(v_i=v\)；若形式求解分母 \(3+T\) 为零，原方程直接给矛盾，不会丢掉额外临界点。代入 \(T=v^6\) 得

\[
P(v):=v^7-3v^6+3v-1=0.
\tag{2.1}
\]

\(v=1\) 不在该开集内。余下六根由

\[
P(v)=(v-1)
(v^6-2v^5-2v^4-2v^3-2v^2-2v+1)
\]

给出。令 \(\rho=v+v^{-1}\)，则

\[
\boxed{\rho^3-2\rho^2-5\rho+2=0.}
\tag{2.2}
\]

该 cubic 判别式为 \(916\ne0\)，且 \(\rho=\pm2\) 均不是根，所以六个 \(v\) 都是单根，并组成三个互逆对。

临界点和增长值为

\[
u_i=1,\qquad y_i=\frac{v}{1-v},\qquad x=-v^6,
\tag{2.3}
\]

\[
\lambda_v=-F_v
=4096\frac{(1-v^6)^4}{v^6(1-v)^{12}}
=4096\frac{(\rho+2)^2(\rho^2-1)^4}{(\rho-2)^4}.
\tag{2.4}
\]

模 (2.2) 约化，可写成

\[
\lambda_v=25959152\rho^2+34355328\rho-15620528.
\tag{2.5}
\]

消去 \(\rho\) 后，\(z_v=1/\lambda_v\) 恰满足

\[
\boxed{
1-385277200z+707092545536z^2
-17592186044416z^3=0.}
\tag{2.6}
\]

这是原 actual 高三矩连接的三个 saddle cubic，所有系数精确相同。相应三个正实值依次约为

\[
2.59554617709833\cdot10^{-9},\qquad
0.000552466383181091,\qquad
0.0396410887605305.
\]

这些小数只用于识别顺序；(2.2)、(2.4)、(2.6) 是精确证明与有理隔离的入口。

## 3. 每个临界点均非退化

使用局部坐标
\((\log u_1,\ldots,\log u_6,\log y_1,\ldots,\log y_6)\)，令

\[
H_v=\operatorname{Hess}\log(F/F_v)
\]

在 (2.3) 评价。两个块没有交叉项。前六维块为
\(\tfrac12 I_6\)，后六维块为

\[
2v I_6+c\,\mathbf1\mathbf1^{\!t},
\qquad
c=-\frac{4v^6(1-v)^2}{(1-v^6)^2}.
\]

因此

\[
\boxed{
\det H_v
=v^6\left(1-\frac{12v^5(1-v)^2}{(1-v^6)^2}\right)\ne0.}
\tag{3.1}
\]

非零性也可不展开 determinant：改用 \(\log v_i\) 坐标，后块为
\(dI_6+c_0\mathbf1\mathbf1^t\)，其中

\[
d=\frac{2v}{(1-v)^2},\qquad
c_0=-\frac{4v^6}{(1-v^6)^2}.
\]

其五个横向特征值为 \(d\ne0\)，纵向特征值满足

\[
d+6c_0
=\frac{vP'(v)}{(1-v)(1-v^6)}.
\]

由第 2 节的单根性及合法开集，右端非零。故全部六个点都是通常的复 Morse 临界点，没有将退化 saddle 混入 Picard–Lefschetz 计算。

## 4. 先做 \(x\) 留数，核对不会发生首项相消

记

\[
B=\prod_{i=1}^{6}(1-u_i)(1+y_i),
\qquad x=-\prod_i v_i.
\]

沿 \(D_1\) 取 \(x\) 方向留数，保留其余 logarithmic volume form，有

\[
\operatorname{Res}_{D_1}\omega_{J_0}
=-\frac{x(1+x)B}{1+zF},
\tag{4.1}
\]

\[
\boxed{
\operatorname{Res}_{D_1}
\bigl[(3\theta+2)\omega_{J_0}-\omega_{J_1}\bigr]
=\frac{xB(-1+3zF)}{(1+zF)^2}.}
\tag{4.2}
\]

式 (4.2) 由一个普通二阶 pole residue 计算即可核对。具体在固定其他变量时 \(R=xA\)，
\(\operatorname{Res}\omega_{J_1}\) 是
\((B/A)\,\partial_x[x(1+x)/(1+zF)]\) 在 \(x=-1/A\) 的值；再用

\[
\frac{xF_x}{F}=\frac{3x-1}{1+x}
\]

合并，就得到 (4.2)。

在临界参数 \(z=z_v\)，有 \(zF=-1\)，所以 (4.2) 的 double-pole 分子为 \(-4xB\)。除了明确的六个 \(1-u_i\) 外，所有因子在该点均非零；内层组合并没有把预期首项消掉。

## 5. 局部 vanishing cycle 的阶数与首常数

固定一个临界点 \(v\)，令

\[
s=-\log(z/z_v),\qquad p=\log(F/F_v).
\]

则 \(1+zF=1-e^{p-s}\)。在第 3 节的 Morse 坐标
\(X_1,\ldots,X_{12}\) 中可取

\[
p=\frac12\sum_{j=1}^{12}X_j^2.
\tag{5.1}
\]

前六个坐标可分别只依赖 \(\log u_i\)：原 phase 对每个
\(w_i=\log u_i\) 的依赖为 \(2\log\cosh(w_i/2)\)，是偶函数。故可选 \(w_i=\sqrt2 X_i+O(X_i^3)\) 的奇解析坐标变换。各 \(u_i\) 因子的偶部为

\[
1-\cosh w_i=-X_i^2+O(X_i^4).
\]

在通常的 Morse vanishing sphere 上，各个奇部逐坐标反射积分为0。因此最低的有效分子是
\(\prod_{i=1}^{6}X_i^2\)，不是常数，也不是六阶分子。

设

\[
c_v=\frac{x_v(1-v)^{-6}}{\sqrt{\det H_v}}\in\overline{\mathbb Q}^{\,\times}.
\tag{5.2}
\]

平方根及 vanishing sphere 取向的选择只改变统一符号。对简单 pole 的局部 residue period，有

\[
\int_{\delta_s}
\operatorname{Res}_{p=s}
\frac{\prod_{i=1}^{6}X_i^2\,dX_1\cdots dX_{12}}{p-s}
=
\frac{64\pi^6}{11!}\,s^{11}.
\tag{5.3}
\]

其常数来自明确的球面积矩

\[
\int_{S^{11}}\prod_{i=1}^{6}\vartheta_i^2\,d\Omega
=\frac{\pi^6}{32\cdot11!},
\]

再用半径 \(\sqrt{2s}\)。这也严格说明该首项非零。

由

\[
\frac{-1-3e^{p-s}}{(1-e^{p-s})^2}
=-\frac4{(p-s)^2}+\frac1{p-s}+O(1),
\]

(4.2) 的 leading double-pole period 是 (5.3) 对 \(s\) 微分再乘 \(-4c_v\)，故从 \(s^{10}\) 起。最后
\(-2(\theta+1)^2(2\theta+1)^6\) 的最高微分项为
\(-128\theta^8\)，而 \(\theta=-\partial_s\)。因此输出从 \(s^2\) 起，并且首项不能消失。

具体地，对该 Milnor sphere 做两个正向 Leray tube，再采用原 13-torus 的常数项归一化
\((2\pi i)^{-13}\)，所得实际局部整数 13-cycle 的标量 period 为

\[
\boxed{
\mathcal V_v(z)
=\pm\frac{8i}{\pi^5}\,
\frac{x_v}{(1-v)^6\sqrt{\det H_v}}\,
s^2\bigl(1+O(s)\bigr).}
\tag{5.4}
\]

这里两个 tube 提供 \((2\pi i)^2\)，所以剩下的归一化为
\((2\pi i)^{-11}\)；常数计算是
\((-128)(-4)\,64\pi^6/(2!(2\pi i)^{11})=8i/\pi^5\)。
由于 \(s=1-z/z_v+O((1-z/z_v)^2)\)，同一首系数也适用于原 \(t_v=1-z/z_v\) 坐标。

式 (5.4) 是局部代数 Milnor geometry 的精确计算。它解释原标量为什么出现 \(t_v^2\log t_v\) 型的 monodromy：其局部整数 vanishing tube 的 period 是非零 \(t_v^2\) 全纯芽。其单个规范首常数为非零代数数乘固定 \(i\pi^{-5}\)，没有新的未知 Gamma 值。

## 6. 两个互逆点的周期相同及当前仍未知的全局交数

在 \(D_1\) 上有代数 involution

\[
x\longmapsto x^{-1},\qquad y_i\longmapsto-1-y_i,\qquad u_i\longmapsto u_i.
\tag{6.1}
\]

它使 \(v_i\mapsto v_i^{-1}\)，保持 \(F|_{D_1}\)，并交换同一临界值的两个 Morse 点。式 (4.2) 连同 logarithmic volume form 也严格保持：\(\prod_i dy_i/y_i\) 的 Jacobian 为 \(\prod v_i=-x\)，而 \(xB\) 变成 \(-B\)，两者乘积恰回到 \(xB\)。所以相容取向下两个局部 tube 的整个 scalar period 相同，非仅首项成比例。

以上给出实际整数 cycles 和代数/Tate 首项规范，但仍有三项不能省略：

1. 原初始全局 torus 类与这些 vanishing cycles 的实际交数尚未计算；不能根据临界点存在就把交数取为 \(1\)。
2. 本稿只分类所述合法开集的全部内部临界点，未完成 compactification 的所有边界临界层。因此不能在未审查边界后宣称整个 ambient \(T_B-I\) 只有这两个局部贡献。
3. 原 38 维 observable quotient 是某个指定 scalar 的微分实现。尚未证明全部 ambient tube periods 都属于该商，或其投影的 Betti 核定义于 \(\mathbb Q\)。

局部 Picard–Lefschetz 运输确实在整数同调上以整数交数作用。下一项具体问题是计算原 \(\Gamma\) 在本族的 vanishing-cycle 分解，并与原 actual saddle image 比较，而不是把单个零 period 直接宣布为零同调类。

---

# 第 28 篇：原 G 的 Q=1 临界方程和三个鞍点

独立原稿：route6-work/g-q1-critical-geometry.md。

# 原 Cauchy 几何的 Q=1 临界点与三个实际鞍点

2026-10-18。本文针对 original-cauchy-relative-period.md 的同一个实际代数积分，直接求出新增极点 Q=1 上的全部有限非退化临界点。它把实际原三鞍点与显式几何联系起来，不借微分方程的奇点表反推临界值。

**结论范围。** 临界点、临界值和 Morse 非退化性均由下文恒等式证明。本文不把临界点的存在或局部消失循环非零，误认为原相对整数链与该循环有非零交数；也没有求出 T16 在这组几何链上的实际作用。

## 1. 保留原几何、原尺度

原 Cauchy 模型有十三个 torus 变量 a_1,...,a_5,b_1,...,b_5,c_1,c_2,c_3 和两个 Beta 变量 u,v。记

\[
L(c)=\frac{(1+c_1+c_2+c_3)^4}{c_1c_2c_3},
\quad
\Phi=L(c)\frac{uv(1-u)(1-v)}{\prod_{j=1}^5a_jb_j},
\]

\[
Q=\frac uv\prod_{j=1}^5\frac{1-b_j}{1-a_j}.
\tag{1.1}
\]

原生成函数含分母 \(1-z\Phi\)，不是 \(1+z\Phi\)。以下在所有显示的零极因子均非零的开环面中工作，并约束 \(Q=1\)。

原代数覆盖是 \(Y^M=Q\)。在 \(Q=1\) 上，它分成 \(Y=\zeta_M^j\) 的 M 个局部分量；下面的临界方程本身与 M 无关。

## 2. 全部临界方程可以显式求解

令 h 为对数 Lagrange 乘子。在 \(Q=1\) 上求 \(\Phi\) 的非零临界点，等价于

\[
d\log\Phi=h\,d\log Q.
\tag{2.1}
\]

三个 c 坐标给

\[
\frac{4c_i}{1+c_1+c_2+c_3}-1=0.
\]

因此 \(c_1=c_2=c_3=1\)，且 \(L=256\)。

五个 a 坐标分别给
\[
-1=h\frac{a_i}{1-a_i},
\]
五个 b 坐标分别给
\[
-1=-h\frac{b_i}{1-b_i}.
\]
两个 Beta 坐标给
\[
\frac{1-2u}{1-u}=h,\qquad
\frac{1-2v}{1-v}=-h.
\]

由此所有临界点必须具有以下精确形式：

\[
\boxed{
a_i=\frac1{1-h},\quad b_i=\frac1{1+h},\quad
u=\frac{1-h}{2-h},\quad v=\frac{1+h}{2+h},\quad c_i=1.
}
\tag{2.2}
\]

代入约束 \(Q=1\)，得到

\[
-\frac{(1-h)^6(2+h)}{(1+h)^6(2-h)}=1,
\]

\[
(1-h)^6(2+h)+(1+h)^6(2-h)
=-4(2h^6-5h^4-12h^2-1)=0.
\tag{2.3}
\]

令 \(U=h^2\)，则

\[
\boxed{2U^3-5U^2-12U-1=0.}
\tag{2.4}
\]

这正是原 moment 标量规范里的鞍点参数方程。它不在 \(U=0,1,4\) 为零，所以 (2.2) 全部合法，没有遗漏 h=0、±1、±2 的额外有限临界点。

这个三次多项式在区间 \((-2,-1)\)、\((-1,0)\)、\((4,5)\) 各有一个根，并且均为简单根。它们分别给出六个不同的 h；每一对 ±h 对应同一个临界值。

## 3. 精确临界值及与原 cubic 的核对

将 (2.2) 代入 (1.1)，有

\[
u(1-u)v(1-v)=\frac{1-h^2}{(4-h^2)^2},
\qquad
\left(\prod a_i b_i\right)^{-1}=(1-h^2)^5.
\]

因此临界增长率为

\[
\boxed{\lambda=\Phi_{\mathrm{crit}}
=\frac{256(1-U)^6}{(4-U)^2},\qquad z_{\mathrm{crit}}=\lambda^{-1}.}
\tag{3.1}
\]

消去 U 得到恰好三个不同的 z 值：

\[
\boxed{
1-385277200z+707092545536z^2-17592186044416z^3=0.
}
\tag{3.2}
\]

这是可直接用多项式除法验证的消元等式。等价地，若从 h 方程直接取 resultant，则

\[
\begin{aligned}
&\operatorname{Res}_h\Big(
-4(2h^6-5h^4-12h^2-1),\\
&\hspace{3cm}(4-h^2)^2-256z(1-h^2)^6
\Big)\\
&\qquad =
2^{32}
\big(17592186044416z^3-707092545536z^2
+385277200z-1\big)^2.
\end{aligned}
\tag{3.3}
\]

平方准确反映 ±h 两个临界点给出相同临界值，不是把六个值当成三个简单节点。

原冻结运输使用的增长率有理隔离区间为

\[
(25,26),\qquad (1810,1811),\qquad
(385275364,385275365).
\]

三个都是正实增长率。最后一个对应 B，即最左侧的正实鞍点 \(r_B\)。本推导的临界值与它完全相同，没有把中间鞍点误标成 B。

## 4. 约束 Hessian 的非退化性

采用局部对数坐标。设
\[
\mathcal L=\log\Phi-h\log Q.
\]
在临界点处，其十五维 Hessian H 分块对角。

三个 c 块是
\[
I_3-\frac14\boldsymbol1\boldsymbol1^t,
\]
特征值为 \(1,1,1/4\)。

其余十二个坐标的 Hessian 对角元为

\[
H_{a_i a_i}=\frac{h-1}{h},\qquad
H_{b_i b_i}=\frac{h+1}{h},
\]

\[
H_{uu}=-(1-h)(2-h),\qquad
H_{vv}=-(1+h)(2+h).
\tag{4.1}
\]

所有这些数均非零。记 \(\nu=d\log Q\) 的坐标列，则

\[
\nu_{a_i}=\nu_{b_i}=-1/h,\qquad
\nu_u=1,\quad\nu_v=-1,\quad\nu_{c_i}=0.
\]

精确求和给出

\[
\boxed{
\nu^tH^{-1}\nu
=\frac{10}{h^2-1}
-\frac1{(h-1)(h-2)}
-\frac1{(h+1)(h+2)}
=\frac{4(2h^2-11)}{(h^2-1)(h^2-4)}.
}
\tag{4.2}
\]

若它为零，则 \(U=11/2\)，但
\[
2(11/2)^3-5(11/2)^2-12(11/2)-1=229/2\ne0.
\]
所以 (4.2) 非零。

对一个可逆对称双线性型 H，其在 \(\ker\nu^t\) 上的限制退化，当且仅当 \(\nu^tH^{-1}\nu=0\)：限制的零向量必须是 \(H^{-1}\nu\) 的倍数，再代入约束即可。故约束 \(Q=1\) 上十四维 Hessian 非退化。

还能给出完整的十四维行列式。在约束切空间上消去最后一个坐标：
\[
\delta\log v=\delta\log u-\frac1h
\sum_{i=1}^{5}(\delta\log a_i+\delta\log b_i).
\]
以其余十四个对数变量为坐标，记限制矩阵为 \(H_{\mathrm{tan}}\)。因为被消去的 \(\nu_v=-1\)，行列式恒等式给出
\[
\det H_{\mathrm{tan}}=\det H\,\nu^tH^{-1}\nu.
\]
这里是复对称双线性型的转置，不是 Hermitian 共轭转置。由上述分块，
\[
\det H=\frac{(h^2-1)^6(h^2-4)}{4h^{10}},
\qquad
\boxed{\det H_{\mathrm{tan}}=
\frac{(h^2-1)^5(2h^2-11)}{h^{10}}\ne0.}
\tag{4.3}
\]
这提供一个不依赖数值特征值的直接非退化证书。

**因此每一个上述临界点都是实际 Q=1 极点上的一个 Morse 临界点。** 在 \(Y^M=Q\) 的每个局部片上同样成立。总共有 \(2M\) 个局部临界点落在每个鞍点值之上；原 scalar 的秩一 monodromy 是所选 form 和解模块的进一步结果，不能把它直接等同于完整 ambient 同调的秩一作用。

## 5. 与闭 torus 齐次 b 模型的临界点相容

闭 torus 模型使用参数 \(\omega\)，满足

\[
\omega^7-3\omega^6+3\omega-1=0,\qquad \omega\ne1.
\]

令

\[
\boxed{\omega=\frac{h-1}{h+1}.}
\tag{5.1}
\]

则 (2.3) 正好化成上述七次式。去掉 \(\omega=1\) 后，等价方程是

\[
p_6(\omega)=
\omega^6-2\omega^5-2\omega^4-2\omega^3
-2\omega^2-2\omega+1=0.
\]

两个模型的临界坐标对应为

\[
a_i=-\frac{1-\omega}{2\omega},\quad
b_i=\frac{1-\omega}{2},\quad
u=\frac{2\omega}{3\omega-1},\quad
v=\frac2{3-\omega}.
\tag{5.2}
\]

G 模型的临界增长率为

\[
\Phi_{\mathrm{crit}}
=\frac{4^{10}\omega^6}
{(1-\omega)^8(3\omega-1)^2(3-\omega)^2}.
\tag{5.3}
\]

b 模型的对应增长率为

\[
-F_{b,\mathrm{crit}}
=\frac{4096(1-\omega^6)^4}
{\omega^6(1-\omega)^{12}}.
\tag{5.4}
\]

由
\[
\omega^6(3-\omega)=3\omega-1
\]
可直接证明 (5.3)=(5.4)；将两边差的分子对 \(p_6\) 作除法，余式也恰为零。这是同一原鞍点的两套实际积分几何之间的局部坐标与临界值对应。

它还不是两个全局相对同调族之间已构造的整数同构，也没有标定原积分链的全局交数。

## 6. Q=1 为什么是相关极点，以及不能省略的分支因子

原核为
\[
\mathcal H_{\xi,d}(Q)
=D_Q^{2d+1}\left(\frac{Q^\xi\log Q}{Q-1}\right).
\]

在 Q=1 附近的原对数支，它全纯。设 Q 绕0整数 n 次，再回到 Q=1 的局部邻域。必须同时继续 \(\log Q\) 与 \(Q^\xi\)。精确返回公式是

\[
\boxed{
\mathcal H_{\xi,d}^{[n]}(Q)
=e^{2\pi in\xi}\left[
\mathcal H_{\xi,d}^{[0]}(Q)
+2\pi in\,D_Q^{2d+1}
\left(\frac{Q^\xi}{Q-1}\right)
\right].
}
\tag{6.1}
\]

不能只写“对数加 \(2\pi in\)”而忘记 \(Q^\xi\) 的相位。对 \(\xi=r/M\)，这个相位是 \(\zeta_M^{nr}\)，属于同一个覆盖的 deck 作用。当 n 为 M 的倍数时，相位才同时对全部参数等于一。

若 \(n\ne0\)，新增部分在 Q=1 有 \(2d+2\) 阶极点，其最高极点系数非零。这给出 Q=1 极点族与真实对数返回的明确局部机制，也解释为何其各覆盖片的参数权是单位根幂。

然而 (6.1) 是 Q 变量路径的公式；原任务要求的是 z 平面的 continuation word。还必须证明原 lifted chain 在某个真实 z 回路下怎样变化，在哪些链片上出现哪些整数 n，并处理边界链。本文没有把一个任意的 Q 变量绕行冒充 \(T_{16}\) 或某个 z 整数词。

## 7. 本结果推进了哪一项接口

本稿完整识别了：同一个实际 G 族、Q=1 极点、六个有限临界点、十四维 Morse 非退化性、原三个精确鞍点值，以及同 b 闭 torus 模型的局部参数关系。它给实际整数消失循环计算一个具体代数模型。

尚需计算的是原相对链与这些消失循环的交数、源反射和原点回路在它们上的整数作用，以及由此产生的词是否同时满足原点 Taylor 与目标鞍点正则条件。单个局部节点非退化不决定这些全局整数。

## 来源和验证

定义 (1.1) 与原 G 的等式来自本轮 original-cauchy-relative-period.md，闭 torus b 定义来自 b-algebraic-period.md。原 cubic 及 B 标签按 frozen 实际系统和 transport-canonical-paired-complete.json。

正文 (2.1)–(4.2) 是直接微分推导。附带 g_q1_critical_check.py 使用精确有理多项式运算核验 (2.3)、(3.3)、(4.2) 及 (5.3)–(5.4)，不使用数值求根作为 Morse 非退化性或三鞍点识别的证明。

---

# 第 29 篇：Q=1 独立审查与完整 DFT 极部公式

独立原稿：route6-work/g-q1-critical-audit.md。

# 原 G 的 Q=1 临界几何：独立审查与原 q 的局部极点公式

2026-10-18。独立审查 g-q1-critical-geometry.md。本文不修改已冻结的运输脚本、数值证书、cross-audit 或原依赖清单。

**审查结论。** 临界方程、resultant 常数、十四维约束 Hessian、与闭 torus \(b\) 参数的换算，以及同时继续 \(Q^\xi\) 和 \(\log Q\) 的返回公式均成立。以下另外给出整个原 \(q\) 核的精确极点消去判据及 cot 版本。该判据首先属于一个指定 \(Q\)-deck 片上的被积形式；它尚不是标量周期好叶的必要条件。

## 1. 临界方程与全部合法解

在稿中指定的开集中，\(a_i,b_i,u,v,c_i\) 及所有显示的零极因子均非零，\(\Phi,Q\) 可取局部对数。\(Q=1\) 是光滑超曲面，因为在对数坐标中

\[
\partial_{\log u}\log Q=1.
\]

因此约束临界点恰由 \(d\log\Phi=h\,d\log Q\) 给出。逐坐标微分为

\[
\frac{4c_i}{1+c_1+c_2+c_3}-1=0,
\qquad
-1=h\frac{a_i}{1-a_i},
\qquad
-1=-h\frac{b_i}{1-b_i},
\]

\[
\frac{1-2u}{1-u}=h,\qquad
\frac{1-2v}{1-v}=-h.
\]

故所有有限解恰具有原稿的形式

\[
c_i=1,\quad
a_i=\frac1{1-h},\quad b_i=\frac1{1+h},\quad
u=\frac{1-h}{2-h},\quad v=\frac{1+h}{2+h}.
\]

代入 \(Q=1\) 后，

\[
(1-h)^6(2+h)+(1+h)^6(2-h)
=-4p(h^2),\qquad
p(U)=2U^3-5U^2-12U-1.
\]

这个恒等式已独立精确展开核对。禁止值为

\[
p(0)=-1,\quad p(1)=-16,\quad p(4)=-1,
\]

所以 \(h=0,\pm1,\pm2\) 都不是被遗漏的有限解。\(p\) 在 \((-2,-1),(-1,0),(4,5)\) 的两端符号分别相反；三次多项式因而恰有三个不同实根，均为简单根。它们给出六个不同的 \(h\)。

这里的“全部”限定于上述开集。它不排除紧化边界、Euler 积分边界或完整 polar divisor 的其他分层临界现象。

## 2. 临界值、消元常数和 B 标签

直接代入给出

\[
\lambda=\Phi_{\rm crit}
=\frac{256(1-U)^6}{(4-U)^2},\qquad z_{\rm crit}=\lambda^{-1}.
\]

在 \(\mathbb Q[U]/(p)\) 中还有一个可复核的更短表示：

\[
\boxed{\lambda=64(268401U^2+408622U+33361).}
\]

令

\[
C(z)=17592186044416z^3-707092545536z^2+385277200z-1.
\]

按一般 \(z\) 的固定多项式次数计算 resultant，独立精确计算得到

\[
\operatorname{Res}_U
\bigl(p(U),(4-U)^2-256z(1-U)^6\bigr)=-16C(z).
\]

由于两式都只含 \(h^2\)，把变量换成 \(h\) 后 resultant 平方；再把第一个多项式乘以 \(-4\)，其 resultant 乘以 \((-4)^{12}\)。所以

\[
\boxed{
\operatorname{Res}_h
\bigl(-4p(h^2),(4-h^2)^2-256z(1-h^2)^6\bigr)
=2^{32}C(z)^2.
}
\]

该 \(2^{32}\) 和平方已独立直接计算核对。平方来自 \(h\) 与 \(-h\) 两个不同临界点，不能抹去其几何重数。

增长率多项式为

\[
\lambda^3-385277200\lambda^2+707092545536\lambda
-17592186044416.
\]

它在三组有理端点上的符号为

| 区间 | 左端符号 | 右端符号 |
|---|---:|---:|
| \((25,26)\) | \(-\) | \(+\) |
| \((1810,1811)\) | \(+\) | \(-\) |
| \((385275364,385275365)\) | \(-\) | \(+\) |

因此三个临界值彼此不同，且恰与冻结运输的三个正增长率相同。最大增长率给最小的正 \(z\)，即实际 B。全部符号核验只用了精确整数运算。

## 3. 十四维约束 Hessian 的显式行列式

使用复对数坐标及复双线性 Hessian，取普通转置，不取 Hermitian 共轭。令

\[
\mathcal L=\log\Phi-h\log Q,\qquad H=\operatorname{Hess}\mathcal L.
\]

三个 \(c\) 坐标块是 \(I_3-\boldsymbol1\boldsymbol1^t/4\)，行列式 \(1/4\)。其余十二个对角元为

\[
H_{a_i a_i}=\frac{h-1}{h},\quad
H_{b_i b_i}=\frac{h+1}{h},\quad
H_{uu}=-(1-h)(2-h),\quad
H_{vv}=-(1+h)(2+h).
\]

逐项微分与原稿一致。除已显示的 \(c\) 块内部外，全部交叉项为零，且

\[
\det H=\frac{(h^2-1)^6(h^2-4)}{4h^{10}}\ne0.
\]

对 \(\nu=d\log Q\)，有

\[
\nu_{a_i}=\nu_{b_i}=-1/h,\quad
\nu_u=1,\quad \nu_v=-1,\quad \nu_{c_i}=0.
\]

于是

\[
\nu^tH^{-1}\nu
=\frac{10}{h^2-1}
-\frac1{(h-1)(h-2)}
-\frac1{(h+1)(h+2)}
=\frac{4(2h^2-11)}{(h^2-1)(h^2-4)}.
\]

这个有理式也已独立化简核对。因 \(p(11/2)=229/2\ne0\)，它在全部六个点都非零。

更明确地，用 \(\nu_v=-1\) 消去切向量中的 \(\delta\log v\)：

\[
\delta\log v
=\delta\log u-\frac1h\sum_{i=1}^5
(\delta\log a_i+\delta\log b_i).
\]

以其余十四个对数坐标作为 \(Q=1\) 的局部坐标，限制 Hessian 的行列式是

\[
\boxed{
\det H_{\rm constr}
=\det H\,\nu^tH^{-1}\nu
=\frac{(h^2-1)^5(2h^2-11)}{h^{10}}\ne0.
}
\]

这可由一行一列的 Schur 补，或由消元后 Hessian 的矩阵行列式引理得到。Lagrange Hessian 的限制正是 \(\log\Phi|_{Q=1}\) 的 Hessian；非线性的嵌入二阶项已经由 \(-h\log Q\) 补偿。由于 \(\Phi_{\rm crit}\ne0\)，\(\Phi|_{Q=1}\) 的 Hessian 同样非退化。

在 \(Y^M=Q\) 上，\(Y^M=1\) 的每个根都是简单根，覆盖在此不分歧。每个增长率上有两个 \(h\)，每个各有 \(M\) 个局部片，故有 \(2M\) 个局部 Morse 点。它们不自动给出 \(2M\) 个在全局同调中独立、或与原链非零相交的类。

## 4. 闭 torus \(b\) 模型的独立重推

为避免把两个模型的 \(u\) 混同，这里把 \(b\) 模型坐标写成 \(x_b,u_{b,i},y_{b,i}\)。在 \(R_b=-1\) 上求 \(F_b\) 的约束临界点，乘子记为 \(\kappa\)。直接微分给出

\[
u_{b,i}=1,\qquad y_{b,i}=-\kappa/2,\qquad
\kappa=\frac{3x_b-1}{1+x_b}.
\]

令 \(\omega=(1+y_b)/y_b\)。由 \(R_b=-1\) 得

\[
x_b=-\omega^{-6},\qquad y_{b,i}=\frac1{\omega-1}.
\]

乘子方程随即变成

\[
\omega^7-3\omega^6+3\omega-1=0.
\]

去掉不合法的 \(\omega=1\) 后，便是原 \(p_6(\omega)=0\)。同一临界点的增长率为

\[
-F_{b,\rm crit}
=\frac{4096(1-\omega^6)^4}
{\omega^6(1-\omega)^{12}}.
\]

因此原稿的 \(b\) 式子不只是一个被假定的对应。

换元

\[
\omega=\frac{h-1}{h+1},\qquad h=\frac{1+\omega}{1-\omega}
\]

给出精确恒等式

\[
p(h^2)=-\frac{16p_6(\omega)}{(1-\omega)^6}.
\]

原稿四组 \(a_i,b_i,u,v\) 坐标换算逐项成立。其 G 增长率变为

\[
\Phi_{\rm crit}
=\frac{4^{10}\omega^6}
{(1-\omega)^8(3\omega-1)^2(3-\omega)^2}.
\]

在 \(p_6=0\) 上，

\[
\omega^6(3-\omega)=3\omega-1,\qquad
1-\omega^6=\frac{4(1-\omega)}{3-\omega}.
\]

两边增长率因此都等于

\[
\frac{4^{10}}
{\omega^6(1-\omega)^8(3-\omega)^4}.
\]

全部分母与 \(p_6\) 互素；两增长率差的分子对 \(p_6\) 的精确余式为零，已另行核对。

一个需要保留的后续范围是：\(b\) 模型的原振幅 \(P_b\) 在 \(u_{b,i}=1\) 处含六个 \(1-u_{b,i}\) 因子。因此 phase 的 Morse 非退化性本身不能证明原 form 的局部周期首项非零。当前稿没有作这个额外推论。

## 5. G 与 cot 核的完整返回相位

记 \(R=2d+1\)，\(D=Q\,d/dQ\)，并在 \(Q=1\) 的原局部支上令

\[
H_\xi^{[0]}(Q)
=D^R\!\left(\frac{Q^\xi\log Q}{Q-1}\right),\qquad
C_\xi^{[0]}(Q)
=D^R\!\left(\frac{Q^\xi-1}{Q-1}\right).
\]

后一个式子是原 cot 参数原语核：它在 \(\xi=0\) 为零，参数导数正是前一个核。两者在原 \(Q=1\) 支上均全纯。

当 \(Q\) 绕零整数 \(n\) 次后，

\[
\log Q\longmapsto\log Q+2\pi in,\qquad
Q^\xi\longmapsto e^{2\pi in\xi}Q^\xi.
\]

因此精确有

\[
\boxed{
H_\xi^{[n]}
=e^{2\pi in\xi}\left[
H_\xi^{[0]}+
2\pi inD^R\!\left(\frac{Q^\xi}{Q-1}\right)\right],
}
\]

\[
\boxed{
C_\xi^{[n]}
=D^R\!\left(\frac{e^{2\pi in\xi}Q^\xi-1}{Q-1}\right).
}
\]

原稿 (6.1) 因而成立。写 \(s=Q-1\)，有

\[
D^R(s^{-1})=(-1)^R R!s^{-R-1}
+\text{较低阶极点}.
\]

对单个参数，G 的新增最高极点系数为
\(-2\pi in\,e^{2\pi in\xi}(2d+1)!\)，在 \(n\ne0\) 时非零。对 \(\xi=r/M\)，幂相位是 \(\zeta_M^{nr}\)，确是原覆盖的 deck 作用；完整 G 返回还依赖整数 \(n\)，并非只依赖 \(n\bmod M\)。

## 6. 原 \(q\) 的整个极点组：精确 DFT 判据

令

\[
\vartheta=\frac{2\pi}{M},\qquad \zeta=e^{i\vartheta},\qquad
c_q(r)=\frac{\sum_{a\in I_M}q_a\sin(ar\vartheta)}
{\sin\vartheta}.
\]

把 \(q\) 作原奇延拓 \(\widetilde q\) 到 \(\mathbb Z/M\mathbb Z\)：在 \(a\in I_M\) 取 \(q_a\)，在 \(-a\) 取 \(-q_a\)，其他位置取零。特别 \(\widetilde q(0)=0\)，非单位处也为零。

于是

\[
c_q(r)=\frac1{2i\sin\vartheta}
\sum_{a\bmod M}\widetilde q(a)\zeta^{ar}.
\]

用有限 Fourier 正交性，任意整数 \(n\) 均满足

\[
\boxed{
S_n:=\sum_{r=1}^{M-1}c_q(r)\zeta^{nr}
=\frac{M}{2i\sin\vartheta}\widetilde q(-n)
=-\frac{M}{2i\sin\vartheta}\widetilde q(n).
}
\]

这里 \(r=0\) 项可加入，因为 \(c_q(0)=0\)。本证明只对已知的有限代数和运算，没有把未知周期关系作 Galois 传递。

记 \(\operatorname{PP}_1\) 为 \(Q=1\) 的完整 Laurent 主部，令

\[
N_n(Q)=\sum_{r=1}^{M-1}c_q(r)\zeta^{nr}Q^{r/M}.
\]

在该局部支上 \(N_n\) 全纯且 \(N_n(1)=S_n\)，所以

\[
\frac{N_n(Q)}{Q-1}
=\frac{S_n}{Q-1}+\text{全纯函数}.
\]

原奇性还给出 \(\sum_r c_q(r)=0\)。因此 cot 求和核恰有

\[
\boxed{
\operatorname{PP}_1
\sum_r c_q(r)\frac{\zeta^{nr}Q^{r/M}-1}{Q-1}
=\frac{S_n}{Q-1}.
}
\]

\(D\) 保持全纯函数的全纯性，故对任意固定非负整数 \(R\)，此式继续精确为

\[
\boxed{
\operatorname{PP}_1\sum_r c_q(r)C_{r/M}^{[n]}
=S_n\operatorname{PP}_1D^R\!\left(\frac1{Q-1}\right).
}
\]

对 G 核，相应公式是

\[
\boxed{
\operatorname{PP}_1\sum_r c_q(r)H_{r/M}^{[n]}
=2\pi in\,S_n\operatorname{PP}_1D^R\!\left(\frac1{Q-1}\right).
}
\]

若使用原 \(g_q\) 规范，两式相应乘固定的 \(M^{2d}\)。因此：

- cot 的整个 \(Q=1\) 极点组消失，当且仅当 \(\widetilde q(n)=0\)；这包含 \(n=0\)。
- G 在 \(n\ne0\) 时有完全相同的消失判据；在 \(n=0\) 原支本来全纯。
- 若 \(\widetilde q(n)\ne0\)，极点阶恰为 \(R+1=2d+2\)。
- 若 \(\widetilde q(n)=0\)，消去的是全部极点，而不只是最高 Laurent 系数。
- 特别 \(n\in M\mathbb Z\) 时，原奇权使整个极点组消去，尽管 \(n\ne0\) 时每个单独参数的 G 核仍有极点。

在原 \(M^{2d}\) 尺度下，G 的最高极点系数可明确写成

\[
\boxed{
\frac{\pi n M^{2d+1}(2d+1)!}{\sin\vartheta}\,
\widetilde q(n).
}
\]

cot 被积核在不同覆盖片上的参数依赖只通过 \(n\bmod M\)；G 还保留对数返回的整数因子 \(n\)。

## 7. 对整数好叶可用的准确范围

第6节给出一个指定局部 deck 片上的求和被积形式在 \(Q=1\) 正则的充要条件。若未来构造要求每个相关链片上的该形式单独正则，这个条件可以逐片使用。

它目前不能被宣布为原标量周期好叶的必要条件：尚未知道真实 \(z\) 继续的链分解、局部交数及不同片的抵消。原 cot 家族本身给出一个明确警示：

\[
J_d(1-\xi,z)=J_d(\xi,z),\qquad
c_q(M-r)=-c_q(r),
\]

从而

\[
\sum_{r=1}^{M-1}c_q(r)J_d(r/M,z)\equiv0.
\]

这个零函数沿每条真实共同 \(z\) 路径继续后仍然为零；然而某个独立指定的 \(Q\) 绕行片上的 cot 求和被积核可以因 \(S_n\ne0\) 而有极点。两者并不矛盾，因为独立 \(Q\) 绕行并不是已经构造的 \(z\) continuation word，也不能代替真实链的全局求和。

因此后续尚需证明哪些 deck 片及整数绕数确实由原 \(z\) 回路产生，如何带取向地出现，以及它们与原链和消失循环的交数。本文没有把 Morse 点、局部 form 极点或非零有限 Fourier 权当作这些未知交数的替代。

---

# 第 30 篇：raw Source 的全素数分母

独立原稿：route6-work/raw-source-sharp-arithmetic.md。

# 实际 raw Source 的最优 LCM 列与原值的完整分母率

本稿给出正向的全阶整性证书，并与 raw-source-good-prime-cost.md 中独立核过的必要条件配合。它不把源系数算术的闭合当作完整周期证明，也不把未知矩/周期坐标纳入 raw Source 的系数类。

## 1. 两个结论

固定整数 \(d\ge1\)，令 \(0<a<m\)、\((a,m)=1\)、\(\xi=a/m\)，并使用仓库实际系数

\[
s_{\xi,d}(k)=
\frac{(4k+1)![(1-\xi)_k(1+\xi)_k]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}},
\qquad t_{\xi,d}(k)=\partial_\xi s_{\xi,d}(k).
\tag{1.1}
\]

写

\[
C_m=m^8\prod_{p\mid m}p^{\lceil8/(p-1)\rceil},
\qquad
e_d=\max\{0,2d-12\},
\qquad D_n=\operatorname{lcm}(1,\ldots,n).
\tag{1.2}
\]

### 定理 A：一列值证书、两列 jet 证书

对每个 \(n\ge1\)，都有真正的整数

\[
\boxed{
a^{2d}C_m^n n^{e_d}D_{2mn}\,
s_{\xi,d}(n-1)\in\mathbb Z,
}
\tag{1.3}
\]

\[
\boxed{
a^{2d}C_m^n n^{e_d}D_{2mn}^{\,2}\,
t_{\xi,d}(n-1)\in\mathbb Z.
}
\tag{1.4}
\]

因此取实际移位及尺度

\[
\widehat S(z)=C_mz S_{\xi,d}(C_mz),\qquad
\widehat T(z)=C_mz T_{\xi,d}(C_mz),
\]

其系数只需固定乘数 \(a^{2d}\)、外部 \(n^{e_d}\)，以及分别一列 \(2m\)、两列 \(2m\) 的 LCM。

当 \(d\le6\) 时，\(e_d=0\)。对于 \(m>2\)，前稿的全剩余类必要条件证明：任意固定外部 \(n^e\) 及固定 LCM 阵列中，值至少有一列 \(\ge2m\)，非退化一阶 jet 至少有两列 \(\ge2m\)。所以本稿的这些列门槛被精确达到。中点 \(\xi=1/2\) 的一阶 jet 退化为有理 Euler 倍数，不宣称两列对中点最优。

### 定理 B：raw 原值的完整前缀分母率

令 \(\delta_n\) 为 \(s_{\xi,d}(0),\ldots,s_{\xi,d}(n)\) 的最小正整数共同分母，并记

\[
B_m=8\log m+8\sum_{p\mid m}\frac{\log p}{p-1},
\]

\[
b_2=4,\qquad
b_m=\frac{4m}{\varphi(m)}
\sum_{\substack{1\le j<m/2\\(j,m)=1}}\frac1j
\quad(m>2).
\tag{1.5}
\]

则不是只有下界，而是完整极限

\[
\boxed{
\lim_{n\to\infty}\frac{\log\delta_n}{n}
=B_m+b_m+e_d.
}
\tag{1.6}
\]

这里 \(B_m\) 是固定坏素数的已核精确率，\(b_m+e_d\) 是所有好素数的精确率。本稿对这个精确等式只声称 raw 原值；没有把它未经证明推广到任意有限输出或 jet 的坏素数精确率。

## 2. 好素数的逐素数幂计数

固定 \(p\nmid m\)，对 \(q=p^j\) 逐层计算赋值。先设 \(q\nmid a\)。两个 Pochhammer 因子的非零根指标在 \(\{1,\ldots,q-1\}\) 中，记为

\[
A_q,\ B_q,\qquad A_q+B_q=q.
\]

允许交换，使 \(A_q\le B_q\)。写 \(k=\ell q+r\)、\(0\le r<q\)。在这一层，所有 \(\ell\) 项精确抵消：

\[
4\ell-12\ell+12\ell-4\ell=0.
\]

剔除 Euler 因子后，这一层的赋值为

\[
\begin{aligned}
V_q(r)
={}&\left\lfloor\frac{4r+1}{q}\right\rfloor
+6\bigl(\mathbf1_{r\ge A_q}+\mathbf1_{r\ge B_q}\bigr)\\
&-\sum_{x\in\{A_q,B_q\}}
\bigl(\mathbf1_{2r\ge x}+\mathbf1_{2r\ge q+x}\bigr).
\end{aligned}
\tag{2.1}
\]

这里保留 \((4k+1)!\) 的 \(+1\)，没有以连续近似替代取整。

若 \(r<A_q\)，Pochhammer 分子尚未出现，且 \(2r<q\)。分母至多出现两个；若两个都已出现，则
\(2r\ge B_q\ge q/2\)，从而
\(\lfloor(4r+1)/q\rfloor\ge1\)。因此 \(V_q(r)\ge-1\)。

若 \(r\ge A_q\)，分子贡献至少6，分母贡献至多4，所以 \(V_q(r)\ge2\)。

特别在 Euler 点 \(r=q-1\)，直接由(2.1)得

\[
V_q(q-1)\ge11.
\tag{2.2}
\]

除端点根为1或 \(q-1\) 等小情形外，等号为
\(3+12-4=11\)；这些端点情形只使值更大。\(q=2\) 直接为12，亦满足(2.2)。

所以对 \(q\nmid a\)，加入 Euler 分母后的每层至少为

\[
-1\quad(q\nmid k+1),\qquad
11-2d\quad(q\mid k+1).
\tag{2.3}
\]

若 \(q\mid a\)，两个根都为0模 \(q\)，于是 Pochhammer 部分给

\[
V_q(r)=
\left\lfloor\frac{4r+1}{q}\right\rfloor
-2\left\lfloor\frac{2r}{q}\right\rfloor
\ge0.
\tag{2.4}
\]

该层最多只需支付 Euler 的 \(2d\)，而这些层的总数恰为 \(v_p(a)\)，故一个固定因子 \(a^{2d}\) 全部覆盖。

现在令 \(n=k+1\)。若 \(q>2mn\)，所有阶乘、Pochhammer 与 Euler 分子分母都不再含这一素数幂，因此没有费用。若 \(q\le2mn\)，一个 \(D_{2mn}\) 提供本层的一个 \(p\)。当 \(q\mid n\) 时，\(n^{e_d}\) 再供 \(e_d\)，且

\[
11-2d+1+e_d\ge0.
\]

这证明(1.3)在所有 \(p\nmid m\) 处成立。

## 3. 坏素数的完整检查

固定 \(p\mid m\)。由 \((a,m)=1\)，此前已核精确公式

\[
v_p(s_{\xi,d}(k))
=v_p((4k+1)!)-12v_p(k!)
-2d\,v_p(k+1)-8k\,v_p(m).
\tag{3.1}
\]

写

\[
\delta_p=\left\lceil\frac8{p-1}\right\rceil-\frac8{p-1}\ge0,
\qquad r_j=k\bmod p^j.
\]

Legendre 求和给

\[
\begin{aligned}
v_p(C_m^k s_{\xi,d}(k))
={}&
\sum_{j\ge1}
\left(
\left\lfloor\frac{4r_j+1}{p^j}\right\rfloor
+\frac{8r_j}{p^j}
\right)\\
&+\delta_p k-2d\,v_p(k+1).
\end{aligned}
\tag{3.2}
\]

各求和项都非负。对 \(j\le v_p(k+1)\)，有 \(r_j=p^j-1\)，该项等于
\(11-8/p^j\)，唯一例外 \(p^j=2\) 比这个式子少1。因此安全统一下界为

\[
v_p(C_m^k s_{\xi,d}(k))
\ge
(11-2d)v_p(k+1)
-\frac8{p-1}-\mathbf1_{p=2}.
\tag{3.3}
\]

在(1.3)中，\(n^{e_d}D_{2mn}\) 至少提供
\((e_d+1)v_p(n)\)，使随 \(v_p(n)\) 的系数非负。额外的 \(C_m^n/C_m^k=C_m\) 提供

\[
v_p(C_m)=8v_p(m)+\left\lceil\frac8{p-1}\right\rceil
>\frac8{p-1}+\mathbf1_{p=2}.
\]

于是固定的剩余亏损也完全支付。(1.3)在所有坏素数处成立，值证书证毕。

这里使用 \(C_m^n\)，不能在不补固定乘数的情况下把它误写成 \(C_m^{n-1}\)。使用移位函数的定义已把这个固定差额纳入了实际对象。

## 4. 参数导数只需再加一个同长 LCM

直接求导得

\[
h_\xi(k)=\frac{t_{\xi,d}(k)}{s_{\xi,d}(k)}
=6\sum_{j=1}^k\left(\frac1{j+\xi}-\frac1{j-\xi}\right)
-\sum_{j=1}^{2k}\left(\frac1{j+\xi}-\frac1{j-\xi}\right).
\tag{4.1}
\]

在 \(k=n-1\) 时，各项为 \(m/(mj\pm a)\)，这些正整数分母全部严格小于 \(2mn\)。因此

\[
D_{2mn}h_\xi(n-1)\in\mathbb Z.
\tag{4.2}
\]

将(4.2)与已证明的(1.3)相乘即得(1.4)。这一步同时包括好、坏素数，没有把参数导数的分母视为零成本。

## 5. 原值前缀费用的精确渐近

### 5.1 大好素数

固定 \(\xi=a/m\)。取 \(p>\sqrt{C n}\)，其中 \(C\) 是足够大的固定常数，仅依赖于 \(m\)。这保证所有 \(0\le k\le n\) 的阶乘和 Pochhammer 整数因子都小于 \(p^2\)，只需计算第一个素数幂层。

设 \(p\equiv h\pmod{4m}\)，令

\[
u(h)=
\min\left\{
\frac{\ell}{m},1-\frac{\ell}{m}
\right\},
\quad
\ell\equiv a h^{-1}\pmod m,\quad1\le\ell<m.
\tag{5.1}
\]

第2节中的最小根满足 \(A_p=u(h)p+O(1)\)。离散式(2.1)的最低值为 \(-1\)，且第一次在

\[
r=\frac{A_p}{2}+O(1)
=\frac{u(h)p}{2}+O(1)
\tag{5.2}
\]

处达到。中点时可能比 \(\lceil A_p/2\rceil\) 晚一个格点，故(5.2)的 \(O(1)\) 不能删掉。除此之外，唯一可能更低的值来自 Euler 点 \(k\equiv-1\pmod p\)，其准确赋值为 \(11-2d\)。

因此，除一个有界宽度的阈值带外，大好素数对前缀分母的第一次贡献为1，其阈值是

\[
p\le2n/u(h)+O(1).
\tag{5.3}
\]

当 \(p\le n+1\) 时，再贡献 \(e_d\) 次；这表示把已存在的一次提高到
\(\max\{1,2d-11\}=1+e_d\)。阈值窄带内只有有界多个整数，因而总误差为 \(O(\log n)\)。

### 5.2 小好素数

对每个 \(p\nmid m\)，逐 \(p^j\) 的计数主项均抵消，剩余每层由有界个取整和指示函数组成。因此对 \(0\le k\le n\)，统一有

\[
|v_p(s_{\xi,d}(k))|
=O_{m,d}\left(1+\frac{\log(n+2)}{\log p}\right).
\tag{5.4}
\]

所以全部 \(p\le\sqrt{Cn}\) 的前缀对数费用至多为
\(O_{m,d}(\sqrt n\log n)=o(n)\)。此处只用最粗的素数个数上界即已足够。

### 5.3 求和

按(5.3)对所有可逆剩余类求和，并使用固定模数的素数等差数列定理，得到全部好素数的完整极限

\[
\lim_{n\to\infty}
\frac1n\sum_{p\nmid m}v_p(\delta_n)\log p
=
\frac1{\varphi(4m)}
\sum_{h\in(\mathbb Z/4m\mathbb Z)^\times}\frac2{u(h)}
+e_d
=b_m+e_d.
\tag{5.5}
\]

固定坏素数由(3.1)与 Legendre 公式给

\[
\sum_{p\mid m}v_p(\delta_n)\log p
=B_mn+O_{m,d}(\log(n+2)).
\tag{5.6}
\]

(5.5)、(5.6)相加即为定理 B。

## 6. 对后续工作的意义与边界

对最常用的 \(d=2\)，原值与 jet 的好素数 LCM 列分别可以且必须达到 \(2m\) 与 \((2m,2m)\)。这是真实的全阶源证书，消除了以较大安全指数掩盖该子模块费用的必要。这里的 \(m\) 是实际约分分母；原方向若经过精确源谱下降，必须使用仍活跃的实际分母。

这些源 germ 仍有正的好素数费用与原坐标中的坏素数费用，因而不是全整超越因子。“可微分恢复全整因子”所用的零费用无限秩基线仍不能从它们启动。

若要服务完整原构造，接下来应把这些最优源行替换到实际缩减系统中，同时核算所有 inverse-Euler 源状态、矩状态和原初值规范。没有证明这些其余分量可以共享同样简单的列阵，也没有因此得到原关系下所需的全部合法叶或负预算。

## 7. 核验与输入

- 原 raw Source 的(1.1)来自固定仓库 ACTUAL_FULL_SOURCE_CLOSURE.md §2、§4。
- \(C_m\)、坏素数精确公式(3.1)已在 cdt-audit.md 交叉核过。
- LCM 列必要条件来自 raw-source-good-prime-cost.md §5。
- 原值精确率定理已由独立代理逐项审查；特别保留中点的一个格点误差和 \(p^j=2\) 的局部例外。
- (1.3)、(1.4)另经 1152 个精确有理数检查：覆盖 \(\xi=1/2,1/3,2/3,1/4,2/5,3/5,5/7,4/9\)、\(d=2,6,8\)、\(1\le n\le24\)。有限检查核验公式，不代替逐素数幂证明。
- 固定模数 PNT 的一手研究出处与网页已列于 raw-source-good-prime-cost.md §7；只用其无条件固定模数特例。

---

# 第 31 篇：raw Source 好素数的精确前缀费用

独立原稿：route6-work/raw-source-good-prime-cost.md。

# Raw Source 的全剩余类好素数费用

本稿把 raw-source-integral-factor-audit.md 的定性障碍推进成实际前缀分母理想的线性下界，并给出任何固定 LCM 行证书都必须满足的逐列门槛。对象仍限于仓库实际值、一阶参数 jet 及规范有理 inverse-Euler 源状态的固定有理微分输出；不把未知矩/周期分量纳入这一系数类。

## 1. 规范化、实际非零块与分母理想

固定数域 \(K\)，令 \(d_K=[K:\mathbb Q]\)。经过参数反射合并、不同 \(d\) 的有理系数转换及一个固定 \(z\) 多项式清分母，实际输出 \(U\) 的充分大阶系数化为

\[
H_k=\sum_{i\in A}s_{\xi_i,d}(k)
\bigl(R_i(k)+Q_i(k)h_{\xi_i}(k)\bigr),
\qquad H=P(z)U,\quad 0\ne P\in K[z].
\tag{1.1}
\]

这里 \(0<\xi_i=a_i/m_i\le1/2\) 已约分，不同 \(\xi_i\) 代表不同的反射类；\(R_i,Q_i\in K(k)\)，且每个保留块至少有一个非零。中点 \(\xi_i=1/2\) 已用

\[
h_{1/2}(k)=-10+\frac6{k+1/2}-\frac1{2k+1/2}
\]

折入 \(R_i\)，因此中点块的 \(Q_i\) 置零。定义

\[
J=\{i\in A:Q_i\ne0\},\qquad
D=4\operatorname{lcm}_{i\in A}m_i.
\tag{1.2}
\]

\(A\ne\varnothing\) 是以下非有理情形。若 \(A\) 为空，清分母后的输出只是多项式，本稿不提供非零费用。

对 \(U=\sum u_kz^k\)，定义完整前缀分母理想

\[
\mathfrak d_n(U)=
\{x\in\mathcal O_K:xu_k\in\mathcal O_K\ (0\le k\le n)\}.
\tag{1.3}
\]

固定排除集可包含 \(D\)、\(K\) 的判别式、所有固定系数的分母及任何固定代数缩放的素因子。以下下界只用排除集之外的素数，故不会重复计入此前单独计算的坏素数费用。

## 2. 每个剩余类的精确首次极点

固定 \(h\in(\mathbb Z/D\mathbb Z)^\times\)。对每个块，取唯一

\[
1\le\ell_i(h)<m_i,\qquad
\ell_i(h)\equiv a_i h^{-1}\pmod{m_i},
\]

并令

\[
r_i(h)=\frac{\ell_i(h)}{m_i},\qquad
u_i(h)=\min\{r_i(h),1-r_i(h)\}.
\tag{2.1}
\]

乘以 \(h^{-1}\) 是分母整除 \(D\) 的有理数模1的自同构，并与取负号交换。因此所有 \(u_i(h)\) 仍互异；反射合并后的两个不同块不会在某个剩余类意外重合。

若素数 \(p\equiv h\pmod D\) 充分大，则 \(\prod_{j=1}^k(j+\xi_i)\) 与 \(\prod_{j=1}^k(j-\xi_i)\) 的首次 \(p\) 因子分别恰在

\[
j_+=\frac{\ell_i(h)p-a_i}{m_i}
=r_i(h)p-\xi_i,
\qquad
j_-=\frac{(m_i-\ell_i(h))p+a_i}{m_i}
=(1-r_i(h))p+\xi_i.
\tag{2.2}
\]

对应的因子分别等于 \(r_i(h)p\)、\((1-r_i(h))p\)，其 \(p\) 赋值均恰为1。第二次同类因子须再等 \(p\) 个序号。

当 \(u_i(h)<1/2\) 时，在任一固定闭区间

\[
\frac{k}{p}\in
\left[\frac{u_i(h)}2+\varepsilon_1,
\frac{u_i(h)}2+\varepsilon_2\right]
\subset
\left(\frac{u_i(h)}2,\min\{u_i(h),1/4\}\right)
\tag{2.3}
\]

上，分子尚未遇到首次因子，长度 \(2k\) 的分母恰遇到较早的一个，阶乘亦为 \(p\) 单位。因而

\[
v_p(s_{\xi_i,d}(k))=-1,\qquad
v_p(h_{\xi_i}(k))=-1.
\tag{2.4}
\]

后一个公式来自唯一的分母参数导数极点：若 \(r_i(h)<1/2\)，其项为 \(-1/(u_i(h)p)\)；若 \(r_i(h)>1/2\)，其项为 \(+1/(u_i(h)p)\)。符号会随剩余类改变，但非零性和赋值不变。

只有真实中点参数才可能满足 \(u_i(h)=1/2\)。对该参数取 \(k/p\) 的固定闭区间包含于 \((1/4,1/2)\)：阶乘一个 \(p\)、两个 Pochhammer 分母各一个 \(p\)，仍得 \(v_p(s)=-1\)，而导数已按第1节合并。

## 3. 值与 jet 必须分别隔离

定义

\[
u_A(h)=\min_{i\in A}u_i(h).
\]

当 \(J\ne\varnothing\) 时另定义

\[
u_J(h)=\min_{i\in J}u_i(h).
\tag{3.1}
\]

第一层隔离使用全部块中唯一最小的 \(u_A(h)\)。在其首次区间内，其他块的 Pochhammer 分母和 \(h\) 均未出现 \(p\) 极点。因此存在指数

\[
k\le\left(\frac{u_A(h)}2+\varepsilon\right)p
\]

使 \(v_{\mathfrak p}(H_k)\le-1\)，并对每个 \(\mathfrak p\mid p\) 成立。

若 \(J\ne\varnothing\)，第二层不要求最早的全部块本身是 jet。只在 jet 子集中选择最小的 \(u_J(h)\)，再取

\[
\frac{k}{p}\in
\left(\frac{u_J(h)}2,
\min\{u_J(h),1/4,u_{J,\mathrm{next}}(h)/2\}\right).
\tag{3.2}
\]

其他 jet 尚未碰到 Pochhammer 极点。所有纯值块即使更早碰到了极点，其赋值也至少为 \(-1\)：因为 \(k<p/4\)，阶乘为单位，长度 \(2k<p/2\) 的两个 Pochhammer 分母总共至多含一个 \(p\)，而分子只能增加赋值。唯一最早的 jet 块则由(2.4)具有赋值 \(-2\)，所以不能被这些值块消掉。故另有

\[
k\le\left(\frac{u_J(h)}2+\varepsilon\right)p,
\qquad v_{\mathfrak p}(H_k)=-2.
\tag{3.3}
\]

以上选择还需保证所用 \(R_i,Q_i\) 没有模 \(\mathfrak p\) 零点或极点。每个固定非零有理函数只排除有界多个 \(k\bmod p\)，且大素数处其分子分母的约化不是零多项式。有限多个 \(\mathfrak p\mid p\) 的禁用集合总大小仍有与 \(p\) 无关的上界。区间内可选整数有与 \(p\) 成正比的数量，故同一个 \(k\) 可以同时避开全部禁用值。小幅移动 \(k\) 也保留(3.2)。

## 4. 实际前缀分母的可计算线性下界

**定理 4.1。** 若(1.1)至少保留一个非零块，则

\[
\boxed{
\liminf_{n\to\infty}
\frac{\log N_{K/\mathbb Q}\mathfrak d_n(U)}{d_K n}
\ \ge\ 
\beta(A,J)
}
\tag{4.1}
\]

其中

\[
\boxed{
\beta(A,J)=
\frac1{\varphi(D)}
\sum_{h\in(\mathbb Z/D\mathbb Z)^\times}
\left(\frac2{u_A(h)}
+\mathbf 1_{J\ne\varnothing}\frac2{u_J(h)}\right).
}
\tag{4.2}
\]

该数是一个可有限计算的正有理数。相同下界在任意固定非零代数系数缩放 \(A_0U(C_0z)\) 后仍成立，因为本证明可以排除其有限个受影响素数。

**证明。** 固定充分小的 \(\varepsilon>0\)。第3节说明前缀理想在每个未排除、满足

\[
p\equiv h\pmod D,\qquad
p\le\frac n{u_A(h)/2+\varepsilon}
\]

的素数处至少含一次全部 \(\mathfrak p\mid p\)；若 \(J\ne\varnothing\)，在

\[
p\le\frac n{u_J(h)/2+\varepsilon}
\]

处还至少再含一次。这里 \(u_J(h)\ge u_A(h)\)，故是嵌套的两次贡献。排除了分歧素数后，\(\sum_{\mathfrak p\mid p}f_{\mathfrak p}=d_K\)，所以归一化范数恰贡献至少一次或两次 \(\log p\)。

令

\[
\vartheta(x;D,h)=
\sum_{\substack{p\le x\\p\equiv h\pmod D}}\log p.
\]

我们先得到不依赖任何渐近素数分布的真实下界

\[
\frac1{d_K}\log N\mathfrak d_n(H)
\ge
\sum_h\vartheta\!\left(\frac n{u_A(h)/2+\varepsilon};D,h\right)
+\mathbf 1_{J\ne\varnothing}
\sum_h\vartheta\!\left(\frac n{u_J(h)/2+\varepsilon};D,h\right)
-O_\varepsilon(1).
\tag{4.3}
\]

固定模数的素数等差数列定理给
\(\vartheta(x;D,h)=x/\varphi(D)+o(x)\)。代入、除以 \(n\)、令 \(\varepsilon\downarrow0\)，得到(4.1)对 \(H\) 的结论。

取固定非零整数 \(A_1\)，使 \(A_1P\in\mathcal O_K[z]\)。由于 \(H_k\) 是 \(U_0,\ldots,U_k\) 的固定整系数线性组合再除以 \(A_1\)，有

\[
A_1\mathfrak d_n(U)\subseteq\mathfrak d_n(H),
\qquad
\log N\mathfrak d_n(U)\ge
\log N\mathfrak d_n(H)-d_K\log|A_1|.
\]

所以同一下界转移到原 \(U\)。证毕。

若只隔离全部块中的最小者，所得旧下界是
\(\varphi(D)^{-1}\sum_h2\eta_h/u_A(h)\)，其中最小者为 jet 时 \(\eta_h=2\)，否则为1。式(4.2)保留了一个值块先出现、jet 稍后出现时的第二次费用，因而更强。

### 4.1 单块与全源位置的显式值

对一个分母 \(m>2\) 的纯值块，令

\[
b_m=\frac{4m}{\varphi(m)}
\sum_{\substack{1\le a<m/2\\(a,m)=1}}\frac1a.
\tag{4.4}
\]

所有剩余类在 \((\mathbb Z/m\mathbb Z)^\times\) 上均匀投影，故单块的(4.2)等于 \(b_m\)；非零一阶 jet 块等于 \(2b_m\)。中点 \(m=2\) 合并后费用为4。

例如 \(b_3=6\)、\(b_4=8\)、\(b_5=15/2\)、\(b_6=12\)。如果每个非中心反射源位置 \(r/M\) 都保留，则 \(u_A(h)=1/M\)；全是纯值时 \(\beta=2M\)，每个非中心块都有非零 jet 时 \(\beta=4M\)。这些等式要求所述实际支持，不能只凭原 \(M\) 就认为任意 \(q\) 都有满支持。

混合例 \(S_{1/5,d}+T_{1/3,d}\) 的(4.2)等于14；只看最小块的旧 \(\eta_h\) 公式仅给11。

## 5. 比平均费用更强的 LCM 逐列必要条件

记

\[
m_A=\max_{i\in A}m_i,\qquad
m_J=\max_{i\in J}m_i
\]

（无 jet 时不定义 \(m_J\)）。设原 \(U\) 有一个固定系数证书

\[
A_0C_0^n n^e
\prod_{\nu=1}^s D_{\lfloor b_\nu n\rfloor}\,u_n
\in\mathcal O_K,
\qquad
D_n=\operatorname{lcm}(1,\ldots,n),
\tag{5.1}
\]

其中 \(e\ge0\) 固定、\(b_1\ge b_2\ge\cdots\ge0\) 为固定实数，缺少的列视为0。

**定理 5.1。** 必须有

\[
\boxed{b_1\ge2m_A;}
\qquad
\boxed{J\ne\varnothing\Longrightarrow b_2\ge2m_J.}
\tag{5.2}
\]

特别

\[
\sum_{\nu=1}^s b_\nu
\ge 2m_A+\mathbf 1_{J\ne\varnothing}2m_J.
\tag{5.3}
\]

**证明。** 在全部非零块中选一个最大分母 \(m_A\) 的参数 \(a/m_A\)，选择可逆剩余类 \(h\) 使 \(h\equiv a\pmod{m_A}\)。单位群从模 \(D\) 到模 \(m_A\) 的投影满射，故可以这样选。该参数变成 \(u=1/m_A\)。任何较小分母参数的 \(u\) 至少为其分母倒数，严格大于 \(1/m_A\)；同分母的其他参数若也取得 \(1/m_A\)，则原参数相差符号，与已合并假设矛盾。因此它唯一最小。

第3节产生 \(k/p\downarrow1/(2m_A)\) 的负赋值系数。若 \(b_1<2m_A\)，取足够小的区间便使所有 \(b_\nu k<p\)。且 \(k<p\)，所以 \(k^e\) 为 \(p\) 单位，(5.1)的所有因子都无法清掉这个负赋值，矛盾。

对 jet 子集同理选择最大分母 \(m_J\)。第二层隔离给 \(k/p\downarrow1/(2m_J)\) 处赋值 \(-2\)。若 \(b_2<2m_J\)，除第一列外所有 LCM 因子在这些 \(k\) 上均为 \(p\) 单位；第一列至多提供一个 \(p\)，因为固定 \(b_1\) 下 \(b_1k<p^2\) 对大 \(p\) 成立。外部 \(k^e\) 仍为单位，不能清除两个 \(p\)，再得矛盾。

上述论证亦通过 \(H=P(z)U\) 转移到 \(U\)：若某个前缀位置 \(k\) 的 \(H_k\) 具有赋值 \(-1\) 或 \(-2\)，它是有限个 \(U_{k-j}\) 的固定线性组合。所有 \(k-j<p\) 且 \((k-j)/p-k/p\to0\)。在假设不满足(5.2)时，证书对这些有限个系数给出统一的赋值下界0或 \(-1\)，固定整系数组合不可能产生更低赋值。证毕。

这个门槛直接用于固定 LCM 列阵的行费用；它不是把状态实现维数当作实际秩。额外 \(n^e\) 的积分证书不能规避本定理，因为检测到的好素数严格大于该系数序号。

## 6. 对线路⑥的精确作用范围

式(4.1)针对真实前缀分母理想，不只针对某个上界证书。式(5.2)则进一步限制所有固定 LCM 列阵与固定外部 \(n^e\) 因子的可能选择。两者均保留实际非零源支持，因而可与有限导子下降相容：必须先做实际反射合并并删除零块，再读取 \(m_A,m_J\)。

这些结论不能直接宣称某个完整 CDT 预算为负或为正。CDT 还要知道整个标量族的实际秩、所有行的费用与排序、所有嵌入的合法映射及其能量。它们也不限制未写成(1.1)的矩/周期输出、新的无限 Hadamard 操作或经过实际 monodromy 继续才形成的分支。

## 7. 一手引用

本稿关于 source 系数及反射合并的输入和证明见 raw-source-integral-factor-audit.md。

唯一新增外部定理是固定模数的素数等差数列渐近。可核验的一手研究论文为 Jesse Thorner、Asif Zaman，*Refinements to the prime number theorem for arithmetic progressions*，arXiv:2108.10878v2，§1.2：

https://arxiv.org/html/2108.10878v2

该节明确给出无条件的 \(\sum_{p\le x,\ p\equiv a\bmod q}\log p=x/\varphi(q)(1+o(1))\) 及更强误差项；本稿只用固定 \(D\) 的这一特例，没有使用 GRH。网页核验标识为 turn54view0，主报告若引用网页需自行打开。

---

# 第 32 篇：固定积分因子处理的范围

独立原稿：route6-work/raw-source-integral-factor-audit.md。

# 原 raw Source 的全整因子审计与方向替换交叉核

本稿针对固定仓库的实际源系数，不把“固定坏素数已付费”提升为“全素数整系数”。它也区分原 raw Source、完整矩方程的未知周期分量与本次直接二重对数源。

## 1. 扩大族方向 a 替换的独立交叉核

已独立核对 `expanded-baseline.md` 第 4–8 节及 Brown 原稿的 shuffle 实现。以下细节全部成立。

对 \(a=\min\{n\ge1:s_n\ne0\}\)，原实际 \(C=\sum s_nz^n/n\) 给

\[
T_{\beta,q}(z)=\int_0^z\frac{C(u)^2}{1-\beta u}\,du,
\]

\[
(T_{\beta,q})_n=
\frac1n\sum_{k+l+j=n-1}\frac{s_ks_l\beta^j}{kl}.
\]

在好素数 \(p\nmid N\) 处，非零项的 \(p\)-自由部分均至少为 \(a\)。对 \(v_p(n),v_p(k),v_p(l)\) 排序后，三个上界分别为

\[
v_p(D_n),\qquad
v_p(D_{\lfloor n/a\rfloor}),\qquad
v_p(D_{\lfloor n/(2a)\rfloor}).
\]

第三项使用 \(k+l\ge2a p^{\min(v_p(k),v_p(l))}\)，是真实方向收益。固定坏素数乘子

\[
\prod_{p\mid N}p^{\lceil\log_pa\rceil+\lceil\log_p(2a)\rceil}
\]

补足全部剩余差額，不随 Taylor 阶数增长。带外部 \(n\) 的细型证书也成立。

代数独立性中的关键坐标同样有效。把活跃字母 \(\beta\) 排在最前，选择另一个活跃字母 \(j\)。展开

\[
T_{\beta,q}=-2\beta^{-1}\sum_{i,j}c_ic_j\mathscr I_{\beta ij}
\]

时，Lyndon 字 \(\beta jj\) 的系数为 \(-2\beta^{-1}c_j^2\ne0\)。同一字母多重集在该和中只出现一次，而 shuffle 分解保留多重集，因此没有隐藏约消。此坐标与 \(F,Q_i,Q_\star\) 所用的含 0 坐标块分离。用这个坐标替换 \(T_{\beta,q}\) 是可逆的三角多项式坐标变换。

所以方向 \(a\) 的替换、精确秩保持和所列逐因子算术证书转移均通过交叉核。该结论仍不转移依赖 \(G\) 特定分子的更深约消；原稿保留了这一范围。

## 2. 实际 raw 源与“全局有界分母”的定义

仓库 `ACTUAL_FULL_SOURCE_CLOSURE.md` 第 2、4、5 节定义

\[
S_{\xi,d}(z)=\sum_{k\ge0}s_{\xi,d}(k)z^k,
\qquad T_{\xi,d}(z)=\partial_\xi S_{\xi,d}(z),
\]

\[
s_{\xi,d}(k)=
\frac{(4k+1)![(1-\xi)_k(1+\xi)_k]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}}.
\tag{2.1}
\]

以下 \(d\) 均为固定正整数；实际仓库使用 \(d\ge2\)。实际源位置是 \(\xi=r/M\in(0,1)\)，权 \(c_q(r)\) 为固定代数数，第二通道确为参数导数。源伴随系统还保留边界常数与系数逐项的有理 inverse-Euler 状态。

这里称代数系数 Taylor germ \(U\) 全局有界分母，是指存在固定非零代数数 \(A,C\)，使 \(A U(Cz)\) 的所有 Taylor 系数均为代数整数。原始整系数是其中 \(A=C=1\) 的特殊情况。固定缩放只能改变有限个素数处的赋值。

此前已核对的坏素数尺度

\[
C_m=m^8\prod_{p\mid m}p^{\lceil8/(p-1)\rceil},
\quad \xi=a/m,
\]

只解决 \(p\mid m\)。下面给出无穷多个 \(p\nmid m\) 的独立障碍，因此不能把该尺度当作全局有界分母证明。

## 3. 好素数上的负赋值区间

先设 \(0<\xi<1/2\) 有理，约分分母为 \(m\)。取

\[
p\equiv1\pmod{4m}
\]

为充分大的素数。固定一个闭区间

\[
[u_1,u_2]\subset
\left(\frac\xi2,\min\{\xi,1/4\}\right).
\tag{3.1}
\]

对其中所有满足 \(k/(p-1)\in[u_1,u_2]\) 的整数 \(k\)，有

\[
\boxed{v_p(s_{\xi,d}(k))=-1.}
\tag{3.2}
\]

**证明。** \(4k+1<p\)、\(k+1<p\)，故阶乘与 \((k+1)^{2d}\) 均为 \(p\)-单位。\((1+\xi)_k\) 的首个含 \(p\) 因子位于乘积 \(\prod_{j=1}^k(j+\xi)\) 的

\[
j=\xi(p-1),\qquad j+\xi=\xi p.
\]

分子长度 \(k<\xi(p-1)\) 尚未达到它，分母长度 \(2k>\xi(p-1)\) 恰达到一次。\((1-\xi)_{2k}\) 的首个含 \(p\) 因子在

\[
j=(1-\xi)(p-1)+1,
\]

而 \(2k<(p-1)/2\)，尚未达到。每个已出现的 \(p\) 因子赋值恰为 1，故总赋值为 \(-1\)。证毕。

令

\[
h_\xi(k)=\partial_\xi\log s_{\xi,d}(k)
=-12\xi\sum_{j=1}^k\frac1{j^2-\xi^2}
+2\xi\sum_{j=1}^{2k}\frac1{j^2-\xi^2}.
\tag{3.3}
\]

同一区间只有刚才一个 \(p\)-极点，来自分母 \(j+\xi=\xi p\)，其项为 \(-1/(\xi p)\)。其余项 \(p\)-整，所以

\[
\boxed{v_p(h_\xi(k))=-1.}
\tag{3.4}
\]

每个充分大 \(p\) 有与 \(p\) 成正比的 \(k\) 满足 (3.1)，不是只有一个可能被固定微分因子恰好消掉的序号。

### 3.1 中点参数

若 \(\xi=1/2\)，改取固定闭区间

\[
[u_1,u_2]\subset(1/4,1/2),\qquad k/(p-1)\in[u_1,u_2],
\quad p\equiv1\pmod4.
\]

此时 \((4k+1)!\) 恰含一个 \(p\)，两个长度 \(2k\) 的 Pochhammer 分母各含一个 \(p\)，分子尚未出现，故仍有 \(v_p(s_{1/2,d}(k))=-1\)。参数导数此时退化为有理倍数：

\[
h_{1/2}(k)=-10+\frac6{k+1/2}-\frac1{2k+1/2}.
\tag{3.5}
\]

这是 (3.3) 的望远镜求和，不能把两个相反的中点极点当作一个未约消极点。

### 3.2 所需素数确有无穷多个

这里只用 \(p\equiv1\pmod D\) 的特殊情形，甚至不需要一般素数等差分布定理。若这类素数只有有限个，把它们及 \(D\) 都整除的一个整数代入 \(\Phi_D(X)\)。因 \(\Phi_D(0)=1\)，新素因子不整除该整数和 \(D\)；圆分根的阶于是恰为 \(D\)，该素因子又满足 \(p\equiv1\pmod D\)，矛盾。因此可同时避开任意有限坏素数表。

## 4. 反射参数必须先合并

对 \(0<\xi<1\)，直接用 Pochhammer 移位得

\[
s_{1-\xi,d}(k)=r_\xi(k)s_{\xi,d}(k),
\]

\[
r_\xi(k)=
\left(\frac\xi{1-\xi}\right)^5
\left(\frac{k+1-\xi}{k+\xi}\right)^6
\frac{2k+\xi}{2k+1-\xi}.
\tag{4.1}
\]

求参数导数时注意左侧是 \(1-\xi\) 的复合函数：

\[
\partial_\eta s_{\eta,d}(k)\big|_{\eta=1-\xi}
=-r_\xi(k)s_{\xi,d}(k)h_\xi(k)
-(\partial_\xi r_\xi(k))s_{\xi,d}(k).
\tag{4.2}
\]

所以一对参数 \(\xi,1-\xi\) 的所有实际源值和一阶 jet，在系数有理函数意义下可合并到 \(u=\min(\xi,1-\xi)\) 的一个值—导数对。不同 \(d\) 只再改变一个 \((k+1)\) 的有理幂。

## 5. 固定有理微分输出不能产生全局有界分母的超越 germ

对任意固定 \(P\in K[z,\theta]\)，当 \(k\) 充分大时，\(P S_{\xi,d}\) 的第 \(k\) 系数可写成 \(s_{\xi,d}(k)R(k)\)、\(R\in K(k)\)：每个有限移位比值 \(s(k-j)/s(k)\) 都是 \(k\) 的有理函数。

对参数导数同样有

\[
P T_{\xi,d}:\quad
s_{\xi,d}(k)\bigl(R(k)+Q(k)h_\xi(k)\bigr),
\qquad R,Q\in K(k),
\tag{5.1}
\]

因为对有限移位比值求参数导数仍是有理函数。规范 inverse-Euler 状态对应再乘 \((k-\lambda)^{-j}\)，仍在这个形式内；保留的有限边界项只改变有限个系数。

**定理 5.1。** 固定有限个有理 \(\xi_i\in(0,1)\)。从其实际 \(S_{\xi_i,d_i},T_{\xi_i,d_i}\) 及规范源 inverse-Euler 状态，作有限个 \(K(z)\) 线性组合和固定有理微分操作，得到一个代数系数 Taylor germ \(U\)。若 \(U\) 全局有界分母，则 \(U\in K(z)\)。

**证明。** 先用一个固定多项式清除输出的 \(z\) 分母。若 \(U\) 全局有界分母，清分母后的 germ 仍如此。由 (4.1)–(5.1)，其充分大阶系数可写成

\[
\sum_{i=1}^v s_{u_i,d}(k)
\bigl(R_i(k)+Q_i(k)h_{u_i}(k)\bigr),
\quad 0<u_1<\cdots<u_v\le1/2,
\tag{5.2}
\]

其中 \(R_i,Q_i\in K(k)\)。在 \(u_i=1/2\) 时，先用 (3.5) 把 \(Q_i h_{u_i}\) 并入 \(R_i\)。

若所有这些有理函数均为零，则清分母后的输出为多项式，原 \(U\) 有理，结论成立。否则取最小的非零参数 \(u_i\)。若 \(u_i<1/2\)，选择闭区间

\[
[v_1,v_2]\subset
\left(\frac{u_i}{2},
\min\{u_i,1/4,u_{i+1}/2\}\right),
\tag{5.3}
\]

最后一项在没有后续参数时删去。区间非空。令 \(p\equiv1\pmod{4\operatorname{lcm}(\operatorname{den}(u_j))}\) 充分大，并避开系数域分歧、所有固定系数的分母、输出所假设的固定缩放等有限素数集。

在 (5.3) 中有线性多的整数 \(k\)。各非零有理函数 \(R_i,Q_i\) 的分子、分母模某个 \(\mathfrak p\mid p\) 只排除有界个 \(k\)，故可选 \(k\) 使所需非零有理函数均为 \(\mathfrak p\)-单位。

第 3 节给出当前最小参数项的赋值：若 \(Q_i\ne0\)，它为 \(-2\)；若 \(Q_i=0,R_i\ne0\)，它为 \(-1\)。所有较大参数在此区间尚未触及其首个 Pochhammer 分母极点，故其 \(s\) 和 \(h\) 都 \(\mathfrak p\)-整，所有较大参数项赋值至少为 0。因此最低负赋值项不能被抵消。

若唯一剩余参数为 \(1/2\)，使用第 3.1 节区间并避开合并后 \(R_i\) 的有限根，得到赋值 \(-1\)。

这样对无穷多个未被固定缩放影响的好素数，输出都有负赋值系数，与全局有界分母矛盾。证毕。

**范围。** 该定理覆盖实际原源值、一阶参数 jet、源伴随导数及仓库按系数有理乘子实现的规范 inverse-Euler 源状态。它不把未知矩/周期坐标归入 (5.2)，也不声称任意交错的变参数、无限级数运算或新积分核仍属此类。尤其不能由此排除完整高三矩 Source 的全部可能新输出。

## 6. 零参数：最先出现的全整输出是代数的

原 \(r/M\) 通道不含 \(\xi=0\)，但可检查这个参数极限是否带来可添加的整系数超越因子。直接代入得

\[
s_{0,d}(k)=\frac{(4k+1)\binom{4k}{2k}}{(k+1)^{2d}},
\qquad T_{0,d}=0.
\tag{6.1}
\]

由 Catalan 恒等式

\[
\frac{(4k+1)\binom{4k}{2k}}{k+1}
=(2k+1)\operatorname{Cat}_{2k+1},
\]

有

\[
(\theta+1)^{2d-1}S_{0,d}(z)
=\sum_{k\ge0}(2k+1)\operatorname{Cat}_{2k+1}z^k.
\tag{6.2}
\]

右侧既整系数又代数。具体地，

\[
B(z)=\sum_{k\ge0}\operatorname{Cat}_{2k+1}z^k
=\frac{2-\sqrt{2+2\sqrt{1-16z}}}{4z},
\]

而 (6.2) 等于 \((2\theta+1)B\)。

**命题 6.1。** 若 \(P\in\overline{\mathbb Q}[X]\setminus\{0\}\)，并且 \(P(\theta)S_{0,d}\) 全局有界分母，则

\[
(X+1)^{2d-1}\mid P(X).
\tag{6.3}
\]

因此该输出代数，不能成为“整系数超越因子恢复”准则中的超越因子。

**证明。** 设 \(P(X)=(X+1)^rQ(X)\)、\(Q(-1)\ne0\)。对充分大的好素数 \(p>3\)，取 \(k=p-1\)。Legendre 赋值直接给

\[
v_p\!\left((4k+1)\binom{4k}{2k}\right)=1,
\]

而 \(v_{\mathfrak p}(P(p-1))=r\)。所以该输出第 \(p-1\) 系数的赋值为

\[
1-2d+r.
\]

固定缩放只能影响有限素数，故需 \(r\ge2d-1\)。由 (6.2) 及代数函数对微分封闭，输出代数。证毕。

本命题只针对固定 Euler 多项式；不把尚未证明的任意零参数有理微分分类混入结论。

## 7. 对新恢复准则的实际含义

`elliptic-hadamard-obstruction.md` 的零入口准则要求一个在所有目标合法映射上可恢复的全整超越 germ。原 raw 源不能仅凭坏素数缩放或固定 Euler 处理提供这个因子：

- 对实际 \(0<\xi<1\) 的有限源值—一阶 jet 规范模块，定理 5.1 表明全局有界分母输出只能有理。
- 对额外的 \(\xi=0\) 特化，所有能经固定 Euler 多项式得到的全局有界分母输出均落入明确的代数模块。
- 源模块之外的矩/周期坐标、改变系数运算的新变换，以及是否有跨这些模块的新全局恢复，仍需独立研究。

这给出一个真实的范围边界：本次椭圆 Hadamard 候选被整系数超越因子排除，不能据此把原高维 Source 也一并排除。后者在好素数处保有不可由固定局部整化消除的分母结构。该差异本身不产生所需负预算，也没有解决实际配对或 92 维运输。

## 8. 文献与仓库输入

- Francis Brown，*Single-valued hyperlogarithms and unipotent differential equations*，https://www.ihes.fr/~brown/RHpaper5.pdf ，Theorem 3.3 与 Corollary 3.13。用于第 1 节交叉核的 shuffle 自由性；没有使用实解析单值版本代替 holomorphic germ。
- 固定仓库 `research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md`，第 2、4、5 节。用于实际 \(S,T\)、参数导数、边界和 inverse-Euler 实现的定义。
- 本次 `cdt-audit.md` 第 2–3 节。提供约分参数的固定坏素数赋值和原尺度核对；本稿第 3–5 节加入与之独立的无穷好素数限制。

本稿的好素数区间、反射参数合并、定理 5.1 和零参数命题均有上列显式证明，不依赖有限阶数值外推。独立代理已逐项交叉核对第 3–6 节；另有 146 个有理数精确检查，覆盖反射恒等式及导数符号、好素数区间赋值、中点退化和零参数 Catalan 恒等式。这些有限检查只核验公式实现，不代替无限素数论证。

---

# 第 33 篇：CDT 定理与同对象的预算责任

**时序与范围说明。** 本篇末节当时尚待完成的全方向实际配对、整数好返回和实际独立秩，已分别由本卷对应定理完成；新的实际21行还具有完整两列分母证书。严格负预算仍未完成，遗漏值映射类已由新定理排除。本篇raw单源费用和受限模板的排除仍按原对象范围保留。

独立原稿：route6-work/cdt-audit.md。

# 线路⑥：CDT 原始定理、raw Source 坏素数费用与受限延拓容量

日期：2026-10-18。本文区分外部已发表定理、本轮直接证明及仍未完成的接口。没有得到 Milnor 猜想 B 的完整证明。

**与已有仓库工作去重。** 原 ray 稿 §4 已将固定坏素数的指数费用计入完整公分母，§10 已显式使用 \(Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil}\) 及相应坐标与 LCM 阵列。因此，下面的 \(C_m\) 是既有整化方式在约分后单源上的复核，不能登记为新构造，也不能据此声称仓库遗漏了该费用。本轮补充的是 raw 单源的**精确坏素数赋值与前缀下界**、非多项式单源经固定微分处理的同率结论，以及一个明确多叶模板类的容量上界。

## 1. 已核对的一手文献与精确终点

1. F. Calegari、V. Dimitrov、Y. Tang，*The linear independence of 1, ζ(2), and L(2,χ₋₃)*，arXiv:2408.15403v2（218页）：<https://arxiv.org/pdf/2408.15403v2>。
2. 同文作者当前稿（220页）：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。定理编号与下列引用一致；后半部页码比 arXiv v2 多一页。
3. 三位作者，*Arithmetic Holonomy Bounds and Effective Diophantine Approximation*，ICM 2026 Proceedings，3，356–376。正式出版信息：<https://authors.library.caltech.edu/records/meecf-0zp15>；可读预印本：<https://arxiv.org/pdf/2510.04156>。

**CDT Theorem 2.5.1。** 对一个在 \(\mathbb Q(x)\) 上线性无关的 holonomic 函数族 \(f_1,\ldots,f_r\in\mathbb Q[[x]]\)，若其第 \(i\) 行分母为 \(\prod_j\operatorname{lcm}(1,\ldots,\lfloor b_{ij}n\rfloor)\)，且每列由零段接一个固定正数构成，令 \(\sigma_i=\sum_jb_{ij}\)、\(\tau=r^{-2}\sum_i(2i-1)\sigma_i\)。同一 \(\phi:(\mathbb D,0)\to(\mathbb C,0)\) 必须使全部 \(f_i\circ\phi\) 在整个圆盘单值亚纯。若 \(\log|\phi'(0)|>\tau\)，则

\[
r\bigl(\log|\phi'(0)|-\tau\bigr)\le E(\phi),\qquad
E(\phi)=\iint_{\mathbb T^2}\log|\phi(z)-\phi(w)|\,d\mu(z)d\mu(w).
\]

其中函数数量是实际标量函数的线性秩；不能用188维或865维的某个状态实现直接替代。一般分母阵列须用 Theorem 8.0.1 的 \(\tau^{\flat\flat}\)，额外积分分母 \(n^{e_i}\) 须按 Theorem 6.0.2 加入 \(\tau^\sharp(e)\)。

**单叶条件。** Proposition 2.9.3 使用有限奇点分拆 \(\Sigma=\Sigma_0\sqcup\Sigma_1\)，要求 \(\phi\) 避开 \(\Sigma_1\)，全部 \(\phi^{-1}(\Sigma_0)\) 位于同一个可缩单叶 \(\Omega\)，且原函数在 \(\phi(\Omega)\) 全纯。一个路径上的配对或局部单射不替代这些条件。这里采用命题的明确全纯假设，不用“沿径向数值有界”替代可去性。

**数域形式。** 对 \(K\) 的全部复嵌入计数（共轭嵌入各计一次），归一化为

\[
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\qquad E_K=\frac1{[K:\mathbb Q]}\sum_\sigma E(\phi_\sigma).
\]

原稿 Remark 8.2.42 给出较强入口条件下的数域版本；仓库 `NUMBER_FIELD_RELAXED_CDT_ZH.md` 对先验 holonomic、纯 LCM 情形另行给出 relaxed 推导，其预算为 \(r(S_K-\tau)\le E_K\)。本轮核对了该推导的秩、共同 jet 跳跃集及有限处分歧因子，未发现额外乘一次域次数的理由。使用该版本时必须保留其 \(e_i=0\) 范围，且不能把命题本身当作 actual maps 已合法的证明。

最终矛盾须严格满足 \(S_K>\tau\) 和 \(r(S_K-\tau)>E_K\)。2026稿 Theorem 2.6 允许同时配置有限处 maps；这给出更多选择，也要求把相应有限处导数与能量一并计入。

## 2. 本轮定理一：原 raw Source 的固定坏素数费用

### 2.1 固定对象

采用仓库实际 source 的原坐标及规范化。令 \(0<a<m\)、\((a,m)=1\)、\(\xi=a/m\)，固定整数 \(d\ge2\)，并写

\[
S_{\xi,d}(z)=\sum_{k\ge0}s_kz^k,
\quad
s_k=\frac{(4k+1)!\bigl[(1-\xi)_k(1+\xi)_k\bigr]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}}.
\tag{1}
\]

原 \(r/M\) 通道先约成 \(a/m\)，不能始终以 \(M\) 代替实际约分后的 \(m\)。以下定理不需要假定任何周期关系。

### 2.2 每阶精确赋值

**定理1。** 对每个 \(p\mid m\)，有

\[
v_p(s_k)=v_p((4k+1)!)-12v_p(k!)-2d\,v_p(k+1)-8k\,v_p(m).
\tag{2}
\]

因此令 \(A_{p,m}=8\bigl(v_p(m)+1/(p-1)\bigr)\)，则

\[
v_p(s_k)=-A_{p,m}k+O_{m,d}(\log(k+2)).
\tag{3}
\]

**证明。** 因 \((a,m)=1\)，对所有 \(j\ge1\)，整数 \(mj-a\) 与 \(mj+a\) 均为 \(p\)-单位。所以 \(v_p((1\pm\xi)_k)=-k\,v_p(m)\)，长度 \(2k\) 时为 \(-2k\,v_p(m)\)。把四个 Pochhammer 因子的赋值代回(1)，立得(2)。Legendre 公式 \(v_p(n!)=(n-s_p(n))/(p-1)=n/(p-1)+O(\log(n+2))\) 给出(3)。证毕。

### 2.3 前缀共同分母具有同一主率

定义 \(D_n\) 为 \(s_0,\ldots,s_n\) 的最小正整数共同分母。则

\[
v_p(D_n)=\max_{0\le k\le n}\max(0,-v_p(s_k))
=A_{p,m}n+O_{m,d}(\log(n+2)).
\tag{4}
\]

**证明。** 取 \(k=n\) 给下界；对每个 \(k\le n\)，(3)的右侧不超过 \(A_{p,m}n+C\log(n+2)\)，给上界。此处系数随 \(k\) 的 \(O(\log k)\) 误差有统一常数，故最大值不能改变线性主项。

因此仅 \(p\mid m\) 的部分已经具有精确对数费用

\[
\sum_{p\mid m}v_p(D_n)\log p
=B_m n+O_{m,d}(\log(n+2)),\qquad
B_m=8\log m+8\sum_{p\mid m}\frac{\log p}{p-1}.
\tag{5}
\]

这是固定有限坏素数集的精确前缀费用；其他素数尚未计入。对 \(m\ge3\)，\(B_m\ge12\log3>13\)。若 \(m\) 含奇素因子，函数 \(p\mapsto p\log p/(p-1)\) 在 \(p\ge3\) 上递增，最小值来自 \(m=3\)；若 \(m\) 为二幂，则 \(m\ge4\)，相应值至少 \(24\log2>12\log3\)。

**直接后果。** 原 \(z\) 坐标中的 raw Source 不可能满足任何固定纯 LCM 分母类型，也不能仅用固定 \(k^e\) 与有限个 LCM 因子修复。对固定 \(p\)，这些分母的赋值至多 \(O(\log k)\)，而(3)需要线性费用。固定代数乘数 \(c_q(r)\ne0\) 只改变 \(O(1)\) 项。

这里“坏素数只有有限个”不意味着费用与逼近阶数无关。它们的赋值随阶数线性增长。

### 2.4 复核已有尺度：显式清除全部 \(p\mid m\) 的线性费用

令

\[
C_m=m^8\prod_{p\mid m}p^{\lceil8/(p-1)\rceil}.
\tag{6}
\]

则对所有 \(k\ge0\) 与全部 \(p\mid m\)，

\[
v_p\bigl((k+1)^{2d}C_m^ks_k\bigr)\ge0.
\tag{7}
\]

**证明。** 由(2)，左侧恰为
\(v_p((4k+1)!)-12v_p(k!)+k\lceil8/(p-1)\rceil\)。
利用 \(8v_p(k!)\le8k/(p-1)\le k\lceil8/(p-1)\rceil\)，其不小于 \(v_p((4k+1)!)-4v_p(k!)\)。最后一项非负，因为 \((4k+1)!/(k!)^4\) 为整数。证毕。

所以对缩放芽 \(S_{\xi,d}(C_mz)\)，其前 \(n\) 项在这些坏素数处可以用 \(\operatorname{lcm}(1,\ldots,n+1)^{2d}\) 清分母。**(7)不声称全素数整性；对 \(p\nmid m\) 仍须建立实际 profile。**

此外，在“用正整数 \(C\) 缩放原变量，再要求固定 LCM 型”的范围内，(3)说明必须有 \(v_p(C)\ge8v_p(m)+\lceil8/(p-1)\rceil\)。故(6)在所列坏素数上的整数指数已最小。

## 3. 本轮定理二：固定微分算子不能免费消掉非多项式单源的坏素数主率

**定理2。** 固定 \(P\in K[z,\theta]\)，\(\theta=z\partial_z\)。若 \(PS_{\xi,d}\) 不是多项式，则对 \(p\mid m\) 及 \(\mathfrak p\mid p\)，其第 \(n\) 系数 \(h_n\) 满足

\[
v_{\mathfrak p}(h_n)
=-e_{\mathfrak p}A_{p,m}n+O_{P,m,d,K}(\log(n+2))
\tag{8}
\]

于全部充分大 \(n\)。其前缀共同分母有相同线性率。

**证明。** 把 \(P\) 写成有限和 \(\sum_{j,l}c_{jl}z^l\theta^j\)。因 \(s_n\ne0\) 且 \(s_{n-1}/s_n\) 为 \(n\) 的有理函数，对所有充分大的 \(n\)，存在固定 \(R_P(X)\in K(X)\)，使 \(h_n=s_nR_P(n)\)。若 \(R_P=0\)，则 \(PS\) 的尾项全部为零，输出是多项式，已排除。因此 \(R_P\ne0\)，除有限个整数外分子分母皆非零。

清除 \(R_P\) 系数的固定分母，写成 \(A(X)/B(X)\) 且 \(A,B\in\mathcal O_K[X]\)。非零 \(A(n)\) 的范数为非零整数，各嵌入的大小至多是 \(n\) 的固定幂，故 \(0\le v_{\mathfrak p}(A(n))=O(\log n)\)；\(B(n)\) 同理。于是 \(v_{\mathfrak p}(R_P(n))=O(\log n)\)。结合(3)与 \(v_{\mathfrak p}(s_n)=e_{\mathfrak p}v_p(s_n)\)，得(8)。前缀结论照(4)证明。证毕。

这一定理允许 \(P\) 杀掉原源或将其化成多项式；这种情形不受(8)限制。也不把单源结论自动推广到参数导数与多源聚合的真实约消。原 \(Pa_q\) 若已消除全部源通道，必须单独计算其实际 Taylor 算术，不能沿用本节下界。

## 4. 本轮定理三：指定的单原点、二重反射模板容量至多4

下面是一个明确受限的模板类，非全部 Source 延拓 maps 的分类。

**定理3。** 设 \(\phi:\mathbb D\to\mathbb C\) 全纯，\(\phi(0)=0\)、\(\phi'(0)\ne0\)、\(\phi^{-1}(0)=\{0\}\)，且 \(1-16\phi\) 的每个零点重数均为偶数。则

\[
|\phi'(0)|\le4.
\tag{9}
\]

**证明。** 因圆盘单连通且所有零点为偶重，可取全盘全纯平方根 \(w^2=1-16\phi\)、\(w(0)=1\)。令 \(u=(1-w)/2\)，则 \(\phi=u(1-u)/4\)。由 \(\phi^{-1}(0)=\{0\}\) 可知 \(u^{-1}(0)=\{0\}\)，且 \(u\) 在整个圆盘避开1。

CDT §2.9.5 的 modular lambda 极值性质给 \(|u'(0)|\le16\)：在 \(\Sigma_0=\{0\}\)、\(\Sigma_1=\{1,\infty\}\) 的 Proposition 2.9.3 模板中，\(\lambda'(0)=16\) 是最大值。这里 \(u\) 具有唯一简单零点，故可取原点的一个足够小单叶，使该命题的几何条件成立。因此 \(|\phi'(0)|=|u'(0)|/4\le4\)。证毕。

若额外要求 \(\phi\) 完全避开 \(1/16\)，直接对 \(16\phi\) 应用相同 lambda 极值，得到更强的 \(|\phi'(0)|\le1\)。

### 4.1 与实际 Source 的关系

对(1)直接用 Gamma 比值或 Stirling 公式得到 \(s_k\sim c_{\xi,d}16^kk^{1/2-2d}\)，\(c_{\xi,d}\ne0\)，所以原点半径为 \(1/16\)。在该点的非整局部指数是 \(2d-3/2\)，与实际系统的二阶反射一致。在一个确实具有非零该分支系数的到达分支上，拉回后亚纯要求穿越重数为偶数。因此(9)覆盖“唯一原点原像，并通过偶分歧统一吸收 source 反射”的模板。

原系统额外 saddle 或其他坏叶只会给这类模板增加条件；不能放宽(9)。但以下两项尚未证明，故不能把(9)提升为任意 source map 的普遍上界：

- 任意合法 map 是否必须只有一个原点原像；
- 在任意新 stem 到达 \(1/16\) 后，实际被使用的所有源分支中是否必有一个非零反射系数。某条到达分支若恰落在反射不变超平面，偶重条件就未必必要。

允许多个原点原像、改用更复杂共同覆盖或用真实换支消去的构造仍在本定理范围之外。

这个限制不能省略。对任意实数 \(T>0\)，令

\[
\phi_T(z)=\frac{e^{Tz}(1-e^{Tz})}{4}.
\]

则 \(\phi_T(0)=0\)、\(|\phi_T'(0)|=T/4\)，而
\(1-16\phi_T=(2e^{Tz}-1)^2\)，所以所有 \(1/16\) 原像均具有偶重分歧，但导数没有统一上界。当 \(T>2\pi\) 时，原点在圆盘内具有多个原像。这个反例只针对几何条件的放宽；它不声称 \(S\circ\phi_T\) 真正全盘单值。是否能沿连接这些原像的实际路径返回全纯源分支，恰是需要另证的 holonomy 问题。

### 4.2 这个模板类不能支付原 raw Source 的坏素数费用

若用(6)清除固定坏素数的线性部分，缩放后的芽是 \(g(z)=S(C_mz)\)。原合法 \(\phi\) 对应 \(\widetilde\phi=\phi/C_m\)，而

\[
\log|\widetilde\phi'(0)|=\log|\phi'(0)|-\log C_m,
\qquad E(\widetilde\phi)=E(\phi)-\log C_m.
\tag{10}
\]

因此(9)给 \(|\widetilde\phi'(0)|\le4/C_m<1\)（\(m\ge3\)）。任意非负 \(\tau\) 都无法满足最初的正预算条件。这个排除对所有固定 \(d\ge2\)、所有既约 \(0<a<m\)、\(m\ge3\) 成立，且没有把其他素数费用设为负。

对实际秩为 \(r\) 的同坐标函数族，其 archimedean 净量在这个坐标缩放下精确增加 \((r-1)\log C_m\)。这解释了为何 \(C_m\) 虽只依赖固定导子，其 \(C_m^n\) 效应仍不能作为“固定费用”删除。

## 5. 本轮定理四：纯扩域不改变归一化预算

设所有实际 Taylor 系数原在 \(F\)，\(K/F\) 为有限扩张。以 \(\mathfrak D_{F,n}\) 表示一个给定系数前缀的完整分母理想。则

\[
\mathfrak D_{K,n}=\mathfrak D_{F,n}\mathcal O_K,
\qquad
\frac{\log N_{K/\mathbb Q}\mathfrak D_{K,n}}{[K:\mathbb Q]}
=\frac{\log N_{F/\mathbb Q}\mathfrak D_{F,n}}{[F:\mathbb Q]}.
\tag{11}
\]

**证明。** 对 \(\mathfrak P\mid\mathfrak p\)，每个系数的赋值乘 \(e(\mathfrak P/\mathfrak p)\)，取各系数负赋值的最大值与该乘法相容，故有理想延拓式。利用 \(\sum_{\mathfrak P\mid\mathfrak p}ef=[K:F]\)，得到范数式。

同一有限函数族的 \(F(x)\)-独立性在 \(K(x)\) 上保持。证明可将一个给定次数的多项式关系化为系数在 \(F\) 的线性方程，常数扩张不改变秩。若每个 \(K\) 嵌入使用其限制到 \(F\) 的同一 map，则每个 \(F\) 嵌入恰重复 \([K:F]\) 次，故 \(S_K=S_F\)、\(E_K=E_F\)。

因此，把几何定义域从 \(F\) 扩到 \(K\) 不会使实际好嵌入收益自动变大，也不额外平白损失一次域次数。若在 \(K\) 中另造新函数或新 maps，那是新的数学输入，不能援引“扩域本身”取得收益。

固定非零代数乘数同样只改变前缀费用的常数项，故不能消掉(5)。若用代数数 \(c\in K\) 缩放变量，要求 \(S(cz)\) 在 \(p\mid m\) 各处具有纯 LCM 型至少需要
\(v_{\mathfrak p}(c)\ge e_{\mathfrak p}A_{p,m}\)。所有这些有限处的归一化费用仍至少为 \(B_m\)。分歧允许更细的分数指数，不允许免除它们的乘积公式费用。

## 6. 同一函数包的无条件基线支配

这是一个便于使用的形式判据。假设某套 maps 对一个无条件存在的独立 \(r\) 函数族合法，分母费用为 \(\tau_0\)。若某个关系条件下拟使用的另一套函数也只有秩 \(r\)，用相同 maps，且所需费用 \(\tau\ge\tau_0\)，则不存在 CDT 负预算。

证明：若 \(S\le\tau\)，入口已经失败。否则 \(S>\tau_0\)，无条件族给 \(E\ge r(S-\tau_0)\)，从而 \(E-r(S-\tau)\ge r(\tau-\tau_0)\ge0\)。

raw Source、其规范参数导数及所有固定代数微分组合均无条件存在。若最终函数包及其 maps 的合法性只使用这些源输入，不使用原周期关系所带来的新分支消去，那么该函数包本身就是无条件基线，CDT 定理禁止其产生负预算。要逃离这个判据，需要证明关系改变了实际可用 maps、独立秩或真实算术类型中的至少一项。

还可定量表述单嵌入收益：若同秩基线费用为 \(\tau_0\)，只有嵌入集合 \(T\) 的 maps 改变，令 \(\delta S_\sigma\)、\(\delta E_\sigma\) 为其未经平均的变化，则获胜必要条件为

\[
\sum_{\sigma\in T}\bigl(r\delta S_\sigma-\delta E_\sigma\bigr)
>[K:\mathbb Q]\,r(\tau-\tau_0).
\tag{12}
\]

这只是一条必要条件；基线本身可能没有达到它的 CDT 上界，实际要求会更强。

## 7. 本轮确定结论与尚未完成的工作

**本轮补充。** 原 raw Source 的逐阶坏素数赋值、前缀共同分母主率、非多项式单源的固定微分保持主率、指定二重反射模板的 \(|\phi'(0)|\le4\)、该模板支付 raw Source 后不能满足正预算，以及同对象纯扩域的预算不变性。显式坏素数整化 \(C_m\) 与此类费用本身在原 ray 稿中已经存在，本轮仅给单源直接证明并核清范围。

**条件性使用。** 若最终 Source 函数包确实保留某个非零 raw value 源，则本轮费用对该坐标存在；若某个 map 满足定理3的两个全局几何条件，则容量界适用。二者不能未经证明移植到已经消源的 \(Pa_q\) 或所有任意 stem 模板。

**仍未完成。** 原 \(a_q\) 的保周期消源算子及非零性；所有关系方向的实际配对；同一整数 continuation word；关系专属的新共同叶；最终使用函数的实际独立秩；全部 finite-place profile 和严格负预算。

本轮结果缩小了仍可推进的对象：可继续研究真正消除昂贵源通道且保留原周期的 \(Pa_q\)，或越过上述唯一原点/统一二重反射模型的新全局延拓。它没有把剩余接口宣布为已证。

## 8. 核验来源

raw Source 公式见仓库：

- `research/structural-period/source-retraction-20261004/PROOF_ZH.md` §1。
- `research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md`。
- `research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md` §§5–6。
- 已有完整尺度与费用：`research/structural-period/ray-sheet-research/ray-recovery/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH_RECONSTRUCTED.md` §§4、10。

本轮 web 来源引用标识（供主报告复核使用）：原始CDT PDF `turn3view1`；Theorem2.5.1 `turn6view0`；Proposition2.9.3与lambda极值 `turn8view0`；Theorem8.0.1 `turn11view0`；数域Remark8.2.42 `turn12view0`；作者220页稿 `turn13view0`；ICM2026出版元数据 `turn16view0`；ICM稿Theorem2.6 `turn17view1`。主代理引用前须自行打开对应URL或ref。

计算复核：对 \(m\in\{3,4,5,6,7,8,9,10,11,12,15,16,25\}\)、所有既约 \(0<a<m\)、\(d\in\{2,5,8\}\)、\(0\le k\le12\) 及 \(p\mid m\)，用 Python 标准库 `Fraction` 从(1)精确构造有理数，检查(2)和(7)，共3822项全部通过。这只复核有限阶公式实现，定理的全阶结论由上文证明给出。

---

# 第 34 篇：canonical 配对、cot 与周期的独立审查

独立原稿：route6-work/source-pairing-cross-audit.md。

# 成对 Source、cot 原语与整数周期的独立交叉审查

2026-10-18。审查对象固定为原仓库提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad` 及本轮独立研究稿。这里记录全阶恒等式的核证依据；完整区间运输的数值结论另见其原始 JSON 证据。

## 1. 成对半部的两项规范

原 $d=2$ source 的半整数解在 $t=1-16z=0$ 处取最高 jet 首系数为一的规范。记原 188 维坐标中的两个 derivative-only 首向量为 $e_{102},e_{143}$，分别属于参数 $1/3,2/3$。精确反射算子

\[
r(X)=\frac{(X+2/3)^6(X+1/6)}{32(X+1/3)^7}
\]

在无穷阶的极限为 $1/32$。清除分母后取唯一半整数提升，反射后的首向量因此为 $e_{143}/32$，成对向量是

\[
\eta=e_{102}+\frac1{32}e_{143}.
\]

此处不引入任意 inverse-Euler 齐次核。参数 jet 中原奇权 $+c,-c$ 经压缩原点 Jordan 的幂零部分后，两个 derivative-only 通道恰取同号；这个加号不能直接由原奇权猜测。

令 $S_\xi$ 为原值源。其半整数最高 jet 系数为

\[
\gamma_\xi=\frac{4\Gamma(33/2)}{\sqrt{2\pi}}
\left(\frac{\sin\pi\xi}{\pi\xi}\right)^5>0
\quad(0<\xi<1).
\]

由于 $\theta=-(1-t)\partial_t$，最高 jet 的首项不会多出任何 $16$ 的幂。原 universal 两位置权为 $+1/2,-1/2$，原 canonical $q_1,-q_1$ 的方向则多出 $2q_1$。记 $E=(I-T_{16})/2$、$\mu_\xi=6(1-\cos2\pi\xi)$、$P=EB_0E-9E$，则

\[
PEV_2^{1/3}=3\pi\sqrt3\,\gamma_{1/3}Y_\eta.
\]

另一项独立规范是 $R_M=M^4R_1$，其中 $R_1=-\theta^4U_2$。若 $\lambda_M(Y)$ 表示 $R_MY$ 在 B 处的 $t_B^2\log t_B$ 首系数，则

\[
\widehat\ell_{B,2}(Y)=-\frac{4\pi i}{M^4}\lambda_M(Y).
\]

因而实际运输测得的 $R_3(T_B-I)Y_\eta$ 若非零，直接说明对应 core 配对非零：它等于 $R_3\widehat h_B\cdot\widehat\ell_{B,2}(Y_\eta)$。不用再独立假设 image 因子不为零。

## 2. cot 原语的完整状态接口

对 `source-cot-primitive-and-cutoff.md` §§1–6 的独立复核通过。

系数原语中的

\[
\mathcal D_j(\xi)=\frac{\psi(j+\xi)+\psi(j+1-\xi)-\psi(j)-\psi(j+1)}2
\]

导数正是原 trigamma 差。Bernoulli 原语也逐项正确。两者在 $0,1$ 的值均为零，反射偶性成立；对移位式积分后，在 $\xi=0$ 固定的常数为零。因此 $J(0)=J(1)=0$，而 $J(\xi+1)-J(\xi)=\xi^5(S_\xi-1)$。原语的参数极点至多为单极点，每个整数处的 principal part 只涉及有限多个 $z$ 系数，故其 $E$ 像 entire。

实际 Pearson 源行有精确结构

\[
\sigma_\phi=((\xi\phi)',\xi\phi),\qquad \phi=O(\xi^4).
\]

右乘每个源更新 $\operatorname{Jet}(\tau)$ 保留 $(b',b)$ 形式，原 moment 矩阵和归一化因子都不依赖参数。故完整 circuit 的 $B=(b',b)$，并且 $b=O(\xi^5)$。完整递推的参数积分于是得到两个值源权 $+1/2,+1/2$，不存在未核的 moment 提升。

这里“值源”指积分后不再需要参数 jet 的独立源。在原两通道 jet 坐标中，这个 forcing 通过 $S=0,T=ES_\xi$ 的 **derivative-only 通道**嵌入；它不是原 $S\ne0,T=0$ 的通道。两个模型的 moment forcing 相同，普通核使半整数提升唯一。

固定 $z$ 路径继续与参数导数作为实际函数族操作交换。由此严格得到

\[
K_E=K_J',\qquad K_P=((\mu-9)K_J)',\qquad
K_J(1/3)=\frac{\gamma_{1/3}}2\widehat\ell_{B,2}(Y_\eta).
\]

所以成对运输的非零认证会证明旧实际 $K_E$ 非恒零。此结论没有声称 $K_E(1/3)\ne0$。也没有把参数原语的初值当作新的有理 CDT 输入。

## 3. 两探针的共同盲区

写 $x=\cos2\pi\xi$。若 $K_J\ne0$，它是偶周期有限 Fourier 多项式，且 $K_J=O(\xi^6)$，所以

\[
K_J=(1-x)^3Q(x),\qquad \deg Q=m-3,
\]

其中 $m$ 为其最高频率。在 $0<\xi<1/2$，$\mu'=12\pi\sin2\pi\xi\ne0$。因此

\[
K_E=K_P=0\iff K_J=K_J'=0\iff Q(x)=Q'(x)=0.
\]

对一个真正不可见的有理原方向，代数 Fourier 权的 Galois 协变性迫使每个活跃导子 $D$ 的全部 primitive 半角都满足上式。这只使用已知的代数 Fourier 权，不使用周期关系空间的 Galois 稳定性。其 $\varphi(D)/2$ 个不同 cosine 值必须都是 $Q$ 的双根，故

\[
\varphi(D)\le\deg Q=m-3.
\]

若 $m\le4$，无内部共同盲点。若 $m\le5$，一个盲方向至多支持单一 $D\in\{3,4,6\}$，此前的 Fourier 下降和严格正周期论证排除该方向的零周期关系。故严格参数型小于 $12\pi$ 足以检测每个可能的非零关系方向。这一节的代数推论本身不提供型上界；本轮随后完成的定量解析证明见第5节。当 $m=5$ 时仍不能把结论写成检测所有非零 $q$。

## 4. 齐次整数周期的全阶核证

以下独立审查 CDT 代理的原 homogeneous $\bar b=-\theta^4(V_B)_2$ 整性公式。对 $k+1\le j\le2k$，原 $e=2$ residue 为

\[
\beta_{k,2,j}=j^4
\frac{\prod_{r=1}^k(r^2-j^2)^5}
{\prod_{r=k+1,\,r\ne j}^{2k}(r^2-j^2)}.
\]

两个有限乘积分别等于

\[
(-1)^k\frac{(j+k)!}{j(j-k-1)!},\qquad
(-1)^{j-k-1}\frac{(j-k-1)!(2k-j)!(2k+j)!}{2j(k+j)!}.
\]

故

\[
\beta_{k,2,j}=2(-1)^{j+1}
\frac{(k+j)!^6}{(j-k-1)!^6(2k-j)!(2k+j)!}.
\]

乘 $\bar b_k=-C_{k,2}\sum_j\beta_{k,2,j}$，再令 $j=k+1+l$，得到全阶恒等式

\[
\bar b_k=2(-1)^{k+1}(k+1)^2(2k+1)^6\operatorname{Cat}_k^6
\sum_{l=0}^{k-1}(-1)^l(3k+2+l)
\binom{4k+1}{k-1-l}\binom{2k+l+1}{l}^{6}.
\]

用到的清整恒等式正是

\[
\frac{\binom{2k}{k}^6}{(k+1)^4}=(k+1)^2\operatorname{Cat}_k^6.
\]

全部系数因此为整数；不是有限阶数值观察。

对 $x,u_1,\ldots,u_6,y_1,\ldots,y_6$ 定义 CDT 代理的 $P,F,R,J_0,J_1$。独立逐因子展开给出

\[
\operatorname{CT}(PF^kR^l)
=\operatorname{Cat}_k^6
\binom{4k+1}{k-1-l}\binom{2k+l+1}{l}^6.
\]

其中 $J_1$ 的 $R^l$ 系数为 $(-1)^{l-1}l$，所以

\[
\bar b=-2(\theta+1)^2(2\theta+1)^6[(3\theta+2)J_0-J_1]
\]

的权和符号都与上式一致。取固定非零 $u,y$ 半径，再令 $x$ 半径足小使 $|R|<1$，最后令 $|z|$ 足小使 $|zF|<1$，两级几何级数一致收敛。这是固定 13 维 torus 的实际有理积分，带真正的整 Betti cycle。

该公式本身证明的是 homogeneous 输出的周期实现。本轮随后在 original-cauchy-relative-period.md 中另行构造了原 \(G_q\) 的共同代数覆盖、相对链和 ambient Betti 格；其 Beta、Cauchy、Mellin 规范、逐项绝对 Fubini 界及原 \(M\) 尺度也已独立核验。两个实际几何模型可以保留在有限直和中，但尚未完成到既有 38 / 56 维微分实现的 Betti 有理核识别与整格下降。

## 5. 实际返回支的 \(10\pi+\epsilon\) 型：独立全文审查

对 source-beta-type-cutoff.md §§1–8 的新增定量证明，已独立逐项核验。以下是决定其范围的检查。

**Gamma 表和分母移位。** 原系数的 \(p=2d+16\) 个 Gamma 分子、分母参数表与归一化 \(w=16z\) 一致；四倍角和两倍角因子恰好相消，\(h_\xi(0)=1\)。同号配对取 \(L=2\) 时，每个 \(\delta_j=b_j+L-a_j\) 在闭参数条带都有正的实部下界，而且 \(\Delta=\sum\delta_j=pL+\beta_0+1\) 不依赖参数。撤销全部 \(pL\) 个分母移位之后，常数正是

\[
C_\xi=\prod_j\frac{\Gamma(b_j)}
{\Gamma(a_j)\Gamma(\delta_j)}.
\]

不能在此之后再收一次移位 Gamma 费用。由于移位密度在 \(v=0\) 从 \(v^{pL+\beta_0}\) 起，分部积分需要的全部边界项都为零。最终密度从 \(v^{\beta_0}\) 起，且 \(\beta_0=2d-3/2>0\)。

**控制的确是 \(E\) 返回支。** Stieltjes 表示在 \(w>1\) 的上下跳跃为 \(2\pi i\rho(1/w)/w\)。因 \(\sin(\pi\beta_0)=1\)，把 \(\rho\) 在 \(r=1\) 下侧继续到 \(r>1\) 后，其半部首相位为 \(+i\)。于是 \(i\pi\rho^{\rm lower}(1/w)/w\) 的首系数是 \(-\pi\) 乘正侧密度首系数，与原 \(\Gamma(-\beta_0)\) 的反射规范完全吻合。因此密度式给的是已固定正 \(t_{16}\) Frobenius 支的 \(ES\)，而非原 Taylor 支的上界。

令 \(v=-\log r\)。所有卷积变量同时写成 \(v_j=vt_j\)，从小正 \(v\) 绕上侧至负 \(v\)，再沿负实轴延伸。唯一共同幂 \(v^{\Delta-1}\) 的指数不依赖参数；\(q(vt_j)=(1-e^{-vt_j})/(vt_j)\) 在该负实区间处处为正，并从局部零点可去分支连续得到真实对数。不会产生遗漏的 \(2\pi\operatorname{Im}\xi\) 相位。固定负实紧区间内的 simplex 积分及任意固定有限阶 \(v\) 导数仅有参数多项式费用。

**型预算。** Gamma 参数的斜率绝对值和分别为

\[
\sum |a_j'|=12,\qquad
\sum |b_j'|=2,\qquad
\sum |\delta_j'|=10.
\]

故固定竖直条带 Stirling 给出 \((\pi/2)(12+10-2)=10\pi\)。负 \(v\) 的充分薄复邻域只额外付任意预定的 \(\epsilon|\operatorname{Im}\xi|\)。参数共振在 \(|\operatorname{Im}\xi|\ge1\) 不出现；其余紧集由已经证明的实际半部 entire 性填补，不能在某个退化参数点直接使用一个未约消的 Gamma 单项。

**完整提升。** 先让 inverse-Euler 因子直接作用于从正次半整数起的 \(ES\)，再施加分子中的固定 \(\theta\) 多项式。这避免把不可积的高阶导数误放进普通积分。沿正实路径，其核 \((z/t)^{a+b\xi}\) 无参数指数费用；零绕原点的薄复路径只付任意小的额外型。选择唯一半整数解排除了任意 \(z^{a+b\xi}\) 齐次常数。

moment 块的齐次系统完全不依赖参数。对可能不可积的半整数 forcing，有限部明确减去有限多个半整数项、逐项加回其唯一原语；分母是与参数无关的非零半整数。Cauchy 提取这些有限系数和积分余项均保持同一个型。这没有以错误的“零初值普通积分”跳过高阶源奇性。

**同一个实际 B 行。** 冻结运输的 stem 在右半平面上侧绕过从 \(1/16\) 到 B 之间的两个正 saddle。它与沿正实区间作同侧任意薄绕行的路径同伦。B 回路可压成保留实提取点 \(5z_B/4\) 的薄矩形；不必改变基点，更不需要绕原点或 \(1/16\)。全部源和 Euler 核的额外参数相位随其厚度趋零。moment 传播常数虽可随厚度变大，但它们不依赖参数。

于是每个 \(\epsilon>0\) 对同一个固定探针都得到

\[
|K_J(\xi)|\le C_\epsilon(1+|\operatorname{Im}\xi|)^{A_\epsilon}
e^{(10\pi+\epsilon)|\operatorname{Im}\xi|}.
\]

除去 B image 值时所用的因子是参数无关的同一个实际 homogeneous 输出；成对证书已证明该因子在提取点非零。这里没有把原支的 \(5\pi\) 型转移给返回支，也没有为任意额外原点绕行的 raw 支声称相同界。

**截止和全部可能关系。** 取 \(\epsilon<2\pi\)，有限 Fourier 的竖直移线排除第六频率及以上，所以 \(3\le m\le5\)。第3节的双根导子论证遂不再需要未知的型前提。单导子下降作用于原始未归一化 \(\mathcal V_M\)，其因子为 \(D/M\)；不存在丢掉共同 sine 归一化的问题。

**短整数支持词。** Hermite 多项式 \(J_r\) 的次数至多 \(2s-1\)，其中 \(s=\lfloor(M-1)/2\rfloor\)。第二探针的多项式 \((X-9)J_r\) 次数至多 \(2s\)。精确等式

\[
(EB_0E)^kE=E(B_0E)^k
\]

只含 \(k+1\) 个 \(E\)，所以乘 \(2^{2s+1}\) 足以清除其所有二分母，支持词长至多 \(4s+1\le2M-1\)。整代数系数不妨碍“非零有限线性组合必有非零支持项”的论证；它没有把线性组合当作一个词，也没有证明被提取词保持原点 Taylor 叶。

因此本轮确已完成所有可能原零关系方向的实际源检测及一个短整数非零测量词的存在性。该测量通常重新产生 B 分支；它与原零周期假设相容，仍不构成猜想的反证或 CDT 负预算。

---

# 第 35 篇：复现完整证书

独立原稿：route6-work/REPRODUCE.md。

# 线路⑥：完整区间证书的复核与重放

本包保存的是原 canonical 成对 Source 的一次已完成认证。两个独立运输均已结束：原 \(e_{102}\) 支为 92 维、2111.03 秒；反射 \(e_{143}\) 支为 93 维、2184.28 秒。每支都是完整 299 段固定路径，最终 phase 为 9。

最快复核只需读取已保存的精确 dyadic checkpoint，重建两个输出球，再按 \(1/32\) 作 Minkowski 相加；在本次环境中约一秒。重新计算两个完整运输，在相近机器上顺序运行约 \(2\times35\) 分钟，具体时间由硬件和数学库决定。

该数值结果证明实际成对 B 配对非零。结合同包中的精确反射、原语与参数型证明，它支持全部可能原关系方向的源检测。它不单独证明共同好叶、原点合法的消去词、CDT 负预算或 Milnor 猜想。

## 1. 必须保持的目录关系

在一个解压后的包根目录运行以下命令。该目录中必须同时有 **route6-work/** 和 **Lobachevsky/**。脚本只依赖它们的相对位置，不要求原机器的绝对路径。

原仓库输入固定于提交：

~~~text
c1415b65b05e3f5e670587fd0ad5226419b377ad
~~~

至少应包含两个原始输入：

- Lobachevsky/research/routes/source-origin-repair-20261013/certify_uniform_source_orbit.py
- Lobachevsky/research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json

必须保留以下冻结计算文件：

- transport_componentwise.py、transport_mirror.py、combine_source_pair.py。
- transport-majorants-256.npz、transport-componentwise-complete-budget.json。
- transport-mirror-majorants-256.npz、transport-mirror-provenance.json、transport-mirror-complete-budget.json。
- transport-complete-4096.checkpoint.json、transport-mirror-complete.checkpoint.json。
- transport-complete-4096.json、transport-mirror-complete.json、transport-canonical-paired-complete.json。

以上未写目录前缀的文件都在 route6-work/。重放时不编辑冻结脚本来绕过身份检查，也不覆盖包中原来的证据。下文使用新输出目录或仅复制计算输入的临时目录。

## 2. 依赖

本次环境为 Python 3.12.14，使用以下版本：

| Python 包 | 版本 |
|---|---:|
| python-flint | 0.8.0 |
| sympy | 1.14.0 |
| numpy | 2.3.5 |
| scipy | 1.17.0 |
| mpmath | 1.3.0 |

python-flint 提供 Arb、Acb 和精确有理算术；浮点线性代数只用于选择固定平衡基，最终缓存逐项对 Arb 上端点作向上核验。重建已完成 checkpoint 不重新选择基。

例如可建立单独环境：

~~~bash
python3.12 -m venv route6-venv
. route6-venv/bin/activate
python -m pip install python-flint==0.8.0 sympy==1.14.0 numpy==2.3.5 scipy==1.17.0 mpmath==1.3.0
~~~

研究时使用的 route6-work/python-deps/ 可不随包提供；该目录不存在时，脚本从正常 Python 环境导入这些依赖。不需要安装 Sage。

## 3. 先核文件身份

关键 SHA-256：

| 文件 | SHA-256 |
|---|---|
| 原 full-companion-M3-d2.json | cd25983f94fabd04d1eaba26cc28c52917c95ef4be24a8b67cef0ab319e7ab0f |
| 原 certify_uniform_source_orbit.py | 96514dd9f67b90b9d9c5a5976f22c0855fe63550df2ecbb751db5d8e788c86f0 |
| transport_componentwise.py | 5e07c6153360829529572c735d5dd7fa77131e5e458b1a1d62b3a4f0fb3415c2 |
| transport_mirror.py | 93ac27a647754863c451fa95b8cf4bb9f2ac0f47b3a749a5ddd4aec8f9e07cd5 |
| transport-majorants-256.npz | d988dcd5fb20ec97b433a5a773a2bdee0836b6bf913423628df59919b7f24de0 |
| transport-mirror-majorants-256.npz | 13c5a0e624d0b3228ca1154bd9e2cac1de47b65388211bda5afd9054d9fda732 |
| transport-canonical-paired-complete.json | a9a9e45cf9323ec01888c5e350f3fad653eb1f221f92a69cb8433f0c022598f4 |

更完整的当前文件清单在 transport-canonical-paired-rational-enclosure.json 的 evidence_files 中。可直接检查：

~~~bash
python - <<'PY'
from pathlib import Path
import hashlib, json
work = Path("route6-work")
data = json.loads((work / "transport-canonical-paired-rational-enclosure.json").read_text())
for name, entry in data["evidence_files"].items():
    path = work / name
    assert path.stat().st_size == entry["bytes"], name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], name
print("All listed file identities match.")
PY
~~~

SHA 检查证明所读的是声明的输入与证据；它本身不替代误差证明。误差证明在 transport-independent-audit.md，规范配对证明在 canonical-paired-source-reduction.md 和 source-pairing-cross-audit.md。

## 4. 最快的独立 dyadic 复核

从包根目录运行：

~~~bash
route6_check_dir="$(mktemp -d)"
python route6-work/combine_source_pair.py --output "$route6_check_dir/paired-recheck.json"
~~~

程序读取两份原 checkpoint 中的整数尾数与二进制指数，使用 8192 位 Arb，独立从 Newton 基变换重建原输出行 \(-81\theta^4U_2\)，核对两支相同的 phase/rate 序列与全部输入身份，然后计算

\[
\mathcal F_{\rm pair}=\mathcal F_{102}+\frac1{32}\mathcal F_{143}.
\]

两个独立误差矩形按 Minkowski 相加。程序没有假定误差互相关，也没有用打印的小数相减。

预期状态为 **CERTIFIED_CANONICAL_PAIRED_SEED_NONZERO**、contains_zero 为 false。原冻结证书给出的严格有理包围是

\[
1.2306133058143733607669374818341247\times10^{-11}
<
\Re\mathcal F_{\rm pair}
<
1.2306133058143733607669374818341248\times10^{-11},
\]

\[
|\Im\mathcal F_{\rm pair}|<1.78\times10^{-238}.
\]

真实保存的两个分量半径均小于 \(1.78\times10^{-238}\)。有限位十进制显示可能给更宽的显示截断半径；这不改变精确 dyadic 证据。虚部与零相容不构成虚部恰为零的证明。

默认输出文件名已经在包中存在，组合程序会拒绝覆盖它；因此上述命令必须指定一个新的输出文件。

## 5. 在新目录重算两支完整运输

先保持第2节建立的 Python 环境已激活，并从原包根目录只复制输入。以下命令创建新目录，不复制旧 transport 的输出或 checkpoint：

~~~bash
route6_replay_root="$(python - <<'PY'
from pathlib import Path
import shutil, tempfile
source = Path.cwd()
target = Path(tempfile.mkdtemp(prefix="route6-full-replay-"))
paths = [
    "route6-work/transport_componentwise.py",
    "route6-work/transport_mirror.py",
    "route6-work/combine_source_pair.py",
    "route6-work/transport_budget.py",
    "route6-work/transport-majorants-256.npz",
    "route6-work/transport-componentwise-complete-budget.json",
    "route6-work/transport-mirror-majorants-256.npz",
    "route6-work/transport-mirror-provenance.json",
    "route6-work/transport-mirror-complete-budget.json",
    "Lobachevsky/research/routes/source-origin-repair-20261013/certify_uniform_source_orbit.py",
    "Lobachevsky/research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json",
]
for relative in paths:
    destination = target / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source / relative, destination)
print(target)
PY
)"
cd "$route6_replay_root"
~~~

重算第一支：

~~~bash
python route6-work/transport_componentwise.py \
  --bits 4096 \
  --order 3072 \
  --relative-tail-bits 3000 \
  --majorant-cache route6-work/transport-majorants-256.npz \
  --checkpoint route6-work/transport-complete-4096.checkpoint.json \
  --output route6-work/transport-complete-4096.json
~~~

重算镜像支。冻结 budget/provenance 自动给出 4096 位、3072 阶 Frobenius 和 3072 位相对 Taylor 截断：

~~~bash
python route6-work/transport_mirror.py transport
~~~

两支都应完成 299 段、phase 9。最后组合新算出的 checkpoint：

~~~bash
python route6-work/combine_source_pair.py
~~~

这一新目录原先没有组合输出，因此此处可用默认文件名。日志时间、运行环境及由此产生的结果文件哈希可以不同；需要核验的是原输入身份、每项区间证明条件和最后球不含零。所有新结果都保留在刚创建的目录，原包中的冻结证据没有写入。

### 中断恢复

每五步会保存精确 dyadic checkpoint。若第一支在完成前中断，在其原重放目录使用与上面相同的参数，并增加：

~~~text
--resume-checkpoint route6-work/transport-complete-4096.checkpoint.json
~~~

镜像支在完成前中断时使用：

~~~bash
python route6-work/transport_mirror.py transport --resume
~~~

恢复要求相同位数、截断参数、脚本和 majorant 缓存身份；不能把改变这些条件后的运行当作原 checkpoint 的恢复。已完成的输出不需要恢复；再次全算应创建另一个新的输入目录。

## 6. 缓存和误差证书承担什么

两个 majorant 缓存分别在 256 位 Arb 中计算，逐元素选取经 Arb 比较证明不小于其上端点的有限 binary64 值。它们记录固定 dyadic 平衡幂、固定 phase/rate 路径。第一支包含 2,530,736 次逐元素比较，镜像支包含 2,586,051 次；binary64 在此被当作精确 dyadic 上界使用。

完整高精度运输仍重新核验原精确系统和非零极点的 rank-one 恒等式，独立构造 Frobenius 起始误差，逐段计算 Taylor 截断与舍入误差，再由缓存 majorant 传播此前误差。相对截断位数的选择不是仅凭预估：每个实际 Taylor 尾界仍经过 Arb 不等式核验。

缓存构造程序为 transport_budget.py 和 transport_mirror.py 的 budget 模式。它们会拒绝覆盖已有缓存/证据；重新构造缓存应在另一个仅有相应代码和原始输入的新目录进行，并重新核验生成的全部 provenance。不得把新缓存与旧 checkpoint 混用，也不得编辑冻结 wrapper 的预期哈希以假装两次输入相同。重放第5节的完整数值运输不需要重新计算这些已经冻结的缓存。

镜像 provenance 额外绑定 wrapper、构造配置、\(\xi=2/3\)、精确 ACTIVE 原坐标清单、原 JSON、共享 helper、继承脚本、母路径缓存以及自己的 majorant 缓存。仅核对共享 helper 自报的 script hash 不足以认证镜像系统身份。

## 7. 建议的阅读次序

先读 transport-canonical-paired-result.md 了解实际非零结论及规范；再读 transport-independent-audit.md 了解所有误差与 provenance 条件。canonical-paired-source-reduction.md 给出反射兼容的 \(1/32\)、半部系数及降维依据；source-pairing-cross-audit.md 记录原语、\(10\pi\) 型及短词的独立审查。

source-beta-type-cutoff.md 的解析证明、source-cot-primitive-and-cutoff.md 的原语恒等式和 source-short-isolation.md 的实际谱投影共同把数值证书接入一般原方向。原点共同好叶及算术 holonomy 的完整负预算仍是独立问题。

---

# 末卷：已经证明的命题与仍不能使用的蕴含

## 1. 数值证书的终止状态

两路 299 段运输均已完整结束，不存在需要继续等待的旧 transport 进程。最终 canonical 实部的有理区间严格不含零；独立重建和 15 项冻结依赖身份复核均已通过。

原点 Jordan、周期代数模型、临界方程和有限处费用中的全阶结论，由各篇正文的恒等式与精确线性代数证明。有限项符号核对只复核显示恒等式；未把有限采样当成全阶定理。

## 2. 不能跨过的三个区别

第一，原点 \(a_q\) 的 B 行为零，与继续后的某个源方向 B 行非零可以同时成立。新的双探针定理证明这种可检测性，没有证明 B 行沿所用继续词保持不变。把这两句直接拼成矛盾，会把关键的全局桥梁当成已经存在。

第二，实际整数相对 cycle 操作、一个 \(\mathbb C\)-线性 period 向量以及原数域中的 Taylor 系数不是同一个对象。本文已构造真实周期几何，并且在完整共同 G 向量上排除了绝大多数 deck 等同于 base word 的可能性。若某个返回叶只用来证明原算术芽的共同映射合法，它只承担所需的解析条件；只有把这个新叶另作算术初始函数时，才须另核其 Taylor 系数域及分母。这两个用法没有混同。

第三，原 source-free scalar 在原点和全部三个鞍点都正则，是比只在 B 正则更强的条件。B 行的反对称消去不能自动填补另两个鞍点。本轮已经另行证明 \(h_B\) 的实际 23 维循环性、20 维商以及整数余子式可达性；它们给出的是三坐标平移。另两个初始坏行能否被整数平移消去，仍是 \(-\alpha_i/\delta_i\in\mathbb Z\) 的准确条件，不能从这些维数结论中省略。

## 3. 同一对象的 CDT 责任

本轮最终固定了以下同一套算术数据：

\[
\widehat D=(\theta+1)^4(4\theta+3),\quad
Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil},\quad
F_q(x)=A_M(\widehat D a_q)(Q_Mx).
\]

\(A_M=C_M L_{\max(10M,65)}^2\) 是已完全给出的固定整数。关系假设下，前 21 个 Euler 导数在 \(K(x)\) 上独立；各行全部有限处由 \(L_{B_Mn}^2\) 清除，其中 \(B_M=\max(2M,13)\)。若要套用原数域定理印刷的全纯假设，则 21 行同时乘一个已按有限局部指数构造的整数多项式，清掉注册点上的所有可能极点，独立性及两列费用不变。

因此严格终点已成为

\[
\boxed{S_K>2B_M,\qquad
21(S_K-2B_M)>E_K.}
\]

仍遗漏有限登记点的映射不满足这个终点。更准确地，只要每个嵌入的映射各自至少整体遗漏一个登记点，就有

\[
\boxed{E_K-21S_K
\ge20\log(16Q_M)-21H_{20}+10>0.}
\]

这已经是一个完整的同对象排除定理，而不是因为缺少分母估计暂时无法决定。它没有排除所有可能映射：当另外的整数好纤维条件成立时，正文确实构造了可命中全部有限登记点的实际映射，但没有获得使上面严格终点成立的导数和能量界。

本卷没有给出满足两个严格不等式的一般实际对象，也没有在原关系成立的指定实嵌入之外，假定其他共轭周期同时为零。单嵌入的关系不能免费变成全嵌入的解析收益。

## 4. 本轮完成状态

| 责任 | 最终状态 |
|---|---|
| 92／93 维原运输与 canonical 非零区间 | 两路各 299 段全部完成，独立严格有理重建通过 |
| 任意原零关系方向的实际 Source 检测 | 实际 \(10\pi+\epsilon\) 型与双探针证明完成 |
| 单鞍点实际循环性及配对根基 | 23 维循环、3 维初等核、20 维不可约商已证明 |
| 整数原点／B 好返回 | 真实有限词存在性、选择规范、明确长度界已证明 |
| 三鞍点坐标平移 | 三个交换整数平移已构造；好纤维的整数条件已写出 |
| 原算术函数的独立性 | 21 个实际 Euler 导数独立，按需共同多项式清极点 |
| 同一函数包的全部有限处 | 完整两列 LCM 上界已证明，保留变量缩放成本 |
| 共同映射 | 受限多叶族无条件构造；命中全部奇点的族仍有实际整数条件 |
| 严格 CDT 矛盾 | 未完成；每个嵌入至少漏一点的整个映射类已被严格排除 |
| 一般 Milnor 猜想 B | 未证明 |

## 5. 复核的责任分配

复现完整数值运输的输入、版本、精度、缓存身份、截断证明和命令见前卷 REPRODUCE。数学正文中使用的外部原始定理均在相应分篇给出来源；本轮新推导不以外部文献为已经发表的背书。

主要一手资料：

- [Lobachevsky 固定提交的证明地图](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/ACTIVE_PROOF_MAP_ZH.md)。
- [原数学推进接口](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/research-main-direction-action.md)。
- [原 universal Cauchy 核与 saddle 配对规范](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md)。
- [Calegari–Dimitrov–Tang，The linear independence of 1, ζ(2), and L(2,χ₋₃)，作者稿](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf)。
- [Calegari–Dimitrov–Tang，Arithmetic Holonomy Bounds and Effective Diophantine Approximation](https://arxiv.org/abs/2510.04156)。
- [NIST DLMF，Gamma 函数竖直渐近](https://dlmf.nist.gov/5.11) 与 [Beta 积分](https://dlmf.nist.gov/5.12)。
- [Kontsevich–Zagier，Periods](https://www.ihes.fr/~maxim/TEXTS/Periods.pdf)，关于代数相对周期与 Tate 归一化的背景。

**最后状态。** 本轮的旧运输和列出的精确审计均已完成，没有留下等待中的旧数值结果。一般 Milnor 猜想 B 的无条件结论尚未证明。当前尚缺的内容是原关系如何保证必要的全局好纤维，以及同一实际映射如何取得严格的全嵌入 CDT 收益；增加已被排除的同类叶数不能替代这两个证明。
