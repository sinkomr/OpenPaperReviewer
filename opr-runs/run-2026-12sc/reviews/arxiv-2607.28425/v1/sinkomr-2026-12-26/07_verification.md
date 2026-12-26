# Verification log

Done in a fresh context: yes
Web access: yes (record lookups for the citations table; sources were re-read from the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open, except C-007.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Halperin and Nelson (1979) | metadata | could not open | — | kept as unverified; the BKT criteria that rest on it are marked as unverified judgement |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All 7 records match the registries (`verify_citations.py`). Supporting quotations of C-001 to C-006 were matched against the downloaded texts. For the Major findings, the passages behind them were re-read: C-001 (three field scales, Fig. 20 caption; divergence of conductivity at the metal-to-superconductor transition), C-002 (filtering, and the different response of the two materials), C-003 (saturation with Fraunhofer oscillations).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: ramp width, ED Fig. 1b | 0.07 ± 0.02 V | about 0.06-0.07 V | about -3.30 to -3.23 V, re-cropped | yes |
| B-02: SC-to-normal edge | about 0.02 V | 0.015-0.02 V | step near -3.15 to -3.135 V | yes |
| B-02: normal-to-plateau fall | not stated as a width against "sharp" | about 0.08 V | -3.45 to -3.37 V | the statement that normal-state edges are sharp was wrong (correction 1) |
| B-02, I-1: second device, ED Fig. 9c | 25 Ω to 0 over 0.13 V (-1.99 to -1.86 V) | about 0.11 V (-1.99 to -1.88 V) | 1000 dpi crop; -1.86 V is the far edge of the zero region | no (correction 2) |
| D-03, I-3: field scales, Fig. 4a-b | about 4 and 300 mT | 4 and about 300-330 mT | diamond tips | yes |
| E-02: onset values, Fig. 1b | SC zero below about 45 mK; AM flat below about 110 mK | 43 mK; 110 mK | re-cropped | yes |
| E-02: low-pass cut-off | about 16 kHz | 15.9 kHz | 1/(2π × 10⁴ Ω × 10⁻⁹ F) | yes |
| D-04: ξ | 287 nm, 33 nm, 105 nm | 287, 33, 105 nm | sqrt(Φ0/2πB) | yes |
| D-05: kF, mean free path | 0.29 nm⁻¹, 5.9 µm | 0.286 nm⁻¹, 5.9 µm | sqrt(4π × 0.5 × 1.3×10¹⁶); 2πkFħ/(eB) | yes |
| D-06: Pauli ratios | 13.6, 16.2 | 13.6, 16.2 | 1.39/(1.86 × 0.055); 3.93/(1.86 × 0.130) | yes |
| F-03: fluctuation term | 5×10⁻⁴ and 7×10⁻³ × Tc/(T-Tc) | 4.7×10⁻⁴ and 6.8×10⁻³ | 1.52×10⁻⁵ S × 31 Ω and × 450 Ω | yes |
| F-05: 31 Ω | about 830 e²/h | 833 | 25813/31 | yes |

The crops in `figures/` were checked against their captions. Both were re-cropped: `fig2e.png` had cut off the resistance axis labels, and `ed1b.png` included parts of neighbouring panels.

## 3. Quotations

All 40 claim texts were matched against the raw text: 37 exact. A-01, D-04 and F-05 were checked by hand and are verbatim up to line-break hyphens and symbols. Short quotations in the Major blocks were checked. Page numbers of claim quotations were checked page by page; many Methods locations were one page too high (correction 4).

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The wording is "quite abrupt", and the change happens within a small gate range compared with the gate space mapped | partly | answered with evidence (ramp as wide as the zero-resistance stretch; several times the SC-to-normal edge); confidence lowered High to Medium because "sharp" is a judgement; Major kept: the abstract states it and must be narrowed | — |
| D-03 | The wording is "suggests" and "unlikely"; in-plane field, which adds no vortices, also separates the states | no (in-plane leg unanswered) | answered with evidence (in-plane field also breaks pairs; Fig. 4d); Major kept | — |
| E-02 | The superconductor is the more fragile state by field, current and Tc at the Fig. 1 points, yet reaches zero, so noise cannot explain the metal | no | answered (thresholds are not a measure of phase coupling; C-002); Major kept, confidence Medium | — |
| E-09 | The paper states it cannot exclude zero resistance at lower temperature or excitation (p. 5), and argues from several probes, two devices and heating | yes, in E-09 | none: the paper goes on to call each extrinsic scenario difficult to reconcile, so the stated limitation does not cap severity; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "The pocket edges against the normal state are sharp": the normal-to-plateau fall is about as wide as the ramp | Only the SC-to-normal edge is called sharp; summary reworded | group_B, synthesis, claims.json | B-02 | no (confidence High to Medium) |
| 2 | Second-device ramp given as -1.99 to -1.86 V, 0.13 V | -1.99 to -1.88 V, about 0.11 V | group_B, synthesis | B-02 | no |
| 3 | The authors' strongest replies on D-03 and E-02 were not addressed; D-03 wording stronger than its source | Replies added and answered; "can behave" | group_D, group_E, synthesis | D-03, E-02 | no |
| 4 | Page locations: Methods passages on pp. 7-8 given as pp. 8-9; D-03 given as pp. 5 and 7 | Locations corrected | extraction, checklist, registry, scrutiny files, ref_45, methods, claims.json | A-04, A-07, B-04, C-02, C-03, C-04, D-02, D-03, D-05, D-06, E-01 to E-09 | no |
| 5 | B-04 said C-003 argues for a valley-unpolarised state next to a spin-polarised phase; C-003 also discusses a weak valley imbalance at zero field | Reworded | group_B | B-04 | no |
| 6 | "No high-frequency filtering described", although an RC low-pass is | "no dedicated microwave filtering" | methods, synthesis | E-02 | no |
| 7 | "unlike 'typically of order RQ'" overstated the conflict | "covers only part of the range" | synthesis | F-08 | no |

E-02's basis now lists Fig. 1b and Fig. 4a-b in place of Fig. 3. Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Halperin and Nelson), on which the BKT criteria in P-15, C-03 and methods Topic 5 rest; marked there as unverified judgement. Published versions of C-001, C-002, C-004 and C-005 were not opened; arXiv versions were read.
