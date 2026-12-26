# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Bloembergen and Pershan 1962 | metadata | could not open | none | named in checklist item P-20 without an entry; added as unverified; no finding rests on it |

Valid: C-001 to C-008 (8 sources). Record lookup: 8 of 8 match after the first author of C-008 was added. C-001 (abstract, re-read on OpenAlex and the publisher page) and C-003 (GaAs passage of the arXiv v5 text) were opened again. For C-002, C-004 to C-008 the recorded quotations were accepted or spot-checked against the fetched files. C-002 supports only that the source measured the spectrum; the value at 800 nm is second-hand through C-003 and is marked so.

The d against χ convention behind F-02 is not stated in the abstract of C-001. It is supported by C-003 giving the GaAs reference of Bergfeld and Daum as d36 = 310 pm/V where the paper gives χxyz = 620 pm/V. Whether the authors of C-001 used that convention was not checked (full text not opened), so F-02 stays at Medium confidence.

## 2. Numbers

The optical model was rebuilt independently (characteristic-matrix fields, reciprocity for emission; film indices fitted to four points of the solid curve of Fig. 2a and to the factor 4.76: 3.52 + 0.38i and 3.08 + 1.22i; substrate and GaAs indices taken as the review states them, not checked against a source). Fig. 4 was re-read from an 800 dpi render.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, bulk χ | 458 ± 56 pm/V | 458 | (2.6/4.76)^½ × 620 | yes |
| I-1, bulk ratio predicted at 614 and 460 | 4.7, 2.63 | 4.67, 2.62 | 4.76 (χ/620)²; rebuild | yes |
| B-04 | 15%, 33% | 1.15, 1.33 | 527/460, 614/460 | yes |
| B-07, B-09 | 5.40; 9.4 and 30 nm | 5.44; 9.38 and 30.3 nm | rebuild | yes |
| B-08 | 5.0% | 5.5% with the second fit | rebuild | yes, range given |
| C-01, C-02 RMS of log10 | 0.47, 0.27, 0.28 | 0.48, 0.27, 0.28 | seven points below 10 nm | yes |
| C-03 surface ratios at 10, 12, 15, 20 nm | 0.57, 0.64, 0.71, 0.79 | same | fixed χbulk | yes |
| C-03 "factor 1.55" between the two fits | 1.55 | 1.15 against the fit for flakes above 10 nm | (1.06/0.85)² uses the all-flake fit; (1.06/0.99)² | no, corrected |
| C-04 half points | 2.7, 4.0, 7.9, 11.8, 15.5 nm | 2.7, 4.0, 8.0, 11.8, 15.5 nm | rebuild | yes |
| D-03 calculated bulk at 3.1 eV | 950 pm/V, 2.1 × | 890 pm/V, 1.9 × | pixel reading of Fig. 4e | no, corrected |
| D-06 sheet/thickness, 2.0 and 9.8 nm | 1650, 1000 pm/V | 1635, 990 | 0.327e7/2000, 0.97e7/9800 | yes; 3.6 nm (1680) was missing from the list |
| D-06 d_eff implied at 9.8 nm | 6.5 nm | 6.55 nm | 0.97e7/1480 | yes |
| D-06 ratio 2.0 to 9.8 nm, panels c and d | 0.33, 0.235 | 0.34, 0.235 | pixel reading | yes |
| F-02 | about 1000 pm/V | 1000 ± 400 | 2 × (500 ± 200) | yes |

## 3. Quotations

All 33 claim texts were matched against the paper text: 31 exact. B-05 (a subscript splits the sentence in the text layer) and C-01 (superscripts, abridged with an ellipsis) were checked by hand against p. 4; both agree. The quotations from C-001 and C-003 match their sources.

## 4. Consistency

`claims.json` is built from the registry and the blocks; the validator compares it with the synthesis table. No difference remains after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | bulk and flakes used different objectives, each against GaAs; flatter flakes explain the gap | yes (B-05: untested) | none; added the Eq. 1 check | — |
| B-04 | both fits are stated, 0.99 in the Fig. 2 caption | yes; the text and conclusion do not carry it | none | — |
| C-03 | p. 5 says the fits differ above 10 nm mainly by a scale factor; fit for flakes above 10 nm and surface fit differ by 7% in χ | partly | reclassified as not headline; severity lowered to Minor | p. 5 ("the main difference being a scaling factor"), Fig. 2 caption (0.99) and p. 4 (1.06): the conclusion that surface SHG matters mainly below 10 nm (C-04) stands. The sentence is not in the abstract or conclusion |
| C-04 | the depth is stated (one unit cell); the top-surface fit gives 1.75 nm; a shallower region lowers the boundary | partly | verdict changed to Supported, Medium confidence | p. 4 (d_surf = 2.0 nm) and p. 5 (d_surf = 1.75 nm), Fig. 3d: for those depths the half point is at or below 8 nm |
| D-03 | the body claims only that theory exceeds GaAs (p. 5) | yes | none; the conclusion says "corroborate" | — |
| D-05 | the change is described as small | yes | none; added that relaxation lowers the response | — |
| D-06 | an effective thickness other than the label may be intended | yes | none; added a check with complex values | — |
| D-07 | no reduction appears in pristine slabs on either reading | yes (strongest reading) | none | — |
| E-01 | no correlation is visible, and none would be significant with these data | no | verdict lowered to Partially Supported, confidence Medium; severity stays Major | Fig. 5a and p. 6: rank correlations for n = 7 are about −0.4, 0.0 and −0.4 (this review), so "no significant correlation" holds as a failure to detect, not as exclusion |
| E-02 | contrast is below the lines at 6 to 9 nm | yes | none | — |
| E-03 | suppression differs between flakes of similar thickness, which an intrinsic term cannot give (p. 6) | no | answered with evidence: points to a sample-dependent factor, not to damage; confidence lowered to Medium | — |
| F-01 | several hundred pm/V is large on any scale | yes | none | — |
| F-02 | 500 is the number in the source, and "comparable" is loose | partly | answered with the convention evidence in C-003 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The surface and no-surface fits were said to differ by 1.55 in intensity; that compares with the all-flake fit, not the fit for flakes above 10 nm | 1.15, and differences against the 0.99 fit given | group_C, synthesis, registry | C-03 | severity Major to Minor; headline yes to no |
| 2 | C-04 penalised for an assumption the paper states | Supported, with the dependence noted | group_C, synthesis, methods | C-04 | Partially Supported (Major) to Supported |
| 3 | E-01 called Unsupported although the sentence holds as a failure to detect | Partially Supported; "largest C3 values" restricted to below 10 nm; count wording fixed | group_E, synthesis | E-01 | Unsupported to Partially Supported |
| 4 | E-03 did not answer the scatter argument | added; confidence Medium | group_E, synthesis | E-03 | no |
| 5 | Calculated bulk value read as 950 pm/V | about 900 pm/V, about twice the measurement | group_D, synthesis, extraction, methods | D-02, D-03 | no |
| 6 | 3.6 nm slab missing; argument used moduli only; relaxation direction not stated | added | group_D, synthesis | D-05, D-06 | no |
| 7 | "2.6 quoted error bars" counted a shared index uncertainty as if it were not shared | replaced by the Eq. 1 check, about 2σ | group_A, synthesis | A-03 | no |
| 8 | B-04 listed as blocked by A-03 although it fails on its own | Blocked by line removed | group_B | B-04 | no |
| 9 | The second-hand source's own GaAs value (267 ± 20) not mentioned | added | group_A | A-03 | no |
| 10 | Convention for F-02 rested on unsourced knowledge | tied to C-003 and the paper | group_F, synthesis, citations | F-02 | no |
| 11 | C-008 lacked authors; Bloembergen and Pershan had no entry | first author added; C-009 added as unverified | citations, synthesis | — | no |

Final sweep: no source was found in error, so none marked as an error is in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Bloembergen and Pershan 1962), named as the benchmark of checklist item P-20; no verdict rests on it. Within confirmed sources, the GaAs uncertainty of 16% rests on the second-hand quotation in C-003.
