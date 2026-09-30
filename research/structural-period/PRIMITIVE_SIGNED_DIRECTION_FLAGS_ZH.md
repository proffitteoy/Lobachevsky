# 全有理方向的有限真实率旗标（已审定的线性代数推论）

相关：[signed真实率主稿](PRIMITIVE_SIGNED_SADDLES_ZH.md)、[相位审定](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md)、[有效判零审定](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)、[全方向率旗标](PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md)、[旗标审定](PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md)。

2026-09-30。此稿依赖已审 [PRIMITIVE_SIGNED_SADDLES_ZH.md](PRIMITIVE_SIGNED_SADDLES_ZH.md) 的主定理，已通过独立审读，见 [PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md](PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md)。它不使用有限参数扫描，不改变同一个 $F_n$ 或分母格，也不从序列独立推断原始单次 period 独立。

## 1. 固定 M，一次消去覆盖全部 q

主稿先确定最终稳定的实际剩余次数 $s$。取原关系空间 $V=\mathbb Q^{I_M}$，记固定的实代数缩放为 $\nu_a$，于是权 $w_a=q_a\nu_a$。对主稿有限集合中的每一个正临界值 $E$，有
\[
U_{E,q}(w)=\sum_aq_a U_{E,a}(w),
\quad U_{E,a}(w)=\nu_a\sum_{i,b:E_{a,i,b}=E}e_iB_{a,i,b}^{(s)}(w).
\]
为全部 $(a,i,b)$ 的代数局部 period 先计算 annihilator，再取有限公共左倍数 $L_E$。该算子与 $q$ 无关。由主稿的 indicial 多项式得到有限阈值 $B_E$。

所有 $U_{E,a}$ 的系数在一个有效实代数数域 $F$ 中。定义代数矩阵
\[
\mathsf C_E=\bigl([w^k]U_{E,a}\bigr)_{0\le k\le B_E,\ a\in I_M}.
\]
则主稿严格给
\[
\boxed{\mathsf C_Eq=0\Longleftrightarrow U_{E,q}\equiv0
\Longleftrightarrow \text{该完整指数群的全部 }n\text{ moments为零}.}
\]
选 $F/\mathbb Q$ 的一个精确基，将每个代数行坐标展开，得到有限有理矩阵 $\widehat{\mathsf C}_E$。对 $q\in V$，两个矩阵的核完全相同。因此这里是一次性全方向有理线性代数，而非每个 $q$ 做数值渐近实验。

## 2. 真正指数与多项式首阶的双重旗标

把所有不同正临界值排为 $E_1>\cdots>E_N$。设
\[
V_0=V,\qquad
V_j=\bigcap_{h=1}^j\ker\widehat{\mathsf C}_{E_h}.
\]
则 $q\in V_{j-1}\setminus V_j$ 当且仅当其真实实指数是
\[
\lambda_j=E_j/\mathcal P.
\]
在这个差集中，再将 $\mathsf C_{E_j}$ 按 jet 次数逐行加入；第一个非零次数 $k$ 正好给
\[
J_n(q)\sim\pi A_q\lambda_j^n n^{-1-k},\qquad A_q\ne0.
\]
全部 $V_j$ 是可计算的有理线性子空间；层数和每一层的首阶选择均有限。最后的 $V_N$ 正是最终固定 $s$ 模型的完整序列核。它只说明原实际次数族在充分大 $n$ 的共同核，不应擅称有限早期项也同一模型。

## 3. 边界

这提供任意候选有理关系方向的实际实率，并可把其它指定嵌入的相应组合逐一形成同样的有限旗标。它不使未知 period 关系自动可共轭，也不自动给最小分母理想。

特别地，不能从 $q\mapsto(J_n(q))_{n\ge1}$ 的单射性（若另证）推出 $q\mapsto\sum_aq_a\Lambda(\pi a/M)$ 的单射性：原 period 是另一个单次泛函。若用 $n=0$，还必须保留固定剩余次数 $s$ 带来的径向代数 correction；$s>0$ 时 $J_0^{(s)}$ 并不是裸 period。已审条件性非零定理只能说明真正假定关系方向不落在这个最终共同核中，不能省略其关系假设。
