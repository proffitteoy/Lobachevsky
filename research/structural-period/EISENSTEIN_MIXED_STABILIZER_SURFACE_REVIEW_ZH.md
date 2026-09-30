# Mixed stabilizer 曲面：独立审稿

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。全文终审通过。末节已补填点轨道条件并读回；具体 H_* 的群、曲面、严格增容及 TP 结论均成立。最终源 SHA256：`8bb6255d6aa2d41b6c34f6bcfd0d5fcdb6a50353365e94abe8be162e650f2204`。源 [EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)。

## 1. 真实保留的生成元

新 primitive jet 强迫目标局部周期恰为 J_new。因此旧较短目标 parabolic 不能继续当成 scalar symmetry；也可能已不属于新 forcing 的模群，其误差未必仍是两个一次 cocycle 系数。稿中没有把旧群直接添上 γ。

新 P 的周期为 J_new，整条 S 级数固定；γ 则由已审 rank 2 的完整消去固定，A=T² 由实际 q 周期固定。这三条都是实际标量不变性，不只是 forcing 系数不变。

## 2. Ford 圆与填后拓扑

γ₀=A^{-m}γ 的源、目标圆心由 −D/C 与 (a−2mC)/C 得到，正是稿中的 x₋、x₊。N/d∈(2,4)，以 m=1 或2把目标圆置于竖条内。N/d 与有关整数的距离至少1/d；1/(2d²) 和圆半径1/C严格小于这些间隔。因此除 P 两圆在0的切点外，所有边界分离。

圆盘配对与竖边配对给三个自由生成元。m=1 时 γ 两区间包围 P 两区间，m=2 时 γ 两区间位于 P 的同侧；两种排列都不交错，故 genus 为0。只有0和∞两个切点循环是 cusp，其余为 funnels。由秩3与 Euler 特征，funnel 数恰为2。

∞的宽度为2；0处任何更小宽度会违背非零 primitive jet，故宽度恰C。填入这两个合法 cusp 后为 annulus。t 全纯、恰有一个简单零点和一个阶 J_new 的1/16点；在其 universal disk 上，两类点各有无限多个 lifts。稿中没有误用旧 thin disk 的唯一 lift 性质。

## 3. 严格容量比较与积分边界

Y₀→Y_* 的商映射在两 cusp 延拓，原点局部导数非零。提升到 universal disks 后，φ₀=φ_*∘f。若 f 为 automorphism，φ₀ 会有无限零点，与已审 thin disk 的唯一零点矛盾。故 Schwarz 严格给 |φ_*′(0)|>|φ₀′(0)|>1。这只比较同一个新 J，不比较旧小 level 的模板，也不量化能量收益。

U·dφ/φ 在所有零 lifts 均全纯，第一积分存在。其在不同零 lifts 的值可能有 annulus period 差；再次积分时可能产生极点。文稿正确保留这个缺口，没有免费移植长积分链。

## 4. 具体 H_* 的全部相位与 TP

填点杀掉 A、P，annulus 基本群由 γ 生成。它在全部 t=0 lifts 的 root 值恰为由 κ(γ)=1−d² 生成的相位子群。由于
\[
 \gcd(2Nd^3,1-d^2)=\gcd(2N,1-d^2)\ge8,
\]
最近的 ζ_J^{±1} 都不出现。任意 ψ=(1−w)/16 命中相应 y_± 都会迫使 t=0 且出现这两个相位，因此它们确在整个像域中被省去。原 TP 上界于是严格适用于当前具体曲面。这里不需要重复逼近其常数。

结合当前 m₀=1 的显示证书与合法整数行能量基线，当前这一图和这些既有证书不能完成 CDT 严格矛盾。该结论不排除新的算术评价、不同 forcing 或额外合法填点。

## 5. κ mod2 的正确范围

在 Γ(2) 中，下左项满足
\((C_{gh}/2)\bmod2=(C_g/2+C_h/2)\bmod2\)，因为两个对角元都是奇数。该 homomorphism 在 A 上为0、在 U 上为1，因此
\[
 \kappa(g)\equiv C_g/2\pmod2.
\]
故 Γ(2)∩Γ₀(4) 中所有环路的 κ 都为偶数，Γ_eff 确属于其中。

但是这个群条件只控制同一个 base cusp 轨道的返回相位，不能单独控制另一个 cusp 轨道被填入后的 root 值。例如 Γ(4) 的 λ=0 cusps 包括 ∞ 与 U∞ 两类；sqrt(1−λ) 在它们分别为±1，尽管该群的全部 κ 都为偶数。更一般可在 kerκ_J 中取有限指标群，并填入多个 λ=0 cusp；不同 cusp 轨道仍可携带不同 J 次根值。

这只是纯几何反例，未声称当前 B_* 在这些额外 cusp 全纯。它说明要把当前 TP 结论推广到新增群，必须另证所有合法零 cusp 都属于已控制的轨道，或直接核全部新零 cusp 的 root 值。仅证明新 kernel 元素仍在 Γ_eff 不足。

作者已把末段限定为继续只填 base∞轨道及已核 target 轨道的构造；若允许新增合法 cusp 轨道，则回到逐类 germ/相位检查。该修正不影响 §§1–4 对当前 H_* 的任何结论。

## 6. 系数与全部地方

Γ_eff 的两条 congruence 条件确保证原尺度和 n 尺度 forcing 的模性；因 L 被4整除，theta 字符也平凡。这不意味着整个 principal-level 函数域都被固定，选取的代数系数子域和行数仍需核查。指定嵌入的 B_* kernel 与 η=0 也没有自动转给其他共轭。文稿对这些算术及能量接口的限定正确。
