# 全周期双极点辅助族：原关系、完整格与误差独立审定

2026-10-01。结论：原方向规范修正后通过。

初审源 SHA256：`c4ee5c21ce6bc4d66f4d2792dadbec8b87359751f6750cda3261f41ae14fe756`。
最终被审源：`BISECTOR_FULL_PERIOD_DOUBLE_POLE_ZH.md`。
最终 SHA256：`c554b778e98406fd9b604841b5e5064ec53e82edaaaf8e9b80a3225d9d83a2ac`。

## 1. 已修正的实质 period 规范问题

初稿u_q=Σq_a sin(kθ_a)/sinθ_a遗漏原方向权重ν_a。它的period为Σq_aΞ(θ_a)，而前稿原J_r(q)的period为Σq_aν_aΞ(θ_a)。因此原§6直接加回已审J_r(q)时不能声称同一原关系。

作者已在§2恢复ν_a=sinθ_a/sinθ₁，并明确

u_q(k)=Σq_aν_a sin(kθ_a)/sinθ_a，
Ξ_q=(sinθ₁)^−1Σq_aCl₂(θ_a)。

ν_a是原K代数整数，故系数格、periodicity及轮廓估计均不受影响；备选现在使用完全相同的原period。独立逐字节逆替换该规范段落后，SHA256精确恢复初审值，确认其余正文未变。这个修正不能通过暗中替换原有理q来省略。

## 2. 一手 lemma 与独立系数证明

已实际读取 Krattenthaler–Rivoal 作者版《On a linear form for Catalan's constant》，§3 Lemma1，PDF第3页（后续页接续第二条陈述）：

https://rivoal.perso.math.cnrs.fr/articles/catandrews.pdf

其中整数值binomial brick的H阶divided derivative由相应LCM的H次幂清分母。本稿只需H=1的多项式分支；不使用其well-poised系数消去。对本稿需要的全部整数点，包括负整数，Vandermonde恒等式直接给

[ε]binom(x+ε,n)=Σ_(r=1)^n binom(x,n−r)(−1)^(r−1)/r，

故L_n乘该导数为整数。这是本次独立核查的自足证明，不依靠匹配未证hypergeometric specialization。

## 3. 原rational function及Li₁消去

R_n的唯一有限pole是−Mj，j=0,…,n，均为二阶；正整数1,…,n为二重零点，且∞处为O(t^−2)。直接在−Mj取double residue得到正文(a)，每个a_(n,j)>0，因此Q_n为同一个正有理数，独立于q和角。

Σb_(n,j)=0来自∞处没有t^−1项。u_q是mean0周期序列，其部分和有界，所以Σu_q(k)/k由Dirichlet判别收敛；双极点级数及原E绝对收敛。对有限个j分别作完整M倍移位，条件收敛的simple-pole和合法等于同一个Li₁型和值减有限H₁尾。随后Σb=0精确消去它。故(Period)/(A)严格成立，不新增Li₁或更高weight period。

此处先保留有限partial-fraction项再取共同截断极限即可；不需要不合法地重排一个无限条件收敛双重和。

## 4. 全部系数及完整A的整性

在ε=t+Mj处，正文局部表达式的常数为M^−2n binom(n,j)²；B_j(0)为整数，L_nB_j'(0)也为整数。又

D_j'(0)=−(2/M)Σ_(l≠j)1/(l−j)，

因此M L_nD_j'(0)为整数。取ε一次系数精确给M^(2n+1)L_nb_(n,j)∈Z，而a的M^(2n)整性直接可见。

H₂(Mj;q)由L_(Mn)²清分母；H₁由L_(Mn)清分母，且L_n|L_(Mn)。所以整个(A)，包括所有pole移位尾及所有角，确由

D_n=M^(2n+1)L_(Mn)²

清除。原有理q先一次性清固定分母，ν_a均整，因此这是原K的全素理想格。没有只检查residue或用导数lemma擅自删除harmonic-tail的LCM平方。

D_nQ_n=M L_(Mn)²Σ_j binom(n,j)²binom(Mj+n,n)²为正整数。若归一化period系数1，新增Q_n numerator的全部prime均在这个明确整数中；未假设它与A有任何gcd约消。

## 5. 真正周期cotangent轮廓界

K_q(z)在整数k的residue为u_q(k)。mean0消去上下半平面cotangent的常数项，余项按e^−2π|Im z|/M衰减。在半整数竖线上距全部整数至少1/2，常数可统一于所有该竖线及有限个K嵌入。

Re z≥n+1/2时，对i=1,…,n有|z−i|≤|z+Mi|，所以|R_n(z)|≤|z|^−2。用右侧半整数边界及高水平边界闭合，右边界积分趋零，水平边界由cotangent指数衰减消失。左边界向上时轮廓为顺时针，因此正文(C)的负号正确。包围的k≥n+1恰是原E剩余支撑。

在|y|≤n处，每个numerator平方模≤2n²，所有denominator平方模≥n²；至少n/2个j满足j≥n/2，从而额外贡献至少(1+M/2)^n。于是得到n^−2[4/(M+2)]^n，包括n奇数时所需的取整余量。尾部|y|>n直接用|R|≤n^−2，再积分cotangent指数尾，得到正文δ_M及Small。

因此是原rational kernel的全M指数误差，未用单独Beta moment替代原有符号周期和，也没有声称误差本身非零。

## 6. 全部嵌入及period归一化高度

Q_n下界取j=n项，上界用binom(Mj+n,n)≤binom((M+1)n,n)及Σbinom(n,j)²=binom(2n,n)。Stirling给正文两个指数常数，特别Q_n最终≥1。

对每个嵌入，先运输u_q和完整有限尾(A)，再独立使用相应真实周期级数关系。于是|σA_n|=O(Q_n)，而A_n/Q_n的所有共轭有界。这里只在指定嵌入使用未知Ξ_q=0，不将它Galois共轭。

logNorm(D_n)=h_K(2logM+2M)n+o(n)。未归一化时其它h_K−1个嵌入须付Q_n增长。归一化时清分母变成D_nQ_n，指定误差额外除Q_n，两种记账的共同Q_n因子必须一致保留，不能只取缩小误差而漏掉其有限处prime。

## 7. 非零备选的真实rate、域及格

经§1修正，已审J_(r_n)(q)具有同一个Ξ_q。在Ξ_q=0下，A_n≠0则E_n非零；A_n=0则E_n=0，加回最终非零的J_(r_n)使备选非零。两分支的period系数分别Q_n、Q_n+1，均为正有理数。

r_n=floor((Mn−1)/6)，故6r_n+1≤Mn，且3r_n+1≤Mn。原格4M L_(3r_n+1)L_(6r_n+1)整除4M D_n，所以D_n*=4M D_n完整清两分支的代数余项。其它嵌入仍只有O(Q_n+1)上界；归一化使用正整数D_n*c_n，仍在原K，未隐藏新增prime。

加回项真实指数为λ_q^(r_n)，其中λ_q来自已审原方向最大实际角率。故保证的总误差率只能取min{δ_M,(M/6)(−logλ_q)}，取整与固定多项式因子不改指数。这正确支付了备选成本，不能无条件沿用新E的δ_M。

本节解决原反证协议下的最终非零，不证明E_n固有非零或其signed asymptotic。

## 8. 独立精确核算与边界

`audit_full_period_double_pole.py` / `.txt`验证：

- M=3,…,9、n=1,…,4，共28组完整partial-fraction恒等式、Q>0、Σb=0与两条系数整性
- M=3,4,6各n=1,…,5，共15组完整A格，并重得M=4,n=1时Q=13/8、A=−215/144
- M=5、n=1,2,3，在Q(sqrt5)的整数基中直接核验带原ν权重方向的完整余项格

M4反例仅否定无条件删除全部L_(Mn)²，不能作渐近最小分母下界。当前粗范数证书仍不赢；后续若要改善，必须处理完整(A)中的tail共同content，而不只是局部pole系数。
