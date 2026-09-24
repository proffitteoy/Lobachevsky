# Milnor 猜想：Lobachevsky 函数有理点值

**当前有 $N=12$ 专题、一般 $N$ 的正滤波路线及角色调节子算术路线；均尚未完成猜想 B 的证明。** N=12 专题材料已并入[完整研究现状](docs/N12_CURRENT_STATE.md)；两份新增结构结果串成的[完整论证稿（保留缺口）](docs/N12_PROOF_WITH_GAP.md)给出可用于推广的证明接口。N=12 专题的剩余目标是：对指定的两个特殊值 $S_1,S_2$，在无限递增阶数上证明两组独立整数形式的可认证上界同时趋零；或证明一组实际非零的整数形式上界趋零。稀疏子列足够，固定正指数余量并非必要。已得有限阶证书，以及后来提高至 $10^{97}$ 的有限高度无关系结论，均不完成无理性证明。

研究对象是 Thurston 讲义第 7 章中由 J. W. Milnor 提出的猜想：对每个整数 $N\ge3$，$\{\Lambda(\pi j/N):0<j<N/2,(j,N)=1\}$ 在 $\mathbb Q$ 上线性无关，其中 $\Lambda(\theta)=-\int_0^\theta\log|2\sin u|\,du$。[用户原始命题](猜想命题.md)原样保留；[问题与出处](docs/problem.md)、[N=12 精确约化](docs/N12_REDUCTION.md)解释定义及 $S_1/S_2$ 的等价性。一般 $N$ 的圆分路线已推进到旧固定余量逐点取模证书的禁阻，以及覆盖全部分母的每阶正规 Chebyshev 正核构造；其整数满秩方向仍未闭合。角色调节子新报告的模素数满维也尚未连接到指定实 regulator 的单射性；两条一般 $N$ 路线见[圆分路线状态](docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)。

阅读顺序：[N=12 研究全貌](docs/N12_CURRENT_STATE.md)与[一般 N 圆分路线](docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md) → [下一阶段行动](docs/research-main-direction-action.md) → [原始报告及证书](experiments/README.md)。此前阶段的推导和已删除原件的来源说明在[历史库](history/README.md)。[文献目录](literature/README.md)和[引用数据库](literature/references.bib)用于查证外部出处；报告引用而仓库未独立核查的文献，按主文档的证据标签阅读。

`docs/` 保留当前问题、约化、状态和行动入口；`experiments/results/` 保存可复现包与原始证书；`history/` 保存阶段文档和原始提交；`notes/` 保存基础恒等式及用户原方案。研究记录须区分提交者全阶证明、独立审稿、本机有限验证和待证目标，不能从数值未发现关系推断无理性。项目规则见 [AGENT.md](AGENT.md)。
