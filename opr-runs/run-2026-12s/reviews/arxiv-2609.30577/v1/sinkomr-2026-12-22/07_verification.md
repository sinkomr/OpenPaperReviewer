# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | JCGM 100:2008 | none | could not open (publisher host refused by the network) | — | stays unverified; no verdict rests on it |
| C-008 | Corrigendum to the paper's reference [9] | metadata | could not open (record only) | — | added to the table in Phase 7; unverified; no verdict rests on it |
| C-009 | Rice and Mele 1982 | metadata | could not open (record only) | — | added to the table in Phase 7; unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `verify_citations.py` matched all 9 records. The supporting quotations of C-001 to C-006 were found in the copies of the sources in the work folder; for C-001 the report of split end states, and for C-002 the absence of any "projected" construction, were checked by text search.

## 2. Numbers

The lattice was rebuilt independently from Eqs. 2-6 and Table S1 (own code, numpy).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 1, bar lengths at r_h/r = 1.75 | 6.07, 4.43, 3.88, 6.90 cm | 6.07, 4.43, 3.88, 6.90 | Eq. 2 with r = 4 cm | yes; an exact solve of the two bulk lengths gives r = 3.97, r_h = 7.17 cm (ratio 1.80) |
| Topic 1, B-01: band edges (rad/s) | 92.0, 125.2, 161.7, 182.6 | 92.0, 125.2, 161.7, 182.6 | scale 140 s⁻¹ (least squares on Fig. 2G: 139.97) | yes |
| A-04: second n boundary | 0.490π, 0.447π, 0.407π, 0.378π | 0.490, 0.447, 0.407, 0.378 (×π) | zeros of abs(δ1⁽¹⁾δ2⁽²⁾) − abs(δ1⁽²⁾δ2⁽¹⁾); Fig. S15A crop reads about 0.45π | yes |
| B-04, B-07: w boundary | 0.143π; 0.166, 0.143, 0.130 for ratio 2, 1.75, 1.6 | same (0.148π at 1.80) | zeros of Eq. 20 ratio − 1 | yes |
| B-05, E-06: wall states, 39 nodes (rad/s) | 138.6-138.9; 158.0 for the short wall bar; free-end states 135, 153 | 138.7-138.9; 158.0; 135.3, 153.3 | eigenvalues of CᵀC, four wall placements | yes (137.2 and 157.3 at ratio 1.80) |
| C-02: θu = −θl couplings | equal only at θ = 0 | (δ4/δ5)² = 1 only at θ = 0 | sampled at 8 angles; Eq. 26, Fig. S6 | yes |
| Topic 2, E-02: stiffness ratio | about 780 | 783 | 750e6 × 0.0157 × 0.00318 / 0.061 = 6.14e5 N/m; 0.040 × 140² = 784 N/m | yes |
| E-02: RMSE over branch widths | 21 %, 40 % | 20.5 %, 40 % | 8.0/39; 9.3/23 | yes |
| E-07: unit conversions | 126-314 rad/s; 99 rad/s = 15.8 Hz | same | 2πf | yes |
| D-04: k1 − k2 | (k1r − k2r)(α1α2 cos qa − 2α1α2) as printed; 2α1α2(cos qa − 1) factor when corrected | same | from Eqs. 11 and 34 | yes |
| E-01: width/length | 0.257, 0.261, 0.257, 0.267 | same | Table S1 | yes |

Figure values re-read from crops at 400 dpi or more: Fig. 6D (curve edges about 127 and 163 rad/s; node 21 peaks near 153, 160 and 171; nothing distinct near 139; node 1 peak near 99), Fig. 6F (one row, maxima at node 1 and about node 21), Fig. 2H (one θ = π/3 wall state, near 140), Fig. S15A (crossings near 0 and ±0.45π).

## 3. Quotations

All 35 claim texts were matched mechanically: 32 exact; B-05, C-03 and F-02 failed only on end-of-line hyphenation and are verbatim on inspection of the text. Short quotations in the synthesis and scrutiny blocks were searched in the paper's text; two paraphrases that Phase 7 had put in quotation marks were reworded.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the blocks with no problems; the synthesis appendix was updated to match. Before the changes below no difference in verdict, severity or confidence was found between blocks, synthesis and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | All worked cases use θ at or below π/3, where n follows sign θ, and Fig. S15A shows the other crossing | partly | severity Major → Minor | Fig. 2E,F (θ = ±π/3) and supplement Fig. S15A (p. 12 of the supplemental figures): a range in θ repairs the sentence and no headline changes |
| B-03 | dz is constant in q and can be projected out; S8 and supercells corroborate | yes | none: constancy does not supply a protecting symmetry | — |
| B-04 | §2.3 states the reversal and warns against over-generalizing | partly | severity Major → Minor | §2.3 (p. 10), Fig. 3A: the exception is in the paper; the design cases at abs(θ) > π/7 stand |
| C-02 | The paper calls the link a consequence of the parameterization with no general proof | partly | verdict Contradicted → Partially Supported; severity Major → Minor; confidence High → Medium | §2.3 (p. 10) and §3 (p. 16, "under the parameterization considered here"): at θ = 0 in that family the sentence holds |
| C-03 | Same caveat | yes | severity kept Major, confidence High → Medium: the abstract drops the condition and calls the point symmetry-controlled | — |
| E-02 | RMSE is quoted and the overlay shown | yes | none | — |
| E-03 | Fig. 6E shows a weak window where the model puts the gap; the δθ = 0 chain is an optional control | no | severity Major → Minor | Fig. 6E (p. 24) and §2.6 (p. 15, gap alone does not establish topology): "compatible with" suffices and the bulk-channel conclusion stands |
| E-04 | Fig. 6F shows the profile; a maximum at the driven end is normal for an in-gap frequency | no | severity Major → Minor; block text corrected | Fig. 6F (p. 24), Materials and Methods (p. 18): the observation stands at one stated frequency; identification is E-06 |
| E-05 | Text and methods mention a comparison | yes | none; added that node 21 is nearly silent in the acoustic band in Fig. 6D | — |
| E-06 | The wall the paper draws supports a mode near the measured frequency | partly | kept Partially Supported, Major; block, synthesis and Topic 1 now say the 158 rad/s state matches the short bar of Fig. 2A | — |
| E-07 | Burst plus free decay lets resonances below the sweep ring; the comparison uses frequencies, not drive level | no | verdict Contradicted → Cannot Evaluate; severity Major → Minor | Materials and Methods (p. 18): the response data do not contradict a statement about the drive; the bulk comparison survives pending the input spectrum |
| E-08 | Methods say the test is qualitative | yes | none: the abstract still says "confirm" | — |
| E-09 | As E-06 and E-08 | yes | none | — |
| F-01 | Coexistence is shown in the model | yes | rationale reworded (B-03, E-06); severity kept | — |
| F-03 | With δθ = 0, θ sets n and axial dimerization sets w; Table 1 states what is shared | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | §2.4 (p. 11), Fig. 4, Eq. 31, Table 1: "can be programmed independently" is shown in the model |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Seven severities or verdicts too strong (defence pass) | as in section 5 | 03 groups A, B, C, E, F; 06; claims.json | A-04, B-04, C-02, E-03, E-04, E-07, F-03 | C-02, E-07, F-03 |
| 2 | Wall-state analysis did not say which wall the paper draws, and the summary leaned on the 20 rad/s offset alone | added that Fig. 2A appears to draw the short bar, whose model has a state at 158 rad/s, while Fig. 2H shows only one near 140 | 03 E, 05, 06 | E-06 | no |
| 3 | Node-1 maximum in Fig. 6F treated as counting against wall localization | removed | 03 E, 06 | E-04 | no |
| 4 | r_h/r = 1.75 given without the fitted value | noted that Table S1 gives 1.80 and results move by 3 rad/s or less | 05 | none | no |
| 5 | Two outside sources named without a citations entry | added C-008, C-009 as unverified | citations.json, 01, 06 | none | no |
| 6 | Issues regrouped after the severity changes | A-04 and B-04 moved to minor points; issues renumbered I-1 to I-5; headline table and summary updated | 06 | F-03 | as above |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the wording of checklist benchmark P-4 in methods Topic 2); C-008 (that reference [9] has a corrigendum); C-009 (that Rice and Mele is the standard model of a staggered chain, not cited by the paper). No verdict or severity rests on any of them.
