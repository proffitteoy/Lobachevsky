# 证明与复算归档

[主稿](../proof/MAIN.md)只沿圆分路径的二维扩张证明 Milnor 猜想的条件结论。以下材料按原来解决的问题归档。文中的“当前”和“下一步”按各稿日期理解，归档不改变证据等级。

| 主题 | 从哪里读 | 保留的关键问题 |
|---|---|---|
| 圆分扩张的补充结果 | [一般判据与对称幂](routes/symmetric-powers.md) · [Bloch 类对照](routes/bloch-regulator.md) · [有限层分裂](routes/dyadic-splitting.md) | 代数无关性需要更强的输入。最小分裂次数尚不能排除指定复嵌入上的零关系 |
| 原 Rodrigues 主线 | [连续论证](rodrigues/MAIN.md) · [六份引理](rodrigues/lemmas/) · [旧命题 B](rodrigues/BLOCKER.md) | 同一个完整和的分母理想能否在无限子列上满足净量估计 |
| 指定实嵌入的直接估计 | [短区间和正积分](routes/single-embedding-local.md) | 适用方向的限制与十二分角均值问题 |
| 十二分角 | [几何、格点和算术证明稿](n12/README.md) | 整数闭链的总亏损、格点分母与整数分离 |
| 其他构造 | [路线与代码](routes/README.md) · [方法总表](methods-overview.md) | 每种方法的对象、定理和限制 |
| 换线前的状态 | [进展汇总](status.md) · [原证明地图](routes/ACTIVE_PROOF_MAP_ZH.md) · [待证命题](research-main-direction-action.md) | 旧引用中的“主线”“当前”和“下一步”均按原稿日期理解 |
| 历次提交与实验 | [提交和阶段稿](submissions/README.md) · [实验](experiments/README.md) · [日期索引](../history/README.md) | 原始文件、输入、命令、哈希与实际核验范围 |
| 早期原件与阶段判断 | [9 月 22 日原稿](submissions/research_derivations_zh.md) · [9 月 23 日方案](n12/n12-mainline-proposal-2026-09-23.txt) · [圆分阶段日志](GLOBAL_CYCLOTOMIC_CURRENT_STATE.md) | 旧稿中的研究方向及证书范围以原文日期为准 |

<a id="methods"></a>

## 其他方法的适用范围

| 方法 | 能得到什么 | 尚需什么 |
|---|---|---|
| [指定嵌入的直接估计](routes/single-embedding-local.md) | 短区间和特定符号方向的非零性 | 覆盖任意支撑和系数 |
| [Rodrigues 完整和](rodrigues/MAIN.md) | 误差界、最终非零性与整数范数判据 | [真实分母理想的子列估计](rodrigues/BLOCKER.md) |
| [十二分角几何](n12/methods.md#geometric-capping) | 连通开放链、一个固定亏损的闭链 | 在补全配面的同时使总亏损趋零 |
| [格点与 Hankel 行列式](../research/routes/gaussian-lattice-20261212/README.md) | 有理约化、双侧逼近、若干局部赋值公式 | 控制同一对象的完整分母 |

[短区间估计](routes/single-embedding-local.md#result)固定支撑大小和系数增长条件。[Rodrigues 跨阶计数](../research/routes/rodrigues-spacing-20261212/README.md)仍允许无限稀疏子列。各自的缺口独立保存。

## 路径如何对应

- 早期原件 `research_derivations_zh.md` 与 `notes/n12-mainline-proposal-2026-09-23.txt` 分别移入 `archive/submissions/` 和 `archive/n12/`。前者见[原始接收记录](../history/docs/research-intake-2026-09-22.md)，后者检出时保留移动前工作区的 CRLF 换行，SHA-256 为 `67aab2cc6888a22070c64213c21ef929de8cf986a07308fbe4d60c4bb7bf6254`。归档前后 Git 保存的文件均用 LF 换行，SHA-256 为 `6fe76ef4898844a8943caa00a390a84f9a0d7bb2d29c4dad18b262e0430675b1`。旧提交中注明的文件名仍按相应提交解析。
- 原 `proof/MAIN.md`、`proof/BLOCKER.md` 和引理正文一起迁至 `archive/rodrigues/`。早期稿中的 $b_m(q)$、$\Delta_{M,m}$ 和 $\mathcal N_m(q)$ 均从此处查。算术命题 B 与 Milnor 猜想 B 是两个不同的陈述。
- 原 `research/routes/` 中的圆分路径稿升为主稿。其余独立稿及两个 Borromean 验证程序移至 `archive/routes/`。旧十二分角算术稿在 `archive/n12/`。仍有来稿引用的旧路径只保留定位说明。
- [按日期保存的研究包](../research/routes/README.md)、[结构研究证据](../research/structural-period/README.md)、[实验原件](../experiments/README.md)和 [历史提交](../history/README.md)保留原址。复算按对应记录中的环境和限制执行。
- 2026-10-20 的[十路线收据](../history/docs/ten-route-intake-2026-10-20.json)同时固定了当时的首页和证明页。[复核方法](experiments/README.md#ten-route)区分冻结的来源文件和当时的阅读文件。
