# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; sources were re-read from the copies saved in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Cavallin et al., Surf. Sci. 646, 72 (2016) | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). All seven records matched in `verify_citations.py`. The quotations of C-001, C-002, C-006 and C-007 were matched mechanically and those of C-003 and C-004 by hand. For C-002, C-001 and C-006 the passages the findings rest on were read again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | 0.23 µm/V (µ 0.45, r 1 µm) | 0.23 | 0.45² × 0.2 × 9.11e-31 / (1.60e-19 × 1e-6) = 2.3e-7 m/V | yes |
| E-01 | 1.2e-3 µm/V (r 0.2 mm) | 1.15e-3 | as above / 200 | yes |
| E-01 | r below 0.1 nm for 1e4 µm/V | 0.023 nm | 2.3e-13 / 1e-2 | yes |
| C-004 | DC/2ω 5.8, 2.5, 4.5 | 5.8, 2.5, 4.5 | 13.9/2.4, 12.7/5.1, 6.3/1.41 | yes |
| C-07, I-2 | thermovoltage 2 to 30 µV, the size of DC and 2ω | 1 to 4 µV for a density consistent with σ | n ≥ σ/(eµ) = 2.9e5/(1.6e-19 × 0.45) = 4e24 m^-3; S/T 0.4 to 0.8; × 30 K × 0.15 K (× 0.62 at 59 mA) | no: corrected |
| D-06 | yxx reconstruction 1.25e3; printed formula 9.4e5 | 1.1e3; 8.2e5 | U_xx at 60 mA is 0.319 mV, not the 56 mA value 0.298 mV | no: corrected |
| D-01 | L_y 2.7 mm, L_x 1.7 mm | 2.70, 1.72 | 7.5e-3 × (0.93e-3)²/2.4e-6; 3.3e-3 × (0.298e-3)²/0.17e-6 | yes |
| D-02 | ratios 1.9e7, 1.3e7, 3e6 | 1.95e7, 1.27e7, 3.1e6 | over 0.75e-3 µm/V | yes |
| C-06 | efficiency about 1e-4 | 1.1e-4 | R 15.8 mΩ; 27 µW in; V²/4R 3.1 nW out | yes |
| E-06 | fit gives 0.7e3, 5.0e3; 10 and 30 K "well above" | 0.71-0.77, 5.1-5.6 | 0.107σ² - 0.065σ; 0.96σ² - σ at σ = 2.9 and 3.0 | partly: 30 K margin is small; restated |
| E-06 | yxx misfit up to 0.08e3 (25 %) | 0.07e3 (20-35 %) | fit minus points at σ 1.41, 2.23 | no: corrected |
| E-01 | arcs' curvature "a thousand times tighter than any length here" | not so for the 0.1-0.2 mm scales | µm radii against 0.2 mm to 3 mm | no: corrected |
| A-04 | orientation spread 0.9°, constant \|Q\| | 0.85°, 7.521 and 7.517 nm^-1 | streak end points read from Fig. 1f | yes |

## 3. Quotations

All 38 claim texts were matched against `paper_raw.txt`: after the repairs 28 or more exact, the rest differing only in symbols or extraction. Checked by hand: C-05 (the superscript RDC had been dropped from the quotation; restored), D-04 (a page break and figure caption split "The maximum"; text verbatim) and D-08 (a table row; verbatim). Superscripts flattened by text extraction ("104", "103") were restored to 10⁴ and 10³ in D-01, D-04 and D-08. The words-only matches (A-01, A-02, A-03, A-05, B-02, C-01, C-06) differ in chemical subscripts, brackets and figure references.

## 4. Consistency

No differences among blocks, synthesis table and `claims.json` before the changes below; `claims.json` was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | meandering current paths give larger signals [C-002]; α ≠ -1; a more mobile slab | partly | answered with evidence in the block and I-1 | — |
| F-02 | cleavage is the strain engineering; a second sample with a different strain state | no | answered with evidence; verdict kept | — |
| A-04 | the dashed profile is not exactly a circle; symmetric reflection similar | yes: any radial spread is of order 0.2 % or less | none | — |
| A-06 | shifts far exceed the 0.079 % fit error; conversion is in Supplementary Note I.D | yes | none | — |
| C-04 | the sentence claims agreement in scaling, which is shown | no | verdict lowered to Partially Supported; severity stays Major | p. 5, "the rectified DC signal scales quadratically with the applied AC current", with Fig. 3: the scaling half stands |
| C-06 | "efficient" is qualitative; DC is shown | yes | none | — |
| C-07 | a metallic crystal has a small thermopower | no | estimate corrected; verdict and severity kept, as 1-4 µV is comparable to the 2ω signals | — |
| C-09 | several samples are reported similar in Supplementary Figs. 12 and 14 | no | severity lowered Major to Minor | p. 4, "Several samples subjected to different cleavage procedures were studied giving qualitatively similar results", and p. 9, second sample: nothing in the paper needs changing beyond stating the number and values |
| D-01, D-02 | geometry factors cannot remove a ratio of millions | yes: apparent ratios are granted in the narrower form | none | — |
| D-07 | same contact pair, so no scaling | yes | none | — |
| E-02 | the 1° orientation spread shows the planes are not flat | no | answered in the block; kept | — |
| E-05 | α is free in the bulk law | yes | none | — |
| E-06 | σ ∝ 1/T fails at low T, so 10 and 30 K are outside the law | no | answered: the paper states no such restriction (p. 6); numbers restated | — |
| F-03 | a threshold-free quadratic response also acts on weak signals | yes: no frequency or weak-signal data | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 judged a size agreement the sentence does not state in so many words | Partially Supported, Medium confidence; reply added | group_C.md, 06, claims.json | C-04 | Contradicted to Partially Supported |
| 2 | Thermovoltage range ignored the slab's own conductivity; "size of the DC signals" overstated | 1 to 4 µV; comparable to 2ω only | group_C.md, 06 | C-07, C-04 | no |
| 3 | Second sample with a different strain state not acknowledged in the strain findings | added | group_E.md, group_F.md, 06 | E-01, F-02 | no |
| 4 | "A thousand times tighter", "four to five orders" for the arc comparison | restated: about five orders, radii far smaller | group_E.md | E-01 | no |
| 5 | Reply from [C-002] (signals above its estimate) and the mobility objection unanswered | answered | group_E.md, 06 | E-01 | no |
| 6 | Fit comparison used one σ for 10 and 30 K, overstated the 30 K gap and the misfit; "no function of σ alone" too strong | restated | group_E.md, 06 | E-06 | no |
| 7 | D-06 reconstruction mixed currents | 1.1e3 and 8.2e5 | group_D.md | D-06 | no |
| 8 | C-09 rated Major for material the reviewer did not receive | Minor; I-6 moved to the minor points | group_C.md, 06 | C-09 | no (severity) |
| 9 | Quotations: dropped RDC superscript; flattened powers of ten | restored | 02, group_C.md, group_D.md | C-05, D-01, D-04, D-08 | no |
| 10 | E-02 reply from Fig. 1f not addressed | added | group_E.md | E-02 | no |

Final sweep: no source was found in error, so none needed removal.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Cavallin et al.), cited by the paper for the strain-free reflection position and prior multiple-cleavage reports (A-03 literature note, reference check). No verdict or severity depends on it.
