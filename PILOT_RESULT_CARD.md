# Hardened Preliminary Pilot Result Card

## Question

Can an external reviewer reconstruct the same safety classification and required response from the same public model evidence under successive Anthropic RSP versions?

## Scope

- Fixed public evidence case: Claude Opus 4.7
- Policy versions: RSP 3.1–3.4
- Eleven rule families
- Forty-four version cells
- Thirty-three adjacent-version contrasts
- Three separately reported modules

## Primary-coded findings

| Module | Stable | Changed | Indeterminate | Incomparable |
|---|---:|---:|---:|---:|
| Capability / applicability | **8** | **0** | **3** | **1** |
| Model-risk reporting trigger | **2** | **1** | **0** | **0** |
| Procedural obligations | **12** | **6** | **0** | **0** |

## Headline

> **One reporting-trigger reclassification; no capability-threshold flip.**

Across 12 capability/applicability contrasts, eight were stable, three could not be determined from the public record, and one became incomparable after the novel-CB construct changed. The single determinate evidence-linked change occurred in the off-cycle public model-risk analysis trigger: the comparator expanded from the most recent Risk Report to all models with prior public risk analysis.

## Why the changed trigger is reconstructable

- Under RSP 3.1–3.2, Anthropic states that Opus 4.7 was significantly more capable than Opus 4.6, the most capable model in the most recent Risk Report.
- Under RSP 3.3–3.4, the comparator expanded to all models with prior public risk analysis. Mythos Preview had already been publicly analyzed, and Anthropic states Opus 4.7 was less capable than Mythos Preview.

## Calibration

The coding reproduces Anthropic's published current determinations for Opus 4.7:

- CB-1 crossed;
- CB-2 not crossed; and
- autonomy threat model 1 applicable.

## Status

**GO FOR RELEASE WITH DISCLOSED REVIEW LIMITATION.**

The 16-source local hash gate is complete. The applicant explicitly elected to rely on a secondary GLM-5.2 audit, which supported the headline, rather than complete a separate personal row review. The pilot remains primary-coded; no independent human coding has been completed, and independent human coding remains a funded deliverable.
