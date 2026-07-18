# Can the Public Reconstruct Frontier AI Safety Decisions?

**A cross-version audit of Anthropic's Responsible Scaling Policy, versions 3.1–3.4**

> **Status:** Preliminary, primary-coded pilot. On 2026-07-18, the applicant elected to rely on a secondary GLM-5.2 audit rather than complete a separate personal row review. The audit supported the headline. This is not independent human validation; independent human coding remains funded work.

## Result card

- **One reporting-trigger reclassification**
- **No capability-threshold flip**
- **3 capability contrasts indeterminate**
- **1 capability contrast incomparable**

Across capability/applicability contrasts, eight were stable, zero changed, three were indeterminate from public evidence, and one became incomparable after the policy construct changed. The model-risk reporting trigger had two stable contrasts and one changed contrast. Procedural obligations had twelve stable and six changed contrasts.

## What this study does not claim

This is an external public-evidence reconstruction. It does not claim to reproduce Anthropic's private counterfactual decisions, infer motive, show that private evidence was absent, establish a capability-threshold weakening, generalize beyond Anthropic, or constitute a legal conclusion. The completed pilot used an internally frozen protocol; it was not externally timestamped as a preregistration.

## Reproduce

```bash
python -m pip install -r requirements.txt
python analysis.py
```

The analysis regenerates `pilot_summary.json` and `figure_cross_version_summary.png` from the published coding tables.

## Evidence and methods

- [Pilot result card](PILOT_RESULT_CARD.md)
- [Pilot decision](PILOT_DECISION.md)
- [Pilot protocol](pilot_protocol.md)
- [Codebook](codebook_v2.md)
- [Source manifest with hashes](source_manifest_hashed.csv)
- [Source hash report](HASH_REPORT.md)
- [Matched contrast matrix](matched_contrasts.csv)
- [Pre-publication validation](PRE_PUBLICATION_VALIDATION.md)
- [Limitations](limitations.md)
- [Summary figure](figure_cross_version_summary.png)

The 16-source manifest records 12 PDFs and 4 HTML sources from official Anthropic domains. Retrieved source files are intentionally excluded; the manifest supplies official and final URLs, retrieval metadata, byte sizes, types, and SHA-256 values. Short source-linked excerpts are included only where needed to support coding decisions.

## Proposed policy-design outputs

1. **Stable rule identifiers** across policy versions.
2. **Version-impact statements** explaining whether prior public classifications remain valid.
3. **Minimum public evidence fields** needed for an external reviewer to reproduce or bound a threshold determination.

## License and third-party material

Original code is licensed under Apache-2.0. Original tabular annotations and documentation may be reused with attribution. Anthropic policy text, system-card text, risk-report text, names, and source documents remain third-party material and are excluded from the license; see [NOTICE.md](NOTICE.md).
