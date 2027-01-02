# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Han et al., PRL 119, 077702 (2017) | full_text (arXiv v1) | error | unsupported | E-05 turned one comparison (1.2 Ω against 1.4 Ω) into a general rule; wording narrowed to what the source reports |
| C-009 | Wu et al., PRL 123, 207205 (2019) | none | could not open | none | Kept as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-010 (8 sources). The record lookup matched 9 of 10 entries; C-004 is a software package without a DOI, and its scattering lengths were reloaded from the installed copy (2.1.0). C-007's title was not in the reference string in a form the script could compare; the record (Ye, Nano Letters 2022) agrees. Supporting passages for C-001, C-002, C-003, C-005, C-006, C-007, C-008 and C-010 were found again in the downloaded copies. C-001 also states TN ~ 307 K, which C-01 uses.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, layer spacing | ≈1.0 nm | 1.02 nm | bright lines 67.5 px apart on the Fig. 1a raster; 5 nm bar = 329.6 px | yes |
| A-01, septuple thickness | 1.36 nm | 1.363 nm | 40.88 / 3 Å | yes |
| B-01, NSLD of MnTe | 0.39e-4 nm^-2; ratio 5.6 | 0.38–0.39e-4; 5.6 | (−3.75 + 5.68) fm × 2 / 100 Å^3; 2.15 / 0.386 | yes |
| B-01, Bi2Te3, Sb2Te3, Al2O3, Cr2Te3 | 2.01, 1.76, 5.72, 2.01 | 2.02, 1.76, 5.71, 2.11 | periodictable at assumed densities (Cr2Te3 at 7.0 g cm^-3) | yes, within the density assumed |
| B-02, right axis of Fig. 1b | scaling not stated | right axis = unscaled SLD | 1000 emu cm^-3 → 2.85e-4 nm^-2; axis ratio read from the figure 2.90 | resolved; wording changed |
| B-02, MnTe moment | 42 emu cm^-3 | 41 | plateau 1.17e-4 / 10 / 2.853e-4 × 1000 | yes |
| B-02, canting moment | 7 emu cm^-3 | 7.4 at 6 T (about 5.6 at 4.5 T if linear) | 0.04 × 9.274e-24 × 2 / 1.0e-28 | yes |
| E-05, 200 K field swing | 2.7 ± 0.3 Ω | 2.6 Ω | 21 px at 8.07 px/Ω between the ends of the 200 K curve | yes; 2.6 now used |
| E-05, 200 K current step | 3.45 Ω | 3.45 Ω | about 13.72 − 10.27 | yes |
| C-08, magnetization from Eq. (3) | ≈1900 emu cm^-3 | 1.9e6 A/m for 6.5 Ω; half for a 3.25 Ω amplitude | 6.5 Ω × 10 nm / (µ0 × 2.71e-8 m^3/C) | yes as an order; range now given |
| E-02, resistivity | 2 mΩ cm | 2.0 | 6 kΩ × 10 nm × 10/30 | yes |
| C-09, fit | T* ≈ 137 K, H0 ≈ 0.86 T | 137 K, 0.857 T | two-point solution | yes |
| Methods, PNR thicknesses | MnTe 5.2 against ≈15.5 nm; stack 4.5 against ≈6.2 nm | same | dashed lines of Fig. 1b; labelled bands of Fig. 1a against the scale bar | yes |

## 3. Quotations

All 38 claim texts were matched mechanically against the paper's text: 33 exact, 3 as words only (B-05, C-03, F-02) and 2 not found (C-06, D-03). The five were compared by hand with the extracted lines; figure labels, a page number or symbols break the match, and the wording agrees.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The verdicts and severities in the synthesis table were updated for the seven claims changed below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Figs. S1 and S2 may show septuple layers | yes: the main-text labels do not, and the figures were not supplied | none | — |
| A-02 | Interdiffusion is expected | yes | none | — |
| A-03 | One SL/QL label is close to MnTe, and "at the interface" may mean the film grown on it | no | verdict lowered to Unsupported, blocked by A-01 | Fig. 1a: label second from the bottom; the failure is that of identification |
| B-01 | A flat fitted profile is what the data gave | yes | none | — |
| B-02 | The boundary tail is the proximity moment | yes: tail only, no uncertainty band | none | — |
| B-03 | Bi2Te3-buffered films were also grown | yes | none | — |
| B-05, B-06 | The Hall loops show perpendicular anisotropy independently | no | severity lowered to Minor | Fig. 2b, p.4: remanent loops under out-of-plane field to 100 K, so the conclusion stands |
| C-07, C-11, C-12 | The buffer is only a thin seeding layer; ref. [20] saw the interface effect | yes: untested alternative; no hysteresis at 200 K; no layer control | none | — |
| D-01 | The paper says the surface states depend sensitively on band alignment | no | severity lowered to Minor | p.4, "sensitively depend on the band alignment (see Fig. 3b-d)"; the conclusion carries that condition |
| D-02, D-03 | The model is declared simplified (p.5) | yes: the caveat does not cover the switching temperature or the unshown gap, which the text still asserts | none | — |
| D-04 | Moments do appear in the panel labelled PM | partly | verdict lowered to Unsupported | Fig. 3d shows the moments; what is not shown is that the run represents a paramagnet |
| E-01 | Fig. 4 shows field-free two-state switching | yes, now stated | none: the surviving statement is not spin-orbit switching by a magnetic interface, so Critical stays | — |
| E-03, E-04 | Fig. S9; an in-plane bias would not shift out-of-plane loops | yes | none | — |
| E-05 | A pinned moment that ±2 T cannot reverse could give a step larger than the field swing | partly | verdict lowered from Contradicted to Unsupported | p.5 proposes an interface-stabilized moment; the data do not exclude it, and do not show it |
| E-07 | Switching persists to 200 K | yes | none | — |
| F-01, F-02 | The constituents are topological materials | yes | none | — |
| F-03 | Field-free switching with two zero-current states is shown up to 200 K | partly | verdict Partially Supported, severity lowered to Major | Fig. 4, p.5: the conclusion survives for switching up to 200 K, without "near room temperature" or the mechanism |
| C-01 to C-14 not listed, E-02 | not Critical or Major | — | — | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 treated the 200 K mismatch as a strict contradiction, though a field-immovable moment would not appear in the swing | Reworded as unreconciled; synthesis summary and I-1 updated | group_E, methods, synthesis | E-05, E-01 | yes, E-05 |
| 2 | E-01 inferred that 16 T must reorient a moment with sub-tesla coercivity; coercivity does not bound the anisotropy field | Rewritten | group_E | E-01 | no |
| 3 | Source C-006 generalized | Narrowed | group_E, citations, synthesis table | E-05 | see 1 |
| 4 | Fig. 1b right-axis scaling left open | Resolved from the unit conversion | group_B, methods, synthesis | B-02 | no |
| 5 | A-03 verdict too strong | Lowered | group_A, synthesis | A-03 | yes |
| 6 | D-04 verdict too strong | Lowered | group_D, synthesis | D-04 | yes |
| 7 | B-05, B-06, D-01 rated above what the paper's other evidence or caveats allow | Severity lowered; moved to minor points; issues renumbered | group_B, group_D, synthesis | B-05, B-06, D-01 | no |
| 8 | F-03 rated as if no narrower form stood | Partially Supported, Major | group_F, synthesis | F-03 | yes |
| 9 | Blocked-by listed for claims that fail on their own evidence | Removed | group_C, group_E, group_F | C-12, E-01, E-06, E-07, F-01, F-02, F-03 | no |
| 10 | ΔRAHE is called remanent in the text and magnitude in the caption; not noted | Noted | group_C, group_E | C-11, E-05 | no |
| 11 | Smaller wording: "septuple layers" for the labelled region in PNR; moment "varies like the buffer's" | Tightened | group_B, synthesis | B-02, B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the form that was in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. [38]), cited only as one of the paper's current-density benchmarks; no verdict rests on it.
