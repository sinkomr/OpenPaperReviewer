# Checklist and reference triage

## A. Checklist

Techniques behind the headline: angle-dependent magnetotransport, XRD strain determination, symmetry-based tensor phenomenology, quantum-transport estimate. Ad hoc items were written for each. All seven core cards apply; the card items on randomization, blinding and image duplication do not apply to these data and were dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated and propagated for ρε, ε, ρD? | C-UNCERTAINTY | Figs. 2, 3; p. 5 |
| P-3 | Are calibrations described (XRD angle, resistivity geometry)? | C-UNCERTAINTY | Fig. 4; p. 5 |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 3 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 3–4 |
| P-6 | Is each processing step (background, subtraction, 1.15 factor) described and robust? | C-PROCESSING | Figs. 2, 5 |
| P-7 | Does the evidence match tier-3 claims, with independent lines? | C-EVIDENCE | abstract, summary |
| P-8 | Do any values lie outside established limits? | C-EVIDENCE | p. 5 |
| P-9 | Do numbers, figures and text agree, and do derived numbers recompute? | C-CONSISTENCY | pp. 2–8 |
| P-10 | How many independent devices per point? | C-STATISTICS | Figs. 2, 3 |
| P-11 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2, 3 |
| P-12 | Is the angular residual an independent test or implied by the closure of three rotation planes? | ad hoc (angle-dependent MR); benchmark: sum rule in Zhu, Liu and Wang, arXiv:2410.23543 | p. 2–3 |
| P-13 | Are interface-origin and size-effect terms separated from strain by thickness scaling? | ad hoc (angle-dependent MR); benchmark: Kobs et al., Phys. Rev. Lett. 106, 217207 | Fig. 3 |
| P-14 | Is the XRD peak position referenced to the substrate and the bulk value justified? | ad hoc (XRD); unverified judgement | Fig. 4, S4 |
| P-15 | Does every term of the tensor expansion respect the parity in m that the final angular form needs? | ad hoc (tensor phenomenology); unverified judgement (algebra from the paper's own equations) | Eqs. 5–9 |
| P-16 | Is the claimed spin–orbit term allowed by inversion symmetry? | ad hoc (transport theory); benchmark: Manchon et al., arXiv:1507.02408 | p. 5 |

## B. Reference triage

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [22] Miao et al. 2024 | basis of the cubic phenomenology | pp. 2, 4, 8 | matches | high |
| [24] Zhu, Liu, Wang 2025 | cited for spin/orbital MR symmetry; reports the competing phenomenon | p. 2 | matches | high |
| [25] Wang et al. 2023 | two-vector framework | p. 3, p. 4 | matches | high |
| [35]–[38] Zhang et al. preprints | theoretical basis of the decoherence mechanism | p. 5 | match | high |
| [32] Jing et al. 2003 | source of the bulk lattice constant | p. 3 | matches | high |
| [26]–[28] | geometric size effect | p. 3 | match | medium |
| [30], [31] | "ruling out ordinary MR" | p. 3 | match | medium |
| [21] Wang et al. 2023 | Fe50Co50 sample preparation | p. 2 | matches | medium |
| [23], [39], [40], [41], [42] | method support | pp. 2, 7, 8 | [23], [39], [41], [42] match; [40] lookup failed (rate limit) | medium |

Background, low priority: [1]–[20], [33], [34]. Lookups of [1]–[20] mostly matched; [14], [15], [19], [20] returned HTTP 429 and were not rechecked; [18] was flagged for the first author's name (Vélez, an accented character); [34] is a book with no identifier. No retraction notice was reported for any record that was retrieved.

Incomplete citations: [29] is the Supplemental Material with the placeholder "[URL will be inserted by the publisher]".

Relevant work not cited: Kobs et al., Phys. Rev. Lett. 106, 217207 (2011), which reports a cos² dependence on the angle to the film normal, of interface origin, separate from the geometric size effect. A reader would expect it in any discussion of a ρ(M∥z) anisotropy in thin films.
