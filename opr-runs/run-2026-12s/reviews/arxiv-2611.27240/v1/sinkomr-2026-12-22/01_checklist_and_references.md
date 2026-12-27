# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ZF-, TF- and LF-µSR (ad hoc items written), ac susceptibility / Hc2 determination (ad hoc), DFT muon-site calculation and nuclear Monte Carlo (none; covered by core cards). No core card dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available and described well enough to repeat? | C-AVAILABILITY | Data statement, p.13 |
| P-2 | Do reported values carry uncertainties and calibration? | C-UNCERTAINTY | Table I, Figs. 3–6 |
| P-3 | Is there a control in which the effect should be absent? | C-CONTROLS | Figs. 3–5 |
| P-4 | Are alternatives tested by measurement? | C-CONTROLS | Sec. IV.B |
| P-5 | Are fitting and processing steps described and robust? | C-PROCESSING | Eq. (1), Fig. 1 |
| P-6 | Do conclusions match results in strength? | C-EVIDENCE | Abstract, Secs. III–V |
| P-7 | Is each headline claim backed by independent evidence? | C-EVIDENCE | ZF, TF, LF |
| P-8 | Do samples, values and figures agree throughout? | C-CONSISTENCY | Table I, Figs. 1–5 |
| P-9 | Is the number of samples and the scatter adequate? | C-STATISTICS | Figs. 3–6 |
| P-10 | Does LF decoupling test the same component (enhancement or baseline) that the conclusion is about? | ad hoc; benchmark C-001, C-002 | Fig. 6 |
| P-11 | Is a field-dependent TF background (field inhomogeneity, holder) measured? | ad hoc; unverified judgement | Figs. 4–5 |
| P-12 | Does Λ depend on the choice of relaxation function (correlation with Gaussian terms)? | ad hoc; unverified judgement | TF and ZF fits |
| P-13 | Is the normal state above Hc2 established for each crystal by a measured Tc(H)? | ad hoc; unverified judgement | Fig. 2, Table I |
| P-14 | Are results on samples with superconductivity suppressed (pressure, substitution) confronted? | ad hoc; benchmark C-002, C-004 | Sec. IV.C |

## Part B: Reference triage

Record lookups were run with verify_citations.py on all 60 references (one lookup for [57] failed once with HTTP 429 and matched on retry). All match.

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Li et al., arXiv:2512.24585 | Comparison (Fig. 1), Hc2 scaling | Fig. 1, III.A | matches | none | high |
| [16] Grinenko et al. 2021, pressure | Fit form, sample D, pressure tracking | I, II, IV.C | matches | none | high |
| [6] Luke et al. 1998 | The signature under test | I, IV.C | matches | none | high |
| [22] Grinenko et al. 2021, stress | Stress results | I, IV.C | matches | none | medium |
| [45] Huddart et al. 2021 | Muon site | IV.A | matches | none | medium |
| [50] Fittipaldi et al. 2021 | Surface magnetism | IV.B.2 | matches | none | medium |
| [24]–[26] thermodynamics under strain | No second transition | I, IV.C | matches | none | medium |
| [52] Maeno et al. 1998 | 3-K phase | IV.B.3 | matches | none | medium |

Background, low priority: all other references. Notice found: [21] Benhabib et al. carries a correction (doi:10.1038/s41567-020-01090-2); the paper uses [21] only as background and no claim leans on the corrected item as far as this review checked. The correction [C-011] concerns one equation in the PDF.

No placeholder citations were seen. Relevant work the paper does not engage: the results in its own refs [16] and [30] on La-substituted crystals (see H-02).
