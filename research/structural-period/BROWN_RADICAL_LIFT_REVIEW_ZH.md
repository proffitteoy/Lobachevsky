# 实际 B radical lift 的独立审读

2026-10-01。审读源 `BROWN_RADICAL_LIFT_ZH.md`，SHA-256 `eb9fc260cef8e5fa90023a301669634425dd22dedf3205d5a0a865d61f1aba4b`；附证书 `RADICAL_LIFT_CERTIFICATE.py`，SHA-256 `66d5e7c25fe34823e7d8f6beb613cb66e9f44ca4133469bd1819a3473038de85`。全文通过，无需数学修改。本审读另从原 β 的九阶整数矩阵独立计算，未仅重用作者的 Schur 输出。

## 1. 原对象、精度与 saturated radical

在原大 shift 窗口，p>t_max、p²>2m_max+2，且 L≥5 的 m 确实全部落在 [p,2p)。上界的显示差严格为正，因为 a≥3 且 J≥(a+1)D/2；它没有将 L4 的边界情形混入。

K_ε 的每个 entry 为分母 n!² 的 degree 2n<p 多项式，所以系数 p 整，B=K_p 和 B≡K₀+pK′₀ modp² 都是精确同对象陈述。对于 0≤m−p<2n，只有一个零因子，直接求导给 (1.3)，其符号和所有 factorial 范围正确。

如果 C 有 H 阶单位 minor，则 K₀ 的 rank 在 Q 与 F_p 上均为 2H，kernel 为 {(u,0):C^tu=0}。用单位 minor 解出选定坐标，得到 p-整 saturated kernel 基 Z，并可补成 GL_N(Z_p) 基。K₀ 在该基的交叉块严格为 0；因此 K_p 的交叉块含 p，单位块 Schur 修正从 p² 开始。这证明原 B 的同格形式 U⊕p(R+pE)，以及 (1.6) 对指数≥2的准确计数。

D+1=as 时，写 w=aq+r，原指标 i 可唯一写成 r+au，0≤u<s。于是 μ_D(w)=#{u:q−u∈[0,D]}，在 w≥D 后确实非增。high 权的互补权严格大于 (a−1)D 并不超过原 high 权，故能逐组匹配全部 high 指标。边界 Hankel 单位块给饱和秩，不需 generic 假设。

## 2. 实正定性及其准确用途

把 Euler beta-prime 积分与 arcsine moments 相乘，得到源 (2.1)。x→0 的指数由 m_min≥p 保证非负；x→∞ 的指数等于 −c−1+w+w′，low×low 上严格小于−1。矩阵条目全部可积。

映射 (x,z)↦(x,x^Lz/(1+x)²) 在内部有非零 Jacobian，故不同单项式 F_ij 在该开域线性无关。正测度给严格正 Gram。对角符号矩阵是实可逆的 congruence，因此 K′₀ 的 low 块及其任意非零实子空间限制确实正定。

这只给 detR 作为有理数非零，完全不保证 p-unit。特别当 D,p 变化时，不能把非零判别式的 prime divisors 说成一组固定例外。源稿明确保留此边界，随后实际反例还证实了它。

另核读 Miller–Stanton, *Orthogonal polynomials and Smith normal form*, arXiv:1704.03539，§3 Theorem1/式(6)。其 Smith 对角化依赖原系数环上的 monic、unitriangular 正交基，不能仅凭实正定性援用。本文没有错套该定理。

## 3. D=1 的完整参数切片

此节明确继承大 shift 假设，故 J≥(a+1)/2；不是对任意小 J 声称同一 profile。窗口宽度 2，唯一可能奇数为 p=2a(J+1)+1，c=2a+1。权 0,1 对整个 K₀ 都为零，后两个权构成单位补块。

β-prime 参数 α=4J−2a>0、β=2a+1，归一二阶 determinant 为

\[
\frac{\alpha(\alpha+\beta-1)}{(\beta-1)^2(\beta-2)}.
\]

C₀ 的 factorial 及该式所有分子、分母正整数均小于 p，故均为单位。于是两项 positive exponents 精确为 1。小 shift（例如 L5,J0,p7）并不满足此节前提，不能用来外推或反驳本结论。

## 4. D=a−1 与归一判别式

该网格的权恰为 0,…,a²−1，各一次。r=c−W 前缀行严格为零，其余主块反转列后由 b=p 边界构成三角单位块。因此 coordinate radical 的认定完全精确。

在原 derivative 中抽出 C₀ 后，factorial 比写成 (4.1)；通过 2aJ=p−c，模 p 参数分别成为 1−Lc/a 和 1−c/a。(1−c)_u 的范围不会跨过零因子，而后一个 denominator 与实际 (2J+1)_q 同余，实际参数小于 p。p>a，所以有理参数中的 a 也可逆。故 (4.2)–(4.3) 的模 p 替换合法。

对 L5,D2,c13，本审读独立得到有序 radical

(0,0),(1,0),(2,0),(0,1),(1,1)，

并从 factorial 比重建归一矩阵。其精确 determinant 独立化简为源 (5.1) 的同一分式；分子和分母的全部质因数及重数均吻合。对角符号是否预先去掉不改变这个 determinant。

J≥4 时 p=6J+13≥37 且 p≡1 mod6。所有可疑分子 primes 中，只有 31、349 属于该同余类；前者对应 J3，已经被前提排除。分母 primes 均小于 37。因此除 J56,p349 外，五维 radical lift 都为单位，完整 (0⁴,1⁵) profile 是全 J 定理，不是有限表外推。

## 5. 原九阶矩阵的独立二次 lift

本审读直接以 β(h,n) 的整数二项式值形成 (L,D,J)=(5,2,56) 的原 B；未使用作者保存的矩阵作为输入。独立结果是

- v₃₄₉(detB)=6，detB/349⁶≡96 mod349
- 权 5,…,8 的原四阶补块 determinant≡283 mod349
- 低五阶实际 Schur 除以 349 后，前四阶 principal minor≡329 mod349
- 最后一阶 Schur scalar≡108539=349·311 mod349²

本审读计算 U⁻¹ mod349³，再形成完整 Schur，结果与源稿简化精度公式 (6.2) 完全相同。因为 X 含 p，XU⁻¹X^t/p 的贡献只需 U⁻¹ modp 与 X/p modp；不会漏掉同阶项。

所列 5×5 矩阵、kernel 向量 (156,292,10,12,1)^t 与三个 scalar residues 均已逐项检查。因 283、329、311 非零，真正 Smith exponents 精确为 (0⁴,1⁴,2)，不存在尚未核实的更高层。整个 determinant 的 bit length 6768 也复核一致。

随后逐行阅读并执行了作者的标准库证书。它只做该固定有理 determinant 的 exact elimination、素因子的确定性试除与这一例的原矩阵 modular Schur；不搜索参数、不访问网络、不读取其它文件。所有 assertions 通过。该证书与本审读的独立原矩阵计算相互交叉验证。

## 6. 可发布范围

通过：一般 saturated-radical 的精确第一 lift 判据；D+1≡0 mod(L−2) 时的饱和边界构造；严格实正定性及其局限；D1 的大 shift 全参数一层定理；L5,D2 的完整 moving-window profile；349 的可复算实际二次 Smith 证书。

不通过外推：任意大 D 的额外 valuation 主项、positive exponents 的统一高度界、完整 [A;B] 保留同一 positive content，或最终负范数阈值。本稿没有作这些外推。其作用是精确否定一个曾可能使用的“一层”捷径，并将增长维数问题留在实际 radical 判别式及更高 joint Schur 上。

## 7. 审定状态版终读

2026-10-01。最终报告 SHA-256 为 `7b90d711a10d61d0196f4809a72bc6dd441812f50dd2408bc219941ced92575e`。仅将开头审定状态/review链接替回原日期句，SHA-256 精确复得本审读源 `eb9fc260cef8e5fa90023a301669634425dd22dedf3205d5a0a865d61f1aba4b`。数学正文逐字未改；证书仍为 `66d5e7c25fe34823e7d8f6beb613cb66e9f44ca4133469bd1819a3473038de85`。本批报告与证书终读通过并冻结。
