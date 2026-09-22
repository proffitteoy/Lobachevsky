# 检索原始记录

本目录记录 2026-09-22 首轮调查的原始响应，用于复查检索范围；文件的存在不代表其中每个搜索结果都与本题有关。

| 文件 | 用途与限制 |
|---|---|
| `arxiv-milnor-lobachevsky.xml` | `all:Milnor AND all:Lobachevsky`，主要命中几何背景 |
| `arxiv-chowla-milnor.xml` | 精确术语 `Chowla-Milnor`，定位 LL 的 2026 年修订及 Chatterjee 文献 |
| `arxiv-cdt.xml` | 三位作者联合检索，定位 2024 主结果及 2025 后续论文 |
| `arxiv-chowla-and-milnor.xml`、`arxiv-milnor-dilogarithm.xml` | 补充宽词查询；后者定位 BG17，再追踪 M82。并非所有带 Milnor 的二重对数论文都涉及本仓库猜想 |
| 其余 `arxiv-*.xml` | 更宽或更窄的交叉查询，包括同名猜想、Clausen、Kubert；部分无结果或大量偏题。查询原式、返回条数和总命中数保存在 XML 中 |
| `datacite-milnor.json` | Milnor 1983 论文的档案 DOI、题名和链接 |
| `crossref-gmr2011.json` | GMR11 的期刊书目元数据 |
| `crossref-milnor1982.json` | 延伸线索 M82 的书目元数据；对应 AMS 全文入口返回 HTTP 403 |
| 其余 `crossref-*.json` | 未精确命中目标的探索性查询，不作为相应目标论文的证据 |
| `bing-*.xml` | 偏题结果，未用作数学进展依据 |
| `mathoverflow-*.json` | 探索性问题检索，未用作定理来源 |
| `milnor-preprints.html`、`murty-*.html` | 作者主页与出版物页的抓取记录；未由此取得所需经典全文 |

arXiv 多数查询最多返回 30 条且按提交时间排序，不能据此声称检索穷尽。后续调查如需覆盖完整命中集，应明确分页并记录新的日期。

失败记录：Google 请求连接失败；e-periodica 的 Milnor 全文请求曾返回空响应，后续 HTTP 403；Cambridge/CMS 的 GMR11 全文入口遇到 `CRYPT_E_REVOCATION_OFFLINE`。未关闭 TLS 校验，失败内容未保留为有效论文。

PDF 辅助文本由 pypdf 6.10.0 提取，添加页码分隔并清理控制字符。原始 PDF 字节不变，SHA256 见上级 `manifest.json`。
