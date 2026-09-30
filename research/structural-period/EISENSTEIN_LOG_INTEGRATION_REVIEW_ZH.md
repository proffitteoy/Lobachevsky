# 对数幂抽取一次积分成本：独立审稿

相关：[整数行能量基线](EISENSTEIN_ENERGY_BASELINE_ZH.md)、[显式树模板](EISENSTEIN_EXPLICIT_TREE_TEMPLATE_ZH.md)、[对数积分成本比较](EISENSTEIN_LOG_INTEGRATION_COMPARISON_ZH.md)。各稿有对应独立审定。

2026-09-30。全文通过。[EISENSTEIN_LOG_INTEGRATION_COMPARISON_ZH.md](EISENSTEIN_LOG_INTEGRATION_COMPARISON_ZH.md) 的 SHA256 为 `ac1472a2341635069af87c1baf15ded19d3554f9aac56598e84a470761f79f4c`。

对 \(m=k+3\)、\(e=(1^k,0^3)\)，已核 CDT Definition 6.0.1 的函数满足
\[
 I_\xi^m(\xi)=\sum_{h\ge1}\Phi(m-h\xi)/h\quad(\xi\ge1).
\]
目标函数在 \([0,1]\) 严格下降，随后凸，导数为
\(k-\sum_h\min(1,(m-h\xi)_+)\)。恰有前 \(k=m-3\) 层取 1、其余层取 0 的区间为
\[
 \frac m{m-2}\le\xi\le\frac{m-1}{m-3}.
\]
在此平台上，\(k\xi+I_\xi^m(\xi)=(m-1/2)H_k\)，故精确成本为
\[
 \tau^\sharp(e)=\frac{(2m-1)H_k}{m^2}.
\]
所有端点和系数均通过，渐近为 \(2\log k/k\)。

抽出 \(n^{-1}\) 后，第 \(j\) 个 log 行确实只删除大小 \(1/(rj)\) 的对角 cell。这里应将删除项视为独立列层，不能利用 floor 的错误可加性。对奖励和的最大化直接给 \(\tau^{\flat\flat}\) 的次可加性。

单个非零 cell 大小 \(a\)、行质量 \(1/m\)，其精确成本为
\[
 2\int_0^a\min(1/m,1-x/a)\,dx=a(2/m-1/m^2).
\]
所以总节省至多 \(\tau^\sharp/r\)，不等式方向必须是
\[
 \tau^{\flat\flat}(b')+\tau^\sharp
 \ge\tau^{\flat\flat}(b)+(1-1/r)\tau^\sharp
 >\tau^{\flat\flat}(b)\quad(r>1).
\]
该结论与 B 两列的具体大小无关，对所有方向参数 \(m_0\) 成立，也不依赖旧闭式在 \(r\ge3\) 的特殊分段。

裁决范围正确：严格更差的是这两个既定证书之间的比较。未重新证明短区间算术级数 LCM 评价前，不能将 \(\tau^\sharp\) 除以 \(r\)；反过来，本结论也不排除新的逐系数抵消、其他积分核或新的算术评价。
