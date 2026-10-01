# 完整五状态 transfer 独立复核

结论：PASS（下述冻结版本与范围）。2026-10-01。

源 BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md SHA256：85c428d7518c7cd55a91ff66e8ff5cbeb3a96c3318bdf46fc87fd00b643a83d6。
脚本 check_dense_five_state_transfer.py SHA256：ebb6f8eed5029b92457850a72a531b8a3a6adc7e9965660a4615dc3fd79f8a65。
依赖五辅助源 SHA256：43570a1483c8c5ded9b609ea8eb3e4539e3af67091a6ecb8eb2a28be57548428（odd projection 已修正）。

## 实际 shift 与端点

r(t+1)/r(t)=A(t)/B(t) 给出 zS(t+1)−S(t)=[zA(t)−B(t−1)]r(t)。对导数求和时 Abel factor 精确留下 (ρ^−1−1)Σ(ρz)^k S′(k)−zS′(1)。中间 r 在1有 double zero，B(t−1) 为 polynomial，故 S′(1)=0。S′ 的 polynomial part 在 z≠1 有有限 Abel 值，proper derivative 绝对收敛；因此余项确实趋零。此证明不需要另行假设无穷 contour 边界。原 root-of-unity Abel functional 与已有 canonical rational/polylog continuation 相同。

这里只将一次 t^5 reduction 用于 (α−t)r 的五个 moments；未把 companion J 的高次幂错误地解释为任意乘 t。所有有限 residues 对 Shift·z^t 的总和因整数平移抵消，故同一 Map 传递实际 Q，继而传递完整 B=E−Q Li₂。所用中间函数事实上仅有 simple poles：上参数的前两次新分母先消耗原区间4N+1,…,4N+4的 double zeros，第三次才留下 simple pole；N≥4 保证该区间存在。

## 24步的实际函数内容

十二次上参数下降、两次上升、十次下参数下降分别对应原文所写 rational factors。全部中间正整数无 pole，1,…,N 的 double zeros 保持，proper degree 由−1先降至−13再回到−1。各次矩阵逆的 determinant 非零，N≥4 排除了 N+1−s=0。

独立重新构造24个标量因子，使用符号 N,z,t 验证了以下两个比值恒等于1：

- rational factors 乘 residue-at0 normalization 与 R_(N+1)(t)/R_N(t) 的比值；
- 全部 move determinants 乘 normalization 的五次方及 z^10，与 [(6N+2)_6/((N+1)^2(4N+1)_4)]^4 的比值。

这是对原文一般因子乘积的独立代数核算；不是用有限 N 扫描替代证明。上参数下降在新参数计算，其他正向 move 在旧参数计算，方向与 αI−J 的 inverse 符号均一致。

## Gauge、分母与实范围

实际 centered moments 恰为 z^(2N)G_N V(R_N)，G_N 与逆均整数、det1。每步标量 z² 对五维 determinant 贡献 z^10，恰好抵消由实际 negative Fourier convention 得到的 raw z^−10。W_N=(6N+1)!/[(N!)²(4N)!] 的相邻比值与所写 determinant 完全一致，N log N 项抵消。

直接 maps 的分母仅 α,z−1；inverse upper moves 额外带 A(α)=α³(N+1−s)² 与 z。normalization 分母、整数 G 以及最终 adjugate/determinant 给出所写 forward support S_N 和 inverse 新增 (6N+2)_6。故 p>6N+7 且 p∤M 时，在每个理想处 forward/inverse 均 integral。g_N,g_(N+1) 的素数支持界由其整除相应 a_0 得到。共同 content normalization 对 determinant 的五次幂处理正确。

此 transfer 是五维复 Fourier state 的 exact relation；若要在实 K 上使用各奇偶不同的 projections，仍须执行相应 restriction/projection，不能把复矩阵直接宣布为同一五维实矩阵。

## 可运行核验与批准范围

已独立运行冻结脚本，(N,z)=(4,2),(5,−2),(6,3/2) 的完整 Q、harmonic-plus-polynomial B、determinant 检查全部 PASS。脚本直接 monic division 生成 polynomial tail，没有仅验 proper part。

批准实际完整 E/Q/B 的24步 transfer、精确 factorial determinant、共同 normalization 和每个有限处的明确素数支持。未证明 entry products 的 archimedean 增长、Plücker minor 高度、完整 gcd 或赢的 all-M 范数估计；未移植 angular Casoratian。
