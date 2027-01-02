# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Saeidi and Nourbakhsh (2018) | metadata | could not open | — | stays unverified; F-08 (Minor) says so |
| C-004 | Al-Sawai et al. (2010) | abstract | error | unsupported | patched: F-03 block now cites it only for the nonmagnetic scope of its Z2 method |
| C-008 | Marazza, Rossi and Ferro (1988) | metadata | could not open | — | stays unverified; A-03 remains Cannot Evaluate |
| C-011 | de Gennes and Friedel (1958) | metadata | could not open | — | stays unverified; used only as the paper's own attribution in C-03, C-04 |

Valid: C-001, C-003, C-005, C-006, C-007, C-009, C-010 (7 sources).

Record lookup (`verify_citations.py`): 10 matches, 1 mismatch (C-007, no year in the reference text; year 2007 added, not counted as an error). Downloaded full texts were searched for the recorded quotations of C-003, C-006, C-007 and C-009: all found. Published abstracts of C-001, C-004, C-005 and C-010 were re-read from OpenAlex. No full text of C-001, C-004, C-005 or C-010 was opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-2: ρ(0) from Table I, 100 / 200 / 300 K | 1750 / 3400 / 320 µΩ cm | 1753 / 3406 / 318 | 1/[e(n1µ1 + n2µ2)] | yes |
| E-02, I-2: Eq. (1) at 9 T, 100 / 200 / 300 K | 113 / 97 / 795 Ω⁻¹cm⁻¹ | 113 / 97 / 795 | eB Σ nµ²/(1 + µ²B²) | yes |
| E-02: 300 K with n1 = 6.5×10¹⁸ | 101; 2800 µΩ cm | 101; 2779 | same | yes |
| E-02: excess resistivity | 6 to 12 times | 6.5 and 12.0 | 1750/268, 3400/283 | yes |
| E-05, I-2: σxy(9 T) from Figs. 2, 4b | 78 / 64 / 55 | 77.7 / 63.8 / 54.7 | ρxy/(ρxx² + ρxy²), ρxx = ρ(T)(1 + MR) | yes |
| E-05: ratio; ρxx needed | 1.5 to 1.7; 230 to 250 µΩ cm | 1.51, 1.54, 1.70; 233, 250, 242 | Fig. 4c / computed; solve for ρxx | yes |
| D-05, I-3: ρ at 9 T, 0° and 90° | 66.6 and 56.8 µΩ cm | 66.6 and 56.8 | 101.6 − 35, 91.8 − 35; ratio 1.17 | yes |
| D-05, I-3: ρ for B ∥ [111] | about 76 | 76.5 | 55 × 1.39 | yes |
| D-05: mirror lines | [001], [110] | same | operations of -43m keeping [1-10] up to sign, with ρ(B) = ρ(−B) | yes (wording of the angles clarified) |
| A-04 | t = 49.4, 50.0 nm³ | 49.4, 50.0 | 161 a³ | yes |
| B-01 | 9.4 µB, θp ≈ −37 K | 9.36 µB, −37 K | C = 300/(30.8 − 3.4); µ = √(8C) | yes |
| B-05 | 74.8 J mol⁻¹K⁻¹ | 74.8 | 9R | yes |
| F-04 | 1.04 mJ mol⁻¹K⁻² | 1.04 | (π²kB²/3) × 0.44 eV⁻¹ × N_A | yes |
| A-01 | V = 306.9 Å³, 12.19 g cm⁻³ | 306.9, 12.19 | a³; 4M/(N_A V) | yes |

Figure values re-read for Critical, Major and Contradicted items (Figs. 1 to 5): those used in E-02, E-05, D-05, D-01, C-03, B-04 and F-03 agree. In Fig. 3c, small lobes near 30°, 150°, 210°, 330° (5 T) and 45° (3 T) had been missed.

## 3. Quotations

All 38 claim texts were matched mechanically with `build_claims.py --paper`: 28 exact, 9 as words only (A-04, B-03, B-05, C-02, C-03, C-06, D-01, E-03, F-04; symbols and units, none Critical or Major), 1 not found (F-08, Minor). F-08 was checked by hand: it is verbatim in Sec. IV but split by the page break and the Fig. 6 caption. The quoted passages in I-1 and I-5 were compared with the paper by eye and are verbatim.

## 4. Consistency

No claim's verdict, severity or confidence differed between its block and the synthesis table before the changes below. `claims.json` did not exist; it was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 (Critical) | The FM panel draws the conduction bands as s-type, so the s-like states now lie above the p-like ones: trivial order (Sec. IV, Fig. 5a right). | partly | answered with evidence: Γ6 is still labelled about 0.7 eV below Γ8, markers overlap with no weights, no invariant; the reply is now stated in the block and I-1 | — |
| E-02 (Major) | The fit is an effective two-term description of σxy; other carriers may carry σxx. | yes, E-02 Alternatives | none; then the tabulated n and µ are not the material's carrier densities | — |
| E-05 (Major) | Fig. 4c may come from another specimen, with about 20 % lower ρ. | yes, but the verdict was still Contradicted | verdict lowered to Unsupported; severity kept | Sec. II, "single-crystalline specimens": the paper's data are not shown to be inconsistent; the curve shape and sign follow Fig. 4b, but the scale, which feeds Table I, is still not established |
| D-05 (Major) | The sketch is schematic and θ = 0 is really [001] or [110], or the specimen is twinned; D-02 survives with its 7 K control. | yes, D-05 Alternatives and I-3 | none; no passage of the paper states either, and the value mismatch with Fig. 2b remains | — |
| B-04 (Major) | M(7 T) is far below saturation at 2 K with θp = −38 K, so an antiferromagnetic (spin-flop) state is the natural reading; Sec. III A already says "possibly". | partly | answered in block: the abstract and Summary drop the hedge | — |
| E-04 (Major) | A bump in ρxy near 1.5 T at TN and a slope change at Bc point to an anomalous term; the Summary's last sentence says extraction needs more work. | not the bump | answered with evidence: neither feature is analysed, and multiband mobility changes explain such features [C-009]; added to the block and I-5 | — |

Severity was re-rated on the rubric's tests for each: F-03 Critical (headline claim, no narrower form of "trivial" stands); B-04, E-02, E-04, E-05, D-05 Major. No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 judged Contradicted although the review itself allowed a legitimate explanation (second specimen) | Unsupported | group_E.md, 06_synthesis.md | E-05 | yes |
| 2 | C-004 cited for a statement about the ferromagnetic state it does not make | reworded; status corrected | group_F.md, citations.json, 06_synthesis.md §6 | F-03 | no |
| 3 | "No lobe near 203°" and the lobe list omitted small lobes in Fig. 3c | numbers and wording corrected | group_D.md, 06_synthesis.md, 00_extraction.md | D-04, D-02 | no |
| 4 | Angles of the mirror lines worded ambiguously | reworded | group_D.md | D-05 | no |
| 5 | C-06 bullet said the 3.7 T line differs from Fig. 1(c), which has no 4 K curve | only the 2 K line compared | 06_synthesis.md | C-06 | no |
| 6 | Replies available to the authors not stated | added | group_B.md, group_E.md, group_F.md, 06_synthesis.md | B-04, E-04, F-03 | no |
| 7 | Year missing from the C-007 reference | added | citations.json | A-02, C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the paper's pressure-driven topology statement, F-08), C-008 (whether TbAuPb was studied before, A-03), C-011 (the mechanism the paper attributes to de Gennes and Friedel, C-03 and C-04). No Critical or Major finding and no Contradicted verdict rests on any of them.
