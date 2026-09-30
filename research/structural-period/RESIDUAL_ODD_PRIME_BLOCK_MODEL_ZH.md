# 奇素数的真实leading矩阵：Lucas首层与干净第二层的有限Gram模型

同一 Catalan residual：[奇素数Gram模型](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)、[精确退化因子](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md)、[无限边缘unit子族](RESIDUAL_ODD_EDGE_UNIT_ZH.md)。一般Q(1)、高层Smith及二次规模奇部收益仍未证明。

2026-09-30。状态：全文已通过独立逐式审定；审稿见 [RESIDUAL_ODD_PRIME_BLOCK_MODEL_REVIEW_ZH.md](RESIDUAL_ODD_PRIME_BLOCK_MODEL_REVIEW_ZH.md)。一般有限域 Gram determinant 是否为 unit 仍未证明。此篇不改已审 p=2、termwise 或 Selberg 结论。

## 0. 目标与已推进范围

固定B≥20、1≤S≤B/20、N=2B、U=N+S−1。仍在反设真实G=a/q、a,q固定下，研究同一个qR及其determinant的奇素数**求和后**消去。

对p>B、B充分大，p²>7B且p∤q。首两层的非整部分不含a/q的generic residue假设，可以用有限Catalan prefix常数、Lucas和Wilson明确写出。

- p²qR modp 的全参数模型只涉及d=floor((N+a)/p)∈{0,1,2}和两个半区
- p≈4B/3的transition首层rank可以严格计算，但它重现已有termwise预算，不是额外gain
- 在更干净的窗口(4B+4S−1)/3<p<2B，p qR的leading determinant等价于一个参数完全在p以内的有限正整数权Gram determinant模p
- 该权可写成binomial权的两个端点Christoffel因子；尚无已证Hahn/Racah乘积公式，实正性不能推出modp非零

## 1. 不隐藏G residue的完整Krawtchouk接口

设f_i=(−1)^i qT_(i+1)=qΣ_(k=0)^i(−1)^k/(2k+1)²−a，ω(i)=Π_i/∏_(j=1)^S(2(i+j)+1)。

同对象的 tail-shift 步骤如下。对 1≤j≤S，
\(T_{i+j}-(-1)^{j-1}T_{i+1}\) 是各
\((2(i+\ell)+1)^{-2}\)（1≤ℓ<j）的有符号有限和。
乘以 \(\Pi_i/(2(i+j)+1)\) 后，每项是 degree≤2B−3 的多项式：
Π 同时含有被除掉的两个 ℓ 因子和一个 j 因子。
因此被 n=N+a≥2B 的差分精确消掉，得到
\[
qR_{a,j}=(-1)^{j-1}\sum_{i=0}^{N+a}\binom{N+a}{i}
f_i\frac{\Pi_i}{2(i+j)+1}.
\]
这里没有更换 minor，也没有忽略一个可能含 p 分母的 rational correction。

令V是U+1阶Krawtchouk取值矩阵，V_(i,k)=K_k(i)，其中

(1−z)^i(1+z)^(U−i)=ΣK_k(i)z^k。

从生成式直接得到V²=2^U I，故V及V⁻¹在所有奇p处都整且可逆。定义
\[
C_f=\left[V^{-1}\operatorname{diag}(\omega(i)f_i)V\right]_{0\le k,l<S}.
\tag{1.1}
\]
与已审Krawtchouk–Cauchy因子化相同，对任意f_i都有
\[
\boxed{(-1)^{S(S-1)/2}q^Sm_{B,S}=2^{SU}F_S^2\det C_f.}
\tag{1.2}
\]
当p>S时，右侧外因子是p单位，所以完整奇p赋值就是v_p(det C_f)。这里是principal compression，不能因整个V可逆而断言compression也可逆。

当p>B，最高pole仅有p而没有p²。置h=(p−1)/2，有
\[
p^2f_i\equiv q(-1)^h A_{\lfloor(2i+1)/p\rfloor}\pmod p,
\quad A_L=\sum_{1\le l\le L,\ l\text{ odd}}\frac{(-1)^{(l-1)/2}}{l^2}.
\tag{1.3}
\]
因为2U+1<5p，实际只需A₀=0、A₁=A₂=1、A₃=A₄=8/9。a项乘p²后消失。

因此p²C_f modp是(1.1)中把f替为两个截断投影

q(−1)^h[1_(i≥h)−(1/9)1_(i≥(3p−1)/2)]

后的精确principal compression。这给一个完整矩阵模型，未假设任何leading rank是generic。

## 2. Lucas按block分组的首层公式

对第a行令n=N+a=d_np+n₀，0≤n₀<p。把i=tp+r分组，0≤r<p。Π_i modp只依赖r，其零点集合为
\[
Z_B=\{h-B,h-B+1,\ldots,h-1\}\pmod p.
\]
对r∉Z_B，所有Cauchy分母也为p单位。用Lucas及(1.3)，
\[
\boxed{p^2qR_{a,j}\equiv q(-1)^{h+j-1}
\sum_{\substack{0\le r\le n_0\\r\notin Z_B}}
\binom{n_0}r\frac{\Pi_r}{2(r+j)+1}
C_{d_n}^{\epsilon_r}\pmod p,}
\tag{2.1}
\]
其中ε_r为r<h或r≥h两个分支，
\[
C_d^-=\sum_{t=0}^d\binom dtA_{2t},\quad
C_d^+=\sum_{t=0}^d\binom dtA_{2t+1}.
\]
所需常数为
\[
(C_0^-,C_0^+)=(0,1),\quad
(C_1^-,C_1^+)=(1,17/9),\quad
(C_2^-,C_2^+)=(26/9,278/75).
\tag{2.2}
\]
最后一个C₂⁺在本参数某些cells上没有实际support，但保留它使代数公式完整。所有分母是固定小整数，B足够大时p不会整除它们。

r∈Z_B的项在p²尺度必消失：Π至少含p²，Cauchy分母最多吃掉一次p，而tail最多为p⁻²，所以净赋值至少−1。

## 3. transition首层的rank：它不是新增内容

在所有行均d_n=1、且p<2B的区间，r∉Z_B恰为

h≤r≤h+p−B−1。

若r_max=U−p<h+p−B−1，全部有效节点数为
\[
K_*=\max(0,U-p-h+1)=\max(0,2B+S-p-h).
\]
在transition区0≤K_*≤S，首层矩阵的rank严格等于K_*。当K_*>0时，首次出现r=h的行之后，有K_*×K_*的Pascal三角块binom(h+u,h+v)，其对角线均为1；右侧Cauchy矩阵满行rank，Π_r与C₁⁺均为p单位。因此rank正好K_*。

这使v_p(q^Sm)至少为−S−K_*，恰好重现相应已知termwise layer。不能把它再次计算为求和后的额外gain。真正新的问题是下一Smith层是否继续降rank。

## 4. 第二层必须处理的Cauchy-pole边界

即使p²qR整体为0，也不能立即只保留r∉Z_B的项。在最左子窗，点
\[
i=(3p-1)/2-j
\]
可能仍≤U，此时Cauchy分母3p吃掉Π的一次p，结合tail p⁻²也贡献p qR的leading term。

为了先得到没有遗漏的干净模型，下文严格限制
\[
\boxed{\frac{4B+4S-1}{3}<p<2B.}
\tag{4.1}
\]
这个条件等价于(3p−1)/2>U+S，排除了全部上述边界点。较宽窗口(4B+2S−1)/3<p≤(4B+4S−1)/3必须另加列局部边界项，不属于下述简化公式。

## 5. 干净第二层的精确signed factorial矩阵

令
\[
K=p-B,\quad n=K-1,\quad h=(p-1)/2,\quad
b=2B-p,\quad\gamma=h-b=(3p-4B-1)/2,\quad d=B-h.
\tag{5.1}
\]
则n=h−d、γ=h−2d+1，且(4.1)保证γ≥2S、d≥1。

第a行原上标是N+a=p+(b+a)，且b+a<h。对有效节点r=h+t、0≤t≤n，binomial只有一次p carry。Wilson精确给
\[
\frac1p\binom{p+b+a}{h+t}
\equiv(-1)^{t+\gamma-a-1}(b+a)!
\frac{(t+\gamma-a-1)!}{(t+h)!}\pmod p.
\tag{5.2}
\]
Π和Cauchy分母给
\[
\frac{\Pi_{h+t}}{2(h+t+j)+1}
\equiv\frac{2^{2B-1}}{t!^2(n-t)!^2(t+j)}\pmod p.
\tag{5.3}
\]
这里用(t+B)!²≡1/(n−t)!² modp；平方消掉Wilson符号。

因此除去明确的非零行因子(b+a)!、列/行符号及公共q2^(2B−1)之后，p qR的leading矩阵为
\[
\boxed{L_{a,j}=\sum_{t=0}^n
\frac{(-1)^t(t+\gamma-a-1)!}
{(t+h)!\,t!^2(n-t)!^2(t+j)}\pmod p.}
\tag{5.4}
\]
本窗内其它terms在p尺度消失，且a/q的常数项乘p后也消失，所以(5.4)没有generic period residue假设。

## 6. 清列分母与Wilson反射：有限Gram等价

先提取共同(t+γ−S)!，行多项式

(t+γ−a−1)!/(t+γ−S)!

的次数为S−1−a，最高系数1。把列分母t+j共同清为(t+1)_S，剩余列多项式构成degree<S的基，其行列式差一个±F_S；这是p单位。

所以det L模p非零，等价于S阶Hankel Gram determinant非零，其暂时的权是
\[
w_0(t)=\frac{(-1)^t(t+\gamma-S)!}
{(t+h)!\,t!\,(t+S)!\,(n-t)!^2}.
\]
由于p−1=2h，Wilson给

1/(t+h)! ≡(−1)^(h−t+1)(h−t)! modp。

外部(−1)^t恰被消掉。再置
\[
\alpha=\gamma-2S\ge0,
\quad\Omega(t)=(t+S+1)_\alpha(n-t+1)_d,
\quad\alpha+d=n+1-2S,
\tag{6.1}
\]
最终得到
\[
\boxed{\det(pqR)\not\equiv0\pmod p
\iff
\det\left[\sum_{t=0}^n\binom nt t^{u+v}\Omega(t)\right]_{0\le u,v<S}
\not\equiv0\pmod p.}
\tag{6.2}
\]
两侧只相差明确的p单位因子。本篇关心unit性，因此不以多余的全局±号掩盖任何p因子。

### factorial和参数均在p内

本窗满足0≤t≤n<h<p，t+h≤n+h=p−1−d<p；t+γ−a−1在0到p−1之间；t+S<p；b+a<p。清分母中的t+j、F_S、n!也全为p单位。没有把带carry的factorial当作unit；唯一binomial carry已在(5.2)显式除p。

## 7. 它接近何种正交族，缺口在哪里

(6.2)是binomial权的两个端点Christoffel变换。其完整权比为
\[
\frac{w(t+1)}{w(t)}=
\frac{(n-t)^2(t+\gamma-S+1)}{(t+1)(t+S+1)(h-t)}.
\tag{7.1}
\]
这是一般三阶有理权比，不能在没有额外恒等式的情况下当作普通Hahn权；本篇没有建立Racah/terminating hypergeometric的乘积求和公式。

也可以在n阶Krawtchouk空间中表示(6.2)：令J_n代表乘以2t，则unit性等价于Ω(J_n/2)的前S阶principal compression为unit。因为n<p、全部Ω(t)是p单位，完整Ω(J_n/2)在F_p上可逆；**这不推出其principal compression可逆**。

实数上Gram权严格为正，故实determinant正；这同样不推出模p非零。真正新的阻塞已经精确收敛为(6.2)的有限域principal determinant，不能用实正性或generic rank略过。

若(6.2)非零，则v_p(q^Sm)=−S，此窗没有额外odd求和消去。若为零，则至少多出一层，需继续Smith分析。当前没有证明哪一种情况对所有参数成立，也没有把单p实验作为证据。
