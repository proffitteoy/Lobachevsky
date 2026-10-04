# 完整分布耦合的统一稳定性

2026-10-04。新结果是全参数证明，不是扩大逼近阶数或模数扫描。

[完整证明](THEOREM_ZH.md)证明原两通道矩形系统的统一稳定性 `h <= 7 epsilon`，并给出常数 7 的全参数取等构造。将两个奇素因子的完整分布修正都保留，Neumann 尾质量是 `delta=(p+r-1)/((p-1)(r-1))`。当 `(p-8)(r-8)>56` 时，严格余量 `1-7 delta>0` 接回原 source 的 d=2 系数，证明全部偶导子 `M=2^e p^a r^b`、`e,a,b>=1` 的原有理方向局部单射性。

覆盖例如 `(p,r)=(11,29),(13,23),(17,19)` 的全部素数幂家族，及所有两个奇素因子均不小于 17 的偶导子。p<r 且 p>=11 时，剩余未覆盖的六对在正文列明；含 3、5、7 的双素数家族仍需不同估计。此判据不自动覆盖奇导子。

**一般 Milnor/Lobachevsky 猜想仍未证明。** 本结果处理原 approach 的局部系数；没有得到跨鞍点 source 配对、整数消去 word、完整 CDT 费用或 N=12 的新周期无关性证明。`MAIN` 和 `BLOCKER` 不变。

## 核验

`check_symbolic_identities.py` 仅核验本证明的符号恒等式，不计算新逼近项，不做模数/秩扫描。Python 3.13.5、SymPy 1.14.0 下实际通过 34 项断言；冻结结果在 `symbolic_certificate.json`。无外部独立审稿，不声称文献优先权。

```sh
python check_symbolic_identities.py --out symbolic_certificate.json
```

代码需要 SymPy。来源的固定路径、Git blob 及本轮文献使用边界见 `SOURCE_PROVENANCE.json`。
