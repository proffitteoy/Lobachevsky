# 文献导读与核查记录

核查日期：2026-09-22。共整理 **11 项文献（含 2 项待分辨的延伸线索），8 份公开 PDF 已保存**。全文已保存不代表已完整审查证明；下面明确记录本轮阅读范围。版本、页数和 SHA256 见 [manifest.json](manifest.json)，可引用条目见 [references.bib](references.bib)。

## 建议阅读顺序

先读 [T] 的猜想原文和 [LL] 的现代问题分解，再读 [CDT24] 的主定理。[M83] 和 [GMR11] 是需要补齐全文的经典基础。[P24]、[CLM+26] 用于几何背景。

| 编号 | 文献及来源 | 本轮核查范围 | 本地文件 |
|---|---|---|---|
| T | J. W. Milnor, **Computation of volume**, in W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, Chapter 7. [SLMath 原始讲义](https://library.slmath.org/books/gt3m/PDF/7.pdf) | §7.1；A/B 位于印刷页 159、PDF 第 5 页；基本恒等式及小规模数值搜索说明 | [PDF](sources/thurston-ch07.pdf) |
| M83 | J. Milnor, **On polylogarithms, Hurwitz zeta functions, and the Kubert identities**, *L'Enseignement Mathématique* 29 (1983), 281–322. [DOI](https://doi.org/10.5169/seals-52983) | DataCite 书目核实；全文下载失败。其他论文的参考文献中偶见 “their Kubert identities”，这里采用档案登记标题 “the Kubert identities” | 未下载 |
| GMR11 | S. Gun, M. R. Murty, P. Rath, **On a Conjecture of Chowla and Milnor**, *Canadian Journal of Mathematics* 63(6) (2011), 1328–1344. [DOI](https://doi.org/10.4153/CJM-2011-034-2) | Crossref 书目；维数下界由 C12 第 2 页及 LL 第 2 页交叉核查。本轮未读原论文全文 | 未下载 |
| C12 | T. Chatterjee, **On the dimension of Chowla-Milnor space**, *Proceedings of the Indian Academy of Sciences — Mathematical Sciences* 122(3) (2012), 313–317. [arXiv v1](https://arxiv.org/abs/1308.6445v1) | 5 页短文的第 1–3 页：引言、主定理、余切导数公式；正式发表年 2012，arXiv 上传年 2013 | [PDF](sources/chatterjee-2012.pdf) |
| P24 | A. Papadopoulos, **Some footnotes on Thurston's Notes “The Geometry and Topology of 3-manifolds”**. [arXiv v1](https://arxiv.org/abs/2402.08302v1) | §7，PDF 第 21–23 页；历史背景和 Milnor 1978 手稿的记载。此处引用预印本，未独立核实最终书籍版页码 | [PDF](sources/papadopoulos-2024.pdf) |
| CDT24 | F. Calegari, V. Dimitrov, Y. Tang, **The linear independence of 1, ζ(2), and L(2, χ−3)**. [arXiv v2](https://arxiv.org/abs/2408.15403v2) | 摘要、引言、Theorem A（第 3 页）、相关推论和参考文献；未完整审读 218 页证明 | [PDF](sources/calegari-dimitrov-tang-2024.pdf) |
| LL | L. Lai, J. Li, **A partial result towards the Chowla–Milnor conjecture**. [arXiv v2](https://arxiv.org/abs/2505.12687v2) | 第 1–3 页定义及 Theorem 1.5、证明结构、参考文献。首稿 2025-05-19，v2 更新 2026-04-09；不要只按文件名中的 2025 判断版本 | [PDF](sources/lai-li-2025.pdf) |
| CDT25 | F. Calegari, V. Dimitrov, Y. Tang, **Arithmetic holonomy bounds and effective Diophantine approximation**. [arXiv v1](https://arxiv.org/abs/2510.04156v1) | 摘要、§5.1、Theorem 5.1（第 15 页）；有效无理性度量。预印本上传 2025；PDF 有 2026 SIAM 版权标记，正式出版元数据待核实 | [PDF](sources/calegari-dimitrov-tang-2025.pdf) |
| CLM+26 | E. Chesebro, J. Lanier, E. N. McQuire, J. Morgan, J. S. Purcell, H. Segerman, **Volumes of ideal hyperbolic drums**. [arXiv v1](https://arxiv.org/abs/2602.22389v1) | 摘要、引言、Theorem 1（第 4 页）；理想双曲反棱柱体积公式。全文没有给出本仓库猜想的解决结果 | [PDF](sources/chesebro-et-al-2026.pdf) |


## 延伸线索：尚不能并入本猜想的直接进展

| 编号 | 文献及来源 | 核查内容和缺口 | 本地文件 |
|---|---|---|---|
| BG17 | J. I. Burgos-Gil, S. Goswami, **Higher Arithmetic Intersection Theory**. [arXiv v2](https://arxiv.org/abs/1712.10150v2) | 首稿 2017，v2 更新 2018-04-06。摘要和第 66 页以 Milnor 的二重对数值猜测为条件，讨论高阶算术交叉配对的非平凡性。其引用为 M82 第 21 页；涉及 $\alpha\in\mathbb Q(i)$ 的值，不能未经核查直接视为讲义有理倍角 A/B 的应用 | [PDF](sources/burgos-goswami-2017.pdf) |
| M82 | J. W. Milnor, **Hyperbolic geometry: The first 150 years**, *Bulletin of the American Mathematical Society* 6(1) (1982), 9–24. [DOI](https://doi.org/10.1090/S0273-0979-1982-14958-8) | Crossref 书目已核实；AMS PDF 入口 HTTP 403，未取得全文。需检查第 21 页猜测原文及其与 A/B 的关系 | 未下载 |

BG17 展示了值得追踪的算术几何联系，但其条件性结论不构成解决本仓库猜想的证据。

## C12 的具体结果

当奇整数 $k>1$ 且 $q,r>2$ 互素时，$\dim_{\mathbb Q}W_k(q)\geq\varphi(q)/2+1$ 与 $\dim_{\mathbb Q}W_k(r)\geq\varphi(r)/2+1$ 至少一个成立。它不是对每个固定模数都独立增加一维的定理，也不是本项目的 $k=2$ 问题结论。

## 原文、文本和引用的使用

- `sources/*.pdf` 是下载原件；不在其上写入批注或修改内容。
- 同名 `.txt` 是通过 pypdf 6.10.0 提取的搜索辅助文本，标有 `=== PDF page n ===`；控制字符已清理，版面和公式可能失真，引用应回到 PDF。
- 未下载文献的 `local_pdf` 在清单中为 `null`，不以空文件占位。
- 参考文献中提及的 Okada、Nesterenko、Fischler、Bloch 群和 Borel 调节子等是后续可追踪线索，本轮没有冒充逐篇核查。
- 这些材料仅作本地研究收集；如以后准备公开仓库，应先检查各 PDF 的分发许可。
