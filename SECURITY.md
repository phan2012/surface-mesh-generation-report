# 安全政策

## 适用范围

本仓库是一个**文档型项目**：主要内容是技术报告 PDF、DOCX、Markdown 文档与 GitHub 配置。仓库中可执行的代码仅有：

- `scripts/verify_repo.py`：检查文件完整性、校验和与 PDF 页数；
- `scripts/check_links.py`：检查 Markdown 相对链接；
- `.github/workflows/validate.yml`：在 GitHub Actions 中运行上述检查。

因此，本项目的安全风险主要来自：

- 维护脚本或 CI 配置中的命令注入、路径处理或供应链问题；
- 文档中的恶意链接、钓鱼链接或被篡改的发布文件；
- 第三方依赖（如 GitHub Actions）的安全问题；
- 报告中提及的第三方软件（Gmsh、TetGen 等）的漏洞——这些不属于本仓库，应报告给对应上游项目。

## 支持的版本

| 版本 | 是否支持安全更新 |
|---|---|
| `main` 分支（最新提交） | 是 |
| 最新 v1.0.x 发布 | 是 |
| 更早版本 | 不保证；请升级到最新版本 |

## 如何报告

**如果你发现的问题可能导致敏感信息泄露、供应链风险或恶意代码，请不要直接开公开 Issue。** 请通过 GitHub 账号 [@phan2012](https://github.com/phan2012) 联系维护者，说明需要私密渠道，并尽量提供：

1. 问题描述与影响；
2. 受影响的文件、提交或发布版本；
3. 复现步骤或 PoC（如有）；
4. 你希望的处理方式与可公开的时间。

对于**非敏感问题**（例如某个链接失效、某个校验脚本的普通 bug），可以直接使用 [问题 Issue 模板](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=question.yml) 或提交 Pull Request。

## 处理流程

- 维护者会尽快确认收到报告，并在核实后评估严重程度与影响范围。
- 修复后会在 [CHANGELOG.md](CHANGELOG.md) 中记录；如涉及发布版本，会在 GitHub Releases 中说明。
- 在修复发布前，请对报告内容保密。
- 本项目不提供漏洞赏金或服务等级保证。

## 发布文件完整性

发布文件（PDF、DOCX）的 SHA-256 校验和见 [report/SHA256SUMS](report/SHA256SUMS)。下载后建议核对；如发现哈希不一致，请不要使用，并通过安全渠道联系维护者。

```bash
sha256sum -c report/SHA256SUMS
```

## 第三方软件

报告讨论了 Gmsh、TetGen、Blender、OpenFOAM、ANSYS 等第三方软件。这些软件的漏洞、许可与支持问题应由其各自项目或厂商处理；本项目不维护它们，也不对其安全性作出保证。

感谢你帮助维护本项目及使用者的安全。
