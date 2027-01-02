# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List of sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Liu et al. 2021 (arXiv:2004.07416v1) | full text (preprint) | error | unsupported | The review said the preprint had no pair-density-wave wording. It does ("pair density-wave (PDW)", split across a line). Patched, F-03 re-judged Supported; status corrected |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009 (8 sources).

Record lookup (`verify_citations.py`): 9 of 9 match on first author and year; the titles of C-001, C-007 and C-009 contain markup in the record and were compared by hand. Recorded quotations were matched against the downloaded texts: all found (C-008 after discounting the preprint's margin line numbers). Versions read are preprints or open copies, as noted in `citations.json`. The paper's refs [33] and [34], named without a statement attached to them, were removed from the E-07 block. The triage note that ref. [2] has a wrong year was mistaken as a cosmetic error (the volume cited is the 2017 one) and was dropped from the synthesis.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 | r = +0.26 (all), −0.75 (first 9), −0.36 detrended, +0.60 (last 11) | +0.24, −0.78, −0.38, +0.58 | independent pixel extraction from the embedded Fig. 3 image (pdfimages), Pearson r on 20 points | yes, within reading error |
| D-03 (window sensitivity) | not stated | −0.10 over first 11 points | same data | added to the block |
| D-05 | about 1.3 unit cells | 1.32 | 2.47 nm / 1.87 nm | yes |
| I-2, E-03 | traces coincide below ~100 and above ~175 cm⁻¹ | identical (≤1 px) below ~99 and above ~180 cm⁻¹ after a 172 px shift | colour-separated columns of the embedded Fig. 4 image, plus side-by-side view | yes; "175" changed to "180" |
| E-02 | 2.26 nm (Fig. 4b), 1.85 nm (Fig. 4d) | 2.25 nm, 1.85 nm | 2D Fourier peak of each embedded panel; bars 75 px = 3 nm and 79 px = 2 nm | yes |
| C-04, I-5 (now Minor) | Γ 20, 40, 80 µeV gives zero-bias/peak 0.17/1.44, 0.33/1.24, 0.57/1.10 | 0.17/1.44, 0.33/1.24, 0.57/1.10 | s-wave Dynes, Δ = 121 µeV, thermal smearing at 138 mK | yes |
| C-07 | 4.58; 1.7 to 4.1; mean 2.9 | 4.58; 1.74 to 4.05; 2.86 | 2Δ / (0.08617 µeV/mK × 613 mK) | yes |

Image checks without arithmetic: Fig. 2b (embedded image): P2 and P4 are clear on the grey and light-green curves, which the legend gives as 2L and 1L H-chain; B-02 stands. Fig. 4e: no 1-day trace is plotted although the caption names one.

## 3. Quotations

All 35 claim texts were matched with `build_claims.py --paper`: 31 exact, 1 by words only (B-05), 3 not found (A-01, E-01, F-03). The three are hyphenation at line ends in the text extraction ("van-derWaals", "largescale", "stripelike"); all are verbatim in the PDF.

## 4. Consistency

`claims.json` is built from the registry and the blocks; the Appendix A rows were updated from the same changes. No other differences found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | Maxima and minima coincide at about 1.3–2.2 nm; the first part may be disturbed (bright patch in Fig. 3d); the split point is post hoc | partly | kept Contradicted, Critical; confidence High → Medium; reply added | — |
| D-05 (Critical) | Gap varies on the lattice scale, and NbTe2 shows nothing similar | yes: one line of about 1.3 unit cells; control is another material | none | — |
| D-02 | Dip widths visibly change and error bars are small | yes: fit parameters unreported | none | — |
| D-04 | Fig. S7 may show the null | no | severity lowered Major → Minor | p. 9: the control is NbTe2, a different material, so it cannot test tip or setpoint effects on Nb2Pd3Te5; D-05 is assessed the same with or without it |
| C-02 | The text says bilayer wherever measured; a bilayer is atomically thin; monolayer superconductivity is never stated outright | no | verdict Partially Supported → Supported; severity Major → none; monolayer kept as a note | p. 8 ("acquired on bilayer"), Fig. 3 caption, p. 9: the conclusion on p. 12 says "atomically-thin", which the bilayer data meet |
| C-04 | A nodal gap or modulation broadening can fill in the gap without disorder | no | verdict Contradicted → Unsupported; severity Major → Minor; confidence High → Medium | p. 8 (V-shaped gap) and Methods p. 13 (modulation amplitude not given); p. 12 conclusions do not use the sentence, and the gap itself (Fig. 3a) is unaffected |
| C-05 | The dip's shrinking is evident without one-parameter fits | no | severity lowered Major → Minor | p. 8, Fig. 3b: the dip narrows and is gone at 0.6 K, so C-01 stands |
| E-01 | The 523 K degas is disclosed and routine | yes: results, captions and conclusions ignore it | none | — |
| E-03 | The 7-day trace still shows Peak 1 | yes: the series cannot be trusted as labelled until raw files are shown | none | — |
| E-04 | STM after 1 day and Raman to 7 days | yes | none | — |
| E-05 | Bilayer is expected to be at least as stable | yes: no bilayer data | none | — |
| E-06 | p. 11 says superconductivity after exposure was not verified | yes: title, introduction and conclusions go on to ignore it | none | — |
| E-07 | The introduction cites air sensitivity of thin superconductors | yes: no comparison of exposure times | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Stated that the [47] preprint lacks pair-density-wave wording; it has it | F-03 re-judged; citation C-004 marked corrected | group_F, ref_47, citations, synthesis | F-03 | yes: Partially Supported (Minor) → Supported |
| 2 | C-02 lowered in the defence pass | as in section 5; main problem I-4 removed | group_C, synthesis | C-02 | yes |
| 3 | C-04 stronger than the data allow | as in section 5; I-5 moved to minor points | group_C, synthesis | C-04 | yes |
| 4 | C-05, D-04 severities | lowered | group_C, group_D, synthesis | C-05, D-04 | severity only |
| 5 | D-03 confidence and the post-hoc window not stated | confidence Medium; window sensitivity and agreeing region stated; "first half" reworded to "first 1 nm" | group_D, synthesis | D-03 | no |
| 6 | Raman overlap bound 175 cm⁻¹ | 180 cm⁻¹ | synthesis | E-03 | no |
| 7 | "ref. [2] year" listed as an error | removed | synthesis, 01 | none | no |
| 8 | [33], [34] named without table entries | wording changed | group_E | E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-004 is used only in its corrected form).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Supplementary Figures S1–S7 and the published journal text were not obtained.
