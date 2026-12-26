# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`: 9 match; 4 differ only on the year (C-003, C-010, C-011 had no year in the reference text, now added; C-006 gives the published year 2026 against an arXiv identifier dated 2025); C-005 (patent) has no DOI or arXiv identifier and was checked against its front page. The correction entry on C-004's record is noted in the citations table. Quotations and attributed statements were checked against the copies downloaded in this run.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Zhang et al., arXiv:2002.10653 | full_text | error | unsupported | patched: cited for flux-pulse gates only. Its reset uses 15 µs drives through the readout resonator and its readout is microwave-based, so "flux-pulse-only reset" was wrong. No verdict rested on it. |
| C-014 | Zener 1932 | metadata | could not open (text not opened) | none | kept as unverified; F-03 uses a derivation written out in its block. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013 (12 sources).

## 2. Numbers

Fig. 2D was digitised again from a 600 dpi render by colour, with the axes calibrated on the decade ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1: median errors | 5.3×10⁻³, 2.4×10⁻² | 5.26×10⁻³, 2.43×10⁻² | CDF = 0.5 | yes |
| B-01: quartiles (Phase 0) | 2.9-11.8×10⁻³; 1.3-4.3×10⁻² | 2.9-11.7×10⁻³; 1.27-4.24×10⁻² | CDF = 0.25, 0.75 | yes |
| I-1: plotted means | 1.3×10⁻², 4.0×10⁻² | 1.30×10⁻², 4.01×10⁻² | position of dashed lines | yes |
| B-01: fraction with |1⟩ error < 1% and < 2% | 0.15; 0.43 | 0.16; 0.44 | CDF read | yes |
| B-01: shown device in Fig. 2D | best few percent in |1⟩ | CDF(4.3×10⁻³) ≈ 0.01 | CDF read | yes |
| B-03: fidelities | 99.5/97.6; means 98.7/96.0; average 98.5 | same | (99.47+97.57)/2 = 98.52; (98.70+96.00)/2 = 97.35 | yes (wording "median of medians" corrected) |
| B-05 | 99.73% | 99.73% | 1 − (1.1+4.3)/2 ×10⁻³ | yes |
| G-02, I-3 | 3.2, 5.9, 3.7, 2.7 | 3.20, 5.87, 3.73, 2.67 | 48, 88, 56, 40 ns over 15 ns | yes |
| E-04, I-2 | 15 ns | < 16 ns | 10+2.5+2.5+(<1) | yes |
| A-05, I-4 | 110-420 µs; 10-50% | 105-419 µs; 12-45% | T1 = 2×10⁵/(2π·18.5 GHz) = 1.72 µs; divided by (g/11.7 GHz)² for g = 1.5, 0.75 GHz; rate over 1/50 µs | yes |
| B-07 | 1.2 ns | 1.19 ns | 5.5 ns / ln 100 | yes |
| F-02 | 1.6×10⁻³ | 1.57×10⁻³ | 10 ns / (2×10⁵ / (2π·5 GHz)) | yes |
| F-03 | about 4×10⁻³ | 4×10⁻³ | 4 × π²g²/ν with ν set by π²g²/ν = 10⁻³ | yes |
| F-06 | 2.50; 0.082 | 2.50; 0.082 | h·6.77 GHz/(k·130 mK); e^(−2.50) | yes |

## 3. Quotations

All 45 claim texts were matched against `flow.txt`: 37 exactly, 2 (B-08, F-02) as words only, 6 not found (B-10, C-02, D-01, F-04, F-05, G-05). The eight were read by hand in the text; each is verbatim apart from line, column and page breaks and symbols. All claims with Major severity matched by program. The short paper quotations in the Major blocks were compared with the text and are verbatim.

## 4. Consistency

`build_claims.py` found no mismatch between the blocks and `claims.json` (0 problems), before and after the changes. Synthesis table and blocks agree after the B-11 and B-12 changes. Appendix B was updated for C-011.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | ">99%" is what was demonstrated; Fig. 2D shows the whole distribution openly | yes: the abstract does not restrict the value to selected devices | none | — |
| B-02 | Fig. 2C caption gives 10 ns for both operations; Δ steps may be fast or overlapped; amplification is counted separately | partly | answered with evidence in the block; severity kept | — |
| B-03 | "approaching 99%" matches the average of the two medians, 98.5% | no | answered: "consistent" fails on the spread; a quarter of devices have |1⟩ error above about 4% | — |
| B-11 | p. 5: adiabatic methods work at any CQ frequency between min. gap and USS | partly | answered in the block; verdict and severity kept; confidence High to Medium, since experts may weigh the design argument differently | — |
| B-12 | The claim concerns SPAM, not gates; preparation and projection are ramp-only; an ADC path exists and was used | no | severity lowered, Major to Minor; confidence Medium | p. 1 (sentence on the SPAM architecture), Figs. 2A and 3A (flux ramps only), p. 6 ("We successfully performed readout with both methods"). The architecture claim survives; what remains is to state the chain per figure. The missing ADC data stay counted under E-04. |
| C-01 | "could be performed in 10 ns"; legs may overlap or be done in advance | partly | answered in the block | — |
| D-06 | T1 = 50 µs and T2* = 24 µs show the qubit stays coherent | yes, as the narrower form | answered: p. 2 words the claim as "maintaining the coherence time", a comparison | — |
| E-04 | p. 6: readout was performed with the ADC, in 15 ns | yes: no ADC data, timing or error are shown | none | — |
| G-02 | 15 ns is quantum-to-digital time; dispersive windows omit ring-down and processing, so a tenfold gap is plausible | only partly | answered and reworded: a tenfold gap is neither shown nor ruled out; verdict and severity kept | — |
| G-03 | Compatibility is a property of the signal type; wide margins (Figs. 2B, 2C) tolerate a DAC | no | answered in the block; severity kept, confidence already Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-011 cited for flux-pulse-only reset and control | gates only; reset and readout use microwave drives | 01, 06, citations.json | none | no |
| 2 | B-12 faulted the claim for not covering gates, and was rated Major | gates removed from the finding; Major to Minor | group_B, 06, claims.json | B-12 | severity only |
| 3 | G-02 compared a quantum-to-digital time with pulse windows as if a tenfold gap were excluded | like-for-like caveat; "not shown" instead of "not ten times" | group_G, 06 | G-02 | no |
| 4 | "median of the two states' medians" | average of the two medians | 06 | B-03 | no |
| 5 | F-04 had not converted the Zanuz values | slopes read and converted; summary updated | group_F, 06, citations.json | F-04 | no |
| 6 | Earlier resonator path said to have "needed" 80 ns | it reported 98.6% with 80 ns | group_E, 05, 06, ref_12 | E-04 | no |
| 7 | Contents of unopened refs [7, 8] described as fact | marked as judged from titles | group_G | G-05 | no |
| 8 | Defence-pass replies missing from Major blocks | added | group_B, C, D, G | B-02, B-03, B-11, C-01, D-06, G-02, G-03 | B-11 confidence only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (Zener 1932), named only as the origin of the Landau-Zener expression in checklist item P-16; no verdict rests on it. Paper references [7, 8] and [26] were not opened; no verdict rests on their content.
