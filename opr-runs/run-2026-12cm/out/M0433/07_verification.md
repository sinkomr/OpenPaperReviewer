# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open.

Valid: C-001 to C-012 (12 sources). `verify_citations.py`: 12 records match.

- Full text copies from this run searched for the attributed statements: C-001 (removal rates, little change at 5×10⁷ cm⁻², drift doping, "ten Schottky electrodes at least"), C-002, C-006 (11.24 eV), C-007 (33.97 eV), C-008.
- Abstracts fetched again through OpenAlex: C-003, C-004, C-012.
- C-005, C-009, C-010, C-011: record lookup and the quotation recorded in Phase 4 against the statement it carries; not reopened (no Major finding or Contradicted verdict rests on them).
- C-012 had no search for an open copy logged. Done now (`open_copies.py find`): none found.

The paper's own references are cited only through these entries. Inputs without a source (permittivity, LET in air, collecting volume, mobility, attempt frequency, Ga2O3 density) are assumptions or recalled constants, not citations.

## 2. Numbers

C–V and decay values were re-digitized from the embedded figure images with separate scripts and axis calibration.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, charge 0 to −8 V, before / after | 2.77 / 2.77×10¹¹ cm⁻² | 2.770 / 2.761×10¹¹ | ∫C dV/(qA), A = 7.07×10⁻⁴ cm² | yes |
| C-01, limit giving the quoted 3.27×10¹¹ | +0.54 V, "the plotted limit" | curves run to about +0.6 V; 3.27×10¹¹ is reached near +0.55 V | before: 3.20 (to 0.5 V), 3.27 (0.55), 3.33 (0.6) | **no, corrected** |
| C-01, after-curve to the same limit | 3.14×10¹¹, 3% lower | 3.17×10¹¹ to 0.55 V, 3.0% lower | same | **value corrected** |
| C-02, crossing of the curves | about −2.5 to −3 V | −2.75 V | sign change of C_after − C_before | yes |
| C-02, N from 1/C² (ε_r = 10) | 1.11/1.20, 1.54/1.76, 3.7/4.1×10¹⁵ | 1.11/1.20, 1.54/1.75, 3.72/4.10×10¹⁵ | N = −2/(qεA² d(1/C²)/dV) | yes |
| C-02, depth at 0 V before | 840–1040 nm | 841–1043 nm | εA/C(0), C = 7.44 pF | yes |
| C-02, removal at this fluence | 0.6–1.7×10¹⁴ cm⁻³, 5–14% | 0.65–1.69×10¹⁴, 5–14% | rate × 1.3×10⁷ cm⁻², over 1.2×10¹⁵ | yes |
| B-01, changes | −7%, +9.7% | −7.4%, +9.7% | 108→100; 29.8→32.7 | yes |
| B-01, drift resistance | about 35 mΩ·cm² | 34.7 | 10⁻³ cm / (q × 150 × 1.2×10¹⁵) | yes |
| D-02, arrival rate | 10.1 s⁻¹ | 10.1 | 1.0×10⁷/698.9 × 7.07×10⁻⁴ | yes |
| D-02, full ion energy | 0.43 nA | 0.426 nA | 10.1 × (2.955×10⁹/11.24) × q | yes |
| D-02, 12 µm only | 0.07 nA, about 18× below | 0.068 nA, 18× | 66.6×10³ × 5.88 × 1.2×10⁻³ cm = 470 MeV | yes (the Fig. 2a LET, about 37, gives less) |
| D-02, plateau | about 1.2 nA, flat about 570 s | about 1.2 nA, 215–780 s | Fig. 3b | yes |
| D-02, air ionization | about 6 nA per cm³ | 6.3 | 96 MeV/cm / 34 eV × q × 1.4×10⁴ | yes (inputs assumed) |
| E-01, decay 1 refit | 43 and 195 s; rms 0.082, one exponential 0.18, stretched 0.083 | 41 and 193 s; 0.082, 0.183, 0.083 (β 0.50, τ 22 s) | relative-error least squares | yes, within digitizing |
| E-02, slow times on 500/700/900 s windows | 226/226, 169/147, 182/301 s | 240/215, 174/148, 174/297 s | free two-exponential fits | yes in sign and size |
| E-02, full records | 195/373 s | 193/349 s | same | yes within the stated 10–20% |
| F-01, trap depths | 0.80, 0.85 eV; 0.045 eV apart | 0.805, 0.850 eV | kT ln(ντ), ν = 10¹² s⁻¹ | yes |
| Topic 3, depletion widths | 2×10¹⁵ for 7.5 µm; 3.3 and 9.6 µm | 7.5, 3.3, 9.65 µm | W = [2ε(V+V_bi)/qN]^½ | yes |

Fig. 2a was looked at again: LET 36–38, as A-01 says. Not recomputed: B-04 R² values.

## 3. Quotations

All 20 claim texts were matched against the paper text: 17 exact, 1 as words only (F-03, β-Ga2O3), 2 not matched (C-03, E-01), both checked by hand and verbatim across a hyphenated line break. Short quotations in the Major blocks ("devices", "on the same device", "remain unresolved") are in the paper at the places given.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Each state is a dual sweep (Figs. 2b, 2e) and the states do not coincide; the text calls the change "modest" (p. 5). | partly | answered with evidence: dual sweeps show within-session hysteresis only. Block and synthesis reworded. Major kept: headline claim, narrower form stands. | — |
| C-01 | The integral was made on raw data, or the plot is not what was integrated; another area or reading would give the values. | partly | answered: a common area cannot change the before/after ratio; 0 to −8 V gives the paper's "after" value and not its "before" value. Integration limit corrected. Contradicted and Major kept. | — |
| C-02 | The claim says "apparent" and "slight", and the inset does show lower N at shallow depth (p. 5). | yes, the narrower statement is Partially Supported | none | — |
| C-03 | "Consistent with" is weak wording, and the higher R_on,sp points the same way. | partly | answered: the sentence rests on "this reduction" (C-01) and the profiles; R_on,sp is one before/after pair and is not invoked there. Kept. | — |
| D-02 | Pairs start the current and trapped holes give gain (p. 9, Fig. 5b–c). | partly | answered: the paper gives the immediate step to collection alone and uses trapping for further increases; fast gain cannot be excluded. Verdict and Major kept, confidence High → Medium. | — |
| E-01 | The claim is about fit components, and two exponentials plainly fit where one fails (Fig. 4). | yes | none: p. 8 goes on to infer two relaxation processes and p. 9 assigns two trap types; that step is what is not shown. | — |
| E-02 | Full records give larger times, even more so with free fits, and Fig. 3 shows slower recovery. | yes, the block states it | added that the paper's fixed pair fits decay 2 about as well as the free pair. Kept: equal windows do not give a consistent sign. | — |
| F-01 | It is only "proposed", and the defect identities are said to be unresolved (p. 9). | partly | none. The stated caveat covers identities, not the absence of any measurement of trapped charge or barrier, and pp. 10–11 present the model as accounting for the data. Major kept, confidence Medium. | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Plotted C–V range given as ending at +0.54 V (the digitizing script stopped there); 3.27×10¹¹ attributed to that limit; after-curve 3.14×10¹¹ | curves end near +0.6 V; 3.27×10¹¹ matches about +0.55 V; after-curve 3.17×10¹¹ to that limit | group_C, 06_synthesis, 00_extraction, 05_methods | C-01 | no |
| 2 | D-02 did not take on the paper's own gain mechanism at full strength | alternative (i) rewritten; confidence Medium | group_D, 06_synthesis | D-02 | no (confidence only) |
| 3 | B-01 did not mention what the dual sweeps do and do not show | added | group_B, 06_synthesis | B-01 | no |
| 4 | E-02 listed as blocked by E-01 although it fails on its own window test | blocked-by removed; note on fixed times added | group_E | E-02 | no |
| 5 | No open-copy search logged for reference 26 | searched and recorded | ref_26, citations.json | E-01 | no |
| 6 | Citation verification "partial" although every cited source is confirmed | "all"; synthesis limits say which were read as abstracts only | run.json, 06_synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References 9, 16, 19, 24, 26, 28 and 29 of the paper were read as abstracts only.
