# Hardened Pilot Decision

## Current status

**CONDITIONAL GO**

The project now has a source-linked result beyond a redline summary: a determinate change in the mandatory off-cycle public model-risk analysis trigger when the same Opus 4.7 public evidence is applied across RSP versions.

## What the pilot found

### Capability / applicability module

- Stable: 8
- Changed: 0
- Indeterminate: 3
- Incomparable: 1

No determinate capability-threshold flip was found.

### Model-risk reporting-trigger module

- Stable: 2
- Changed: 1

The v3.2→v3.3 change broadened the comparison set from models in the most recent Risk Report to all models with prior public risk analysis. Under the public record, Opus 4.7 triggered the earlier formulation but not the broadened formulation.

### Procedural module

- Stable: 12
- Changed: 6

These changes are secondary and are not counted as model-capability reclassifications.

## Remaining submission gates

1. Applicant reviews all 15 evidence-linked contrasts against the exact excerpts.
2. The review leaves at least 12 of 15 core classifications intact and does not reverse the 8/0/3/1 capability result or the 2/1 reporting-trigger result.
3. Confirm the recorded 16-source hash validation remains reproducible from `source_manifest_hashed.csv` and `HASH_REPORT.md`.
4. Write the two required human-only application fields.
5. Confirm every public repository link works while signed out.

## Automatic no-go

Do not submit if source review removes the reporting-trigger reclassification, leaves fewer than eight defensible evidence-linked contrasts, or reduces the contribution to a reformatted policy diff.

## Recommended request

- Minimum viable request: **$13,500**
- Ideal scope: **$19,500**
- One amount only: **$15,000**
