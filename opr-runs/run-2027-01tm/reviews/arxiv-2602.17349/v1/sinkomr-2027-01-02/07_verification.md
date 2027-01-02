# Verification log

Done in a fresh context: yes
Web access: yes

Scope note: sources were checked against the arXiv text copies already fetched in this run, and records by identifier lookup. No published version was opened.

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012 (11 sources). All 11 records match by lookup; for C-005, C-007 and C-010 the script could not compare titles and they were compared by hand. Every recorded quotation was found in the source text. C-001 was reread for the passages behind C-09, C-11, D-03 and E-05. There is no C-009: no file uses that id.

The checklist notes an erratum for the paper's ref 10. It is a record notice, no finding uses it, and it is not in the citations table. Background references were checked as records only (Phase 1), not here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | a_M 4.8 nm gives n_M 5.0×10¹² | 5.01×10¹² | 2/(√3·(4.8×10⁻⁷ cm)²) | yes |
| A-03 | n_M 4.5×10¹² gives a_M 5.06 nm | 5.07 nm | √(2/(√3·4.5×10¹²)) | yes |
| D-01 | a_M 4.5 nm gives 5.7×10¹²; 5.1×10¹² gives 4.76 nm | 5.70×10¹²; 4.76 nm | same relation | yes |
| D-01 | density ratio 1.14 at 1.5° | 1.140 | 1 + (0.02618/0.07)² | yes |
| B-04 | 0.0053 T⁻¹ | 0.00526 | (e/h = 2.418×10¹⁰ cm⁻² T⁻¹)/4.6×10¹² | yes |
| B-04 | shift 0.012 over 2.3–4.6 T | 0.0121 | 0.00526×2.3 | yes |
| B-04 | image slope about 0 to −0.002 T⁻¹ | −0.0013 to −0.0028 | independent re-reading of the embedded Fig. 2a image (minimum, half-depth centre and edges; three field ranges) | in part; range widened to −0.003 |
| B-09 | 2.8 K = 0.24 meV | 2.82 K, 0.243 meV | ln(3.0)/0.39; ×0.0862 meV/K | yes |
| C-05 | arrows 0.4–0.8 T above maxima | about 0.4–0.8 T | Supp. Fig. 2c reread: maxima 4.7, 5.0, 5.2, 5.6 T; arrows 5.1, 5.55, 5.9, 6.4 T | yes |
| C-07 | boundary near ν 1.13 at 2.1 T and 1.2 at 3.1 T | about 1.12 and 1.19 | Fig. 2b, Fig. 3b,c reread | yes |
| B-03 | \|C\| ≈ 13 from ν = 1 | 13.4 | 0.31/(0.0053×4.4) | yes |

## 3. Quotations

All 45 claim texts were matched by script against the paper's text, after collapsing the doubled math letters of the extraction: 31 exact, 5 as words only (A-03, B-06, C-02, C-04, D-01; numbers checked by hand and correct), 9 not matched (A-04, A-09, B-01, B-02, B-03, B-04, C-03, C-08, D-09). All 9 were read against the text by hand and are verbatim apart from line breaks and symbols. Page locations: C-11 was given as p. 6 and is on p. 5; E-05 was given as p. 7 and is on p. 6. Both corrected.

## 4. Consistency

Before this phase, scrutiny blocks and synthesis table agreed. After the changes below, `claims.json` was built from the registry and blocks, and the synthesis table was updated to match. Citation verification was recorded as partial although every source in the table was confirmed; now all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The Rxx dip is wider (about 0.016 in ν) than the shift at stake, so its apparent position does not test the line; C comes from Rxy | no | severity lowered (Major to Minor); confidence Medium to Low | Results p. 4, Fig. 2c,d: quantized Rxy fixes \|C\| = 1, and the dispersion is offered only as further support. The identification stands |
| C-07 | The hot spot emerges as the boundary approaches 4/3 and vanishes once it passes (p. 5, Fig. 3) | in part | answered with evidence; kept Major (headline claim standing only in narrower form); confidence High to Medium | — |
| C-09 | Rxx is lowest near 4.3 T and the hot spot is widest in E just below the crossing (Fig. 3c–e); criticality is stated as open | no | severity lowered (Major to Minor); confidence High to Medium | Discussion p. 6, "Whether this transition is quantum critical or not deserves further experimental investigations"; Figs. 2d, 3c–e. The stability statement holds as a transport observation, and the headline link is carried by C-07 |
| C-10 | The sentence says "implies", and the paper says the region V preference is not understood | no | severity lowered (Major to Minor); verdict unchanged | Discussion p. 6, why the state is only stabilized in region V "remains to be better understood". No headline or abstract conclusion uses the fluctuation inference |
| C-11 | The state vanishes with field while the sample stays in region V, so alignment alone cannot account for it | no | verdict raised (Unsupported to Partially Supported); severity lowered (Major to Minor) | Figs. 2d, 4c–f (p. 5) give the narrower statement; Discussion p. 6 already leaves the IV/V difference open |
| D-04 | Two near-aligned devices agree, and B_C is measured to be higher in Device II; all four ranges are plotted | yes, in the D-04 block and issue I-2; one error fixed | kept Major: the abstract says the field to "stabilize" the Chern insulator depends on angle, although p. 6 says it is not developed in Device II | — |

Contradicted verdicts: A-03 and D-01 stand; rounding of the quoted values cannot reconcile them, and a nominal a_M is not what the text says. C-05 stands: the likely reply, that the arrows mark B_C as plotted in Supp. Fig. 2b, is consistent with the figure but not with the caption, which says they mark the peak. All three remain Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Image reading of the slope carried a Major rating | Rewritten as tentative; range widened; moved to minor points | group_B, 06, 05 | B-04 | no (severity, confidence) |
| 2 | C-09, C-10 rated Major although the paper states the open points and no headline depends on them | Minor; issues moved to section 4 | group_C, 06 | C-09, C-10 | no |
| 3 | C-11 ignored that field dependence within region V shows alignment is not sufficient | Partially Supported, Minor | group_C, 06 | C-11 | yes |
| 4 | D-04 block said Supp. Fig. 4 gives no B_C; its caption gives the upper bar ends as B_C | Reworded | group_D | D-04 | no |
| 5 | B-01 counted the hot spot in six Fig. 3 panels | Five (b–f) | group_B | B-01 | no |
| 6 | C-07 had a garbled comparison of Δν with the mapped range | Sentence removed | group_C | C-07 | no |
| 7 | C-05 did not say the arrows agree with the plotted B_C | Added | group_C | C-05 | no |
| 8 | Two page locations wrong | Corrected | registry, group_C, group_E, ref_18, ref_20 | C-11, E-05 | no |
| 9 | C-011 quotation supported only the moiré period | Replaced with one on the device fabrication; used_for completed | citations, ref_19 | A-09 | no |
| 10 | Citation verification line said partial | all | 06, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Sources were read as arXiv versions; D-03, E-02 and E-03 (what a cited work does not say) could differ for the published versions.
