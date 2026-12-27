# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Xu, Miotkowski and Chen, Nat. Commun. 7, 11434 (2016) | full_text | error | other (recorded quotation not in the version read) | quotation replaced by a verbatim one; E-01 stands |
| C-008 to C-010, C-013, C-014 | paper's Refs. [9], [10], [11], [20], [26] | metadata | could not open (not opened) | none | listed as unverified |
| C-011, C-012 | paper's Refs. [17], [18] (books) | none | could not open (not opened) | none | listed as unverified |
| C-015 | paper's Ref. [27] (data set) | none | could not open | none | listed as unverified; E-06 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-007 (6 sources). Records: six matched by lookup in one pass; C-005 returned HTTP 429 and was found on retry. C-001 to C-004 and C-007 quotations matched the arXiv text mechanically; the C-005 quotation matched up to a mathematical symbol.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-2 | 12 eB/h = 2.18e11, eB/2h = 0.091e11 cm^-2 | 2.176, 0.0907 | eB/h = 0.75 x 2.418e14 m^-2 = 0.181e11 | yes |
| D-06, I-2 | 0.87 meV, half the level spacing | 0.87; spacing 1.74 | 0.0907/0.104; 0.181/0.104 | yes |
| D-07 | 0.21e11, 0.19e11; 43 mV, 1.63 V | 0.213, 0.193; 42.8 mV, 1.63 V | 0.10/0.47; 0.0907/0.47; 0.23/(0.5 x 1.86/0.173); 0.23/(0.5 x 1.86/6.6) | yes |
| C-07, I-1 | Coulomb scale 2.3 meV | 2.31 | l_B = 25.66/sqrt(0.75) = 29.6 nm; 1440/(21 x 29.6) | yes |
| A-04 | 0.041 against 0.02 | 0.041 | sqrt((0.57 x 0.03)^2 + (1.86 x 0.02)^2) | yes |
| A-02 | about 38 | 38.2 | 6.6/0.173 | yes |
| D-02 | 1.1 meV | 1.09 | 0.38/0.35 | yes |
| Topic 5 | 0.56 meV broadening | 0.56 | 0.75 x 0.75 | yes |
| C-02 | factor about 2.6 | 2.6 | 1/0.38 | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text: 33 exact. D-06 did not match because extraction of the angle brackets inserts a stray character; checked by hand at Sec. II.C, p.8, and verbatim. The short paper quotations in the synthesis ("structural inversion asymmetry", "only at odd-integer filling factors") are in the paper where stated.

## 4. Consistency

No difference in verdict, severity or confidence between scrutiny blocks, synthesis table and `claims.json` (rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | Figs. 3b, 3c and p.7 show weight on both surfaces, so the coupling is implicit; the field's role is stated | partly | block now credits p.7; "never names" reworded; Major kept: the abstract's mechanism must be narrowed | — |
| D-04 | The paper itself calls 12 eB/h and eB/2h the theoretical values, a consistency check | no | stated in the block; Major kept: the numbers are then used for u and isoparity (D-06, D-07) | — |
| D-05 | Intercepts agree with counting and one s serves all pairs, so the curve shape has almost no freedom | partly | answered in block and I-3: the shape follows for any coupling that resolves a pair; Major kept | — |
| D-06 | Eq. (8) is validated against k.p (Fig. 4b) and the determination is called indirect | yes: validated in energy only | none | — |
| D-07 | u is defined within the model, and device dependence of gate values is stated | yes | none; Major kept | — |
| D-08 | p.8 gives 1.0 meV for alpha from the density of states, so both numbers are one crossover | no | answered: the paper says that conversion cannot be directly compared (p.8); verdict and Major kept | — |
| D-09 | "Predicted" means described by a model checked against k.p | yes, D-05 and I-3 | none; follows D-05 | — |

Re-rated on the rubric's tests, no severity changed. No finding is Critical: narrower forms of the headline claims stand.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 quotation not in the source version read | replaced; status corrected | citations.json, 06_synthesis.md | E-01 | no |
| 2 | Sources the review mentions had no citation entry | C-008 to C-015 added as unverified | citations.json, 06_synthesis.md | B-06, B-07, C-02, E-06 | no |
| 3 | D-04, D-05, D-08, C-07 did not meet the authors' best reply | replies added | group_C.md, group_D.md, 06_synthesis.md, claims.json | D-04, D-05, D-08, C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: Refs. [9], [10] (B-06, identification of Volkov-Pankratov states; Confidence Low); [17], [18] (the 1 meV BIA scale quoted by the paper, C-02); [26] (the consistency B-07 claims with it); [11], [20] (no verdict rests on them); [27] (E-06). No Critical or Major finding rests on an unverified source.
