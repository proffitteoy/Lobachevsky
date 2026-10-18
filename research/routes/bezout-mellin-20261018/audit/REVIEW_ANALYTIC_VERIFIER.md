# `check_analytic.py` 独立代码审读

日期：2026-10-18。审查对象：本包 `check_analytic.py`。已阅读全文并独立执行一次，未修改验证器和已有 `analytic-results.json`。

## 结论

在声明的有限范围内通过审查。全部决定 PASS 的数值使用 `Fraction` 或整数，没有浮点符号判断。执行结果为：Chebyshev 阶数 8、乘积有理特化 24、arcsine 阶数 4、原 M-step 参考矩阵实例 9，全部通过。

## 严格性核对

1. **常数包围合法。** `atan_bounds` 对 $0<x<1$ 使用相邻交错部分和；Machin 恒等式 $\pi=16\arctan(1/5)-4\arctan(1/239)$ 的区间加减方向正确。Catalan 常数用交错奇平方倒数级数的相邻部分和。$\log2=2\operatorname{artanh}(1/3)$ 的余项用首次遗漏分母与几何级数上界控制，方向正确。随后 $16G/\pi$ 使用正区间的标准端点组合。得到严格有理包围 $7.43755<C_*<7.43757$。

2. **指数上界合法。** `exponential_upper(x)` 在非负有理 $x$ 处求 Taylor 部分和，再将从第一个遗漏项开始的各项比值以上界 $x/(d+2)<1$ 控制。`ceil(2*x)` 对 `Fraction` 精确取整，不转浮点。于是返回量确为 $e^x$ 上界。检查 $\det S\cdot U(C_{\rm upper}n^2)<1$ 严格推出 $\det S<e^{-C_*n^2}$。

3. **arcsine determinant 归一化正确。** `arcsine_moment(k)=\binom{2k}{k}/4^k` 对应概率测度 $dX/[\pi\sqrt{X(1-X)}]$。内部矩阵确为权 $(1-XY)^2$ 的 $n^2$ 阶 Gram。$h_0=1$、$h_j=2/16^j$ 给一变量 $(n+1)$ 阶 Gram determinant $2^n/16^{n(n+1)/2}$；程序取其 $2(n+1)$ 次幂，正确得到完整张量 determinant。与内部 determinant 相除准确给同一整可逆链基的 Schur determinant。$n=1,2,3,4$ 的比较均为精确有理判断。

4. **原参考 Schur 与迹界相容。** `check_reference` 采用原 M-step 矩 $1/[(1+Mi)(1+Mj)]$、边界 $1,X,\ldots,X^n,Y,\ldots,Y^n$ 以及内部 $(XY-1)X^iY^j$。内部符号与 $(1-XY)$ 相反，但全体内部统一换号不改变 Schur 补。Schur determinant 恒等式核对正确。`tau` 正是以末端链代表 $X^nY^k$、$X^kY^n$ 的平方范数相加得到的参考迹上界。

5. **$C_s$ 的 AM–GM 方向正确。** 原公式 $C_s=\det(AI+c_0T_n)/\det T_n$ 等于 $\det(AS_H+c_0I)$。对正定 $S_H$ 的特征值应用 AM–GM，再用 $\operatorname{tr}S_H\le\tau$，确得 $C_s\le(c_0+A\tau/s)^s$。程序采用任意正有理常数 $A=3/2,c_0=5/3$ 验证此一般参考不等式，没有将它们冒充某个固定原方向的实际正则化常数。

## 证据范围

arcsine 和 `check_reference` 均核验解析参考对象；没有重建实际 $q$ 的 Bézout 正权及完整 scalar。有限 PASS 不证明全阶余项，也不证明原 $\Gamma_n/\Delta_n$ 的分母上界。全阶数学结论仍由 `ANALYTIC_ZH.md` 的论证承担，本记录仅审查验证器及其与所写公式的对应关系。

