# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none that a finding rests on could not be opened. All 11 records match on identifier lookup. The recorded quotations of C-001 to C-009 were found in the downloaded preprint texts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Zmuidzinas 2012 | metadata | could not open | none | added to the table as unverified; no finding rests on it |
| C-011 | Pippard 1950 | metadata | could not open | none | added to the table as unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources). Access for C-007 and C-008 lowered to abstract, since only the abstract and passages were read. No open copy was searched for C-010 and C-011.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | Eq. 19 gives suppression for smaller positive β | same | dE/dx at x = 0 is +E from Eq. 15, dE/dQi^-1 is -2 Qr E, so the ratio is (1 - 2 Qr E/β)/(1 - E), below 1 for β < 2 Qr | yes |
| B-06 | B9 off by a factor of 2 | same | B7 and B8 in B4 give (V/2) × (κc/2) = κc V/4, against κc/2 in B9 | yes |
| D-01 | gains 1.6, 8.2; ratio 5.0 predicted, 5.2 fitted | 1.64, 8.2; 5.0; 5.2 | L = 1.95 E at Qr x = -0.4; √(1.2e-15/4.5e-17) | yes |
| D-03 | slow time = gain × ring time; 50-60 µs | time ratio is not the gain; about 50 µs | λ = κ(-1/2 + √(-y² - 2yE)), y = -0.4: ratios 1.0, 9.5; 0.5 ms / 9.5 = 53 µs, 2 ms / 40 = 50 µs | no, corrected |
| C-02 | τ ratio about 1.5 × gain, 24 | 1.2 to 1.5 × gain, 20 to 24 | same eigenvalues, y from -0.4 to -0.29 | partly, corrected |
| E-02 | LED line up about 16 in amplitude | 16 | √((6e-14 - 1.2e-14)/(2.4e-16 - 5.5e-17)) | yes |
| E-04 | 1 % shift change gives 15 % gain change | 15 % | L/(1 - L) = 0.9375/0.0625 = 15 | yes (at fixed x) |
| A-04 | jumps at Pg/Pg,c 1.92 and 1.48 | 1.93, 1.48 | roots of 12y² + 9.6y + 1 = 0 | yes |
| D-02 | plateau above data near 10 Hz | above data at 15 to 40 Hz; not clearly at 10 Hz | Fig. 8 rendered at 400 dpi | no, corrected |

## 3. Quotations

The claim check matched 23 claim texts exactly and 4 as words only (B-02, C-02, C-03, D-07). B-01, E-06 and E-08 were not matched mechanically. All seven were checked by eye or in the layout text and agree with the paper at the stated locations.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for E-04 and E-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The caption states upward sweeps, five resonators, weighting and a stability criterion, and Fig. 8 shows a gain of this order | partly | kept Major; what the caption states is now said. Estimator, calibration, reference state and meaning of ± are still not given | — |
| E-04 | The claim is that the strength is chosen by the excitation; Figs. 7 and 8 do that; no robustness is claimed, and the stability cost is stated | no | verdict raised to Supported, severity removed; robustness kept as a minor note | Fig. 8 caption (states set by tone location and Pg); Fig. 7 measured row and caption (80 % stability criterion); Sec. IV ("trades bandwidth and stability margin for low-frequency gain"). The claim is about selection, which these show |
| E-06 | Sec. III predicts two signatures and Fig. 8 shows both; the middle-state gain agrees with the model | partly | kept Major (the stated verification must be read as qualitative or given an overlay); confidence lowered to Medium; agreement now stated in I-2 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 finding went beyond the claim as written | Supported; issue I-3 removed | group_E.md, 06_synthesis.md, 05_methods.md, claims.json | E-04 | yes: Partially Supported/Major to Supported |
| 2 | E-06 confidence | Medium | group_E.md, 06_synthesis.md, claims.json | E-06 | no |
| 3 | Time-constant estimate equated slowing with gain | Eigenvalue calculation | group_D.md, 06_synthesis.md | D-03 | no |
| 4 | τ/τ0 to gain factor given at the critical point only | Range given | group_C.md | C-02 | no |
| 5 | Where the high-drive fit departs from data | 15 to 40 Hz | group_D.md | D-02 | no |
| 6 | Access level of two sources; two cited works missing from the table | abstract; C-010, C-011 added | citations.json, 06_synthesis.md, ref_13.md, ref_14.md | none | no |
| 7 | Novelty over earlier work said to include maps without qualification | maps in driven-state coordinates | 06_synthesis.md | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011, on which no finding rests; C-010 is the paper's basis for Eq. 1 and I*, which this review did not check against it. The review's mention of two web searches for follow-up work was not repeated in this phase.
