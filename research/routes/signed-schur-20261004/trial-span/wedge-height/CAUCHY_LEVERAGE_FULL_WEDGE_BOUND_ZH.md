# 同一整数 Jacobi 辅助数的完整 wedge 高度：Cauchy leverage 压价

2026-10-04。新文件，不修改前轮快照。以下沿用 `../INTEGER_JACOBI_COMMON_INTERIOR_ZH.md` 的同一辅助数、同一整数内部列和全部素数清除式。证明把该族真实内部 Gram 的双嵌入高度降低 `8 log 2 · k²`。没有删除任何内部 determinant 新分子素数，也没有得到正预算。

## 1. 输入与结论

固定 N12 的潜在非零有理关系。由于两个 Lobachevsky 值均正，可限于两系数异号。因此原密度 rho 在两个实嵌入都满足

`0<c_q <= rho_sigma(x,y) <= A_q<infinity`，

其中下界来自至少一个未移位正项 `w_+/Q`。取 k>=2，s=2k+1。原整数列为

`g_i=lambda_i beta_i-P_i`。

完整线性独立性由已审 `../lattice-content/PRIMITIVE_INDEX_SUBQUADRATIC_THEOREM_ZH.md` 给出，因此本处取全部 s 列，不更换辅助数。原范数界是

`sup |P_i| <= sqrt(k+1)`，

原归一化常数之和为

`sum_i log lambda_i = (C_J/2) k²+O(k log k)`，
`C_J=8 log 2+2 pi`。

记 D_sigma 为这些原整数列的真实 rho_sigma-Gram。本稿证明

`log det D_sigma <= 2 sum_i log lambda_i -4 log 2 · k²+O_q(k log k)`， (1)

从而

`log |Norm det D| <=4 sum_i log lambda_i-8 log 2 · k²+O_q(k log k)`。 (2)

与同一完整整数 block 的已证共同因子 F 合并后，真实分母理想满足

`log Norm den(b_q^trial) <= (300+2 C_J-8 log 2) k²+o_q(k²)`
`= (300+8 log 2+4 pi) k²+o_q(k²)`
`=318.11154805883876... k²+o_q(k²)`。 (3)

这仍远高于 C_J。k=1 的秩例外不影响渐近式。

## 2. 一个全阶正和比较，控制所有尾部坐标

对 `0<=u<=K` 定义

`C_(K,u)=binom(K+u,K-u) binom(2u,u)`。

令

`lambda_(K,j)=d_j V_(2(K-j),4j)`，
`d_0=1`，`d_j=4^j/2 (j>=1)`。

则对每个 `0<=j<=u<=K`，

`lambda_(K,j) >= C_(K,u)/2`。 (4)

证明：令 M=K-j、v=u-j、B=M-v=K-u。在 V 的非负二项式和中只取 i=2v 项：

`V >= binom(2M,2v) 4^v binom(2M+4j,2B)`。

把最后一个组合数的总体拆为大小 `M+2j+v=K+u` 和 `B+2j` 的两组，分别选择 B 个，得

`binom(2M+4j,2B) >= binom(K+u,B) binom(B+2j,B) >= binom(K+u,B)`。

又 `binom(2u,u)<=4^u=4^(j+v)`，故

`4^j V >= binom(K+u,B) binom(2u,u)=C_(K,u)`。

乘 d_j/4^j 即得 (4)。j=0 时甚至不损失因子 2。没有用 saddle 或数值比较。

## 3. 真实边界 Gram 的负二次主项

先取无权 dxdy。边界

`B=(1,x^12,...,x^(12k),y^12,...,y^(12k))`

中的单变量幂减去各自均值 `mu_j=1/(12j+1)`。这是 determinant 1 的换基。由 x、y 独立性，Gram 精确分裂为

`G_B ~= 1 directsum Cov_k directsum Cov_k`，

`Cov_(j,l)=1/[12(j+l)+1]-1/[(12j+1)(12l+1)]`
`=d'_j d'_l/[12(j+l)+1]`，`d'_j=12j/(12j+1)`。

令 alpha=1/12，`C_(j,l)=1/[12(j+l+alpha)]`。Cauchy 行列式给

`det C=12^(-k) prod_(j<l)(l-j)^2 / prod_(j,l)(j+l+alpha)`。

取对数并比较可积的单调对数网格和，误差 O(k log k)。相应两个积分是

`2 int_(0<x<y<1) log(y-x) dxdy=-3/2`，
`int_0^1 int_0^1 log(x+y) dxdy=2 log 2-3/2`。

所以 `log det C=-2 log 2 · k²+O(k log k)`。对角因子 d'_j 的对数和仅 O(log k)，故

`log det G_B=-4 log 2 · k²+O(k log k)`。 (5)

原稀疏 beta 边界与 B 的换基 determinant 绝对值为 2^k，故其 Gram G_beta 同样满足 (5)，只差 O(k)。对有界正权 rho_sigma，Loewner 比较

`c_q G_beta <= G_(beta,rho_sigma) <= A_q G_beta`

保持上述二次主项。

## 4. 逆 Gram 对角元只需要 lambda 大小的多项式裕量

Cauchy 逆的精确对角式为

`(C^-1)_(j,j)=12 [prod_(m=1)^k (j+m+alpha)]² / [(2j+alpha)((j-1)!(k-j)!)²]`。 (6)

由于 alpha 固定正数，

`prod_(m=1)^k (j+m+alpha)/(j+m) <= exp(alpha sum_m 1/(j+m)) <= (2k)^alpha`。

alpha=0 时 (6) 的平方根恰为 `sqrt(6j) C_(k,j)`。因此，包括有界 d'_j 的逆因子在内，存在绝对固定指数 c，使

`sqrt((Cov^-1)_(j,j)) <= k^c C_(k,j)`。 (7)

为严谨处理所有稀疏 beta 坐标，置

`S_j=x^(12j)+y^(12j)`，`A_j=x^(12j)-y^(12j)`。

plus 边界为 1,S_1,...,S_k；减均值后其非恒定块为 2 Cov。故非恒定 plus 逆对角是 `Cov^-1_(j,j)/2`；恒定坐标逆对角是

`1+2 mu^T Cov^-1 mu`，

其平方根由 PSD Cauchy–Schwarz 不等式控制为 `poly(k) max_(0<=u<=k) C_(k,u)`。由 (4)，这分别不超过 `poly(k) lambda_j^+`。

minus 边界为 `A_1, A_2, A_3-A_1, A_4-A_2,...`。其逆坐标第 j 行是相同奇偶性的 A_l 坐标之和，且 `l>=j+1`。因此 (7) 和三角不等式给

`sqrt((G_beta^-1)_(j,j)) <= poly(k) max_(l>=j+1) C_(k,l)`。

精确比值

`C_(k,l)/C_(k-1,l-1)=(k+l)(k+l-1)/l² <=4k²`

及 (4)（此时 K=k-1、u=l-1>=j）说明该量也不超过 `poly(k) lambda_j^-`。plus、minus 在交换 x、y 下分别对称/反对称，故彼此正交，没有漏交叉块。

综上，所有 s 个原 beta 坐标都满足

`sqrt((G_beta^-1)_(i,i)) <= poly(k) lambda_i`。 (8)

有权 Gram 由 `G_(beta,rho)^-1 <= c_q^-1 G_beta^-1` 给同一估计，常数可依赖固定 q。

## 5. 全 wedge 扰动，不要求误差小于最小特征值

在 Hilbert 空间 L²(rho_sigma dxdy) 中，令 B 为列 beta_i 的算子，E 为列 `e_i=P_i/lambda_i` 的算子，G=B*B。则

`||e_i|| <=sqrt(A_q(k+1))/lambda_i`。

把 E G^(-1/2) 写为 s 个秩一算子之和，(8) 给

`||E G^(-1/2)|| <= sum_i ||e_i|| sqrt((G^-1)_(i,i)) <= poly_q(k)`。 (9)

Q=B G^(-1/2) 的列正交归一。于是 Q-EG^(-1/2) 的每个奇异值不超过 `1+poly_q(k)`，从而

`det Gram(beta-E) <=det G ·(1+poly_q(k))^(2s)`。 (10)

这一步不要求 perturbation 收缩，更没有把 min-eigenvalue 的指数损失忽略。由 `g=(beta-E) diag(lambda_i)`，(5)、(10) 给 (1)，两个嵌入相加给 (2)。

## 6. 与真实整数共同因子合法合并

原精确等式为 `b=Z/[C_k U]`，`U=det(ell_k D)`，Z、U 均在 O_K。原高带因子 F 在同一个未改列的 block 中满足 `F|Z`、`F|U`，且

`log C_k=60k²+o(k²)`，`log ell_k=48k+o(k)`，`log F=6k²+o(k²)`。

因此真实分母理想的范数由非零整数 `C_k U/F` 控制：

`log Norm den(b) <=2 log C_k+2s log ell_k+log Norm detD-2 log F`。

代入 (2) 即得 (3)。完整 Norm detD 仍在式中；Arch 高度的压价没有改变任何有限处整性论证，不需要推测 joint gcd 或高 Smith 尾很小。

## 7. 检查范围

本稿全阶证明只用二项式正和、Cauchy determinant/inverse、有限维 Gram 恒等式。配套固定小阶检查仅核 (4)、(6)、稀疏 beta inverse 坐标及真实 Gram 恒等式，不承担渐近或 Milnor 猜想证明。原 Jacobi norm、原共同内部满秩和原高带 F 定理作为已审输入。
