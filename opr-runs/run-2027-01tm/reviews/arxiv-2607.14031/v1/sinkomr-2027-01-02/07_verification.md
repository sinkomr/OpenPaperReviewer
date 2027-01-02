# Verification log

Done in a fresh context: yes
Web access: yes

Mechanical checks: `verify_citations.py` found 10 of 10 records matching (C-001 to C-010), and 11 of 11 after C-011 was added; `build_claims.py` reported 0 problems. C-004 carries an erratum on its record, noted in the citations table.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-011 (11 sources). The arXiv versions of C-001, C-002, C-003, C-006, C-007, C-008 and C-010 were downloaded and checked at the passages used; the existing copies of C-004, C-005 and C-009 were checked the same way. C-011 was added: the review cited the author correction to reference 39 without a table entry and as "not opened"; it has now been opened. The quotations recorded for C-007, C-008 and C-009 did not by themselves support the use made of them and were replaced by passages that do. The reference 26 deep-dive gave the lower spin-torque efficiency as 0.18; the source says 0.23 (0.18% is its ratio figure). The published version of reference 26 was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Pt offsets from the 1 µm point (decades) | paper 0.30, 0.42, 0.53; source 0.28, 0.41, 0.52 | paper 0.29, 0.42, 0.53; source 0.30, 0.43, 0.54 | blob centres at 400 dpi (paper, 84 px/decade) and 300 dpi (preprint Fig. 4e, 84 px/decade) | yes, within 0.02 |
| D-04, ref_26 (new) | SrIrO3 0.5/1 µm | paper 0.98 decade; source electrical 0.97 | plot reading | yes; the review had said the SrIrO3 points could not be matched |
| D-02 (new) | SrIrO3/Pt at 1 µm | source ≈60; plotted ≈6,500 | 4.8 µV / 0.08 µV; 2.24×10^3 / 0.35 | added as an observation |
| D-04, I-2 scatter of Bi2Te3 points | 40-fold "at 2 µm" | 31-fold at 2 µm; 40-fold over 1.8–2 µm | 2000/65; 2000/50 | no, corrected in I-2 |
| B-02 sheet resistance, conductance | 3.2×10^5 Ω, 0.08 e²/h | same | 1.6×10^-3 / 5×10^-9; 25813 / 3.2×10^5 | yes |
| B-05 ratio | 10 to 190 | 10 to 188 | 10^15 / 9.5×10^13; 7.5×10^15 / 4×10^13; He et al. n3D × t | yes |
| E-04, I-1 surface carriers | ≤1.6×10^13 cm^-2 | same | 2 × kF²/4π, kF = 0.1 Å^-1 | yes |
| E-01 5 nm wire | ρ 450 µΩ·m; 6 MΩ; 2.4 kV | ≈430 µΩ·m; 5.7 MΩ; 2.3 kV | Fig. 2B; 8.6×10^4 Ω × 66.7; × 0.4 mA | nearly; corrected |
| E-01 expected signal at 20 µA | ≈0.2 µV | 0.22 µV | 11 µV/mA × 0.02 mA | yes |
| C-05 leakage estimate | 14 kΩ, 10 V, 10 nA, 0.1 mV | 13.9 kΩ, 9.7 V, 9.7 nA, 0.14 mV | 208 Ω × 66.7; × 0.7 mA; / 1 GΩ; × 14 kΩ | yes |
| A-03 in-plane a | 4.37 Å (summary 4.36) | 4.37 Å | d = 3.202 Å; 4/(3a²) = 0.06993 | summary corrected |
| B-09 channels; Fig. 4 reference line | 1.07; — | 1.07; line labelled 1/2π drawn at −0.19 | 0.17 × 2π; ticks 147 px per 0.1 at 400 dpi | line position added |
| D-05 | 2.5×10^4 | 2.5×10^4 | 100 mV / 4 µV | yes |
| D-06 units | s^-1 m^-1 | same | C s × J^-1 m^-2 × m² s^-2 × V m^-1 | yes |
| B-04 Hall densities | 1.5, 3.4, ≈7×10^15 cm^-2 | same | 1/(e dRxy/dB), published Fig. S7 | yes |

## 3. Quotations

All 42 claim texts were matched against the paper's text: 36 exact, 4 as words only (B-01, B-06, B-09, E-06) and 2 not found (E-04, F-04). All six were read against the layout text and are verbatim; the differences are hyphenation and symbols. Source quotations were read against the sources (section 1).

## 4. Consistency

Before correction no claim differed between block, synthesis and `claims.json`. `claims.json` was rebuilt from the blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The wording is only "consistent with" a trivial insulating phase | yes: no gap or topology probe, ordinary explanations open | none | — |
| E-03 | α and ΔV fall together with thickness | yes | none | — |
| E-04 | A plateau above 20 nm is what surfaces would give | yes: a bulk spin-diffusion length gives the same | none | — |
| D-02 | The gap to Pt (300-fold or more) exceeds any resistivity ratio | partly | answered with evidence: Pt points are thermal data, and are scaled about 100-fold differently from the SrIrO3 points relative to the source | — |
| D-03 | Differencing the two states removes resistance-related offsets | yes: the signal itself scales with ρ (Methods 0.3) | none | — |
| D-01 | Similar voltage with the same method suggests similar efficiency | yes | none | — |
| D-04 | Some devices match or exceed SrIrO3 | yes, in the narrower form | none | — |
| C-01 | Current reversal and second harmonic exclude heating | yes: leakage remains | none | — |
| C-05 | The signal falls for thin films, opposite to leakage | yes, noted in C-01 and I-3 | none | — |
| A-07 | Sputtering is scalable and the films are oriented | yes | none | — |
| B-02 | The paper also offers strong localization or a gap for the 5 nm film | no | severity lowered to Minor | p.7, "pointing to a regime of strong localization or gap opening"; p.13, "enhanced disorder and possible gap opening". No abstract or conclusion statement rests on weak localization |
| B-05 | The paper itself says the bulk cannot be avoided (p.9) | yes: the abstract goes on to claim surface dominance | none | — |
| E-01 | The claim says "above 10 nm", and 15–60 nm points are large | partly: the block and I-4 objected at 10 nm, which is not "above 10 nm" | wording of the objection corrected; verdict and severity kept for the missing drive conditions at 5 nm | — |
| E-05 | The paper says the voltage is the net of surface and bulk | no | severity lowered to Minor | p.9, "the net effect from surface and bulk"; Methods 0.3, origin may be either. No abstract or conclusion statement rests on bulk transport; the conflict with the abstract is counted under E-04 |
| E-06 | The BiFeO3 loops are unchanged at low thickness | yes: this does not show the injector current | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major although the paper offers the consistent reading and nothing rests on it | Minor; moved from issue I-5 to the minor list | group_B, synthesis | B-02 | severity only |
| 2 | E-05 rated Major although no conclusion rests on it | Minor | group_E, synthesis | E-05 | severity only |
| 3 | B-09 Contradicted: a coupled single channel can involve both surfaces, so the value does not refute the sentence | Unsupported | group_B, synthesis, ref_28 | B-09 | Contradicted → Unsupported |
| 4 | Fig. 4 line labelled 1/2π is misplaced; not noticed | added | group_B, synthesis | B-09 | no |
| 5 | E-01 and I-4 called the 10 nm value a failure of "above 10 nm" | reworded around the 15 nm point | group_E, synthesis | E-01 | no |
| 6 | 450 µΩ·m and 2.4 kV | 430 µΩ·m and 2.3 kV | group_E, synthesis | E-01 | no |
| 7 | SrIrO3 points said to be unmatched; unequal scaling of comparison series not noticed | 0.5 and 1 µm matched to electrical series; scaling observation added | group_D, ref_26, synthesis, methods | D-02, D-04 | no |
| 8 | "40-fold at 2 µm" | about 30-fold at 2 µm | synthesis | D-04 | no |
| 9 | Efficiency 0.18 in the reference 26 deep-dive | 0.23 | ref_26 | D-01 | no |
| 10 | Author correction cited without an entry, as unopened | opened; C-011 added | synthesis, citations | references | no |
| 11 | Three supporting quotations too weak | replaced | citations | — | no |
| 12 | A-01 "about 1.2%", A-03 "4.36 Å", B-06 order of the two densities, B-08 "uncertainty not reported" (Fig. 4 draws a bar) | fixed | group_A, group_B | A-01, A-03, B-06, B-08 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The D-02 identification of the Pt points rests on the preprint of reference 26 (arXiv:2306.02185v1); its published version was not opened.
