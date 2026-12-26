# Verification log

Done in a fresh context: yes
Web access: yes

Same model and tool as Phases 0 to 6.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ishida et al. 1999 (ref. [30]) | metadata | could not open | — | left unverified; E-06 stays Cannot Evaluate |

Valid: C-001 to C-011 and C-013 to C-016 (15 sources). The record lookup matched all 16. Quotations of the arXiv copies were matched against their text; C-011's abstract quotation was taken as recorded. Publisher hosts that had refused were not retried. C-015 (coordinates, arXiv:2101.09522) and C-016 (preprint of ref. [8]) were added; both were used in earlier phases without an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, Topic 4: c moment | 0.20 µB | 0.197 µB | 26 mT / 0.1317 T/µB, own dipole sum | yes |
| D-04: largest As(1) field, ratio 0.5 | 5.1 mT | 5.08 mT | 0.0521 T/µB × 0.5 × 0.197 µB, and lattice sum with envelope | yes |
| D-04, Topic 4: line extent at 0.5, 0.8, 1.27 | ±42, ±67, ±107 kHz | ±37, ±59, ±94 kHz | 7.29 MHz/T × field; exact diagonalization | no: corrected |
| Topic 4: FWHM at 0.5, 0.8, 1.27 | 86, 106, 136 kHz | 85, 103, 143 kHz | cos·cos histogram, Gaussian σ = 30 kHz | no: corrected |
| D-04: amplitude matching the plot | 1.27 | 1.27 (label), 1.45 (plotted ±107 kHz) | 107 / 7.29 = 14.7 mT; 14.7 / 5.08 × 0.5 | partly: both now given |
| D-09, S3(f): As(1) at q = 0.93 | 6.7 mT along c | 6.7 mT along c, 0.9 mT in plane | dipole sum | yes |
| C-03: shift for 16, 25, 26 mT | -12, -30, -32 kHz | -12.4, -29.8, -32.2 kHz | I = 3/2 diagonalization, νQ 10.75 MHz, 0.8 T | yes |
| C-03: field needed for 57-60 kHz | about 35 mT | 35-36 mT | -57.5 kHz at 35 mT, -60.7 at 36 mT | yes |
| B-02: field from 350 and 370 kHz | 25 mT | 24.0, 25.4 mT | Δf / (2 × 7.29) | yes |
| B-06, B-07: As(1) widths | 7.9 mT; 84 vs 157 kHz | 7.9 mT; consistent with Fig. S1(b) | (157-42) / (2 × 7.29) | yes |
| E-02, Topic 3: delay needed | about 4.5 ms | 4.7 ms (4.4 with 0.17 ms⁻¹) | ln(1/0.47) / 0.16 ms⁻¹ | synthesis corrected |
| E-01: frequency window | factor 3.6 | 3.6 at 5 mT; 4.0 at 5.6 mT | 135.5 × B_µ / (7.29 × 26) | yes, 5.6 mT added |
| B-09: bound on β | below about 0.15 | 0.12 to 0.14 | ln 0.83 over ln of temperature ratio | yes |

## 3. Quotations

All 39 claim texts were compared mechanically with the paper's text: 32 exact, 4 as words only (B-06, B-08, B-11, D-10), 3 not found (A-05, C-01, C-02). The seven were compared by eye with the text; the differences are symbols and line breaks (for example "H ∥ c" extracted as "H k c"). B-11, the only Major one among them, is verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for C-03 and D-05. No other difference found. Counts: 19 Supported, 14 Partially Supported, 3 Contradicted, 2 Unsupported, 1 Cannot Evaluate; 0 Critical, 7 Major, 13 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The two-peak splitting and the new As(1) broadening both point to a larger field | yes: the two values use different methods, and the early zero-field width was large | none | — |
| B-11 | The text says "first-order-like" and states that no hysteresis was resolved | partly: an abrupt onset stands, first order does not; headline claim, so narrower form is Major | none | — |
| C-03 | The 25 mT comes from the NQR splitting; the NMR shift is only a cross-check, and SM IV admits a smaller simulated shift | no | severity lowered Major to Minor | p.2 and Fig. 2(d) give 25 mT from the splitting; p.5 conclusion rests on it, so every conclusion stands once the confirmation is withdrawn |
| D-01, D-03 | p.3 calls the structure "a plausible candidate" | yes: the title and abstract say "revealed" and "indicating" | none | — |
| D-04 | A larger in-plane component reproduces the width; the ratio may be a slip or a convention | partly: it would make the in-plane part larger than the c-axis moment, unlike the structure described | answered with evidence; verdict and severity kept | — |
| D-05 | The paper words the structure as plausible and concedes the smaller shift | no | severity lowered Major to Minor | p.3 "plausible candidate" and SM IV "slightly smaller": widths and signs agree, and the structure's own weakness is already counted in D-01, D-03 |
| E-02 | The abstract says "suggest"; µSR and the earlier crystal's 1/T1T rising from T0 support fluctuations | 1/T1T was missing | answered with evidence (C-001); kept Major: an ordered state is still not shown | — |
| E-03 | The text says "suggests" and "could"; the µSR study also sees fluctuations slow below Tc | the µSR support was missing | added to E-03 and I-6; kept Major: coincidence does not show cause | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | As(1) line extents and widths in the recalculation were too large | Table and text corrected; plotted width needs ratio 1.45 | group_D, 05_methods, 06_synthesis | D-04 | no |
| 2 | Severity of C-03 | Major to Minor; moved to minor points; Major items renumbered | group_C, 06_synthesis, claims.json | C-03 | severity only |
| 3 | Severity of D-05 | Major to Minor | group_D, 06_synthesis, claims.json | D-05 | severity only |
| 4 | E-02 omitted the earlier 1/T1T result; synthesis said no 1/T1 is given | Added and narrowed to "for this crystal" | group_E, 05_methods, 06_synthesis | E-02 | no |
| 5 | E-03 reported only the unfavorable part of the µSR discussion | Favorable part added | group_E, 06_synthesis | E-03 | no |
| 6 | Two sources had no citation entry | C-015, C-016 added | citations.json, group_D, 05_methods, 06_synthesis | D-04 | no |
| 7 | Echo delay "about 4.5 ms"; µSR field unstated in E-01 | 4.7 ms; 5.6 mT noted | 06_synthesis, group_E | E-01, E-02 | no |

Final sweep: no source was found in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [30]), the NQR half of the CeCu2Si2 analogy in E-06.
