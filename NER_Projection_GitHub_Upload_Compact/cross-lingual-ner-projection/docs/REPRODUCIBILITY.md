# Reproduction guide

## Level 1 — archive inspection, available now

Run the two standard-library tools from repository root. Inspect the notebook, report, cell index and per-cell saved outputs. Outputs include failed attempts and retries, not just final summaries. JSON exports preserve MIME content such as tables/images; text exports contain only text representations. Recorded timestamps and execution counts describe the source session.

## Level 2 — numerical replay, requires additional artifacts

Recover the original per-language source predictions/gold, translations, GLiNER candidates, consistent Stage 17R2 alignments, downstream vote records, sentence-ID maps and stage configuration/hash manifests. These are not reconstructible from aggregate stdout. Use the private checkpoint identifiers and paths recorded by the notebook as owner-side recovery pointers. Download with your own account, without sharing credentials. Confirm licensing before making corpus-derived text public.

Verify the report's model `nametag3-multilingual-uner-250203`, pinned NLLB/GLiNER/BERT revisions and the alignment configuration against the recovered manifests. The candidate cache floor 0.05 and negative-vote decision threshold 0.50 differ. Use the later consistent alignment cache; do not silently mix pilot links.

Reproduce source TP/FP/FN first, then the saved single-pivot counts, voting and marker summaries. Preserve the aligned 500-ID development mapping across languages. Group resampling across related views. An old PUD test split is not fresh evaluation.

## Level 3 — fresh inference

Use an isolated Kaggle environment with GPU/Internet enabled as required by the selected stage. The uploaded metadata records Python 3.13.16 but historical cells create other environments: this is not one validated runtime. Read selected cells before execution, including backup/upload effects. Restore prerequisites, inspect paths and model versions, and run stages individually. No top-level run-all script is provided because that would be misleading.

`requirements-research.txt` lists observed external imports only. It is not a lockfile or a tested fresh environment. `requirements-audit.txt` is intentionally dependency-free.

Do not describe archive checks as a model rerun, fresh evaluation, independent reproduction or publication validation.
