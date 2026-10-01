# Pure conductor 的可去 pole assignment 与实际常数矩阵的局部 clearing

2026-10-01。新的局部推导，待独立审读。仅研究 M=p^a 的 conductor prime；不修改已冻结稿，不讨论其它 prime 的正内容，不声称净预算或原猜想。

## 0. 本次结果和准确逻辑范围

对 M=p^a，原奇周期权 c(x) 在 MZ_p 恒为零。利用这一事实，可以把实际 rational inputs 的加权 Volkenborn integrand 在全部 poles 所在的余类上定义为零，得到真正的局部延拓。

该延拓的 pole assignment 精确为

    X_p−H_j(q)， j∈M·Z_(≥0)， X_p=I_V[c(x)/x]。

X_p 是一个独立定义的 p-adic 常数；本文不假定它是代数数，更不从真实 Ξ_q=0 推出 X_p=0。

仍可利用精确分解 ℳ_(X_p)(R)=A(R)+X_pB(R)，对 K 中的实际常数 A(R) 直接取得估值界。对既定 rational family，令 r_ij=d+i+j+5N−h，则

    v_𝔭(A_ij)≥min{−a+(a−1)min(0,2r_ij+1), −2a+1}。  (A)

特别，d+5N−h≥−1 是一项充分条件，使每个 entry 至少有估值 −2a+1，进而

    v_𝔭(det A)≥−(2a−1)h。                           (B)

此条件不是必要条件，不排除其它参数中的额外相消。p 为奇数且 M=p 时 a=1，(A) 对全部参数都给 entry 下界 −1。这里的 O(h) 费用只覆盖这个 conductor prime，不补齐其它有限处和全部实嵌入预算。

## 1. 绑定输入与对象

使用新 Hermite 泛函的已审定义：

    m_e=(2e+1)(−1)^e μ_(2e)，
    ℳ_X(t^e)=m_e， ℳ_X((t+j²)^(-1))=X−H_j(q)， j∈MZ_(≥0)。

源文件 `lobachevsky-hermite-weighted-poles/HERMITE_COMPATIBLE_POLES_AND_PAID_GRAM_POSITIVITY_ZH.md` 的 SHA256 为 `076fc53d8b2ea61e464196784a8e892f92ff46fb08e39e4b269bcd1ad042e10b`。

使用已审有限处稿中的 Volkenborn normalization 与 pB_n∈Z_p；其加入充分条件量词澄清后的 SHA256 为 `45fab2b04e1e7e885c60131fadc49c233202b51a8a11df02205227e772af948e`。

固定 M=p^a≥3，𝔭 为 K 在 p 上的 place，规范 v_𝔭(p)=1。c 为原非零整数 q 给出的 O_K 值、M 周期奇函数，特别 c(0)=0。

## 2. 先定义真实局部函数，不能略过 poles

对 j∈MZ，令

    f_j(x)=c(x)/(x−j)， x∉MZ_p；
    f_j(x)=0， x∈MZ_p。

在非零余类 b+MZ_p，v_p(b)<a，而 j∈MZ_p，所以 denominator 不为零；在零余类函数恒零。于是 f_j 在 Z_p 上 locally analytic。

更一般，对仅有 t=−j²、j∈MZ_(≥0) 简单 poles 的 R，定义

    g_R(x)=−x c(x)R(−x²)， x∉MZ_p；
    g_R(x)=0， x∈MZ_p。

这是 well-defined locally analytic 函数。可去延拓应用于加权 integrand，不是宣称未加权 R 本身没有 pole。

在每个非零余类，把 x 写成 b+Mu。其 rational denominators 在 |u|_p≤1 内没有零，展开系数有线性趋于 +∞ 的估值。因此 Volkenborn 积分存在；逐项积分的合法性也可由有限 normalized power sums 统一下界 −1 与系数几何衰减直接证明。

## 3. 有限 translation 给出确切 harmonic endpoints

对 locally analytic f，有限和望远镜与 f 在 0 的一阶展开给

    I_V[f(x+1)]−I_V[f(x)]=f′(0)。

迭代得到 I_V[f(x+s)]−I_V[f(x)]=Σ_(r=0)^(s−1)f′(r)，s 为非负整数。

由于 c 的 M 周期性，f_j(x+M)=f_(j−M)(x)。零余类的 derivative 为 0；其余整数 r 上 f_j′(r)=−c(r)/(r−j)²。故对 j=Mk>0，

    I_V(f_(j−M))−I_V(f_j)
      =−Σ_(r=1)^(M−1)c(r)/(r−j)²
      =H_j−H_(j−M)。

末式用 l=j−r 及 c(j−l)=−c(l)，而端点 c(j)=c(j−M)=0。因此

    I_V(f_j)=I_V(f_0)−H_j。

另外 f_0(x+j)=f_(−j)(x)，所以

    I_V(f_(−j))−I_V(f_0)
       =−Σ_(r=1)^(j−1)c(r)/r²=−H_j。

没有把 0 处的 c(0)/0² 当作数；该项由 locally zero germ 的 derivative 0 处理。

定义 X_p=I_V(f_0)。对 j>0 有精确 partial fraction

    g_((t+j²)^(-1))=(f_j+f_(−j))/2。

故其积分为 X_p−H_j。p=2 时也保留这个 1/2；两个积分相等使它精确消去，不是忽略 2-adic 费用。j=0 时 g_(1/t)=f_0，同一公式给 X_p。

polynomial part 已由已审 Volkenborn identity 匹配。因此在整个指定 rational 定义域上，

    I_V(g_R)=ℳ_(X_p)(R)=A(R)+X_pB(R)。              (1)

这个等式是 formal 一变量表达式在一个 p-adic 值的代入，不是对真实 Ξ_q 建立新的有限处数值关系。

## 4. X_p 的固定下界

分拆非零余类，令 v=v_p(b)≤a−1、ε=M/b，v_p(ε)≥1：

    X_p=M^(-1)Σ_(b=1)^(M−1)c(b)b^(-1)
                    Σ_(n≥0)(−ε)^n B_n。

内和的 n=0 项整，n≥1 项估值至少 n(a−v)−1≥0。故内和整，得到

    v_𝔭(X_p)≥−a−(a−1)=−2a+1。                    (2)

该界并非最优性主张。有限 harmonic sum 也有统一安全界 v_𝔭(H_j)≥−2(a−1)：当 v_p(k)≥a 时 c(k)=0；其余分母 k² 至多损失 2(a−1)。

## 5. 实际 rational entry 的局部 Taylor 界

取 h≥1、N≥0、J=N+h、d≥0，仍用原未归一化输入

    R_ij(t)=t^(d+i+j)D_N(t)^6/D_J(t)，
    D_m(t)=∏_(k=1)^m(t+(Mk)²)， 0≤i,j<h。

置 r=d+i+j+6N−J=d+i+j+5N−h。对非零余类 b+MZ_p，写 x=b(1+εu)，ε=M/b。逐个从 denominator 和 numerator 提出 b² 后，得到

    g_(R_ij)(b+Mu)=c(b)b^(2r+1)U_b(εu)，
    U_b(Z)∈O_(K,𝔭)[[Z]]。

整体符号可吸收进 U_b。这里每个 denominator 的常数项为 (Mk/b)²−1，是单位；其余系数整，所以 reciprocal 的 formal coefficients 全整。numerator 也整。这证明 U_b 的系数整性，而非仅检查它的函数值。

代入 εu 后，第 n 系数估值至少 n(a−v_p(b))。乘 B_n 并积分，n≥1 项仍整，因此

    v_𝔭 I_V[U_b(εu)]≥0。

余类分拆的 1/M 不能省略。于是

    v_𝔭 ℳ_(X_p)(R_ij)
       ≥−a+min_(1≤b<M)(2r+1)v_p(b)
       =−a+(a−1)min(0,2r+1)。                       (3)

c(b) 的可能正赋值或精确消去只会改善该安全界。

## 6. 直接返回 K 中的常数，不假设 X_p=0

既有 monic Laurent 证明已给 B_ij=[X]ℳ_X(R_ij)∈Z。由 (1)，

    A_ij=ℳ_(X_p)(R_ij)−X_pB_ij∈K。

对右边两项分别应用 (2)、(3)，即得开头的 (A)。这是对实际代数常数的估计；没有把真实零关系转移到 p-adic 常数。

若最小 r_00=d+5N−h≥−1，则 (3) 至少为 −2a+1，所以全部 A_ij 由 p^(2a−1) 在该 place 清除，det A 至少有估值 −(2a−1)h。这只是一项充分参数区间。区间之外保留完整 (A)，不推断实际费用必须更大，也不排除进一步相消。

当 a=1 时，所有非零余类都是 units，(3) 对任意 r 均为 −1。因此 M=p≥3 时，这个实际 constant-entry bound 对全部 h,N,d 都成立。

因为 B 整，附带也得到相同的 affine coefficient-wise entry bound。但全系数 Gauss 证书不是使用本常数估计的必要前提；尤其本文没有利用最高 X^h 系数是否为单位来否定 F(0) 的内容。

## 7. 费用与停止点

在 (B) 的参数范围，pure-conductor 清分母对数至多 (2a−1)h log p；这确为线性费用，改善原 Δ_J 对该处的粗成本。

这不是全球结论：p∤M 的真实 rational poles、mixed conductors、正内容、其它实嵌入和归一化后的主率仍须分别处理。选 N/h 的变化也会影响其它解析／算术费用，不能为了落在 (B) 内而当成免费参数调整。

原始目标若反设 Ξ_q=0，可借已审正定化取得 det A≠0；本文的局部 bound 无须该反设便成立。不存在“证明 X_p 非零就证明 Ξ_q 非零”的推论。

原创标准库 QA 只核对有限的 removable-translation 同余、明确 rational constants 的估值及边界参数；全参数结果依据上面的解析余类展开和精确 translation。
