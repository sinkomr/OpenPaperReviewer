# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex and Crossref in this phase; publisher full text not tried again)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Segad et al. 2012 | abstract | error | unsupported | D-04 attributed lower viscosity of Ca clay to it. Attribution dropped and marked as recollection; spacing use kept |
| C-007 | Deng et al. 2026 | abstract | error | unsupported | Cited for a large effect of this size, without saying that viscosity rose under CO2 acidification. B-01, G-02, G-04 and synthesis 3.1 rewritten |
| C-009 | Cerrón-Calle et al. 2022 | metadata | could not open | — | Stays unverified; no finding rests on it |

Valid: C-001, C-003, C-004, C-005, C-006, C-008, C-010 (7 sources). C-001 and C-003 quotations were matched against the full text saved in this run; the others against abstracts fetched again from OpenAlex. C-010 is confirmed only as a description of the abstract, which does not settle the paper's use of it.

Record lookup (`verify_citations.py`): 9 match. C-009 reports a first-author mismatch, a parsing effect of a compound surname; title and venue agree.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | net charge +0.75 | +0.746 | 1.496 + 10.5 + 1.0 + 31.0 + 0.75 − 44 | yes |
| B-05 | DI/NB 3–8 at 4000 1/s | about 2–4.5 (rough, vertical edges); 2.6–7.6 (the review's projection script, rerun) | DI 0.16/0.10, NB 0.072/0.022 Pa·s (late/day 1) in the rough reading | widened to 2–8 |
| Fig. 5d (F-01 to F-04) | signs and values | A−B: −0.88, −1.12, +0.08, +0.52, +0.61, +1.15 Å; C−B: 0.08, 0.15, 0.05, 0.74, 2.07, 1.91 Å at 9, 17, 19, 21, 23, 25 | "A vs. B" read as A−B, matching the text (B wider at low loading); C−A = (C−B) − (A−B) = −0.03 to 1.46 Å | yes |
| F-04, I-1 | one H+ per 18 waters, 3 mol/L | one per 8 to 24 waters, 2.3–6.9 mol/L | 55.5/(n−1), n = 9 to 25 | corrected |
| F-04 | 1.2 × 10^-4 mol/L; 1 % of sites | 1.24 × 10^-4; 0.9 % | √(4.5e-7 × 0.034); x³ = 0.141 × 4.5e-7 × 0.034 | yes |
| G-02 | 6 mmol/L Ca2+ | 6.5 mmol/L | [Ca]³ = K1·Ksp·[CO2]/(4·K2), activities ignored | yes |
| G-02 | up to 45 % of sites | 44 % | 0.175 mmol/g CaCO3 × 2 / 0.8 meq/g | yes, as a supply ceiling only; wording changed |
| E-06 | 0.63 g/L; 4 × 10^14 bubbles/mL | 0.63; 4.4 × 10^14 (1.5 × 10^14 to 2.3 × 10^15) | 0.098 % × 15 g × 44/12 per 85 mL; sphere of 14 nm at 1 g/cm³ | yes |
| E-03 | 49 %; 0.36 % | 48.8 %; 0.36 % | 0.2975/0.200 − 1; 0.098 × 44/12 | yes |
| C-02, C-05 | 2.75 nm at T0; about five-fold | 2.75 nm; 0.2 to 1.05 nm | read from Fig. 2d, 2f | yes |

Equilibrium constants are from recollection, so the chemistry rows check the arithmetic, not the constants.

## 3. Quotations

All 37 claim texts were matched mechanically: 35 exact, 2 as words only (A-01, C-04), both checked by hand and verbatim. Quotations inside the scrutiny blocks were not all matched one by one.

## 4. Consistency

No verdict, severity or confidence differed. `claims.json` was built from the registry and blocks. G-02, E-06 and G-03 listed a "Blocked by" claim although each also fails on its own evidence; the rubric reserves the field for claims that fail only for that reason, so it was cleared.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-02 | The text frames a hypothesis ("may give rise", p. 9) and the calculations support it | yes: the abstract asserts it and no measurement probes it | none | — |
| B-05 | The tenfold statement refers to low shear | yes: the sentence says "across the measured shear-rate range" | none; Major kept, the sentence must be narrowed | — |
| C-02 | Widening is counted from the first detectable change | yes: the gap is 2.75 nm at T0 | none | — |
| C-06 | Replicates are in movies S13–S20 | yes | none | — |
| D-02 | Split morphologies in other DI samples (fig. S7); the wording is only "consistent with" | partly | fig. S7 noted; kept, as the abstract's "reduced delamination" rests on it and the figure was not supplied | — |
| D-04 | Three methods give complementary information | yes | none | — |
| A-02 | Figs. S1 and S3 show the population | yes: not supplied | none | — |
| E-06 | Silicon nitride support, UV treatment and IRMS exclude artefacts | yes: origin of the carbon is the issue | none | — |
| F-02 | Low-loading result is stated as such on p. 9 | yes | none | — |
| F-03 | "Aqueous CO2" includes carbonic acid by convention | no | answered in the block | — |
| F-04 | Cells are illustrative | yes | none | — |
| F-05 | p. 9: at low loading bicarbonate solvation of Na outweighs screening | no | answered in the block and I-1; kept, the explanation is not analysed and B changes two ions | — |
| G-01, G-04 | p. 11 already calls dissolved gas dominant | yes: the abstract still names nanobubbles | none | — |
| G-03 | The claim is worded "can sustain" | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 used without its direction (viscosity rose) | Statements rewritten; status corrected | group_B, group_G, synthesis, citations | B-01, G-02, G-04 | no |
| 2 | Lower Ca-clay viscosity attributed to C-002 | Marked as recollection; status corrected | group_D, group_G, ref_16, citations | D-04, G-02 | no |
| 3 | DI/NB ratio range too narrow | 3–8 to 2–8 | group_B, synthesis | B-05 | no |
| 4 | Proton loading given for one cell size only | 2–7 mol/L | group_F, synthesis | F-04, G-02 | no |
| 5 | ΔΔV values placed at loadings 21–25 | 0.57 V at 9, 0.63 V at 21 | group_F | F-04 | no |
| 6 | 45 % read as an equilibrium result | Stated as the calcite supply ceiling | group_G, synthesis | G-02 | no |
| 7 | "The effects attributed to nanobubbles occur, more strongly, without them": the carbon excess does not, and the in situ pattern is not stronger | Narrowed | synthesis, group_G | G-01 | no |
| 8 | Authors' replies on F-03, F-05, D-02 not addressed | Added | group_D, group_F, synthesis | F-03, F-05, D-02 | no |
| 9 | "Blocked by" misused | Cleared | group_E, group_G | E-06, G-02, G-03 | no |

No severity changed. Final sweep: after corrections, a search of the phase files found no remaining use of a source for a statement marked as an error. `05_methods.md` cites C-002 and C-007 only for dependence on counterion and electrolyte or pH, which stands.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (paper ref. 24), only the statement that it could not be judged. Sources read as abstracts only (C-002, C-004 to C-008, C-010) limit the confidence of the statements attached to them.
