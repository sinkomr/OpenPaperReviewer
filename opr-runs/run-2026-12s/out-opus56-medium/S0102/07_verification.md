# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-011 (9 sources). All nine records matched in the identifier lookup. The passages used were re-read in the fetched full texts; C-005 and C-007 in the abstracts held by OpenAlex. Two points of use were refined, without a citation error: C-001 calls the total Ho moment "nearly saturated" at 8.1 K, which the review had left out (E-02), and the recorded quotations for C-001 and C-011 were replaced by ones that support the review's statements more directly.

## 2. Numbers

The muon gyromagnetic ratio is 0.08516 rad per µs per G, or 0.013554 MHz per G. Curve values were read again from the figure files.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1, Topic 4: predicted zero-field rates (per µs) | 690, 362, 108, 57, 47 | 691, 362, 108, 57, 47 | 2(γH)²τ; at 5 K 2 × 126.7² × 0.0215 | yes |
| D-05: curve values in Fig. 7 (per µs) | 0.61, 0.84, 0.39, 0.31, 0.28 | 0.612, 0.835, 0.388, 0.313, 0.276 | re-read | yes |
| D-05: mismatch | 170-1130 | 170, 181, 277, 433, 1129 | ratio of the two rows above | yes |
| D-05: field implied, tabulated times (G) | 44, 68, 66, 63, 60 | 44.3, 67.9, 66.2, 62.6, 59.9 | √(λ/2τ)/γ | yes |
| D-05: field implied, times read from the curves (G) | not given | 58, 71, 75, 66, 54 | same, with the times two rows below | added |
| D-05: coupling times correlation time | 2.7, 1.5, 0.57 | 2.72, 1.50, 0.57 | γHτ | yes |
| D-06: correlation times from the curves (µs) | 0.0125-0.013, 0.011, 0.005, 0.005, 0.006 | 0.0126-0.0134, 0.0113, 0.0048, 0.0049, 0.0064 | √(λ(0)/λ(H) − 1)/(γH), H = 3000 G (and 1000 G at 5 K) | yes |
| D-06: 5 K curve with the tabulated time | 0.14 and 0.020 | 0.14 and 0.020 | 0.61/(1 + (γHτ)²) at 1000 and 3000 G | yes |
| D-09: field-scan curve at 2000 G (per µs) | about 0.10 (5 K), 0.18 (10 K), 0.23 (30 K) | 0.11, 0.18, 0.23 | λ(0)/(1 + (γHτ)²) | yes |
| D-09: fixed-field rates, Fig. 8c (per µs) | 0.87, 0.96, 0.98, 0.38 | 0.87, 0.96, 0.98, 0.38 at 4, 6, 10, 30 K | re-read | yes |
| C-02, E-06: Gaussian width | 1.6 and 3.1 G | 1.56 and 3.08 G | 0.133/γ, 0.262/γ; σ re-read in Fig. 3d | yes |
| B-06, E-06: frequencies (MHz) | 10.5, 17.3, 19.6, 22.7; 44.0, 69.1 | the same | field × 0.013554 | yes |
| B-06: field at 6 MHz | about 440 G | 443 G | 6/0.013554 | yes |
| D-01, Topic 5: powder decoupling | 84 % at 3000 G for 1488 G | 84.4 % | 3/4 − 1/(4b²) + (b² − 1)²/(8b³) × ln[(b+1)/(b−1)], b = 2.016 | yes |
| E-01: distances between sites | 1.0 and 0.7 Å | 1.00 and 0.73 Å, the shortest over all equivalents in P6₃/mmc | a = 5.89, c = 14.5 Å | yes |
| C-07: Gd site 1 to the mirror plane | not given | 0.15 Å; its mirror image is 0.29 Å away | 0.010 × 14.5 | added |
| B-02, C-05: asymmetry lost | 78 % and 70 % | 77.6 % and 70.4 % | 1 − 4.4/19.6; 1 − 5.0/16.9 | yes |
| B-07: split at 60 K | 13.6/8.0 (ZF), 3.1/18.1 (25 G) | the same | re-read, Figs. 3a and 6e | yes |
| C-07, C-08: Gd ratio | 0.43-0.46, 0.55, 2.1 | the same | re-read, Fig. 4 | yes |
| E-02: growth of the Ho moments | 18-19 % | 18.3 % and 19.2 % | 5.856/4.952; 4.920/4.127 | yes |

## 3. Quotations

All 44 claim texts were matched against the paper: 42 exact, 2 as words only (A-01, B-01), which were checked by hand and differ only in the spacing of chemical formulas. All quoted passages in the phase files were matched mechanically against the paper and the fetched sources. The phrases not found are wordings of the arXiv listing in `00_extraction.md` (all four found on the saved listing page), a shortened heading in the registry, the C-005 quotation, found by hand in the abstract, and the C-003 quotation, broken by the two-column layout and found by hand. None was misquoted or mislocated.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json`. After the corrections below, `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Critical) | The fields are root-mean-square values in agreement with the calculated kilogauss fields. | yes, D-05 and E-03: Eq. (4) with these values misses the paper's own curves 170-fold or more | none; Critical stands, as no narrower form of the Redfield value gives strong fields | — |
| D-07 (Critical) | The fast component does not follow the Redfield form, so several timescales are present; the argument is combined with decoupling and ZF data (p. 7). | no | answered with evidence: that is an argument from the two-component fit, and the abstract credits the Redfield analysis; Critical stands | — |
| C-02 (Critical) | The Gaussian measures a small spread about the mean field, which is what narrow means. | only in part | answered with evidence: a large mean would precess at 44-69 MHz and Eq. (3) has no oscillating term; Critical stands | — |
| C-05 | The abstract says only "comparatively" homogeneous. | yes: neither compound's static field distribution is recorded | none | — |
| C-06, C-08 | The ratio varies far more in Ho than in Gd below the transition. | yes, C-08: it varies as much where one phase or none exists | none | — |
| C-07 | Gd site 1 is almost on the mirror plane, so 12:24 = 1:2. | no | answered with evidence (the paper calls both sites general 24l and gives no derivation); confidence lowered to Medium | — |
| B-04 | The transition near 46-50 K is known from neutrons, and both rates rise there. | yes, B-04 | none | — |
| B-06 | The paper itself says the frequency may be out of range (p. 3). | yes: Sec. IV drops the caveat and uses the absence as evidence | none; stays Major because the conclusions ignore the limitation | — |
| B-07, D-10 | Conclusions rest on rates, not amplitudes (p. 8). | yes, D-09 and D-10: rates and amplitudes covary, and p. 5 uses the ratio | none | — |
| D-09 | The two data sets have different backgrounds. | yes, D-09 | none | — |
| D-03, F-01, F-02, C-09 | Neutrons already show two phases, and Gd was meant only as a reference. | yes: that is outside evidence, and LF data were not taken on Gd | none | — |
| D-06, D-11 | The trend is clear, and correlations above the transition are known. | yes, both blocks | none | — |
| E-01 | The algorithm reports two distinct minima. | yes: no energies or barrier | none; the remark on Fig. 9 was reworded | — |
| E-03, E-06 | The calculation gives the scale only. | yes: the text says "excellent quantitative agreement" and "aligns perfectly" | none | — |
| E-04, E-05 | Coexistence is taken from Ref. [18]. | yes: it is an input, and only below 10 K | none | — |
| F-03 | The magnetocaloric analogy supports exchange. | yes, F-03 | none | — |
| F-05 | TbMnO3 is not a phase-coexisting ground state. | yes: the claim excludes any d-f system, and names RMnO3 | confidence lowered to Medium, as only the abstract was read | — |
| E-02 (Minor, Contradicted) | Ref. [18] itself calls the Ho moment nearly saturated at 8.1 K. | no | verdict lowered to Partially Supported | Sec. III, p. 9 takes the Ho moments from Ref. [18], whose text supports "saturation" approximately; the finding survives for Gd (7.94) and for the 18-19 % growth by 1.5 K |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 omitted that Ref. [18] calls the Ho moment nearly saturated at 8.1 K | Added; verdict and summary changed | group_E, ref_18, 05, 06, claims.json, citations.json | E-02 | Contradicted to Partially Supported |
| 2 | C-07 did not consider the site close to the mirror plane | Added and answered; confidence High to Medium | group_C, 06, claims.json | C-07 | no |
| 3 | F-05 had High confidence on an abstract | Medium, and marked in the text | group_F, 06, claims.json | F-05 | no |
| 4 | Two replies to Critical findings were not answered | Answers added | group_C, group_D, 06 | C-02, D-07 | no |
| 5 | The implied field was given only for the tabulated correlation times | Range of 54-75 G added for times read from the curves | group_D, 06 | D-05 | no |
| 6 | E-01 said the Fig. 9 markers lie away from the lowest part of the surface, but the axis is a "stability index" | Reworded | group_E | E-01 | no |
| 7 | A-04 named Tb without a source | C-009 added (9.5 K) | group_A, 06, claims.json, citations.json | A-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
