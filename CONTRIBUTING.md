# 贡献指南

感谢你愿意改进《曲面网格生成技术报告》！这是一份以**文档与知识整理**为主的开放文档项目，贡献不限于修改报告正文：勘误、补充文献、改进导读、修正链接、翻译和讨论都非常有价值。

## 1. 我可以贡献什么

| 类型 | 方式 | 入口 |
|---|---|---|
| 报告勘误 | 错别字、公式、图号、表号、引用或表述错误 | [报告勘误 Issue](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=errata.yml) |
| 内容建议 | 补充论文、案例、算法对比、AI4Mesh 新进展 | [内容建议 Issue](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=content-suggestion.yml) |
| 阅读问题 | 对某节内容不理解，希望补充解释 | [问题 Issue](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=question.yml) |
| 文档维护 | 修正链接、改进导读/FAQ、统一术语 | 直接提交 Pull Request |
| 翻译/改编 | 英文导读、教学材料、其他语言版本 | 先开 Issue 说明计划，遵守 [LICENSE](LICENSE) 与 [NOTICE](NOTICE.md) |
| 权利问题 | 第三方素材的署名、引用或移除请求 | 按 [NOTICE.md](NOTICE.md) 第 5 节联系维护者 |

**在开始之前**

1. 搜索现有 [Issues](https://github.com/phan2012/surface-mesh-generation-report/issues) 与 [Pull Requests](https://github.com/phan2012/surface-mesh-generation-report/pulls)，避免重复。
2. 较大的改动（新增章节、调整结构、翻译整份报告、引入新图表）请先开 Issue 讨论范围与许可问题。
3. 不要在公开 Issue 或 PR 中粘贴未公开材料、个人隐私信息或未经授权的第三方内容。

## 2. 报告勘误的提交方式

请使用 [报告勘误模板](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=errata.yml)，尽量提供：

- **版本**：v1.0.0（或当前最新版本）；
- **位置**：页码、章节号、图号或表号；
- **原文**：可复制的一段原文或公式；
- **建议修正**：你认为正确的写法；
- **依据**：论文、教材、标准、官方文档或可核验的链接；
- **影响范围**：是否影响其他章节、图表或引用。

维护者确认后会：

1. 在 [docs/errata.md](docs/errata.md) 登记编号、位置、问题、状态与计划版本；
2. 在下一版本更新报告正文、DOCX 与 PDF；
3. 更新 `report/SHA256SUMS` 与 [CHANGELOG.md](CHANGELOG.md)；
4. 在发布说明中注明。

对于不影响理解的排版/笔误，会合并到下一次文档维护版本，不单独发版。

## 3. Pull Request 流程

### 3.1 分支与提交

1. Fork 本仓库，从 `main` 创建分支，例如：
   - `docs/fix-typo-ch2`
   - `docs/add-reading-guide-link`
   - `fix/errata-2026-12-001`
2. 一个 PR 聚焦一件事，避免把多个无关修改混在一起。
3. 提交信息建议使用清晰的动词与范围，例如：
   - `docs: clarify metric field fusion in reading guide`
   - `fix: correct broken link in README`
   - `docs: add errata entry for page 12`
   - 首次发布：`docs: initial open-source release`
4. 如果修改用户可见内容，请在 PR 描述中说明“改了什么、为什么、如何验证”。

### 3.2 只修改文档时

- 保持 Markdown 风格一致：标题层级清晰、链接使用相对路径、避免裸 URL。
- 中英文混排时，在中文与英文/数字之间保留空格（代码、公式、专名除外）。
- 不新增无必要的 HTML；表格保持可读。
- 运行本地校验：

```bash
python scripts/verify_repo.py
python scripts/check_links.py
```

### 3.3 修改报告正文时

报告正文以 [report/source/曲面网格生成技术报告.docx](report/source/曲面网格生成技术报告.docx) 为编辑源，以 [report/曲面网格生成技术报告.pdf](report/曲面网格生成技术报告.pdf) 为发布版。

**建议先通过 Issue 讨论，由维护者统一导出 PDF**，以避免 Word 版本差异导致的分页、公式与字体变化。若你提交报告正文改动，请同时完成：

- [ ] 修改 DOCX 源文件，保留标题样式、公式对象、图表编号与引用；
- [ ] 从 DOCX 重新导出 PDF，确认总页数、目录、图表编号与公式显示；
- [ ] 更新 `report/SHA256SUMS`；
- [ ] 在 [docs/errata.md](docs/errata.md) 或 [CHANGELOG.md](CHANGELOG.md) 中记录变更；
- [ ] 如涉及第三方内容，提供来源与授权说明，或在 [NOTICE.md](NOTICE.md) 中补充。

> PDF 与 DOCX 必须同步。只改 PDF 或只改 DOCX 的 PR 不会被合并。

### 3.4 许可与内容要求

- 你原创的贡献按 [CC BY-NC-SA 4.0](LICENSE) 许可；请在 PR 中确认你同意该许可。
- 不要提交未经授权的第三方图片、代码、文字或数据。引用第三方内容时，保持合理引用、标注出处，并遵守原许可。
- 不得删除或弱化 `LICENSE`、`NOTICE.md` 中的版权、第三方权利与免责声明。
- 不得将报告内容用于商业推广或暗示被引用项目/公司背书。

### 3.5 AI 辅助贡献

使用 AI 工具辅助写作、翻译、公式推导或代码生成是可以的，但请：

- 人工核查事实、公式、引用、链接与许可合规性；
- 不把 AI 生成的虚构文献、错误归属或未经核验的“结论”直接提交；
- 在 PR 描述中说明使用了 AI 辅助（可选但推荐），并对内容负责。

## 4. 评审与合并

- 维护者会检查：内容准确性、引用完整性、链接、格式、许可合规与 CI 结果。
- 对于涉及报告正文的改动，可能需要多轮讨论与交叉核验。
- 合并方式以 squash merge 为主，保持 `main` 历史清晰。
- 文档类小改动通常会在数天内处理；报告正文改动取决于核验与重新导出的时间。

## 5. 本地开发与校验

仓库没有运行时依赖；校验脚本仅使用 Python 标准库（Python 3.10+，推荐 3.11/3.12）。

```bash
# 1. 检查报告文件、PDF 页数、校验和、必需文件
python scripts/verify_repo.py

# 2. 检查所有 Markdown 中的相对链接与图片引用
python scripts/check_links.py
```

修改报告后，请更新校验和：

```bash
# Linux / macOS / Git Bash
sha256sum "report/曲面网格生成技术报告.pdf" "report/source/曲面网格生成技术报告.docx" > report/SHA256SUMS
```

```powershell
# Windows PowerShell（按 SHA256SUMS 的格式写入）
Get-FileHash -Algorithm SHA256 "report\曲面网格生成技术报告.pdf", "report\source\曲面网格生成技术报告.docx" |
  ForEach-Object { "{0}  {1}" -f $_.Hash.ToLower(), ($_.Path -replace [regex]::Escape((Get-Location).Path + '\'), '' -replace '\\','/') }
```

> `report/SHA256SUMS` 中的路径相对于仓库根目录。

## 6. 行为准则与安全

- 参与本项目即表示你同意遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
- 如发现仓库脚本或链接存在安全问题，请按 [SECURITY.md](SECURITY.md) 处理；涉及第三方软件（Gmsh、TetGen 等）的漏洞，请报告给对应上游项目。

## 7. 许可摘要

- 原创文档与脚本：CC BY-NC-SA 4.0；
- 第三方内容：归原权利人，不在本仓库许可范围内；
- 完整说明：[LICENSE](LICENSE) · [NOTICE.md](NOTICE.md)。

感谢你的贡献！
