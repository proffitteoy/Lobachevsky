# 任意偶 M≥6 的 half-period 两维终端，以及一个真正奇异终端

2026-10-04。接 PROGRESSION_TWO_RADICAL_PAIRING_ZH.md 的全链证明。本节推广的是实际矩阵消元，不是由少数样本猜测一般 N 的线性无关性。

## 1. 统一假设及结果

令 M=2h≥6、L=Mk、p=Mk+1 为素数，ζ^M=1、ζ^h=−1、ζ≠±1，z=ζ+ζ⁻¹。取对应实 cyclotomic 数域；p 在该域完全分裂。Q=1−zt+t²。排除 p 上方使 17−4z=0 的素理想。

使用原 stripe V，正 offset A1、负 offset A=h+1。与 N12 同样：

- A1 的 p²D 全部为单位，中心 first-Schur residue −16/(17−4z)，其他对链 −1
- 负 offset 的中心 leading 块全部为单位，其他非外链 first unit 到 r=m−h；每臂余 h 项，外链只余一项
- 消下一 p-unit 层后恰剩两维，仍由
  v_+=Σ_(j=1)^k c_j x^L y^(L−Mj)、v_−=swap(v_+)
  生成，c_j 完全等同于 N12 稿的 Cauchy 系数
- 这两维对全部边界的 p-cross 为零；第一单位块对其 p² 配对的修正也为零
- 最后模 p 配对仍为 [d,e;e,d]，只把 N12 公式中的12换成 M，把 β=5,6,7换成 β=h−1,h,h+1

精确两维 transfer 与真实局部两层抵扣式 (15)–(17) 随之成立。多个 source 的 R 是否为单位必须用其真实权重另核，不能把 N12 的 q₁+q₅ 公式直接搬到一般 M。

## 2. 为什么常数和消元确实统一

由 ζ^h=−1，α_h=0、α_(h−1)=1、α_(h−2)=z、α_(h+1)=−1。中心 first-spike 逆在重叠两项上是 diag(1,−1)。第二 spike 消元留下 h 阶 K_h 的末两项修正，K_h⁻¹ 的末 2×2 恒为 [z,1;1,0]。

把 N12 的 z²−1=2 恢复成一般 z²−1 后，修正为

W=(1/4)[1,−z;−z,z²−1]，
I+[z,1;1,0]W=[1,−1/4;1/4,1−z/4]。

所以 determinant ratio 恒为 (17−4z)/16，中心 boundary 配对也恒为 −16/(17−4z)。不要求 z²=3。

负 source 的同臂 p 层为

−[2M(j+ℓ)]⁻¹ K_h −1_(j+ℓ=k) K_h S，

其中 K_h 的反对角是 a+b+u=h−1，S 是终端被杀的移位。Cauchy⊗K_h 后乘 nilpotent-unipotent 矩阵，保留全部额外单 pole。外项位于径向 a=h−1，故同一 Cauchy 关系仍恰留下每臂一维。

第一单位块逆作用的显式公式只把原 (7) 的12改成 M、6改成 h。全部解的径向仍为 M 倍数，boundary residue 径向为 h modM。第一/第二 spike 在两个这种解之间所需径向和分别为 h−u、h+1−u，u0,1,2；当 h≥3 时均不为0 modM。于是 self-pairing 与 boundary-cross 同时消失。

M4、h2 不在定理内：此时 h−u 在 u2 会等于0，不能沿用最后一个消失论证。

## 3. 终端公式及全素数保留

令 Q_u=(1,−z,1)、β_u=h−1+u。最后的模 p 矩阵是

d=Σ_u Q_u/β_u ·Σ_jℓ c_jc_ℓ/[β_u−M(j+ℓ)]，
e=Σ_u Q_u (Σ_j c_j/[β_u−Mj])²。

这些分母均为 p 单位。该矩阵只规定真实 p-adic Ĥ 的 reduction；不能把这个有理表达式直接当成 Ĥ 的高阶 lift。完整全素数使用必须保留原 denominator ideal 的其它所有 primes，只对本地已证的指数作取 min 的改进。

两个指定非 N12 回归仅用于检查一般公式的边界索引：M6,k1,p7,z1 与 M8,k2,p17,z6。check_general_m_radical.py 从原 D,E 重建，验证第一单位逆、两维 radical、全部 cross 消失及终端矩阵。没有扫描 M、k 或 primes。

## 4. 最小真正奇异例：raw lift 甚至给错下一 valuation

取 M6,k1,p7,z1,A4。Q=1−t+t²，V 的维数是9。终端模7为

H₂=[5,2;2,5]，rank1。

原始 D 在 v_+=x⁶、v_−=y⁶ 上的两维有理 restriction 为

d=1/(16·4)−1/(17·5)+1/(18·6)=1927/146880，
e=1/10²−1/11²+1/12²=3781/435600。

其 det 的 v7 恰为1。但用原始九阶 D、完整三阶边界 E,B⁰ 作精确有理消元，得到

ν₇(detD)=−12，ν₇(detT)=−6，
p²T mod7=[2,1,1;1,2,3;1,3,2]。

第一单位块维7、第二 p-unit 块为空、最后内部为 p²Ĥ。因此

ν₇(detD)=−14+ν₇(detĤ)，

故真实 Ĥ 的 Smith 指数为 (0,2)，不是从 raw restriction 猜出的 (0,1)。实际 D⁻¹E 确有非整条目。

若错误地丢掉最后深层，first-Schur residue 会是 [5,0,0;0,0,1;0,1,0]，与上面的真实完整 residue 不同；两者差为 rank1。新两层 credit 则仍正确且 sharp：h=(0,2) 不增加 (17) 的额外费用，实际 determinant 的分母恰为7⁶。

全部计算保存于 check_singular_terminal_case.py 与 GENERAL_M_SINGULAR_TERMINAL_CASE.json。这里只算一个由最小一般 M 边界产生的结构反例。它否定“终端模 p 配对或其任意有理 lift 自动足以算完整估值”的捷径；没有说明 N12 的终端必然奇异，更没有给任何无限阶预算失败结论。
