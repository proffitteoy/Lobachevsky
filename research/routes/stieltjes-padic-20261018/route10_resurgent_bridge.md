# 路线 10 的复侧接口：标准截面的完整 Borel 变换与忠实 Stokes 乘子

日期：2026-10-18。与配套笔记 route10_padic_notes.md 使用同一个半移位 Pochhammer 截面。

**状态。** 本文给出一般 \(N\) 的显式 Borel 变换、全部 Stokes 跳跃、首个实际极点及精确大阶增长；再由已发表的重求和定理，把真实圆分乘积与该截面的 median 重求和精确对应。没有证明 Milnor 猜想，也没有把指定复调节子的消失提升为有限处整性。

与仓库已有有限阶模性异常论证相比，这里处理的是同一截面的完整 Borel 平面和全部 Stokes 数据，并明确说明这些数据的整数性为何不能充当所缺的跨实现桥梁。

## 1. 固定对象与 Borel 正规化

固定 \(N\ge3\)，令 \(K=\mathbb Q(\zeta_N)\)，

\[
I_N=\{1\le a<N/2:(a,N)=1\},\qquad
\beta=N\sum_{a\in I_N}c_a([\zeta_N^a]-[\zeta_N^{-a}]),\qquad c_a\in\mathbb Z.
\]

沿用符号求值

\[
\langle F,\beta\rangle=N\sum_a c_a(F(\zeta_N^a)-F(\zeta_N^{-a})).
\]

所选复嵌入满足

\[
D_\infty(\beta)=4N\sum_a c_a\Lambda(\pi a/N),\qquad
\langle\operatorname{Li}_2,\beta\rangle=iD_\infty(\beta).
\]

同一个标准截面的对数为

\[
\Gamma_\beta(t)=
-\sum_{j\ge1}\frac{B_{2j}(1/2)}{(2j)!}
\langle\operatorname{Li}_{2-2j},\beta\rangle t^{2j-1},\qquad
F_\beta(t)=e^{\Gamma_\beta(t)},\qquad
H_\beta(h)=F_\beta(-\log(1+h)).
\]

这里的 Borel 变换约定为

\[
\mathcal B\left(\sum_{n\ge1}\gamma_nt^n\right)(\xi)
=\sum_{n\ge1}\gamma_n\frac{\xi^{n-1}}{(n-1)!}.
\tag{1.1}
\]

因此对应的 Laplace 积分没有额外的 \(1/t\) 因子：

\[
\mathcal S_\theta\Gamma(t)=
\int_0^{\infty e^{i\theta}}e^{-\xi/t}\mathcal B\Gamma(\xi)\,d\xi.
\tag{1.2}
\]

## 2. 完整 Borel 公式

### 定理 2.1

记 \(\widehat\Gamma_\beta=\mathcal B\Gamma_\beta\)。在原点附近有

\[
\boxed{
\widehat\Gamma_\beta(\xi)=
\frac{iN}{4\pi^2}
\sum_{a\in I_N}c_a
\sum_{k\ge1}\frac{(-1)^{k-1}}{k^2}
\left[
\cot\left(\frac{\pi a}{N}+\frac{\xi}{4\pi k}\right)
+\cot\left(\frac{\pi a}{N}-\frac{\xi}{4\pi k}\right)
\right].
}
\tag{2.1}
\]

右侧在离开其极点集合的每个紧集上一致收敛，因而给出整个复平面上的亚纯延拓。所有可能的非零极点位于

\[
\omega_l=\frac{4\pi^2l}{N},\qquad l\in\mathbb Z\setminus\{0\},
\]

且至多为简单极点。

**证明。** 用

\[
-\frac{B_{2j}(1/2)}{(2j)!}
=\frac{2(-1)^{j-1}}{(2\pi)^{2j}}
\sum_{k\ge1}\frac{(-1)^{k-1}}{k^{2j}}
\]

及

\[
\sum_{m\ge0}\operatorname{Li}_{-2m}(z)
\frac{(-1)^mu^{2m}}{(2m)!}
=\frac12\left(
\frac{ze^{iu}}{1-ze^{iu}}+
\frac{ze^{-iu}}{1-ze^{-iu}}
\right).
\tag{2.2}
\]

式 (2.2) 可先在 \(|z|<1\) 由绝对收敛级数推出，再解析延拓到所用的非平凡根单位；也可以直接把两边看作 \(u=0\) 附近的解析函数。

对 \(z=e^{i\theta}\)，有

\[
\operatorname{Li}_0(e^{iv})=-\frac12+\frac i2\cot(v/2).
\]

将 \(z\) 与 \(z^{-1}\) 按本笔记的反对称系数配对后，(2.2) 正好给出 (2.1)。例如常数项核对为

\[
\widehat\Gamma_\beta(0)=
\frac{iN}{24}\sum_a c_a\cot(\pi a/N)
=\frac1{24}\langle\operatorname{Li}_0,\beta\rangle,
\]

与 \(B_2(1/2)=-1/12\) 相符。

在固定紧集上，充分大的 \(k\) 使两个 cot 的自变量落在远离其极点的固定邻域，故对应项一致为 \(O(k^{-2})\)。余下只有有限个 \(k\)。逐项的极点条件给

\[
\xi=4\pi^2k(m\pm a/N),\qquad m\in\mathbb Z,
\]

从而得到所述格点；固定格点只收到有限个约数 \(k\) 的贡献。证毕。

## 3. 全部留数与整数 Stokes 乘子

将 \(c\) 延拓为整数值奇周期函数 \(\widetilde c:\mathbb Z\to\mathbb Z\)：

\[
\widetilde c(a)=c_a,\qquad
\widetilde c(N-a)=-c_a,\qquad
\widetilde c(r)=0\quad\text{若 }(r,N)>1.
\]

对 \(l\ge1\) 设

\[
R_\beta(l)=\sum_{k\mid l}\frac{(-1)^{k-1}}k\,
\widetilde c(l/k).
\tag{3.1}
\]

### 定理 3.1

全部正实留数精确为

\[
\boxed{
\operatorname{Res}_{\xi=\omega_l}\widehat\Gamma_\beta(\xi)
=-\frac{iN}{\pi}R_\beta(l).
}
\tag{3.2}
\]

负实留数由偶性得到：在 \(-\omega_l\) 的留数是 (3.2) 的负数。

对于 \(t>0\)，以 \(\mathcal S_+\)、\(\mathcal S_-\) 分别表示沿正实轴上侧和下侧的 lateral Laplace 值。本笔记固定 **下侧减上侧** 的跳跃顺序，则

\[
\boxed{
\mathcal S_-\Gamma_\beta(t)-\mathcal S_+\Gamma_\beta(t)
=2N\sum_{r\ge1}\widetilde c(r)\log(1+X^r),
\qquad X=e^{-4\pi^2/(Nt)}.
}
\tag{3.3}
\]

因此乘法跳跃为

\[
\boxed{
\exp(\mathcal S_-\Gamma_\beta-\mathcal S_+\Gamma_\beta)
=\mathcal U_\beta(X)
:=\prod_{r\ge1}(1+X^r)^{2N\widetilde c(r)}
\in1+X\mathbb Z[[X]].
}
\tag{3.4}
\]

式 (3.4) 的整数性对每个整数方向 \(c\) 自动成立，完全不需要假设 \(D_\infty(\beta)=0\)。

**证明。** (2.1) 中第二个 cot 在

\[
\xi=4\pi^2k(m+a/N)
\]

的留数是 \(-4\pi k\)，第一个 cot 在相应正实极点的留数是 \(+4\pi k\)。收集给定 \(l\) 的全部因子分解 \(l=k(Nm\pm a)\)，即得 (3.2)。

沿任何固定非实射线，两个 cot 的自变量不会经过极点，且其模有一个与射线参数无关的上界。结合 \(\sum k^{-2}<\infty\)，Borel 变换在该射线上有界，因此 (1.2) 的 Laplace 积分收敛于相应半平面。

通过正实轴变形路径时，下侧减上侧给 \(+2\pi i\) 倍留数，所以 (3.2) 给出

\[
\mathcal S_-\Gamma_\beta-
\mathcal S_+\Gamma_\beta
=2N\sum_{l\ge1}R_\beta(l)X^l.
\tag{3.5}
\]

无限留数求和合法：若 \(M=\max_r|\widetilde c(r)|\)，则

\[
|R_\beta(l)|\le M\sum_{k\mid l}\frac1k\le M(1+\log l),
\]

故在 \(|X|<1\) 绝对收敛。也可将变形先截断在半整数格点半径 \((j+1/2)4\pi^2/N\)；该弧线远离所有极点，cot 级数至多为 \(O(\log j)\)，而 Laplace 核指数衰减，弧积分趋于零。

对 (3.5) 按 \(l=kr\) 重排：

\[
\sum_{l\ge1}R_\beta(l)X^l
=\sum_{r\ge1}\widetilde c(r)
\sum_{k\ge1}\frac{(-1)^{k-1}}kX^{kr}
=\sum_{r\ge1}\widetilde c(r)\log(1+X^r).
\]

这给 (3.3)。整数指数的每个 \((1+X^r)\) 及其逆都在 \(\mathbb Z[[X]]\) 中；固定次数只涉及有限多个 \(r\)，所以无限乘积给 (3.4)。证毕。

## 4. Stokes 数据忠实保留原方向，并给精确大阶增长

### 定理 4.1

若 \(c\ne0\)，令

\[
a_0=\min\{a\in I_N:c_a\ne0\},\qquad
A=\frac{4\pi^2a_0}{N}.
\]

则 \(\widehat\Gamma_\beta\) 在开圆盘 \(|\xi|<A\) 全纯，在 \(\xi=\pm A\) 均有不可去的简单极点，且

\[
\operatorname{Res}_{\xi=A}\widehat\Gamma_\beta
=-\frac{iN}{\pi}c_{a_0}.
\tag{4.1}
\]

特别地，

\[
\mathcal U_\beta(X)=1+2Nc_{a_0}X^{a_0}+O(X^{a_0+1}),
\tag{4.2}
\]

所以映射 \(c\mapsto\mathcal U_\beta\) 是单射。

写 \(\gamma_{2j-1}=[t^{2j-1}]\Gamma_\beta\)，有

\[
\boxed{
\gamma_{2j-1}
\sim
\frac{2iN c_{a_0}}\pi
\frac{(2j-2)!}{A^{2j-1}}
\quad(j\to\infty).
}
\tag{4.3}
\]

因而 \(\Gamma_\beta\)、\(F_\beta\) 和 \(H_\beta\) 的普通复收敛半径全为零。这个结论在假设 \(D_\infty(\beta)=0\) 后仍然成立。

**证明。** 对 \(l<a_0\)，(3.1) 中每个正整数 \(l/k<a_0\)，所以所有项为零。在 \(l=a_0\) 时，只有 \(k=1\) 能贡献，故 \(R_\beta(a_0)=c_{a_0}\ne0\)。这证明首极点和 (4.2)；单射亦可对两个方向之差使用同一论证。

设 \(r_0=-iNc_{a_0}/\pi\)。去除两首极点后，

\[
\widehat\Gamma_\beta(\xi)
-\left(\frac{r_0}{\xi-A}-\frac{r_0}{\xi+A}\right)
\]

在一个半径严格大于 \(A\) 的圆盘中全纯。括号内等于

\[
-\frac{2r_0}{A}\frac1{1-\xi^2/A^2}.
\]

用 Cauchy 系数估计控制余项，再乘回 (1.1) 的阶乘，即得 (4.3)。

阶乘增长使 \(\Gamma_\beta\) 不收敛。如果 \(F_\beta\in1+tK[[t]]\) 收敛，则其解析对数亦在原点附近收敛，与 \(\log F_\beta=\Gamma_\beta\) 矛盾。变量 \(h=e^{-t}-1\) 是原点处的解析可逆变换，所以 \(H_\beta\) 也不收敛。证毕。

### 推论 4.2：同一 Borel 截面不能直接作为 G-function / D-finite source

对每个非零 \(c\)，\(\widehat\Gamma_\beta\) 不满足任何 \(\mathbb C(\xi)\) 上的非零线性微分方程。

**证明。** 取任意奇素数 \(\ell\nmid a_0c_{a_0}\)。对 \(l=a_0\ell\)，将约数 \(k\) 分成整除 \(a_0\) 与含有 \(\ell\) 两类，得到

\[
R_\beta(a_0\ell)
=\sum_{k\mid a_0}\frac{(-1)^{k-1}}k\,
\widetilde c(a_0\ell/k)
+\frac1\ell R_\beta(a_0).
\]

第一项为 \(\ell\) 整，第二项为 \(c_{a_0}/\ell\)，故
\(v_\ell(R_\beta(a_0\ell))=-1\)，特别地它非零。于是有无限多个实际有限极点，不需要先选择某个等差数列中的素数。一个有理函数系数线性微分方程的任意局部分支，只能在方程系数的极点及最高阶系数的零点处具有有限奇点；这些点只有有限多个。矛盾。

若只排除 \(\overline{\mathbb Q}(\xi)\) 上的 D-finite，甚至首极点 \(A=4\pi^2a_0/N\) 的超越性就已足够。以上限制只针对这里的同一 Borel 截面，不排除另行构造具有不同全局结构的 source。

### 推论 4.3：Stokes 对数的素数幂分母

更一般地，对任意奇素数 \(p\nmid a_0c_{a_0}\) 和 \(m\ge1\)，有

\[
v_p(R_\beta(a_0p^m))=-m.
\tag{4.4}
\]

**证明。** 因为 \(p\nmid a_0\)，每个约数唯一写为 \(kp^j\)，其中 \(k\mid a_0\)、\(0\le j\le m\)。由 \(p\) 为奇数，

\[
R_\beta(a_0p^m)=
\sum_{j=0}^m p^{-j}
\sum_{k\mid a_0}\frac{(-1)^{k-1}}k
\widetilde c(a_0p^{m-j}/k).
\]

每个内和都 \(p\) 整；\(j=m\) 的内和等于 \(R_\beta(a_0)=c_{a_0}\)，是 \(p\) 单位。因此唯一最坏赋值为 \(-m\)。证毕。

所以对 \(p\nmid2Na_0c_{a_0}\)，Stokes 对数 \(2N\sum_lR_\beta(l)X^l\) 在次数 \(a_0p^m\) 的系数恰有 \(p^m\) 分母，而其指数 \(\mathcal U_\beta\) 仍全部整。这再次表明必须对同一个被使用的对象计算有限处费用。

## 5. 真实乘积的精确 median 重求和

考虑真实半移位乘积

\[
\mathcal P_{\beta,1/2}(e^{-t})
=\prod_a
\left(
\frac{(e^{-t/2}\zeta_N^a;e^{-t})_\infty}
{(e^{-t/2}\zeta_N^{-a};e^{-t})_\infty}
\right)^{Nc_a},\qquad t>0.
\]

其对数使用从 \(t\to+\infty\) 时对数为零确定的连续分支。令

\[
\operatorname{Med}\Gamma_\beta
=\frac12(\mathcal S_+\Gamma_\beta+\mathcal S_-\Gamma_\beta).
\]

### 定理 5.1

有精确等式

\[
\boxed{
\log\mathcal P_{\beta,1/2}(e^{-t})
=-\frac{iD_\infty(\beta)}t
+\operatorname{Med}\Gamma_\beta(t),\qquad t>0.
}
\tag{5.1}
\]

这里不是只声明每个固定有限阶的渐近等式。

**证明及外部定理的适用条件。** 使用 Fantini–Rella，*Modular resurgence, q-Pochhammer symbols, and quantum operators from mirror curves*，arXiv:2506.08265v2，2026-04-01，Theorem 3.9，公式 (58)：

<https://arxiv.org/html/2506.08265v2>

该定理的对象是

\[
f_{k,N}(y)=\log(\zeta_N^k;e^{2\pi iy})_\infty,
\qquad \Im y>0,
\]

其 median 重求和与真实函数之差是

\[
-\tfrac12\left[g_{k,N}(-1/(Ny))+g_{N-k,N}(-1/(Ny))\right].
\tag{5.2}
\]

(5.2) 关于 \(k\leftrightarrow N-k\) 对称，因此对任何反对称权重 \(\widetilde c\) 都精确相消。这里不需要权重本身为一个 Dirichlet character，也不需要 primitive character 假设；直接将原定理按整数系数线性组合即可。这也与该文 Theorem 4.2 的奇特征情形一致。

令 \(y=it/(2\pi)\)，得到未移位反对称乘积的精确 median 等式。再使用逐项乘积恒等式

\[
(e^{-t/2}z;e^{-t})_\infty
=\frac{(z;e^{-t/2})_\infty}{(z;e^{-t})_\infty}.
\tag{5.3}
\]

其对数是未移位对数在 \(t/2\) 与 \(t\) 之差。两个常数项相消，leading dilogarithm 项之差是 \(-iD_\infty(\beta)/t\)，而余级数之差恰为本笔记的 \(\Gamma_\beta\)，因为

\[
B_{2j}(1/2)=(2^{1-2j}-1)B_{2j}.
\]

Laplace 重求和与这种有限线性组合及正实缩放相容，故得 (5.1)。证毕。

**不能混用的原文结论。** 同一 2026 年版本关于对偶函数 \(g_{k,N}\) 的完整 Borel–Laplace 重构仍写作 Conjecture 5，其 Theorem 4.4 以该猜想为前提。本证明只用已证 Theorem 3.9 的 \(f_{k,N}\) 方向；没有调用那项尚未证明的对偶重构。

由 (5.1)，原有理关系的确推出一个比“有限阶渐近”更精确的复侧结论：

\[
D_\infty(\beta)=0
\quad\Longrightarrow\quad
\mathcal P_{\beta,1/2}(e^{-t})
=\exp(\operatorname{Med}\Gamma_\beta(t))
\quad(t>0).
\tag{5.4}
\]

但 (3.4)、(4.1) 表明，median 重求和的精确性与非平凡 Stokes 跳跃完全相容；(5.4) 不能改写为两个 lateral 重求和值相等。

## 6. 与有限处首分母定理的真正关系

上一笔记已证明：若 \(p\ge5\)、\(p\nmid N\)，并在某个 \(\mathfrak p\mid p\) 有

\[
s=v_\mathfrak p(D_p(\beta))<\infty,
\]

则 \(H_\beta(h)\) 的首个非整系数位于

\[
d=(s-1)(p-1)-1,
\]

且它的赋值恰为 \(-1\)。这里指出两种整数性所属对象不同：

- (3.4) 的 \(\mathcal U_\beta(X)\) 是复 Stokes 跳跃的生成乘子，且对所有 \(c\) 都有整数系数。
- \(H_\beta(h)\) 是 \(q=1\) 的标准渐近截面，其局部首分母由 \(D_p(\beta)\) 控制。

第一种整数性不推出第二种。

### 一个完全精确的检验

取 \(N=4,c_1=1\)，即 \(\beta=4([i]-[-i])\)。此时

\[
\mathcal U_\beta(X)
=\prod_{m\ge0}
\left(\frac{1+X^{4m+1}}{1+X^{4m+3}}\right)^8
\in1+X\mathbb Z[[X]],
\]

而直接计算给

\[
H_\beta(h)
=1-\frac i6h+
\left(-\frac1{72}+\frac i{12}\right)h^2+
\left(\frac1{72}-\frac{773i}{12960}\right)h^3+O(h^4).
\]

因此 \(p=5\) 时第 \(3=p-2\) 阶确实不整，且

\[
5[h^3]H_\beta\equiv i\pmod5.
\]

这里 \(D_\infty(\beta)\ne0\)，所以这个例子仅反驳“Stokes 乘子整数性本身推出标准截面整性”这一中间推断；它不是对所需 \(D_\infty=0\) 跨实现桥梁的反例。

### 6.1 分裂 Frobenius 缺陷的复侧也不会自动变为正则

对于 \(p\nmid N\)，令 \(\sigma_p(\zeta_N)=\zeta_N^p\)。在 \(t=-\log q\) 坐标中，标准截面的普通 Frobenius 对数缺陷是

\[
L_{\beta,p}(t)=\Gamma_{\sigma_p\beta}(pt)-p\Gamma_\beta(t).
\tag{6.1}
\]

因此其 Borel 变换精确为

\[
\widehat L_{\beta,p}(\xi)=
p\widehat\Gamma_{\sigma_p\beta}(p\xi)
-p\widehat\Gamma_\beta(\xi).
\tag{6.2}
\]

由定理 5.1，真实 Frobenius 商满足

\[
\log\frac{\mathcal P_{\sigma_p\beta,1/2}(e^{-pt})}
{\mathcal P_{\beta,1/2}(e^{-t})^p}
=-\frac{i}{pt}\left[
D_\infty(\sigma_p\beta)-p^2D_\infty(\beta)
\right]+\operatorname{Med}L_{\beta,p}(t).
\tag{6.3}
\]

若特意选择分裂素数 \(p\equiv1\pmod N\)，则 \(\sigma_p\) 为恒等，原关系确实使 (6.3) 的复 action 消失。但剩余级数满足

\[
[t^n]L_{\beta,p}=(p^n-p)[t^n]\Gamma_\beta.
\tag{6.4}
\]

它只自动消去一次项。对于 \(c\ne0\)，(6.2) 在 \(\xi=A/p\) 的留数仍为
\(-iNc_{a_0}/\pi\)：第一项的变量缩放与外乘 \(p\) 正好相消，而第二项在该点全纯。
特别地，新的首 Borel 极点比原先更靠近原点，其高阶系数获得因子 \(p^n-p\)，仍然阶乘发散。

因此，即使在让系数 Frobenius 恒等的素数上，消除完成项的复 action 也不能单独证明这个普通 Frobenius 缺陷正则、收敛或提供新的衰减。这不排除改变辅助对象后获得收益，但该收益不能由 (6.3) 中的 leading term 消失直接推出。

## 7. 本次究竟缩小了什么，以及仍未证明什么

现在同一对象的复侧结构可以完整写出：

\[
\text{原关系}
\Longrightarrow
\text{真实乘积等于其标准截面的 median 重求和},
\]

同时已有

\[
\text{任意非零原方向}
\Longrightarrow
\text{显式非平凡 Stokes 乘子和不可去首 Borel 极点}.
\]

因此，若尝试把“零复 action”提升为 Stokes-free 性质，必须另证：

\[
D_\infty(\beta)=0
\quad\Longrightarrow\quad
\mathcal S_-\Gamma_\beta=\mathcal S_+\Gamma_\beta.
\tag{7.1}
\]

定理 4.1 使 (7.1) 立即推出 \(c=0\)，从而推出 Milnor 猜想；反过来，若 Milnor 猜想成立，(7.1) 对本子空间也当然成立。因此 (7.1) 在这里是猜想的一个等价解析表述，不能把它当作比原猜想容易的已知重求和原理。

同样，(5.4) 没有把 \(H_\beta\) 变为普通收敛幂级数，没有把 twisted Habiro 截面变为普通 Habiro 环元素，也没有提供有限处整性。复 action 是所选嵌入上的一个数；Stokes 整数乘子对所有方向都存在；两个事实相加仍不能自动产生算术下降。

实际新成果是 (2.1)–(5.4) 对同一个、覆盖所有 \(N\) 的标准截面给出可核查的完整接口，并把能够合法调用的复重求和定理与缺失的算术桥梁明确分开。

## 8. 原始文献和版本

1. Stavros Garoufalidis–Rinat Kashaev，*Resurgence of Faddeev's quantum dilogarithm*，arXiv:2008.12465，Theorem 1.1、Proposition 2.2 和 §1.2 的 Stokes 公式。本笔记的 (2.1) 是相同半移位 Bernoulli Borel 机制在本圆分反对称正规化下的自含推导。
   <https://people.mpim-bonn.mpg.de/stavros/publications/resurgence-quantum-dilogarithm.pdf>

2. Veronica Fantini–Claudia Rella，*Modular resurgence, q-Pochhammer symbols, and quantum operators from mirror curves*，arXiv:2506.08265v2，2026-04-01；期刊发表于 2026-03-25。实际使用 Theorem 3.9 / (58)，核对 Theorem 4.2 / (90)；明确没有使用 Conjecture 5 / (60)。
   <https://arxiv.org/html/2506.08265v2>
   <https://doi.org/10.1007/s11005-026-02063-x>

3. Garoufalidis–Scholze–Wheeler–Zagier，*The Habiro ring of a number field*，arXiv:2412.04241v2。有限处部分的精确适用范围及公式对应见配套笔记 route10_padic_notes.md。
   <https://arxiv.org/html/2412.04241v2>
