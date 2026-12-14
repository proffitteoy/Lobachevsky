# Borromean 环补空间的矩阵标记、面配对判据与八块对照

2026-11-24。原材料为 `capping-materials.zip`，SHA-256 为 `d11d93c35cd98620b87c336f344777c8c49d2fdc4e674318c88c44c9d46d2223`。以下使用压缩包中 m2 的坐标，群元素取射影类，整数矩阵运算另行保留符号。包内的行号均从 1 开始。[可复算的成员判定与群词证书](borromean_membership.py)

## 1. 核对三生成元和两条关系

令 $O=\mathbb Z[i]$。`05-member-notes/m2-notes.md` 第 19–23 行给出的矩阵为
$$
a=\begin{pmatrix}1-2i&i\\-4i&1+2i\end{pmatrix},\quad
b=\begin{pmatrix}3&-2\\2&-1\end{pmatrix},\quad
c=\begin{pmatrix}-2-i&i\\-2&i\end{pmatrix}.
$$
它们的行列式均为一，迹依次为 $2,2,-2$，不动点分别为 $1/2,1,(1+i)/2$。以下表中的大写字母表示相应小写生成元的逆矩阵，按从左到右的次序相乘。

| 出处 | 第一条词及结果 | 第二条词及结果 |
|---|---|---|
| m2 正文及 `06-verify/verify_all.py` 第 71、72 行实际传入的因子 | `aBAcabABCb`，精确为 $I$ | `aCBcbABCbc`，精确为 $I$ |
| 同两行打印的标签 | `aBAbcABCBb`，迹为 $-22+10i$ | `aCBcbABCBbc`，等于 $\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)$ |

这组三矩阵可与独立发表的 Borromean 群标记核对。写 $U_t=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$、$L_t=\left(\begin{smallmatrix}1&0\\t&1\end{smallmatrix}\right)$。Matsumoto 讲义 §5 列有 $g_1=L_{-1}$、$g_2=U_{2i}$、$g_3=\left(\begin{smallmatrix}2+i&2i\\-1&-i\end{smallmatrix}\right)$。经 $P(z)=-z/2$ 共轭，三者变为 $L_2,U_{-i},-c$。直接相乘得 $L_2=c^{-1}b^{-1}c,\ U_i=bab^{-1}$，反解得 $b=cL_2^{-1}c^{-1},\ a=b^{-1}U_i b$，故两组三生成元给出共轭的射影群。Matsumoto 的期刊论文定理 1 也在其坐标中给出显式同余判据。[2005 年讲义，第 18 页](https://www.math.sci.hokudai.ac.jp/~matsu/pdf/semi.pdf#page=19) · [2006 年期刊文，定理 1](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms130101.pdf#page=9)

<a id="parity"></a>

## 2. 任意字长的成员判定

取 $M=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\in\mathrm{SL}_2(O)$。在上述标记下，其射影类属于 Borromean 群当且仅当 $C\in2O$ 且
$$
\boxed{\quad \operatorname{Im} A
 \equiv\operatorname{Re}(\bar A B)
 \equiv\operatorname{Im}(AC/2)\pmod 2 .\quad}
$$
因此固定标记后，矩阵模 $4$ 的数据足够。严格主同余群 $\Gamma(2)$ 取行列式一矩阵模 $2$ 为 $I$ 的约定。模 $2$ 有 $48$ 个行列式一矩阵，两个提升符号在此模数下相同，约化满射（局部环上用初等矩阵消元即可）。故其指标为 $48$，而 Borromean 群的指标为 $24$。前者有六个尖点（模 $2$ 的十二个本原首列再除两个单位像），体积为 $4v_8$。

**证明。** 在 $\Gamma_0(2)$ 上把方框内三项依次记作 $\epsilon,u,v\in\mathbb F_2$。模 $2$ 的环只有两个单位 $1,i$，各自的平方均为一。因此 $D\equiv A^{-1}\equiv A$，且 $B/A\equiv\bar A B$。两矩阵 $M,M'$ 相乘时，左上项模 $2$ 为 $AA'$，右上项除以左上项为 $B/A+B'/A'$。此外乘积的左下项为 $CA'+DC'$，故其左上项乘左下项的一半模 $2$ 为 $AC/2+A'C'/2$。这证明三个比特分别可加，并且都不随提升符号改变。

取 $\chi=(u+v,\epsilon+u)$。在 Tiwari–Verrill 的五个生成元 $v_A,\ldots,v_E$ 上，两比特的值分别为 $(1,0),(0,1),(1,0),(1,0),(1,1)$。它们正是 m7 给出的 Klein 四元群特征，且像有四个元素。射影等式 $a=v_Ev_Cv_Av_E,\ b=v_Cv_Bv_E,\ c=v_Cv_D$ 给出 $\langle a,b,c\rangle\subseteq\ker\chi$。反向包含可用 Schreier 引理检查。取陪集代表 $1,v_A,v_B,v_E$ 后，四个代表与五个生成元的 $20$ 个 Schreier 词全部能写成 $a,b,c$ 的词。程序逐项验证对应矩阵相等到符号。这证明了方框中的充分性。另一个独立核验穷尽模 $4$ 的 $256$ 个射影状态及 $1280$ 条生成元转换，四个特征纤维各有 $64$ 个状态。[Tiwari–Verrill，v2，附录 A.3 的命题 A.4](https://arxiv.org/html/2609.36629v2#A3) · [Schreier 证书及穷举](borromean_membership.py)

包内 `04-tools/bor.py` 第 48–86 行的双向搜索默认深度 $10$，只能找到长度至多 $20$ 的词，搜索耗尽时也返回 `False`。例如 $U_{2\cdot3^{20}}$ 是 $U_2$ 的幂，必为成员。五生成元的 Frobenius 范数均小于 $3$，任何长度至多 $20$ 的乘积的范数小于 $3^{20}$，故旧程序漏掉这个矩阵。新程序直接检查行列式及方框内的条件。命令行按行输入四个高斯整数，各给出实部、虚部，无参数运行时复算全部证书。

```text
py -3.12 -B archive/routes/borromean_membership.py
py -3.12 -B archive/routes/borromean_membership.py 1 0 0 0 2 0 1 0
```

**如何验一张面。** 先指定反号相容的三顶点对应。两有序三元组决定唯一的保向 Möbius 变换；对未标号定向面应试遍三个相容对应。把所得高斯有理矩阵清分母并除去四项在 $O$ 内的公因子。本原矩阵的行列式若为 $1$ 可直接代入；若为 $-1$ 则先乘 $i$；其余行列式均不能给出 $\mathrm{SL}_2(O)$ 提升。所有输入须使用同一标记。若要求一个变换固定两相异高斯有理尖点，行列式一提升的特征值为高斯单位，故乘子是 $\pm1$，在无挠群中只剩恒等。把一个三角面送往另一个位置的配对没有这项乘子限制。

<a id="baseline"></a>

## 3. 附件中 32 个有向面记录的用途

`04-tools/exact_pairings.py` 第 38–48 行只对矩阵实、虚部的整数系数取普通整数 gcd，会留下高斯公因子。例如 `exact-pairings.txt` 第 12 行行列式为 $-33-56i=(4-7i)^2$，四项恰可同时除以 $4-7i$，得到行列式一。逐行用 $M/(\operatorname{tr}M/2)$ 归一化，$32$ 行全部是高斯整、行列式一矩阵。这个归一化利用了该表各行的 $\operatorname{tr}^2M=4\det M$，只适用于这批数据。

文件头的坐标变换是 $f(z)=1/(z+2+3i)$。在原表上直接套 m2 判据，仅 $20/32$ 通过。撤销该变换、改验 $f^{-1}Mf$ 后，$32/32$ 均通过。下表以 `exact-pairings.txt` 的原始行号记下非恒等项的射影证书。这里的字母指五个 $v_J$，每个字母均为对合。

| 原表行号 | 词 | 原表行号 | 词 |
|---|---|---|---|
| 12、24 | DC | 14 | EBC |
| 15、17 | AC | 16、32 | CD |
| 18 | ECB | 21、23 | CA |
| 26、33 | AECE | 27 | CBE |
| 29、30 | ECAE | 35 | BCE |

余下 $16$ 行为恒等。正反面记录的置换互逆，三个顶点逐一对应，两个第四顶点在面两侧。源中有三个尖点和八条边，四条四价、四条八价，各自角和均为 $2\pi$。这八个正向四面体的形状为 $(1+i)/2$ 和 $1+i$ 各四块。二者的二面角均为 $\pi/2,\pi/4,\pi/4$，各有体积 $v_8/4$。因此这张表给出一条度数一的闭链，亏损固定为 $8v_3-2v_8>0$。无参数运行核验脚本即可用仓内两张原表复算，另可传入原始 ZIP 路径读取同一对表。[精确核验脚本](verify_borromean_faces.py) · [复算命令、原表与 SHA-256](../../experiments/README.md#borromean-eight-tetrahedra)

## 4. 这份复核对补面命题的影响

m7 的 Pell 网格给出二维正例。取 $p^2-3q^2=1$，置 $b=2q,n=p,\theta=1/2+in/b$。形状误差是 $O(b^{-2})$。单个平面三角形的面积为 $n/(2b)$，故周期为 $n,2ni$ 的矩形中有 $4nb$ 片；`05-member-notes/m7-notes.md` 第 20 行记为 $nb$。修正后总角偏差平方和仍为 $O(b^{-2})$。这个例子排除了仅靠矩形尖点模数推出统一正亏损的论证。

包内将 $\delta\to0$ 推成约分后都是连分数收敛分数，也缺少逼近速率。一般而言，$|p-q\alpha|\to0$ 并不足够。例如 $\sqrt2$ 的两个相邻收敛分数取分子和、分母和，会给出既约的中间分数。其误差 $|p-q\sqrt2|$ 趋零，分母严格夹在两个连续收敛分母之间。对实际尖点链应使用几何输入得到的块数限制。近正则时 $\sum_T|z_T-e^{i\pi/3}|^2\le C\delta$，故 $n$ 块的均方根偏差为 $O(\sqrt{\delta/n})$。

在 m2 标记中 $L_2=c^{-1}b^{-1}c,\ -U_2=bc^{-1}b^{-1}c$（此处均为精确矩阵等式）。以这两条真实配面闭路配合正向四面体过渡，四条指定轴的边星已能在同一个连通开放链中实现。剩余外面须全部反号配对，并在加块后保持总亏损趋零。附件中的八块闭链和这条开放链各自满足其中一项。[带两条配面闭路的构造](borromean-star-face-matching.md#two-cusp-holonomies) · [四中心边在源中的连接与亏损](borromean-edge-length-balance.md#connected-four-stars)
