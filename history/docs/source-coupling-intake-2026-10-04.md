# Source 重构、精确算术与完整分布耦合：2026-10-04 接入

本批从 `ec0b12c` 同步到远端 `041f9e4`，保留两项已合并研究：`dafa42d` 的矩形／余切／tensor 精算、`a4955d3` 的 source 重构。用户另外提供完整分布稳定性稿及研究包，基于 `dafa42d`。现行结论在[证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md#transport)与[推进接口](../../docs/research-main-direction-action.md#source-retraction-interface)，本页保存发展及接入范围。

## 三组贡献的关系与当前停点

- 辅助矩形全核分类给所有模数的自由度；实际修正余切的非实谱排除指定正定自伴接法，有限 actual 核与辅助核保持分开。
- Source 重构以统一整多项式恢复全部规范源商，双重整除保留参数导数，互补投影保留齐次周期方向；未建立各分量的算术 Taylor 或实际 saddle 配对，群代数和不是一条 continuation word。
- 完整分布稳定性用 $h\le7\varepsilon$ 和全部混合素数幂的 Neumann 质量，在 $(p-8)(r-8)>56$ 范围内补齐原偶导子双奇素因子 $d=2$ 局部单射性；未覆盖的参数族及全局连接继续开放。
- Tensor 原商已有完整逐阶分母公式和无 cutoff 算法；十四个原方向样本保留为有限精算，控制方向没有被当作关系，费用对数与渐近率未冒充有限阶范数证书。

原稿均无外部独立数学审稿。本次核对对象、前提、精确来源与新旧关系，按下述范围重放；没有重审全部历史或完成主猜想。MAIN 数学主链和 BLOCKER 的完整量词保持。

## 原 remote 状态段落

下列保留 remote 状态页当时的三段说明，仅换算相对链接。

新 source 重构给出原规范状态的 h_q=Pi_0 v_a(q)、s_q=Pi_s v_a(q)。Pi_0 保留原齐次周期模态，Pi_s 保持规范源商。原关系只能给两条实际周期行相消，不能把任一分量的周期单独设零。后续应控制这个保留原规范的周期敏感量；完整边界和 Euler 方向继续包含在普通核中。

[完整分母与矩形核续研](../../research/routes/exact-continuation-20261004/README.md)固定基线 `8a5ce1e`，实际通过 530 个直接多项式积分对照、30 个行列式对照、1,440 个 Smith 指数对照、180 个矩形精确秩及十个余切矩阵的双路径检验，并重放十四个完整辅助数哈希。全阶局部结论依赖正文证明，有限检查只核实现；未进行外部独立人类审稿，未重审全部继承的解析定理，未新增外部文献定理。

[统一 source 重构](../../research/structural-period/source-retraction-20261004/PROOF_ZH.md)给全模数推导，实际通过九组符号与精确代数核验，没有增加逼近阶数或扫描范围。d=2,…,5 直接恢复 raw value/参数导数源；任意原固定 d≥2 通过精确右因子交织恢复同一源商，不替换原目标。共同群代数系数分母仅含2M的素因子；N12可取2^330·3^110。完整换叶算术、实际鞍点配对和CDT预算未完成。[系数域复核](../../research/structural-period/source-retraction-20261004/SCOPE_AUDIT_ZH.md)明确这些分量尚无各自的算术 Taylor 结论；外部局部输入的[审读记录](../../literature/reviews/source-retraction-20261004.md)保留共振边界；无外部独立数学审稿。

## 原件选择与容器覆盖

ZIP 有9个文件，全部 CRC、DELIVERY 清单 SHA-256 与补丁指纹通过。五份[研究原件](../../research/routes/coupled-stability-20261004/README.md)保持原字节；[交付说明](../submissions/coupled-stability-20261004/DELIVERY_ZH.md)、[交付清单](../submissions/coupled-stability-20261004/DELIVERY.json)及原阶段状态 `.txt` 快照另存历史，未覆盖当前状态。

独立用户稿只在五个出处链接上与包内稿不同：它使用固定提交的远端 URL。两版正文相同而字节不同，因此[用户原稿](../submissions/coupled-stability-20261004/USER_REPORT_ZH.md)也按原字节保存，没有按字节重复误删。各项路径、大小和 SHA-256 见[接入清单](../../research/routes/coupled-stability-20261004/INTAKE_MANIFEST.json)。

原 ZIP SHA-256 为 `5b113b82e09a790ba8488c42f04850a831063f9aa162179728fca87f168ef4b9`。补丁在独立旧基线目录实际检查并应用，六个目标与原包一致；本机 Git 自动 LF→CRLF 签出，经反转这一已核对的变换后逐字节匹配。补丁只重复已保留的五份研究文件及状态快照，不单独保留这一重复表示。完整覆盖检查后退役根目录稿件和 ZIP，使用解包代码即可本地复算。

## 本机实际重放与未重放部分

1. `verify_recorded_results.py` 重新生成十四个完整 tensor 辅助数，确定性哈希全部匹配；另验证105辅助核维数与实际 $K_{21},K_{105}$ 精确行列式。
2. `verify_source_retraction.py` 九组检查全部通过。Python 版本不同，含版本的 payload SHA 随之改变；两边 payload SHA 均独立重算有效，移除这两个环境字段后其余字段全部一致。
3. `check_symbolic_identities.py` 34项符号断言全部通过，仅移除 Python 版本后完整 JSON 一致，没有排除数学结果字段。

本机 Python 3.12.0rc3、SymPy 1.14.0；作者环境 Python 3.13.5。源字节副本与运行输出隔离，未覆盖冻结结果。机器可读记录在[INTAKE_REPLAY](../../research/routes/coupled-stability-20261004/INTAKE_REPLAY.json)。各来源文件的固定 Git blob 亦本地核对。

原作者另有530条积分、30个行列式对照、1440个 Smith、180个矩形系统及十个余切矩阵双路径检查，本次未全重放。最大值论证、完整无穷 Neumann 估计和取等构造由正文承担；有限检查不作全参数外推。Source 固定 jet 代数模型没有被当作实际共振解析表示的 Levelt 等价。

外部局部输入复用[既有审读记录](../../literature/reviews/source-retraction-20261004.md)，保留页码及共振使用边界；耦合稿的 Okada 出版者信息只属书目核对。本次没有新增外部 PDF 审读、外部数学定理或 BibTeX 项。
