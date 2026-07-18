Audit author: UNKNOWN - NOT EXPOSED
Reasoning level: UNKNOWN - NOT EXPOSED
Execution surface: Desktop LLM
Audit date: 2026-07-18 EDT

# Pre-Publication Validation

## Verdict

**PASS for local evidence integrity and reproducibility.** The corpus contains 16 unique official-source records: 12 byte-validated PDFs and 4 HTML files. All stored byte sizes and SHA-256 values recomputed successfully. The source-hash gate is complete. Applicant review, public-link verification, the two human-written portal fields, and final submission remain separate unresolved gates.

## Environment

- Python: 3.13.7
- pandas: 3.0.3
- matplotlib: 3.11.0
- requests: 2.34.2

## Evidence-package checks

| Check | Result |
|---|---|
| `source_manifest.csv` rows / unique IDs | PASS — 16 / 16 |
| `source_manifest_hashed.csv` rows / unique IDs | PASS — 16 / 16 |
| Local targets present | PASS — 16 / 16 |
| Retrieved types | PASS — 12 PDF, 4 HTML |
| PDF signature and minimum size | PASS — every alleged PDF begins `%PDF-` and exceeds 4,096 bytes |
| Stored byte sizes | PASS — 16 / 16 recomputed exactly |
| Stored document SHA-256 | PASS — 16 / 16 recomputed exactly |
| Verification statuses | PASS — all 16 are verified local PDF or HTML downloads |
| Mythos direct sources | PASS — system card and risk report present |
| Original manifest digest | PASS — `1eccc3997c97ae08c35b89297705cdd3f0bc6658cd1aa3871496bfd3b3b68dda` |
| Hash report gate | PASS — 16 verified, 0 failed, gate COMPLETE |

Representative commands:

```bash
shasum -a 256 source_manifest.csv pilot_summary.json
qpdf --check <retrieved-pdf>
pdfinfo <retrieved-pdf>
pdftotext <retrieved-pdf> /dev/null
python analysis.py
```

`qpdf --check` succeeded cleanly for eight PDFs and succeeded with duplicate-dictionary-key warnings for four official files: `MYTHOS_PREVIEW_RISK_REPORT.pdf`, `MYTHOS_PREVIEW_SYSTEM_CARD.pdf`, `RSP_3_0.pdf`, and `RSP_3_2.pdf`. All four warning files passed signature, byte-size, hash, `pdfinfo`, and text-extraction checks. These warnings are nonfatal structural caveats, not clean passes.

## Analysis reproduction

`python analysis.py` exited successfully. Both `pilot_summary.json` and `figure_cross_version_summary.png` were byte-identical before and after the run.

- `pilot_summary.json`: `713a5c26dd43aa096f653aa0fd1f2a106b6c2870ac0f040af8433e73789efc6d`
- Capability / applicability: 8 stable, 0 changed, 3 indeterminate, 1 incomparable
- Model-risk reporting trigger: 2 stable, 1 changed
- Procedural obligations: 12 stable, 6 changed
- Headline: **One reporting-trigger reclassification; no capability-threshold flip.**

The substantive pilot result is unchanged.

## Publication sanitization

The public release includes hashes, official URLs, final resolved URLs, timestamps, byte sizes, type/status metadata, short evidence excerpts, analysis inputs, and reproducibility code. It excludes retrieved third-party PDFs and HTML, private review packets, portal worksheets, human-field materials, credentials, screenshots, and internal audit files. The public manifest omits the local-path column.
