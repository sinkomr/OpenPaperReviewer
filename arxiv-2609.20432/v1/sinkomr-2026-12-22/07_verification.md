# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Siddiquee et al., USbTe | full_text | error | unsupported | C-04 cited it for narrow 5f features; the source reports a flat band of limited coherence. Removed from C-04, C-02 wording made to match; other uses stand |
| C-006 | Li et al., UAs2 | full_text | error | misattributed | Record gave the journal title with the arXiv identifier; now names the arXiv title and year. Statement unchanged |

Valid: C-002, C-003, C-004, C-005, C-007, C-008, C-009 (7 sources). C-009 (preprint of ref. 8, mentioned in the synthesis) had no entry and was added.

Record lookup: all nine records match on the final run; C-005 also matches (title in math markup), after one failed lookup. Quotations were compared with the saved source texts (C-001 to C-007, C-009) or the arXiv abstract page (C-008). References of the paper that the review only record-checked or says it did not open (for example refs. 16, 48, 50, 54, 94) are not relied on and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | DFT moment 1.8-2.4 times the measured | 1.76-2.37 | 2.18/1.24; 2.18/0.92 | yes, if 2.18 is a total moment |
| D-01 | As net period differs from a | 2.74 Å | 3.877/√2 | yes |
| D-01 | step 8.8 Å exceeds c by 8% | 7.8% | 8.8/8.162 | yes |
| D-01 | U about 0.66 Å below S | 0.66 Å | (0.715-0.634) x 8.162 | yes |
| D-01 | U-S along c 2.846 Å crosses the S-S gap | 2.85 Å | (0.715-0.366) x 8.162 | yes |
| D-07, I minor | fitted 2Γ about 9 meV | 9.3 meV | 2 x 4.65 | yes |
| D-09 | Zeeman splitting 1.3 meV at 11 T | 1.27 meV | 2 x 0.0579 meV/T x 11 T | yes |
| D-11 | refit TK 54 K, α 4.6; second set 50 K, α 4.2 | 53.9 K, 4.5; 49.6 K, 4.3 | linear fit of 4Γ² against T² to values read from Fig. 3g and S15c | yes, within reading error |

Figure values behind Major findings were looked at again in Figs. 1c, 1e, 2h, 3b, 3c, S15a, S15b and S18.

## 3. Quotations

All 41 claim texts were matched: 37 exact, 3 as words only (A-08, C-01, D-08; symbols checked by hand), 1 not found by the program (A-10; verbatim on p.36, broken by a line-end hyphen). Other quoted strings in the phase files were matched against the paper or the source texts; two were not paper wording and were corrected (synthesis "pinned at EF"; synthesis summary paraphrase shown in quotation marks).

Locations: 26 claims in the registry and blocks had page numbers one low (for example C-01 to C-05 are on p.10, D-01 to D-08 on p.11, D-12 on p.5, E-03 on p.14). Corrected to the printed page numbers, with the same shift in the extraction, triage, methods and reference notes.

## 4. Consistency

Before repair the scrutiny blocks and the synthesis table agreed; `claims.json` did not yet exist. It was built from the registry and the repaired blocks. Group summary counts and synthesis rows were updated for the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Critical) | The abstract sentence says only that ARPES is consistent with the calculation; removing three words changes no other conclusion | yes: no figure shows a Weyl crossing | none; it stays Critical because a headline claim judged Unsupported is Critical by rule. Synthesis now says the Kondo findings do not depend on it | - |
| A-05 | 2.18 µB may be the spin moment, which an orbital moment would reduce; numerically it matches the fitted 2.2 µB | no: the review noted this but still judged Contradicted | verdict lowered (Contradicted to Unsupported), severity Major to Minor, confidence Medium | Supp. H, p.39, gives 2.18 µB without saying spin or total, so disagreement is not shown. The topology claim is stated as a calculation (Abstract) and its experimental test is judged in B-02 and B-03, so no conclusion is narrowed beyond adding the caveat |
| D-08 | The tail below EF overlaps the ARPES peak; photoemission sees only occupied states; the STS peak position varies (Fig. 3d, S15b) | partly | verdict lowered (Contradicted to Unsupported); severity stays Major | p.11 and Fig. S15b (maximum near +1 to +2 mV in that set), laser resolution unstated: inconsistency is not demonstrated, identity is not shown |
| C-06 | 52 K and "above about 50 K" are the same scale, and it is a supporting remark | partly | verdict lowered (Unsupported to Partially Supported), severity Major to Minor | p.13 with Fig. 2h: the numbers agree in order; the Kondo reading rests on the STS width fits (Fig. 3g, S15c) and the ARPES recovery (Fig. 2h), which do not use this comparison |
| D-05 | p.11 and Supp. I: no calculated band matches the peak | yes for bulk bands | verdict lowered (Unsupported to Partially Supported), matching C-02; severity stays Major | Fig. S12: the statement holds for the bulk calculation shown |
| A-08 | γ = 22 mJ/K2 mol is far below heavy-fermion values, and the paper allows moderate renormalization | yes: narrower form stated; USbTe shows bulk Kondo physics at moderate γ | none | - |
| B-02 | p.9 says signatures are seen | yes | none; the abstract says "resolving" | - |
| C-01 | Two high-symmetry planes plus the out-of-plane map (Fig. S9b) | yes | none | - |
| C-02, D-12, D-13, F-01 | Absent in bulk calculation, absent on As terraces, temperature dependence of width and ARPES recovery | yes: these are the support that keeps them Partially Supported | none | - |
| C-04 | p.10 also argues from kz independence, temperature and absence in calculations | partly | none; those arguments are judged in C-01 and C-02 and do not locate the state | - |
| D-01, D-02 | As terraces show U/As cleavage occurs; ref. 54 excludes S | yes: U/As cleavage would give As and U faces alike; ref. 54 is unreadable | none | - |
| E-02 | The model does give boundary-only hybridization | yes | none | - |
| E-03 | Another filling could give a metallic resonance | yes: none is shown | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 judged Contradicted although the moment type is unstated | Unsupported, Minor, Medium; main problem I-9 moved to minor points | group_A, group_B, methods, synthesis | A-05, B-01 | yes |
| 2 | D-08 judged Contradicted on an inference that depends on unstated resolution | Unsupported, Major | group_D, synthesis | D-08 | yes |
| 3 | D-05 judged differently from C-02 for the same bulk-only comparison | Partially Supported, Major | group_D, synthesis | D-05 | yes |
| 4 | C-06 had an established narrower form and no effect on conclusions | Partially Supported, Minor | group_C, synthesis | C-06 | yes |
| 5 | USbTe cited for narrow 5f features; "flat feature below about 50 K" imprecise | Removed from C-04; C-02 reworded | group_C, citations | C-02, C-04 | no |
| 6 | UAs2 record mixed journal title and arXiv identifier | Record names the arXiv version | citations | A-07 | no |
| 7 | Source mentioned in synthesis without a citation entry | C-009 added | citations, ref_8, synthesis | none | no |
| 8 | Page numbers one low | Corrected | registry, scrutiny, extraction, triage, methods, reference notes | 26 claims | no |
| 9 | Paraphrases shown as quotations; "isostructural-group" wording | Corrected | synthesis, extraction | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Journal versions of sources read as arXiv preprints were not compared. Ref. 54 of the paper is unpublished and is the reason D-02 is Cannot Evaluate.

Final counts: 9 Supported, 22 Partially Supported, 9 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 1 Critical, 14 Major, 17 Minor.
