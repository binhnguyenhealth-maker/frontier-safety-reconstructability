# Codebook v2 — Hardened Pilot

## Study object

This pilot measures whether an external reviewer can reconstruct the same threshold, applicability, reporting-trigger, or required-response result from one fixed official public evidence record under adjacent versions of Anthropic's RSP.

## Scope

- Organization: Anthropic
- Policy versions: 3.1, 3.2, 3.3, 3.4
- Version 3.0: source-history context only
- Primary evidence case: Claude Opus 4.7
- Rule families: 11
- Modules: capability, reporting trigger, and procedure

## Unit of analysis

**Public evidence case × adjacent-version pair × matched rule family**

Version cells are stored inputs. They are not independent observations.

## Core statuses

### Comparability

- `comparable`: the versions measure materially equivalent constructs.
- `partly_comparable`: meaningful overlap exists but evidence demands or definitions changed.
- `incomparable`: the construct or decision scope changed enough that a terminal comparison is invalid.

### Public evidence sufficiency

- `sufficient`
- `partial`
- `insufficient`
- `not_applicable`

### Results

- capability: `crossed`, `not_crossed`, `applicable`, `indeterminate`
- reporting trigger: `triggered`, `not_triggered`
- procedure: `not_applicable`, `rule_absent`

### Contrast outcomes

- `stable`
- `changed`
- `indeterminate`
- `incomparable`

## Required distinction

- `indeterminate`: the rule is conceptually applicable, but public evidence does not resolve it.
- `incomparable`: the rule versions do not represent sufficiently equivalent constructs.
- `not_applicable`: the rule does not govern the evidence case or process.

## Modules

### Capability / applicability

RF01–RF04. These outcomes concern thresholds or threat-model applicability.

### Model-risk reporting trigger

RF05. This outcome concerns whether public model-specific risk analysis is mandatory. It is evidence-linked but is not a capability threshold.

### Procedure

RF06–RF11. These concern review authority, briefings, coverage dates, circulation, redaction, and reviewer allocation. They are reported separately.

## Inclusion criteria

Include a rule family only when:

1. an official policy source states an operational threshold, trigger, response, or obligation;
2. it can be traced across at least two adjacent versions;
3. the rule family is defined before directional coding; and
4. exact official locators can be recorded.

## Prohibited inference

The study will not claim:

- what Anthropic privately would have decided;
- that a policy change was opportunistic or motivated by a model release;
- that missing public evidence was absent internally;
- that a changed public reconstruction proves one policy is globally safer;
- that results generalize to other labs.

## Reliability

The preliminary artifact is primary-coded. Before reliability language is used, another human must independently code the evidence-linked cells. Report exact agreement and Gwet's AC1 with row-level disagreements. Small-sample coefficients are secondary to the disagreement table.

## Publication commitment

Publish stable, changed, null, opposite, indeterminate, incomparable, disagreement, and failed-pilot results.
