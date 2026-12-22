# 常见问题（FAQ）

## 关于报告

### 这是论文吗？可以引用吗？

这是**技术报告 / 技术调研工作记录**，不是经过同行评审的期刊或会议论文。可以引用，但建议按 [CITATION.cff](../CITATION.cff) 或 [报告元数据](report-metadata.md) 中的格式，注明版本号与访问日期。若引用具体观点，请尽量同时核对报告末尾的原始文献。

### 报告的主题是什么？

围绕曲面网格生成，主要覆盖四条线：

1. 度量驱动的各向异性自适应网格生成框架；
2. Delaunay / 约束 Delaunay 剖分与边界恢复；
3. 网格数据结构、几何谓词、空间索引等工程基础构件；
4. AI 范式下的网格生成（生成式、判别式、编排式）与开放问题。

### 报告是否使用了 AI？

使用了 AI 辅助。报告封面明确披露：AI 参与了资料检索、问题讨论以及文字勘误工作（英文：AI was involved in data retrieval, issues discussion, and text proofreading and correction.）。分析、结论与文责由作者承担；引用时仍应核对原始文献与最新资料。

### 为什么叫“曲面网格生成”，但里面也讲四面体和体网格？

报告以曲面网格生成为主线，但 Delaunay 剖分、边界恢复、PLC、数据结构和空间索引等内容与体网格生成共享大量基础构件。第 3、4 章的部分内容以 3D 四面体剖分为例，是为了把算法与工程基础讲完整；度量驱动框架本身也适用于曲面/体网格的自适应。

### 有配套代码或可运行示例吗？

没有。这是一个**文档型项目**，不包含可执行的网格生成器或实验代码。报告中的公式、伪码与代码片段用于说明原理；实际实现建议参考 Gmsh、TetGen 等开源项目，并核对官方文档与许可证。

### 为什么没有 DOI？

当前版本暂未申请 DOI，引用时请使用稳定的 GitHub URL + 版本号。若未来获得 DOI，会在 [报告元数据](report-metadata.md) 与发布说明中更新。

### AI 章节是否容易过时？

是。第 5 章写于 2026 年 12 月，AI4Mesh 方向进展很快。报告中的分类框架、开放问题与阅读线索仍有参考价值，但具体模型、数据与结论请以原始论文为准。欢迎提交更新建议。

## 文件与版本

### 应该读 PDF 还是 DOCX？

- **阅读、引用、分发**：PDF（106 页，发布版）；
- **编辑、改写**：DOCX（可编辑源文件）。

DOCX 在不同 Word 版本、字体环境或公式渲染器下可能出现分页/公式差异，内容以 PDF 为准。详见 [report/README.md](../report/README.md)。

### 如何确认下载的文件没有被篡改？

核对 SHA-256：

```bash
sha256sum -c report/SHA256SUMS
```

文件大小、哈希与版本对应关系见 [报告元数据](report-metadata.md)。如果校验不通过，请不要使用该文件，并通过 Issue 联系维护者。

### 勘误会直接替换旧 PDF 吗？

不会原地替换已发布版本。勘误记录在 [docs/errata.md](errata.md)，修复进入新版本，并在 GitHub Releases 中保留历史版本与校验和。

### 为什么版本号是 v1.0.x？后面会更新吗？

v1.0.0 是首次公开版本；v1.0.1 在报告封面新增了中英文 AI 参与声明，并同步更新了文件校验与发布说明。后续会根据勘误与内容建议发布 v1.0.x（修正）或 v1.x.0（新增内容）。版本策略见 [报告元数据](report-metadata.md)。

## 许可与使用

### 可以商用吗？

**不可以**（在未经作者另行许可的情况下）。报告原创内容采用 CC BY-NC-SA 4.0，禁止商业性使用；第三方内容还有各自的权利限制。若你有商业使用需求，请先确认第三方授权，并通过 Issue 与作者联系。

### 可以转载、翻译或改编吗？

在遵守 CC BY-NC-SA 4.0 的前提下可以：署名、注明是否修改、非商业性使用、以相同许可分享改编作品；第三方内容仍需另行取得授权。完整说明见 [LICENSE](../LICENSE) 与 [NOTICE.md](../NOTICE.md)。翻译整份报告前建议先开 Issue 协调，避免重复劳动与版本分叉。

### 可以用于教学吗？

课堂教学、课程阅读、非商业性内部培训通常可以，但请：

- 署名并链接到本仓库与许可；
- 保留第三方内容的出处与权利声明；
- 不用于商业培训、付费课程或商业咨询；
- 如改编成讲义/幻灯片，按 CC BY-NC-SA 4.0 相同方式共享（第三方内容除外）。

具体以 [LICENSE](../LICENSE) 与 [NOTICE.md](../NOTICE.md) 为准；如不确定，请先开 Issue。

### 报告里的 Gmsh、TetGen 内容与官方有关吗？

没有。本项目和 Gmsh、TetGen 等项目没有隶属、合作或背书关系。相关名称、商标与源码版权归各自权利人所有。报告中的分析是作者的技术调研与理解，不代表官方立场。

### 为什么采用 CC BY-NC-SA 而不是 MIT/Apache？

本仓库是文档型项目，不是软件代码库；报告包含第三方文献图表与资料，无法把整份报告简单套用软件许可证。选择 CC BY-NC-SA 4.0 是为了：

1. 允许非商业的共享、翻译与教学使用；
2. 要求署名与相同方式共享；
3. 与报告“技术调研、学习交流”的定位一致；
4. 明确把第三方内容排除在许可之外。

如果你有特定的开放许可需求，欢迎开 Issue 讨论。

## 参与与联系

### 如何报告错误或建议？

- 报告勘误：[勘误 Issue](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=errata.yml)
- 内容建议：[内容建议 Issue](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=content-suggestion.yml)
- 阅读问题：[问题 Issue](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=question.yml)

提交前请阅读 [CONTRIBUTING.md](../CONTRIBUTING.md)。

### 可以提交 Pull Request 吗？

可以。文档类改动可以直接 PR；报告正文改动建议先开 Issue，因为需要同步 DOCX、PDF、校验和与勘误记录。详见 [CONTRIBUTING.md](../CONTRIBUTING.md)。

### 如何联系维护者？

通过 GitHub Issues 或 [@phan2012](https://github.com/phan2012)。涉及隐私、安全或权利问题的，请按 [SECURITY.md](../SECURITY.md) 或 [NOTICE.md](../NOTICE.md) 的说明联系，不要在公开 Issue 中披露敏感信息。

### 可以加入项目吗？

欢迎以贡献者的方式参与：提交勘误、补充文献、改进文档、参与讨论。项目目前没有正式的维护者任命流程；持续、高质量的贡献会被看到。
