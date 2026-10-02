# 固定有理方向的单位各向异性投影

2026-10-01。旧路线重试续稿。本文针对原题的一个指定有理方向，不采用 Hermite 新族。数学推导与精确实现已完成，尚待独立审读。Milnor 猜想仍未证明。

## 0. 新结果与准确停点

旧整基联合投影同时逼近全部方向、全部嵌入，舍入误差为 $O(D^{-1})$；与 $D^r$ 分母证书合并后有 $O(D^{r-1})$ 成本。原题只要求处理固定 $q$ 的一个指定实关系。放弃共同服务全部 $q$ 的舍入，并允许其他嵌入只有足够小的固定误差，可具体构造新投影：

\[
|\widetilde b_m(q)-b_m(q)|=O_{M,q}(D_m^{-r}),\qquad
|\sigma\widetilde b_m(q)-\sigma b_m(q)|=O_{M,q}(1)\quad(\sigma\ne\mathrm{id}).
\]

新分子仍在原整环内，单位没有新增有限处分母。旧群谱下界保证最终非零；无需使其他嵌入误差趋零。由此确实把原来的增长成本降到临界有界成本。

同时给出两个精确边界：强制理想整除的全输入舍入成本至少按理想范数同比增长；一个完全显式 Pell 反模型在任意小的其他嵌入误差下，投影后的完整整数范数永远等于 $1$。因此临界估计不能自动给出严格正余量。需要原 Lobachevsky 输入独有的实际舍入/内容收益。

## 1. 旧来源中的实际加强要求

读取并冻结了已发布提交 `8469816069bf2cf7794b36ee0f095968a2b8a050` 的

[《一般分母的群谱非零性与整基联合投影》](https://github.com/proffitteoy/Lobachevsky/blob/8469816069bf2cf7794b36ee0f095968a2b8a050/history/submissions/2026-09-28/LOBACHEVSKY_JOINT_PROJECTION_READABLE.md)。Git blob 为 `e262e993d856d066b75b4e6779c449c38e2b9762`，本地只读来源为 `sources/JOINT_PROJECTION_8469816_ZH.md`。

其 §3.2 从同一个 $D b_m^{\rm old}(e_1)$ 舍入成 $\alpha_m$，再用 $u_a\sigma_a(\alpha_m)$ 生成全部方向；§3.3–4 用同一个全嵌入二次距离 $\rho_m$ 证明所有方向的误差趋零和最终非零；§6 留下 $D_m^{r-1}\rho_m/g_m(q)\to0$ 的充分目标。

原文明确称它为“充分收尾目标”，没有写成原猜想的必要条件。本稿不把这个已纠正版本误报为字面逻辑错误。这里重试的是其辅助设计中过强的两个要求：同一个投影同时服务全部 $q$，以及所有嵌入必须有趋零的舍入误差。原题允许针对固定 $q$ 选择辅助族；范数反证在其余嵌入只需有界，非零性只需足够小的固定误差。

还须区分：若一个关系条件化的判据已知会导出矛盾，则“所有 $q$ 的零关系都推出该判据”可以因空真而与原题经典等价。本稿不把这种条件命题本身称为非法加强，也不声称新、旧两个不同辅助族的实际 gcd 可以直接比较。

## 2. 全实单位平衡与明确舍入

设 $K$ 全实，$[K:\mathbb Q]=r\ge2$，嵌入为 $\sigma_0=\mathrm{id},\sigma_1,\ldots,\sigma_{r-1}$。固定整基 $\omega_1,\ldots,\omega_r$。对 $x=\sum x_j\omega_j\in K$ 定义

\[
\operatorname{rnd}(x)=\sum_j\lfloor x_j+1/2\rfloor\omega_j\in\mathcal O_K.
\]

记 $H_\sigma=\tfrac12\sum_j|\sigma\omega_j|$，则

\[
|\sigma(\operatorname{rnd}(x)-x)|\le H_\sigma. \tag{2.1}
\]

单位的对数像是 $\sum x_\sigma=0$ 超平面中的满格。这是 Dirichlet 单位定理；使用的公开一手讲义为 A. Sutherland 的 [MIT 18.785，Lecture 15，Proposition 15.11](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_full_lec.pdf#page=145)。下面的定向舍入是对该标准事实的项目内应用，不主张单位定理或一般格原理的新颖性。

固定单位对数格的一个有界基本平行多面体，取其 $\ell^\infty$ 半径上界 $R_K$。任给 $D\in\mathbb Z_{>0}$、$\eta>0$，令

\[
w_0=-(r-1)\log(D\eta),\qquad w_\sigma=\log(D\eta)\quad(\sigma\ne0).
\]

存在单位 $u_D\in\mathcal O_K^\times$ 使

\[
|\log|\sigma u_D|-w_\sigma|\le R_K. \tag{2.2}
\]

若给定一组满秩单位，先在其对数基中求 $w$ 的坐标，再舍入指数即可取到某个明确的 $R_K$；不需要每个 $D$ 求最优单位。符号无关，亦可始终使用平方单位的有限指数子格。

对任意有限可算 $b\in K$，定义

\[
z_D=\operatorname{rnd}(D u_D^{-1}b),\quad
\beta_D=u_Dz_D\in\mathcal O_K,\quad
\widetilde b_D=\beta_D/D. \tag{2.3}
\]

置 $C_K=e^{R_K}\max_\sigma H_\sigma$。由 (2.1)–(2.2) 立即得

\[
\boxed{|\sigma_0(\widetilde b_D-b)|\le C_K\eta^{-(r-1)}D^{-r},}
\tag{2.4}
\]
\[
\boxed{|\sigma(\widetilde b_D-b)|\le C_K\eta\quad(\sigma\ne0).}
\tag{2.5}
\]

(2.4) 中的 $\eta^{-(r-1)}$ 必须支付。把其他误差再缩小并不免费改进指定嵌入常数。单位对数满足和为零，正是这个交换的来源。

算法只使用原域代数数及其整基有理坐标。对固定 $M$，单位选择可预先固定；舍入不使用任何未知 period 的数值，更不把实数零关系施加给其共轭。

## 3. 接入实际 Rodrigues 输入及非零性

固定偶数 $M$，$h=M/2$、$r=\varphi(M)/2\ge2$、原 $0\ne q\in\mathbb Z^{I_M}$，$Q=\|q\|_1$。使用原完整有限和 $b_m(q)$ 和已审有理证书 $\Delta_{M,m}$，即

\[
|\sigma b_m(q)-\Xi_\sigma(q)|\le Q\Delta_{M,m},\qquad
\Delta_{M,m}=O_M(m^{-s}\log m\,4096^{-m}). \tag{3.1}
\]

这里 $\Xi_\sigma(q)$ 是对应权重的实际实周期；没有假设它们是指定周期的数域共轭数值。只有有限代数 $b_m(q)$ 被施加 $\sigma$。

直接对这个完整 $b_m(q)$ 使用 (2.3)，得到新 $\widetilde b_m(q)$。没有先舍入 $e_1$ 再对每个方向套 Galois；新舍入可随固定 $q$ 改变，亦不要求关于 $q$ 线性。

取任意 $D_m\to\infty$ 使 $D_m^r\Delta_{M,m}\to0$，例如

\[
D_m=2^{\max(1,\lfloor6m/r\rfloor)}. \tag{3.2}
\]

**非零性引理。** 固定足够小的 $\eta$ 后，$\beta_m(q)\ne0$ 对所有充分大 $m$ 成立，无需其他嵌入误差趋零。

证明。旧报告 §2 的实际周期矩阵 $H=(F(ab))$ 满足

\[
\sigma_{\min}(H)\ge\pi^2/(30M).
\]

因为 $\Xi_{\sigma_b}(q)=(Hq)_b/\sin(2\pi b/M)$，所有正弦绝对值不超过 $1$，故

\[
\max_\sigma|\Xi_\sigma(q)|\ge\frac{\pi^2\|q\|_2}{30M\sqrt r}
\ge\frac{\pi^2 Q}{30Mr}>B_q:=\frac{3Q}{10Mr}. \tag{3.3}
\]

选 $C_K\eta<B_q/4$。对大 $m$，$Q\Delta_{M,m}<B_q/4$，(2.4) 亦小于 $B_q/4$，所以每个嵌入上的新误差小于 $B_q/2$。至少一个实际周期绝对值大于 $B_q$，故 $\widetilde b_m$ 不可能为零。证毕。

(3.3) 只使用全周期向量非零来证明有限代数辅助数非零，不推出第一行的有理单射。若假设 $\Xi_0(q)=0$，达到 (3.3) 下界的嵌入必然是其他嵌入，但仍未把它们置零。

## 4. 全部有限处与新的临界目标

记

\[
g_m=N(D_m\mathcal O_K+\beta_m\mathcal O_K).
\]

则对同一个新辅助数精确有

\[
N\mathfrak d(\widetilde b_m)=D_m^r/g_m,\qquad
D_m\mathcal O_K+\beta_m\mathcal O_K=D_m\mathcal O_K+z_m\mathcal O_K.
\tag{4.1}
\]

第二式因 $u_m$ 为单位成立。因此单位不添加任何有限处成本，也不凭空制造内容。$D_m$ 若是 $2$ 的幂，实际分母仍只在 $2$ 上方。全部分歧分支由理想范数或完整乘法矩阵的 Smith 公式计入。

令 $B=MQ/2$，可由旧全嵌入周期上界使用。只在指定关系 $\Xi_0(q)=0$ 下，非零整数范数给

\[
1\le\frac{D_m^r}{g_m}|N\widetilde b_m|
\le\frac{D_m^rQ\Delta_{M,m}+C_K\eta^{-(r-1)}}{g_m}
(B+Q\Delta_{M,m}+C_K\eta)^{r-1}. \tag{4.2}
\]

右侧为 $O_{M,q,\eta}(1/g_m)$。这是从旧一致舍入的 $O(D_m^{r-1})$ 到临界 $O(1)$ 的真正全阶改进，其他嵌入和全部有限处都已支付。

特别，若能针对这个新族独立证明 $g_m\to\infty$ 沿无限子列，就会完成该固定方向的反证。也可以直接证明使用实际指定舍入误差、实际其他嵌入上界的 (4.2) 右端小于 $1$；不必坚持某个预选 $g_m$ 增长率。本文尚未证明其中任何一个一般 $q$ 命题。

这只是新族的一个充分接口。不能把旧族的实测 $g_m$、共同投影 $\rho_m$ 或旧分子约消原封不动搬入，也不能说“原关系成立必能选择一个成功的单位舍入”。

## 5. 原关系下的有限舍入状态

(4.2) 的临界性还可以直接从变换前的舍入输入读出。

设仅 $\Xi_0(q)=0$。由 (2.2)、(3.1)，

\[
|\sigma_0(D_m u_m^{-1}b_m)|
\le e^{R_K}\eta^{r-1}D_m^rQ\Delta_{M,m}\longrightarrow0,
\tag{5.1}
\]

而对其他嵌入

\[
|\sigma(D_m u_m^{-1}b_m)|
\le e^{R_K}\eta^{-1}(|\Xi_\sigma(q)|+Q\Delta_{M,m})=O_{M,q,\eta}(1).
\tag{5.2}
\]

嵌入矩阵可逆，故整基坐标有界；逐坐标舍入后的 $z_m$ 属于一个固定有限集合。由 §3 最终非零，这个集合可删去零。于是

\[
g_m\mid |Nz_m|,\qquad \sup_m g_m<\infty \tag{5.3}
\]

在这个反证假设下成立。

这不是对实际非零周期方向给出的无条件 $g_m$ 上界，更不证明猜想。它精确揭示剩余任务的性质：若要借 $g_m$ 无界收尾，必须利用实际 Lobachevsky 输入证明它不可能落在上述有限状态；一般舍入、单位平衡或固定精度局部形式本身并不给出这种排除。

## 6. 为什么预置整除不能免费支付临界成本

设 $D\mathcal O_K\subset I\subset\mathcal O_K$，强制投影分子落在整理想 $I$。假设一种舍入对每个 Minkowski 空间输入都能保证归一化坐标误差不超过 $e_\sigma$。那么边长 $2De_\sigma$ 的矩形与格 $\sigma(I)$ 的平移必须覆盖整个空间。

对一个格基本域积分覆盖重数，矩形体积至少是格余体积：

\[
2^rD^r\prod_\sigma e_\sigma\ge\sqrt{|\operatorname{disc}K|}\,NI.
\tag{6.1}
\]

因此用强制整除带来的 $NI$ 节省做统一预算时，仍有

\[
\frac{D^r}{NI}\prod_\sigma e_\sigma
\ge\frac{\sqrt{|\operatorname{disc}K|}}{2^r}>0. \tag{6.2}
\]

这个几何下界只针对“所有输入的矩形舍入保证”；不下界某个实际输入的误差乘积，也不排除求和后超出预置理想的实际内容。它说明不能要求一个无条件、全输入、严格次临界的舍入定理，然后因它失败而放弃原单关系方向。

最简单的精确版本是把同一分子分母同时乘 $c\in\mathbb Z_{>0}$：

\[
g(cD,c\beta)=c^r g(D,\beta),\qquad
(cD)^r/g(cD,c\beta)=D^r/g(D,\beta).
\tag{6.3}
\]

形式上的 gcd 增长没有改变实际辅助数或其分母。任何以强制整除替换 §4 的方案都必须同步重算误差，不能只登记 (6.3) 的第一项收益。

## 7. 临界界的完整 Pell 反模型

下面是一般投影机制的精确反模型，不是 Lobachevsky 周期反例。它同时满足输入误差很快、单个指定极限为零、另一嵌入极限非零、其他嵌入投影误差可任意小，以及每阶新辅助数非零。

在 $K=\mathbb Q(\sqrt3)$ 取

\[
\varepsilon=2+\sqrt3,\quad\varepsilon^j=a_j+b_j\sqrt3,
\quad a_j^2-3b_j^2=1.
\]

先固定任意 $k\ge1$，取 $n\ge k$ 并定义

\[
D_n=2a_ka_n,\quad u_n=\varepsilon^{-n},\quad
b_n^{\rm in}=\varepsilon^{-2n}/a_{2n},\quad\eta=1/a_k.
\tag{7.1}
\]

输入的两个嵌入趋向 $(0,2)$，且共同的有理误差证书可取 $\Delta_n=a_{2n}^{-2}$：

\[
0<b_n^{\rm in}<a_{2n}^{-2},\qquad
\sigma_1b_n^{\rm in}=2-b_n^{\rm in},\qquad D_n^2\Delta_n\to0.
\tag{7.2}
\]

又 $\varepsilon^n\le D_n\eta=2a_n<\varepsilon^{n+1}$，所以 $u_n$ 正是按几何区间平衡所选的单位。舍入前坐标精确为

\[
D_nu_n^{-1}b_n^{\rm in}
=\left(a_k+\frac{a_k}{a_{2n}}\right)
-\frac{a_kb_{2n}}{a_{2n}}\sqrt3.
\tag{7.3}
\]

因 $a_{2n}>2a_k$，第一坐标舍入为 $a_k$。$b_j/a_j$ 严格递增趋向 $1/\sqrt3$，并且

\[
-\tfrac12<-\varepsilon^{-k}/\sqrt3
<b_k-\frac{a_kb_{2n}}{a_{2n}}<0,
\]

故第二坐标舍入为 $-b_k$。于是逐阶都有

\[
z_n=\varepsilon^{-k},\quad\beta_n=u_nz_n=\varepsilon^{-(n+k)}\in\mathcal O_K^\times,
\quad g_n=1. \tag{7.4}
\]

完整整数范数不是上界，而是精确等式

\[
\boxed{N\mathfrak d(\beta_n/D_n)\,|N(\beta_n/D_n)|=D_n^2D_n^{-2}=1.}
\tag{7.5}
\]

其他嵌入的投影误差趋向

\[
\left|\frac{\varepsilon^k}{a_k}-2\right|
=\varepsilon^{-k}/a_k\longrightarrow0\quad(k\to\infty).
\]

因此先选大的固定 $k$ 可使它任意小，而 (7.5) 对后续所有 $n\ge k$ 仍为 $1$。这排除了“快输入＋单位定向舍入＋很小其他误差”自动产生严格范数矛盾的一般推论。

## 8. 实际原族的精确 QA

原创 `check_unit_directional_projection.py` 仅使用 Python 标准库。对 $M=12$ 的实际 Rodrigues 完整和重新按二项式权重及有限截断计算，未导入旧实验程序：

- $q=(1,-2),(2,-1),(1,1),(1,0)$，$D=2^n$，$8\le n\le40$，$m=\lceil n/3\rceil$，共 $132$ 组
- 取 $\eta=1/256$，以精确 $\mathbb Q(\sqrt3)$ 比较选 $\varepsilon^j\le D\eta<\varepsilon^{j+1}$，逐项检验单位、完整输入、舍入恒等式及 (2.4)–(2.5) 的二次域明确常数
- 重算原 R7–R8 有理误差证书；用 $256$ 位有理包络隔离 $\sqrt3$，不求任何 period 的浮点近似
- 实际分子 $A+B\sqrt3$ 的 Smith 不变量为 $s_1=\gcd(A,B)$、$s_2=|A^2-3B^2|/s_1$；核查 $g=\gcd(D,s_1)\gcd(D,s_2)$，另用模 $D$ 乘法像直接枚举独立对拍 $28$ 组
- 单位前后 $g$ 完全一致；$48$ 组公共整数缩放核查 (6.3)
- §7 的 $63$ 组 Pell 输入均精确返回所述固定单位，完整净范数逐项为 $1$

$132$ 组实际输入中，$120$ 组的指定舍入误差严格小于普通整基逐坐标舍入；实际 $g$ 的出现值为 $1,2,4,8,16,32,64$。所有本次完整关系条件化证书仍大于等于 $1$。这些有限测试方向均非已知零关系，不用于推断无限阶 $g$ 无界或有界。

冻结输出为 `unit-directional-projection-checks.json`。一般 $M$ 的结论来自 §§2–6 的证明；只在 $M=12$ 做有限 QA，不能把二次域测试冒充一般单位算法的实现。

## 9. 下一步可接入的最小对象

新接口已从要求指数级共同 gcd 的保守证书，改为同一新辅助数上的临界问题。值得进一步研究的是实际变换输入 $D_m u_m^{-1}b_m(q)$ 的整基小数部分与 $2$-进完整内容之间的联系，或直接控制 (4.2) 中实际指定舍入误差的常数。

没有原 period 输入独有的定量信息时，§5 的有限状态和 §7 的精确单位反模型允许预算恰好停在临界线上。这个边界不排除针对实际 Lobachevsky 序列的非一致、方向依赖、子列依赖收益；也不证明任何一个固定旧族的分母下界。本文交付的是一个合法放宽后确实改进了全阶指数预算的新投影，以及其完整、可复算的停点。
