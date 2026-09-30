# 任意zero-cusp判据独立审稿

相关：[一般zero-cusp条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[dyadic中性满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)、[真实曲面与全共轭账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)。单一关系的合法运输及逐嵌入cusp条件仍须保留。

2026-09-30。独立审定。源 EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md SHA9ba307867dface1a6af21eb3879cd21fc82f7599b271fc059041629c6d4bfebe。结论：全文包括§8通过。

## 1. 全cusp Laurent常数与pole

独立从双Hurwitz Mellin式复算：s=1的共振恰m≡c/2 modc，留数负号与t=−2πiε共同给P=(2πi)⁻¹Σ共振α(m)/m³。Bernoulli distribution进一步给
P/π²=2/(3c³)Σc_j[8B₃({cx_j/2})−B₃({cx_j})]。
该式不依奇numerator a；c奇确无此共振。

s=0共振类的值是−ζ(0)=1/2，非共振类是e/(1+e)。因此无论f是否整除c、a是否1 modf，未知dilogarithm常数都恰为原η，系数1；剩余β是偶序列，给所列π²R。共振处只把β置零，不能擅自把α置零。全Galois重标确证R∈Q。

§8的纯Bernoulli式通过独立DFT重算：周期c的T只支持Q/c倍频，α在±Qx_j，csc²的2Q与总卷积因子抵消2Q²。没有遗漏1/c或2因子。

## 2. 隐藏log与充分必要性

s=−1的潜在留数ΣαZ因α奇、Z偶严格消失；线性ε项可含其它period，但不产生εlogε。全Puiseux性不只靠有限渐近：weight3全cusp模性和Bol identity把变换后的原函数写成二次多项式加收敛Fourier级数。

A_theta在Γ(2) zero-cusp的变换是非零theta幂级数，leading r阶0或1。故非零P、η+π²R分别带log²、log，虽可能乘r而趋0，仍不能由有限覆盖变全纯。消去二者后常数K与正Fourier项均合法。因此在原η=0下，可填恰等价于P=R=0。

没有把K中的其它period也设零；填点值可超越，与局部全纯不矛盾。对迭代积分或全cocycle仍需额外条件。

## 3. 范围

任意一个实际zero-cusp的两条有理线性条件已严格完成，有限forcing-state并不自动控制全部scalar monodromy。文末保留genus cycles与parabolic normal closure范围正确。简单U_i,2修复和保持blindγ的重修复没有混用字段、level或群。

本文不审定任何尚未构造的finite-cusp满射矩阵、曲面容量或CDT能量；这些分别需另稿证明。
