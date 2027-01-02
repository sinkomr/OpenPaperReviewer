# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 16 of 16 records match; the titles the script could not match contain markup or a shortened form and agree on reading. Every outside source found in phases 1–6 has an entry.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Kimura et al. 2016, LaRhSi3 | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-014 and C-016 (15 sources).

How checked: C-004 and C-005, first read through a web-fetch helper, were fetched again from PMC and their quotations matched in the page text. C-001 and C-002 were re-read as OpenAlex abstracts. The other quotations were matched in the arXiv texts downloaded earlier (C-008 and C-016 by hand, across line breaks).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | Ge/Rh 3.28, Ge/Ir 4.99 | 3.28, 4.99 | 76.63/23.37; 83.31/16.69 (read on Fig. S1) | yes |
| A-04 | Ir–Ge 1.49 Å, Ge–Ge 2.05 Å | 1.494, 2.046 | P3121 orbit of Table I coordinates | yes |
| A-04 | with RhGe4-like Ge(3): 2.50–2.51 Å | 2.499, 2.512 | same | yes |
| A-05, A-12 | 2.57 Å; 2.56 Å, no pair near 2.43 | 2.570; 2.557 (Si1–Si3 2.78) | same | yes |
| C-07 | larger gap 1.85 kBTc "by the paper's table" | arithmetic right, but the table entry is wrong | ρs integrated with the paper's Δ(T): rms from the s+p curve 0.123 (0.175 meV) vs 0.007 (2.85 kBTc); a free two-gap search on a proxy curve gives 1.3, 2.9, weight 0.26 | no: corrected |
| C-06 (added) | two-gap s misfit at 0.2–0.3 K about 0.01 | 0.008–0.010 | ρs model against Δλ ∝ T^2.3 (3 nm at 0.3 K), λ = 237 nm; matches the Fig. 5d inset by eye | yes |
| D-03 | 0.12, 0.46, 0.58 eV; A near 0.02 eV | same | read on Fig. 6b | yes |
| B-05 | 1600 Oe vs about 150 Oe; 2 and 12 µΩ cm | same | read on Figs. 3a, 3d, S4b | yes |
| B-07 | ΘD 292.3, 357.8 K | 292.3, 357.9 | (12π⁴·5R/5β)^(1/3) | yes |
| B-08 | λ 0.40–0.69 (RhGe4) | 0.396–0.689 | McMillan, μ* 0.05–0.2 | yes |
| 05, Topic 1 | RhGe4 Z should be 3 | 3 | 3 × 393.47/(259.15 × 0.6022) = 7.56 g/cm³ | yes |

## 3. Quotations

All 35 claim texts were matched against the paper: 31 exactly, 3 ignoring numbers and symbols (A-12, C-01, D-02), 1 not found (C-03, broken by symbols in extraction). C-01 and C-03, which carry Major findings, and the numbers in A-12 and D-02 were compared by hand and agree. Other quoted paper phrases used in Major and Critical findings were read in the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the corrections; the synthesis table was updated to match. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Both probes give IrGe4 more p weight; dHvA shows ASOC splitting | partly | answered with evidence; Critical kept | — |
| C-06 | Two-gap s fails at low T (p. 18, Fig. 5d inset) | no | answered with evidence; Critical kept | — |
| C-01 | s+p has the highest R² for IrGe4 | yes | none; RhGe4 s+p note added | — |
| C-03 | The g-vector is declared a qualitative model (SI p. 40) | no | answered; Major kept, since p. 18 drops the caveat | — |
| C-08 | Discrepancy is stated and explained (p. 20) | partly | answered with evidence | — |
| A-03, A-10 | Isostructural compounds; XRD plus STEM | yes: IrSi4 has powder data only | none | — |
| A-07 | The sentence concerns nanocrystals | no | answered; kept | — |
| A-08 | STEM and Flack agree; hand of other grains affects no conclusion | no | severity lowered to Minor | p. 10, Fig. 2; Table S1 (Flack 0.044(16)): both give P3121 for the material examined |
| A-11, D-06 | STEM avoids the powder ambiguity | yes | IrSi4 point added to A-11 | — |
| B-06 | Only a hedged suggestion | no | severity lowered to Minor | p. 13 "may be involved"; absent from Abstract and Conclusions, which stand without it |
| D-03 | A Kramers point sits at EF; SOC is included | partly | answered; block reworded; Major kept for IrSi4-only support | — |
| D-05 | IrSi4 expands the family; Table S7 cites earlier work | no | answered; confidence lowered to Medium, Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 judged the text wrong; the Table S6 entry is the error | Contradicted/Minor to Supported; table misprint kept as a minor point | group_C, synthesis | C-07 | yes |
| 2 | A-08 rated Major though no conclusion depends on it | Minor | group_A, synthesis | A-08 | severity only |
| 3 | B-06 rated Major though hedged and not carried to conclusions | Minor; moved from main problems to minor points (old I-7 is now I-6) | group_B, synthesis | B-06 | severity only |
| 4 | D-05 block said Nakamura is not cited for the superconductivity; Table S7 cites it | Reworded; confidence Medium | group_D, synthesis | D-05 | no |
| 5 | "robust against the SOC is untested" was too strong | Reworded: exists with SOC; germanides not shown | group_D, synthesis | D-03 | no |
| 6 | Said the discussion speaks of point nodes for the two-band model; that remark concerns the p-wave model | Removed | group_C, synthesis | C-03 | no |
| 7 | Low-temperature two-gap misfit not addressed | Added | group_C, synthesis | C-06 | no |
| 8 | Unexplained statement that P3221 operations also give 1.49 Å | Removed | group_A | A-04 | no |
| 9 | Page-10 claim paraphrased without "nanocrystals" and "alone" | Restored | synthesis, group_A | A-07 | no |
| 10 | C-001 quotation did not show the superconductivity that D-05 rests on | Quotation replaced; notes on C-001, C-002, C-004, C-005, C-008 updated | citations.json | D-05 | no |
| 11 | Limits section was unclear on verification status | Reworded | synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (LaRhSi3), only the remark in B-05 that the paper cites it for a similar feature; no verdict rests on it. C-001 and C-002 are confirmed from abstracts only.
