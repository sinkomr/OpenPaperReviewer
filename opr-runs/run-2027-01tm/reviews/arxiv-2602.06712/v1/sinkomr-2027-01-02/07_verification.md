# Verification log

Done in a fresh context: yes
Web access: yes

Scripts: `verify_citations.py` on `citations.json` gave 11 matches of 11 records. `build_claims.py --paper plain.txt --write` gave 59 claims and no problems.

## 1. Sources

No source was in error or could not be opened among those a finding rests on.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Lee and Ramakrishnan 1985 | metadata | could not open (not attempted beyond the record) | — | stays unverified; F-07 says "by their records" |
| C-011 | Kondo 1964 | metadata | could not open (not attempted beyond the record) | — | stays unverified; as above |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). C-001 to C-006, C-008 and C-009 were checked against the arXiv copies read in the run, C-007 against the OpenAlex abstract. C-003 is internally mixed on the sign of the CoGe susceptibility, which the review now says. The C-008 quotation was only the paper's title and was replaced by a sentence from its abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06 | shortest Rh-Ge 1.74 Å; 2.47 Å for literature u | 1.74; 2.46-2.47 | P2₁3 4a orbits, a = 4.859 Å, periodic images | yes |
| B-10 | theory 0.42 S cm⁻¹ K^-1/2 | 0.42 | (e²/4π²ħ)(1.3/√2)(4/3)√(k_B/ħD), D = 4.3×10⁻³ m²/s | yes |
| B-10 | k_F, τ, k_F l | 2.2×10⁹, 2.0×10⁻¹³, 112 | (3π²n)^1/3; μm/e | yes |
| B-10 | observed slope about 280 (±30 %); ratio about 600 | about 265; 570-670 | inset fit line (1.4, 20.38) to (6, 21.6) mΩ⁻¹ cm⁻¹, read at 400 dpi | yes |
| B-09 | orbital MR about 2.5 % at 2 K | 2.5 | 2.7×(359/373)² | yes |
| C-07 | 0.075 % | 0.075 % | 0.0014/(3.87²/8) | yes |
| E-01 | jump about 0.06 mJ mol⁻¹ K⁻² | 0.064 | 0.16×0.40 | yes |
| E-03 | Θ_D 359 K, ±13 K | 359, ±13 | (12π⁴×16.63/(5×8.4×10⁻⁵))^1/3; (1/3)(9/84) | yes |
| B-07 | full shielding −1.4 emu mol⁻¹ Oe⁻¹ | −1.38 | 17.3/4π | yes |
| D-08 | adding holes raises n_a | same sign | derivative of two-band low-field R_H; μB ≤ 0.05 above 160 K | yes |
| F-01 (added here) | γ_free 0.21, 0.17 | 0.21, 0.17 | (π²/3)k²(3n/2E_F) per mole | new |

## 3. Quotations

All 59 claim texts were matched mechanically: 52 exact, 3 as words only, 4 not found. The 3 (D-04, D-09, F-03) and the 4 (B-11, E-02, F-05, F-11) were checked by hand against the layout text or page renders and are verbatim apart from line breaks, superscripts and table layout. The source quotations behind the Major findings and the Contradicted verdicts were found in the copies read.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below; after them `claims.json` was rebuilt and the table updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | RhGe is good (RRR 27, sharp Laue); the CoGe Co excess is stated on p. 5 | yes, block and I-4 | none; the abstract and conclusion (p. 2, p. 13) ignore the stated limitation | — |
| A-06 | A typing error; the B20 identification and lattice parameter stand and nothing else uses u | partly | severity lowered, Major to Minor | p. 5 and Fig. 1b (lattice parameter, indexed B20 peaks); p. 13 conclusions use no atomic position, so each stands once u is corrected |
| B-05 | The text says "consistent with Fermi-liquid behavior" and states both windows (p. 6-7) | yes | none; the abstract says "characteristic Fermi-liquid scaling at low temperatures", which those windows do not show | — |
| B-09 | WL and Kondo both give negative MR, and the MR is positive | partly: the block still listed WL as a live alternative although the review's own size estimate makes it negligible | answered with evidence; block and synthesis now say Kondo is the exclusion that fails | — |
| B-10 | "suggest" is hedged, and some interaction correction exists in any disordered metal; the abstract does not claim it | yes for size | none; the paper offers it as the explanation of the upturn, which is several hundred times too large for it. Kept Major as the paper's only mechanism for a main transport feature (a judgement: it is absent from the abstract and conclusion) | — |
| C-01, F-03 | "Paramagnetic" means not magnetically ordered; a holder or core diamagnetism hides a Pauli term | partly | answered in block and I-1: the non-ordering reading holds, but the abstract says magnetization confirms paramagnetism | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 severity did not meet the Major test | Minor; moved from Major problems to section 4, later items renumbered | group_A, synthesis, claims.json | A-06 | severity only |
| 2 | C-04 Contradicted at High confidence, although the source's body calls the measured signal paramagnetic | Partially Supported, Medium; source described as mixed everywhere | group_C, group_F (F-07), ref_42, synthesis, citations.json, claims.json | C-04, C-01, F-07 | yes |
| 3 | D-04 did not check the comparison with [42], whose CoGe MR is under 0.1 % | Partially Supported, Minor, Medium | group_D, ref_42, methods, synthesis, citations.json, claims.json | D-04 | yes |
| 4 | CoSi CVT MR range given as −1.4 to 35 %; the source table has −4 % | corrected | group_D, ref_44 | D-04 | no |
| 5 | B-09 alternative (WL) inconsistent with B-10 estimate | rewritten | group_B, synthesis | B-09 | no |
| 6 | F-01 "weak correlations" Supported with no answer to the objection raised in E-06 | added a free-electron γ estimate (1.9 and 1.4 times) | group_F | F-01 | no |
| 7 | F-02 said the CoGe part was unchecked though an opened source covers it | C-003 added as basis | group_F, citations.json | F-02 | no |
| 8 | C-008 quotation was a title | replaced | citations.json, ref_19 | F-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011 (bibliographic records only) support only F-07's statement that the entries cited for CoGe paramagnetism are reviews on disordered electrons and on the Kondo effect.
