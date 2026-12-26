# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Synchrotron radiation and high pressure (doi:10.1107/S0909049504034417), called "the Duffy review" in the review | abstract | error | misattributed | authors corrected to Hemley, Mao, Struzhkin; entry added (it had none) |

Valid: C-001 to C-011, C-013 (12 sources). C-013 was added in this phase so that the elastic constants behind C-01, previously recalled from memory, have an opened source.

Record lookup: 10 matches and 1 year mismatch on C-004 (arXiv 2019, journal 2020; not an error). C-008 carries a published correction, not opened. Abstracts of C-001, C-002, C-003, C-008 to C-011 were re-read through OpenAlex; the quotations of C-004 and C-005 and the passage used for C-006 were matched in the cached copies. The statement that C-003 could not confirm the paper's thermal sigma^2 values was wrong (see corrections).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-5 | 5.5 GPa | 5.5 GPa | 1/(128.8-48.3) - 1/(2x67.1) = 0.00497; 6x0.0257/(5.606x0.00497) | yes |
| C-05 | 1.2 and 0.12 degrees | same | sqrt(0.0018)x0.502/cos(4.4 deg) rad | yes |
| C-05 | about 1.5x10^11 cm^-2 | same | slope 3.8x10^-4 (mixed units), 2 slope/(pi x 0.16 nm^2) | yes |
| C-04 | 2 or 21 nm | same | 0.9/sqrt(0.0019) | yes |
| F-03 | 5.5 GPa shear | 5.5 | 11/2 | yes |
| G-04 | ratio 4.5, 12-13 GPa | 4.47, 12.1 | 0.071/0.0159; 4.47x2.7 | yes |
| G-03 (Phase 7) | spread of about 8 GPa needed | 8 | 2.38/(3x90) = 0.0088 A/GPa; sqrt(0.005)/0.0088 | yes |
| B-03, I-3 | 10.4/3.1 = 3.4 | 3.35 | ratio | yes |
| E-04 | 6.0 and 36 degrees | 5.9 and 35.6 | rotation matrices, c/a = 0.551 | yes |
| F-04 | about 4, not 3 | 3.0 to 5 | 10/3.3 at 5.4 GPa; 11/2.7; 11/2.2 | no |

## 3. Quotations

All 42 claim texts were matched mechanically: 37 exact, 3 as words only (G-03, G-05, G-06; symbols checked by hand, verbatim), 2 not found (A-04, D-01; both verbatim by hand, split by a page break or layout). Quotations used in the defence pass were read against the text.

## 4. Consistency

claims.json rebuilt from the registry and blocks: no differences from the version received. After the corrections it was rebuilt and Appendix A and the headline table of the synthesis were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 (Critical) | Raman is local and surface-sensitive; silicone oil solidifies; 14 GPa tensile strength is the comparison | partly | answered with evidence; shear-limit argument marked indicative | — |
| H-01 (Critical) | in situ indications are new even if not calibrated | yes | none | — |
| G-04 (Critical) | a 4.5-fold larger local stress is plausible at pile-ups | yes, I-2 | none | — |
| H-02 (Critical) | observations fit the hypothesis | yes, I-2 | none | — |
| B-03 (Major) | four Ge-II reflections at 3.1 GPa are shown; "as low as" allows a lower onset | no | verdict to Supported | Sec. III.1.2 (P4, centre, compression), Fig. 2b: the observation stands; the Fig. 9 conflict stays under B-10, D-02 |
| B-04 (Major) | HP-LPD includes compression; the abstract states Ge-II reads 10.3 GPa | no | verdict to Supported | Abstract, same sentence; Fig. 3; Sec. III.1.2: the ratio is of Ge-I pressures, as stated |
| B-06 (Major) | P5 off-centre onset is a detection matter | yes | none | — |
| B-08 (Major) | torsion at P7 is a same-load step and raises c at equal pressure | partly | verdict to Supported | Fig. 4a, 4b, Sec. III.1.2: c rises at every radius and at equal pressure, so the central pressure jump does not explain it |
| B-10 (Major) | 5 % refers to the state before rotation | partly | none: 2 % after rotation still conflicts with 8 % | — |
| C-01 (Major) | a different alpha was used | yes | confidence to Medium | — |
| C-02 (Major) | stress, width and refinement trends show plasticity whatever the absolute values | partly | verdict to Supported | Figs. 5b, 6b: all trends precede 3.1 GPa |
| C-04 (Major) | only trends are used | no | severity to Minor | Abstract and Sec. IV quote no size from Fig. 6; the refinement trend stands |
| C-05 (Major) | only trends are used | no | severity to Minor | Abstract and Sec. IV quote no density from Fig. 6; the increase stands |
| D-02 (Major) | "can be described" is met by the fit | yes, I-4 | none | — |
| D-04 (Major) | Zr and Ge both follow the law | yes | none | — |
| E-04 (Major) | the paper says "suggest" and "statistical texture correspondence" | partly | answered: no null or competing maxima, so the strength of the suggestion is unknown | — |
| G-02 (Major) | the value is shown with its error bar; the bond-length gap is only one error bar | partly | answered; wording in synthesis now states the error bar | — |
| G-03 (Major) | the excess is far above the other terms; "defects" means all other static disorder | no | verdict to Supported | Eq. 23, Fig. 13, Fig. 14: excess present at 4.8 GPa; a pressure spread cannot supply it |

F-04 (Minor) was also re-judged: Contradicted to Partially Supported, because at 5.4 GPa (Figs. 5b, 11c) the ratio is 3.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 judged on a conflict that belongs to the fraction analysis | Supported | group_B, synthesis | B-03 | Partially Supported (Major) to Supported |
| 2 | B-04 objections already stated in the claim's own sentence or not part of the claim | Supported; Ref. [50] gap kept as a note | group_B, synthesis | B-04 | Partially Supported (Major) to Supported |
| 3 | B-08 treated the P7 torsion as confounded and ignored that it is a same-load step | Supported; I-4 rewritten | group_B, synthesis | B-08 | Partially Supported (Major) to Supported |
| 4 | C-02 narrowed only for the word "severe" | Supported | group_C, synthesis | C-02 | Partially Supported (Major) to Supported |
| 5 | G-03 alternative (pressure spread) too small to matter | Supported | group_G, synthesis | G-03 | Partially Supported (Major) to Supported |
| 6 | F-04 ratio tested at one pressure only | Partially Supported | group_F, synthesis | F-04 | Contradicted to Partially Supported (Minor) |
| 7 | C-04, C-05 severity: no conclusion uses the values | Minor | group_C, synthesis | C-04, C-05 | severity Major to Minor |
| 8 | "Duffy review" misattribution | authors corrected | 01, synthesis, citations | none | no |
| 9 | Thermal sigma^2 called unverified although derivable from the abstract | kT/alpha shown | group_G, ref_72, synthesis, citations | G-02, G-03 | no |
| 10 | Elastic constants recalled from memory | source opened (C-013); C-01 confidence High to Medium | group_C, synthesis, citations | C-01 | no |
| 11 | F-03 did not state the paper's explanation for silicone-oil values or its 14 GPa comparison | added | group_F, synthesis | F-03 | no |
| 12 | Checklist close-out pointed to claims no longer faulted; duplicated "et al." in Appendix B | updated | 05_methods, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the only mentions of Duffy state that the attribution is wrong).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: no entry in the citations table is unverified. Not confirmed: that the orientation relationship attributed to Ref. [65] is in that work (E-05; repository manuscript read, supplement and published version not); the published correction to Ref. [57]; the primary measurement behind the elastic constants of C-013; the pressure dependence of those constants.
