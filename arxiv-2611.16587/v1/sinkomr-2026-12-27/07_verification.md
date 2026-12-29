# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All sources cited in phases 1 to 6 have an entry in `citations.json` (C-001 to C-009). The record lookup matched all nine. For C-006 the lookup noted that the title in the entry lacked its subtitle; the subtitle was added.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | de Kruif et al. (1988), ref. 15 | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-008 | Bouanani et al. (2012), ref. 12 | metadata | could not open | none | stays unverified; B-08 rests on the paper itself |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009 (7 sources). The recorded quotations of C-001, C-002, C-004, C-005 and C-009 were matched against the downloaded texts (C-002's runs across a page header). For C-003 and C-006 the abstracts were fetched again from OpenAlex and read. The gel time taken from C-004 was checked on its Fig. 3a (about 6 × 10⁴ min at 0.1 M NaCl, volume fraction 0.14). C-005 concerns silica in DMF, as its note says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, Fig. 3d peaks and areas | 79.3, 120.9 Å; 0.916, 0.084 | 79.4, 120.9 Å; σ 12.8, 5.6 Å; 0.916, 0.084 | new two-Gaussian fit to the red curve from a 400 dpi render; rms 1 pixel | yes |
| D-05, volume fraction of large component | 0.23 | 0.233 | a2(R2³+3R2σ2²) / Σ a(R³+3Rσ²) | yes |
| D-05, 9:1 by volume as number fraction | 2.8% | 2.8% | (0.1/0.9)(70/110)³ = 0.0286; 0.0286/1.0286 | yes |
| D-05, number against volume reading (added) | not stated | rms 0.002 against 0.054 in log10 I | 405 points of the Fig. 3c fit curve; I = s Σ a∫(VΦ)²N dR + b, with a_k or a_k/V̄_k; s and b free | number weighting |
| D-02, D-05, rise in I(0) | 29% | 29% for 10%; 67% for 23% | ((1−φ)·70³+φ·110³)/70³ − 1 | yes |
| A-01, B-04, S(0) | 0.89, 0.67, 0.53 | 0.89, 0.67, 0.53 | Carnahan-Starling at η = 0.015, 0.05, 0.08; ratios 1.3 to 1.7 | yes |
| E-02, NP2 weight and g2−1 | 0.30; 0.197; weight near 0.75 | 0.30; 0.198; 0.74 | 133100/441800; (0.70×0.396+0.30×0.557)²; (0.515−0.396)/0.161 | yes |
| B-01, I-6, excess at q ≈ 0.02 | about 18% | 15 to 19% | re-digitised points of Fig. 2a | yes |
| D-01, D-03, radius offsets | 13%, 26%, 10% | 13%, 26%, 10% | 79/70, 139/110, 121/110 | yes |

The other values read from figures that a Critical or Major finding uses were compared by eye with the embedded images of Figs. 2, 3 and 4, and agree.

## 3. Quotations

All 32 claim texts were matched by script against `paper_raw.txt`. Two extraction artefacts were repaired from the rendered page: "10@C" to "10⁻²" (B-01) and "𝑅, =106.5" to "𝑅̄ =106.5" (A-02). After the repair, B-01 and B-05 are not found by the script and A-02, B-06, C-01 and D-05 match as words only. B-01, B-05, B-06, C-01 and D-05 were compared by hand with the layout text or page image and are verbatim and correctly located; A-02 differs from the extraction only in the overbar.

## 4. Consistency

No difference in verdict, severity or confidence was found between blocks and synthesis table before the corrections below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Critical) | The wording is hedged ("suggests", "can be interpreted"); Model 2 has the highest evidence; the mixture test validates the method | yes: all candidate models lack S(q), and the mixture uses other particles and no salt. The Discussion (p. 6) states salt-induced aggregation as demonstrated | none; no narrower form keeps aggregation | — |
| D-05 (Critical) | The fitted a_k are volume fractions, so 0.92:0.08 is 9:1 | partly: argued from the equations only | answered with evidence (Fig. 3c reconstruction); confidence raised from Medium to High | — |
| D-05 (Critical), severity | Radii are roughly right and a minority component is found, so the validation survives narrowed | yes: radii are judged in D-03 and detection in D-04. D-05 is judged on the ratio alone, for which no narrower form is consistent with the preparation | none | — |
| D-05 (Critical), composition | The sample may hold more large particles than stated (E-02) | no | answered in the block: the paper states 9:1, DLS would need about 40%, and Fig. 3b favours about 10% | — |
| A-01 | 1 vol% is dilute, with refs. 15 and 16 | yes | none | — |
| B-01 | "Overlap" is a visual statement about a log plot | yes: 15 to 19% exceeds the plotted errors | none | — |
| B-06 | The sentence says "may have" | yes: it rests on B-04 | none | — |
| C-02 | DLS shows slower decay at 100 mM | yes: screening alone can do this | none | — |
| D-01, D-03 | Nominal radii are approximate and the values are close | yes | none | — |
| D-04, G-01, G-02 | The mixture shows a low-q change and a second peak near the larger size | yes: kept as the narrower form | none | — |
| E-02 | Bias towards large particles is textbook physics | yes: the stated composition gives too little of it | none | — |
| F-01 (was Major) | "These features" follows sentences about I(q), which do agree; DLS agrees in direction | no | verdict lowered to Partially Supported; severity lowered to Minor | Discussion p. 7, the I(q) sentences before "These features", and Figs. 3e and 4a: the mixture is slower than NP1 in both. The size of the DLS gap stays as a Major finding in E-02, so no other conclusion changes |
| G-03 | SAS shows two populations where CONTIN shows one | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 left the weighting of the areas open to the reply that they are volume fractions | Added the Fig. 3c reconstruction, composition point and Fig. 3b cross-check; confidence High | group_D.md, 05_methods.md, 06_synthesis.md | D-05 | no |
| 2 | F-01 was Contradicted although its own strongest reading said part holds | Partially Supported, Minor; moved from I-5 to the minor points | group_F.md, 06_synthesis.md | F-01 | yes |
| 3 | Extraction artefacts in two claim texts | Restored 10⁻² and R̄ | 02_claims_registry.md, group_B.md | A-02, B-01 | no |
| 4 | C-006 title lacked its subtitle | Added | citations.json | A-01 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 15) and C-008 (ref. 12). The review says only that they could not be read; no verdict of Contradicted and no Critical severity rests on them.
