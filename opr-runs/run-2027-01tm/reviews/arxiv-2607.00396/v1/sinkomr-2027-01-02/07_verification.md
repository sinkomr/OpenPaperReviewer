# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review files, not the reasoning that produced them)
Web access: yes (static-content.springer.com, DOAJ and some other hosts are refused by the network policy; publisher PDFs of AIP returned 403)

## 1. Sources

No source had an error. `verify_citations.py` on citations.json: 14 records match (C-007 carries a publisher correction, not read). Full-text quotations (C-001, C-002, C-003, C-005, C-006, C-007, C-009) were matched against the saved copies; C-001 and C-002 by hand because of the two-column layout. Abstracts of C-004, C-008, C-010, C-011, C-012 and C-013 were read again through OpenAlex and contain the recorded quotations. C-003 Fig. 2 was looked at for the 33% value (zero field, 10 K, x = 0.15), ρxx at x = 0.15 and the fall of the angle near TC for x = 0.025.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Sinova 2015; Derunova 2019 | metadata | could not open (not attempted beyond the record) | — | stays unverified; no finding rests on it |

Valid: C-001 to C-013 (13 sources). For C-012, on which the E-03 part of I-3 rests, only the abstract was reached: OpenAlex lists the publisher PDF, which returned HTTP 403; arXiv title search found none.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04 table, half-swing | R_AH ≈ 4.8 Ω | 4.76 Ω | vector data of the Fig. 4b inset: R(+20 mT) = 6.72, R(−20 mT) = −2.80; (6.72 + 2.80)/2; offset +1.96 | yes |
| E-01, inset slope at purple point | about 2000 Ω/T, ±1.5× | 2000 to 2600 Ω/T | linear fits to the vector points within ±0.25 and ±0.4 Ω of R = 3.15 Ω; wider windows give 1300 to 1700 | yes; wording updated |
| E-01, thickness | about 35 nm | 27 to 35 nm | t = 7.028×10⁻⁵ Ω·m/T ÷ (2600 to 2000 Ω/T) | yes |
| E-01, blue point consistency | 11,000 μΩ·cm/T | slope ratio about 1.2 to 1.6 | blue fits about 2900 to 3200 Ω/T at ±0.4 Ω; figure ratio 11,000/7028 = 1.55 | roughly |
| E-04 table | e.g. 0.11, 0.055, 0.033 at 35 nm | 0.111, 0.056, 0.033 | 4.77 Ω × 35 nm = 16.7 μΩ cm; ÷ 150, 300, 500 | yes; other rows also agree |
| E-04, overturning value | θ near 0.4 | needs ρxx ≈ 42 μΩ cm at 35 nm | 16.7/0.4; below the 2 K ρxx of any flake plotted | consistent with the finding |
| D-05 | 18.3°, about 6°, factor 1.4 | 18.3°, 6.4°, 1.39 | atan 0.33; 24.7° − 18.3°; 0.46/0.33 | yes |
| E-03 | about five times | 5.1 | 23.5/4.6 | yes |
| C-03 | ρxx 4.2 to 5.2×, σAH 1.01 to 1.28× | same | 232/55, 285/55; 1.295/1.28, 1.64/1.28 | yes |
| C-03 (new) | 1.3 to 1.55× at equal ρxx | — | σ = t/((1+t²)ρ): pristine t ≈ 0.262 at 232 and 0.282 at 262 μΩ cm give 1.06 and 1.00 ×10³; doped 1.30 to 1.64 ×10³ (figure reading) | new |
| C-04 | 0.46, 24.8° | 0.462, 24.8° | ρσ = 232e-6 × 1640 = 0.381; lower root | yes |
| B-04 | 0.197 | 0.197 | ρσ = 154e-6 × 1230 = 0.189 | yes |
| A-04 | σAH ≈ 1.2 ×10³ | 1.20 ×10³ | 0.21/(1.0441 × 168e-6) | yes |
| E-02 | noise about 47 nV/Hz^0.5 | 47 | 23.5 nT × 1 mA × 2000 Ω/T | yes |

## 3. Quotations

All 31 claim texts were matched by `build_claims.py` against paper_raw.txt: 27 exact, 3 ignoring numbers and symbols (A-03, C-03, C-05) and 1 not found (A-06, the Table 1 caption, split by superscripts). All four were checked by hand on pp. 3, 5-6, 6 and 10 and are verbatim. Other quoted strings in the blocks and synthesis were matched the same way; the only further unmatched one is a quotation from C-013, not from the paper.

## 4. Consistency

After the changes below, claims.json is rebuilt from the registry and blocks and agrees with Appendix A. 00_extraction.md section 7 lists ten headline statements while the registry marks seven claims as headline; the other three (temperature tuning, the "giant jump", the sensing demonstration) are results-section or caption statements, not abstract or conclusion claims, and the registry marking was kept. D-05 and E-04 would stay Major either way, since a narrower form of each stands.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Unsupported, Major) | The evidence is the comparison with the intrinsic trend in Figs. S17 and S18; bulk Fe-doped work finds an extrinsic part | no: the review judged evidence it had not seen | verdict to Cannot Evaluate, severity Minor | p. 5, "see more details in Figs. S17 and S18". The headline values are read from Fig. 3e and do not depend on how σAH divides |
| C-03 (Major) | At equal ρxx the doped flakes lie well above the pristine flakes; pristine flakes of three thicknesses share one curve, so thickness acts through ρxx | no | severity lowered to Minor | Figs. 3d and 3e; p. 5, "σAH remains at a high level". Doping raises σAH and the angle over pristine material, so the conclusion survives with a caveat about the plotted baseline |
| C-05 (Partially, Major) | The claim is that approaches were demonstrated; Figs. 3c-e demonstrate them; no test of the curve is claimed | partly | verdict to Supported (no severity); the identity caveat kept in synthesis section 2. A headline claim judged Partially Supported would have to be Major, and no narrower form is needed | p. 3 equation (the curve is stated as algebra); Figs. 3c-e and p. 6 |
| D-05 (Major) | 25° is still far above the other values, and [14] is cited for doping enhancement | yes | none: the size of the step, which the sentence and Fig. 4a are about, must be weakened | — |
| E-01 (Major) | The Fig. 4 caption states 173.3 K and x = 0.02 | yes | none: abstract and conclusions give the values without the condition, for "devices" | — |
| E-02 (Major) | Same; error bars are defined in the caption | yes | none | — |
| E-03 (Major) | The 2024 sensor appeared close to submission and its bias conditions may differ; the comparison is of materials | partly (conditions unchecked) | none: it is also a CoFeB-based material and was measured at room temperature; confidence stays Medium | — |
| E-04 (Major) | "Even near the Curie temperature" acknowledges a reduced angle, and the device is still quieter than the plotted sensors | yes | none: the angle of the sensor is not reported, so its advantage is not shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 was Unsupported although its evidence is in unread supplementary figures | Cannot Evaluate, Minor | group_C, 06, 05 | C-02 | yes |
| 2 | The finding that the doped-flake angle is "mostly a resistivity effect" and that doping's share is not established ignored the equal-ρxx comparison available in Figs. 3d, 3e | block rewritten; severity Minor | group_C, 05, 06 (old issue I-1 removed, others renumbered) | C-03 | severity Major to Minor |
| 3 | C-05 was lowered for a caveat that does not falsify any part of the claim | Supported; caveat kept as a note | group_C, 06 | C-05 | yes |
| 4 | E-06 applied a sentence about transport data to the separate sensing measurement, and the synthesis said the loop contradicted Methods | Supported; wording corrected | group_E, 05, 06 | E-06 | yes |
| 5 | "Not given" statements about thickness, geometry, linear range and drift did not allow for the unread supplement | limited to the main text and captions | group_C, group_E, 05, 06 | C-04, E-01, E-02 | no |
| 6 | D-05 said the further rise comes at similar σAH; bulk x = 0.15 has ρxx like the flakes and lower σAH | corrected | group_D | D-05 | no |
| 7 | E-01 slope was an eye reading | replaced by fits to the figure's vector data; ρxx lower bound added to E-04 | group_E, 06 | E-01, E-04 | no |
| 8 | C-012 access note was unclear about the search | note and ref_S1 updated | citations.json, 04 | E-03 | no |

Also: synthesis sections 1, 2, 4, 8, 9 and appendices updated to match; ref_14 consequence updated.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (references [37], [38] of the paper), used only to say what D-06 cites as outlook. Resting on abstracts only: C-004 (26% in Sb-doped crystals; D-05, B-06), C-008 (B-03), C-010 and C-011 (sensor benchmarks), C-012 (the 4.6 nT/Hz^0.5 sensor; E-03), C-013 (D-04). Not read at all: the paper's supplement and source data, and the typeset journal article.
