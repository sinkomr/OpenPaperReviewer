# Verification log

Done in a fresh context: yes
Web access: yes (limited: knowledge.uchicago.edu is blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Ref. 3, Protesescu et al. 2015 | full_text | error | other: misdescribed (review said no bidentate or multidentate Sn2S6 binding is reported; the source reports denticity-maximizing binding in DFT on CdSe) | patched in the C-02 and E-05 blocks, reference card and synthesis; E-05 re-judged |
| C-012 | Ref. 21, Portner thesis 2023 | none | could not open (host blocked) | — | kept as unverified; no verdict rests on it |

Valid: C-002 to C-011 (10 sources). Records looked up with `verify_citations.py`: 9 match, 3 have no DOI or arXiv id (C-009 now carries its DOI; C-011, C-012), with no mismatch. Quotations of C-002, C-003, C-004, C-006, C-008, C-009, C-010 and C-011 were found in the downloaded copies. C-005 and C-007 rest on the Phase 4 quotation from the abstract; not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D-03: fitted period | 2.75 Å | 2.75 Å | cosine fit to the red-curve pixels of Fig. 1c | yes |
| D-02, D-03: a/√3 | 3.43 Å | 3.43 Å | 5.936/1.732 | yes |
| D-02: "20% shorter" than the lattice spacing, offered against the claim | 20% | arithmetic right; not discriminating | same fit over 2.7-9.1 Å: Pb-Sn model 3.01 Å, full model 2.61 Å, data 2.75 Å | no (inference) |
| B-01: period range for windows within 2.5-10 Å | 2.6-2.8 Å | 2.5-2.8 Å | refits: 2.84, 2.74, 2.57, 2.72, 2.51 Å; 3-11 Å 2.46; 3-12 Å 3.17 | no, corrected |
| C-01: PCC of one-layer model | 0.64, 0.12, -0.02 | 0.64, 0.12, -0.02 | 3-8, 8-15, 10-30 Å, digitized Fig. 2d | yes |
| C-07: Pb-Sn PCC | 0.74, 0.06 | 0.74, 0.06 | 3-8, 8-15 Å | yes |
| A-02: size-envelope test "much larger" than ddPDF | much larger | 0.7 times at 3-8 Å, 2.5 times at 8-15 Å, 7 times at 10-20 Å | rms 0.051/0.074, 0.112/0.045, 0.260/0.036 | partly, corrected |
| A-02: envelope radius against SAXS radius | about half | 0.51-0.60 | 15.1/29.5, 17.8/29.5 | yes |
| B-02: ddPDF rms | 0.074, 0.042, 0.029 | same | 3-8, 10-15, 15-20 Å | yes |
| D-06: expected CdSe/PbS factor | about 2 | 2.4 | 1/((48/82)×(15/21)) | yes |
| D-07: coverage | 0.86 against 0.75 (0.55) | same | C-002 SI section 6; other PbS sizes span 0.75-1.05 | yes |
| Minor: 80 ligands | 0.75 per nm² | 79 | 0.75×π×5.8² | yes |

## 3. Quotations

All 31 registry claim texts were matched with `build_claims.py`: 29 exact. B-02 and D-02 were not matched and were checked by hand against p. 3 and the abstract (column and line breaks); both are verbatim. The quoted phrases used for C-01 and D-04 in the synthesis and blocks were checked against the text.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for B-02, D-03, D-04 and E-05; no other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Heavy Pb and Sn raise the signal above residuals; reproduced across experiments and salt levels | no | answered in the block: no residual is measured and the recipe is shared | — |
| B-02 | No conclusion uses features beyond 10 Å | no | severity lowered Major to Minor | Abstract and p. 5: claims stop at ∼10 Å, so they stand with a caveat; leakage below 10 Å is carried by A-02 |
| C-01 | The paper claims a match where the features are strongest, 3-8 Å, and says "reasonably well" (p. 3) | yes | none | — |
| C-02 | The claim says "suggesting"; the screen prefers low tilt (Fig. S4a) | yes | none (ref. 3 description corrected) | — |
| C-03 | The range was chosen around the Pb-S bond length (SI p. 4) | partly: a physical prior does not turn the search edge into a measured bound | none | — |
| C-07 | Pb-Sn carries the largest scattering weight (Fig. 2c) | yes: that is a property of the model, not of the residual-bearing data | none | — |
| D-02 | The lattice-based model follows the data at 3-8 Å and, fitted the same way, gives a similar period | no | answered in the block; the 20% gap withdrawn as counter-evidence; verdict and severity kept because no measurement separates origins | — |
| D-03 | The paper says only "similar to ∼3 Å"; the model fitted over a short window is also below 3.4 Å | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 5 and Fig. 2b-c: similarity holds loosely; only an uncertainty and window are missing |
| D-04 | Ligand-only partials vanish beyond about 6 Å, and the Pt atom shows lattice periodicity without molecular structure | partly | verdict Unsupported to Partially Supported; severity kept Major (the comparative is unmeasured) | Fig. 2c, Fig. 3: a narrower statement holds |
| D-06 | The paper says "supporting the notion" and gives a second explanation (p. 4) | yes: the conclusions (p. 5) drop the second explanation | none | — |
| E-05 | A rigid ion has fewer conformations; ref. 3 finds multidentate binding; the screen tests poses directly | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 3 and Fig. S4a: the binding suggestion comes from the screen, not from this premise, so it stands with a caveat (its own limits are in C-02) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 3 said not to report bidentate or multidentate Sn2S6 binding | Description corrected; E-05 re-judged | group_C, group_E, ref_3, synthesis, citations | E-05, C-02 | E-05 yes |
| 2 | Period gap from 3.43 Å used against the claim without fitting the model the same way | Model fits added; argument narrowed; D-03 re-judged | group_D, 05_methods, synthesis | D-02, D-03 | D-03 yes |
| 3 | Period range for short windows misstated | 2.5-3.2 Å | group_B | B-01 | no |
| 4 | Size-envelope residual overstated at 3-8 Å | Values by window given | group_A | A-02 | no |
| 5 | "Best single pose r = 0.505" is the best bin's mean | Reworded | group_C | C-02 | no |
| 6 | C-01 summary said agreement partly relies on the stretch, which was not tested | Reworded | group_C | C-01 | no |
| 7 | Defence pass | Replies added; B-02 severity and D-04 verdict changed | group_B, group_D, synthesis | B-02, D-04 | D-04 yes |
| 8 | D-07 comparison did not say other PbS sizes span a wider coverage | Added | group_D | D-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the misdescribed statement about ref. 3.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. 21 thesis), the paper's source for 0.75 ligands per nm². The review only reports that value and compares it with C-002; no verdict rests on the thesis.
