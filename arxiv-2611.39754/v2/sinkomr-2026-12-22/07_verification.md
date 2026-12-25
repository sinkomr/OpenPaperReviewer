# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-012 (12 sources). Records: `verify_citations.py` matched 11; the twelfth (C-010) differed only in year (preprint 2002, journal 2003) and both are now given. Quotations for C-001 to C-007, C-010 and C-012 were matched mechanically against the source text; those for C-008, C-009 and C-011 against the abstract. C-001, C-002, C-003 and C-010, on which Critical and Major findings rest, were also read at the relevant passages. Publisher correction notices for the paper's refs. [6], [30], [39] and [40] were confirmed at Crossref; their content was not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-04 | kz 4.59 and 6.44 Å⁻¹ | 4.588, 6.444 | sqrt(0.26247 × (hν − 4.4 + 10) − 0.33²), hν = 75, 153 | yes |
| I-1, C-09 | kz period 0.60–0.62 Å⁻¹ | 0.605, 0.624 | see below; 4π/c, c = 20.76, 20.15 Å (Fig. 1c) | yes |
| I-1, C-09 | 2.97 (STO), 3.07 (SLAO) periods | 2.976, 3.066 | 1.856 / period | yes |
| B-04, I-1 | 2.85–3.14 over V0 = 5–20 eV | 2.85–3.14 | same formula, V0 = 5, 20 | yes |
| C-09 | 2.93–3.14 (SLAO) | 2.94–3.14 | same | corrected |
| I-1, B-04, Methods | 1.12 periods of 1.645 Å⁻¹ | 1.13 | 1.856 / 1.645 | corrected |
| C-09 | residual 0.04 Å⁻¹ | 0.040 | 0.066 × 0.605 | yes |
| B-02 | 3.82 Å | 3.820 | 2π / 1.645 | yes |
| I-1 | γ at 0.31 and 0.33 Å⁻¹ | 0.31, 0.33 | read from Fig. 2g,h | yes |
| D-06 | RH at 50 K | as stated | read from Fig. 4d | yes |

Period from first principles: the bilayer RP cell is body-centred, so reciprocal vectors (2π/a)(h, k) with 2πl/c need h + k + l even. At fixed k∥ (h = k = 0) the shortest repeat along kz has l = 2, that is 4π/c, equal to 2π over the bilayer stacking distance c/2. Ref. [16] states the γ period in these terms (C-001). The 1.645 Å⁻¹ intensity period (2π over the intra-bilayer spacing) is a matrix-element period, not the band period.

## 3. Quotations

All 35 claim texts were matched against the paper text by `build_claims.py`: 11 exact, 19 matching as words only (symbols and Greek letters lost in text extraction), 5 not found. The five (B-03, C-03, C-06, C-11, E-01) were checked by hand and are verbatim at the stated locations; they differ from the extracted text only by line-break hyphenation or missing symbols. The words-only matches among Critical and Major claims (B-04, B-05, C-05, C-07, C-09, C-10, E-02) were also read by hand.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. Verdicts, severities and confidences agree with Appendix A of the synthesis (checked by `validate_review.py` and by comparison).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Slopes fall, SLAO shows no crossing at 153 eV where others do, Fig. S6 and DFT give a lower γ | partly | answered with evidence: MDC positions show no steady shift; equal hν is not equal reduced kz across films | — |
| C-09 | V0 or the kz period may differ, so 75 and 153 eV are inequivalent | yes (V0 5–20 eV; 1.645 Å⁻¹ period) | none | — |
| C-11 | DFT, theory and slopes point to a Lifshitz transition | yes | none | — |
| D-04 | The two SLAO films differ at the same hν, hence the same kz | yes; pocket size added | answered with evidence (Figs. 3g, 4c) | — |
| E-01 | The claim is worded as "support", not proof | yes: no topology change is shown | none | — |
| B-04 | α and γ overlap at 75 eV, hiding a difference | yes (fit positions and peak widths) | none | — |
| B-05 | The full 49–180 eV map shows γ over kz | yes | none | — |
| B-07 | Fig. 2a and ref. [16] show dispersion | yes (narrower form kept) | none | — |
| C-07 | The EDC is in Fig. S6 | yes: not supplied | none; kept Major because C-05 and D-03 need the value | — |
| C-10 | Crossings are shown for every film | yes: one reduced kz per film | none | — |
| D-06 | The paper says RH mixes several sheets and only suggests a link | no | answered: the caveat alone is Minor, but the γ changes it links to are not established; kept Major | — |
| E-02 | The claim says only "helps", and the paper notes the parameter space is unmapped | partly; synthesis overstated that the disparity was not discussed | wording corrected; kept Major | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 1.645 Å⁻¹ ratio given as 1.12 | 1.13 | group_B, 05_methods, 06_synthesis | B-04 | no |
| 2 | SLAO range lower end 2.93 | 2.94 | group_C | C-09 | no |
| 3 | SLAO 75 eV γ position given as 0.35 Å⁻¹ | 0.33 Å⁻¹ | group_C, group_D | C-08, D-04 | no |
| 4 | Synthesis and E-02 said the paper does not discuss the conflicting reports; it notes them in general terms | reworded | group_E, 06_synthesis, ref_16, 01_checklist_and_references | E-02 | no |
| 5 | Ref. [32] year called a mismatch; arXiv v2 is dated 2026 | finding withdrawn | 01_checklist_and_references, ref_32, 06_synthesis | none | no |
| 6 | C-05, D-04 and D-06 lacked answers to evident replies | MDC positions, cross-film kz offset and stated Hall caveat added | group_C, group_D, 06_synthesis | C-05, D-04, D-06 | no |
| 7 | C-010 reference gave only the journal year for a preprint identifier | both records given | citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprints were read for C-001 to C-007 and C-012, in relevant passages; C-008, C-009 and C-011 as abstracts; correction notices not read.
