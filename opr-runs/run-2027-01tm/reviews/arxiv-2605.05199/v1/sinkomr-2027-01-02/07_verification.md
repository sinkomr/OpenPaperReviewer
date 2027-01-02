# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

The record lookup (`verify_citations.py`) matched every record it checked. The recorded quotations of C-001 to C-004 were found in the copies read. Six sources that the phase files relied on had no entry (refs 4, 26, 27, 39, 40, 45); entries C-005 to C-010 were added after reading them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Bao et al., Nat. Phys. 7, 948 (2011) | full text (arXiv), relevant passages | error | unsupported | reports a zero-field insulating gap, not a gated one; dropped from C-01, status removed |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources). The record of C-006 carries a correction notice (doi:10.1038/s41565-024-01604-6), not opened; no verdict rests on that source.

## 2. Numbers

The model was re-implemented from Eq. 1 and the definitions in 05_methods Topic 4, without using the earlier code. Widths are peak to peak over |k| < 0.05 Å^-1. Figure values were re-read from 900 dpi renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, Topic 4 | FCB widths 32, 16, 5, 15 meV at Δ = 50–80 | 32, 16, 5, 15 | diagonalization, γ2 = 0 | yes |
| E-05 | γ2 = ±10: 13–20 at 60, 5–7 at 70 | 13–20, 6–7 | same | yes |
| E-05 | minimum at 66–70 for γ4 0.12–0.16 | 68–71 | Δ scanned in 1 meV steps | no, corrected |
| E-05, I-5 | window 66 to 80 meV | 67 to 82 | |k| < 0.04, 0.06 | no, corrected |
| E-05, I-5 | V_ISP 56 to 84 meV (values not stated) | 58 to 83 for −0.02 to −0.08 eV | same | no, restated |
| E-04 | mean 0.97, minimum 0.92, 0.94 within 0.06 | 0.97, 0.91, 0.95 | area-weighted |Ω|/Tr g | nearly, corrected |
| E-06, E-08 | idealness largest near 54; 0.82 at 10 meV | 54; 0.84 | same | nearly, corrected |
| E-02 | Ω 500, 620, 880, 1370, 1850 Å^2; factor 3.7; spread 0.39 | 497, 623, 881, 1370, 1815; 3.65; 0.385 | angle averages | nearly, last value corrected |
| D-05 | model depth 90–104 meV at Δ = 60; 56–75 at 40 | 84–104; 55–75 | both shoulders, three γ2 | lower end corrected to about 85–105 |
| Topic 4 | FVB widths 22 to 135 meV | 22 to 135 | along k_x, γ2 = −10 | yes |
| D-02, I-1 | FCB half-widths 0.027, 0.049, 0.054, 0.058 Å^-1; variation 4–9 meV | 0.027, 0.049, 0.058 re-read (0.99 not re-read); about 5 meV at 1.18 | Fig. 4 renders | yes |
| D-05 | Fig. 4e depth about 31 meV; 10–15 at 0.79 | about 31; 9–12 | shoulders −0.213, K −0.245 eV | yes |
| E-05 | Fig. 5b: 70 meV flatter than 60 | yes | render | yes |
| B-02, I-3 | n = 1.3e13 cm^-2; ratio 11–40 | 1.30e13; 12–38 from markers 0.34–0.86e12 | n = 2 ε0 (D/ε0)/e | yes |
| D-02 | k_F 0.037–0.064 Å^-1 | 0.037, 0.052, 0.059, 0.064 | sqrt(πn) | yes |
| E-07 | gap about 206 meV, Δ ≈ 52 | about 209 meV, 52 | gap/4 | yes |
| E-09 | Δ ≈ 47 at 0.93 V/nm; width 30–40 | 47; 32–42 | 60 × 0.93/1.18 | yes |
| B-04 | 0.019 and 0.025 V/nm | 0.019, 0.025 | 4 × 0.25/(2d) | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's text: 27 exact, 2 as words only (A-01, D-05) and 2 not found by the script (D-06, E-04). The last two are verbatim, broken by a line hyphen and a page number. Locations that did not match the printed page numbers were corrected for A-01, B-01, B-02, C-01, C-03, D-06, D-07 and E-06. Quotations from sources C-001 to C-010 were matched in the copies read (C-006 by hand, its text uses mathematical italics).

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. The synthesis tables were updated with every changed verdict and severity. The headline rule was checked: F-01 stays Major (see below).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | The claim is also a model result: Fig. 5b flattens monotonically up to Δ ≈ 70 meV, and the traces are consistent with it | partly | verdict Unsupported to Partially Supported; Critical to Major | Fig. 5b (p. 15) and p. 14: the narrower model statement survives, reproduced here; the observation does not |
| E-09 (Critical) | "∼1 V/nm" is a scale match; measured gaps put Δ at 43–52 meV, where idealness peaks and the band is much narrower than at Δ = 0; D is defined for comparison with transport | no | verdict Unsupported to Partially Supported; Critical to Major | Fig. 3i,j (p. 9), Fig. 5b,k, p. 25: an order-of-magnitude overlap survives; "closely" and transfer to the transport geometry do not |
| D-03 | Occupied range grows and the model band flattens, raising the density of states | partly | verdict Unsupported to Partially Supported; Major kept | Fig. 4, Fig. 5b |
| D-04 | The images show asymmetric shapes directly | yes | none; wording on valence-band "dispersion" corrected | — |
| D-05 | "Overall good agreement" in ED Fig. 5; the K peak is weak | yes | none | — |
| B-02 | p. 25 states that D and density are coupled and D is effective | yes | none: the statement gives no density and later conclusions do not carry it | — |
| E-02 | "Nearly uniform" relative to small Δ, or near K only | yes | none: only \|k\| < 0.02 Å^-1 (16% of the disk) is nearly uniform | — |
| E-05 | 60 meV is maximally flat in a narrower drumhead region | partly | none: within 0.02 and 0.03 Å^-1 the 70 and 80 meV bands are flatter still | — |
| E-06 | Idealness is on a plateau, so the flattest band is also essentially the most ideal, and the p. 7 sentence names no Δ | no | verdict Partially Supported to Supported; Major removed | Fig. 5b,k (p. 15): idealness at the flatness minimum (Δ ≈ 69) is within 0.003 of its maximum |
| E-07 | The measured gap and the ED Fig. 5c overlay support Δ near 60 meV | partly | verdict Unsupported to Partially Supported; Major kept | Fig. 3i,j, ED Fig. 5c, p. 27: Δ of roughly 50–60 meV survives |
| F-01 | The sentence says only "support", and p. 16 answers the hole side | partly | none: it is a headline claim judged Partially Supported, which the rubric makes Major; no moiré or interaction result shows emergence | — |
| F-02 | The chain of data, model and compilation is a link | yes | none: "direct" is not shown | — |
| F-03 | The spectroscopy contributes to the question | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated as not standing in any form | model-level narrower form stated | group_D, synthesis | D-02 | yes; Critical to Major |
| 2 | E-09 rated as not standing in any form | scale overlap stated | group_E, synthesis | E-09 | yes; Critical to Major |
| 3 | D-03 ignored the model support | narrower form stated | group_D, synthesis | D-03 | yes |
| 4 | E-06 faulted a sentence that the model satisfies | judged as written | group_E, synthesis | E-06 | yes |
| 5 | E-07 ignored its own 45–60 meV range | narrower form stated | group_E, synthesis | E-07 | yes |
| 6 | Several recalculated numbers slightly off | see section 2 | group_D, group_E, 05_methods, synthesis | D-05, E-02, E-04, E-05, E-08 | no |
| 7 | Valence band said to become "more dispersive" in the data; the traces at 0 and 1.18 V/nm do not clearly show that | reworded as a change of shape | group_D, synthesis | D-04 | no |
| 8 | Sources relied on without entries; refs 39, 40 both described as bilayer work; ref. 27 cited for a gated gap | entries added, wording fixed, ref. 27 dropped | citations.json, group_A, group_C, group_D, 01, synthesis | A-02, C-01, D-07 | no |
| 9 | Wrong page numbers | corrected | registry, group files, ref_1 | as in section 3 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened where arXiv copies were read. The correction notice on ref. 4 was not opened. The A-02 novelty search was not repeated.
