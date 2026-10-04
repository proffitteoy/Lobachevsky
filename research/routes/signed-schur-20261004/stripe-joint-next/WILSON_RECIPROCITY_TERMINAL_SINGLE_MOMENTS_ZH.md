# 终端单矩的两个 Wilson 恒等式

2026-10-04。只化简真实H2中的off-diagonal单矩，不声称完整H2为unit。

取p=12k+1为素数，
C=k!(k−1)!/(2k−1)!，
c_j为主稿(6)的Cauchy系数，
F(x)=Σ_(j=1)^k c_j/(x+j)
=C (x−1)...(x−k+1)/[(x+1)...(x+k)]。

记 R_beta=Σc_j/(beta−12j)，beta=5,6,7。模p时−beta/12=beta k，故

R_beta=−F(beta k)/12，
F(beta k)=C (beta k−1)!(beta k)! /
                 [((beta−1)k)!((beta+1)k)!]。

这些factorial的指标都小于p，均为unit。Wilson反射给

(6k)!²=−1，
(7k)!=(-1)^(k+1)/(5k)!，
(7k−1)!=(-1)^k/(5k+1)!，
(8k)!=−1/(4k)!。

逐项代入，得到

F(6k)=(-1)^k C/(6k)=−2(-1)^k C，
F(5k)F(7k)=−C²/[5k(5k+1)]=144C²/35。

因此

boxed: R_6=(-1)^k C/6，R_6²=C²/36，R_5R_7=C²/35。

原H2的off-diagonal于是精确写成

e(z)=R_5²+R_7²−z C²/36。

这三个单矩均为p单位。它们的加权和、以及对角平方矩组合仍可能消零；上述恒等式不证明H2 determinant非零，也不许可将真实深层Ĥ的Smith指数换成raw模p矩阵的任意有理lift。
