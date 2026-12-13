# Cross-lingual NER projection and error diagnostics

**Soumyadeep Roy — archival research release, packaged 14 December 2026.**

Research question: can translation and projected NER evidence safely identify errors in a frozen multilingual source tagger? This repository records a ten-language UNER-PUD development study. It is an unpublished research report, not a claim of peer-reviewed publication or demonstrated improvement.

## Start here

- [November development report](paper/development_report_2026-11-23.pdf)
- [Research notebook with saved outputs](notebooks/research_log_with_outputs.ipynb)
- [Code-only notebook](notebooks/research_log_code_only.ipynb)
- [Cell inventory](docs/cell_inventory.csv)
- [Parsed development summary](results/tables/stage17ai_saved_summary.csv)
- [Marked-translation summary](results/tables/stage17ak_saved_summary.csv)
- [Reproduction and missing artifacts](docs/REPRODUCIBILITY.md)
- [What was and was not completed](docs/EXPERIMENT_STATUS.md)

## Study

Ten languages: Czech, German, English, Indonesian, Japanese, Korean, Portuguese, Russian, Swedish and Chinese. Each has 500 aligned development sentence IDs. The 90 directed comparisons yield 45,000 translation records, **not 45,000 independent sentences**. The core pipeline uses NameTag3, NLLB-200-distilled-600M, GLiNER multi-v2.1 and awesome-align.

## Findings

Single-pivot deletion removed 5,694 predictions across directed comparisons: 4,276 correct predictions, 821 clean false positives and 597 overlapping false positives (report §7.1). A five-of-nine vote raised mean precision by 0.0092 but reduced mean F1 by 0.0045. Selected correlation-discounted voting changed mean F1 by approximately -0.0001. These are exploratory development findings, not a successful general NER correction method.

Plain marked NLLB retained valid markers in 13,183 of 26,595 relevant cases. It outperformed one alignment-based condition but remained worse than unchanged NameTag3. Plain marked NLLB is **not** official EasyProject; vanilla LaBSE is **not** official AccAlign.

## Artifact coverage

All 158 original notebook cells are included in order, including setup, recoveries, failures and unexecuted code. All original cell sources and saved MIME outputs are retained inside the full notebook; text outputs are also consolidated in one log. Separate per-cell exports are omitted from this compact browser-upload edition. Two result tables are parsed from saved stdout. The original source dataset files, full translation/alignment caches, checkpoint binaries, per-example result CSVs and private remote archives were not in the supplied upload and are **not bundled**. Private Kaggle dataset identifiers in logs do not imply public access.

The notebook is historical and stateful. **Do not Run All.** Some cells install packages, write files, upload backups or contact external services. The code-only notebook preserves the same cells, including IPython syntax and state dependencies.

## Local archive verification (standard library only)

```bash
python tools/verify_archive.py
python tools/show_recorded_results.py
```

These commands verify packaged bytes and display archived results. They do not execute models, prove scientific correctness, or reproduce experiments. See [reproduction guide](docs/REPRODUCIBILITY.md) before running research cells.

## Citation and reuse

Please cite the accompanying unpublished report when discussing these findings. Model and corpus licenses apply separately. No blanket license is granted to third-party data or models; see [rights notice](docs/RIGHTS.md). This release does not claim affiliation with, endorsement by, or confirmed supervision from Charles University.
