# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all nine entries matched in the record lookup (`verify_citations.py`). For C-006 the script could not compare the title (the Crossref title holds markup); the title of the copy read agrees. Statements were compared with the copies opened in Phase 4; for C-005 the published abstract was also opened (api.openalex.org record of the DOI).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Sinha et al., arXiv:2602.23675v1 | full_text | error | unsupported | The review said it reports no [IrH6]4- mode or anion; it discusses calculated Mg2IrH6 modes. B-03 and I-2 redone |
| C-007 | Dolui et al., PRL 132, 166001 (read as arXiv:2310.07562v2) | full_text | error | unsupported | Cited for a precursor-plus-hydrogen route; it proposes hydrogen removal from Mg2IrH7. F-02 patched, C-006 cited for insertion |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-009 (7 sources).

The paper's Refs. 36, 37 and 38 and the other background references are mentioned in the review only as the paper's references, some expressly as not opened. No finding rests on them, so they have no entry in the citations table. Form-factor coefficients used for one estimate in B-04 were taken from memory and are marked as such.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, reflection marks in Fig. 1(c) | 10.10°, 16.51° | 10.09°, 16.51° | 600 dpi render; x-axis major ticks 104.55 px per degree, 10° at pixel 1971.5 | yes |
| B-06, lattice constant from marks | a = 6.10 Å, V = 227.4 Å3 | 6.104 Å, 227.4 Å3 | d = 0.6199/(2 sin θ); a = d·√3 or d·√8 | yes |
| B-06, positions for a = 6.0697 Å | 10.15°, 16.61° | 10.149°, 16.609° | same relation inverted | yes |
| B-06, observed peak positions | not at higher angle than the marks | 10.11°, 16.47° (±0.05°) | mid-points of the data flanks | wording corrected; conclusion holds |
| A-04, Fig. 1(b) | second peak 11.8°, fit and mark 12.05° | peak 11.82°, mark 12.04°, fitted curve 11.97° | same axis calibration | fit position corrected |
| A-04, I-1, two lattice constants | 5.91 and 6.02 Å | 5.91, 6.02 Å | from (111)/(220) marks and observed (200) | yes |
| B-02, volume excess | 2.4 Å3 per f.u.; 3.4 with the marks | 2.40; 3.35 | (223.61 − 214.03)/4; (227.4 − 214.03)/4 | yes |
| B-02 (iii), ambient baseline | whole difference from bulk moduli | fitted V0 values differ by 1.09 Å3 per f.u. | (285.02 − 280.66)/4; (285.02 − 284.52)/4 = 0.13 | no; corrected |
| B-05, quoted H6 fit at 38.97 GPa | 222.6 Å3 | 222.63 Å3 | second-order Birch-Murnaghan, V0 285.02, B0 96.13 | yes |
| C-03 | 8.16 T; slope −0.65 T/K; about 10 T | 8.16; −0.648; 10.2 | 0.69 × 0.657 × 18; linear fit; (1−t²)/(1+t²) fit | yes |
| C-04 | 6.35–6.89 nm | 6.35–6.88 nm | √(2.067e-15 / (2π × 8.16 or 6.94)) | yes |
| B-04, (200)/(220) intensity | about 0.15 | 0.15 | Phase 3 script rerun (coefficients from memory) | yes |
| B-04, (111)/(220) against untextured | factor of about three | about 2.5 to 3.5 | calculated 1.07; observed about 0.3 to 0.4 | wording changed to two to three |
| E-03 | H-H 0.339a = 2.06 Å | 2.060 Å | x = 1.5781/6.0697 = 0.2600; (0.5 − x)√2 a | yes |

The Fig. 4(a) and 4(b) values behind C-07 and C-08 (29 K onset, near zero at about 2 K, 24 and 25 K near 30 GPa) and Fig. 3(b) (only the 0 T curve reaches zero) were checked against the page images and agree. `figures/fig1bc.png` shows what its caption says.

## 3. Quotations

All 39 claim texts were matched against the paper's text by `build_claims.py`: 39 exact against the layout extraction (38 against the plain extraction, where F-02 is broken by the page layout). The short quotations from the paper inside the findings behind Major ratings were read against the text of pp. 7-19 and agree.

## 4. Consistency

Before the changes below, `build_claims.py` reported no problem against the registry and blocks. `claims.json` was rebuilt from the blocks. The synthesis table was updated for the two confidence changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Volume, Raman and metallicity together point to Mg2RhH6 | yes (B-01, B-02, B-03) | none | — |
| B-02 | The claim is hedged ("may have been synthesized") and p. 13 says H content is hard to determine | in part; the abstract and conclusion drop the hedge, so the cap for stated limitations does not apply | baseline argument (iii) corrected; Major kept | — |
| B-03 | 423 cm-1 matches the lower calculated T2g within theory error, at another pressure and metal | no | answered with evidence; confidence High → Medium, since experts might weigh the mismatch differently | — |
| C-07 | Zero resistance and field suppression are shown for Sample 4 | yes: they are for the 18 K state (Fig. 3) | none | — |
| C-08 | Fig. S6 and Table SI, not supplied, may show the 30 GPa transition fully | in part | confidence Medium → Low, because the deciding curves were not seen | — |
| C-09 | Nine samples, zero resistance and field response; XRD under like conditions | yes (B-01, P-16) | none | — |
| D-04 | Figs. S7 and S8 show the reversion | yes: the main text describes structure only after full release (p. 17) | none | — |
| D-05 | Calculated formation enthalpy and phonons above 30 GPa support it (Fig. S9) | yes; "not stated" narrowed to the main text | none | — |
| E-01 | Full RhH6 octahedra need the added hydrogen | yes: pp. 11 and 14 describe octahedra with one vacancy on compression alone | none; Major kept, as the abstract keeps the trigger statement | — |
| E-02 | Calculations (Ref. 24) put antibonding states at the Fermi level | yes | none | — |
| F-01 | The priority is meant among hydrides | yes; the sentence does not say so (Abstract) | none | — |

No severity changed. No verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 32 said to report no [IrH6]4- mode or anion | It gives calculated Mg2IrH6 T2g modes near 310 and 940 cm-1; text and summary rewritten, confidence now Medium | group_B, synthesis, ref_32, citations, claims | B-03 | no |
| 2 | Ref. 27 cited for a hydrogen-insertion route | Ref. 31 cited for insertion, Ref. 27 for removal; basis changed | group_F, ref_31, citations, claims | F-02 | no |
| 3 | Ambient-pressure volume difference attributed wholly to bulk moduli | Fitted V0 values differ by 1.1 Å3 per f.u. | group_B | B-02 | no |
| 4 | Fitted (200) curve placed at 12.05° | Curve 11.97°, mark 12.04° | group_A | A-04 | no |
| 5 | Observed Fig. 1(c) peaks described as not above the marks | Positions given: they agree with the marks | group_B | B-06 | no |
| 6 | Intensity ratio mismatch overstated; coefficient source not flagged | Two to three; from memory | group_B | B-04 | no |
| 7 | Refs. 24 and 26 said to support their use | Refs. 24 and 25 put the Rh compound on the hull, against the paper's metastability citation | synthesis, ref_24 | none | no |
| 8 | F-03 rested on the preprint alone | Published abstract added (stable above 98 GPa, about 185 K) | group_F, synthesis, ref_19, citations, claims | F-03 | no |
| 9 | Confidence of the 30 GPa finding too high for unseen curves | Medium → Low | group_C, synthesis, claims | C-08 | no |
| 10 | C-10 implied the Raman sample was known; D-05 said reference phases are not stated anywhere | Wording narrowed | group_C, group_D | C-10, D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.

Not checked: the supplementary material (not available) and the full text of the published versions of the paper and of the sources read as preprints.
