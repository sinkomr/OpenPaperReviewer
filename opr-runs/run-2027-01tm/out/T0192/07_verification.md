# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every outside source cited in phases 1 to 6 has an entry in `citations.json`. None is an error and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-009 (9 sources). Records: `verify_citations.py` reports 9 matches (C-009's reference has a shortened-title warning; first author and year agree). Quotations: all nine were matched in the downloaded copies (C-001 by eye, because its two-column layout defeats a plain match). Source statements behind Critical and Major findings (C-001, C-002, C-003, C-004, C-007) were re-read in context. Two statements drawn from them were too broad and are corrected in section 6.

Arxiv:2501.16498v1 pages 11 and 15 were rendered and looked at. Its Fig. 4b is visibly the same plot as Fig. S4 (0°, 10°, 20°), and its text there names a 130 nm film. Its Fig. 3e shows the same traces as Fig. 2a: digitised extrema at 10, 50, 70 and 90 V agree within about 0.05 field units, and 0 V agrees by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | extrema 1.09/1.37 and 1.08/1.35 ps | 1.097/1.367 and 1.080/1.354 | independent colour-match digitisation of the embedded Fig. 2 image | yes |
| D-01, I-1 | lag 0–20 fs; r 0.96–0.995 | 5–20 fs; r 0.973–0.994 | cross-correlation, all nine voltages | yes |
| D-01, I-1 | FFT phase within 16° | within 23° | 1–2.5 THz, second digitisation | restated as 25° |
| D-04, D-07, I-1 | S3 −0.14 to 0.01; χ ≤ 4° | S3 magnitude 0.04–0.18; 0.06 at +10 V | analytic signal | restated as at most 0.2 and 6° |
| D-11, I-1 | advance 0.16–0.18 ps | 0.155–0.18 ps, all eight Fig. 3 panels | best shift against digitised Fig. 3 points; median distance 0.021–0.036 shifted, 0.20–0.36 unshifted | yes |
| D-04 | largest possible χ about 41° | 41.4° | asin(sin 1.46π)/2 | yes |
| B-01 | 57% and 43% | 57.0%, 43.5% | 1−0.89/2.07; 2.97/2.07−1 | yes |
| B-01 | 54% and 48% from traces | 55% and 48% | peak-to-peak 2.04→0.91; 1.98→2.94 | yes, within digitising error |
| D-03, D-10 | crossings near 24 V and 23 V | 25 V, 23 V | 10+40×0.08/0.21; 10+40×0.07/0.22 | yes |
| D-08 | ψ 94°, 112°, 176° | 93.7°, 111.5°, 176.5° | ½ atan2(S2, S1) | yes |
| E-01 | 0.43 against 0.62 at +90 V; 0.50 against 0.67 at +70 V | 0.62, 0.67; 0.74 against 0.71 at +50 V | (n0/n)^(2/3), C = 18 µF/m², 15 nm | yes; agreement reaches +50 V, not +10 V |
| E-02 | 0.55–0.56 | 0.57 | self-consistent depth about 11.8 nm | restated |
| E-03 | negative density at −90 V | Δn 4.85×10¹⁷ > n0 3.3×10¹⁷ cm⁻³ | printed C_ox (units fixed), 40 nm | yes |
| B-06 | λ_TF 14.6 nm; ΔE_F 43 meV | 14.6 nm; 43 meV | two-node g(E_F), ε_r = 36 | yes |
| A-06 | Δk ≲ 6×10⁷ m⁻¹ | 5.8×10⁷ m⁻¹ | I = F/τ, E = √(2I/cε0) | yes |

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 37 of 38 claim texts matched exactly. D-01 did not, because "phase-locked" breaks across a line; checked by hand in the Abstract (p. 5 states the same in other words). Short paper quotations used in the scrutiny blocks and this log were matched.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; `build_claims.py` reports 0 problems. The synthesis appendix was edited with the blocks, and `validate_review.py` was run on the result.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01, D-02 (Critical) | δ was computed by FFT (Methods, Fig. 2f); Fig. 3 and 4 agree with it; Fig. 2 may be plotted without a time-zero correction; [20] reports a ±π/2 shift | partly | confidence High to Medium; verdict and severity kept. No such correction is stated, and an FFT of the plotted pulses gives about 0 | — |
| D-04, D-07 (Critical) | Fig. 3, 4 and S5 show near-circular light | yes, I-1 | confidence Medium; kept, as they rest on the undocumented offset | — |
| C-04 (Critical) | helicity fit (Fig. S2), angle independence (Fig. S3b) and constant E_XZ exclude drag and thermal terms | yes, after correction | photon drag removed as a main alternative; Murotani's different regime stated; kept, because field-assisted and photocarrier currents are not tested | — |
| E-03, E-05 (Critical) | the model matches the data up to +50 V | yes, E-01, I-3 | kept: the curve does not follow from the SI integral and no pocket or node is measured | — |
| A-02 (Major) | Eq. 1 concerns curvature at the excited states, not total flux | yes, Alternatives | kept: the stated reason is dilution of the enclosed flux (p. 3), and no state-resolved calculation is given | — |
| A-03 (Major) | S4 is a Taylor expansion | yes | kept: expanding S3 gives the opposite sign | — |
| A-05 (was Major) | the claim says "largely"; [20] is acknowledged as previous work | partly | severity lowered to Minor | p. 4, "as discussed in our previous work"; only a statement of what is new is needed and no result changes |
| A-06, C-01 (Major) | theory [18, 19] and the S2 cancellation | yes | kept: neither is tested under bias | — |
| B-01 (Major) | the Fig. 2a trough falls by about 58–60% | now yes | noted in block; kept, since the paper's measure is peak-to-peak and the headline rule applies | — |
| B-02 (Major) | E_XZ is flat to ±4% in Fig. 2e | yes | kept: Fig. 2d does not match Fig. 2e | — |
| D-03 (was Major) | the paper says "approximately" equal at 10 V | no | Partially Supported, Minor | p. 7, "approximately equalize"; ratio 1.08 moves χ by under 1° |
| D-06 (Major) | tuning need only move the state on the sphere | yes | kept | — |
| D-08 (was Major) | the main text already says the ellipse goes from vertical to horizontal | no | severity lowered to Minor | p. 10 and Fig. 1e; only the SI S6 sentence is wrong |
| D-10 (was Major) | 10 V is the sampled optimum | partly | severity lowered to Minor | Fig. 4a: highest sampled χ at 10 V, about 1° from the limit set by δ |
| D-11 (Major) | loops include a delay correction | yes | confidence Medium; kept | — |
| E-01 (Major) | p. 7 states a slight deviation above 50 V | partly | verdict to Partially Supported; severity kept | the caveat is at p. 7, but SI S7 concludes quantitative agreement over the full range and ignores it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Murotani's result was presented as if it applied to this experiment | 9 µm pump, THz-probe Hall response stated | group_A, group_C, synthesis, citations | A-06, C-04 | no |
| 2 | Photon drag (Cheng) was offered as an alternative for E_Y; that drag reverses with angle and E_Y does not | removed as a main alternative, limit stated | group_C, synthesis, ref_25 | C-04 | no |
| 3 | [20]'s rise of the D percentage was reported without its explanation | added that [20] ascribes it to the fall of C | group_C | C-01 | no |
| 4 | Digitisation figures were tighter than a second digitisation supports | 25°, S3 at most 0.2, wider distance range | group_D, synthesis | D-01, D-04, D-07, D-11, D-12 | no |
| 5 | Defence pass outcomes | see section 5 | groups A, D, E, synthesis | A-05, D-01–D-04, D-07, D-08, D-10, D-11, E-01 | D-03, E-01 |
| 6 | E-01 said agreement ends near +10 V | +50 V | group_E, synthesis | E-01 | yes (with 5) |
| 7 | E-02 estimate 0.55–0.56 | 0.57 | group_E | E-02 | no |
| 8 | Panel matches were by eye only | pages rendered; Fig. 2a extrema compared | group_A, group_C, ref_20, methods, synthesis, citations | A-05, C-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as arXiv versions, as noted in `citations.json`. Which of Fig. 2 or Fig. 3 gives the true relative timing cannot be decided from the paper.
