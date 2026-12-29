# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: angle-dependent resistive Hc2, four-probe microbridge resistivity, Ginzburg–Landau (GL) modelling. Ad hoc items were written for all three. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | Data statement |
| P-2 | Do quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | Figs. 2, 3; γ, β, α |
| P-3 | Is there a control, and are alternatives tested by measurement? | C-CONTROLS | III, IV |
| P-4 | Is every processing step described and is the result robust to it? | C-PROCESSING | Hc2 criteria, symmetrisation |
| P-5 | Is the number of crystals and structures stated? | C-STATISTICS | II |
| P-6 | Is the evidence proportionate and does each conclusion match a result? | C-EVIDENCE | Abstract, V |
| P-7 | Do values, samples and figures agree throughout; can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Is a resistive-criterion field separated from flux-flow and vortex-pinning effects (criterion dependence, pinning dips at twin planes)? | ad hoc: Terashima et al., arXiv:2311.00930 | II.3, IV |
| P-9 | Are crystal axes and twin-plane directions determined and used consistently? | ad hoc: Song et al., arXiv:1203.2629; Tanatar et al., arXiv:1511.04757 | II, III, IV |
| P-10 | Is the thin-slab critical-field formula used within its thickness range? | ad hoc: Gurevich, arXiv:cond-mat/0701281 | IV.4 |
| P-11 | Are bridge dimensions, geometric-factor uncertainty and twin-wall resistance controlled? | ad hoc: Bartlett et al., arXiv:2102.09212 | II.2, III.1 |
| P-12 | Is a model fitted to the data and overlaid, with its parameters and residuals? | ad hoc: unverified judgement | IV.4 |

## Part B: Reference triage

Record checks were made with Crossref and `verify_citations.py` on the identifiers found for the references.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [13] Tanatar | source of the conductivity anisotropy used to bound β | III, IV.2, V | matches | high |
| [25] Song | TB suppression, vortex accumulation, domain structure | I, IV.4, V | matches | high |
| [58] Tinkham 1963 | basis of Eq. (17) | IV.4 | matches | high |
| [52] Takahashi, Tachiki | size of Hc2 enhancement | IV.4 | matches | high |
| [21], [22] Zhitomirsky; Gurevich | one-band treatment | IV | matches | high ([22] read) |
| [32] Grigoriev et al. | in-plane isotropy of effective medium | III.1 | matches | medium |
| [43] Bairamkulov, Friedman | finite-grid modulation | III.1 | matches | medium |
| [7] Sprau | background on orbital-selective pairing | I | matches | medium (bears on gap anisotropy) |
| [56], [57] Abdel-Hafiez | λab(0) | IV.4, V | matches | medium |
| [9] Bristow | background, multiband Hc2 | I | matches | medium |
| [24] Venderbos | example of earlier modelling | I | matches | low |

Background, low priority (record matches unless noted): [1]–[6], [8], [10]–[12], [14]–[20], [23], [26]–[31], [33]–[42], [44]–[51], [53]–[57], [59]–[61]. Year differences flagged for [8], [17], [40] come from how the reference prints an identifier or a later preprint posting, not from a wrong record. [28], [55] were not matched because the identifier tried by the review was wrong; [44]–[48], [53], [54], [59] were not checked. No correction or retraction notice was reported for any record looked up.

Incomplete citations: [59] is a note, not a reference. The text announces an inset in Fig. 3a that does not exist.

Relevant work not cited: T. Terashima et al., "Transport evidence for twin-boundary pinning of superconducting vortices in FeSe", arXiv:2311.00930. It reports the same kind of measurement (interlayer resistance of FeSe with the field rotated in the ab plane) and finds resistance dips for fields along the twin planes.
