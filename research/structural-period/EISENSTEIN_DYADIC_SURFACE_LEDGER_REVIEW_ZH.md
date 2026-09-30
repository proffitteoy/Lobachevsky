# Dyadic 曲面与全共轭账本的独立审定

相关：[一般zero-cusp条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[dyadic中性满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)、[真实曲面与全共轭账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)。单一关系的合法运输及逐嵌入cusp条件仍须保留。

2026-09-30。审定对象：[EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)，终稿 SHA256 `76c3e2acc7f49561f829d64f6bc36bdffc5e1deac1869ee1875bcf3d9269f3b8`（已读回 §5 共轭范围修订）。输入为已独审的 [DYADIC_NEUTRAL_SURJECTIVITY](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_REVIEW_ZH.md) 和 [一般 zero-cusp 条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_REVIEW_ZH.md)。本次重新计算宽度、基本域、root 相位、群指数、全共轭比例及能量阈值；有限数值测试不承担证明。

**裁决：通过。§5 已按审稿明确共轭后有理 cusp 条件仍需复核；修订已读回。这个限定不损害文中协议下的上界和 no-go。** 指定嵌入的真实 disk 及统一容量上界成立；最后结论只针对明示的单一关系运输、其它地方使用 q-disk 和现有两半列分母证书。没有完成主猜想，也没有排除其它曲面或算术证书。

## 1. 最小 congruence 宽度

对 σ 第一列 (a,2^h)，σT^(2k)σ⁻¹ 的条件确为 L|2ka2^h 和 2L|k2^(2h)。写 L=2^e m、m 奇，第二条件强制 k 的奇部分为 m；第一条件可能少掉 gcd(a,m)，但取两条件最小公倍数后没有少掉 m。因此

- h=1：k=L/2
- 2≤h≤H：k=L/2^(h+1)
- ∞：k=1；0：k=2L=J

这里 e≥H+2，所有指数非负。这是该安全 congruence 群的最小宽度，未声称是具体函数的绝对最小周期。

forcing 群检查也成立：对 G_w(2τ)，变换矩阵为 (a,2b;C/2,d)，其下左项被 2L 整除；a,d≡1 modL。原 theta 因子所需 character 同时平凡，因为 L 被 8 整除。已核局部展开在 P=η+π²R=0 后只剩常数加收敛 Fourier 级数；forcing 的上述周期经两次积分不会留下线性项。故这些宽度确实给原 B_H 的 parabolic 对称，而非仅给其二阶导数的对称。

## 2. 基本域和全部端点

h=1 有两个 selected 点；h≥2 有 2^(h−1) 个，总数 2^H。parabolic 的 isometric circle 半径为下左矩阵元绝对值的倒数，给 r₁=1/(4L)、r_h=1/(L2^h)。目标 0 的半径同为 1/(4L)。注意一对圆在实轴共占 4r 的区间。

所有圆对的切点间距至少 2^(−H)，圆对延伸长度最多 1/(2L)，而 L≥12·2^H。因此不同圆对严格分离，全部在竖条内部。每对圆在其指定 cusp 相切；竖直边配对给 ∞ cusp。实轴配对没有交错，标准基本多边形的端点循环恰为这些 parabolic 循环，剩余外边界连成一个 funnel。因此自由秩、cusp 数均为 2^H+2，genus 为 0，funnel 数为 1；填入这些 cusp 后为 disk。

λ 的这些 cusp 类型只有 0 和 1，故 t 无极点。各 zero 阶数分别为 1 和 k_h，唯一 t=1/16 点阶数 J。不存在未枚举的其它 cusp orbit。旧 thin disk 到新 disk 的商映射提升为 pointed disk 映射；若是 automorphism，两个 t 函数的零点集合必须一致，而新图有额外零点，矛盾。Schwarz 引理给严格 conformal radius 增大。每层圆对总长度 2/L、目标 1/L 也核准；这些长度没有被用作未证明的容量极限。

## 3. 全局 root 与两穿孔界

disk 内 1−16φ_H 的唯一零点阶数是 J，故归一化 root w=(1−16φ_H)^(1/J) 全局存在。也可由各 cusp parabolic 的 winding 直接核验。其在 base ∞ 的值为 1，在 ±1/2 的值为 ζ_J 的相反一次幂。

h≥2 时可取 σ∈Γ(2)，第一列为 (a,2^h)。已核同态 κ mod2=C/2 mod2，故这些零点的 root 初值为偶数相位。更换 cusp 代表不改变这里的结论：T² 的 κ 为 0，已配对生成元的 κ 被 J 整除。全部 zero orbit 已列尽，因此 ±3 的相位确实不存在。这个结论与旧稿只分析 base orbit 的不足不同，依赖本稿的完整 cusp 枚举。

于是 ψ=(1−w)/16 真正在整个 disk 省去 y_{±3}。两穿孔 metric 的规范给

|φ_H′(0)| ≤ J tan(3π/J) K(1/2)²/(2π).

由 J≥48、K(1/2)≤5π/8，右边严格小于 75π²/[128(1−π²/512)]<6。所有 2π 因子相符。这个是实际图的上界；已证下界仍只是严格大于旧 thin 图，不能将 6 当成可达到的容量。

## 4. 字段与指数

Taylor 系数位于 Q(ζ_L)：dilation 改变 q 指数，不把系数字段扩大到 ζ_{2L}。primitive jet 的共同 root 展开使用 2L 阶根，不能据此误报 Taylor 字段。安全全 level 模函数域取 Q(ζ_{4L}) 正确；因 L 被 8 整除，扩域次数确为 4。

模 R=4L 的群像恰有 4 个 a≡1 modL 的选择；d=a⁻¹ 唯一，b 有 R/2 个偶数选择，C=0。其阶为 8L。SL₂(Z/RZ) 的阶是 (4L)³∏(1−p⁻²)，而 −I 不在此子群中。因此 projective index 为 4L²∏(1−p⁻²)，除以 Γ(2) 的 index 6 给 d₀=(2/3)L²∏(1−p⁻²)。不能遗漏 −I 的因子 2。

determinant-unit 对角共轭只乘 b、C 以单位，保持这组整除条件，故安全字段上的全部系数共轭仍在同一 congruence 函数域。现有整数 Taylor 基方法和同图亚纯性可应用。q 首项非零及 rate 1 使用已审分母定理作为输入；固定的 λ 分母只改变一次常数，不给 H 方向的稀疏收益。

## 5. 单一关系的全共轭范围

对非零有理 odd 向量 q，其 projective stabilizer H_q 为子群。若等于整个 unit 群，则有限群作用于有理一维空间只能取 ±1，q 为 odd quadratic character 的倍数。

文中此方向的 period 非零公式也可直接独立推出。先对 primitive conductor f 的完整余数求和，再对 p|M、p∤f 作 Möbius 排除：未排除和的 Li₂ 分布因子是 f/M；每个排除素数贡献 −pχ*(p)。因此得到

(f/M)∏_{p|M,p∤f}(1−pχ*(p)) τ(χ*)L(2,χ̄*).

全部因子非零；s=2 的 Euler product 绝对收敛。这里没有对一个未知 period 关系施加 Galois。故假想 relation 的 H_q 必为真子群，比例至多 1/2；安全扩域的 restriction 等纤维，比例不变。

**需精确保留的限制：** η_σ=0 不自动推出共轭函数的 P、R 同时为零。原稿选定的 rational λ 在 j→uj 后可能不再消去 Bernoulli cusp 条件；不能对解析展开中的 π² 系数直接使用系数 Galois。因而 H_q 内的地方只能使用逐一核准的 dyadic 填点子集，或在上界证明中宽松赋予它们理想容量 6。子集图的容量不超过完整 dyadic 图的界。H_q 外在本协议中用 q-disk。这足以推出 S<½log6<1，并不需要声称所有 H_q 地方已有同一完整 filled 图。

这也不证明 H_q 外的 η_σ 实际非零；若有额外已证关系或不同合法图，本节协议就发生改变，须重新核算。

## 6. CDT 与能量结论

重新读取 CDT 主文 Remark 8.2.42：其数域版使用每个复嵌入的 φ_σ、归一化平均 log|φ_σ′|，并对能量作同样求和。不存在把指定单个复地方的大小直接当作全局大小的步骤。closed-disk 应用应先缩盘；代数辅助行若有极点，按已核亚纯版本或共同分母清除处理。

对同一地方图上真实存在的 u 条整数行，独立应用零分母成本的定理得 E≥uS。当前两半列 rate 1 矩阵的成本 τ=1−u²/m²。若完整反证 m(S−τ)>E 成立，则 m>u 且

S>mτ/(m−u)=1+u/m≥1.

若 m=u，则本来没有非整数辅助行，严格反证同样不可能。与 S<½log6 的冲突成立。它是当前明确协议和显示分母矩阵的统一障碍，不是所有 neutral forcing、全部 denominator profiles 或全 monodromy 的否定定理。
