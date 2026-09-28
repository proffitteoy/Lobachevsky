# 一般分母的群谱非零性与整基联合投影

日期：2026-09-28。

**状态：本报告给出辅助构造的证明及有限验证；没有证明 Milnor 主猜想，也没有证明仓库原 Rodrigues 构造的 BLOCKER。** 未修改远端仓库。以下“本轮推导”指在当前项目构造上的推导，不主张其中的群行列式、格舍入等一般原理具有文献首创性。

## 0. 输入与证据边界

用户提供的三个思路分别来自：

1. 《函数矩的约束条件下对范数的优化问题》：在约束决定的有效子空间内优化泛函；以及以二次范数控制上确界范数。
2. 《有限交换群上的函数构成的 Hilbert 空间的结构》：字符正交、傅里叶坐标与算子对角化。
3. 《分部求和的想法，Dirichlet–Abel 收敛判别法的推广》：先控制部分和，再估计加权尾项。

仓库读取入口为 `proof/MAIN.md`、`proof/BLOCKER.md`、`proof/lemmas/03-rodrigues-family.md`、`proof/lemmas/05-denominator-ideal.md`、`research/routes/cutoff-projection.md` 和 `research/routes/supnorm-vault-tools.md`。仓库已写出受限对偶范数，但该页面明确尚未运行新的优化计算。旧全截断投影另加非零性扰动，并保留随阶数增长的粗误差因子。

下文沿用仓库 R8–R9 的有理误差证书 Δ；其公式在代码中用有理数重算。群谱非零性证明不依赖仓库 R6 的余项非零首项渐近。本轮没有把对有限参数的计算核对当作对原仓库所有全阶证明的独立审定。

## 1. 固定对象

固定偶数 M≥4，设 h=M/2、r=φ(M)/2，令

$$
\begin{aligned}
\theta&=2\pi/M,&\zeta&=e^{i\theta},&K&=\mathbb Q(\zeta+\zeta^{-1}),\\
I&=\{a:1\le a<M/2,\ (a,M)=1\},&
u_k&=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}},&
F(a)&=\sum_{n\ge1}\frac{\sin(an\theta)}{n^2}=2\Lambda(\pi a/M).
\end{aligned}
$$

记 ξ_a=F(a)/sin θ。对固定 q=(q_a)∈Z^r，定义 Q=Σ|q_a|、U_q(k)=Σq_a u_{ak} 和 ξ_q=Σq_a ξ_a。

每个 a∈I 对应实嵌入 σ_a，由 σ_a(ζ+ζ^{-1})=ζ^a+ζ^{-a} 确定。恒等式

$$
u_a\sigma_a(u_k)=u_{ak}
$$

将共同有理权重生成的所有方向与单个数域元素联系起来。

## 2. 群谱引理：任何一致逼近族最终自动非零

### 2.1 周期矩阵的谱下界

令 H=(F(ab))_{b,a∈I}。则

$$
\boxed{\sigma_{\min}(H)\ge\frac{\pi^2}{30M}>0.}
$$

这里 σ_min 表示最小奇异值。这是关于整个周期矩阵的命题，不是关于它某一行的有理线性无关命题。

**证明。** 设 G=(Z/MZ)^×。奇字符 χ 满足 χ(−1)=−1，共有 r 个；其在 I 上的取值向量除以 √r 后组成正交基。对这些向量，

$$
H(\chi(a))_{a\in I}=\lambda_\chi(\overline{\chi(b)})_{b\in I},
\qquad
\lambda_\chi=\frac12\sum_{a\in G}\chi(a)F(a).
$$

所以 H 在字符基中是对角矩阵与置换矩阵的乘积，其奇异值为 |λ_χ|。

设 χ 由导子 f|M 的本原奇字符 χ_* 诱导，d=M/f，R 是整除 M 而不整除 f 的素数之积。令

$$
\tau(\chi_*)=\sum_{a\bmod f}\chi_*(a)e^{2\pi ia/f}.
$$

先计算加法 Gauss 和。用包含排除去掉 R 的素因子，再对模 f 的同余类求和，可得

$$
\sum_{a\in G}\chi(a)e^{2\pi iak/M}
=\tau(\chi_*)\sum_{e\mid R}\mu(e)\chi_*(e)\frac de
\mathbf1_{d/e\mid k}\,
\overline{\chi_*}\!\left(\frac{ke}{d}\right).
$$

χ 为奇字符，故正弦变换等于上述指数变换除以 i。所有 n^{-2} 级数绝对收敛，可以交换求和。于是

$$
\boxed{
\lambda_\chi=
-\frac{i\tau(\chi_*)}{2d}\,
L(2,\overline{\chi_*})
\prod_{\substack{p\mid M\\p\nmid f}}(1-p\chi_*(p)).
}
$$

本原 Gauss 和满足 |τ(χ_*)|=√f。Euler 乘积给出

$$
|L(2,\overline{\chi_*})|
\ge\prod_p(1+p^{-2})^{-1}
=\frac{\zeta(4)}{\zeta(2)}=\frac{\pi^2}{15}.
$$

并且 |1−pχ_*(p)|≥p−1≥1。因此

$$
|\lambda_\chi|\ge\frac{\sqrt f}{2d}\frac{\pi^2}{15}
=\frac{\pi^2 f^{3/2}}{30M}\ge\frac{\pi^2}{30M}.
$$

这同时处理本原与非本原字符；不能在合数分母下漏去乘积因子。证毕。

### 2.2 对代数逼近的推论

设 F_m(a)=Σ_k c_{k,m} sin(akθ)，其中每阶只有有限个非零有理系数 c_{k,m}。令

$$
b_m(q)=\sum_k c_{k,m}U_q(k)\in K.
$$

若 max_{a∈I}|F_m(a)−F(a)|≤η_m，则 H_m=(F_m(ab)) 满足 ||H_m−H||_2≤rη_m。因此

$$
\eta_m<\frac{\pi^2}{30Mr}
\quad\Longrightarrow\quad
b_m(q)\ne0\quad(0\ne q\in\mathbb Q^r).
$$

理由是：若 b_m(q)=0，由 q 的有理性可以合法应用每个 σ_b，得到 H_m q=0；这与 H_m 可逆冲突。

**重要边界。** 该证明对代数逼近 b_m(q) 使用数域自同构。它不允许把实周期 ξ_q=0 传到其他行。H 可逆也不排除第一行与某个非零有理向量正交。因此这里没有预设、也没有证明主猜想。

**对投影路线的用途。** 任何保持全嵌入误差趋零的有符号投影族，都在充分大阶数自动具备全有理方向非零性。不需要为此额外加入固定大小的整数扰动。低阶不保证非零。

## 3. 将投影压到固定的 r 维整数问题

### 3.1 整基

令 c=ζ+ζ^{-1}。实圆分域的整数环为 Z[c]。u_j 是 c 的首一 j−1 次多项式，故 (u_1,…,u_r) 是整基。

这个整数环事实也可由 O_{Q(ζ)}=Z[ζ] 推出：利用 ζ²=cζ−1，每个圆分整数可写为 a(c)+ζb(c)，其中 a,b∈Z[X]。若它被复共轭固定，则 (ζ−ζ^{-1})b(c)=0，所以 b(c)=0。最后利用首一三角换基得到 u_j 整基。

### 3.2 可独立选择的新分母

以仓库原逼近 b_m^old 为输入。任取正整数 D，将已知代数数展开为

$$
D b_m^{old}(e_1)=\sum_{j=1}^r x_{j,m}u_j,\qquad x_{j,m}\in\mathbb Q.
$$

这里的 x_{j,m} 由有限和精确算出，无需输入任何未知 Lobachevsky 值。D 不必等于原权重总和 A_m。

选择 z_m∈Z^r，令 δ_m=z_m−x_m，定义

$$
\alpha_m=\sum_{j=1}^r z_{j,m}u_j,\qquad
\widetilde b_m(q)=\frac{\beta_m(q)}D,
\qquad
\beta_m(q)=\sum_{a\in I}\sum_{j=1}^r q_a z_{j,m}u_{aj}.
$$

所有 β_m(q) 都是代数整数。因此最终分母只来自 D，原有限和内的 k² 分母与 A_m 因子均已从最终分母证书中消除。代价是下文明确计入的投影误差。

### 3.3 真正需要优化的误差

设 T_{a,j}=sin(ajθ)，a∈I、1≤j≤r。由共轭恒等式可直接得到

$$
\max_{a,b\in I}
|\sigma_b(\widetilde b_m(e_a)-b_m^{old}(e_a))|
=\frac{\|T\delta_m\|_\infty}{D\sin\theta}.
$$

这一步保留所有系数抵消。以二次目标优化时，令 G=T^T T。用奇偶性和正弦乘积公式得到完全有理的 Gram 矩阵

$$
\boxed{
G_{jk}=\frac{c_M(j-k)-c_M(j+k)}4,
\qquad
c_M(t)=\sum_{d\mid(M,t)}d\mu(M/d).
}
$$

G 正定，因为 T 是非零行因子乘以在 r 个不同实共轭上的 Vandermonde 型矩阵。于是可精确求解

$$
\rho_m^2=\min_{z\in\mathbb Z^r}(z-x_m)^TG(z-x_m).
$$

这不是上确界范数的精确最优化；它是保留符号的二次替代目标。两种最优值相差至多 √r，且 r 对固定分母不随 m 增长。

### 3.4 全维数可行的确定性舍入界

不仅存在最优解，而且每个 x 都有整数 z 使

$$
(z-x)^TG(z-x)\le\frac14\operatorname{tr}G.
$$

证明：令每个坐标独立向上下两个整数随机舍入，保持均值为 x_j。则 Eδ_j=0、Eδ_j²≤1/4，交叉项期望为零，所以二次目标期望≤trG/4。至少一个舍入结果满足该界。逐坐标选择使条件期望不增加的分支，可将此存在证明变成只用有理运算的确定性算法。

代码提供这个多项式时间舍入算法；144 组主测试则进一步求解精确的二次最近格点问题。精确搜索对 r 的复杂度可能是指数级，本轮测试上限为 r=8。

## 4. 完整误差、整性、非零性可以同时保持

设原证书为 Δ_{M,m}，即各单位方向及全部嵌入误差≤Δ_{M,m}。对上节构造设

$$
\varepsilon_m=\Delta_{M,m}+\frac{\rho_m}{D_m\sin\theta}.
$$

则对每个 q∈Z^r 和全部实嵌入，

$$
|\sigma\widetilde b_m(q)-\xi_\sigma(q)|\le Q\varepsilon_m,
\qquad D_m\widetilde b_m(q)\in\mathcal O_K.
$$

若 D_m→∞，上节的统一舍入界和 Δ_{M,m}→0 保证 ε_m→0。因此群谱引理保证：存在只依赖于 M 与此构造的阶数，从该阶开始，对所有非零有理 q 同时有 β_m(q)≠0。无需额外扰动。

与旧逐块投影的粗证书比较，这里把投影新增项控制为 O_M(D_m^{-1})；在选择 D_m=A_m 时不再出现旧证书中的 m^{κh} 因子。这比较的是上界，不是旧族实际误差的下界，也不证明任何指数收益。

## 5. Abel 笔记提供的独立尾项证书

对任意起点 K_0，定义 B_{K_0}(n)=Σ_{k=K_0+1}^n σ(U_q(k))。有限正弦级数给出

$$
|B_{K_0}(n)|\le\frac{Q}{\sin(\pi/M)\sin(2\pi/M)}\le\frac{QM^2}{8}.
$$

由分部求和，

$$
\sum_{k>K_0}\frac{\sigma U_q(k)}{k^2}
=\sum_{n>K_0}B_{K_0}(n)
\left(\frac1{n^2}-\frac1{(n+1)^2}\right).
$$

所以

$$
\left|\sum_{k>K_0}\frac{\sigma U_q(k)}{k^2}\right|
\le\frac{QM^2}{8(K_0+1)^2}.
$$

该界统一于全部嵌入，且是有理上界。它可以独立提供一致收敛和基础数值认证。加速逼近仍用 Rodrigues 证书；上述 O(K_0^{-2}) 不能自行替换为其指数衰减率。

## 6. 进一步改造：只让素数 2 出现在最终分母

固定 r，选择

$$
D_m=2^{\max(1,\lfloor 6m/r\rfloor)}.
$$

仓库给出的 Δ_{M,m}=O_M(m^{-(r+1)/h}log(m)4096^{-m}) 蕴含

$$
D_m^r\Delta_{M,m}\longrightarrow0,
$$

因为充分大 m 时 D_m^r≤64^m。至此解析误差项已经严格小于新分母证书所要求的量级。

令

$$
g_m(q)=N\bigl(D_m\mathcal O_K+\beta_m(q)\mathcal O_K\bigr).
$$

这是分子、分母公因子理想的范数；它是正整数，且

$$
N\mathfrak d(\widetilde b_m(q))=D_m^r/g_m(q).
$$

设乘以 β_m(q) 的整数矩阵的 Smith 不变量为 s_i，则

$$
g_m(q)=\prod_{i=1}^r\gcd(D_m,s_i).
$$

D_m 是 2 的幂，故所有有限处分母现已集中到 2 上方的素理想；这不表示它们已得到足够的约消。

在固定假定关系 ξ_q=0 下，充分大 m 的非零整数范数仍给出

$$
1\le
\frac{D_m^r}{g_m(q)}Q^r\varepsilon_m
\bigl(M/2+\varepsilon_m\bigr)^{r-1}.
$$

由于 D_m^rΔ_{M,m}→0，新族的一条明确充分收尾目标是：对每个固定假定关系 q，找到同一构造的无限子列，使

$$
\boxed{\frac{D_m^{r-1}\rho_m}{g_m(q)}\longrightarrow0.}
$$

这里 D_m 是选定的 2 次幂，ρ_m 是完全有理二次型最近格点距离的平方根，g_m(q) 是可用 Smith 精确计算的实际理想公因子范数。

**本报告没有证明这个极限。** 现有舍入只保证 ρ_m=O_M(1)，也未证明 g_m(q) 的所需增长。单靠此界，保守预算仍可增长为 D_m^{r-1}。这个新族的充分条件不等同于对旧 Rodrigues 族 BLOCKER 的数量估计。

## 7. 有限检验

主测试覆盖

$$
M\in\{8,10,12,14,16,18,20,24,28,30,32,36\},\quad
m\in\{1,2,3,4,6,8\},
$$

分别使用 D=A_m 与第 6 节的独立 2 次幂 D，共 144 组。每组用于理想范数测试的固定整数向量为 q_j=(−1)^{j-1}。这些方向没有被假设为真实关系。

- Gram 最近格点求解、整基计算、矩阵秩、Smith 不变量及最终误差上界的比较均为整数/有理运算。
- 100 位小数只用于检查目标周期值、谱和误差数值；数值诊断未代替证明。
- 144 组中 20 组的二次目标严格优于逐坐标最近整数舍入。最好一组是 M=30、m=2、D=A_m：目标值比例为 0.3370685651，相应二次范数比例约为 0.580576。
- 84 组通过保守的全方向非零性充分阈值；这些组的精确矩阵均满秩。
- 11 组很低阶的独立 D 投影矩阵未满秩。这与“充分大阶数”的定理相容，不能声称每阶非零。
- 144 组最终净范数证书全部大于 1。没有得到主猜想所需的收尾证书。上界未通过不能说明实际净量一定不趋零。

独立谱核对覆盖同一批分母的 48 个奇字符，逐一核对本原导子、非本原 Euler 因子及 1/2 归一化。100 位计算的最大相对残差小于 6×10^{-101}；这只是公式的有限归一化检查。

## 8. 本轮可复用的结果与未完成事项

可复用的是：

1. 一般分母的显式周期矩阵谱下界，以及适用于任意一致代数逼近族的最终全有理方向非零性。
2. 全部共轭误差的固定 r 维投影公式、完全有理的 Gram 矩阵、确定性统一舍入界。
3. 分母与原 A_m 脱钩的整性构造；选取 2 次幂后，解析项可先严格压过 D_m^r 门槛，且不再需要非零性修复。

未完成的是最后的投影距离与真实 2 进约消的联合无限阶估计。以上属于辅助构造和成本控制的改进；主猜想的证明状态保持未完成。

## 参考来源

- 项目当前证明与阻塞：proffitteoy/Lobachevsky，`proof/MAIN.md`、`proof/BLOCKER.md`，读取日期 2026-09-28。
- 原 Rodrigues 误差证书：同仓库 `proof/lemmas/03-rodrigues-family.md`，R7–R9。
- Smith 分母公式：同仓库 `proof/lemmas/05-denominator-ideal.md`，D1–D2。
- 用户本轮附上的三份 Markdown 笔记；采用字符正交、有效子空间范数及 Abel 分部求和思想。
- NIST DLMF §27.4，Euler Products and Dirichlet Series；§27.10，Periodic Number-Theoretic Functions。
- K. Yamagata 与 M. Yamagishi，On the ring of integers of real cyclotomic fields，Proceedings of the Japan Academy, Series A，92(6)，73–76，2016，DOI 10.3792/pjaa.92.73。

