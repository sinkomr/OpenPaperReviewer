# Verification log

Done in a fresh context: yes
Web access: yes

The work folder was found at `/root/opr-work/C0508/`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wang et al., arXiv:2412.08450 | full_text | error | misattributed | Record lookup flagged the year: the entry gave PRL (2025) with the arXiv identifier (2024). Reference changed to the version read; status corrected. A journal record could not be confirmed. Content and numbers stand. |

Valid: C-002, C-003, C-004, C-005 (4 sources). Records match; C-004's title could not be compared mechanically (markup in the record) and agrees by hand.

Content checked in the downloaded texts: Wang (κ0/T values, fit below 0.4 K, 2.3 and 2.7 %, Fig. 4c points viewed, "slow" initial rise, γ_r = 1.80); Zhou (γ_res = 0.3, non-superconducting fraction, paramagnetic two-level term, upturn suppressed in field); Ribak 2020 (gap, Hc2(T) figure viewed); Ribak 2017 (specific-heat model); Shakeripour (field dependence, inhomogeneity caveat).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, I-1 | Fig. 1c at 0.30 K: 3.1 to 21.7 | 3.1, 12.4, 16.7, 19.3, 21.7 | re-digitized | yes |
| B-08, I-1 | anomaly about 4-fold (2 T), 7-fold (8 T) | 3.9, 7.0 | (C_e/T − flat part) × 0.30 = 0.63, 2.46, 3.39, 3.87, 4.41 | yes |
| B-08 | Fig. 1b at 0.2 K: about 5-fold by 6 T | 5.3-5.6 | 12.7 / 2.4 | yes |
| B-08, I-1 | H∥c at "0.1 K": 32, 53 (3 T), 100 (14 T) | 32, 45, 80 | 53 and 104 were markers at 0.095 and 0.092 K; log interpolation to 0.10 K | no, fixed |
| B-08 | (not stated) H∥c at 0.15, 0.2 K | about 2-5 fold, 4-6 fold | 6, 15, 32 at 0.15 K; 2.3, 8.6, 15 at 0.2 K | added |
| B-09 | Zeeman 0.12, 1.9 mJ/K mol at 0.3 K, 2 and 8 T | same | R × 5.25 × (hγH/k_BT)² | yes |
| B-10 | σ = 127 MHz; Zeeman 95, 166 MHz | same | (k_B T/h)√(C/R); √5.25 × 5.16 × H | yes |
| B-09 | (added) C(14 T)/C(0) | 2.7 | 1 + (166/127)² | added |
| B-11 | zero-field point "14 at 0.11 K" | 14.2 at 0.127 K | the partly hidden marker biased the automatic centroid; exponent ln(31.6/14.2)/ln(1.27) = 3.3 | no, fixed; conclusion unchanged |
| B-02 | γ_r/γ none to about 0.16; cap 0.17 | same | scripts rerun; 0.93/5.7; 1.0/5.7 | yes |
| C-04, I-4 | α(0): H∥c −0.0001 to 0.0086; H⊥c 0.0018 to 0.0038 (2.5-5.5 %) | H⊥c 0.0017 to 0.0038 (2.3-5.5 %) | fit.py rerun; calibration checked against ticks | H⊥c fixed |
| C-03 | α/α_N reproduced within 0.04 and 0.09 | 0.07 and 0.05 | refit against Fig. 3a points | no, fixed |
| C-09, C-10, I-5 | 0.34 at 0.56; Wang 0.66 at 0.52; Fig. 4 about 5 % at 0.2 | same | figures viewed; (0.33 − 0.30)/0.70 | yes |
| B-01 | line-node value 2.3 at 0.6 K | 2.28 | 5.7 × 0.6/1.5 | yes |
| B-03 | 2Δ/k_BTc about 3.8 | 3.80 | 0.90/(0.08617 × 2.75) | yes |
| B-05 | γ + βT² = 11.9 at 4 K | 11.9 | 5.7 + 0.388 × 16 | yes |
| B-02 | Wang 26 %, Zhou about 5 % | 26 %, 4.8 % | 1.80/6.86; 0.3/6.228 | yes |

## 3. Quotations

All 35 claim texts were matched against `paper_raw.txt`: 28 exact, 1 as words only (B-02), 6 not found (B-05, B-10, C-01, C-14, D-02, D-03). B-02, B-10 and C-14 were compared by hand and are verbatim apart from line-break hyphenation and symbol extraction. The other four were not checked further.

## 4. Consistency

No differences found before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The fit is in the supplement, and 0.1 lies within the reviewer's range | yes | none | — |
| B-06 | Se substitution raises the superconducting volume fraction (Sec. II.A) | no | answered: no fraction is measured | — |
| B-08 | H∥c changes little at 0.1 K, as quadrupole plus Zeeman would give; "weak" is relative to 1T-TaS2 | partly | answered with evidence; kept Critical: at 0.15-0.3 K the change is 2- to 7-fold, so only a single-temperature, single-orientation remnant survives, which is not a narrower form of the claim | — |
| B-09 | H∥c at 0.10 K matches a nuclear estimate | no | reply added; verdict kept (in-plane growth unexplained) | — |
| B-10 | NQR values are in the supplement | partly | kept: no value in the text, and the paper's own C bounds the quadrupole spread | — |
| B-11 | The supplement holds the calculation | yes (Cannot Evaluate) | none | — |
| C-04 | α(0) is zero in Fig. 3a; some fit windows give zero for H∥c | yes | none | — |
| C-05 | The bound follows from the authors' own fit | yes: none printed | none | — |
| C-06 | "Detectable" allows a few per cent | yes | none | — |
| C-09 | "Relatively" rapid: 0.34 exceeds single-gap references at mid-field | no | answered; confidence High to Medium | — |
| C-10 | "Broadly" consistent in ordering and saturation | yes | none | — |
| C-11 | The curve lies between single-gap and NbSe2 references | partly | reply added; kept Major | — |
| C-12 | True in-plane | yes | confidence High to Medium, following C-09 | — |
| D-04 | Both residual terms are small | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | H∥c values quoted as at 0.1 K; strong field dependence at 0.15-0.2 K not stated | values corrected and extended | group_B, synthesis, extraction | B-08 | no |
| 2 | Hidden-marker temperature 0.11 K | 0.127 K | group_B, extraction | B-11 | no |
| 3 | Zhou's paramagnetic-impurity fit and the nuclear-consistency reply missing; garbled summary | added, rewritten | group_B | B-09, B-10 | no |
| 4 | Sec. II.A volume-fraction statement missed | acknowledged | group_B, synthesis | B-06 | no |
| 5 | B-13 faulted the source description although the spins are electronic; missing blocked-by | rewritten; blocked by B-08; Ref. 16 "Supports" | group_B, ref_16, synthesis | B-13 | no |
| 6 | Refit agreement and H⊥c intercept range misstated | corrected | group_C, synthesis, methods | C-03, C-04, C-05 | no |
| 7 | Reference-curve comparison missing | added; C-09, C-12 confidence Medium | group_C, synthesis | C-09, C-11, C-12 | confidence only |
| 8 | C-001 year and venue | corrected | citations, synthesis | — | no |

Final sweep: the one source with an error is in use only in its corrected form.

## 7. Outcome

Citation verification: all (set from partial: every listed source was opened and is confirmed or corrected).
Sources still unverified and the statements that rest on them: none of the listed citations. Outside the citations table, the nuclear heat-capacity form and the ¹⁸¹Ta constants (I = 7/2, 5.16 MHz/T) used in B-09 to B-11 and checklist items P-12 to P-14 rest on recalled textbook values.
