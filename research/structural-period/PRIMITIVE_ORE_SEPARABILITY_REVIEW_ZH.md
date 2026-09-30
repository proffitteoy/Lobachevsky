# 完整坏群 Mellin–Ore 可分离性独立审稿

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。审读源 PRIMITIVE_ORE_SEPARABILITY_ZH.md，SHA256 `566fbffcc7de85a43bd910f1297daa681d045fd8c64e54d6bc22ec94ba0b31c8`。

结论：§§0–8 的主数学链通过。建议将 §4 所说局部化代数具体写为 K[t,t^{-1}]⟨∂t⟩ 与 K[n]⟨S,S^{-1}⟩，避免误读成任意 K(t) 分母直接对应有限 shift。源稿实际算法先清 t 分母，故这个精确化不改变证明。

## 1. 最小化与原域下降

已独立读取 Bostan–Rivoal–Salvy arXiv:2209.01827v3 的 §1.1、Algorithm1 与 Theorem2.2：输入包含指定唯一幂级数解的有限 jets，输出为消去该具体解的最小右因子；不等同一般算子 factorization。
https://arxiv.org/html/2209.01827v3

这里 jets 来自已审代数局部展开，源算子由 holonomic 消去取得。数域扩张后使用相同有限线性代数及有效因子次数界合法；奇点处所需初始精度按 indicial 数据选取，而非假设普通点。对非零已选群，最小算子的正阶条件也无问题。

加回 w^β 的 gauge 符号 ∂w−β/w 正确。共轭最小算子的 monic LCLM 给原 K 上的具体解最小 annihilator：原 K 算子的局部代数 jets 恒等式可逐项共轭，反之 LCLM 确杀原解。这里没有共轭未知 period 关系。

## 2. 非整数端点与全部边界

M≠4 时 f 的非零根成 ± 对，因此 R 偶、β 半整数非整数。坏密度的 β+K 和 determinant 密度的 β−1 都大于−1且非整数。

规范分布 x_+^λ 在非整数 λ 处没有极点；微分和乘 x 的递推不会触碰整数参数。任何有限阶解析系数算子作用后可统一提出 x_+^{α−r}，余下解析 B。若在正半轴 B=0，则规范分布也为0，因此正端点没有 delta 接触项。0端的对数/整数行为没有被忽略，后续仅保留为支撑在0的有限阶分布。

每群原推前测度是紧支撑有限 signed measure。多项式微分算子作用后仍为紧支撑有限阶 distribution。若其从 N 起全部 moments 为0，则 t^N T 的全部 moments 为0；其 Fourier–Laplace 变换是整函数且在0所有导数为0，所以 t^N T=0。这独立验证源稿使用 C^r 多项式逼近的反向推理。

## 3. Mellin 符号及必要充分性

对 moments u_n，分布导数给 −n u_{n−1}。故 t↦S、∂t↦−nS^{-1}，进而 t∂t↦−(n+1)。两者保持 Weyl 交换式。逆向 n↦−t∂t−1；先清 n 分母的前向算子直接给多项式微分算子。若出现 Laurent t 或负 shift，可用整体 t 幂或 S 幂清去，不影响尾序列判定。

A_bad 先清 t 分母后 Mellin 得 L0；其右余式非零给充分性。若右余式为0，已证明的分布/端点等价使 A_bad 也杀 determinant density。任何其它坏群 recurrence 逆向给的 A 是 A_bad 的左倍数，因此同样杀 determinant density，再转回即杀 τ。由非零有理函数不可能在所有大整数上为0，得到原有理函数右余式恒零。这确实排除了该坏群集合的全部固定阶原域滤波器，而不是只否定一个候选。

## 4. 四次覆盖反例

已精确符号复核 resultant 为 −256t³+1883t²−448t−2304，discriminant 43801200000000。Sturm 计数在 (1,2)、(6,7)、负半轴各一根。两个正 lobe 唯一最大值不同，局部根差有非零半整数 germ。

有限分支均简单换位；连通多项式覆盖的这些换位生成传递群，所以为 S4。逆根差空间是标准不可约三维表示的非零像，故维数恰3。单个非零根差的解析延拓张成整个空间，任何有理系数 annihilator 必消去另一个 width。共同三阶算子由 Wronskian 构造，其系数为代数 Galois 不变量，故在 Q(t)。因此例子真正显示不同实指数可能不能精确 shift 分离。

源稿正确声明此例不是实际 primitive τ 的模块计算；也没有据此宣布全 M 的净量成功或失败。待上述环表述精确化读回后可冻结。

## 最终状态及环表述读回

终源 SHA256 `7fec01bc50daa79d1751f5a1a3b2a64caf62c616d8a5e2a57cf448fad4136e83` 已读回。§4 已明确 Laurent/Weyl 同构及一般有理函数先清分母，全部审定条件落实。正文与本审稿现冻结，主结论通过。
