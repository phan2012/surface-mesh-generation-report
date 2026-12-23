# Surface Mesh Generation — Technical Report

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/中文-README-0f766e?style=for-the-badge" alt="中文 README"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/English-README-1f6feb?style=for-the-badge" alt="English README"></a>
</p>

![Surface Mesh Generation — Technical Report cover](https://raw.githubusercontent.com/phan2012/surface-mesh-generation-report/3ca10e4e9bcf7ff42b69bc7c91f121cd9ceab6b9/docs/assets/cover-home-v4.png?v=20261222-4)

<p align="center">
  <a href="https://github.com/phan2012/surface-mesh-generation-report/releases/latest"><img src="https://img.shields.io/github/v/release/phan2012/surface-mesh-generation-report?label=release" alt="Latest release"></a>
  <img src="https://img.shields.io/badge/language-Chinese-1f6feb" alt="Language: Chinese">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-f59e0b" alt="License: CC BY-NC-SA 4.0"></a>
</p>

> **Metric-driven · anisotropic · Delaunay · foundational components · AI-for-mesh**
>
> A Chinese technical report surveying the theory, algorithms, engineering foundations, and AI-era paradigms of surface mesh generation.

**中文版 / Chinese version:** [README.md](README.md)

## What is this?

This repository is the public home and collaboration space of the *Surface Mesh Generation — Technical Report* (《曲面网格生成技术报告》). It provides:

- **Full report PDF** (in Chinese): [download](report/曲面网格生成技术报告.pdf)
- **Editable DOCX source**: [download](report/source/曲面网格生成技术报告.docx)
- **Reading guide and detailed outline**: [reading guide](docs/reading-guide.md) · [outline](docs/outline.md)
- **Version metadata, checksums, and citation**: [report metadata](docs/report-metadata.md) · [CITATION.cff](CITATION.cff)
- **Errata and contribution process**: [errata](docs/errata.md) · [contributing](CONTRIBUTING.md) · [issue templates](.github/ISSUE_TEMPLATE/)
- **Automated checks**: CI verifies required files, checksums, PDF page count, and relative Markdown links

The report is a **technical survey and working record**, compiled from public literature, technical documentation, and project source code. It is not a peer-reviewed journal article, and this repository does not ship an executable mesh generator.

> **AI involvement disclosure**: The report's title page states that AI was involved in data retrieval, issues discussion, and text proofreading and correction. The analysis, conclusions, and responsibility for the report remain with the author.

**Current version:** v1.0.1 (2026-12-22).

## What's inside

| Chapter | Topic | Highlights |
|---|---|---|
| **1. Introduction** | From meshes to Riemannian metrics | Formal mesh definition and quality requirements; the scaling bottleneck of isotropic meshes; motivation for Riemannian metrics, the continuous mesh framework, and metric-driven adaptation |
| **2. Metric-driven surface mesh generation framework** | A five-step loop | Metric-field construction and fusion; control space; boundary discretization adapted to the metric; domain meshing; edge flips and vertex relocation; adaptive iteration; pseudocode |
| **3. Mesh generation techniques** | The Delaunay family | Piecewise linear complexes and Steiner points; brute-force, flip, incremental, divide-and-conquer, and sweep-hull algorithms; constrained Delaunay triangulation (CDT) and segment/facet recovery |
| **4. Foundational components** | Engineering foundations | Mesh data structures along four dimensions (representation, storage, conversion, maintainability); TetGen and Gmsh case studies; geometric predicates; spatial indices and space-filling curves |
| **5. AI-era mesh generation** | AI for mesh | Generative, discriminative, and orchestration paradigms; representative work; domain-knowledge injection and unified interfaces; 10 open problems and 6 future directions |

The report is written in Chinese, with an English abstract on the title page and this English overview.

## Quick links

| Item | Link |
|---|---|
| Full report (PDF, ~4 MB) | [report/曲面网格生成技术报告.pdf](report/曲面网格生成技术报告.pdf) |
| Editable source (DOCX, ~18 MB) | [report/source/曲面网格生成技术报告.docx](report/source/曲面网格生成技术报告.docx) |
| Release v1.0.1 | [GitHub Releases](https://github.com/phan2012/surface-mesh-generation-report/releases/tag/v1.0.1) |
| Reading guide | [docs/reading-guide.md](docs/reading-guide.md) |
| Detailed outline | [docs/outline.md](docs/outline.md) |
| Report metadata and checksums | [docs/report-metadata.md](docs/report-metadata.md) |
| FAQ | [docs/faq.md](docs/faq.md) |
| Citation | [CITATION.cff](CITATION.cff) |
| Contributing | [CONTRIBUTING.md](CONTRIBUTING.md) |

> The PDF is the authoritative version for citation and reading. The DOCX is the editable source; layout and equation rendering may vary across Word versions and font environments.

## Repository layout

```text
.
├── README.md / README.en.md       # Chinese and English home pages
├── LICENSE                        # CC BY-NC-SA 4.0 (original content)
├── NOTICE.md                      # Third-party material, trademarks, disclaimers
├── CITATION.cff                   # Machine-readable citation metadata
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── report/
│   ├── 曲面网格生成技术报告.pdf
│   ├── SHA256SUMS
│   ├── source/曲面网格生成技术报告.docx
│   └── README.md
├── docs/
│   ├── README.md
│   ├── reading-guide.md
│   ├── outline.md
│   ├── report-metadata.md
│   ├── errata.md
│   ├── faq.md
│   ├── releases/v1.0.0.md
│   ├── releases/v1.0.1.md
│   ├── assets/cover.png
│   └── assets/cover-home-v4.png
├── scripts/
│   ├── verify_repo.py
│   └── check_links.py
└── .github/
    ├── ISSUE_TEMPLATE/
    ├── PULL_REQUEST_TEMPLATE.md
    └── workflows/validate.yml
```

## Contributing

Contributions are welcome:

- **Errata**: typos, formulas, figure/table numbers, citations, or claims → open an [errata issue](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=errata.yml)
- **Content suggestions**: papers, case studies, comparisons, or new AI-for-mesh developments → open a [content suggestion](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=content-suggestion.yml)
- **Documentation improvements**: fix links, improve the reading guide, clarify wording → send a pull request
- **Questions**: use the [question template](https://github.com/phan2012/surface-mesh-generation-report/issues/new?template=question.yml)

Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) first. Do not post confidential material or unauthorized third-party content in public issues.

## Contact

Technical exchange: `120690289@qq.com`

## Citation

```bibtex
@misc{wenshan2026surfacemesh,
  author       = {Wenshan},
  title        = {曲面网格生成技术报告},
  year         = {2026},
  month        = {12},
  version      = {1.0.1},
  howpublished = {GitHub},
  url          = {https://github.com/phan2012/surface-mesh-generation-report},
  note         = {in Chinese}
}
```

Machine-readable metadata is in [CITATION.cff](CITATION.cff). GitHub's **Cite this repository** button reads this file.

## License and scope

- **Original content**: the report text, reading guide, outline, cover artwork, homepage visuals, and maintenance scripts are released under [CC BY-NC-SA 4.0](LICENSE) (Attribution–NonCommercial–ShareAlike 4.0 International).
- **Third-party content**: quoted text, figures, code snippets, trademarks, and documentation from other sources remain the property of their respective rights holders and are **not** covered by this repository's license. See [NOTICE.md](NOTICE.md).
- **No affiliation**: this project is not affiliated with, sponsored by, or endorsed by Gmsh, TetGen, Blender, OpenFOAM, ANSYS, or their respective owners.
- **Rights holders**: if you believe content should be corrected, attributed differently, or removed, please open an issue and the maintainer will respond after verification.

---

If you find this report useful, please **star**, **cite**, or **report an erratum**.
