# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error or impossible to open among C-001 to C-009. C-010 to C-018 are the paper's own references that the scrutiny names without relying on; they were not opened and were added to the table as unverified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010, C-011 | [55], [64] | metadata | could not open (not attempted) | — | kept, unverified |
| C-012 to C-018 | [60], [58], [61], [40], [81-83] | none | could not open (not attempted) | — | kept, unverified |

Valid: C-001 to C-009 (9 sources). Records of all nine match (`verify_citations.py`). C-002 and C-005 were re-read in the downloaded text; C-003 was re-read through a page fetcher (Table 1); the abstracts of C-007, C-008 and C-009 were fetched again from OpenAlex. C-001 Table 1 was checked in the text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 shear ratios | 1.227, 1.323, 1.357; 0.83, 1.00, 1.11 | 1.230, 1.319, 1.358; 0.84, 1.00, 1.11 | means of the Fig. 3d points divided by N=2 | yes, within reading error |
| A-02 8L/9L split | 0.4 % | 0.41 % | Eq. 2, 25.34 and 25.44 cm-1 | yes |
| A-03 slope | 1.09 nm per layer | 1.087 | linear fit to the eight heights | yes |
| A-03 layer count for 9.47 nm | 13-14 | 12.5-14.6 | (9.47 − 0 to 0.7)/(0.647 to 0.70) | range corrected |
| B-03 DFT sums | 312, 387, 425, 532, 570; misses 5-19 | same | 172+140, 247+140, 285+140, 247+285, 2×285 | yes |
| C-02 A1g steps | 0.02-0.3 cm-1 beyond 3L | 0.02-0.27 | Fig. 3b Stokes points | yes |
| C-05 Ks | 2.88, 2.99, 2.94; line 2.94 (e19) | 2.883, 2.994, 2.938; 2.938 | least squares of Eq. 2, µ = 5.0e-6 | yes |
| C-05 µ | 5.03e-6 | 5.03e-6 | 0.58×4.4 + 0.42×5.9 | yes |
| D-05 residuals | −2, +23, +15, +6, +9, +4, −1, −2 meV | same | E − (1.203 + 1.028/N²) | yes |
| D-06 µ⊥ | 0.75, 0.61, 0.58, 0.88, 0.32 | 0.747, 0.607, 0.578, 0.874, 0.317 | α = π²ħ²/(2µa²) on refits | yes |
| D-07 E0 | 1.210 (fit), 1.209 (curve) | 1.2095, 1.2089 | refit; 1.225 − 1.028/64 | yes |

The Fig. 3 points were compared by eye with the figure; the Fig. 4a inset values were not re-digitised (the refit reproduces the paper's α).

## 3. Quotations

All 38 claim texts were matched against the paper's text: 32 exactly, 1 on words only (A-02), 5 not matched (B-05, C-04, E-03, F-03, F-05). Those five were checked by hand and are verbatim; the misses come from hyphenation, a caption splitting a sentence, and symbols. Locations were checked page by page: eleven claim locations (B-06, B-07, C-06, C-07, D-02, D-03, D-04, E-06, F-01, F-02, F-05) and the Eq. 3 page in D-05 were wrong by one and were corrected.

## 4. Consistency

`build_claims.py` found no difference in verdict, severity or confidence between blocks, synthesis and `claims.json` before the changes. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Flakes were assigned by PL and Raman; all N lie on the shear fit | yes | none | — |
| A-03 | SI notes a noisy AFM and contamination | noise does not explain a slope; yes | none | — |
| B-01 | Weak features are clearer in thinner flakes (p. 3) | partly | block rewritten: rests on the invisible 551 label, marginal features and one mislabel | — |
| B-02 | The line is a real multilayer mode: Ref. [21] shows a narrow one near 308 cm-1 in WSe2; the feature still counts among the thirteen | no | alternative added; severity Major to Minor; verdict kept (width against E1g+LA) | Fig. 2: the line is in the 3L-9L traces and stays a feature whatever its label; pp. 4-5 and Fig. 3: the thickness analysis uses only A1g and the shear mode. A relabelling leaves every conclusion standing; the count is judged under B-01 |
| B-03 | Combination inputs taken at M or K | yes | added that the printed energies alone give 10 cm-1 | — |
| B-04 | Second-order labels follow earlier reports (p. 4) | yes | none | — |
| C-02 | The paper states saturation (p. 4) and also uses the shear mode | yes; the reliability claim ignores the saturation | none | — |
| C-05 | A weighted fit could give 2.996 | yes: the paper's own drawn line is 2.94 | none | — |
| D-05 | p. 6 calls the model simple | partly | severity kept (headline); confidence High to Medium, since "quantitatively" is a judgement | — |
| D-06 | µ⊥ is defined within a simple model (p. 6) | yes | none | — |
| F-01 | Numbers come from [63] under a swapped reference number; alloy data are unaffected | partly | evidence added (bulk A fits match); severity kept: the p. 7 parent comparison needs sourced monolayer values it lacks, though no abstract or summary claim depends on it | — |
| F-03 | The abstract claim is about fingerprints, shown for this alloy | yes: the wording covers MoxW1−xSe2 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 omitted that a narrow multilayer-only mode near 308 cm-1 is reported for WSe2 by the paper's Ref. [21]; "instrumental line" was offered as the lead explanation; line width stated as 1 cm-1 or less, which the figure cannot show | alternative and source added, width stated as at most about 3 cm-1, severity Minor | group_B, synthesis, methods, citations | B-02 | no; severity Major to Minor |
| 2 | B-01 rested on the 317 line not being credible | rewritten around the 551 label and marginal features; I-4 rewritten | group_B, synthesis | B-01 | no |
| 3 | F-01 did not say that the Table I A values equal bulk fits in [63]; did not note the missing D transition | added | group_F, ref_62, ref_63, synthesis, citations | F-01 | no |
| 4 | D-05 confidence High for a judgement call | Medium | group_D, synthesis | D-05 | no |
| 5 | A-03 layer-count range | 12.5-14.6 | group_A | A-03 | no |
| 6 | Page locations off by one | corrected | registry, group_B, C, D, F, ref_23, ref_56 | listed in section 3 | no |
| 7 | Outside sources named in scrutiny lacked table entries | C-010 to C-018 added as unverified | citations, synthesis | A-03, C-05, D-03, D-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [55] (areal densities used in the C-05 recomputation, which takes the paper's values as given); [60] (model attribution, D-05); [58], [61] (noted as not opened, D-03); [40], [81-83] (monolayer AFM heights, A-03, not relied on); [64] (layer thickness, background). No verdict rests on any of them.
