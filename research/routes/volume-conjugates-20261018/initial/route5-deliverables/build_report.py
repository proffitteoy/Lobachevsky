"""Build the Chinese Route 5 mathematical report from reviewed local notes."""
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
WORK = ROOT.parent

PREAMBLE = r"""
\documentclass[11pt,a4paper,fleqn]{article}
\usepackage{fontspec}
\setmainfont[Path=fonts/,AutoFakeBold=1.6,AutoFakeSlant=0.15]{NotoSansCJKsc-Regular.otf}
\setsansfont[Path=fonts/,AutoFakeBold=1.6,AutoFakeSlant=0.15]{NotoSansCJKsc-Regular.otf}
\setmonofont[Scale=0.88]{DejaVu Sans Mono}
\XeTeXlinebreaklocale "zh"
\XeTeXlinebreakskip=0pt plus 1pt
\usepackage{amsmath,amssymb,mathtools,mathrsfs}
\usepackage[a4paper,margin=23mm,headheight=18pt,headsep=8mm]{geometry}
\usepackage{booktabs,longtable,array,calc}
\usepackage{xcolor,graphicx,fancyhdr}
\usepackage{hyperref,xurl}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,urlcolor=blue!45!black,
pdftitle={Milnor 猜想 B：线路⑤全共轭分析与同域平方根},unicode=true}
\setlength{\mathindent}{0pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.45em}
\setlength{\emergencystretch}{3em}
\renewcommand{\baselinestretch}{1.14}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small Milnor 猜想 B · 线路⑤}
\fancyhead[R]{\small 2026-10-18}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\setcounter{tocdepth}{1}
\setcounter{secnumdepth}{0}
\renewcommand{\contentsname}{目录}
\begin{document}
\begin{titlepage}
\vspace*{12mm}
{\small 数学研究报告 \quad 基线提交：\texttt{c1415b65b05e3f5e}}\par
\vspace{16mm}
{\LARGE\bfseries Milnor 猜想 B}\par
\vspace{5mm}
{\Large 线路⑤：全共轭分析、同域平方根与相对范数}\par
\vspace{16mm}
{\large 2026 年 10 月 18 日}\par
\vspace{15mm}
\textbf{证明状态}\par
本报告没有完成一般 \(N\) 的 Milnor 猜想 B。
已经完整推导并交叉复核的是：二次幂滤波权的精确 \(2\) 赋值、
同域代数整数平方根、统一共轭误差、增长阶真实高度下界、
一类截断范数证书的失效定理，以及实际差值的相对范数结果式和模素数约束。
这些定理都属于线路⑤本身，不替换原有关系、不依靠数值零关系。
\vspace{9mm}

\textbf{尚未闭合的命题}\par
在固定非零整数方向的体积关系假设下，证明某个合法参数中的
\(\left|N_{L/\mathbb Q}(Y_{n,p}-1)\right|<1\)，
或原辅助数 \(Z_{n,p}-1\) 的对应不等式。
本报告没有把条件性收尾式登记为已经成立的定理。
\vfill
输入仓库：\texttt{proffitteoy/Lobachevsky}\par
锁定提交：\texttt{c1415b65b05e3f5e670587fd0ad5226419b377ad}\par
提交时间：2026-10-18 03:53:09 UTC；提交说明：\texttt{10.18}
\end{titlepage}
\tableofcontents
\clearpage
"""

CORE = r"""
\section{研究结果与逻辑范围}

本次选择体积／圆分乘积路线，直接分析其真实代数整数与全部实共轭。
核心变化有三项。第一，二次幂本原权具有额外的 \(2\) 进整除性，
使原辅助数在同一个实圆分域中成为代数整数的平方，且绝对对数高度减半。
第二，其他共轭的增长可由一个随素数增长的嵌入窗口严格求和，
得到原先统一高度上界没有体现的真实 \(p\log p\) 级正对数质量。
第三，在更强素数同余子列上，真正差值的相对范数可以写成固定基准域中的无分母结果式，
并具有明确的模 \(p\) 约束。

这些是已完成的局部研究结果。全文始终固定同一整数方向 \(q\)；
没有将 \(\Xi_1=0\) 自动传播成 \(\Xi_b=0\)；
所有计算示例使用实际体积值，其非零方向并不模拟零关系。

\begin{longtable}{p{.23\textwidth}p{.40\textwidth}p{.27\textwidth}}
\toprule
结果 & 精确内容 & 范围\\ \midrule
本原权与平方根 & 非中央权被 \(4\) 整除；\(Y\in\mathcal O_L\)、\(Y^2=Z\) & 偶 \(N\)，全部二次幂 \(n\ge2\)\\
统一共轭误差 & \(AR(2b+3)\log(4nNp)\) & 全部 \(1\le b<p,(b,N)=1\)\\
真实高度下界 & 正的 \(Wp\log p\) 级下界 & \(\limsup n/\log p<1/2\)\\
截断证书失效 & \(\log C_{\rm clip}/(Wp\log p)\) 下极限为正 & \(\Xi_1=0,\ n\ge L_0,\ n=o(\log p)\)\\
差值结果式 & \(N_{L/K}(Y_p\mp1)=\operatorname{Res}(\Phi_p,Y_0A\mp B)\) & \(p\equiv1\pmod{2nN}\)\\
签名 & \(Y\) 的正、负共轭各占一半 & \(4\mid N,\ S\) 为奇数\\
最终猜想 & 仍缺实际差值范数的严格小于 \(1\) 上界 & 未证明\\ \bottomrule
\end{longtable}

\section{统一记号、一般分母与已有输入}

记
\[
\begin{aligned}
I_N&=\{1\le a<N/2:\gcd(a,N)=1\},&
\Lambda(\theta)&=-\int_0^\theta\log|2\sin t|\,dt,\\
\Xi_b&=\sum_{a\in I_N}q_a\Lambda(\pi ab/N),&
e_a&=aq_a,\quad S=\sum_a e_a,\quad A=\sum_a a|q_a|.
\end{aligned}
\]
其中 \(q\in\mathbb Z^{I_N}\setminus\{0\}\) 固定。清除有理关系的分母即可达到这一设置。
对奇数 \(N\)，原仓库的有理可逆约化将问题转到 \(2N\)：
相应的带符号置换矩阵 \(P,J\) 给出 \(2(I-2P)^{-1}J\)。
若 \(P^h=I\)，则 \(I-2P\) 可逆，因为
\((I-2P)(I+2P+\cdots+2^{h-1}P^{h-1})=(1-2^h)I\)。
故对全部偶数分母的证明足以覆盖原目标。以下固定偶数 \(N\ge4\)；
没有将只适用于某个偶数分母的结论推广到所有 \(N\)。

取 \(n=2^s\ge2\)、\(t_r=r/(2n)\)。归一化权为
\[
v_k=\int_0^1
\prod_{\substack{0\le h<n\\h\ne k}}
\frac{n^2y^2-h^2}{k^2-h^2}\,dy\quad(0\le k<n).
\]
反向排列 \(v_{n-r}\)，乘以正的最小公分母，再除去共同正因子，得到本原整数权 \(w_r\)。
因此 \(W_n=\sum_r w_r>0\)，且 \(v_{n-r}=w_r/W_n\)。
另记 \(R_n=\sum_r|w_r|\)。

定义实际正弦乘积
\[
\begin{aligned}
P_m(\theta)&=\prod_{k=1}^m 2\sin\frac{(k-\tfrac12)\theta}{m},\\
F_{m,a}(t)&=
\frac{\displaystyle\prod_{k=0}^{m-1}
2\sin\frac{\pi a(k+t)}{Nm}\,
2\sin\frac{\pi a(k+1-t)}{Nm}}{2\sin\pi t},\\
\alpha_m(t)&=\prod_a F_{m,a}(t)^{e_a},&
\Gamma_{n-1,m}&=\prod_{r=1}^n\alpha_m(t_r)^{w_r}.
\end{aligned}
\]
在 \(t=1/2\) 处，\(\alpha_m(1/2)=2^{-S}\prod_aP_m(\pi a/N)^{2e_a}\)。
所有指定嵌入中的正弦因子为正；其他实嵌入的单个位移因子未必为正。

\subsection{原报告中已核对的两个输入}

第一，原报告给出一个依赖 \(N,q\)、独立于采样阶 \(m\) 的阈值 \(L_0\)，以及
\[
\begin{aligned}
\left|\log\Gamma_{n-1,m}+\frac{2NmW_n}{\pi}\Xi_1\right|
&\le \delta_{n,m}:=\frac{32AmR_n}{3n(4m^2)^n},\\
\Xi_1=0,\ n\ge L_0
&\ \Longrightarrow\ \Gamma_{n-1,m}\ne1
\qquad\text{对全部 }m\ge1.
\end{aligned}
\]
非零性不是从误差上界推出的。它来自精确尾和
\(\sum_{\ell\ge n}h_\ell E_\ell\) 中 \(E_\ell<0\) 和充分高阶 \(h_\ell\)
的一致严格符号。附录中的指定嵌入下界使用这一已核对的证明。

第二，取合法奇素数
\[
p>\max I_N,\qquad p\nmid2nN,\qquad p\equiv\pm1\pmod{2n},
\quad L=\mathbb Q(\zeta_{2nNp})^+.
\]
写 \(N=2^e u\)、\(u\) 为奇数，则原有限处公式为
\[
B_2(n,N)=\sum_{r=1}^n w_r2^{v_2(r)-s}
\left[\frac{\mathbf1_{u\mid r}+\mathbf1_{u\mid(2n-r)}}{2^e}-1\right].
\]
取 \(\varepsilon\in\{1,-1\}\) 使 \(\varepsilon S B_2(n,N)\ge0\)，并令
\(Z=\Gamma_{n-1,p}^{\varepsilon}\)。
所有奇有限处赋值为零，所有 \(2\) 上素理想的赋值具有同一方向；
于是 \(Z\in\mathcal O_L\)。
在关系假设与 \(n\ge L_0\) 下，\(Z-1\) 为非零代数整数。
这两条输入的详细原始证明和锁定版本随复算包提供。

\section{新定理一：同域平方根及其完整范数判据}

对所有 \(n=2^s\ge2\)，有
\[
v_2(w_n)=0,\qquad
v_2(w_r)=s+1-v_2(r)\ge2\quad(r<n),\qquad W_n\ \text{为奇数}.
\]
证明的要点是：\(v_0\in1+4\mathbb Z_{(2)}\)，其他 Lagrange 基函数提取
常数 \(C_k\) 后的积分属于 \(1/3+4\mathbb Z_{(2)}\)；
阶乘比的精确 \(2\) 赋值为 \(v_2(k)-s\)。完整逐步证明见附录 A。

由于非中央权均为偶数，中央因子全正，\(Z\) 在所有实嵌入均严格为正。
又因 \(4Np\mid2nNp\)、\(8\mid2nNp\)，中点正弦和 \(\sqrt2\) 已在 \(L\) 中。
令
\[
C_p=(\sqrt2)^{-S}\prod_aP_p(\pi a/N)^{e_a},\qquad
Y=\left(C_p^{w_n}\prod_{r<n}\alpha_p(t_r)^{w_r/2}\right)^\varepsilon .
\]
则 \(Y\in L\)、\(Y^2=Z\)、指定嵌入中 \(Y>0\)。
由 \(T^2-Z\) 的首一性和整数环的整闭性，\(Y\in\mathcal O_L\)。
同一关系假设下，\(Y-1,Y+1\) 均非零，且
\[
\begin{aligned}
h(Y)&=\tfrac12h(Z),&
|Y-1|&\le e^{\delta_{n,p}/2}-1,\\
1\le|N_{L/\mathbb Q}(Y-1)|
&\le (e^{\delta_{n,p}/2}-1)\prod_{\sigma\ne{\rm id}}|\sigma Y-1|.
\end{aligned}
\]
这里没有扩域次数费用。但 \(Y\) 不一定全正，其非中央半权仍为偶数，
故其签名完全来自 \(C_p\)。当 \(4\mid N\) 且 \(S\) 为奇数时，
自同构对应 \(b_0=1+2Np\) 固定 \(\sqrt2\)、将 \(C_p\) 变成 \(-C_p\)，
从而恰有一半实共轭为负。附录 C 给出全部参数的精确签名公式及证明。

\section{新定理二：真实共轭高度及截断证书的限制}

记
\[
\mathscr H_\infty(Z;L)=\sum_\sigma\log^+|\sigma Z|,
\qquad T_q=\sum_{b\in I_N}|\Xi_b|.
\]
已给定的完整 regulator 矩阵非退化性仅推出 \(T_q>0\)；
它没有推出指定坐标 \(\Xi_1\ne0\)。
原稿中的显式奇异值下界还给
\(T_q\ge\pi^2\sqrt3\,\|q\|_2/(20N)\)。

对全部 \(1\le b<p,(b,N)=1\)，直接比较共轭后的两条实际正弦网格与积分，得到
\[
\left|\log|\sigma_b\Gamma_{n-1,p}|+
\frac{2NW_np}{\pi b}\Xi_b\right|
\le AR_n(2b+3)\log(4nNp).
\]
采样点距零点至少 \(1/(2nNp)\)，截断后的对数正弦总变差给出统一费用；
固定分母也已计入。证明没有将内部零点忽略为端点误差。

对任意 \(B<p\) 求和可得
\[
\mathscr H_\infty(Z;L)
\ge\frac{2NW_np}{\pi}
\sum_{\substack{b\le B\\(b,N)=1}}\frac{(-\varepsilon\Xi_b)_+}{b}
-AR_n(B^2+4B)\log(4nNp).
\]
其中周期调和和为 \((T_q/N)\log B+O_{N,q}(1)\)，归一化权又满足
\[
\frac{R_n}{W_n}\le\frac{(2n)^{2n-2}}{(2n-2)!}\le e^{2n}.
\]
令 \(B=\lfloor\sqrt p\,e^{-n}/\log p\rfloor\)。
对任意合法序列 \(p\to\infty\) 且 \(\rho=\limsup n/\log p<1/2\)，有
\[
\boxed{\displaystyle
\liminf\frac{\mathscr H_\infty(Z;L)}{W_np\log p}
\ge\frac{(1-2\rho)T_q}{\pi}>0.}
\]
完整常数核算见附录 B。此结论无条件成立；它是实际高度下界，不能当作
\(\log|N(Z-1)|\) 的下界。

\subsection{二次幂分母的全阶谱补充}

对 \(N=2^e\ge4\)，还完成了不要求 \(n=o(\log p)\) 的谱分析。
令 \(a_0=\min\{a:q_a\ne0\}\)、\(A_0=\operatorname{lcm}_{q_a\ne0}a\)、
\(e_0=a_0q_{a_0}\)、\(M=2nNp\)。
对任意二次幂 \(n\ge2\)，只要合法素数满足 \(p>10a_0NA_0\)，就有
\[
\mathscr H_\infty(Z;L)
\ge\frac{|e_0|\sqrt M}{80\log M}
\left(\sum_{\substack{r<n\\r\ {\rm odd}}}w_r^2\right)^{1/2}
\ge\frac{|e_0|\,n^2\sqrt{Np}}{40\log M}.
\]
完整证明见附录 D。关键是实际弦指数在最大导子原始偶特征上的投影：
为每个奇节点构造同一个 \(p\) 纤维中的两个坐标，
投影后两者之差精确为 \(e_0w_r/2\)。
圆分对数的 Fourier 变换给奇异值 \(\sqrt M|L(1,\chi)|\)；
此处所有相关原始特征均非实，故可使用无条件的
\(|L(1,\chi)|>1/(10\log M)\) 下界。
该外部输入来自 Mossinghoff--Starichkova--Trudgian，
\emph{Explicit lower bounds on \(|L(1,\chi)|\)}，Theorem 1.1，
\url{https://arxiv.org/pdf/2107.09230}。

在关系假设下，合法素数条件给 \(n\le(p+1)/2\)，
所以指定嵌入的收缩仅为 \(O_{N,q}(n\log p)\)。
新下界与这笔费用之比沿任意合法 \(p\to\infty\) 序列趋于无穷。
这仍只比较真实高度与指定嵌入的收缩，未估计其他共轭的小因子。
当 \(N\) 含奇素因子时，还需要额外局部投影；
本定理没有把二次幂分母的谱结论外推到全部偶数 \(N\)。

\subsection{完整的截断证书失效定理}

额外假定 \(\Xi_1=0\)、\(n\ge L_0\)，并定义
\[
C_{\rm clip}=|Z-1|\prod_{\sigma\ne{\rm id}}\max\{1,|\sigma Z-1|\}.
\]
该对象对应保留指定小量、把其他共轭中的所有小于 \(1\) 的因子丢弃的估计。
本次证明：若合法序列满足 \(n=o(\log p)\)，则
\[
\boxed{\displaystyle
\liminf\frac{\log C_{\rm clip}}{W_np\log p}\ge\frac{T_q}{\pi}>0.}
\]

\textbf{证明。}
对 \(x\ne0\)，\(\log^+|e^x-1|\ge x_+-\log2\)。
对指定嵌入还须使用精确等式
\(\log|Z-1|-\log^+Z=\log(1-e^{-|\log Z|})\)；
不能遗漏指定嵌入自身的正高度。令
\(c(t)=-\log(1-e^{-t})\)，\(d=[L:\mathbb Q]\)，于是
\[
\log C_{\rm clip}\ge
\mathscr H_\infty(Z;L)-(d-1)\log2-c(|\log Z|).
\]
原同号尾和给一个依赖 \(N,q\) 的常数 \(D_q>2\)，使
\[
\begin{aligned}
|\log Z|&\ge\frac{p^{1-2n}}{n(2n+1)(2nD_q)^{2n}},\\
c(|\log Z|)&\le(2n-1)\log p+2n\log(2nD_q)+\log(2n(2n+1)).
\end{aligned}
\]
这里可取 \(D_q=3\)（\(S\ne0\)），或 \(D_q=N/a_*+1\)
（\(S=0\)，\(a_*\) 为最大活跃指标）。
该下界使用 \(-E_n\) 的非零有理分母，故对增长的 \(n\) 仍然一致。
最后，\(d=\varphi(2nN)(p-1)/2\le Nnp\)、\(W_n\ge1\)。
在 \(n=o(\log p)\) 下，两个扣除项除以 \(W_np\log p\) 后均趋零。
结合上面的高度定理，结论成立。\(\square\)

本定理只排除所定义的截断估计在上述范围内渐近收尾。
它没有排除真实范数中的其他小因子，也没有排除全部滤波阶数，
更没有证明整条线路⑤不可能成功。

\section{真实范数的精确分解：最后一步究竟要求什么}

令 \(x_\sigma=\log(\sigma Z)\)，由于 \(Z\ne1\)，所有 \(x_\sigma\ne0\)。
逐个实共轭有精确恒等式
\[
\boxed{\displaystyle
\log|N(Z-1)|=\mathscr H_\infty(Z;L)-
\sum_\sigma c(|x_\sigma|),\qquad c(t)=-\log(1-e^{-t}).}
\]
当某个共轭 \(Z\) 很小时，差值 \(Z-1\) 接近 \(-1\)，不产生很小的范数因子。
需要收缩的是接近 \(1\) 的共轭。
因此在 \(n=o(\log p)\) 下，其他接近 \(1\) 的共轭必须共同提供
\(W_np\log p\) 级的收缩；指定嵌入自身仅提供
\(O_{N,q}(n\log p+n\log n)\) 级收缩。

对同域平方根，记 \(s_\sigma=\operatorname{sgn}(\sigma Y)\)、
\(t_\sigma=|x_\sigma|/2\)、\(e(t)=\log(1+e^{-t})\)，则
\[
\begin{aligned}
\log|N(Y-1)|&=\tfrac12\mathscr H_\infty(Z;L)
-\sum_{s_\sigma=+1}c(t_\sigma)+\sum_{s_\sigma=-1}e(t_\sigma),\\
\log|N(Y+1)|&=\tfrac12\mathscr H_\infty(Z;L)
-\sum_{s_\sigma=-1}c(t_\sigma)+\sum_{s_\sigma=+1}e(t_\sigma).
\end{aligned}
\]
两式相加恢复 \(Z-1\) 的恒等式，因为 \(c(t)-e(t)=c(2t)\)。
于是对 \(Y-1\) 收尾的实际负对数条件是
\[
\boxed{\displaystyle
\sum_{s_\sigma=+1}c(t_\sigma)>
\tfrac12\mathscr H_\infty(Z;L)+\sum_{s_\sigma=-1}e(t_\sigma).}
\]
这条不等式本次尚未从 \(\Xi_1=0\) 推出。若将其直接当作引理，
那就仍是条件性证明。

\section{新定理三：固定基准域中的真实差值结果式}

本节取更强子列 \(p\equiv1\pmod{M_0}\)，其中 \(M_0=2nN\)。
令 \(K=\mathbb Q(\zeta_{M_0})^+\)、\(L=\mathbb Q(\zeta_{M_0p})^+\)，
\(\eta=\zeta_{M_0}\)、\(\rho=\zeta_p\)、\(d_0=(1-p)/M_0\)，则
\(\zeta_{M_0p}=\eta\rho^{d_0}\)。

对每个节点，将两条长度 \(p\) 的网格下标
\(\{2nk+r\}\sqcup\{2nk+2n-r\}\) 中的中央下标
\(pr,p(2n-r)\) 按重数删去，得到 \(T'_r\)。原乘积比精确等于
\[
U_{a,r,p}(\rho),\qquad
U_{a,r,p}(X)=\prod_{t\in T'_r}
\left(1-\eta^{at}X^{[d_0at]_p}\right).
\]
相位等于 \(1\)，每个剩余圆分因子为单位，整个比的相对范数为 \(1\)。
中点比对应另一显式多项式
\[
H_{a,p}(X)=
\prod_{\substack{1\le k\le p\\2k-1\ne p}}
\left(1-\eta^{na(2k-1)}X^{[d_0na(2k-1)]_p}\right).
\]
按 \(\varepsilon e_aw_n\) 和非中央指数
\(\varepsilon e_aw_r/2\) 的正负拆成多项式 \(A_{Y,p},B_{Y,p}\)。
令 \(Y_0\) 为同一滤波权在 \(m=1\) 的平方根基准值，则
\[
\begin{aligned}
Y_p&=Y_0\,A_{Y,p}(\rho)/B_{Y,p}(\rho),\\
N_{L/K}(Y_p\mp1)
&=\operatorname{Res}_X\bigl(\Phi_p(X),Y_0A_{Y,p}(X)\mp B_{Y,p}(X)\bigr).
\end{aligned}
\]
这是实际差值的等式。系数在完整基准圆分整数环中写出；
结果式的值因等于实域相对范数而属于 \(\mathcal O_K\)。
分母 \(B_{Y,p}(\rho)\) 为相对范数一的单位，因此没有遗失有限处费用。

设 \(C=(p-1)/N\)。节点评价满足
\[
U_{a,r,p}(1)=
(2-\zeta_{2n}^{ar}-\zeta_{2n}^{-ar})^C,\qquad
H_{a,p}(1)=2^C.
\]
由于 \(\Phi_p(X)\equiv(X-1)^{p-1}\pmod p\)，且 \(p\) 在基准域完全分裂，
得到实际的有符号整数范数约束
\[
p\nmid N_{K/\mathbb Q}(Y_0^N-1)
\ \Longrightarrow\
N_{L/\mathbb Q}(Y_p-1)\equiv N_{L/\mathbb Q}(Y_p+1)\equiv1\pmod p.
\]
推导中 \(Y_0V^C=\pm1\) 的两种符号在取 \(N\) 次方后都变成 \(1\)，
此处确实使用 \(N\) 为偶数。
又 \(Y_0^N=Z_0^{N/2}\)，排除整数可以直接由原基准数计算。
\textbf{只有固定 \(n,q\) 时，排除集合才是有限且固定的。}
全部相位、次数和模素数论证见附录 C。

\section{一个精确对照：新增抽象条件仍允许范数为一}

以下族不属于实际 \(\Gamma\) 构造，只用于检验某种逻辑推断是否有效。
取 \(r=2^k\ge2\)，令
\[
Y_r=\sqrt{r^2+r}-\sqrt{r^2-r},\qquad
Z_r=Y_r^2=2r\bigl(r-\sqrt{r^2-1}\bigr).
\]
两个被开方整数分别位于相邻平方数之间；其乘积的平方类为 \(r^2-1\)，
也非平方，因此相应实双二次域次数为 \(4\)。
四个共轭直接给出最小多项式
\[
f_r(X)=X^4-4r^2X^2+4r^2.
\]
故 \(Y_r\) 为代数整数，\(Z_r\) 全正，
\[
N(Y_r-1)=f_r(1)=1,\qquad N(Y_r+1)=f_r(-1)=1,\qquad N(Z_r-1)=1.
\]
指定嵌入中 \(Z_r-1\sim1/(4r^2)\to0\)。
而 \(r-\sqrt{r^2-1}\) 是单位，\(Z_r=2r\) 乘该单位；
因此所有非零有限处仅在 \(2\)，在 \(2\) 上的归一化赋值也一致。
这些范数当然同时满足模任意素数同余于 \(1\)。
所以同域平方根、全正 \(Z\)、统一的 \(2\) 处整性、
指定嵌入小量和上述范数同余合起来仍不能直接推出矛盾。
要完成线路⑤，必须进一步使用实际滤波乘积的结构。

\section{复核、数值边界与文献接口}

本报告中的全参数定理依据所列数学证明；计算承担独立实现核对。
精确程序在有理圆分商环中检查 \(Y^2=Z\)、全部实共轭与最小多项式。
第一组实际参数 \((N,n,p,q)=(4,2,3,(1))\) 得
\[
[L:\mathbb Q]=[\mathbb Q(Y):\mathbb Q]=8,\quad
N(Y-1)=-34847,\quad N(Y+1)=97.
\]
这既验证实际范数分解，也说明不能统一主张 \(Y\) 属于真子域，
或对可能变号的 \(Y\) 套用 \(|N(Y+1)|\ge2^{[L:\mathbb Q]}\)。
第二组 \((6,2,5,(1))\) 在次数 \(16\) 的实域中也有完整次数。

另有七组全部实共轭的 \(100\) 位浮点诊断，用独立的二重对数体积计算核对
主嵌入误差、统一共轭常数、有限处范数公式与平方根的两个实际范数。
最大已测共轭误差／理论界约 \(0.003730\)，
最大主嵌入误差／理论界约 \(0.002142\)。
这些不是区间证明，不用于认证零关系。
极小收缩量使用 \(-\log(1-\exp(-t))\) 的稳定分支计算，
避免将极小正数误报为精确零。原第一版记录另行保留。

CRT 验证程序使用整数剩余类、根阶与有理多项式运算，
核对网格中央删项、相位、相对范数一和 \(X=1\) 评价；
签名程序的九组参数共覆盖 \(3512\) 个实嵌入。
全阶谱补充还用三组整数／有理投影核对了系数、选点互异和平方范数下界。
源代码、依赖版本、原始 JSON 和运行说明均在复算包中。

关于结构性捷径，Neumann--Yang 的原始论述将该猜想写为
圆分 Bloch 群上单个体积映射的单射性；完整 regulator 的格性质并没有自动给出这一单坐标性质。
Calegari--Garoufalidis--Zagier 的单位模幂映射在良好模数下单射，
其 Nahm 应用还使用真实模变换来约束渐近系数。
本路线的一个实嵌入趋于 \(1\) 未提供这种模幂类消失，
所以本报告没有把这些文献定理直接移植成最终桥梁。

\section{最终证明状态与下一条必须证明的命题}

本次得到的最强新辅助数是同一实域中的整数 \(Y_{n,p}\)，
最直接的最终对象是其无分母差值结果式。
如果能从每个固定 \(q\ne0\) 的假设 \(\Xi_1=0\)，
推出某个合法且达到非零阈值的参数满足
\[
\left|
N_{K/\mathbb Q}
\operatorname{Res}_X(\Phi_p,Y_0A_{Y,p}-B_{Y,p})
\right|<1,
\]
那么该数已是非零整数，矛盾立即成立；再用有理可逆约化即可覆盖一般 \(N\)。
本报告尚未证明这一严格上界。
较大 \(n/\log p\) 的参数范围也不能由窗口高度定理直接排除。
因此目前能够登记的是这些已证新定理、适用范围与精确验证，
不能登记一般猜想已经完成。

\section{来源}

\begin{enumerate}
\item Lobachevsky，固定提交
\texttt{c1415b65b05e3f5e670587fd0ad5226419b377ad}：
\href{https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/volume-transforms-20261013/REPORT_ZH.md}{体积变换路线原报告}，
\href{https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md}{一般 regulator 原报告}，
以及 \texttt{proof/MAIN.md} 的有理约化。原文件的锁定副本随附件提供。
\item Walter D. Neumann and Jun Yang，
\emph{Rationality problems for K-theory and Chern--Simons invariants of hyperbolic 3-manifolds}，
作者修订稿，§4。
\url{https://www.math.columbia.edu/department/neumann/preprints/cs2.pdf}
\item Frank Calegari, Stavros Garoufalidis and Don Zagier，
\emph{Bloch groups, algebraic K-theory, units, and Nahm's conjecture}，
作者站 43 页版本，Theorems 1.2, 7.5。
\url{https://people.mpim-bonn.mpg.de/zagier/files/preprints/bloch-groups-and-units.pdf}
\end{enumerate}
"""

APPENDICES = [
    ("A", "二次幂权、全正性与同域平方根的完整证明",
     WORK / "route5-audit/DYADIC_SQUARE_ROOT_ZH.md"),
    ("B", "统一共轭误差与增长阶高度的完整证明",
     WORK / "route5-regulator-height-lower-bound.md"),
    ("C", "实际差值结果式、模素数约束与签名的完整证明",
     WORK / "route5-conjugates/CRT_RELATIVE_RESULTANT_ZH.md"),
    ("D", "二次幂分母的全阶谱高度下界",
     WORK / "route5-spectral-height-dyadic-N.md"),
]


def convert_note(path):
    source = path.read_text()
    source = re.sub(r"(?m)^# .*\n", "", source, count=1)
    source = source.replace("Neumann–Yang，1995", "Neumann–Yang，作者修订稿")
    source = source.replace("route5-research/all_embeddings.py", "all_embeddings.py")
    for old, new in [("有显示控制", "有显式控制"), ("显示不等式", "显式不等式"),
                     ("显示有限界", "显式有限界")]:
        source = source.replace(old, new)
    source = re.sub(r"来源基线：.*?本文仅在指定隔离目录保存；未修改来源仓库。",
                    "来源基线：锁定提交中的体积变换路线原报告，尤其 §§3.2–3.3、4.4–4.5。", source)
    result = subprocess.run(
        ["pandoc", "-f", "markdown+tex_math_dollars+tex_math_single_backslash",
         "-t", "latex", "--top-level-division=section"],
        input=source, text=True, capture_output=True, check=True)
    fragment = result.stdout
    for char, latex in [("ℓ", r"\ensuremath{\ell}"),
                        ("∤", r"\ensuremath{\nmid}"),
                        ("≫", r"\ensuremath{\gg}")]:
        fragment = fragment.replace(char, latex)
    return fragment


def main():
    parts = [PREAMBLE, CORE]
    for label, title, source in APPENDICES:
        fragment = convert_note(source)
        (ROOT / ("appendix_" + label.lower() + ".tex")).write_text(fragment)
        parts.append(r"\clearpage\section{附录 " + label + "：" + title + "}\n")
        parts.append(r"\input{appendix_" + label.lower() + ".tex}\n")
    parts.append(r"\end{document}" + "\n")
    tex = ROOT / "route5_full_conjugate_report.tex"
    tex.write_text("\n".join(parts))
    for _ in range(2):
        proc = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
             "-jobname=route5_full_conjugate_report", tex.name],
            cwd=ROOT, text=True, capture_output=True)
        (ROOT / "build-stdout.txt").write_text(proc.stdout + "\n" + proc.stderr)
        if proc.returncode:
            print((proc.stdout + "\n" + proc.stderr)[-8000:])
            raise SystemExit(proc.returncode)
    print(ROOT / "route5_full_conjugate_report.pdf")


if __name__ == "__main__":
    main()
