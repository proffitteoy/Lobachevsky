# N=12：无逆矩阵的等价度量与固定维数递推

日期：2026-09-24。基线：`proffitteoy/Lobachevsky@9a95fea7ecbd854b19ec5f6fa97b6d69e9b812da`（`#009`）。本轮实际重新读取远程 `main` 的引用，仍为该版本；没有修改远程仓库。

**完成性状态：N=12 未证明。** 本文补出了第二路线中一个此前缺失的结构环节：用一个与原度量一致等价、无需矩阵求逆的单调 Gram 度量，获得显式的固定维数有理递推。没有证明该度量的整数第一最小值无界。后者仍与目标无理性等价，不能把换用新度量、得到递推或有限验证计作其证明。

本文的“证明”指下文给出推导，不表示完成独立同行审稿，不作首创性声明。

## 1. 固定对象与输入

沿用上一份 `N12_ROUTE2_STRUCTURAL_RESULTS_2026-09-24.md` 中的对象，置
$\tau=2-\sqrt3$、$\sigma=\tau^{-1}$、$\mu(t)=1-4t+t^2$，以及

$$
F(x)=\sum_{k\ge1}\frac{x^k}{k^3\binom{2k}{k}^2\binom{3k}{k}},\qquad
X_1(t)=12(t^3-t),\qquad X_2(t)=27t^3(t^2+2t-1).
$$

令 $\delta(t)=(t^{-1}-t)/2$。两个函数为

$$
H_1=[(7+3\delta)\theta_x-(2+\delta)]F(X_1),\qquad
H_2=[(81+51\delta)\theta_x-(27+16\delta)]F(X_2),
$$

其中 $\theta_x=x\,d/dx$ 在拉回前作用于 $F$。记 $s=(S_1,S_2)^T=(H_1(\tau),H_2(\tau))^T$，以及
$f_{i,n}=[t^n](H_i/\mu)$。目标保持为 $S_1/S_2\notin\mathbb Q$。原特殊值约化来自 Sun–Zhou, arXiv:2506.01865v3, Theorem 1.2(b)，(1.17)–(1.18)。

原 Type-I 约束是
$P_0=\mu U_0$、$P_1=a+\mu U_1$、$P_2=b+\mu U_2$，三个 $U_i$ 次数不超过 $d-2$，且 $P_0+P_1H_1+P_2H_2=O(t^d)$。辅助权重为 $6,246,92502$，目标权重为
$D=\operatorname{diag}(41^2,15417^2)$。继续允许有理辅助系数先清分母，再按目标公因子归一化；最终目标 $q=(a,b)^T$ 是整数。

上一轮得到 $G_d=D+\mathsf F_d^TB_d^{-1}\mathsf F_d$，其中 $\mathsf F_d$ 的第 $n$ 行是 $(f_{1,n},f_{2,n})$，以及
$\delta_0I\preceq B_d\preceq I/12$，$\delta_0=3481/8975304$。单调伴随度量是 $\widehat G_d=D+\mathsf F_d^TQ_d^{-1}\mathsf F_d$。

## 2. 无逆矩阵的一致等价度量

定义

$$
A_d=D+12\mathsf F_d^T\mathsf F_d
=D+12\sum_{n=0}^{d-1}
\begin{pmatrix}f_{1,n}^2&f_{1,n}f_{2,n}\\f_{1,n}f_{2,n}&f_{2,n}^2\end{pmatrix}.
\tag{2.1}
$$

**定理 2.1。** 对每个 $d\ge2$，有

$$
A_d\preceq\widehat G_d\preceq3A_d,\qquad
A_d\preceq G_d\preceq\kappa A_d,\qquad
\kappa=\frac{8975304}{41772}<215.
\tag{2.2}
$$

并且 $A_{d+1}-A_d=12(f_{1,d},f_{2,d})^T(f_{1,d},f_{2,d})\succeq0$。

**证明。** 原 $Q_d$ 是三个归一化卷积矩阵的 Gram 和。其中 $H_0=1$ 的贡献恰为 $I/36$，另外两项半正定；三个乘子的范数分别不超过 $1/6$。因此
$I/36\preceq Q_d\preceq I/12$，进而 $12I\preceq Q_d^{-1}\preceq36I$。代入 $\widehat G_d$ 得到第一组不等式。

同理由 $\delta_0I\preceq B_d\preceq I/12$ 得
$12I\preceq B_d^{-1}\preceq\delta_0^{-1}I$。因为 $\kappa=1/(12\delta_0)>1$，第二组不等式成立。单调更新直接由定义相减得到。证毕。

这一步不要求给原 $G_d$ 的大整数分母作进一步约消，也没有假定它的逆矩阵或 Schur 残差序列是 holonomic。改用 $A_d$ 时，一致等价常数与阶数、目标向量都无关。

## 3. 直接构造合法 Type-I 提升

这一步使新度量不止是抽象比较。固定整数目标 $q=(a,b)$，令
$y_n=af_{1,n}+bf_{2,n}$，$T=\sum_{n=0}^{d-2}y_nt^n$，$z=(12/59)y_{d-1}$。取

$$
U_0=-T+zt^{d-2},\qquad U_1=zt^{d-2},\qquad U_2=0.
\tag{3.1}
$$

因为 $H_1(0)=-1$、$H_1'(0)=-59/12$，
$(aH_1+bH_2)/\mu-T+zt^{d-2}(1+H_1)=O(t^d)$，所以这确实是原约束的提升。

记该提升的完整加权平方成本为 $E_d(q)$。由显式右逆的估计有

$$
q^TA_dq\le q^TG_dq\le E_d(q)\le\kappa q^TA_dq.
\tag{3.2}
$$

具体地，$36\|U_0\|_2^2+246^2\|U_1\|_2^2\le\delta_0^{-1}\sum_{n<d}y_n^2$。这是上一轮右逆估计的直接代入；它也在本轮所有保存目标上以有理算术逐项复核。

设 $g$ 是这些辅助系数的分母最小公倍数。对本原整数 $q$，$(gU_0,gU_1,gU_2,gq)$ 是整数核向量，目标两坐标的 gcd 恰为 $g$。清分母不会引入未登记的归一化损失。

原 Hardy 取值估计给出
$|aS_1+bS_2|^2\le 5\tau^{2d}E_d(q)/(1-\tau^2)$。因此 $A_d$ 的 Gauss 基能直接输出两个合法整数目标及各自的有理认证平方上界，无须恢复原 $G_d$ 的最小能量提升。

## 4. 新度量的精确近秩一主项

令 $\rho=21/20$。沿用已经证明的极点分离

$$
f_{i,n}=\frac{S_i\sigma^{n+1}}{2\sqrt3}+e_{i,n},\qquad
|e_{i,n}|\le 200000\rho^{-n}.
\tag{4.1}
$$

记 $r_d=(\sigma^{n+1}/(2\sqrt3))_{n<d}$，$\mathsf E_d=(e_{i,n})$。则 $\mathsf F_d=r_ds^T+\mathsf E_d$。定义

$$
c_d=12r_d^Tr_d=\frac{\sigma^{2d}-1}{1-\tau^2},\quad
b_d=12\mathsf E_d^Tr_d,\quad
\epsilon_d=b_d/c_d,\quad
R_d=D+12\mathsf E_d^T\mathsf E_d-b_db_d^T/c_d.
$$

**定理 4.1。** 有

$$
A_d=c_d(s+\epsilon_d)(s+\epsilon_d)^T+R_d,
\quad \epsilon_d=O((\tau/\rho)^d),
\quad R_d=R_\infty+O(\rho^{-2d}),
\tag{4.2}
$$

其中 $R_\infty=D+12\mathsf E_\infty^T\mathsf E_\infty\succ0$，且 $D\preceq R_d\preceq CI$。特别地，

$$
\tau^{2d}A_d\longrightarrow\frac{ss^T}{1-\tau^2},\qquad
\tau^{2d}\det A_d\longrightarrow
\frac{s^T\operatorname{adj}(R_\infty)s}{1-\tau^2}>0.
\tag{4.3}
$$

**证明。** 完成平方给出精确分解；减去沿 $r_d$ 的正交投影后的 Gram 矩阵半正定，故 $R_d\succeq D$。又 $\|\mathsf E_d\|$ 一致有界。几何级数给
$\|b_d\|=O((\sigma/\rho)^d)$，而 $c_d\asymp\sigma^{2d}$，故得到 $\epsilon_d$ 的界；$b_db_d^T/c_d=O(\rho^{-2d})$。误差系数的平方和尾项也是 $O(\rho^{-2d})$，于是余矩阵收敛。最后使用二维秩一行列式公式。证毕。

与原 $G_d$ 的 Toeplitz 谱因子常数不同，这里主系数 $c_d$ 是显式几何和。该改进依然没有排除极限向量 $s$ 的有理斜率。

## 5. 母方程与有限记忆的系数递推

由定义系数比可直接证明

$$
(108-x)\theta_x^3F-162\theta_x^2F+78\theta_xF-12F=x.
\tag{5.1}
$$

证明方法是逐个比较 $x^k$ 系数。$k=1$ 给右端 $x$；$k\ge2$ 等价于已给出的 $a_k/a_{k-1}$。因此这里没有从有限样本猜测母方程。

分别写 $X_i=t^{\nu_i}Y_i$，其中
$(\nu_1,Y_1)=(1,12(t^2-1))$、$(\nu_2,Y_2)=(3,27(t^2+2t-1))$。定义
$V_i=(F(X_i),\theta_xF(X_i),\theta_x^2F(X_i))^T$，以及
$p_i=Y_i(108-X_i)$、$q_i=\nu_iY_i+tY_i'$。链式法则给出

$$
p_i(t)\theta_tV_i=N_i(t)V_i+b_i(t),\quad
N_i=q_i\begin{pmatrix}0&108-X_i&0\\0&0&108-X_i\\12&-78&162\end{pmatrix},\quad
b_i=\begin{pmatrix}0\\0\\q_iX_i\end{pmatrix}.
\tag{5.2}
$$

这些都是显式整系数多项式；其最大次数分别为 $L_1=5$、$L_2=7$。写 $v_{i,n}=[t^n]V_i$，则

$$
(np_{i,0}I-N_{i,0})v_{i,n}
=b_{i,n}+\sum_{j=1}^{L_i}
\bigl[N_{i,j}-(n-j)p_{i,j}I\bigr]v_{i,n-j}.
\tag{5.3}
$$

负指标取零。系数矩阵的可能奇异指标为
$\nu_i/3,\nu_i/2,2\nu_i/3$。对第一个拉回，在所有整数 $n\ge1$ 可逆；第二个拉回的 $n=1,2$ 按 $F(X_2)=O(t^3)$ 取零，从 $n=3$ 起可逆。$n=0$ 的零值也直接满足方程。故 (5.3) 与这些初值完整确定两组有理系数。

若 $(A,B,C,D)$ 分别为 $(7,2,3,1)$、$(81,27,51,16)$，则

$$
h_{i,n}=A v_{i,n}^{(1)}-B v_{i,n}^{(0)}
+\frac C2(v_{i,n+1}^{(1)}-v_{i,n-1}^{(1)})
-\frac D2(v_{i,n+1}^{(0)}-v_{i,n-1}^{(0)}),
\quad f_{i,n}=h_{i,n}+4f_{i,n-1}-f_{i,n-2}.
\tag{5.4}
$$

这些式子只使用有理运算，不使用 $S_i$ 的数值、连分数或 LLL。

## 6. 固定维数闭合：40 维状态，823 维线性 Gram 系统

对 $n\ge7$，取状态

$$
x_n=\bigl(
V_{1,n+1},\ldots,V_{1,n-3};
V_{2,n+1},\ldots,V_{2,n-5};
f_{1,n},f_{1,n-1},f_{2,n},f_{2,n-1}
\bigr)^T\in\mathbb Q^{40}.
\tag{6.1}
$$

前两组分别含 5 个、7 个三维向量，因此总维数为 $15+21+4=40$。

**定理 6.1。** 存在由 (5.3)–(5.4) 显式给定的 $T(n)\in\operatorname{Mat}_{40}(\mathbb Q(n))$，使 $x_{n+1}=T(n)x_n$ 对每个 $n\ge7$ 成立。所有这些整数指标处的分母都非零。

**证明。** 用 (5.3) 计算 $V_{i,n+2}$，所需历史正好是状态中的 $L_i$ 个三维向量。此时 $n+2>7$，两个多项式强迫项都已消失，故该更新是齐次线性的。平移其余历史，再由 (5.4) 计算 $h_{i,n+1}$、$f_{i,n+1}$。三阶矩阵逆的元素是 $n$ 的有理函数，因此构造得到 $T(n)$。可逆性由上一节已经验证。证毕。

取 $x_nx_n^T$ 的 820 个独立坐标，其更新由 $T(n)$ 的对称平方表示给出。附加 $A_{n+1}$ 的 3 个独立矩阵元，下一步只需加上 $12(f_{1,n+1},f_{2,n+1})^T(f_{1,n+1},f_{2,n+1})$。因此总共得到 **823 维齐次线性有理递推**。这给出了维数上界，没有证明它最小。

实际代码提供了 40 维状态的直接更新算法；823 维系统由上述对称平方与累积三个坐标显式构造。没有把未生成的完整 823×823 矩阵文件登记为计算产物。

**适用范围。** 固定维数闭合在此属于新度量 $A_d$。本文没有证明原 $G_d$、$\widehat G_d$ 或 $\nu_d$ 满足同一个固定维数递推。上一轮关于原序列低阶模板的排除与本定理不矛盾。

## 7. 独立的标量微分方程检查

另用有理函数域 $\mathbb Q(t)$ 上的循环向量消元，分别求得两个 $f_i(t)=H_i(t)/\mu(t)$ 的四阶标量算子
$\sum_{j=0}^4p_{i,j}(t)\theta_t^j$，其中 $p_{i,j}\in\mathbb Z[t]$。

运算方法：对 $(F(X_i),\theta_xF(X_i),\theta_x^2F(X_i),1)^T$ 写一阶有理系统，从 $f_i$ 的行向量开始迭代 $r\mapsto t r'+rM_i$，得到五个行向量。用精确线性消元求关系，清有理函数分母并取本原多项式内容。五行关系在 $\mathbb Q(t)^4$ 中精确为零。

输出的系数多项式最大次数为 35、40，全部整数系数保存在 `results/scalar_ode_f1.json`、`results/scalar_ode_f2.json`。还逐项验证了各算子对独立生成的前 82 个系数的作用为零。这里只声称“一个四阶消去算子”，不声称微分阶数或多项式次数最小。

该辅助计算需要 SymPy；核心证书验证不需要 SymPy。

## 8. 与目标无理性的精确接口，以及没有完成的一步

令 $a_d^{\min}=\min_{q\in\mathbb Z^2\setminus\{0\}}q^TA_dq$。它单调不减。由 (2.2)，它与原来 $m_d$ 在常数因子内等价。

对 $A_d$ 的 Gauss 基记长度为 $\ell_1\le\ell_2$。二维 Gauss 约化给出的夹角下界和 (4.3) 一起给出
$\ell_1\ell_2\asymp\sigma^d$，从而
$\tau^d\ell_2\asymp1/\sqrt{a_d^{\min}}$。再由 (3.2) 与 Hardy 界，若 $a_d^{\min}\to\infty$，两组合法整数形式的可认证上界共同趋零，完成原反证。

然而如下等价性必须明确：

$$
a_d^{\min}\longrightarrow\infty
\quad\Longleftrightarrow\quad
s^Tq\ne0\quad(0\ne q\in\mathbb Z^2)
\quad\Longleftrightarrow\quad
S_1/S_2\notin\mathbb Q.
\tag{8.1}
$$

**证明。** 如果固定 $q$ 的真实形式非零，由 (4.1) 知 $q^TA_dq$ 指数趋于无穷。若每个非零整数向量都如此，而整数最小值保持有界，则 $A_d\succeq D\succeq41^2I$ 把相应最小向量限制在一个固定有限集中，矛盾。

反之，如存在非零整数 $q_*$ 满足 $s^Tq_*=0$，则
$af_{1,n}+bf_{2,n}=ae_{1,n}+be_{2,n}=O(\rho^{-n})$，所以 $q_*^TA_dq_*$ 收敛到有限值，最小值不能无界。证毕。

因此，有限维递推解决了“用多少状态描述原始系数与 Gram 更新”的问题，却没有解决“指定有理初值平面是否包含一个消去主增长模态的有理方向”的问题。Poincaré 型增长率分析可以分离增长模态和衰减模态；本文没有从中得到该稳定方向与整数格的所需算术不相交性。

## 9. 本轮对闭合捷径的检查

### 9.1 有理目标的精确负对照

上一轮的多项式对照为
$\widetilde H_1=-1-59t/12$，
$\widetilde H_2=2\widetilde H_1+\mu(2+107t/6)$。
它满足相同的零点低阶结构和安全解析界，也是 holonomic 的；在 $\tau$ 处却有 $\widetilde S_2=2\widetilde S_1$。

对 $q=(2,-1)$，其强迫函数恰为 $-2-107t/6$。因此新度量在这个非零整数方向上的能量，对于每个 $d\ge2$ 都恰为

$$
4\cdot41^2+15417^2+12\left(4+\frac{107^2}{36}\right)
=\frac{713083432}{3}.
\tag{9.1}
$$

本轮独立生成 82 项系数并核对了这一恒等式。该对照没有反驳指定 N=12 对象；它反驳的是把单调 Gram 结构、有限维递推或可认证有限下降本身当作无限逃逸证明的做法。

### 9.2 直接调用现成特殊值定理

本轮实际读取 David–Hirata-Kohno–Kawashima, arXiv:2511.06534v2（2026-07-03）的条件 (1) 与 Theorem 2.3。该表示要求上参数不为严格正整数，而母函数的直接表示是
$F(x)=\frac{x}{12}{}_4F_3(1,1,1,1;3/2,4/3,5/3;x/108)$。因此原表示不满足该条件；本文没有借此定理闭合，也没有证明其他变换均不可行。

还读取 Gun–Kandhil–Philippon, arXiv:2212.00366v1 的 Theorems 1–4。它们关于固定整数点、不同互素模数的独立性结论针对相容奇偶性：偶整数点配偶特征，或奇整数点配奇特征。这里是整数点 2 与两个奇特征，不能套用这些结论。该检查没有提供新的目标值下界。

## 10. 实际复核范围

本轮保存的是 $d=2,\ldots,40$ 的 39 个 $A_d$，没有继续扩大高阶 LLL，也没有把更高阶搜索作为无限阶论证。

独立验证器从二项式分母和多项式幂生成 $H_i$，再用 $1/\mu$ 系数的有限二项式求和生成 $f_i$。它没有用第 5 节的微分系数递推来产生这些对照值。实际通过：

- 164 个 $H_i$ 系数、164 个 $f_i$ 系数与递推生成结果一致；74 次 40 维状态更新一致。
- 两个标量微分算子共 164 项独立系数检查为零。
- 39 个新 Gram 矩阵与直接系数平方和一致；39 组 Gauss 条件、39 次最小值单调性检查通过。
- 39 阶上 $A_d\preceq\widehat G_d\preceq3A_d$ 与 $A_d\preceq G_d\preceq\kappa A_d$ 均以有理 2×2 半正定检查通过。所用原度量来自上一轮包，来源哈希保存在输入文件中。
- 78 个直接提升、1638 个原 Taylor 消失条件、整数化及目标 gcd 检查通过；每个候选的完整平方成本及 Hardy 上界已经保存。
- 有理目标对照的固定方向和全部 82 个强迫系数精确一致。

验证器没有将任何有限形式的浮点值作为构造输入，也没有从这些有限结果推出 $a_d^{\min}\to\infty$。本轮未登记新的无限实际非零且趋零形式族。

## 11. 交付与状态

核心重算命令：

```bash
python scripts/forcing_system.py --degree 40 --output results/forcing_gram.json
python scripts/verify_continuation.py
```

可选符号消元重算：

```bash
python scripts/derive_scalar_ode.py 1
python scripts/derive_scalar_ode.py 2
```

核心命令仅需 Python 标准库。可选命令需要 SymPy。不要使用 `python -O`，因为断言属于验证的一部分。

已完成：无逆矩阵的一致等价度量、直接合法提升、其定量秩一渐近、显式有限记忆系数递推与固定维数状态、标量消去算子及独立有限验证。

未完成：指定度量的整数最小值无界；同一无限子列的两组独立整数形式共同趋零；同一新族的无限实际非零与趋零联合定理。因此没有 N=12 的完整证明，状态文件中 `N12_proved` 保持 `false`。
