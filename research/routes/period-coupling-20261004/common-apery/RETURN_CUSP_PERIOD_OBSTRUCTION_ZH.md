# 返 0 cusp 的完整 transport：不可漏掉 Abel 远尾 period

2026-10-03。此文件明确更正探索中曾出现的过强“两项 Tate jet 全清”表述。根值 gχ 本身绝对收敛，但逐项边界求导一般不合法；远尾贡献包含原 L/G periods。

## 1. 正确的返 0 deck

令 Pτ=τ/(12τ+1)，j=12τ+1，即 P=[[1,0],[12,1]]∈Γ₀(12)\Γ₀(24)。则

x(Pτ)=x(τ)，r(Pτ)=r(τ)，w(Pτ)=−w(τ)，S(Pτ)=−S(τ)，
F(Pτ)=jF(τ)。

所以所需 S-flipped x=0 lift 是 τ=1/12，其 E3 参数 y=1/4。τ=1/24 则是另一个返回原 y=0 的 period continuation，不能与 S-flip 混为一谈。

## 2. 三条完整、精确的 affine identities

写 c2=g₃(2τ)、c4=g₃(4τ)、e3=g₄(3τ)。有

j e3(Pτ)+e3(τ)=G+(6G+3iπ²/4)τ，

j c2(Pτ)−c2(τ)=6Lτ，

j c4(Pτ)+c4(τ)+4c2(τ)=3L+(6L+8i√3π²/9)τ。

证明不交换任何条件收敛导数：

- 在 S-deck 下 e↦−e、c2↦c2、c4↦−c4−4c2，故对应左侧乘 F 后均满足齐次 Legendre 方程
- 齐次解是 F、τF，因此每个商必为 a+bτ
- 用 τ→0 的绝对收敛 g-values 确定 a；用 τ→i∞、P∞=1/12 的绝对收敛 g-values 确定 b

`check_return_transport.py` 在两个复 τ 上独立数值回归，所有误差 <4×10⁻⁶⁰；证明本身是前述 ODE + boundary-value argument。

## 3. 正确的 Abelian first derivatives

上述 identities 给出以下上半平面径向 derivative limits：

g₃′(1/6)=3L，

g₃′(1/3)=−15L/2+2i√3π²/9，

g₄′(1/4)=−2G+iπ²/4。

此前逐项 cot/sec² 求和只给右侧的纯 iπ² 部分，漏掉了实部 L/G。原 `cusp_first_jets.py` 已加警告：它只是 TERMWISE component，不是真实 Abelian derivative。

一般机制是：对 root ζ、周期 Q，除逐项周期 Dirichlet sum 外，需加入

(1/Q)∫₀∞[Σ_{r=1}^Q χ(r)ζʳe⁻ᵗ/(1+ζʳe⁻ᵗ)²] dt/t。

其 Mellin/functional-equation 形式含 Lχ′(−1)，因而产生目标 L-values。这也是为何“没有 polar term”不等于“没有未知 period in the first jet”。

## 4. 旧 D_C 单补偿的真实结果

设 κ=ρ√3、a=9√3/32，G=κL，且

Hrep=V−aU4−(κ−a)U2。

这是探索中通过只看两项纯 π² 数据选出的组合。完整 identities 严格给出

Hrep(Pτ)+Hrep(τ)=2(3a−κ)[U2−(L/2)F]。

因此返 0 的 analytic branch 的常数为

G−27√3L/32=√3(ρ−27/32)L。

相应 two-sheet trace 正好是原 C Apéry remainder 的倍数；未知 period 重新进入 Taylor 常数，而没有消失。

**严格边界：**我们没有证明 L∉Q(√3)，所以不能断言该 trace “不在 K[[x]]”。正确结论是：当前假设只给 G=ρ√3L，未给 L 的代数性；此 trace 的 K-Taylor 性及所需 arithmetic type 未建立。不能把它当成已经合法的 CDT arithmetic germ。要排除其落入 K，需要额外定理。

ρ=27/32 时 trace 为0，但该 ρ 与实际正值 G/(√3L) 不符；这不改变一般 trace 的 period-contamination 结论。

## 5. level96 候选 D_C8 与 D_E4

取

D_C8/F=g₃(8τ)−g₃(4τ)，
D_E4/F=g₄(4τ)−g₄(3τ)。

两者在 τ=1/12 都没有 polar term；它们不降低原 q-orders 4、3。以下给出完整 boundary jet，而不是不合法的逐项导数。

在 τc=1/12：

H4/F 的常数 = iπ²(1/16−2ρ/9)，
(H4/F)′ =24G+iπ²(3/4−8ρ/3)。

D_C8/F 的常数 =−4i√3π²/27，
(D_C8/F)′=90L+8i√3π²/9。

D_E4/F 的常数 =iπ²/48，
(D_E4/F)′=6G+7iπ²/4。

C8 的数据用 g′₃(2/3)=−conj(g′₃(1/3)) 得到。E4 另用

g₄(1/3)=G/2+iπ²/12，g₄′(1/3)=5iπ²/8。

这个 E4 导数可合法用周期求和：χ₋₄ 的 conductor4 与 root-order3 互素，按周期12分组后，对每个 t 的远尾 mean 恒等于0。

对于 H*=H4+μD_C8+νD_E4，清除 constant 和 derivative 中两项纯 π² 数据的唯一实系数解为

μ=√3(9−32ρ)/80，ν=(32ρ−9)/15。

但完整 derivative 仍留下

√3L(512ρ²−624ρ+405)/40。

这个二次多项式判别式为 −440064，且首项系数正，所以对任何实 ρ 都非零。也可写成

512(ρ−39/64)²+1719/8 >0。

因此这两个补偿无法同时清除全部 connection data：纯 Tate 部分虽然消了，原 L-period 的 first-jet 部分仍非零。这里排除的是这组 period-free repair，不是证明某未知 L-value 不属于任何给定数域。

## 重放

`check_return_transport.py` / `RETURN_TRANSPORT_OUTPUT.txt` 同时验证：

- 三条完整 P-transport identities 与 trace formula
- 四个真实 Abel derivatives（含 E4 的 root1/3）
- level96 两项纯 Tate linear system 的精确解
- 剩余 L-coefficient 的精确二次式与负判别式
