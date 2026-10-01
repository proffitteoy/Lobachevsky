# 对称幂具体算子：独立审稿

2026-10-01。审读 [TENSOR_SYMMETRIC_POWER_TEST_ZH.md](TENSOR_SYMMETRIC_POWER_TEST_ZH.md) 全文 §§0–5。初审正文 SHA256：cf55e6bfd7e39f74e485cb2ed9606a079d86f9d168e6c9501ada62d89b603a39。

**结论：全参数定理通过。** 对每个正文允许的 M 和非零有理 primitive 方向 q，具体 Legendre 对称幂算子 P_d 的输出确非零、非代数，且目标 cusp 保留非零 log。它只排除此明确候选，不排除全部高次数 quotient。

## 1. 算子递推、阶与原点

Legendre 方程为 (1-16t)Theta^2 y=16t Theta y+4t y，故正文 A、B 正确。对 z_j=y^(d-j)(Theta y)^j 用 Leibniz 法则得到三项递推，依次解出 R_j 的分母 d-j 合法，因为 j<d。

R_j 的最高项系数为 (d-j)!/d!；因此 d!Theta R_d 的最高项恰为 Theta^(d+1)，其余两项阶较低。P_d 首一、阶 d+1。它消去所有 y^d，而纯幂张成 Sym^d V；SL2 的不可约标准对称幂及乘积实现给其维数 d+1，所以局部完整解空间恰是 Sym^d V。

模 t 计算时 A、B 及其任意 Theta 导数都为零，递推给 P_d=Theta^(d+1) mod t，indicial 多项式是 X^(d+1)。独立代入 d=2 得正文的 Theta^3-3A Theta^2+(2A^2-Theta A-4B)Theta+4AB-2Theta B。

所有有理系数只在 1-16t 可能有有限极点；Theta 作用不会产生新有限极点。有限整数乘除只给固定常数分母。

## 2. 共同齐次 PV 域上的独立性

E_V 应理解为在同一 forcing 基域 E 上的齐次 PV 域，故 U=V^r 固定 E_V。取 a 非零，B_j -> B_j+s_j a 的全部独立平移存在。

若非零多项式 Q(B)=0 的最高次数为 e，则施加这些平移后，关于 s 的最高齐次项是 a^e Q_e(s)，非零；不可能对所有 s 属于 C^r 恒零。这证明 B_j 在 E_V 上代数独立。此证明不需要对数值 periods 作任何独立性假设，但确需已审 canonical 满平移群。

## 3. 核的精确计算

当 d>=2，非零 D_v Phi 是次数 d-1 的齐次多项式。若 P_d[H D_v Phi(B)]=0，则 H D_v Phi(B) 属于完整解空间 Sym^d V，故除 H 后 D_v Phi(B) 属于 E_V，与上一节的代数独立性矛盾。因此消失恰等价于多项式方向导数 D_v Phi=0。

对重复或互为负号的线性因子，先在特征零多项式环合并为不同线性因子 L_j 的正重数 m_j。恒等式 D_v Phi/Phi=sum m_j L_j(v)/L_j(X) 在每个不可约因子处的简单极部迫 L_j(v)=0。单变量时可直接比较 X 的次数，得到相同结论。因此核是全部 R_sigma q 的共同正交空间，没有假设这些因子互异或独立。

## 4. 从实际可填到完整重标关系

实际 monodromy 及固定 B 的 Levi 与 [TENSOR_ACTUAL_PERIOD_KERNEL_REVIEW_ZH.md](TENSOR_ACTUAL_PERIOD_KERNEL_REVIEW_ZH.md) 相同，故可填当且仅当 eta 在上述核。由此得到每个 (R_sigma q) dot eta=0。逻辑方向是“假定该输出可填”推出全部关系，而不是将原单关系作系数共轭。

canonical odd regular 表示中，各复字符重数为一。对函数 sigma -> (R_sigma q) dot eta 作有限字符 Fourier 变换，其系数是 q 的相应字符分量乘 eta 的对偶字符分量。q 非零必有一个非零字符分量；已审 Gauss/distribution 公式保证 eta 的所有对应奇字符分量非零，因为非零 Gauss 和、实部大于一处的 L(2) 非零性以及 1-p chi(p) 均不为零。因此该函数不能恒零。这是全参数证明，并非有限 M 检查。

目标输出于是有非零 log，不能在任何有限分歧覆盖成为亚纯，也不能为代数函数。另有独立原点非零证明：每个非零方向 B_q 有正阶 Taylor 首项，故 Norm F 有非零首项 c_N t^N、N>0；P_d 的 indicial 首项给 N^(d+1)c_N t^N，仍非零。这没有把算子阶当成输出模块阶。

## 5. 分母和结论边界

清固定整数与 (1-16t) 固定幂可将 P_d 写成 Z[t,Theta] 算子，清分母多项式在原点为单位。Theta 不加系数分母，有限 t 位移由单调截断分母证书控制。即使清分母前，(1-16t)^(-k) 的 Taylor 系数也为整数，只有固定常数分母；因而没有隐含的 t 缩放指数成本。

有限阶零不能消掉非零 log 的 monodromy，故清系数在目标 cusp 的零点不改变不可填结论。H_d 仍只是原 d 因子证书的渐近率。输出所在 ambient module 的安全阶上界仍含完整定义域和 forcing cover；不能以 d+1 作为 CDT 的真实独立行数。

本结果是全 M 的明确失败候选，同时是一个实际非零、非代数输出的构造。它没有证明其它 P 的实际核一定为零，也没有证明所有可能的额外代数 period 关系不存在。

最终读回（2026-10-01）：正文仅更新审定状态与审稿链接，数学未变。最终正文 SHA256：1ac8a7e87d77772a32d9b41520767c6019eecc865ef94e7242248d98e8c9ba8f。全文通过并冻结。
