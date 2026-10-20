# 路线 10：有理系数的 p 进分离、无限圆分层族和调节子恢复

> 阅读维护：2026-10-20。来源：[逐字节原件](../route10_rational_padic_separation.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。本文是新的研究笔记；不声称已经证明 Milnor 猜想 B。

## 0. 这次实际证明的内容

1. 对圆分 Bloch 空间，完整 p 进调节子的 **Q 线性单射性** 可以用有理不可约特征块逐块检测；不必先证明 Q_p 线性单射性。
2. 得到一个一般的首层秩亏证书：若首层矩阵的秩亏小于最小奇有理不可约表示维数，则完整调节子在 Q 上单射。
3. 给出 N=37、p=5 的严格实例：首层矩阵秩 17，小于空间维数 18；但 Q 上的完整调节子仍然单射。
4. 无条件证明以下无限族的完整局部调节子在 Q 上单射：

   - K=Q(zeta_{2^k})，k>=2，取 p=5；
   - K=Q(zeta_{ell^k})，k>=1，其中 ell 为满足 ell-1 是 2 的幂的奇素数；ell!=5 时取 p=5，ell=5 时取 p=7。

   对奇 ell，N=2 ell^k 定义同一个数域，也被覆盖。

5. 从同一标准半移位截面的有限 jet，可以精确恢复 D_p(beta) mod p^M；所需阶数为 (M-2)(p-1)-1。

仍未证明的是从一个指定复嵌入的 D_infinity(beta)=0 向这些 p 进调节子为零的传播。

## 1. 输入定理和规范

设 N>=3，K_N=Q(zeta_N)，G_N=(Z/NZ)^*, c=sigma_{-1}。
令 V_N=B(K_N) tensor Q。

对 a in I_N={1<=a<N/2:(a,N)=1}，定义

$$
\beta_{N,a}=N([\zeta_N^a]-[\zeta_N^{-a}]).
$$


这些元素构成 V_N 的 Q 基。特别地，这是 **完整 Bloch 空间**，并非只取了一个尚未证明等于全空间的圆分子空间。其基定理可由完整 Borel 调节子及奇特征的非零 L(2,chi) 证明；文献见 [BBDJR] Example 4.10，或 [NY] §4。

记 beta_N=beta_{N,1}。则

$$
V_N\cong\mathbb Q[G_N]^-,\qquad
\sigma_a\beta_N=\beta_{N,a},\quad
\beta_{N,-a}=-\beta_{N,a}.
\tag{1.1}
$$


这里负部由 (1-c)/2 截出。注意 (1.1) 是全调节子给出的代数结论，不使用单嵌入 Milnor 猜想。

对 p>3、p 不整除 N，令

$$
K_{N,p}=K_N\otimes\mathbb Q_p,
\quad R_{N,p}=\mathcal O_{K_N}\otimes\mathbb Z_p.
$$


这是可能为多个域之积的未分歧局部代数。完整局部调节子

$$
D_p:V_N\longrightarrow K_{N,p}
$$


为 Q[G_N] 等变映射。Frobenius phi=sigma_p 固定每个 p 上素理想；不能在 p 不完全惰性时把完整目标偷换成一个任意单分量。

GSWZ Lemma 3.1、Proposition 3.2 给出：对这里的整数 Bloch 类，D_p(beta) in p^2 R_{N,p}，且

$$
p^{-2}D_p(\sigma_p\beta_{N,a})
\equiv 2N R_p(\zeta_N^a)\pmod p,
\quad
R_p(z)=\frac{\operatorname{li}_{2,p}(z)}{(z-1)^p},
\quad
\operatorname{li}_{2,p}(z)=\sum_{j=1}^{p-1}\frac{z^j}{j^2}.
\tag{1.2}
$$


这里利用了有限多对数的直接换指标恒等式

$$
\operatorname{li}_{2,p}(z^{-1})
=z^{-p}\operatorname{li}_{2,p}(z),
\quad R_p(z^{-1})=-R_p(z)
$$


以及 p 为奇数。所有首层计算发生在 etale 代数
F_p[X]/Phi_N(X) 中，而不是只选一个可能遗漏信息的因子。

## 2. 有理特征块判据

G_N 是有限交换群，所以奇正则表示是互不相同的有理简单表示之直和：

$$
V_N=\bigoplus_{\mathcal O} V_{\mathcal O}.
$$


下标 O 遍历奇复特征在 Gal(Qbar/Q) 下的轨道。若该轨道的特征阶为 d，则
dim_Q V_O=phi(d)。

### 定理 2.1

给每个 O 选择一个非零向量 gamma_O in V_O。若对每个 O，存在一个 p>3、p 不整除 N，使 D_p(gamma_O)!=0，则组合映射

$$
V_N\longrightarrow\prod_{p\ \text{chosen}} K_{N,p},
\qquad v\longmapsto(D_p(v))_p
$$


在 Q 上单射。

**证明。** 各 D_p 的共同 Q 核是 Q[G_N] 子模。由于简单块互不相同，任何非零核包含某个完整简单块 V_O。它会杀死 gamma_O，与假设冲突。证毕。

可选 gamma_O=e_O beta_N，因为 beta_N 生成奇正则表示，所以每个该向量均非零。为了做整数首层计算，可以清除有理幂等元的分母。

这个判据不声称 tensor Q_p 后仍单射。一个有理简单块可能在 Q_p 上分裂成几个块；检测其中一个块已经排除了整个有理简单块落在核内。

### 定理 2.2：小秩亏判据

令 L_N=direct_sum_{a in I_N} Z beta_{N,a}，r=phi(N)/2。把 (1.2) 在此基下写成首层线性映射

$$
T_{N,p}:L_N/pL_N\longrightarrow R_{N,p}/pR_{N,p}.
$$


令 delta_N 为所有奇有理简单块的最小 Q 维数。若

$$
r-\operatorname{rank}_{\mathbb F_p}T_{N,p}<\delta_N,
\tag{2.1}
$$


则 D_p:V_N->K_{N,p} 在 Q 上单射。

**证明。** 若 Q 核 W 非零，它是一个 Q[G_N] 子模，故 dim_Q W>=delta_N。饱和格 M=W intersect L_N 在 L_N 中为原始子格，所以 M/pM->L_N/pL_N 单射，像维数为 dim_Q W。由于 D_p 在 M 上严格为零，T_{N,p} 杀死该像。因此首层核维数至少 delta_N，与 (2.1) 冲突。这个论证不要求 p 不整除 |G_N|。证毕。

delta_N 有如下显式值：若 4 整除 N，则 delta_N=1；否则

$$
\delta_N=2^{\min_{\ell\mid N,\ \ell\text{ odd prime}}
v_2(\ell-1)-1}.
\tag{2.2}
$$


证明可由单位群的素幂直积分解读取：奇特征必须在至少一个含 -1 的局部 2 主因子上取奇指数，所需特征阶的最小 2 部分为 2^{min v_2(ell-1)}；附加奇阶因子只会增大 Euler phi。4|N 时模 4 的奇二次特征给出一维块。

## 3. N=37、p=5：首层退化仍有 Q 单射

G_37 为 36 阶循环群，2 是生成元。奇有理简单块的特征阶分别为 36、12、4，维数分别为 12、4、2。因此 delta_37=2。

精确模 5 计算给出

$$
\operatorname{rank}T_{37,5}=17,
\qquad \dim V_{37}=18.
$$


由定理 2.2，完整 D_5 在 Q 上单射。并且 ord_37(5)=36，所以这里 5 完全惰性，目标恰是一个局部域；本例确实给出一个 p 进实现的 Q 单射。

### 可人工重构的硬证书

对 a=1,...,18，T 的第 a 列是

$$
74\,\frac{X^a(X^a+1)}{(X^a-1)^3}
\pmod{5,\Phi_{37}(X)}.
$$


选前 17 列以及按以下次序排列的行次数

$$
(3,1,2,5,4,8,9,7,6,10,11,13,12,14,15,16,17),
$$


相应 17x17 子式等于 3 mod 5。残差核的一个非零向量为

$$
(2,1,3,3,4,4,2,4,2,2,3,2,4,1,1,2,4,1).
$$


这同时证明秩 >=17 和 <=17。该核向量在 sigma_5 下的特征值为 3；这是模 5 的特征值，不能把它当作有理表示中的一维特征。

还独立检测了三个有理块。以下向量用 beta_a 的 a=1,...,18 基表示：

$$
\gamma_{36}=2\beta_1-\beta_{10}+\beta_{11},
$$


$$
\gamma_{12}=2\beta_1+\beta_3+\beta_4-\beta_7-\beta_9
+2\beta_{10}-2\beta_{11}-\beta_{12}-\beta_{16},
$$


$$
\gamma_4=\beta_1-\beta_3-\beta_4+\beta_7+\beta_9
+\beta_{10}-\beta_{11}+\beta_{12}+\beta_{16}.
$$


它们分别是非零有理幂等元投影的有理倍数。首层剩余分别满足

$$
[X^3]T(\gamma_{36})=2,
\quad [X^0]T(\gamma_{12})=4,
\quad [X^0]T(\gamma_4)=1
\quad\text{in }\mathbb F_5.
$$


这些结果已通过两种独立的实现交叉核对：直接模 p 多项式算术，与 Q[X]/Phi_N(X) 的 Fraction 算术计算后约化。代码为 route10_orbit_detectors.py；其 Fraction 交叉检查调用既有 route10_jet_checks.py。

## 4. 圆分塔中的旧块和新块

先考虑 K_k=Q(zeta_{ell^k})，ell 为奇素数。兼容选根 zeta_{ell^k}^ell=zeta_{ell^{k-1}}，记

$$
\beta_k=\ell^k([\zeta_{\ell^k}]-[\zeta_{\ell^k}^{-1}]).
$$


对 k>=2，H_k=Gal(K_k/K_{k-1}) 为 ell 阶群，作用为
zeta -> zeta omega^t，0<=t<ell，其中 omega=zeta_{ell}。

二重对数分配公式在每个复嵌入给出

$$
\sum_{t=0}^{\ell-1}D(z\omega^t)=\ell^{-1}D(z^\ell).
$$


由完整 Borel 调节子的单射性，得到 Bloch 群中的 Q 等式

$$
\sum_{\tau\in H_k}\tau\beta_k
=\operatorname{res}_{K_k/K_{k-1}}\beta_{k-1}.
\tag{4.1}
$$


所以旧块投影

$$
e_{\mathrm{old}}\beta_k
=\frac1\ell\operatorname{res}\beta_{k-1},
\quad
e_{\mathrm{old}}=\frac1\ell\sum_{\tau\in H_k}\tau.
\tag{4.2}
$$


对 K_k=Q(zeta_{2^k})，k>=3，同样有 (4.1)(4.2)，把 ell 改为 2。

调节子与数域嵌入相容，K_{k-1} tensor Q_p -> K_k tensor Q_p 单射。所以旧块的非零检测可以从下一层传上来；因子 1/ell 不会破坏非零性。

### 唯一新有理块

若 ell-1=2^e，则

$$
G_{\ell^k}\cong C_{2^e\ell^{k-1}}.
$$


所有奇特征的阶恰属于

$$
2^e,\ 2^e\ell,\ldots,2^e\ell^{k-1}.
$$


每个这样的阶构成一个有理 Galois 轨道。因此 V_k 的新部
(1-e_old)V_k 是一个 Q 简单块，维数为 phi(2^e ell^{k-1})；其余块均由 K_{k-1} 进入。

对 2 的幂，G_{2^k}=C_2 x C_{2^{k-2}}（k>=3），-1 是第一个 C_2 的生成元。奇特征固定第一个因子为负号；新部要求第二个因子上的特征有恰好阶 2^{k-2}。它们也形成一个有理 Galois 轨道，维数 2^{k-3}。k=3 时这就是新出现的另一条奇二次特征。

## 5. 无限族单射定理

### 定理 5.1

以下映射均无条件在 Q 上单射：

$$
D_5:B(\mathbb Q(\zeta_{2^k}))_{\mathbb Q}
\longrightarrow\mathbb Q(\zeta_{2^k})\otimes\mathbb Q_5
\quad(k\ge2),
$$


$$
D_5:B(\mathbb Q(\zeta_{\ell^k}))_{\mathbb Q}
\longrightarrow\mathbb Q(\zeta_{\ell^k})\otimes\mathbb Q_5
\quad(k\ge1,\ \ell-1=2^e,\ \ell\ne5),
$$


$$
D_7:B(\mathbb Q(\zeta_{5^k}))_{\mathbb Q}
\longrightarrow\mathbb Q(\zeta_{5^k})\otimes\mathbb Q_7
\quad(k\ge1).
$$


这里 ell 总是假定为奇素数。定理不假定此类素数有无穷多个；即使只用 ell=3、5 或 17，也已经得到无限多个 conductor。

### 证明第一步：有限多对数的两个简单形式

在 F_5(z) 中，直接分解可得

$$
\operatorname{li}_{2,5}(z)
=z+4z^2+4z^3+z^4
=z(z+1)(z-1)^2,
\quad
R_5(z)=\frac{z(z+1)}{(z-1)^3}.
\tag{5.1}
$$


在 F_7(z) 中，

$$
\operatorname{li}_{2,7}(z)
=z+2z^2+4z^3+4z^4+2z^5+z^6
=z(z+1)(z-1)^2(z^2+3z+1),
$$


$$
R_7(z)=\frac{z(z+1)(z^2+3z+1)}{(z-1)^5}.
\tag{5.2}
$$


### 第二步：基底层

对 ell-1 为 2 幂的奇素数，V_1 只有一个有理简单块。若 ell!=5，则 (5.1) 在任何 primitive ell 次根处非零：它既不是 0、1，也不是 -1。由 (1.2)，D_5(beta_1)!=0，所以 V_1 上单射。

ell=5、p=7 时，primitive 五次根的 F_7 次数为 4，因为 ord_5(7)=4。R_7 的零点除了 0、-1 外来自二次式 z^2+3z+1，因此不能是 primitive 五次根。这证明基底层非零。

对于 2 幂族，基底 K_2=Q(i) 的 Bloch 空间为一维，(5.1) 在 i 处非零。

### 第三步：奇素数 ell 的新块，p=5

假设 k>=2，且新简单块被 D_5 杀死。则 D_5(beta_k) 属于旧部，即为 H_k 不变量。由于 G 交换，D_5(sigma_5 beta_k) 也不变。除以 25 后约化，由 (1.2)，R_5(zeta_{ell^k}) 在 H_k 下不变。

把 etale 代数映入 Fbar_5。一个 primitive ell^k 次根 z 将使

$$
R_5(z)=R_5(z\omega)=\cdots=R_5(z\omega^{\ell-1})=A.
$$


因此 ell 个不同点均为多项式

$$
F_A(X)=X(X+1)-A(X-1)^3
$$


的根。

若 ell>3，deg F_A<=3<ell，矛盾。F_A 不可能是零多项式。

若 ell=3，则 A=0 时次数不足 3。A!=0 时，三个根组成 mu_3 的一个陪集，因此 F_A 必为 -A(X^3-z^3)。但 F_A 的 X^2、X 系数分别是 1+3A、1-3A，其和为 2!=0 in F_5，不可能同时消失。仍矛盾。

所以每层新简单块都被 D_5 非零检测。

### 第四步：ell=5 的新块，p=7

同样，若新块消失，则 R_7 在一个含五个不同点的 mu_5 陪集上恒定为 A。这迫使

$$
X^4+4X^3+4X^2+X-A(X-1)^5
$$


为 X^5-z^5 的倍数。其 X^4、X^3 系数分别为
1+5A、4-10A；前者的两倍加后者为 6!=0 in F_7，不可能同时为零。矛盾。

### 第五步：2 幂的新块

H_k 的非平凡元使 z->-z。由 (5.1) 在 F_5(z) 中直接算得

$$
R_5(z)-R_5(-z)
=\frac{2z(z^4+z^2+1)}{(z-1)^3(z+1)^3}.
\tag{5.3}
$$


对 primitive 2^k 次根，k>=3，有 z!=+-1 且

$$
z^4+z^2+1=\frac{z^6-1}{z^2-1}\ne0,
$$


因为 2^k 不整除 6。因此首层像不为 H_k 不变量，新简单块不可能被 D_5 杀死。

### 第六步：归纳收尾

基底层已检测到；每个新层的唯一新简单块非零；旧块由 (4.2) 与调节子的函子性继承非零。定理 2.1 于是给出每一有限层 V_k 上的 Q 单射。证毕。

### 范围说明

- 以上是完整 B(K)_Q 的结果，因 primitive 基定理而覆盖每个有理方向。
- 对多个 p 上分量的数域，结论涉及完整 K tensor Q_p，不自动给某个指定单分量的单射。
- 这不声称一般 N 已有一个可无条件选出的分离素数。
- 非 Fermat 素数 ell 的新层一般包含多个有理简单块；有理函数次数只排除了新部全部消失，不能自动逐块分离。这是此证明不能直接推广到任意素数的准确位置。

### 推论 5.2：3 幂族的整数格同构

对 N=3^k（k>=1），令 S=O_{K_N} tensor Z_5，并令
L_N=direct_sum_{a in I_N} Z beta_{N,a}。则有更强的无条件结论：

$$
5^{-2}D_5:L_N\otimes\mathbb Z_5\xrightarrow{\ \sim\ }S^-,
\qquad S^- = \{x\in S: \sigma_{-1}x=-x\}.
\tag{5.4}
$$


特别地，tensor Q_5 后的完整局部调节子在整个负部上是同构。

**证明。** 5 在 Q(zeta_{3^k}) 中完全惰性。事实上，5 mod 3 的阶为 2，且
v_3(5^2-1)=v_3(24)=1；逐层提升给

$$
\operatorname{ord}_{3^j}(5)=2\cdot3^{j-1}\quad(j\ge1).
$$


G_N 的阶为 2*3^{k-1}，与 5 互素，所以 F_5[G_N] 为半单代数。其奇简单块按特征阶
2、2*3、...、2*3^{k-1} 分解。j>=1 时，多项式 Phi_{2*3^j} 在 F_5 上不可约，因为

$$
\operatorname{ord}_{2\cdot3^j}(5)
=\varphi(2\cdot3^j)=2\cdot3^{j-1}.
$$


j=0 的 Phi_2 是一次式。因此每个奇有理简单块约化后仍是一个简单块，且各块互不相同。

现在直接在 F_5 上重复定理 5.1 的塔归纳。基底 N=3 的首层像非零；旧块由 (4.2) 传上来，因子 1/3 是 5 单位，且下层到上层的整数环嵌入模 5 后仍单射。新块是唯一的 F_5 简单块，第三步中 R_5 在 mu_3 陪集上不可能恒定的论证说明该块未被首层映射杀死。由于简单性，首层映射在该块上单射。因此 T_{N,5} 在整个 L_N/5L_N 上单射。

源与目标 S^-/5S^- 的 F_5 维数同为 phi(N)/2。映射
5^{-2}D_5 circ sigma_5 的约化正是 T_{N,5}，因此其矩阵行列式为 5 单位，给出整数格同构。sigma_5 本身是 L_N 的格自同构，故可去掉此 Frobenius twist，得到 (5.4)。证毕。

## 6. 从有限 jet 恢复完整局部调节子

此节直接使用已审查的标准半移位截面条件，并要求 beta 属于整数圆分格 L_N，或更一般地属于 p 整圆分格 L_N tensor Z_(p)。这确保 D_p(beta) in p^2 S；不能对任意有 p 分母的 V_N 元素直接使用此整性断言。固定一个 p 上分量 E，整数环 S，未分歧 Frobenius phi。令

$$
H(h)=H_\beta(h),\quad D=D_p(\beta),\quad
C=\frac{\varphi(D)-p^2D}{p},
$$


$$
L(h)=\log\frac{\varphi(H)((1+h)^p-1)}{H(h)^p},
\quad
g(h)=\frac h{\log(1+h)}=\sum g_nh^n.
$$


GSWZ 的截面条件在 m=1 为

$$
Cg(h)+hL(h)\in pS[[h]].
\tag{6.1}
$$


已证的对数倒数系数引理给出

$$
v_p(g_{m(p-1)})=-m,
\quad p^m g_{m(p-1)}\equiv(-1)^m\pmod p.
$$


取 (6.1) 的 h^{m(p-1)} 系数，并除以非零 g_{m(p-1)}，得到

$$
\boxed{
C\equiv
-\frac{[h^{m(p-1)-1}]L(h)}{g_{m(p-1)}}
\pmod{p^{m+1}S}.
}
\tag{6.2}
$$


由于 phi-p^2 是 S 上可逆的 Q_p 线性算子，而且其逆保持 S，

$$
\boxed{
D\equiv
-p(\varphi-p^2)^{-1}
\left(\frac{[h^{m(p-1)-1}]L(h)}{g_{m(p-1)}}\right)
\pmod{p^{m+2}S}.
}
\tag{6.3}
$$


若 phi 的阶为 f，可显式使用

$$
(\varphi-p^2)^{-1}
=\frac{\sum_{j=0}^{f-1}p^{2j}\varphi^{-j-1}}{1-p^{2f}}.
$$


分母是 p 单位。对 M>=3，令 m=M-2，则 D mod p^M 只需 H 的 (M-2)(p-1)-1 阶 jet；M<=2 时 D 已知为零模 p^M。无需以一个数值误差不明的 p 进极限代替严格精度；误差直接属于 p^M S。

第 2–5 节的表示论、trace 规范、有限域有理函数次数论证，已由另一位研究代理独立逐项审查；N=37 的秩与子式还由独立循环多项式实现复核。

## 7. 外部定理边界与尚未完成的复桥梁

[BBDJR] Proposition 4.17 / Remark 4.18 证明圆分 Artin 块的 p 进 Beilinson 公式；其中一般非零性另列为 Conjecture 3.18(4)，不能把公式误读为已经证明所有 p 进调节子非零。[JN] §3.6 将完整 Q_p localization 核与 Schneider 型条件相联系。

本文第 2、5 节利用的是较弱的 Q 系数需求，实际避开了在这些无限族中先证明所有 Q_p 特征因子非零的要求。

然而对任意所覆盖的数域，若要由此完成 Milnor，还必须证明

$$
D_\infty(\beta)=0\quad\Longrightarrow\quad D_p(\beta)=0
$$


在本节已经选定的 p 上成立。等价地，可使用已证标准截面整性等价，证明原关系强制 H_beta 在该 p 上整。正实方向的复径向极限、整数 Stokes 跳跃、一般 p 进局部 K_3 同构，都不能单独替代这一步。

## 8. 已具体核算的两种跨实现尝试

### 8.1 从一个实关系向圆分塔上方提升

设 N=ell^k，N'=ell*N，处于第 4 节的塔中。对低层的整数方向 beta，令 beta^up 为相应高层 primitive 方向的完整 H-trace。式 (4.1) 给

$$
\beta^{\rm up}=\operatorname{res}\beta
\quad\text{in }B(K_{N'})_{\mathbb Q},
\qquad D_\infty(\beta^{\rm up})=D_\infty(\beta).
\tag{8.1}
$$


所以原实关系确实可无条件提升。这里没有使用 G_N 稳定性。但是提升类完全落在旧部，
(1-e_old) beta^up=0；高层中已经分离的新简单块在这个提升方向上根本没有分量。

这不是仅仅表示论上的说明：同一半移位乘积也有精确恒等式。用 P_beta(q) 表示配套 Borel 笔记中的真实乘积，则逐项使用

$$
\prod_{j=0}^{\ell-1}(1-u z\omega_\ell^j)=1-u^\ell z^\ell
$$


得到

$$
P_{\beta^{\rm up}}(q)=P_\beta(q^\ell)^\ell,
\quad
\Gamma_{\beta^{\rm up}}(t)=\ell\Gamma_\beta(\ell t),
\quad
H_{\beta^{\rm up}}(h)=H_\beta((1+h)^\ell-1)^\ell.
\tag{8.2}
$$


第一式中外部 ell 次幂来自 beta 的 N 规范从 N 变为 ell*N；不能遗漏。leading action 在这个变换下不变，正好与 (8.1) 一致。
这里 P、Gamma、H 使用各层显示的符号表示；(8.1) 是 Bloch 类的等式，不能据此把依赖该表示的两个截面直接认作同一个形式级数。

若 p 不整除 ell，则 h->(1+h)^ell-1 在 Z_p[[h]] 中具有整数逆变换，且取 ell 次幂是 1+hS[[h]] 的自同构。因此

$$
H_{\beta^{\rm up}}\text{ 在 }p\text{ 处整}
\quad\Longleftrightarrow\quad
H_\beta\text{ 在 }p\text{ 处整}.
\tag{8.3}
$$


整数环扩张不会改变这个结论，因为下层局部域与上层整数环的交仍是下层整数环。故这种确实由原关系强制的 trace 提升既没有引入新的特征方向，也没有改善局部整性。若转而要求某个未取 trace 的独立高层方向也有零实周期，就需要新的论证；不能从 (8.1) 得出。

### 8.2 消去 Frobenius 的系数作用之后

固定任意 p 不整除 N，并令 f=ord_N(p)、P=p^f，于是 sigma_p^f=id。即使 p 本身没有分裂，f 次 Frobenius 的系数作用也已消失。真实迭代商与普通缺陷为

$$
Q_{\beta,P}(t)=\frac{P_\beta(e^{-Pt})}{P_\beta(e^{-t})^P},
\qquad L_{\beta,P}(t)=\Gamma_\beta(Pt)-P\Gamma_\beta(t).
$$


精确 median 公式给

$$
\log Q_{\beta,P}(t)
=\frac{i(P-P^{-1})D_\infty(\beta)}t
+\operatorname{Med}L_{\beta,P}(t).
\tag{8.4}
$$


所以 D_infinity(beta)=0 确实完全消去了这个已闭合的 Frobenius 商的复 action。另一方面，自含 Borel 公式直接给

$$
\widehat L_{\beta,P}(\xi)
=P\widehat\Gamma_\beta(P\xi)-P\widehat\Gamma_\beta(\xi),
\qquad [t^n]L_{\beta,P}=(P^n-P)[t^n]\Gamma_\beta.
\tag{8.5}
$$


对非零整数方向，若原首 Borel 极点为 A、留数为 r_0，则新的首极点为 A/P、留数仍为 r_0，不可去。这个结论同时适用于选 p=5 的 3 幂族；取 f=2*3^{k-1} 即可把系数 Frobenius 完全闭合，但不会由此得到有限处的 Dwork 整系数同余。

本次没有从 (8.1) 或 (8.4) 推出任何新增的 p 进零关系。所缺的具体一步仍是由 (8.4) 中的零 action，证明同一 H_beta 满足 p 进整性条件；(8.5) 已排除将这一步替换为普通复收敛的推断。没有将该未证传播另取名称后当作新定理使用。

## 参考文献

- [GSWZ] Garoufalidis–Scholze–Wheeler–Zagier, *The Habiro ring of a number field*, arXiv:2412.04241v2, Lemma 3.1, Proposition 3.2, Definition 1.3, Theorem 10. https://arxiv.org/html/2412.04241v2
- [BBDJR] Besser–Buckingham–de Jeu–Roblot, *On the p-adic Beilinson conjecture for number fields*, arXiv:0707.3682v2, Example 4.10, Proposition 4.17, Remark 4.18, Conjecture 3.18. https://arxiv.org/pdf/0707.3682
- [NY] Neumann–Yang, *Rationality problems for K-theory and Chern-Simons invariants of hyperbolic 3-manifolds*, §4. https://www.math.columbia.edu/department/neumann/preprints/cs2.pdf
- [JN] Johnston–Nickel, *On the p-adic Beilinson conjecture and the equivariant Tamagawa number conjecture*, arXiv:1904.03010, §3.6. https://arxiv.org/pdf/1904.03010
