---
# Follow-up template for an existing Skydex finding.
# Save as: findings/followups/<parent-id>/<slug>.md
# Never edit someone else's parent finding; add a follow-up instead.

parent: example-finding-001                 # Required: existing findings/<parent>.md slug
id: short-descriptive-slug                  # Required: unique lowercase slug under this parent
title: Concise headline of your follow-up, audit, or refinement
kind: follow-up                             # Required: follow-up | recovery | precovery | refinement | audit | refutation | note
author: Your Name (@your-github-handle)     # Required: name and GitHub handle (used for edit ownership)
date: YYYY-MM-DD                            # Required: UTC date of follow-up
summary: One or two sentences summarizing the concrete result, data checked, and conclusion (24-280 chars).

# Optional: link to external repo, notebook, or paper with full reproduction
repo: https://github.com/org/repo

# Optional: attach reproduction scripts / derived tables under findings/followups/<parent-id>/code/<slug>/ (<= 500 KB each)
# reproduce:
#   command: python3 findings/followups/<parent-id>/code/<slug>/audit.py
#   files:
#     - path: findings/followups/<parent-id>/code/<slug>/audit.py
#       label: Independent archive queries and orbit/variability check
#   data_inputs: "Public TAP / archive queries (Gaia DR4, DESI DR1, PS1 DR2, ZTF)"

# Optional: inline interactive graph rendered inside the expanded follow-up (same schema as viewer_data.plot)
# plot:
#   mode: timeseries
#   x_label: Orbital Phase
#   y_label: Brightness (%)
#   series:
#     - label: Survey A
#       color: "#1d4ed8"
#       style: points
#       points:
#         - [0.0, 100.0]

# Optional: compact key-value evidence rows shown in the follow-up ledger
evidence:
  - label: Data checked
    value: Survey / archive / epochs / instrument
  - label: Key measurement
    value: Quantitative result with uncertainty or significance

# Optional: set to true later if you need to retract your own follow-up
# withdrawn: true
---

## Findings
- Concrete bullet points with measurements, coordinates, epochs, or caveats.
- Keep it concise, quantitative, and reproducible.
