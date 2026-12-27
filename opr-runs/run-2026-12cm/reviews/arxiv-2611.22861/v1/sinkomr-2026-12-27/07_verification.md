# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Miyasaka et al. 2003 | abstract | error | unsupported | B-02 reworded to what the abstract says; status corrected; verdict unchanged |
| C-010 | Tan et al. 2012 | metadata | could not open | - | kept, marked unverified (OpenAlex, arXiv title search, Europe PMC, Semantic Scholar) |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009 (8 sources).

Record check (`verify_citations.py`): 10 of 10 match. C-007 carries a registered correction that was not read. C-009 was opened as an abstract (Europe PMC) in this phase. C-008 supports the SQUID-artefact concern only; in B-02 the citation was moved off the heat-capacity and neutron recommendation. C-003 is confirmed only for what its abstract lists; it does not settle whether the full paper treats Pr1-xLaxVO3.

## 2. Numbers

Fig. 5d,e positions were taken from the vector drawing of the PDF (page converted to SVG), calibrated on the axis labels. Fig. 3b was re-read on an 800 dpi render.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, [9/5] layer means | 535.43 / 535.20 eV | 535.38 / 535.19 eV | means of points at u.c. >= 6 by layer | no, corrected |
| D-01, [5/5] difference | 0.09 eV | 0.10 eV | 534.66 - 534.57 | corrected |
| D-04, D-07, [9/5] u.c. 1-8 | 7th point hidden; u.c. 6 equals u.c. 2 | 535.55, .35, .45, .43, .38, .40, .42, .46 | vector positions | no, corrected |
| D-04, [9/5] displacement, u.c. 2 to 5 | 12 to 35 pm | 12 to 32 pm | vector positions | no, corrected |
| D-04 (new), [5/5] u.c. 1-5 | not stated | peak .77, .86, .85, .68, .59; displacement 6, 6, 9, 13, 27 pm | vector positions; 534.86 - 534.59 = 0.27 eV | added |
| B-02, synthesis, TSO - T'SO | 14-25 K | 9-21 K | 21, 19, 17, 9, 12, 14, 14, 11, 13, 20 | no, corrected |
| B-04, B-05 | inset series; reversals of 13-16 K | same | 142 - 129 = 13; 145 - 129 = 16 | yes |
| B-05 (new) | overall trend | r = 0.63, slope 22 K per unit x | linear fit of the nine SL points | added |
| C-02, [5/5] ranges | LVO 29-36, PVO 42-52 pm | LVO 28-43, PVO 32-50 pm | vector positions | no, corrected |
| A-01 superperiods | 2-4% short | 1.9-4.3% short | Lambda from the +/-1 satellite angles | yes, to rounding |
| A-05 | x about 0.65 | 0.655 | (0.2561 - 0.2542)/0.0029 | yes |

## 3. Quotations

All 43 claim texts were matched with `build_claims.py --paper`: 37 exact, 5 as words only (B-02, B-03, B-13, D-06, E-03; symbols and subscripts), 1 not found (A-04). A-04 is split by the page break between pp. 2 and 3 and uses the q|| symbol; it was checked by hand and is verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis appendix was updated to match. One constraint was applied during repair: a headline claim judged Partially Supported must be Major, so E-04 stays Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (was Critical) | Displacements are declared proxies; larger rotations for Pr than La follow from ionic radii; the peak runs opposite to the displacement in both SLs, and in [5/5] does so inside one LaVO3 layer | no; the [5/5] within-layer fall was missed | verdict Unsupported to Partially Supported; severity Critical to Major; confidence High to Medium | p. 7 ("indirect path"; rotations follow the ionic radii) and Fig. 5e, u.c. 1-5. A narrower form, consistency with the expected rotation modulation, stands. "Directly" does not |
| D-05 (was Critical) | The claim says "indirectly", names its proxies, and takes the trilinear term from theory | partly | verdict Unsupported to Partially Supported; severity Critical to Major; confidence High to Medium | abstract ("as proxies, we can visualize indirectly") and p. 6 (coupling term). Consistency with the coupling stands; observing it does not |
| D-03 | Ref. 21 and [5/5] show the peak position responds to structure at fixed R | partly | answered with evidence; Major kept | - |
| D-06 | p. 8 gives a crystal-chemical mechanism | yes | none; Major kept | - |
| D-07 | Values at u.c. 5-6 are below u.c. 1, as the sentence says | no | verdict Contradicted to Unsupported; Major kept | Fig. 5d: the u.c. 1 value is higher than later ones, so the data do not oppose the claim, but they resolve no gradual shift |
| D-08 | The displacement curves in Fig. 5d,e and the [5/5] peak show the behaviour | partly | text corrected; confidence to Medium; Major kept | - |
| B-02 | The PrVO3 film, with no layering, also has T'SO | yes, in I-3 | none; Major kept (does not exclude layer-specific ordering in the SLs) | - |
| B-03 | One onset for all periods | yes | none; Major kept | - |
| B-04 | The n = 5 series is monotonic and p. 5 discusses the m = 5 scatter | yes | none; Major kept: the conclusions drop the caveat and there are no replicates | - |
| B-05 | The points rise overall and p. 5 attributes scatter to interface quality | no | verdict Contradicted to Partially Supported; Major kept | Fig. 3b and p. 5: an overall rise stands; point-by-point scaling does not |
| E-03 | It only opens a hedged "third possibility" that the conclusion does not carry | no | severity Major to Minor | p. 6 ("A third possibility could be") and Sec. III, which does not use it; the single-transition claim is rated in B-03 |
| E-04 | It is an outlook ("offering a pathway") and p. 8 says "could also affect" | partly | none; Major kept: headline claim standing only in narrower form | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Coupling claims rated Critical; [5/5] interface evidence missed | Re-rated; blocks and synthesis rewritten | group_D, synthesis | D-04, D-05, D-03, D-08 | D-04, D-05 |
| 2 | D-07 Contradicted on data that do not oppose it; wrong point values | Unsupported; values corrected | group_D, synthesis | D-07 | yes |
| 3 | B-05 Contradicted although an overall trend exists | Partially Supported | group_B, synthesis | B-05 | yes |
| 4 | A-10 Contradicted: the sentence concerns layers that carry rotations; the parenthesis on which inversion centre survives was misworded | Partially Supported, Medium; wording fixed from ref. 13 | group_A, ref_13, synthesis | A-10 | yes |
| 5 | E-01 judged Unsupported from an abstract | Cannot Evaluate | group_E, ref_29, synthesis | E-01 | yes |
| 6 | E-03 rated Major | Minor | group_E, synthesis | E-03 | no (severity) |
| 7 | Numbers in section 2 above | Corrected | group_B, group_C, group_D, synthesis | B-02, C-02, D-01 | no |
| 8 | Source statements: C-005 overstated; C-008 cited for more than it covers; C-002 energies given loosely; a description of an unopened reference in A-03 | Reworded or removed | group_A, group_B, group_D, citations.json | A-03, B-02, D-02 | no |
| 9 | C-009 unverified | Abstract opened; confirmed | citations.json, checklist, methods | - | no |
| 10 | Fig. 3b crop cut off the TSO points; Fig. 5 crop omitted panel e | Recropped | figures, synthesis | - | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (energy-calibration practice in checklist item P-27 and methods Topic 4; no verdict or severity rests on it).
