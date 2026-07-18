#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
contrasts = pd.read_csv(BASE / "matched_contrasts.csv")
modules = ["capability", "reporting_trigger", "procedure"]
labels = ["Capability / applicability", "Model-risk reporting trigger", "Procedural obligations"]
statuses = ["stable", "changed", "indeterminate", "incomparable"]
summary = {
    "rule_families": int(pd.read_csv(BASE / "rule_crosswalk.csv").shape[0]),
    "version_cells": int(pd.read_csv(BASE / "pilot_reclassification.csv").shape[0]),
    "adjacent_version_contrasts": int(contrasts.shape[0]),
    "modules": {},
    "headline": "One reporting-trigger reclassification; no capability-threshold flip.",
}
for m in modules:
    counts = contrasts.loc[contrasts.module == m, "contrast_status"].value_counts()
    summary["modules"][m] = {s: int(counts.get(s, 0)) for s in statuses}
summary["capability_nonreconstructable_or_incomparable"] = summary["modules"]["capability"]["indeterminate"] + summary["modules"]["capability"]["incomparable"]
summary["capability_total"] = int((contrasts.module == "capability").sum())
(BASE / "pilot_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

plot_df = pd.DataFrame([summary["modules"][m] for m in modules], index=labels)[statuses]
ax = plot_df.plot(kind="barh", stacked=True, figsize=(11, 5.8))
ax.set_xlabel("Adjacent-version contrasts")
ax.set_ylabel("")
ax.set_title("One reporting-trigger reclassification; no capability-threshold flip")
ax.legend(title="Outcome", loc="lower right")
for container in ax.containers:
    labels_text = [str(int(v)) if v > 0 else "" for v in container.datavalues]
    ax.bar_label(container, labels=labels_text, label_type="center")
plt.tight_layout()
plt.savefig(BASE / "figure_cross_version_summary.png", dpi=180)
plt.close()
print(json.dumps(summary, indent=2))
