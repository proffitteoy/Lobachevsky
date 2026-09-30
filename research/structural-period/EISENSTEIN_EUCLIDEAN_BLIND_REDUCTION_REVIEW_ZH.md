# Euclidean blind reduction 独立审稿

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。独立审定。结论：修订后通过。范围是全参数有限分段算法与明确例证，不是全M blind kernel 已统一求出。

核定文件：
- EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md：795d471d42f97986903ff691af410ee8095bac9363543c308927ee63b44c8219
- symbolic_blind.py：2be1093fe8373eb6c37d64bca06277b91b93608c23577511a851602145981fcb
- blind_M5_r3_certificates.json：a71eb4b35ffd3170f0e90a9e486a743c5a99b4918f6a6437da559edac2095e87

## 核查内容

1. 两个首除法完全成立，线性系数行列式均为−1；余数正性及严格小于divisor已直接复算。
2. Bernoulli分段恒等式、H/K交替求和中k=0的1/2修正、奇分子压缩为C/2的floor恒等式均正确。
3. 三矩递推通过独立格点阈值计算复核：z_j=ceil((mj−b₀)/a₀)，分别求Σ(n−z_j)、Σ(S₁−z_j(z_j−1)/2)、Σ(2j−1)(n−z_j)，得到全部公式，新的modulus严格下降。
4. 符号floor对整数边界负小余项采用U−1正确。按有理多项式长除和有限progression拆分，最终leading-coefficient Euclid有限；整数边界的同leading余项在下一步降次数。每层有限分支，modulus次数非负，故整棵分段树终止。
5. 本次提出并已修正的实现边界：非恒零n每次进入moments都明确登记n>0阈值，不能仅凭符号n≠0排除孤立参数n=0。修后完整阈值涵盖此条件及Q>0、W≥0、Q−W>0。
6. Cauchy根界取严格大于界的整数，足以保证所需多项式符号；阈值以下按精确整数递推处理是证明指定的有限例外，不是数值猜测。
7. 未知c量词保留正确：按最大非零阶子式逐阶分层；整段恒消用全部系数矩阵共同核。没有用generic rank替代所有固定方向结论。

另外直接对JSON的十个符号矩阵计算det·d³，复得正文全部十个常数；这是证书读回，不是一般定理的依据。全M闭式kernel分类及与未知真实relation方向的交仍开放。
