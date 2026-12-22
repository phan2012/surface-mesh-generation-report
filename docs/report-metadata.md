# 报告元数据与文件清单

本页是《曲面网格生成技术报告》的**单一事实来源**，记录版本、文件、校验和、引用与版本策略。发布文件以 GitHub Release 与仓库 `main` 分支为准。

## 1. 基本元数据

| 字段 | 值 |
|---|---|
| 报告标题 | 曲面网格生成技术报告 |
| 英文标题 | Surface Mesh Generation — Technical Report |
| 作者 | Wenshan（GitHub: [@phan2012](https://github.com/phan2012)） |
| 文档类型 | 技术报告 / 技术调研工作记录（非同行评审论文） |
| 语言 | 中文（标题页含英文摘要） |
| 报告日期 | 2026-12-20（封面） |
| 首次发布 | 2026-12-22（v1.0.0） |
| 当前版本 | v1.0.1 |
| 最近更新 | 2026-12-22（v1.0.1） |
| 篇幅 | 106 页 |
| 章节 | 5 章（引言；度量驱动的曲面网格生成框架；网格剖分技术；基础构件；AI 范式下的网格生成）+ 参考文献 |
| 表格 | 13 张 |
| 图号 | 37 个图号（图 1.1、图 3.1–3.20、图 4.1–4.9、图 5.1–5.7） |
| 规范 URL | https://github.com/phan2012/surface-mesh-generation-report |
| 发布页 | https://github.com/phan2012/surface-mesh-generation-report/releases |
| AI 参与声明 | AI 参与了资料检索、问题讨论以及文字勘误工作（中英文见报告封面） |
| DOI | 暂未申请 |
| 许可 | 原创内容：CC BY-NC-SA 4.0；第三方内容除外（见 [NOTICE](../NOTICE.md)） |
| 引用文件 | [CITATION.cff](../CITATION.cff) |

> 图号统计按报告正文中出现的图号去重；表格数按 DOCX 中的表格对象统计。若后续版本调整图表，请同步更新本页与 `report/SHA256SUMS`。

## 2. 发布文件清单

| 文件 | 格式 | 大小（字节） | SHA-256 | 说明 |
|---|---|---:|---|---|
| [report/曲面网格生成技术报告.pdf](../report/曲面网格生成技术报告.pdf) | PDF 1.7 | 4,033,336 | `bb81d9109cb5481372fa800f83656a37c9153a68219090d3cf2843f69f784fbc` | 106 页发布版，权威阅读/引用版本 |
| [report/source/曲面网格生成技术报告.docx](../report/source/曲面网格生成技术报告.docx) | DOCX | 18,898,156 | `12879b976698f19bc6a85b4558affbdea559ac8163ffe6b9cb1479b749c04fa0` | 可编辑源文件；含公式、样式与图片 |
| [report/SHA256SUMS](../report/SHA256SUMS) | 文本 | — | — | 上述两个文件的校验和（路径相对仓库根目录） |

校验和以 2026-12-22 的 v1.0.1 发布文件为准。**不要只依赖文件大小**；下载后请核对 SHA-256。

### 快速校验

Linux / macOS / Git Bash：

```bash
sha256sum -c report/SHA256SUMS
```

Windows PowerShell：

```powershell
Get-FileHash -Algorithm SHA256 "report\曲面网格生成技术报告.pdf", "report\source\曲面网格生成技术报告.docx" |
  ForEach-Object { "{0}  {1}" -f $_.Hash.ToLower(), $_.Path }
```

将输出与上表或 `report/SHA256SUMS` 对照。

## 3. 版本策略

本仓库采用语义化版本的文档化用法：

| 版本位 | 触发条件 | 示例 |
|---|---|---|
| MAJOR | 报告主题、章节结构或核心结论发生重大变化 | 重构为“曲面 + 体网格”两卷 |
| MINOR | 新增章节、图表、附录或重要内容 | 增加“图索引”“术语表”或新 AI 进展 |
| PATCH | 勘误、排版、链接与表述修正 | 修正公式、图号、错别字、失效链接 |

- **v1.0.0**：首次公开发布（2026-12-22）。
- **v1.0.1**：报告封面新增中英文 AI 参与声明；更新 PDF、DOCX、校验和、版本引用与发布说明（2026-12-22）。
- 每次发布更新 [CHANGELOG.md](../CHANGELOG.md)，并在 GitHub Releases 创建对应 tag（`vX.Y.Z`）与发布说明。
- 报告正文改动时，PDF、DOCX、`report/SHA256SUMS`、`docs/errata.md` 与本页必须同步更新。
- 本页“当前版本”与发布文件哈希是版本一致性的最终依据。

## 4. 引用方式

### BibTeX

```bibtex
@misc{wenshan2026surfacemesh,
  author       = {Wenshan},
  title        = {曲面网格生成技术报告},
  year         = {2026},
  month        = {12},
  version      = {1.0.1},
  howpublished = {GitHub},
  url          = {https://github.com/phan2012/surface-mesh-generation-report},
  note         = {106 pages, in Chinese}
}
```

### 纯文本

> Wenshan. 曲面网格生成技术报告 (Surface Mesh Generation — Technical Report), version 1.0.1, 2026. 106 pages. GitHub: https://github.com/phan2012/surface-mesh-generation-report

### 机器可读

- [CITATION.cff](../CITATION.cff)（GitHub “Cite this repository” 读取）
- 引用时建议注明版本号与访问日期；如引用具体章节/图/表，请同时给出页码或图号/表号。
- 暂未申请 DOI；若未来获得 DOI，将优先使用 DOI 并保留仓库 URL。

## 5. 文件说明与使用建议

| 用途 | 建议文件 | 注意事项 |
|---|---|---|
| 阅读、引用 | PDF | 权威版；排版与公式稳定 |
| 编辑、改写 | DOCX | 打开前备份；保留标题样式、公式对象与图表编号 |
| 快速检索 | PDF 文本搜索或 DOCX 搜索 | 图表以 PDF 为准；DOCX 跨版本可能重排 |
| 程序化校验 | `report/SHA256SUMS` + `scripts/verify_repo.py` | 校验和路径相对仓库根目录 |
| 版本比对 | GitHub Releases / CHANGELOG | 每版附发布说明与校验和 |

> 报告封面含作者联系方式（微信 ID），仅用于技术交流。引用或转载时请尊重作者隐私，不要用于营销、骚扰或无关用途。

## 6. 报告文件来源与再导出

- PDF 由 [DOCX 源文件](../report/source/曲面网格生成技术报告.docx) 导出，报告封面日期为 2026-12-20。
- v1.0.1 在封面新增中英文 AI 参与声明；章节结构、页数（106）、图号与表格数量未变。
- 源文件包含标题样式、OMML 公式对象、图片与表格；不同 Word 版本、字体安装情况可能影响分页、公式与行距。
- 重新导出后请：
  1. 核对 PDF 总页数仍为 106 页（或按版本计划更新本页）；
  2. 核对目录、图号、表号与公式显示；
  3. 更新 `report/SHA256SUMS`、本页哈希、[CHANGELOG](../CHANGELOG.md) 与发布说明；
  4. 运行 `python scripts/verify_repo.py` 与 `python scripts/check_links.py`。
- 更详细的操作建议见 [report/README.md](../report/README.md)。

## 7. 许可与元数据边界

- 本页与仓库原创文档采用 CC BY-NC-SA 4.0；第三方内容不在许可范围内。
- 元数据中的作者署名、版本号与 URL 不应被用于暗示作者或项目对某商业产品、研究结论的背书。
- 完整权利说明见 [NOTICE.md](../NOTICE.md)。
