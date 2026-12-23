# 更新日志

本文件记录《曲面网格生成技术报告》仓库的版本变更。格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/) 的文档化用法：

- **MAJOR**：报告主题、章节结构或核心结论发生重大变化；
- **MINOR**：新增章节、图表、附录或重要内容；
- **PATCH**：勘误、排版、链接与表述修正。

## [Unreleased]

### Changed

- 更新项目封面为发动机网格/结构线框视觉稿，并移除封面上的文档概要信息。
- 在项目主页联系区增加纯文本邮箱地址（不提供跳转），并从 Issue 联系链接中移除邮箱条目。
- 项目首页新增中文/英文切换按钮，联系区说明精简为“技术交流”。
- 项目首页移除所有页数描述；删除第 2 章闭环示意图和“四种读法”板块。
- 项目首页效果图改用发动机线框与 E1/E2 卡片构图，并移除发动机上的红色/蓝色圆圈标记。
- 项目封面保留原有标题文字，仅将发动机模型效果替换为最新无圆圈版本（不含 E1/E2 卡片与 E1 放大镜）。
- 项目主页封面右侧效果替换为最新模型效果图（E1/E2 卡片 + 发动机，含卡片标题），保留左侧标题文字；移除发动机上的红色圆形热点标识。
- 项目主页封面将 E1/E2 细节卡片移到发动机下方，并移除发动机模型上的全部文字标签。
- 项目主页封面两张细节卡片统一尺寸，结构卡片移至左侧，并隐藏卡片上的 E1/E2 标题。
- 项目主页封面改用提交 SHA 固定图片 URL，规避 GitHub/浏览器图片缓存。
- 项目主页封面将发动机与卡片组左移，缩小与左侧标题之间的空隙，保持右侧留白平衡。
- 移除项目首页“发布日期”中的报告封面日期备注。

### 计划中

- 持续收集并核实读者勘误（见 [docs/errata.md](docs/errata.md)）；
- 根据反馈补充阅读指南、术语表与常见问题；
- 评估是否增加图索引、术语索引与英文导读扩展。

## [1.0.1] - 2026-12-22

### Added

- 报告封面新增中英文 AI 参与声明：AI 参与了资料检索、问题讨论以及文字勘误工作。
- 新增 v1.0.1 发布说明与更新后的 Release 附件。

### Changed

- 更新报告 PDF 与 DOCX，并同步 `report/SHA256SUMS`、报告元数据与引用版本至 v1.0.1。
- 修正 Issue 模板配置中的 PDF 链接编码，确保联系链接可用。
- 明确 Release 附件的 ASCII 文件名与校验和适用范围。
- 将发布说明中的仓库链接改为绝对 URL，确保在 GitHub Releases 页面中可访问。
- 澄清许可范围：原创文档、封面与维护脚本适用 CC BY-NC-SA 4.0，第三方内容除外。

## [1.0.0] - 2026-12-22

### Added

- 首次公开发布《曲面网格生成技术报告》（106 页，5 章，13 张表）。
- 发布完整 PDF：`report/曲面网格生成技术报告.pdf`。
- 发布可编辑 DOCX 源文件：`report/source/曲面网格生成技术报告.docx`。
- 提供项目主页与英文概览：`README.md`、`README.en.md`。
- 提供阅读指南、详细目录、报告元数据、FAQ、勘误页与 v1.0.0 发布说明。
- 添加 `LICENSE`（CC BY-NC-SA 4.0，原创内容）与 `NOTICE.md`（第三方内容、商标与免责声明）。
- 添加 `CITATION.cff`、`CHANGELOG.md`、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`。
- 添加 GitHub Issue 模板（报告勘误、内容建议、问题）、PR 模板与 CI 校验工作流。
- 添加文件完整性、校验和、PDF 页数与 Markdown 相对链接检查脚本。
- 添加原创项目封面 `docs/assets/cover.png`。

### Known limitations

- 报告是技术调研工作记录，不是同行评审论文，也不附带可执行的网格生成实现。
- 报告中包含第三方文献、图表与项目资料；这些内容不在本仓库许可范围内，详见 `NOTICE.md`。
- 暂未申请 DOI；引用时请使用 GitHub 仓库 URL 与版本号。
- AI 范式章节时效性较强，后续将根据领域进展与读者反馈持续补充。

[Unreleased]: https://github.com/phan2012/surface-mesh-generation-report/compare/v1.0.1...HEAD
[1.0.1]: https://github.com/phan2012/surface-mesh-generation-report/releases/tag/v1.0.1
[1.0.0]: https://github.com/phan2012/surface-mesh-generation-report/releases/tag/v1.0.0
