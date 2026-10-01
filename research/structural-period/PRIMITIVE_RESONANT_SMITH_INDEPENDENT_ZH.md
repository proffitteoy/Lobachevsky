# 一维共振、整格 Bockstein 与 ε-adic 正规形：独立代数核验

状态：全文通过独立逐式审定，见 [PRIMITIVE_RESONANT_SMITH_REVIEW_ZH.md](PRIMITIVE_RESONANT_SMITH_REVIEW_ZH.md)；数学正文冻结。

## 0. 结论先行

设 `k=F_p`，`S=k[Z]`，`B=k[X]`，以 `Z=X^p` 把 `B` 看成秩 `p` 的 `S`-自由模，固定有序基 `1,X,...,X^(p−1)`。令

\[
 A=4-X^2,\quad P=Af,\quad g=Xf-Af',\quad d=\deg f+1,
\]

并假设 `p` 为奇素数、`p∤d`、`Af` 平方自由。原题的 `p>2d` 足够。记

\[
 T_t=P\partial_X-(2t+1)g.
\]

对任意 `b∈k`，令 `c=2b+1∈k`，用 `[a]_p∈{0,...,p−1}` 表示标准整数代表，定义

\[
 \alpha=[-c/2]_p,\qquad \beta=[-c]_p,
\]
\[
 Q_b=A^\alpha f^\beta,\qquad
 M_b=A^{p-1-\alpha}f^{p-1-\beta}.
\]

因而 `Q_b M_b=P^(p−1)`。定义完全在整格上的系数抽取算子

\[
 \mathcal C\!\left(\sum_{i=0}^{p-1}a_i(Z)X^i\right)=a_{p-1}(Z),
 \qquad \ell_b(y)=\mathcal C(M_b y).
\]

以下结论同时成立，而且都不需要 `disc(g)≠0`：

1. 存在整格上的正合列
   \[
   0\longrightarrow S\xrightarrow{a\mapsto aQ_b}B
   \xrightarrow{T_b}B\xrightarrow{\ell_b}S\longrightarrow0.
   \]
   特别地，核与余核都是 `S`-自由秩一，且所有 `(p−1)` 阶子式生成单位理想。

2. 在上述固定基中，令 `q_b` 为 `Q_b` 的坐标列，仍以 `ℓ_b` 表示泛函的坐标行，则有精确符号公式
   \[
   \boxed{\operatorname{adj}(T_b)=-q_b\ell_b.}
   \]

3. 参数行列式恰为
   \[
   \boxed{\det T_t=-\big((2t+1)^p-(2t+1)\big)g(Z).}
   \]
   因此 `t=b+ε` 时
   \[
   \boxed{\det T_{b+\varepsilon}=2\varepsilon(1-\varepsilon^{p-1})g(Z).}
   \]

4. 一阶 Bockstein 在上述规范化的核、余核坐标中是
   \[
   \boxed{\beta_b:S\to S,\quad a\longmapsto-2g(Z)a.}
   \]
   它的余核为 `S/(g)`，`k`-维数 `d`；乘 `Z` 的特征多项式为 `g(Y)/d`。这解释了“一维共振”与“`d` 维剩余对象”如何同时成立：前者是 `k(Z)` 上的核/余核维数，后者是该秩一 Bockstein 的整格余核长度。

5. 在真正的 `ε`-进完备环 `R=S[[ε]]` 上，有左右可逆基变换使
   \[
   \boxed{T_{b+\varepsilon}\sim
   \operatorname{diag}(I_{p-1},\varepsilon g(Z)).}
   \]
   此结论未倒置 `g`。倒置 `g` 后才得到 `diag(I_(p−1),ε)`；在 DVR `k(Z)[[ε]]` 上的 Smith 指数恰为 `0,...,0,1`。

6. 在 `S[1/g] ((ε))` 中，逆矩阵的一阶极部为
   \[
   \boxed{T_{b+\varepsilon}^{-1}
   =-\frac{q_b\ell_b}{2g(Z)}\varepsilon^{-1}+O(1).}
   \]
   它是秩一留数算子，不能无条件称为投影。由伴随公式可见，全部 Laurent 系数的 `g` 分母至多为一次；具体为
   \[
   T_{b+\varepsilon}^{-1}
   =\frac{\operatorname{adj}(T_{b+\varepsilon})}
   {2\varepsilon(1-\varepsilon^{p-1})g(Z)}.
   \]

## 1. 水平截面与指数规范

恒等式

\[
 \frac{g}{P}=-\frac12\frac{A'}A-\frac{f'}f
\]

给出

\[
 \frac{Q_b'}{Q_b}
 =\alpha\frac{A'}A+\beta\frac{f'}f
 =c\frac gP.
\]

故 `T_b(Q_b)=0`，并且在 `k(X)` 上

\[
 T_b(y)=P Q_b\,\partial_X(y/Q_b).
\]

由于 `ker(∂_X:k(X)→k(X))=k(X^p)=k(Z)`，有

\[
 \ker_{k(Z)}T_b=k(Z)Q_b.
\]

`Q_b` 在 `Af` 每个几何根处的重数都处于 `0,...,p−1`。因此不存在非恒定 `r(Z)` 使 `r(X^p)=r(X)^p` 整除 `Q_b`，即 `Q_b` 的 `S`-坐标是本原的。于是

\[
 B\cap k(Z)Q_b=S Q_b.
\]

这证明了整格核，而非仅有分式域上的核。

### 与题目给出的 H-gauge 对照

取 `e=[c/2]_p`、`c_0=[c]_p`，令 `H=A^e f^(c_0)`。则

\[
 P^{-1}T_b=H^{-1}\partial_X H.
\]

但 `H^(-1)` 通常不是多项式格的本原核向量：

- `c≠0` 时，`HQ_b=P^p=P(Z)`，且 `M_b=H/P`
- `c=0` 时，`H=Q_b=1`，而 `M_b=P^(p−1)`

因此 `c=0` 时直接使用 `C(Hy/P)` 会遗漏一个重要整格因子 `P(Z)`。上面的 `Q_b,M_b` 规范统一覆盖所有 `b`，没有隐藏分母。

## 2. 左泛函与整格余核

由 `M_bP=P^p/Q_b`，在特征 `p` 下

\[
 (M_bP)'=-c gM_b.
\]

所以对任意多项式 `y`，

\[
 M_bT_b(y)=(M_bPy)'.
\]

而 `C(h')=0`，故 `ℓ_bT_b=0`。

将 `M_b=Σ_(j=0)^(p−1)m_j(Z)X^j`，则

\[
 \ell_b(X^i)=m_{p-1-i}(Z),\qquad0\le i<p.
\]

`M_b` 在所有几何根处的重数也都小于 `p`，所以 `m_j` 没有非恒定公因子，`ℓ_b:B→S` 满射。

还必须证明 `im T_b=ker ℓ_b`；仅比较分式域维数不足。下面验证所有闭纤维的秩。

在 `\bar k` 上任取 `Z=a^p`，令 `u=X−a`。相应纤维为

\[
 \bar k[u]/(u^p).
\]

### 2.1 `P(a)≠0`

此时 `P,Q_b` 都是纤维环中的单位。由 `T_b(Q_bh)=PQ_b h'`，`T_b` 通过单位乘法等价于 `∂_u`，秩为 `p−1`。

### 2.2 `P(a)=0`

因 `P` 平方自由，可写 `P=uw`，其中 `w` 为纤维单位；再写 `Q_b=u^m v`，其中 `m=α` 或 `β`，`v` 为单位。这里先在原多项式的 `u`-adic 完成域 `\bar k((u))` 中使用恒等式 `T_bQ_b=0`，合法除以 `u^m`，得到下述单位 gauge 恒等式，再约化模 `u^p`；并非在有零因子的纤维环中除以 `u^m`：

\[
 T_b(vh)=wv\,(u h'-m h).
\]

因此此纤维上 `T_b` 等价于对基 `1,u,...,u^(p−1)` 的对角算子

\[
 \operatorname{diag}(-m,1-m,...,p-1-m).
\]

恰好一个对角元为零，秩仍为 `p−1`。

所以所有闭纤维秩都是 `p−1`。在 PID `S=k[Z]` 上，这意味着 `(p−1)` 阶子式生成单位理想，Smith 形为 `diag(I_(p−1),0)`，余核无挠且自由秩一。已知 `ℓ_b` 满射，故它诱导的秩一自由模映射 `coker T_b→S` 是同构。正合列得证。

## 3. Cartier 恒等式与 Bockstein 的精确标量

所需标准恒等式为

\[
 \mathcal C(h^{p-1}h')=h'(Z),\qquad h\in k[X].
\]

这里右侧表示先对 `h` 的形式变量求导，再代入 `Z`。一个自足证明是把 `C` 按 `k(Z)`-线性扩到 `k(X)`，然后在分裂域上用

\[
 \frac1{X-a}=\frac{(X-a)^{p-1}}{Z-a^p},\qquad
 \mathcal C\!\left(\frac1{X-a}\right)=\frac1{Z-a^p}.
\]

对数导数按根分解后，因 `h` 的系数在 `F_p` 中、根的多重集被 Frobenius 保持，得到 `C(h'/h)=h'(Z)/h(Z)`；乘 `h(Z)` 即得。

由 `g=−A'f/2−Af'`，

\[
 gP^{p-1}=-\frac12(A^{p-1}A')f^p-(f^{p-1}f')A^p.
\]

所以

\[
 \boxed{\mathcal C(gP^{p-1})
 =-\tfrac12 A'(Z)f(Z)-A(Z)f'(Z)=g(Z).}
\]

现在 `T_(b+ε)=T_b+εD`，其中 `D` 为乘法算子 `−2g`。模 `ε²` 的短正合复形给出 Bockstein

\[
 \ker T_b\longrightarrow\operatorname{coker}T_b,
 \qquad q\longmapsto[Dq].
\]

于是以 `Q_b` 识别定义域，以 `ℓ_b` 识别值域，得到

\[
 \ell_b(DQ_b)=-2\mathcal C(gM_bQ_b)
 =-2\mathcal C(gP^{p-1})=-2g(Z).
\]

因此该标量与 `b` 无关。它在 `k(Z)` 上可逆；在 `S` 上不可逆，其余核才是保留下来的有限维对象：

\[
 \operatorname{coker}\beta_b\simeq k[Z]/(g).
\]

因 `f` 首一，`g` 的首项为 `dX^d`，且 `p∤d`，故余核维数为 `d`，乘 `Z` 的特征多项式为 `g(Y)/d`。若再要求 `disc(g)≠0`，该作用在分裂域上半单；不要求时仍有相同维数与特征多项式，只是可能出现 Jordan 块。

## 4. 行列式与伴随矩阵：不依赖猜测

先以 `c` 为独立参数，记 `T(c)=P∂−cg`。其行列式关于 `c` 的次数至多为 `p`。对每个 `c∈F_p`，上面的 `Q_b` 都给出非零核，因此 `det T(c)` 被 `c^p−c` 整除。

`c^p` 项系数为 `det(−M_g)=−g(Z)`：因为 `k(X)/k(Z)` 是次数 `p` 的纯不可分扩张，乘 `g` 的行列式（范数）等于 `g(X)^p=g(Z)`。故

\[
 \det T(c)=-(c^p-c)g(Z).
\]

代入 `c=2t+1` 得到第 0 节的精确行列式。

在 `t=b` 处，秩为 `p−1`，且右、左核分别由本原的 `q_b,ℓ_b` 生成。因此

\[
 \operatorname{adj}(T_b)=\lambda(Z)q_b\ell_b
\]

且 `λ∈S`。Jacobi 的一阶行列式公式与第 3 节给出

\[
 2g(Z)
 =\left.\partial_\varepsilon\det T_{b+\varepsilon}\right|_{0}
 =\operatorname{tr}(\operatorname{adj}(T_b)D)
 =-2\lambda(Z)g(Z).
\]

因 `g≠0`，得到 `λ=−1`。这里符号取决于我们已明确固定的基与 `C` 的规范，因而不是“只差一个单位”的结论。

## 5. 完成后的整格正规形及其环论限制

令 `R=S[[ε]]`。由 `T_b` 的整格 Smith 形，先选 `S` 上的左右可逆基变换，使常数项为 `diag(I_(p−1),0)`；同时可令最后一个源基向量为 `Q_b`，最后一个目标坐标为 `ℓ_b`。

变换后的矩阵分块写成

\[
 \begin{pmatrix}U_\varepsilon&v_\varepsilon\\
 w_\varepsilon&a_\varepsilon\end{pmatrix},
 \qquad U_\varepsilon\equiv I_{p-1}\pmod\varepsilon.
\]

`U_ε` 在 `R` 上可逆。分块消元给出与

\[
 \operatorname{diag}(I_{p-1},s_\varepsilon)
\]

等价的矩阵，其中 `s_ε` 是 Schur 补。行列式恒等式强制

\[
 s_\varepsilon=\varepsilon g(Z)u_\varepsilon,
 \qquad u_\varepsilon\in R^\times,
 \quad u_0=-2.
\]

将最后一个基向量乘以该单位的逆，即得 `diag(I_(p−1),εg)`。

因此

\[
 \operatorname{coker}_R T_{b+\varepsilon}
 \simeq R/(\varepsilon g(Z)).
\]

这一正规形保留了相交的两部分支撑 `ε=0` 与 `g(Z)=0`。只在 `g` 可逆处，最后一个因子才是纯粹的 `ε`。其一阶 Bockstein 在整个 `S` 上不可能是同构。

注意：此证明在 `S[[ε]]` 中使用了 `ε`-进逆矩阵，系数的 `Z` 次数可以随 `ε` 次数增长。不能无证据把结论改写成 `S[ε]` 或 `k[[ε]][Z]` 上的多项式可逆基变换。这是完成环的真实区别，不应省略。

## 6. 不能从这里推出什么

### 6.1 不能推出所有主子式具有同一阶

实际上，本证明给出精确的余子式公式

\[
 (\operatorname{adj}T_b)_{ij}=-(q_b)_i(\ell_b)_j.
\]

个别分量完全可能为零。例如 `c=0` 时 `Q_b=1`，故 `q_b=(1,0,...,0)^T`；除删除第一个基坐标所对应的那个主余子式外，其余所有 `(p−1)` 阶主余子式都为零。即使整体秩为 `p−1`、全体余子式生成单位理想，也不能为每个主子式指定统一非零阶。

### 6.2 不能推出未正规化转移矩阵的 p-adic 估值

本结论在特征 `p` 的参数形变中成立。它只确定 `ε`-adic Smith 数据以及精确的整格 Bockstein。要把它用于原始整系数/混合特征的周期乘积，仍需单独证明：

- 所选 lift、输入输出格及基变换在目标 p-adic 格上整且可逆
- 转移步骤中的标量正规化及其分母已经完整记账
- 周期拼接、删行删列或主子式与此规范核/余核坐标之间的对应
- 不存在 lift 的额外 p 因子或抵消

把 `ε` 的简单零直接译成 raw valuation，或者仅由总行列式推全部子式估值，都没有逻辑依据。

### 6.3 “一条共振”不等于“只剩一个 k 维自由度”

它是一条 `k(Z)` 上的共振。整格 Bockstein 乘以次数 `d` 的 `g(Z)`，其余核是 `d` 维。这一差别恰好是保留 `F_p[Z]` 格而非过早倒置 `g` 的理由。

## 7. 与 Katz 原文的精确关系

已核读原文 Nicholas M. Katz, *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*, Publications Mathématiques de l’IHÉS **39** (1970), 175–232：

- §5, 定义 (5.0.4)，印刷页 190：p-curvature 定义
- 定理 (5.1)（Cartier），印刷页 190–191：零 p-curvature 与 Frobenius pullback/水平截面下降
- 定理 (7.2)，印刷页 200–201，尤其 (7.2.3)：Cartier 逆算子的 `h^(p−1) dh` 公式

官方原文入口：<http://www.numdam.org/item?id=PMIHES_1970__39__175_0>

`P^(-1)T_b=H^(-1)∂H` 在 `Af≠0` 的开集上确为纯规范连接，故 p-curvature 为零，与 §5 完全吻合。不过，Katz 的零 p-curvature 下降定理本身不自动给出此处跨越 `Af=0` 的多项式整格余核，更不直接给出参数 Bockstein 标量 `−2g(Z)`。本报告用闭纤维秩核验补足前一件事，用明确 Cartier 系数抽取完成后一件事。
