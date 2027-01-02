# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Higo et al., Nature (2022), ref. 18 | metadata | could not open | none | kept as unverified; G-05 (Minor, Low) says its content is unread |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). All 9 records matched the registry lookup (`verify_citations.py`); the three titles it could not match contain markup and agree by hand. Each quotation of C-001 to C-008 was matched mechanically against the downloaded arXiv text. Passages behind Major findings were reread: Gas et al. (x = 0.10 transition near 150 K, x = 0.17 none, x = 0.12 borderline, no evidence of phase coexistence), Stephen et al. (the Mn3Sn/Bi85Sb15 passage) and Van Haren and Lederman (no freeze-out statement found).

Refs. 15, 35, 37 and 38 are named in the review only as not opened. No statement of the review rests on them, so they have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, Fig. 2d scale factors | 0.67 (FM), 1.2 (WSM) | 0.67-0.68; 1.1-1.2 | 400 dpi crop: FM faint ±1.35 against ±2.0; WSM faint +1.08/-1.0 against +0.90/-0.87. The drawn sum equals the faint curves (+0.38, -0.27 at ±1 T) | yes |
| E-03, unscaled sum at ±1 T | +1.14/-1.10; measured +0.2/-0.4 | +1.13/-1.10; +0.2/-0.4 | 2.0 - 0.87; -2.0 + 0.90; Fig. 2c crop | yes |
| F-06, -C/B (WSM) | 0.60, 0.75, 0.87, 0.98, 1.02, 1.11 T | same | 2.58/4.29, 3.35/4.46, 4.00/4.58, 3.52/3.61, 3.42/3.35, 3.24/2.92, read from Fig. S8b,c at 300 dpi | yes |
| F-06, -C/B (FM) | 0.02 to 0.27 T | same | 0.15/8.26 ... 1.25/4.58 | yes |
| F-04, FM amplitude | six values; residuals up to 0.017 Ω | same | Fig. S8a; least-squares line, maximum residual 0.0173 Ω, R² 0.85 | yes |
| H-01, negative term | about 1.0 µΩ·cm | 1.02 | model peak of the two tanh terms 0.222 Ω; 2.1/0.222 × 0.107 | yes |
| H-01, e²/h estimate | 1.9 e²/h at an assumed 80 nm | 1.89 at 80 nm; 2.69 at 95 nm | σxy = 0.107 × G², G = t/ρxx, ρxx = 306 µΩ·cm; e²/h = 3.87×10⁻⁵ S. The conversion 2.1 µΩ·cm / 0.22 Ω itself implies t ≈ 95 nm | arithmetic yes; thickness choice corrected |
| F-07, crossing | 0.064/0.077 at 50 K, 0.085/0.050 at 5 K | same | Fig. S8a | yes |
| F-08, resistivity change | about 5% | 4.7% | (3.058 - 2.914)/3.058, Fig. S9a,b | yes |
| Fig. 3b dimple | Hu ≈ -0.17 T | same | 300 dpi crop | yes |

## 3. Quotations

`build_claims.py` matched all 38 claim texts: 33 exactly, 5 as words only (B-01, C-03, F-05, G-04, H-03). Those five were compared by hand with the layout text; each is verbatim apart from reference numbers, line breaks and page numbers. None was mislocated.

## 4. Consistency

Before the corrections no claim differed between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt from the blocks afterwards and the synthesis table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| H-01 | FORC shows two AHE, and metal caps and the WSM stack give no horns | yes (D-04, D-05, E-02) | none; no narrower form of the attribution is shown, so Critical stays | — |
| H-02 | The negative component resembles the WSM loop | yes | none | — |
| H-03, D-04 | Strong-SOC metal caps show no horns | yes, Topic 2 | none | — |
| D-05 | The same overlayer on a WSM film gives no horns | yes (films differ) | none | — |
| H-04 | Ref. 42 allows two Dirac points | yes | none | — |
| C-01 | Net AHE sign is reversed, so Weyl conduction is practically gone | yes | none (headline rule) | — |
| C-03 | The text says "apparent effect" | yes | none; the Conclusion states the mechanism as fact | — |
| F-02, G-04 | Exchange bias shows an AFM phase at low temperature | yes | none | — |
| F-03 | x ≈ 0.1 is given for the WSM samples; the FM films may hold more Mn | yes | confidence lowered to Medium | — |
| F-08 | Fig. S8 caption attributes the upturn to freeze-out | yes | none; the caption repeats the claim | — |
| A-04 | Conclusions speak of defects and impurities, not fluorine | no | severity lowered, Major to Minor | Abstract ("defects and impurities") and Conclusion, p. 13 ("defect dopant-added"): both stand with an unidentified impurity |
| E-03 | The paper claims qualitative similarity and weights are natural for parallel channels | partly | severity lowered, Major to Minor | p. 8 "This sum qualitatively recreates" and Fig. 2 caption: the qualitative two-component recreation stands, since an unweighted sum still has a hump |
| F-04 | The Fig. S8 caption says "mostly linear" | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. S8 caption, p. 24: the limitation is stated there; the contrast with the non-monotonic negative channel (Fig. S8a) stands |
| F-06 | "Coercivity" is in quotation marks and means parameter C | no | severity Major to Minor; confidence Medium; verdict kept, as C is offered as the analogue of coercivity | Fig. S8 caption, p. 24, closing sentence: non-linearity of the negative channel stands through its amplitude (Fig. S8a) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity above the rubric's tests | A-04 Major to Minor | group_A, synthesis, claims.json | A-04 | no |
| 2 | Severity above the rubric's tests | E-03 Major to Minor | group_E, synthesis, claims.json | E-03 | no |
| 3 | A caption-stated limitation rated Major | F-04 Partially Supported, Minor, Medium | group_F, synthesis, claims.json | F-04 | yes |
| 4 | Severity above the rubric's tests | F-06 Minor, confidence Medium | group_F, synthesis, claims.json | F-06 | no |
| 5 | Confidence High although x of the FM films is not stated | F-03 confidence Medium | group_F, synthesis, claims.json | F-03 | no |
| 6 | Estimate assumed 80 nm although the conversion used implies about 95 nm | 2.7 e²/h at 95 nm given beside 1.9 at 80 nm | group_H, synthesis | H-01 | no |
| 7 | H-05 said ref. 26 does not describe growth; it says the stack was grown in situ by sputtering | sentence corrected | group_H | H-05 | no |
| 8 | Summary counted four disagreeing statements; synthesis listed E-03, F-04, F-06 as Major | three; moved to Minor points, issues renumbered | synthesis | E-03, F-04, F-06 | — |

The registry and `05_methods.md` hold no verdicts or severities that these changes touch.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. 18 (C-009), on which only the note in G-05 that its content was not read depends.
