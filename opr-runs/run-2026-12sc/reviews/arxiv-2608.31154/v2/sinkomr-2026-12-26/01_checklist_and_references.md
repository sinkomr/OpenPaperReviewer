# Checklist and reference triage

## Part A: Checklist

Techniques: circuit-QED reflectometry, Wigner tomography, dc-biased Josephson photonics, master-equation fitting. Ad hoc items written for all four. Dropped core items: blinding/randomization (C-CONTROLS 2) and sample-size decisions (C-STATISTICS 1), as one device and deterministic physics measurements.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and a benchmark table available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry complete uncertainties? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Are calibrations (EJ, V, impedance, photon axis) described? | C-UNCERTAINTY | S I-V |
| P-4 | Are controls given for each claimed cancellation? | C-CONTROLS | Kerr, shifts |
| P-5 | Are parasitic rates extracted with a model valid in their regime? | ad hoc; benchmark: parity dynamics under two- and one-photon loss, rate equations (unverified judgement, checked by own simulation) | S VII B |
| P-6 | Is each control point free of resonances? | C-CONTROLS | Fig. 3c |
| P-7 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-8 | Is bias-voltage noise compared with the rate it competes with? | ad hoc; benchmark: Aissaoui et al., ref. [53] | noise claims |
| P-9 | Do numbers recompute from the paper's own equations and inputs? | C-CONSISTENCY | all |
| P-10 | Are drive powers and line strengths stated for spectroscopy? | ad hoc (unverified judgement) | Fig. 2 |
| P-11 | Are fit choices and fixed parameters disclosed and propagated? | C-PROCESSING, C-STATISTICS | fits |
| P-12 | Is each attributed mechanism tested against alternatives? | C-CONTROLS 3 | Sec. on parasitics |
| P-13 | Are coherence conditions for cat stabilization met or shown attainable? | ad hoc; benchmark: ref. [53]; Marquet et al. | outlook |
| P-14 | Is one flux calibration used consistently? | C-CONSISTENCY | Fig. 2, Fig. S8 |
| P-15 | Is every concluding statement traceable to a result? | C-EVIDENCE | abstract, conclusion |
| P-16 | Are superlatives and imported values supported by sources? | C-EVIDENCE | intro, conclusion |

## Part B: Reference triage

Records checked in Phase 7 for cited sources the review relies on.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [53] Aissaoui et al. | theoretical basis; noise condition | pp. 1-3 | arXiv:2411.08132 opened | none seen | high |
| [55] | the supplement itself | throughout | n/a | - | - |
| [38] Marquet et al. | pumped/autoparametric couplers; benchmark | p. 1 | arXiv:2307.06761 opened | none seen | medium |
| [25] Lescanne et al. | adiabatic elimination; benchmark | p. 2 | arXiv:1907.11729 opened | none seen | medium |
| [50] Albert et al. | source of a number | p. 1 | arXiv:2303.03173 opened | none seen | medium |
| [52] private communication | source of a number | p. 1 | cannot be checked | - | low |
| [49] Aiello et al. | comparison | p. 1 | arXiv:2204.08701 opened | none seen | medium |
| [37] Vanselow et al. | comparison | p. 3 | arXiv:2501.05960 opened | none seen | medium |
| [54] Rojkov et al. | support for proposals | p. 1 | arXiv:2407.18087 opened | none seen | medium |

Other references ([1]-[24], [26]-[36], [39]-[48], [51], [56]-[83]) are background or method references, low priority; records not checked.

Incomplete citations: [52] is a private communication. Ref. [83] gives only authors, title and year.

Relevant uncited work: Réglade et al., Nature 629, 778 (2024), a two-photon dissipation benchmark against which "state-of-the-art" can be tested (the paper cites a related thesis, [65]).
