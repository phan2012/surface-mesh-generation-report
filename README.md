# 曲面网格生成技术报告

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/中文-README-0f766e?style=for-the-badge" alt="中文 README"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/English-README-1f6feb?style=for-the-badge" alt="English README"></a>
</p>

![《曲面网格生成技术报告》项目封面](docs/assets/cover.png)

<p align="center">
  <a href="https://github.com/phan2012/surface-mesh-generation-report/releases/latest"><img src="https://img.shields.io/github/v/release/phan2012/surface-mesh-generation-report?label=release" alt="最新版本"></a>
  <img src="https://img.shields.io/badge/PDF-106%20pages-0f766e" alt="PDF 共 106 页">
  <img src="https://img.shields.io/badge/language-Chinese-1f6feb" alt="语言：中文">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-f59e0b" alt="许可：CC BY-NC-SA 4.0"></a>
</p>

> **度量驱动 · 各向异性 · Delaunay 剖分 · 基础构件 · AI 范式**
>
> 一份 106 页的中文技术报告，系统梳理曲面网格生成的理论框架、经典算法、工程基础构件与 AI 时代的网格生成新范式。

## 这是什么

本仓库是《曲面网格生成技术报告》的**公开主页与协作仓库**，提供：

- **完整报告 PDF**（106 页）：[下载阅读](report/曲面网格生成技术报告.pdf)
- **可编辑 DOCX 源文件**：[下载源文件](report/source/曲面网格生成技术报告.docx)
- **章节导读与详细目录**：[阅读指南](docs/reading-guide.md) · [详细目录](docs/outline.md)
- **版本元数据、文件校验与引用信息**：[报告元数据](docs/report-metadata.md) · [CITATION.cff](CITATION.cff)
- **勘误与协作机制**：[勘误记录](docs/errata.md) · [贡献指南](CONTRIBUTING.md) · [Issue 模板](.github/ISSUE_TEMPLATE/)
- **自动化校验**：CI 检查文件完整性、校验和、PDF 页数与 Markdown 相对链接

报告基于公开文献、技术资料与项目源码整理，属于**技术调研工作记录**，不是经过同行评审的期刊论文，也不附带可执行的网格生成器实现。

> **AI 参与声明**：报告封面注明，AI 参与了资料检索、问题讨论以及文字勘误工作；报告的分析、结论与文责由作者承担。

## 报告速览

| 项目 | 内容 |
|---|---|
| 标题 | 曲面网格生成技术报告 |
| 英文标题 | Surface Mesh Generation — Technical Report |
| 作者 | Wenshan（GitHub: [@phan2012](https://github.com/phan2012)） |
| 版本 | v1.0.1 |
| 发布日期 | 2026-12-22（报告封面日期 2026-12-20） |
| 语言 | 中文（含英文摘要） |
| AI 参与 | 资料检索、问题讨论、文字勘误（见报告封面声明） |
| 篇幅 | 106 页 · 5 章 · 13 张表 |
| 主文件 | [PDF](report/曲面网格生成技术报告.pdf) · [DOCX](report/source/曲面网格生成技术报告.docx) |
| 许可 | [CC BY-NC-SA 4.0](LICENSE)（仅限原创内容；第三方素材除外，见 [NOTICE](NOTICE.md)） |
| 正式发布 | [GitHub Releases](https://github.com/phan2012/surface-mesh-generation-report/releases) |

## 内容地图

| 章节 | 主题 | 你会读到什么 |
|---|---|---|
| **第 1 章 引言** | 从网格到黎曼度量 | 网格的形式化定义与质量要求；各向同性网格的规模瓶颈；黎曼度量、连续网格框架与度量驱动方法的动机 |
| **第 2 章 度量驱动的曲面网格生成框架** | 五步闭环 | 度量场构建与融合、控制空间、边界度量适配离散、域内网格生成、边交换与节点重定位、自适应迭代与算法伪码 |
| **第 3 章 网格剖分技术** | Delaunay 算法谱系 | 分段线性复形与 Steiner 点；暴力法、翻转法、增量法、分治法、扫掠包络法；约束 Delaunay（CDT）与线段/面元恢复 |
| **第 4 章 基础构件** | 工程实现基础 | 网格数据结构的四维分析（表征、存储、转换、可维护性）；TetGen 与 Gmsh 实例；几何谓词；空间索引与空间填充曲线 |
| **第 5 章 AI 范式下的网格生成** | AI for Mesh | 生成式、判别式、编排式三类范式及代表工作；领域知识注入、统一接口；10 个开放问题与 6 个发展方向 |
| **参考文献** | 延伸阅读 | 报告引用的 70 余项文献与技术资料 |

报告第 2 章提出的度量驱动闭环可以概括为：

```mermaid
flowchart LR
    A["物理场求解<br/>后验误差估计"] --> B["度量场构建与融合<br/>控制空间"]
    B --> C["几何边界<br/>度量适配离散"]
    C --> D["域内网格生成<br/>Delaunay / AFT / 八叉树"]
    D --> E["质量优化<br/>边交换 · 节点重定位"]
    E --> F{"收敛？"}
    F -- "否：进入下一轮自适应" --> A
    F -- "是" --> G["输出度量适配网格"]
```

## 四种读法

| 目标 | 推荐路径 | 大致用时 |
|---|---|---|
| **先看全貌** | 第 1 章 → 第 2 章 → 第 5.2 节“开放问题与未来发展方向” | 1–2 小时 |
| **理解算法与实现** | 第 2 章 → 第 3 章 → 第 4.2 节“几何谓词” | 4–6 小时 |
| **做数据结构与工程** | 第 4 章 → 第 2 章（优化部分）→ 第 3.2 节“约束 Delaunay” | 3–5 小时 |
| **AI4Mesh 研究** | 第 1 章 → 第 5 章 → 第 3.2 节“约束 Delaunay 剖分” | 2–3 小时 |

更细的章节导读、前置知识与每章要点见 [阅读指南](docs/reading-guide.md)。

## 下载与阅读

- **正式阅读版**：[曲面网格生成技术报告.pdf](report/曲面网格生成技术报告.pdf)（106 页，约 4 MB）
- **编辑源文件**：[曲面网格生成技术报告.docx](report/source/曲面网格生成技术报告.docx)（约 18 MB）
- **推荐引用版本**：[GitHub Releases v1.0.1](https://github.com/phan2012/surface-mesh-generation-report/releases/tag/v1.0.1)
- **报告目录与章节导读**：[详细目录](docs/outline.md) · [阅读指南](docs/reading-guide.md)
- **文件校验与版本策略**：[报告元数据](docs/report-metadata.md)
- **常见问题**：[FAQ](docs/faq.md)

> PDF 是发布与引用时的权威版本；DOCX 是编辑源文件。不同 Word 版本、字体环境或公式渲染器可能导致 DOCX 分页与公式显示差异，内容以 PDF 为准。

## 仓库结构

```text
.
├── README.md                     # 中文主页（本文件）
├── README.en.md                  # English overview
├── LICENSE                       # CC BY-NC-SA 4.0（原创内容）
├── NOTICE.md                     # 第三方内容、商标与免责声明
├── CITATION.cff                  # 机器可读引用信息
├── CHANGELOG.md                  # 版本变更记录
├── CONTRIBUTING.md               # 贡献指南
├── CODE_OF_CONDUCT.md            # 行为准则
├── SECURITY.md                   # 安全问题报告
├── report/
│   ├── 曲面网格生成技术报告.pdf      # 106 页发布版
│   ├── source/
│   │   └── 曲面网格生成技术报告.docx  # 可编辑源文件
│   ├── SHA256SUMS                # 发布文件校验和
│   └── README.md                 # 报告文件说明与重新导出说明
├── docs/
│   ├── README.md                 # 文档索引
│   ├── reading-guide.md          # 阅读路径与章节导读
│   ├── outline.md                # 详细目录
│   ├── report-metadata.md        # 版本、文件清单、校验与引用
│   ├── errata.md                 # 已确认勘误
│   ├── faq.md                    # 常见问题
│   ├── releases/v1.0.0.md        # v1.0.0 发布说明
│   ├── releases/v1.0.1.md        # v1.0.1 发布说明（AI 参与声明）
│   └── assets/cover.png          # 项目封面（原创）
├── scripts/
│   ├── verify_repo.py            # 文件完整性、校验和、页数检查
│   └── check_links.py            # Markdown 相对链接检查
└── .github/
    ├── ISSUE_TEMPLATE/           # 勘误、内容建议、问题模板
    ├── PULL_REQUEST_TEMPLATE.md  # PR 检查清单
    └── workflows/validate.yml    # GitHub Actions 校验工作流
```

## 参与贡献

欢迎通过以下方式参与：

- **报告勘误**：错别字、公式、图号、引用或表述问题 → 使用 [报告勘误 Issue 模板](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=errata.yml)
- **内容建议**：补充文献、案例、对比或新的 AI4Mesh 进展 → 使用 [内容建议 Issue 模板](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=content-suggestion.yml)
- **文档改进**：修正链接、补充导读、改进表述 → 直接提交 Pull Request
- **阅读问题**：对某节内容不理解或希望补充解释 → 使用 [问题模板](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=question.yml)

提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。请勿在公开 Issue 中粘贴未公开材料或未经授权的第三方素材。

## 联系

技术交流：`120690289@qq.com`

## 引用

如果这份报告对你的研究、教学或工程工作有帮助，请引用：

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

机器可读元数据见 [CITATION.cff](CITATION.cff)；GitHub 仓库页面的 **Cite this repository** 会读取该文件。正式发布后如有 DOI 或版本更新，将同步更新到 [报告元数据](docs/report-metadata.md)。

## 许可与使用边界

- **原创内容**：报告正文、导读、目录、项目封面及维护脚本，采用 [CC BY-NC-SA 4.0](LICENSE)（署名—非商业性使用—相同方式共享 4.0 国际）许可。
- **第三方内容**：报告中引用的第三方文字、图片、代码片段、商标、软件文档等，版权归原权利人所有，**不在本仓库许可范围内**。详见 [NOTICE.md](NOTICE.md)。
- **免责声明**：报告按“现状”提供，不构成对任何技术方案、软件工具、产品性能或商业决策的承诺、保证或专业建议。完整声明见 [NOTICE.md](NOTICE.md) 与报告前言。
- **无隶属关系**：本项目与 Gmsh、TetGen、Blender、OpenFOAM、ANSYS 等项目或公司无隶属、合作或背书关系；相关名称与商标归各自权利人所有。
- **权利人行权**：如你是权利人，认为本仓库中的某些内容不宜公开或需要更正署名，请通过 GitHub Issue 联系维护者，我们会在核实后尽快处理。

---

一份开放的技术报告，欢迎 **Star · 引用 · 勘误 · 讨论**。

English overview: [README.en.md](README.en.md)
