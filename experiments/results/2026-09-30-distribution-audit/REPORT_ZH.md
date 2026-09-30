# 奇二阶分布模的独立复核与精确约化算法

日期：2026-09-30。基准提交：`a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f`。

## 结论与已有工作的关系

**主猜想没有被证明。** 本文独立复核了历史稿 `history/submissions/2026-09-24/GLOBAL_CYCLOTOMIC_RESULTS_ZH.md` §§1–2：其中形式模块的生成性、独立性及跨分母单射性正确，未偷偷假设指定标量求值的单射性。本结论是历史证明的审定和算法化，不是新的数学突破。

当前 `docs/problem.md` §3 的“尚未在仓库内写出 A/B 等价和包含关系的完整证明”已过时。建议替换为：历史稿 §§1–2 已给出有限及全局形式模证明；其直接推论是 A⇔B 及 N|M 时 V_N⊆V_M；这些形式结论不证明 A 或 B。

本文补齐推论的量词与可运行的纯有理算法。没有修改远程仓库。

## 1. 有限形式空间与本原生成性

用 `[t]` 表示 t∈(1/N)Z/Z 的形式符号。令 D_N 为这些符号的 Q 向量空间模去奇性 `[−t]=−[t]` 及关系

`[p t] = p Σ_{j=0}^{p−1}[t+j/p]`，

其中 p 为 N 的素因子，t∈(1/N)Z/Z。设 I_N={a:0<a<N/2, gcd(a,N)=1}。N=1,2 时 D_N=0。

若 d|N、gcd(a,d)=1 且 pd|N：

- p|d 时，`[a/d]=p Σ_j[(a+jd)/(pd)]`，右侧全部具有精确分母 pd
- p∤d 时，唯一一个非本原提升约分为 `[p⁻¹a/d]`，故

\[
[a/d]-p[p^{-1}a/d]
=p\sum_{\substack{0\le j<p\\p\nmid a+jd}}[(a+jd)/(pd)]. \tag{1}
\]

令 T_p 将分子 a 换为 p⁻¹a mod d，其阶 ℓ 有限。由于 p≥2，

\[
(I-pT_p)^{-1}=\frac{\sum_{k=0}^{\ell-1}p^kT_p^k}{1-p^\ell}\in\operatorname{End}_{\mathbb Q}.
\]

因此沿任意素因子链 d→pd→…→N，可将所有符号约化到 `[a/N]`、a∈I_N。此处是有理矩阵，不涉及代数系数转换。

## 2. 为什么形式本原符号没有额外关系

令 F(x)=Λ(πx)，并定义 M_N=(F(ab/N))_{a,b∈I_N}。每个 b-求值尊重 D_N 的所有关系，因为 gcd(b,N)=1 会置换 p 个提升。只需证明 M_N 可逆。

以下细化历史稿对非本原特征的处理。设 χ 是模 N 的奇 Dirichlet 特征，χ* 为导子 f 的本原诱导特征。定义

\[
T_L=\sum_{a\bmod L}\chi^*(a)\operatorname{Li}_2(\zeta_L^a),\qquad f\mid L.
\]

分组 a=b+kf，利用绝对收敛的二重对数分布关系，得到 T_L=(f/L)T_f。对 N 的单位条件用容斥；χ* 已使所有与 f 不互素的项为零，只需排除 p|N、p∤f。对其中 d 的整除条件，令 a=db，得到 χ*(d)T_(N/d)。所以

\[
\sum_{a\in(\mathbb Z/N)^\times}\chi(a)\operatorname{Li}_2(\zeta_N^a)
=\frac fN T_f\prod_{p\mid N,\ p\nmid f}(1-p\chi^*(p)). \tag{2}
\]

有限 Fourier–Gauss 恒等式给出 T_f=τ(χ*)L(2,\barχ*)。为避免隐含非零性假设：当 gcd(n,f)=1 时，Gauss 和变量替换给出 Fourier 系数 \barχ*(n)τ；当 gcd(n,f)>1 时，本原性保证 χ* 在约化到较小模数的单位核上非平凡，而该核保持相应加性特征不变，故 Fourier 系数为零。有限 Parseval 遂给 |τ|²=f。另一方面 L(2,\barχ*) 的 Euler 乘积绝对收敛且非零。所有额外因子满足 |pχ*(p)|=p>1，亦非零。

由 F(x)=(Li₂(e^{2πix})−Li₂(e^{−2πix}))/(4i) 及 χ 的奇性，

\[
S_\chi:=\sum_{a\in(\mathbb Z/N)^\times}\chi(a)F(a/N)
=\frac f{2iN}\tau(\chi^*)L(2,\bar\chi^*)
\prod_{p\mid N,\ p\nmid f}(1-p\chi^*(p))\ne0. \tag{3}
\]

奇特征在 I_N 上的向量组成 C^r 的基，r=φ(N)/2。变元 a↦ab 给 M_Nχ=(S_χ/2)\barχ；因此 M_N 可逆。这说明本原形式符号在 D_N 中独立，故 dim_Q D_N=φ(N)/2。

**这里没有让 Galois 自同构作用于实周期，也没有把可逆的多行求值矩阵当成单行求值在 Q 上单射。** 它只是用多个已知满足关系的线性泛函检测形式符号。

## 3. 跨层单射与全局关系

若 N|M，则单位群约化 `(Z/M)^×→(Z/N)^×` 满射。证明：对 N 的素因子，给定单位剩余类的任意提升仍非零；对 M 中不整除 N 的素因子，附加非零剩余条件，再用中国剩余定理。

于是模 M 的单位扭曲求值限制到模 N 后，包含 M_N 的所有行。若 D_N 的元素在 D_M 中为零，这些行全为零；M_N 可逆迫使元素为零。所以 D_N→D_M 单射。

全局关系中的每个线性组合仅使用有限个符号及分布参数，可取共同分母 M 包含它们的全部提升。复合正整数分布关系可逐素数迭代，负整数关系由奇性得到。因此全局商 D=F/R 是 D_N 的单射直极限，D_N 中的本原基不会因更大分母的关系坍缩。

## 4. A⇔B 与实际空间的包含关系

1. N|M 时，§1 将 `[a/N]` 有理地表示为本原 M 符号。对实际 Λ 求值即得 V_N⊆V_M；不需任何猜想
2. 若猜想 B 对所有 N 成立，任意实际有理关系使用有限多个角，取共同分母 N 并执行 §1，得到本原 N 值的有理关系。B 使全部系数为零，所以原关系属于 R，即 A
3. 若 A 成立，本原 N 值的有理关系属于 R。但 §3 证明这些符号在全局商中独立，所以关系平凡，即 B

## 5. 算法、终止性与实现验证

`reduce_distribution.py` 的接口是 `reduce_symbol(a,d,N)`（正整数 d|N），返回 `(j,c_j)`，含义为 `[a/d]=Σ c_j[j/N]`、j∈I_N、c_j∈Q。

算法先约分并利用奇性规范符号。若 d=1,2 返回零；若 d=N 返回对应单位基向量。否则选最小素因子 p|N/d。若 p|d，直接递归 p 个提升；否则令 ℓ=ord_d(p)，将 (1) 的有限几何逆展开：

\[
[a/d]=\frac1{1-p^\ell}\sum_{k=0}^{\ell-1}p^{k+1}
\sum_{\substack{0\le j<p\\p\nmid b_k+jd}}
[(b_k+jd)/(pd)],\quad b_k\equiv p^{-k}a\pmod d. \tag{4}
\]

右边全部符号精确分母 pd，因此每次递归严格增大分母并仍整除 N，必终止。不同链得到相同答案，由 §2 的本原基唯一性保证。代码所有系数都用 Python 标准库 `fractions.Fraction`，没有周期值数值求值。

运行 `python reduce_distribution.py` 得 `VERIFICATION.json`：对 1≤N≤160 的 12,880 个符号，精确检查 12,880 个奇性关系、5,834 个素数分布关系及 3,902 个本原基向量，全部通过。该有限检查验证实现，不替代以上全 N 证明。

例：

\[
[1/3]=\frac43[1/12]-\frac43[5/12],\qquad
[1/4]=\frac34[1/12]+\frac34[5/12].
\]

## 来源与审定边界

历史证明：仓库 `history/submissions/2026-09-24/GLOBAL_CYCLOTOMIC_RESULTS_ZH.md` §§1–2，文件 blob `792efbe9b5d18ede6ce0009b35ee778f377a0540`。本报告只独立审定这两节及其直接推论，未据此为整份历史报告背书。

原始问题与归一化：`docs/problem.md`、`notes/identities.md`。本次已读取 `AGENT.md`、README、research/status、proof/MAIN、proof/BLOCKER。唯一主线的完整分母理想无限阶估计仍未解决。
