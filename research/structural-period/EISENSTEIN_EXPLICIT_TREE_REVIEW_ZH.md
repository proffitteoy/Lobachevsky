# 显式 T 树模板：独立审稿

相关：[整数行能量基线](EISENSTEIN_ENERGY_BASELINE_ZH.md)、[显式树模板](EISENSTEIN_EXPLICIT_TREE_TEMPLATE_ZH.md)、[对数积分成本比较](EISENSTEIN_LOG_INTEGRATION_COMPARISON_ZH.md)。各稿有对应独立审定。

2026-09-30。全文通过。[EISENSTEIN_EXPLICIT_TREE_TEMPLATE_ZH.md](EISENSTEIN_EXPLICIT_TREE_TEMPLATE_ZH.md) 的 SHA256 为 `52b1ca90a6227fa16439fee2e6e029310b482ebff9af257c8f83ea90f693e8e1`。

1. 坐标 \(z=1/(w-1)\)、\(w=1-16y\) 将非零 \(y_j\) 送至 \(-1/2-(i/2)\cot(\pi j/J)\)。这些点全部位于所删竖直线段，极端高度正是 \(a=\frac12\cot(\pi/J)\)。树还包含 \(z=0\)，排除 \(y=\infty\)。其球面补集单连通，包含原点的 \(z=\infty\) 与目标 \(z=-1\)。

2. 第一 Joukowski 的端点为 \(c-2d=-2\)、\(c+2d=B_0\)，故外圆盘恰映到割线 \([-2,B_0]\) 的补集。按无穷处分支取根后，第二映射得到 \(\{|w|>1\}\setminus[1,R]\)，其中 \(R+R^{-1}=B_0\)、\(R-R^{-1}=1/a\)。第三映射把单位圆映到竖线段，把 \([1,R]\) 映到横枝 \([-1/2,0]\)。因此整个映射是所述补集的双全纯参数化，不是仅局部公式。

3. 无穷处首项 \(z\sim ad/(2u)\) 给 \(|\psi'(0)|=1/(8ad)=\frac12\tan(\pi/(2J))\)，与 \(P_J'(0)=J\) 合成得真实导数 \(\frac J2\tan(\pi/(2J))\)。该函数对 \(J\ge4\) 单调下降，位于 \((\pi/4,2(\sqrt2-1)]\)，严格小于 1。

4. \(z=-1\) 对应 \(w=-R\)、\(\eta=-B_0<-2\)，目标确在盘内。其余所有 \(t=0\) 候选都在边界树上，唯一保留的原点为初始合法分支；\(t=1/16\) 只有目标一个 lift，分歧阶 \(J\) 消除已知有限 Puiseux monodromy。\(\eta_c=0\) 下标量 \(B\) 的目标分支全纯，因此在单连通补集内没有残余 monodromy。积分核也因唯一原点的消失性而全纯。

5. 足够接近 1 的缩盘保留目标，并给闭盘邻域条件。但导数始终小于 1，不能得到任何非负分母成本下的正预算。文稿没有将容量上界误写成下界，也没有将这张图与更强薄群图混同。
