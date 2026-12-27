# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Takezoe et al. 2010 | abstract | could not open (full text) | - | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-012, C-013 (11 sources). Record lookup (`verify_citations.py`): 12 matches. C-013 carries an addendum, not read; it is not a retraction.

Reopened in this phase: C-001 (PubMed Central, through a page-reading tool that returns extracts), C-002 (local copy of arXiv:1901.00780v1), C-003 and C-005 (OpenAlex abstracts). C-012 (BIPM page) and C-013 (Europe PMC) had no recorded quotation; both were opened at abstract level and moved from unverified to confirmed. The publisher page for C-013 returned HTTP 503.

## 2. Numbers

Values from Fig. 6a were re-read on a 300 dpi crop (0.40 and 0.60 nm⁻¹ ticks 379.5 px apart).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, 77.6 °C | 138 nm | 137.8 nm | 2π/((0.5568−0.4656)/2) | yes |
| E-04, 77.3 °C | 113 nm | 113.2 nm | 2π/((0.570−0.459)/2) | yes |
| E-04, 74.3 °C | 52 nm | 51.9 nm | 2π/((0.635−0.393)/2) | yes |
| E-04, full separation | 69 to 26 nm | 68.9 to 26.0 nm | 2π/Δq | yes |
| D-02, m=3 length | ≈ 33 Å | 32.4 Å | 2 × 16.2 | yes |
| D-02, L from diffuse peak | ≈ 39 Å | 38.4 Å | 2θ = 4.6°, Cu Kα: 19.2 Å × 2 | yes |
| D-02, d/L | 1.6-1.7 | 1.58-1.68 | m=9: 64-68/40.5; m=10: 66-67.5/41.8 (intercalated series, 1.36 Å per CH2) | yes |
| A-04, m=8 [M+H]+ | 587.363 | 587.363 | C40H47N2O2+ | yes |
| A-04, printed m=8 pair | 374 ppm | 374 ppm | (589.3423−589.1221)/589.34 | yes |
| A-04, other found masses | within 4.4 ppm | within 3.4 ppm | found against exact mass | no, corrected |
| A-04, yield of (3) | ≈ 105 % | 104.8 % on mass; 94.5 % on 15 mmol | 5.12/(4.83×361.3/357.2) | yes, wording corrected |
| A-04, Pd(PPh3)4 | 7.5 mg is not 0.025 eq. | 0.0008 eq.; 0.025 eq. would be 240 mg | 7.5/1155.6/8.3 | yes |
| E-02, shortfall from four layers | 4-7 % | 6-7 % | 12.30/13.08 at 78 °C; 12.65/13.55 at 85 °C | no, corrected (86 °C extrapolation dropped) |
| E-05, NTB pitch | 14.5 and 15.2 nm in the summary | 14.5 and 15.1 nm | 2π/q | no, corrected |

E-01 and F-05 rest on no derived number. A-01 and A-03 were checked against Scheme 1, Scheme S1 and SI 3.1-3.5: the reagent lists contain no platinum; step 1 is drawn with 1-bromo-4-iodobenzene and written with 4-bromophenol.

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 37 exact, 1 (C-05) as words only, 0 not found. C-05 was compared by hand and is verbatim apart from a line break.

## 4. Consistency

`claims.json` is built from the registry and the scrutiny blocks. The synthesis table was edited for A-04 and F-05 (section 6); no other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | "d ~ 2L" is schematic; Fig. 7c says interdigitated | yes: the text says "equal", and the paper's own numbers give 1.6-1.7 | none | — |
| E-01 | p. 7 assigns the resonant data to m=9 only; m=10 has the same texture and similar d | partly; the abstract still says "longer homologues" | block now records the m=10 texture statement | — |
| E-04 | main text writes "~100" and "~40 nm"; points below 74.3 °C may reach 40 nm | yes: 38 % off at the transition (138 against 100 nm), which unplotted data cannot change. Keeping Major rather than Minor is a judgement: it is the abstract's only measured number | none | — |
| A-04 | transcription errors; the compounds are right | partly | severity lowered Major to Minor | SI 3.5: accurate masses for m=2-4, 6, 7, 9, 10 and NMR for m=8 consistent with an octyloxy chain; SI 3.4: NMR of (4) fits, so the wrong list for (2) does not propagate; Fig. 5 and Table S1: smooth trends with m. Every conclusion stands once the SI is corrected |
| F-05 | the Results say the oxygen is "likely" the cause; conjugation is an ordinary explanation | partly | severity lowered Major to Minor | p. 9, "is likely a product of the enhanced polarizability": restoring that hedge in the conclusions leaves the comparison (F-03, F-04) and every conclusion standing; nothing depends on the cause |
| A-01 (Minor) | a Pt step was used but omitted | yes | none | — |
| A-03 (Minor) | naming slip | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 rated Major | Minor; I-4 moved to section 4 | group_A, 06 | A-04 | no |
| 2 | F-05 rated Major | Minor; I-5 moved to section 4 | group_F, 06 | F-05 | no |
| 3 | A-04 mass tolerance and yield wording | 3.5 ppm; mass/mmol mismatch stated | group_A, 06 | A-04 | no |
| 4 | Unexplained m=9 carbon NMR signals not noted | added | group_A, 06 | A-04 | no |
| 5 | E-02 shortfall 4-7 % | 6-7 % | group_E, 06 | E-02 | no |
| 6 | E-01 said no m=10 texture is mentioned | the text mentions it but shows none | group_E | E-01 | no |
| 7 | F-01 omitted the uncharacterised second smectic in [13] | added | group_F | F-01 | no |
| 8 | E-05 summary 15.2 nm | 15.1 nm | group_E | E-05 | no |
| 9 | C-012, C-013 unverified | confirmed at abstract level | citations.json, 06 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 [22], only the note that its abstract does not settle the first-order statement it is cited for in the paper.
