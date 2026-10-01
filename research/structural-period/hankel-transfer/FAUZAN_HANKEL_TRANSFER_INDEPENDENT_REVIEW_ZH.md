# Fauzan Hankel迁移检验独立数学审读

2026-10-01。结论：修订稿在所声明范围内通过。第4–6节数学推导成立；低秩引理遗漏的必要条件已补齐，当前无剩余阻塞。本审读不构成 ζ(5) 原论文全部估计或全部 Lean 依赖的独立验证，也没有证明 Milnor 猜想。

## 1 哈希绑定

本审读针对以下冻结文件，SHA256分别为：

- `FAUZAN_HANKEL_TRANSFER_TEST_ZH.md`：`233655bb7e35cfa5f991d69db946c610c4cd669791170bdc744eafdf5d80d5ed`
- `SOURCE_MANIFEST.json`：`ab4d7ac8d7c8aec172ca56aa072226beaf68e5f248f2c10b3f43a3021c4b0c00`
- `check_exact_transfer.py`：`8d3cd4df27c64f1ea868c92d6d4dec45c7bc9831e57c85f77cc6ca6079e1fd52`
- `exact-checks.json`：`275542c47bf52a352f7d3bdc0186cf1d6639d3e54b440709ad4fe8d7a7a6a131`

已先检查原创脚本，再运行；其输出与 `exact-checks.json` 解析后完全一致。脚本只使用 Python 标准库，没有导入或执行上游项目。脚本核验的是所列有限代数计算和有理不等式，不代替以下一般命题的数学证明。

## 2 有限 jet 障碍通过

原论文 §3 的泛函定义域允许多项式部分和简单整数极点，包括零极点；unit-translation 恒等式只要求输入 g 在零正则。

因此，对 r≥1 取 g_r=(x−r)⁻¹ 合法，且 g_r(x+1)=(x−(r−1))⁻¹ 仍在泛函定义域。极点赋值精确给出

    T_X(g_r(x+1)−g_r(x))=−U_q(r)/r²。

各阶导数为 −j!/r^(j+1)，从而稿件的式(4.1)无符号或指标错误。周期有界性迫使 c₀=0；剩余表达式存在极限，迫使周期序列恒定；U_q(M)=0 和有限 Fourier 独立性再产生矛盾。

此结论要求同一组固定有限 jet 系数适用于全部 r。它不能据此否定有限截断、随截断变化的 jet、带周期状态、其他 pole assignment 或直接 partial-fraction 路线。修订稿保留了这些边界。

## 3 素数 block形式闭合与CRT通过

式(5.1)是从 k=pℓ 直接得到的有限恒等式；p⁻² 因子正确，取极限由绝对收敛保证。

在自由标签环中，比较常数项及一次项确实得到

    Z_(P_pq)∈K+KZ_q ⇔ P_pq∈Qq。

标量属于 Q，是因为 q 与 P_pq 都有有理坐标且 q≠0；有限阶置换进一步使标量只能为 ±1。这里没有使用实际 period 的代数独立性，也没有把形式不闭合升级成实际 affine relation 的不可能性。

命题2的 CRT 证明成立。可取足够大的正整数 n，同时满足 n≡u mod M，并避开全部例外小素数。其素因子都在假设覆盖的范围内，P_n 的乘法性遂给 P_u 保线。无需等差素数定理。

特别地，M=12 的 P₅q 不保线，再由命题2的逆否命题，还可推出存在任意大的不闭合素数；不能只把 p=5 本身当作“充分大素数”论证。

## 4 Eigenline与非零范围通过

由全 regulator 的有理单射性，以及本原 cyclotomic classes 的形式基性质，可排除非零有理一维 Galois eigenline 落入指定坐标核。

这里使用的是形式类上的群作用。没有先假定实际 period span 上存在良定义的 Galois 作用，也没有把一般数值零关系传至全部共轭坐标。对一般 mixed direction 的非零性仍未得到证明。

这一使用范围与既有 `RELATION_KERNEL_IMPLICATION_MAP_ZH.md` 的 full-regulator kernel 审计一致：指定坐标核不含非零 G-stable 子模，并不意味着指定坐标核本身 G-stable。

## 5 M12归一化及负平方矩通过

sin(π/6)=sin(5π/6)=1/2，所以稿件中的两个分式系数恰为 1、−2，没有遗漏共同尺度或额外因子2。

P₅(1,−2)=(−2,1)，方向行列式为 −3。单项 period 的积分核为正，故 y>0；在假设 x−2y=0 下，−2x+y=−3y≠0。该推论没有共轭原未知关系。

负平方矩估计逐项成立：

- 分母等于 (u²−1/2)²+3/4，在 [0,1] 上介于 3/4 与1
- 在 [0,1/10]，负分子上界和分母≤1 给 R≤−19/40
- 全区间有 |R|<29/3<10
- Bernoulli 不等式先给 (199/200)¹⁰⁰≥1/2，再平方得到所需 1/4
- 尾区间利用 ∫₀¹(−log u)du=1，得到 10/2²⁰ 的上界

因此对于 P(u)=(1−u)¹⁰⁰，

    ∫₀¹ P(u)²(−log u)R(u)du
    ≤−19log200/32000+10/2²⁰
    <−19/32000+10/2²⁰
    =−38287/65536000<0。

P 的次数为100，P² 的次数为200，故它确实给101阶自然 Hankel 矩阵的负二次型证书。无需 moment determinacy，也未证明这是最小失败阶数。

## 6 已修正的来源条件

初稿引用论文 Lemma 4.2 时仅写 w_i≤0，遗漏半整数条件；这不是可省略的条件。反例为 h=1、A=L=1、w=−1/4，此时 z=0，但 v_p(1+p⁻¹)=−1<−1/2。

修订稿已正确限定：

- 固定素数 p，v_p(p)=1、v_p(0)=+∞
- w_i∈(1/2)Z_(≤0)，z=#{i:w_i=0}
- A∈Mat_h(Q_p[X])，且 v_p^G(A_ij)≥w_i+w_j
- L∈Mat_h(Z_p)，与 X 无关
- r为非负整数，rank_(Q_p)L≤r，秩不是模 p 秩

在这些假设下，论文的相应结论为

    v_p^G det(A+p⁻¹L)≥2Σ_iw_i−min(r,z)。

无需对称或可逆假设。独立低秩引理本身不要求 p≥7；构造这些矩阵和行赋值下界的具体 prime-range 条件仍须另行满足。

完整 direct bound 的定位也已正确补至固定版本 [DirectPoly.lean 的 tauX_direct](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Arith/DirectPoly.lean#L265)，并与其前置 residue bound 所在的 DirectBound.lean 区分。

## 7 来源及替代路线边界

Manifest 所列20个文件的 SHA256及 Git blob hash均通过。依据保存的递归树记录重建全部10个目录，得到的根树为

    d5a0d98ffa171fa10ef3d607d26f83bd48e416b3，

与 [canonical commit API记录](https://api.github.com/repos/mo271/Zeta5/git/commits/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0) 所指树一致；应与 commit `7fe736760f4b96bfdb4334b68e3b3124ecbe10b0` 区分。所审 PDF 的 SHA256为 `a42c05ccc46b9a7c36428913453c4617202c59109713ba20f464ab9ec640d0da`，与 manifest 一致。论文来源为 [Zenodo v1](https://zenodo.org/records/22826419)；本审读不附该论文全文或页面截图。

论文和配套代码的 cutoff、rank loss、局部证明方式及最终衰减常数差异已正确保留。固定代码使用 cutoff 400、完整 rank loss 和 direct class-wise partial fractions；论文所列相应路线使用 cutoff 200、min(r,z) 损失和 Tate-algebra distribution。固定代码的 main_estimate 给某个 c>0 的 exp(−cn²)，不是逐字复现论文的139/5。

外部成功 CI 只能支持其配置检查的声明，不能称为逐字验证论文全部估计。本审读没有本地复跑 Lean 或 Comparator，也没有独立审完全部形式证明依赖。

稿件正确区分了以下不同问题：

- 保留原矩的正测度不可能，与改变矩并记录代数 shift 的 Bezout 正化
- 一变量形式标签闭合，与向量或周期状态系统
- orbit-product 单因子为零，与其余 invariant coefficients 的算术性
- split-prime 局部便利，与全部有限处的完整预算

既有 `BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md` 的正化构造允许所有原 q，并保留明确代数 shift；本次负平方证书不否定它。上述替代路线均未被本次 no-go 排除，但也没有因此完成其算术闭合或净负预算。原 Milnor 猜想仍未证明。

本审读采用只读来源核对及原创标准库脚本复核，未修改冻结报告、manifest或来源文件，未安装、构建或运行任何第三方 Lean 项目，未进行远程写入。
