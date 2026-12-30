# Contributing to Awesome Multimodal RAG

Thank you for helping keep **Awesome Multimodal RAG** accurate, up to date, and useful for the community!

## What to Contribute

We welcome pull requests and issues for:

- **Surveys & Tutorials** on Multimodal RAG
- **Research Papers** covering multimodal retrieval/embeddings, general/graph/agentic Multimodal RAG, visual document RAG, video/audio RAG, and domain-specific Multimodal RAG
- **Benchmarks & Datasets** for evaluating multimodal retrieval, grounding, or generation
- **Open-Source Tools & Frameworks** (end-to-end frameworks, retrieval/vector engines, document parsers, evaluation toolkits)
- **Metadata Updates & Fixes** (adding newly accepted conference venues, official code/dataset links, or fixing broken URLs)

## Formatting Guidelines

To keep `README.md` clean and consistent, please follow these conventions:

### 1. Research Papers & Benchmarks

```markdown
- **[ShortName: Full Paper Title](https://arxiv.org/abs/XXXX.XXXXX)** *(Venue · YYYY-MM)* [[Code](https://github.com/...)] [[Dataset](https://huggingface.co/datasets/...)] — One concise sentence explaining the core contribution.
```

- **Canonical Paper URL:** Prefer `https://arxiv.org/abs/<id>` (always `https://`, never `/pdf/`). If a paper is published only in conference proceedings (e.g., ACL Anthology), link directly to the proceedings page and optionally include `[[arXiv](...)]`.
- **Venue & Date:** Format as `*(Venue · YYYY-MM)*`, e.g., `*(ICLR 2025 · 2024-10)*`, `*(EMNLP 2026 Findings · 2026-10)*`, or `*(arXiv · 2026-01)*`. Use zero-padded two-digit months (`YYYY-MM`).
- **Companion Links:** Place optional links immediately after the venue/date tag using `[[Code](...)]`, `[[Model](...)]`, `[[Dataset](...)]`, `[[Project](...)]`, or `[[Leaderboard](...)]`. Do not duplicate the primary link.
- **Ordering:** Insert new entries in **reverse-chronological order** (`YYYY-MM`, newest first) within the appropriate subsection.
- **No Duplicates:** Each paper should appear once in its most fitting section (update the existing entry rather than adding a duplicate if its venue or code link changed).

### 2. Tools and Frameworks

```markdown
- **[Project Name](https://github.com/org/repo)** — Concise description of how the tool supports Multimodal RAG pipelines.
```

Place tools under the most relevant role (`End-to-End Multimodal RAG Frameworks`, `Visual Retrieval and Vector Search Engines`, `Document Parsing and Layout Ingestion`, or `Evaluation Toolkits`).

### 3. Benchmark Overview Table

If you add a major benchmark under **Benchmarks and Datasets**, consider also adding a concise row in the **Benchmark Overview** table (ordered newest first).

## Pull Request Checklist

Before submitting your PR:

1. Check that the resource is not already listed.
2. Verify all URLs return HTTP 200 and use `https://`.
3. Follow the exact formatting and reverse-chronological sorting rules above.
4. Keep descriptions objective, technical, and concise (1–2 sentences).
5. Run the local validator if you have Python 3 installed:

```bash
python3 .github/scripts/validate_readme.py README.md
```

GitHub Actions will automatically run formatting checks and link validation on every pull request.
