# 全 r 的 Green 转移：bulk 微分算子、有限端点项及严格非消失界线

2026-10-04。接 `../top-residue/本包核验状态索引` 的已审 (A)–(I)。本稿不改变实际 trial、原 dxdy、真实 E、顶部边界、两个嵌入或真正分母 C_k U。

后续实际 low 空间的精确三角/Cauchy 因式分解见 `FULL_HILBERT_TRIANGULAR_REDUCTION_ZH.md`；完整 Q* 的无逆 R/H0、至多 9r+2 阶 residue core 见 `FULL_Q_RESIDUE_CORE_REDUCTION_ZH.md`。

## 1. 结果及其用途

令 N=2k、n=2N−r、0≤r<k。已审的实际顶部 Schur 配对允许以裸 trial strips G 代替 quotient 的边界差商。对此裸配对，本稿给出全阶解析分解：

- 一项 `T_n(f Omega_r g)/3`，其中 Omega_r 是明确的单变量微分算子
- 一项只依赖 f、g 在 Y=1 的第 0 至 r−1 阶 jets 的双线性式；它的秩至多 r
- 再减原本就必须保留的真实顶部 Schur 项 `2 u R^{-1} u^T`；此项秩至多 floor(r/2)+1

这个分解同时适用于 low-low 和 low-high，故不会丢失 Kbar。H0 单独保持原来的 double residue，允许奇异。

更具体地，当 p 不整除 w_- 时，Omega_r 的最高微分阶数**恰为 2r**，其最高系数是

`w_- * (-4M+r−1)_r / [r!(-2M)_r^2] * [Y(1−Y²)]^r`。       (1)

这里 plus 取 M=N，minus 取 M=N−2；括号为 rising factorial。在当前高 prime 段，(1) 的有理常数是 p-unit。因此，未经进一步利用实际初值子空间，不能声称“全 jet 的 Green 缺陷会自动望远镜消成纯端点项”。

重要界线：(1) 只排除普遍的形式算子消失；它**不**排除 Omega_r 在实际有限 low 子空间上的特殊约消，**不**证明 Q 满秩，也**不**证明不存在更高公共因子。本稿没有新的共同整除指数，不能据此降低 318.111548 的完整分母二次 upper。

## 2. 精确 Green 转置，包括不能省掉的端点

置

`a(Y)=Y(1−Y²)`，
`L_M=a(Y) d²/dY² +(1−2Y²)d/dY + M(M+1)Y`。

对有限 Laurent 多项式用 `T_n(Y^b)=1/(b−n)`；只在无共振分母的表达式中使用。由单项式直接验证

`T_n(F') = F(1)+(n+1)T_n(F/Y)`。                         (2)

因此相对于 T_n 的精确形式转置为

`L_M^dagger = a(Y)d²/dY²
             +[−2n−1+(2n−2)Y²]d/dY
             +(n+1)²/Y +[M(M+1)−n(n−1)]Y`，             (3)

并且

`T_n((L_M f)h) = T_n(f L_M^dagger h)+f(1)h(1)`。         (4)

证明可由 (2) 分部积分两次，也可逐单项式核对。虽然 a(1)=0，(4) 的端点仍为 1 倍 f(1)h(1)：它来自 `b(1)−a'(1)=−1−(−2)=1`，不能因为最高导数系数在端点为零就删掉。

等价地，(3) 的普通 Lebesgue 转置经 Y 幂共轭满足

`Y^{−n−1} L_M^dagger Y^{n+1}
 = a(Y)d²/dY² +(1−4Y²)d/dY +(M−1)(M+2)Y`。              (5)

故转置已从原 Jacobi 参数变为另一个参数，不能免费使用原本的自伴正交性。

若 `A(x)=sum_j c_j x^j`，定义精确端点 concomitant

`E_A(f,h)=sum_{j≥1} c_j sum_{i=0}^{j−1}
           (L_M^{j−1−i}f)(1) ((L_M^dagger)^i h)(1)`。

对 (4) 迭代给

`T_n((A(L_M)f)h)
 = T_n(f A(L_M^dagger)h)+E_A(f,h)`。                    (6)

这是全阶恒等式，不依赖任何矩阵 rank 实验。

## 3. 生成裸 strips 的算子多项式

定义 A_0=1、A_{−1}=0，并递推

`a(2M−a+1) A_a(x)
 = −x A_{a−1}(x)−(M−a+2)² A_{a−2}(x)`。                (7)

这里左侧的 a 是整数索引；与 §2 的 a(Y) 不同。A_a 的次数为 a，首项系数为

`c_a = (−1)^a/[a!(2M)_(fall a)] = 1/[a!(-2M)_a]`。      (8)

对 plus，M=N，f_h(Y)=Y^(N−2h)，置

`D_a^+ = A_a(L_N)`。

对 minus，M=N−2，f_h(Y)=Y^(M−2h)，置

`D_a^- = A_a(L_M) − Y² A_{a−2}(L_M)`，                  (9)

其中负下标项为零。则实际裸 trial 的 G_a 正是 `D_a^epsilon f_h`。式 (9) 先生成 k−1 的原 trial，再乘 X²−Y²，未删去原 minus 乘法的任何项。

相应精确转置为

`(D_a^+)^dagger=A_a(L_N^dagger)`，
`(D_a^-)^dagger=A_a(L_M^dagger)
                    −A_{a−2}(L_M^dagger) o M_(Y²)`，   (10)

其中 M_(Y²) 表示乘 Y²，次序不能交换。其端点项分别为

`E_a^+(f,h)=E_(A_a)(f,h)`，
`E_a^-(f,h)=E_(A_a)(f,h)−E_(A_{a−2})(f,Y²h)`。

## 4. 全部 bulk 及有限端点降阶

展开真实裸核

`(w_+ z+w_- Y)/(z+Y)=sum_(ell≥0) k_ell(Y)z^ell`，

其中

`k_0=w_-`，
`k_ell=(w_+−w_-)(−1)^(ell−1)Y^(−ell)`，ell≥1。

对同一 sector 定义单一微分算子

`Omega_r = sum_(ell+a+b=r)
             (D_a)^dagger o M_(k_ell) o D_b`，          (11)

以及端点双线性式

`J_r(f,g)=sum_(ell+a+b=r) E_a(f,k_ell D_b g)`。          (12)

将每项 (6) 代入已审形式 Gram，精确得到

`B_bare(f,g) = [T_n(f Omega_r g)+J_r(f,g)]/3`。          (13)

这里 B_bare 既生成 low-low，也生成 low-high。没有假设 H0 可逆。

### 4.1 端点项的维数恰由 r 阶 jet 控制

由于 a(Y) 在 Y=1 有一阶零，对于任一 j,i≥0，

`(d/dY)^i L_M^j f|_(Y=1)`

只依赖 f 的第 0 至 i+j 阶导数。对 L_M^dagger 同理；乘有限 Laurent 系数在 Y=1 也是正则操作。可直接归纳：每应用一次二阶算子，最高二阶项的系数在端点消失，所以所需端点导数阶只增一。

在 (12) 中，左侧 f 的 jet 阶数至多 a−1；右侧 g 的 jet 阶数至多 a+b−1≤r−1。因此存在明确的 r×r 系数矩阵 E_r，使

`J_r(f,g)=j_r(f)^T E_r j_r(g)`，
`j_r(f)=(f(1),f'(1),...,f^(r−1)(1))`。                  (14)

从而 rank J_r≤r；r=0 时 J_r=0。这是一个真正的有限端点降阶，而不是将全部未知配对重新命名。

### 4.2 合法性与全部 p-unit 分母

在 plus low，h≥r+1，因此 f_h 的次数≤N−2r−2；另一初值的次数≤N。由 (7)–(9)，每个 D_a 最多将最高 Y 次数增加 a。故 (13) 转移前的每个 Laurent 项最高次数≤n−2。minus low 同样由 h≥max(0,r−1) 给相同界。不存在“若干共振项相消后再将 0/0 解释为零”的操作。

Green 转置可能出现负次幂，但最低次不低于−r，故 T_n 分母的绝对值至多 n+r=2N=4k。strip 递推除数的 prime 因子也≤4k。于是当前 p>18k+6 下全部计算均 p-local 合法。一般恒等式亦可先在符号 n 的有理函数域证明，再在这些合法初值处专门化。

## 5. 完整真实边界 Schur 更新仍保留

对裸 trial 初值 f，真实顶部形式 overlap 为

`u_d^bare(f)=−(1/6) sum_(ell+a=r−2d) T_n(k_ell D_a f)`，
`0≤d≤floor(r/2)`。                                    (15)

这正是对 `−G/(z+Y)` 与原 v_d 的配对；负号不能丢。

当原 R 可逆时，实际低低和低高 Schur 配对统一为

`B_S(f,g)
 = [T_n(f Omega_r g)+J_r(f,g)]/3
   −2 sum_(d,e) u_d^bare(f) (R^{-1})_(d,e) u_e^bare(g)`。 (16)

因此原完整 Q 消掉真实 R 后，仍精确呈现为

`[ H0       0
   Kbar     Ctilde ]`，

其中 Kbar、Ctilde 都用 (16)，H0 使用原 double-pole coefficient。不能只对 low-low 用 (16) 而忽略 Kbar。

裸替换也不改变 H0：由已审身份 `(Y+z)q=b(z)−G`，其变化项至少含一个纯 even-z 边界多项式 b。此项在抽取 z^r 后的最高 Y 次数至多 N+r<n，因为 r<k=N/2。因此相关 Y^n coefficient 精确为零；这不要求 H0 非奇异。

若 R 奇异，尤其 r 奇而 w_+=w_-，不作这一步消元；(11)–(15) 的 raw 公式仍成立，回到完整 Q。若 p|w_-，下一节的最高系数 unit 结论不适用，但原配对公式未失效。固定权重下这些 prime 只是有限例外，不能用形式求逆掩盖。

## 6. 全阶最高系数：不会自动变成纯端点

D_a 的微分阶为 2a，首系数为 `c_a[a(Y)]^a`。minus 中额外的 Y² A_(a−2) 只有 2a−4 阶，故首系数相同。形式转置不改变偶数最高阶的符号。

在 (11) 中，只有 ell=0、a+b=r 能贡献第 2r 阶。因此

`[d^(2r)/dY^(2r)] Omega_r
 =w_- [a(Y)]^r sum_(a=0)^r
      1/[a!(r−a)!(-2M)_a(-2M)_(r−a)]`。                (17)

令 c=−2M。利用

`(c)_r/(c)_(r−a)=(−1)^a(1−c−r)_a`，

(17) 的和等于

`1/[r!(c)_r] * _2F_1(−r,1−c−r;c;1)
 =(2c+r−1)_r/[r!(c)_r²]`，                            (18)

最后一步是终止 Chu–Vandermonde 恒等式；它也可直接由多项式系数比较证明。这给出 (1)。

当前 r<k、M=N 或 N−2，所有 denominator factors 非零且≤4k；numerator factors 的绝对值介于 `4M−2r+2` 与 `4M−r+1`，均正且<8k+1<p。故在 p 不整除 w_- 时 (1) 是非零的 p-local 多项式系数。

结论严格限于形式算子：真实 G-strip 卷积加上 n+r=2N 的关系，并未让 bulk 微分算子自行降成零或纯端点。进一步研究必须使用实际有限初值空间、(16) 的顶部投影，或其它新的恒等式；从 (17) 不能推出实际有限矩阵非退化。

## 7. 固定 proof checks

`check_green_transfer.py` 只在 core3、固定 k=3、r=2 运算，w_+,w_- 为符号：

- 原 Jacobi/Chebyshev canonical trial 与 D_a 给出的全部 21 个真实裸 strip 身份
- 10 个 low-to-all 同 sector 配对：直接裸配对与 (13) 逐项相同
- 10 个实际 quotient 全边界 Schur 配对：直接 q 计算与裸 G 的 (16) 相同，包括 Kbar 所需 low-high
- 10 个 high-high double coefficient：q 与裸 G 计算相同，未假设 H0 非奇异
- 四个固定 r=0,1,2,3 的符号 M Vandermonde 校验，以及两个 sector 的端点 jet 消失校验

没有选择 prime，没有 rank 或 determinant 计算，没有 prime/rank 扫描。全阶论证来自 §§2–6，固定检查只作实现和符号审计。检查输出 `GREEN_TRANSFER_CHECKS.json`。

## 8. 当前算术结论

(16) 是一个更结构化的真实配对分解；(14) 确实把所有 Green 端点合并为至多 r 维。但尚未因式分解或证明实际有限 low bulk 加完整顶部投影的共同 radical。故本稿**没有**证明正长度 prime 带上的新共同因子，不改写原 F_k、端点 H_k 或完整分母预算。
