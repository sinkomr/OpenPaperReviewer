# Verification log

Done in a fresh context: yes
Web access: yes (tools had it; sources were checked against the copies downloaded in this run, and record lookup was run again)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | no source found in error | — | — | — | — |

Valid: C-001 to C-005, C-007 to C-012, C-014 (12 sources). Each recorded quotation was found mechanically in the downloaded text. Passages behind Major findings were reread: Cao et al. coordinates, occupancy and absence of a point-charge calculation (C-002); Kumar et al. 0.847 Å split and point-charge result (C-003); Bu et al. 1.5 meV and static-field statements (C-004); Ma et al. Q-dependence argument (C-001); Schweika Eq. 8 (C-012). C-013 (McCusker et al.) was not opened and stays unverified; only checklist item P-16 uses it.

Record lookup: 13 records match. Before this phase C-003 and C-014 showed a year mismatch (arXiv year against journal year); both years are now stated in the reference strings.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 two-level C/T maximum | 0.74 J/mol K² at 4.3 K | 0.737 at 4.29 K | R x² eˣ/(1+eˣ)²/T, x = 13.93 K/T | yes |
| C-07 Gaussian, 2 meV | max 0.50; Cm(0.2 K) 0.049; T^1.26 | 0.499; 0.0486; 1.26 | numerical average, cut at zero | yes |
| C-07 Gaussian, other widths | 1.4 meV: 0.58, 0.026, 1.55 | same; 1.1 meV: 0.63, 0.010, 1.93 | same | yes; dependence on width now stated |
| C-07 entropy to 15 K | 3.2 J/mol K (56 %) | 3.25 (56 %) | trapezoid of (C − C_La)/T read from Fig. 3 | yes |
| C-07 two-level entropy, C(1 K) | 4.9; 0.0014 | 4.96; 0.00144 | integral | yes |
| B-02 moment | 3.81 µB | 3.80 µB | slope 0.553, μ = √(8/slope) | yes |
| D-04 Ea | 56 K | 56 K | 0.94/0.01667 K⁻¹ | yes |
| D-10 static width, ratio | 2.56 µs⁻¹, 13 | 2.555, 13.4 | γμ × 30 G; /0.19 | yes |
| D-07/D-10 levels at 1 µs | 0.040 (ZF); exponential 20 % of loss | 0.040; 0.043/0.21 | static Gaussian Kubo-Toyabe × exp(−0.19t), analytic; LF Monte Carlo not repeated | yes |
| D-07 damped tail | 0.057 at 2 µs, 0.039 at 4 µs | same | 0.083 exp(−0.19t) | yes |
| D-12 dipole field | 1.4 G | 1.39 G | μ0 m/4πr³, 4.3 μN, 2.5 Å | yes |
| A-05 Cao site | 0.60 Å from 2d; 2.62 Å to Al; 2d to Al 3.23 Å | 0.604; 2.625; 3.229 | all P6₃/mmc equivalents of Table I Al sites | yes |
| E-08 refit of Fig. 7g | FWHM 2.1, 1.7, 1.2, 0.9 meV | 2.02, 1.64, 1.18, 0.86 | own grid fit, flat background 0, 2, 4, 5 | yes, within reading error |
| E-06 algebra | weights keep half the background | confirmed | SFx = M + B, SFy = SFz = M/2 + B, NSFx = B' | yes |
| New, E-06/E-08 | — | FWHM about 1.1 to 1.2 meV, centre 1.0 to 1.1 | SF and NSF read from the Fig. 7e,f colour maps in the dashed box; SFx − NSFx and 3SFx − 2(σest + NSFx) fitted with a resolution-broadened Gaussian | added |

## 3. Quotations

All 60 claim texts were matched with the paper text: 56 exact. B-03, C-07, D-11 and F-04 are broken by line breaks or floats and were checked by hand. Two Major-candidate quotations had been cut before a hedge in the same sentence: C-07 ("without establishing a unique level scheme") and D-07 ("within the experimental sensitivity"). Both were completed.

## 4. Consistency

Registry, blocks, synthesis table and claims.json were brought into line after the changes below; claims.json was rebuilt with build_claims.py.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04, A-05, A-06 | Only "no conclusive evidence within the sensitivity" is claimed | partly; the sensitivity is unstated and the published position (2.62 Å from Al) is not shown to have been tested | severity kept; A-06 confidence Medium | — |
| C-07 | The sentence itself says no level scheme is established and T² needs more weight | no | severity lowered to Minor | Sec. III, p. 5: the energy-scale statement stands; magnitude mismatch is a caveat, carried by F-05 |
| F-05 | Only compatibility is claimed, the low-energy tail is undetermined | partly; the excess peak height is not acknowledged | kept Major; width dependence of T^1.3 stated | — |
| D-07 | Claim is limited to sensitivity; Δ rises without anomaly; hyperfine origin proposed | no | verdict Contradicted to Unsupported; severity lowered to Minor | Fig. 4c, Fig. 3, Sec. IV p. 8 ("cannot be completely excluded"): no conclusion depends on the tail argument |
| D-10 | "Small" follows "local fields remain relatively weak"; the paper calls nuclear relaxation dominant | partly | verdict Contradicted to Partially Supported; severity lowered to Minor | Sec. III, p. 6: field strength is weak, which is what the conclusions use |
| F-07 | Only "no evidence" is claimed | no | verdict Partially Supported to Supported (was Major) | Fig. 3 (no anomaly), Fig. 4c (smooth Δ), Sec. III p. 6 and Sec. IV p. 8 |
| E-06 | The estimator vanishes on the gain side, so background is small | weakly | answered with evidence: x-NSF is about 1 unit on the gain side and 5 to 10 on the loss side (Figs. 7e,f) | — |
| E-08 | Detailed-balance spectrum removes background by construction and gives 2.1(3) | no | answered; confidence lowered to Medium, severity kept: polarized and linear-background treatments give 1.1 to 1.4 | — |
| E-09 | Stated as an interpretation; width mechanisms left open | yes (no Q analysis is given) | confidence Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Two quotations cut before a hedge | completed | 02, group_C, group_D | C-07, D-07 | no |
| 2 | "Contradicted" not borne out: data do not show freezing | Unsupported, Minor | group_D, 06 | D-07 | yes |
| 3 | "Small" read out of context | Partially Supported, Minor | group_D, 06 | D-10 | yes |
| 4 | "No evidence" claim rated as not standing | Supported | group_F, 06 | F-07 | yes |
| 5 | C-07 severity | Minor | group_C, 06 | C-07 | severity only |
| 6 | T^1.3 and 16-fold mismatch given without their dependence on the disputed width | stated | group_C, group_F, 05, 06 | C-07, F-05 | no |
| 7 | Gain-side and detailed-balance replies not addressed; "zero background" wording for all three fits | answered and reworded; colour-map check added | group_E, 05, 06 | E-06, E-07, E-08 | no |
| 8 | Year mismatches in two reference strings | years stated | citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (McCusker et al.), checklist item P-16 only.
