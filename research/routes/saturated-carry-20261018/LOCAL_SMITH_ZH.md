# 线路③：全部中央进位带的负 Smith 谱与全阶负质量主项

日期：2026-10-18。本文为本次本地推导，经并行数学交叉复核；不主张文献优先权。

继承对象固定为仓库 `c1415b65b05e3f5e670587fd0ad5226419b377ad` 的饱和内部，不更换其代数商。已阅读 `AGENT.md` 规定入口，以及 `research/routes/mellin-constructions.md`、`core-arithmetic-20261005/REPORT_READABLE_ZH.md`、`continuation-20261005/REPORT_READABLE_ZH.md`、条带与核格报告。

**本稿没有证明 Milnor 猜想。新增可证明结果是同一实际内部的完整负 Smith 主项，及未归一化正质量不能为次二次量的严格障碍。**

## 1. 固定对象与结论

设 K 为原全实数域，r=[K:Q]，W(t)=Σ_{a=0}^w W_a t^a∈O_K[t] 固定，w≥1，W_w≠0；每个实嵌入中 W 在 [0,1] 严格正。d≥w。令 V_d=K[x]_{<d}，π_d 为标准积分内积下到 V_d 的正交投影，K_a=π_d μ_{x^a}|_{V_d}。

原二维内部与其 Hilbert 左归一化为

$$
G_{d;(i,j),(k,l)}=\sum_{a=0}^w\frac{W_a}{(i+k+a+1)(j+l+a+1)},\qquad
\mathscr A_d=(C_d\otimes C_d)^{-1}G_d
=\sum_{a=0}^w W_a K_a\otimes K_a.
$$

这是原报告的同一矩阵。令 e_{P,i} 为其局部 Smith 指数，允许负值；E_{-,P}=Σ_i max(−e_{P,i},0)，E_-(d)=Σ_p Σ_{P|p} f_P E_{-,P} log p。

### 定理 A：局部完整负谱

设 p 为奇素数，不分歧于 K，W_w 在每个所讨论的 P|p 处为单位，p>2w，p²>2(d+w)。令 a=d mod p。

若

$$
\frac{p+1}{2}\le a\le p-w,
$$

则在 P 处，$\mathscr A_d$ 的全部负 Smith 指数恰为

$$
\boxed{ -2:\ w^2;\qquad -1:\ 2w(d-w). }
$$

其余指数非负，因此 E_{-,P}=2wd。若 a+w−1≤(p−1)/2，则 $\mathscr A_d$ 在 P 处整，E_{-,P}=0。

原报告的上半带 d+w<p<2d 是第一个情形的子带。因此原来的 E_{-,P}≥2wd 升级为等式及完整负谱，且覆盖全部中央进位带。

### 定理 B：全阶完整负质量

当 d→∞、K 和 W 固定时，

$$
\boxed{ E_-(d)=4rw\log 2\;d^2+O_{K,W}(d^{3/2}\log d). }
$$

所有有限处均被计入，包括分歧素数、首系数坏素数、小素数、端点素数。证明不需要素数定理或素数短区间估计，只用中央二项式的阶乘公式。

正 Smith 指数没有在定理 A 中被设成零。定理 B 不提供原 标量商的分母上界。

## 2. 所有素数处的投影格上界

移位 Legendre 多项式取

$$
L_j(x)=\sum_{k=0}^j(-1)^{j-k}\binom jk\binom{j+k}k x^k,
\qquad \operatorname{lc}(L_j)=\binom{2j}{j}.
$$

这一公式也直接等于 (1/j!)(d/dx)^j[x^j(x−1)^j]。对次数小于 j 的多项式分部积分 j 次，端点项因 x^j(x−1)^j 的零点阶数而全部为零，最后导数也为零，所以 L_j 与所有低于 j 次的多项式正交。因此 π_d 的核在 K[x]_{<d+w} 中为 span_K(L_d,...,L_{d+w−1})；此处无需额外引用未审读的正交多项式定理。

在任一局部 DVR O=O_{K,P} 中，令 L=O[x]_{<d}，E=π_d(O[x]_{<d+w})。E 是包含 L 的秩 d 格。原整多项式格到 E/L 的满射，其核包含

$$
O[x]_{<d}+\sum_{j=d}^{d+w-1}O L_j.
$$

对高次系数行 d,...,d+w−1 取三角块，得到严格的有限指数上界

$$
\ell_O(E/L)\le\sum_{j=d}^{d+w-1}v_P\binom{2j}{j}.
\tag{2.1}
$$

这里没有假设 Legendre 多项式组成饱和核；核的进一步饱和只会缩小指数，所以方向正确。

写 E 在某个 O-基下为 ⊕_{i=1}^d π^{−a_i}O，a_i≥0。则 E⊗E 相对 L⊗L 的指数长度恰为 2d Σ_i a_i。W 的系数整，乘以 W(xy) 将 L⊗L 送入 O[x,y]_{deg_x,deg_y<d+w}，再分别投影。因此

$$
(L\otimes L)+\mathscr A_d(L\otimes L)\subseteq E\otimes E,
$$

从而在所有有限处都有

$$
\boxed{ E_{-,P}(\mathscr A_d)
\le 2d\sum_{j=d}^{d+w-1}v_P\binom{2j}{j}. }
\tag{2.2}
$$

求范数加权总和给全素数上界

$$
E_-(d)\le2rd\sum_{j=d}^{d+w-1}\log\binom{2j}{j}
=4rw\log2\;d^2+O_{r,w}(d\log d).
\tag{2.3}
$$

这也是后面小素数和固定坏素数的全部费用保证。

## 3. 中央进位带中构造整值域基

固定定理 A 的一个 P，因不分歧，可取 p 为局部素元。令高次 Legendre 块为

$$
T=( [x^{d+k}]L_{d+j})_{0\le k,j<w}.
$$

它是上三角矩阵。设 d=mp+a，(p+1)/2≤a≤p−w。对非零条目 k≤j，d+k,d+j 落在同一个长度 p 区间；它们的和小于 p²，且最低 p 进制位之和介于 p+1 与 2p−2。因此

$$
v_p\binom{d+j}{d+k}=0,\qquad
v_p\binom{2d+j+k}{d+k}=1.
$$

用阶乘赋值也可直接核对；p²>2(d+w) 排除了第二层贡献。所以 T=pU，其中 U∈GL_w(O)。

令低系数块 B=([x^k]L_{d+j})_{0≤k<d,0≤j<w}。由 π_d L_{d+j}=0，

$$
(\pi_d x^d,\ldots,\pi_d x^{d+w-1})=-B T^{-1}.
$$

定义 γ_j=pπ_d x^{d+j}。这些多项式均整，其系数矩阵为 −BU^{-1}。

还需证明 γ_j 给的是原整格中的直接因子，而不仅是域上独立列。取 B 的前 w 行。对 c=d+j，

$$
[x^k]L_c
=\frac{(-1)^{c-k}}{(k!)^2}
\prod_{\ell=0}^{k-1}\bigl(c(c+1)-\ell(\ell+1)\bigr).
\tag{3.1}
$$

故该 w×w 子式为单位因子乘节点 (d+j)(d+j+1) 的 Vandermonde。节点差为

$$
(j-i)(2d+i+j+1),\qquad 0\le i<j<w.
$$

第一因子小于 p。第二因子的模 p 代表 2a+i+j+1 介于 p+3 与 2p−2；w=1 时乘积为空。因此所有差均为单位；k! 也为单位。B 的前 w 行可逆，γ_j 的前 w 系数矩阵也可逆。

于是得到真正的 O-直和分解

$$
\boxed{
L=V\oplus M,
\quad V=\sum_{j=0}^{w-1}O\gamma_j,
\quad M=x^w O[x]_{<d-w}.
}
\tag{3.2}
$$

证明是用 γ 的前 w 个系数唯一消掉任意多项式的前 w 项，余项恰在 M。

同时在定义域采用单项式分解 L=T_0⊕U_0，其中 T_0 为 x^{d-w},...,x^{d−1} 的张成，U_0=O[x]_{<d-w}。定义域和值域用的是不同的整基，这允许进行 Smith 分解。

## 4. 二维两层首块的真实单位性

令 J 为 w 阶移位矩阵，取约定 J_{i,j}=1 当 i=j−1。相对于定义域 T_0 和值域 V，对 K_a 的 p^{-1} 首项恰为

$$
B_a=J^{w-a},\qquad 0\le a\le w,
\tag{4.1}
$$

其中 B_w=I，B_0=0。因为输入 x^{d-w+j} 乘 x^a 后，超过截断时恰投影为 p^{-1}γ_{j+a-w}；未超过截断时为整多项式。

对定义域 U_0，所有 K_a 都整。令 R_a 为 K_a|_{U_0} 在值域 M=L/V 上的坐标矩阵，则

$$
R_w=I_{d-w},
\tag{4.2}
$$

因为 x^w x^j 正是 M 的选定基。

二维定义域按 T_0⊗T_0；T_0⊗U_0、U_0⊗T_0；U_0⊗U_0 排列，值域按 V⊗V；V⊗M、M⊗V；M⊗M 排列。

唯一的 p^{-2} 首块为

$$
\sum_{a=0}^w W_a J^{w-a}\otimes J^{w-a}.
\tag{4.3}
$$

它是三角矩阵，对角元均为 W_w，所以模 P 可逆。该块阶数 w²。其余与它耦合的条目至多 p^{-1}，因此消去该块时所用行、列变换整可逆，且 Schur 修正为整：p^{-1}·p²·p^{-1}∈O。于是恰有 w² 个 Smith 指数 −2。

剩余的 p^{-1} 首块为两个互不耦合的块

$$
\sum_{a=0}^w W_a J^{w-a}\otimes R_a,
\qquad
\sum_{a=0}^w W_a R_a\otimes J^{w-a}.
\tag{4.4}
$$

每块维数 w(d−w)；按适当积基排列均为块三角矩阵，对角块 W_w I。因此模 P 可逆。两个块之间的交叉项整，因为一个变量的输入、输出同时位于各自的整部分。

再消去这两个块，剩余部分整；消元仍只使用整可逆变换。故全部负谱正是定理 A 所列。这一证明没有假定剩余整块的 determinant 为单位，所有正 Smith 层完整保留。

在非进位区 a+w−1≤(p−1)/2，高次 Legendre 三角块 T 的对角线全是单位，故 T∈GL_w(O)，π_d 在所需有限多项式空间上整，$\mathscr A_d$ 也整。

## 5. 从全部进位带到全局精确主项

令 b_d=binom(2d,d)。取

$$
p>R_d:=\max(2w+1,\sqrt{2(d+w)}),
$$

再排除固定的分歧素数和 W_w 范数素因子。此时

$$
v_p(b_d)=\left\lfloor\frac{2d}{p}\right\rfloor
-2\left\lfloor\frac d p\right\rfloor\in\{0,1\}.
$$

除以下端点集合之外，定理 A 给

$$
\boxed{E_{-,P}(\mathscr A_d)=2wd\,v_p(b_d).}
\tag{5.1}
$$

端点例外仅可能在 d mod p 落于：(i) (p+1)/2−w+1,...,(p−1)/2；(ii) p−w+1,...,p−1。因此每个这样的 p 都整除

$$
\boxed{
B_{d,w}=\prod_{j=1}^{w-1}(d+j)
\prod_{j=1}^{2w-2}(2d+j).
}
\tag{5.2}
$$

w=1 时乘积为空。故例外素数的 log p 总和至多 log B_{d,w}=O_w(log d)，没有隐藏的素数密度假设。

对于大于 R_d 的这些端点素数，(2.2) 给 E_- 的范数加权贡献至多 2rdw log p；参考项 2rdw v_p(b_d) log p 也服从同一上界。因此全部端点误差 O_{r,w}(d log d)。

对任一 j∈[d,d+w−1]，Legendre 阶乘公式给

$$
v_p\binom{2j}{j}
=\sum_{k\ge1}\left(\left\lfloor\frac{2j}{p^k}\right\rfloor
-2\left\lfloor\frac j{p^k}\right\rfloor\right)
\le\frac{\log(2j)}{\log p}.
\tag{5.3}
$$

每个小素数 p≤R_d 对 (2.2) 的范数对数贡献至多 2rdw log(2d+2w)。小素数个数用粗界 R_d 即可，得到全部小素数费用 O_{r,w}(d^{3/2}log d)。固定坏素数在充分大 d 时也都在这个范围内。参考项在小素数处有相同阶的上界。

所以

$$
E_-(d)=2rdw\log\binom{2d}{d}
+O_{K,W}(d^{3/2}\log d)
=4rw\log2\;d^2+O_{K,W}(d^{3/2}\log d).
$$

这证明定理 B，且显式说明了每类有限处的费用。

## 6. 如何接回原 P_n、G_n 和真实分母

仍取原 T_n=2d_n+w−1、P_n 为小素数正 Smith 质量、G_n 为原 (Γ_n,Δ_n) 的大素数共同理想质量，H_fin,n=log N d_K(b_n)。令 H_small,n 为 b_n 在 p≤T_n 的真实分母对数。

原报告已经证明 cutoff 外没有显示分母，且 Hilbert 矩阵及其逆均整可逆，因此

$$
E_+(d_n)=P_n+F_{>T_n}(\Delta_n),\qquad
H_{\mathrm{fin},n}=H_{\mathrm{small},n}+F_{>T_n}(\Delta_n)-G_n.
$$

所以得到同一对象的精确恒等式

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=E_+(d_n)
=E_-(d_n)+\log|N\det\mathscr A_{d_n}|.
}
\tag{6.1}
$$

仓库已有 `research/routes/parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md` §9 的完整实主项证明；此处使用其标量权特例，不登记为本次新结果。具体定义

$$
\mu(W_\sigma)=\frac1{\pi^2}\int_0^\pi\int_0^\pi
\log W_\sigma\!\left(\frac{(1+\cos\theta)(1+\cos\phi)}4\right)
\,d\theta\,d\phi.
$$

已有证明给 log|N det A_d|=d²Σ_σ μ(W_σ)+O_W(d)。因此本次可以严格组合为

$$
\boxed{
H_{\mathrm{fin},n}+P_n+G_n-H_{\mathrm{small},n}
=\left(4rw\log2+\sum_\sigma\mu(W_\sigma)\right)d_n^2
+O_{K,W}(d_n^{3/2}\log d_n).
}
\tag{6.2}
$$

这是一份同一对象、全部有限处都保留的精确二次账本。新结果是实际负 Smith 主项和该账本的等式化；实平均公式属于继承输入。

只使用仓库已有的 W_σ≥c_σ，也已严格得到改进的必要条件

$$
H_{\mathrm{fin},n}+P_n+G_n
\ge\left(4rw\log2+\sum_\sigma\log c_\sigma\right)d_n^2
-O_{K,W}(d_n^{3/2}\log d_n).
\tag{6.3}
$$

其中 O 项表示绝对值有界的误差费用。N12 全方向规范 r=2,w=8,d_n=12n+7,c_σ≥Q/4,Q≥3，二次责任至少为

$$
\bigl(9216\log2+288\log(3/4)\bigr)n^2.
$$

若沿子列 H_fin≤(31.0255170968143−η)n²，P_n+G_n 的必要二次补偿系数至少约 6274.166462+η。它仍然是必要责任，没有证明实际补偿存在或不存在。

## 7. 为什么不能直接期待 P_n=O(n log n)

### 7.1 合法固定标量规范的精确影响

对固定整数 c≥2，把正则化 S 换为 cS，λ 换为 cλ。ρ、W、全部有限矩阵条目同时乘 c，故

$$
\mathscr A_d\mapsto c\mathscr A_d,
\qquad b_n\mapsto c^{s_n}b_n.
$$

对一个局部指数 e，令 a=v_P(c)≥0。由 max(e+a,0)−max(−e−a,0)=e+a，得到

$$
0\le d^2a-\bigl(E_{+,P}(c\mathscr A_d)-E_{+,P}(\mathscr A_d)\bigr)
=E_{-,P}(\mathscr A_d)-E_{-,P}(c\mathscr A_d)
\le E_{-,P}(\mathscr A_d).
$$

对固定 c 的素数支持，(2.2) 与 (5.3) 给右侧总质量 O_{K,W,c}(d log d)。因此当这些固定素数都已落入 cutoff 后，

$$
\boxed{
P_n(cW)-P_n(W)=r d_n^2\log c+O_{K,W,c}(d_n\log d_n).
}
\tag{7.1}
$$

另一方面真实分母对数的变化仅 O(s_n log c)=O(n)，G_n 的 cutoff 外部分最终完全不变，无穷处对数行列式 正好增加 r d_n² log c。

所以未消掉固定内容时，P_n 的二次质量部分具有规范依赖。它不能全部理解为可用于降低最终 scalar 分母的净约消。

### 7.2 在现行 N12 全方向规范中的明确例子

取原始方向 q=(1,−3)，gcd(1,3)=1。它满足可能关系方向的初步条件 ab<0、u≠0。这里 u=−2,v=4,Q=4，

$$
S=S_0+16D
=2\bigl(2-t^2+2\sqrt3(t-t^3)+8D\bigr).
$$

于是 W=DS=2W′，W′∈O_K[t] 仍在所有实嵌入中严格正。两种规范都合法，S/2 对应 λ/2=18∈O_K。由 P_n(W′)≥0 与 (7.1)，

$$
\boxed{
P_n(W)\ge2d_n^2\log2-O(d_n\log d_n)
=288\log2\;n^2-O(n\log n).
}
$$

这已经严格排除了对现行全部原始方向规范统一宣称 P_n=O_q(n log n)。它没有证明该方向真的存在周期关系，也没有证明约消不足；它只说明应先精确处理固定内容，才有意义探索次二次正质量命题。

### 7.3 消掉内容后能无条件控制的是正层个数

在任一 P 处，若 W 至少一个系数为单位，置 k_d=2wd−w²，则

$$
\boxed{\#\{i:e_{P,i}>0\}\le k_d,\qquad
\#\{i:e_{P,i}<0\}\le k_d.}
$$

负层个数的证明：一变量投影扩格 E/L 由最多 w 个高次投影列生成，故其 Smith 非零方向至多 w 个。E⊗E/(L⊗L) 至多有 k_d 个生成元；(L+A_dL)/L 是其子模，在 DVR 上生成元个数也不超过 k_d。

正层个数的证明：令 U=O[x,y]_{deg_x,deg_y<d−w}。乘法 WU 仍位于 L=O[x,y]_{deg_x,deg_y<d}，而 A_d|_U=μ_W。W 模 P 非零，所以在剩余域多项式环中乘以 W 是单射；WU 的 (d−w)² 个自然列模 P 满秩，故 WU 是 L 的饱和直接因子。又 WU⊂L∩A_dL。因此 L/(L∩A_dL) 是自由秩 k_d 模 L/WU 的商，最多有 k_d 个生成元；这些正好对应正 Smith 指数。

这说明原始内容消掉后，每处至少 d²−2k_d 个指数为零；但剩余 O(d) 个正指数的大小仍未受本论证控制。不能把“正层个数 O(d)”写成“正质量 O(d)”或 O(d log d)。

## 8. 独立精确验证

脚本 `check_smith.py` 只用 Python 标准库 `fractions`、整数和整模消元。

1. 从整系数移位 Legendre 多项式直接构造投影，形成 A=ΣW_a K_a⊗K_a。
2. 对 d=5,w=1 与 d=6,w=2，以完全独立的有理矩公式逐项验证 H A=G。
3. 对 13 个指定例子，以 p² 精度进行完整两层 DVR 消元，准确计算全部负层；p^{-2} 以上原整数层不作猜测。
4. 包括多个 p<d 的非首进位带，及一个非进位整性例子。

部分精确输出：

| d | w | p | d mod p | −2 重数 | −1 重数 |
|---:|---:|---:|---:|---:|---:|
| 11 | 2 | 7 | 4 | 4 | 36 |
| 11 | 3 | 7 | 4 | 9 | 48 |
| 12 | 2 | 7 | 5 | 4 | 40 |
| 15 | 2 | 11 | 4 | 0 | 0 |
| 17 | 2 | 11 | 6 | 4 | 60 |

全部结果保存在 `smith_checks.json`。有限检查仅验算公式；全阶量词来自 §§2–5 的证明。没有扫描实际 q 的高阶巨大数域 determinant，没有假称完成 P_n、G_n 的充分控制。

## 9. 尚未证明的决定性部分

本稿把“全部负 Smith 成本”推进到精确二次主项。原问题的剩余困难是这些被强制产生的正质量中，究竟多少进入小素数 P_n、多少进入截止外内部 determinant，后者又有多少通过原边界耦合成为共同理想 G_n。

目前没有 P_n+G_n 的充分下界达到所需门槛，也没有排除所有可能获胜的无限子列。不能将更强的必要责任登记为 Milnor 猜想证明，或登记为整条线路③失败。
