# 报告文件说明

本目录存放《曲面网格生成技术报告》的发布文件与编辑源。

## 文件

| 文件 | 说明 |
|---|---|
| [曲面网格生成技术报告.pdf](曲面网格生成技术报告.pdf) | 106 页发布版；阅读、引用与分发的权威版本 |
| [source/曲面网格生成技术报告.docx](source/曲面网格生成技术报告.docx) | 可编辑源文件；含标题样式、公式对象、图片与表格 |
| [SHA256SUMS](SHA256SUMS) | 上述 PDF 与 DOCX 的 SHA-256 校验和（路径相对仓库根目录） |

当前版本 v1.0.1 在封面新增中英文 AI 参与声明；页数、章节、图号与表格结构未变。

元数据、文件大小、哈希与引用格式见 [docs/report-metadata.md](../docs/report-metadata.md)。

## 以哪一份为准

- **阅读、引用、存档**：使用 PDF。
- **编辑、改写、补充**：使用 DOCX；修改后重新导出 PDF，并同步更新哈希。
- DOCX 在不同 Word 版本、不同字体环境下可能出现分页、行距、公式或图表的细微差异；内容以 PDF 为准。

## 重新导出 PDF 的注意事项

1. 先备份 DOCX，保留原有标题样式、目录、公式对象、图片与表格结构。
2. 确认中文字体与公式字体可用；导出前检查公式、图表编号和交叉引用。
3. 导出后核对：
   - 总页数（当前版本为 106 页）；
   - 目录页码与章节标题；
   - 图 1.1、图 3.1–3.20、图 4.1–4.9、图 5.1–5.7 的编号与顺序；
   - 13 张表格的编号与内容；
   - 参考文献与正文引用是否对应。
4. 更新：
   - `report/SHA256SUMS`；
   - [docs/report-metadata.md](../docs/report-metadata.md) 中的文件大小、哈希、页数与图号统计；
   - [CHANGELOG.md](../CHANGELOG.md) 与对应发布说明；
   - 如为勘误，更新 [docs/errata.md](../docs/errata.md)。
5. 运行仓库校验：

```bash
python scripts/verify_repo.py
python scripts/check_links.py
```

## 校验下载文件

在仓库根目录运行：

```bash
sha256sum -c report/SHA256SUMS
```

Windows PowerShell：

```powershell
Get-FileHash -Algorithm SHA256 "report\曲面网格生成技术报告.pdf", "report\source\曲面网格生成技术报告.docx" |
  ForEach-Object { "{0}  {1}" -f $_.Hash.ToLower(), $_.Path }
```

将结果与 [report/SHA256SUMS](SHA256SUMS) 对照。

## 许可与第三方内容

报告包含第三方文献、图表与项目资料。原创内容的许可见 [LICENSE](../LICENSE)；第三方内容的权利说明与免责声明见 [NOTICE.md](../NOTICE.md)。重新分发报告时，请保留 `LICENSE`、`NOTICE.md` 与报告前言中的原始声明。
