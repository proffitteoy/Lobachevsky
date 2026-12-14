# Milnor 猜想：Lobachevsky 函数有理点值

对有理数 $r$，$\Lambda(\pi r)$ 之间的有理线性关系，是否全部来自周期性、奇性和分布公式？这是 Milnor 在 Thurston 讲义第 7 章提出的问题。[问题的精确定义与出处](docs/problem.md) · [用户原稿](猜想命题.md)

**一般分母有一份待审的[周期条件证明](research/routes/cyclotomic-fixed-line.md)。** 采用 OpenAI 两篇预印本中的固定直线判据和实现兼容性引理，可以从圆分路径的二维扩张推出猜想。仓库尚未独立核验这两项输入。

## 当前推进对象

**一般分母。** 固定偶分母 $M$ 和非零整数关系方向 $q$。在假定该关系成立时，原 Rodrigues 完整和 $b_m(q)$ 的逼近误差与最终非零性已有推导。要得到整数范数矛盾，还需找到一条无限子列，使这个完整和的真实分母理想范数乘以误差证书趋于零。[条件性证明](proof/MAIN.md) · [未证命题的完整量词](proof/BLOCKER.md)

[原完整和的跨阶限制](research/routes/rodrigues-spacing-20261212/README.md)给出一项待审推导。固定偶分母后，在 $m\le X$ 中，某个非零整数方向使原预算小于 $1$ 的阶数至多有 $O_M(\log(2X))$ 个。这个上界仍允许无限稀疏子列。下一步要控制孤立阶的实际约消。

## 十二分角与其他候选构造

**十二分角的几何构造。** 这个特例等价于正理想八面体和正理想四面体的体积比 $v_8/v_3$ 无理。在 Borromean 环补空间，四条中心边已接成一条连通正向开放链，取轴端点 $1/q$ 和绕数 $k=q^2$，当 $q$ 增大时其总亏损为 $O(1/k)$。另有八块四面体组成的度数一闭链，32 个有向面记录可精确复核，其亏损固定为 $8v_3-2v_8>0$。下一步是把开放链剩余的面全部配好，同时使整条闭链的总亏损仍趋于零。[十二分角专题](docs/N12_CURRENT_STATE.md#geometric-capping) · [四轴构造](research/routes/borromean-edge-length-balance.md#connected-four-stars) · [八块闭链](research/routes/borromean-matrix-audit.md#baseline)

**格点和与行列式。** 对一般分母，提取共同因子 $\pi^2$ 后，有理双重级数与原数族之间有有理可逆变换。十二分角可用两种有理权从两侧逼近格点和之比。逐项减去截断外的值后，所选整数线性和的对数分母降至 $\Theta(\sqrt d\log d)$，与实处的 $\sqrt d$ 阶衰减仍差一个对数因子。[有理约化](research/routes/gaussian-lattice-20261212/README.md) · [平滑截断](research/routes/gaussian-lattice-20261212/smooth.md) · [截断外相减与同时闭路](research/routes/gaussian-lattice-20261212/cycles.md)

## 从这里阅读

| 想了解什么 | 从哪里读 |
|---|---|
| 各条路线实际证明了什么，还缺哪一步 | [当前研究状态](research/status.md) |
| 候选方法如何比较，各自使用什么对象 | [方法总览](research/methods-overview.md) · [证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) |
| 接手一条路线，需要证明哪条命题 | [推进接口](docs/research-main-direction-action.md) |
| 找几何构造、算术推导或原始研究正文 | [路线稿索引](research/routes/README.md) · [结构研究与证据目录](research/structural-period/README.md) |

## 查证据与历史

- 复算八块闭链或查其他实验的输入、程序与核验范围，见[八块闭链复算](experiments/README.md#borromean-eight-tetrahedra)和[实验索引](experiments/README.md)。
- 核对归一化、恒等式和文献出处，见[恒等式笔记](notes/identities.md)和[文献目录](literature/README.md)。
- 查某轮提交、原件或旧结论，按日期查[阶段记录](history/README.md)，按内容查[分类归档](archive/README.md)。[十月十路线接入记录](history/docs/ten-route-intake-2026-10-20.md)保存该次核验的范围。
- 继续维护仓库时，参考[文档归属](docs/research-plan.md)和[仓库约定](AGENT.md)。
