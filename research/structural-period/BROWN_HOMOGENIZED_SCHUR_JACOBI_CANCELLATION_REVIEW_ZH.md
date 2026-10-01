# 实际 Schur 层的截断二项式相消：独立审定

2026-10-01。结论：通过；冻结原稿不需修改。

源：`BROWN_HOMOGENIZED_SCHUR_JACOBI_CANCELLATION_ZH.md`。
SHA256：`f55c8bc18c7fce3c96a529da3a7d7084376e64c725f9ec1a10bd950f27658e97`。

前置actual-first源`16e33e5f26b0832701dd7fcb51a81db0f06a3fa4e54840180fa60073bfd89007`已在同目录单独审定。这里核准的是完整实际值的相消，不是rank定理。

## 1. 完整截断二项式与polynomial合法性

正文(1)为精确有理函数恒等式。乘F后，R最低指数为h+b−1≥0，X负指数最高为t≤2n；原W^n在chord端点的零阶保证相应商为good-p整多项式。没有对一个仍带pole的表达式擅自提取Cartier系数。

## 2. first piece 的实际constant

F/R^(b+1)=R^(h+b−1)W^n，homogeneous半degree正好Hp−1。其非中央harmonic模式的两个指数为Hp−1±k，均非负；k=Lr、0<|r|≤n<p为单位。与前稿相同的exact-derivative恒等式使其全部Cartier系数消失，不只是p−1那一项。因此只剩β_n Cart(R^(Hp−1))。

实际n=0关系

A₀(R^(Hp))−A₀(R^(Hp−1))=−Boundary(R^(Hp−1))/(2Hp)

来自(R^(Hp)−R^(Hp−1))/X=−R^(Hp−1)和径向Euler积分；两个simple-pole项的period系数同为1，故这里确是algebraic remainder差。乘p²后，scalar top formula分别给γ_H、γ_(H−1)，所以

Cart(R^(Hp−1))=−2H(γ_H−γ_(H−1))。

符号、2H及两个indices均正确。Hp及Hp−1的degree仍在原窗口保证的p²精度内，没有偷偷扩大范围，也没有猜测q、ν的归一化。

## 3. γ_(H−1) 的恢复与具体correction

first-piece乘子为(−1)^(b+1)/(2w_t)。代上式后恰产生−(γ_H−γ_(H−1))B₁，抵消原γ_HB₁的一部分，得到

A₁=γ_(H−1)B₁+E。

剩余Q项前的符号为(−1)^b/(2w_t)，正确。令a=b−j后，factorial比化成正文(4)，其R、X幂分别为h+2b−a−1及a−t；全部factorial arguments小于p。这保留同一原q及所有角，γ_(H−1)是原已知单位pivot coefficient，未增加γ_H≠0假设。

## 4. incomplete-beta primitive与Jacobi unit部分

展开(1−u)^b并逐项形式积分，直接得到

Q_(t,b)(X)/w_t=∫₀^(1/X)u^(t−b−1)(1−u)^bdu。

积分分母至多t<p，所以可合法模p；这里没有对有限域赋予实序或正性。反转radical径向索引后t=2b+i+k，故1/w_t=B(b+i+k,b+1)，确是未归一化beta(b,b+1) moment。

已实际核对DLMF §18.3的Jacobi norm及leading coefficient、§18.5.7的显式式：
https://dlmf.nist.gov/18.3
https://dlmf.nist.gov/18.5#E7

经[−1,1]到[0,1]换元并取monic规范，得到正文norm

B(b,b+1)d!(b)_d(b+1)_d /[(2b+1)_(2d)(2b+d)_d]。

d≤D−b使所有相关factorial arguments≤2D<p；Jacobi系数分母同样为p单位。因此B₁的unit性得到独立确认。配套脚本又以25个精确moment determinant与norm乘积交叉检验该规范。

## 5. 本次没有证明的rank命题

实际E仍是原chord-dependent上端1/X(v)的完整Cartier值，外乘F/R^(b+1)。它不是把固定上端1的Jacobi functional简单乘一个标量，也尚未证明为固定degree的Christoffel multiplier。

故unit B₁加上这个明确E仍可能在有限域中相消；Jacobi正交norm不提供实际A₁ rank下界。前稿entrywise weighting的同family反例同样阻止从forcing低rank直接推断结果。本文只把未知对象压缩成明确的incomplete-beta/Cartier perturbation，未声称已关闭其kernel问题。

独立脚本独立精确核算（辅助脚本及输出指纹见本轮来源记录；不作为正文证明的额外前提）在42组精确有理恒等式、25组Jacobi norm determinant及21组原窗口实际chord计算中均通过。计算保留全部[v^(ap−1)]/a，不使用单系数近似或数值rank外推。
