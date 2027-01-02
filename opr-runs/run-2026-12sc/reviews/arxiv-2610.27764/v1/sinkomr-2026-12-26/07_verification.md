# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Capozzi and Raffelt 2020 | full_text | error | unsupported | The E-05 block had attached it to a judgement that later stellar calculations include screening of axion emission. The source treats screening of nuclear reaction rates. Attribution removed; the source is now cited only for the red-giant bound, and the screening point is marked as an unchecked judgement. |

Valid: C-001 to C-011, C-013 to C-017 (16 sources).

C-016 and C-017 (the paper's refs [14], [15]) were added in Phase 7: the A-07 block cited them after a title-only check and they had no entry. Their abstracts were read (OpenAlex).

Record lookup: 16 match and 1 is reported as a mismatch. C-006 differs only in the first author, because the arXiv record lists "Collaboration"; the identifier and title are those of the LZ paper. Publication years were added to the references of C-006, C-007, C-009 and C-013.

Quotations in the citations table: those of C-001 to C-010 and C-012 to C-015 were matched mechanically against the retrieved texts (all found). C-011, C-016 and C-017 are from abstracts.

The paper's other references, listed in the Phase 1 triage, were checked as bibliographic records only and no verdict rests on them. The one record detail the synthesis states (ref. [38], pages 127–132) was rechecked in Phase 7.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 225 aT; ratio 2√2 | 225 aT; 79.6 aT | g v √(2ρ)/e = 7e-9 × 7.67e-4 × 2.48e-21 GeV² / 0.303 = 4.40e-32 GeV² = 2.25e-16 T | yes |
| A-02 | "2 under the QUAX convention" | 1.4 | 225/2 = 112 aT; 112/80 = 1.41 | no, corrected |
| B-04 | GAη = 0.49, 0.62, 0.53, 0.46, 0.34 (×1e-4) | 0.48, 0.62, 0.52, 0.45, 0.34 | G (7.8, 10, 8.5, 7.35, 5.5, Fig. 2a) × 0.8e-4 m² × 1.5/19.5 | yes |
| B-04 | curve matches (G − 1)Aη; data/GAη 1.5 and 0.66 | curve 0.41, 0.54, 0.46, 0.39, 0.27 in Fig. 9c; 0.72/0.48 = 1.5; 0.30/0.45 = 0.66 | read from Fig. 9c | yes |
| B-02 | 1.53 nH; 1.88 nH | same | Φ0/1.35 µA; Φ0/1.1 µA | yes |
| D-04 | 0.9 %; 9× power, 3× coupling | 0.87 %; 9.0, 3.0 | 1.96/√10 = 0.62 σ_run; P(z > 2.38); (3 + 2.58)/0.62 | yes |
| D-05 | about 4; "order 1e-20" | 3.6; 4e-22 | 1728 × 0.0021; 0.0021^8 | second reworded to "below 1e-20" |
| D-03 | 1121 expected, ratio 1.54 | 1121; 1.54 | 830723 × 0.00135 | yes |
| D-02 | SG losses 0.49, 0.21, 0.044, 0.022 | same | quadratic filter centre weight, windows 5, 11, 51, 101 | yes |
| D-07 | flat in g: 1.56σ | 1.56σ | numerical 95 % quantile | yes |
| E-01 | LZ about 170 times lower | 170 | 4e-10 / 2.35e-12 | yes |
| E-02 | about 19 | 19 | 7.4e-9 / 4e-10 | yes |
| F-01 | 14 % | 14.4 % | 1.22 √nH × √18 nH / 36 nH | yes, for fixed L_p; see defence pass |
| F-02 | 5700; about 80 and 150 | 5680; 84; 150 | 13 × 100 × 1.78 × 2.46; 1.9 × 10 × 1.8 × 2.5; 1.9 × 31.6 × 2.5 | yes |
| F-03 | 3.8 orders (3.6–3.9) | 3.7–3.9 | pixel reading of Fig. 4b | yes |

Figures looked at again: Figs. 2a, 4, 9, 10 and the included crop of Fig. 16b. The crop is from the paper, which is CC BY 4.0 (arXiv abstract page); it shows the feature the finding is about and its caption credits the source and states the cropping, so it is kept.

## 3. Quotations

All 35 claim texts were matched with `build_claims.py`: 27 exact, 6 as words only (B-02, B-03, B-04, B-05, C-02, D-07) and 2 not found (A-02, an equation; D-06, split across pages 8 and 9). All eight were compared by hand with the layout text and are verbatim and correctly located.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table agrees with it after the changes below. The Phase 0 list of headline claims included the four-orders outlook, while the registry and the F-03 block do not mark it as headline; a note was added to Phase 0. Severity is Major either way, because a narrower projection stands.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | A larger field than Eq. 2 only makes the quoted bounds conservative, and no conclusion weakens. | no | severity lowered, Major to Minor | Eq. 1 (p. 1) implies the larger field, so the bounds of Fig. 18 remain upper bounds; the abstract and p. 2 statements ("most stringent", "by one order of magnitude") survive. The paper states no numerical limit in its text. Verdict kept. |
| B-04 | Data in Fig. 9c follow the plotted curve over most of the band and lie within about 20 % of GAη at 15–30 kHz, where sensitivity and best limits are quoted. | partly | kept Major; answered with evidence in I-3 | The reply does not remove the finding: this is the only end-to-end check of the gain, it rests on a 4- to 7-fold model correction without uncertainty, and a 20 % change already puts the floor near 100 aT/√Hz. |
| D-04 | The limits come from the combined ten runs (App. G), not from the veto. | partly | kept Major; I-2 now says so | The reply saves the limits, not the statement that all hypotheses are rejected: a signal that the combined data could detect can fail the per-run threshold. |
| D-05 | Same reply; the persistent lines are evidently not steady in all runs. | partly | kept Major; I-2 now says so | Per-bin bounds stand (App. G); the excesses are neither identified nor evaluated in combination. |
| E-01 | "Terrestrial" excludes stellar sources, which the paper treats separately (p. 2, p. 4), so solar-axion bounds are not in the class. | no | kept Major; answered in I-1 | p. 2 and p. 4 separate "astronomy observations" but never say that a detector on Earth using solar axions is excluded; ref. [22] counts XENONnT as a laboratory search. |
| F-01 | A pickup coil with inductance far below 1.5 nH gives η near 1 literally. | no | argument narrowed, confidence High to Medium; severity kept | No such coil of the stated area is shown. |
| F-02 | With η = 1 the gain is much larger than the review's 80. | no | answered with evidence (about 600) | — |
| F-03 | 3.8 orders is close to 4, or the ratio exceeds 4 orders somewhere. | yes | kept | Fig. 4b gives 3.7–3.9 orders against the floor, and the body says "several thousand". |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 severity did not meet the rubric test | Major to Minor; moved to Section 4 of the synthesis | group_A, synthesis | A-02, E-01 (issue I-1) | no |
| 2 | Factor under the QUAX convention wrong (2) | 1.4 | group_A | A-02 | no |
| 3 | C-012 attached to a point it does not support | attribution removed | group_E, citations | E-05 | no |
| 4 | "At most 14 %" assumed a fixed pickup inductance without saying so fully | restated; other route named | group_F, synthesis | F-01 | no |
| 5 | Projection estimate did not cover η = 1 | about 600 added; "two to three orders" | group_F, synthesis | F-02 | no |
| 6 | Order of magnitude of a chance probability | "below 1e-20" | group_D | D-05 | no |
| 7 | [14], [15] cited after title check only | abstracts read; entries C-016, C-017 | group_A, citations, synthesis | A-07 | no |
| 8 | Persistent-excess counts loosely worded | "8 reach the seventh run, one of them the eighth" | synthesis | D-05 | no |
| 9 | Citation-verification line | partial to all | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. "All" refers to the sources in the citations table; the published version of this paper and of most sources was not opened, and arXiv copies were read.
