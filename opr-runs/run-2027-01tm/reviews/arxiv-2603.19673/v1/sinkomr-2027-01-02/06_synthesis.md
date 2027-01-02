# Review of "Coherent canted ferrimagnetism and higher-order anisotropy in the nodal-line magnetic semiconductor Mn3Si2Te6"

| | |
|---|---|
| Paper | arXiv:2603.19673v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines torque magnetometry and electron spin resonance (ESR) on Mn3Si2Te6, extracts three uniaxial anisotropy coefficients, and uses them to recast published angular magnetoresistance in terms of the magnetization angle. The measurements show a clear split of the torque-derivative maxima around the in-plane direction that persists to 9 T, and concave ESR branches. The quantitative analysis does not stand: evaluating the paper's own free energy with its own coefficients gives switching angles near 40 degrees where 12-19 degrees are measured, does not give the plotted ESR curves for the K1-K2 set they are attributed to (adding K3 does), and does not give the magnetization-angle curves of Fig. 4b. These are reviewer calculations from the printed equation and values; a misprint in either would change them, but the text, Fig. 3 and Fig. 4 cannot then all be correct as printed.

**In plain language.** The experiments see that this magnet behaves in a more complicated way than a simple flat-easy-direction magnet. The paper offers a formula and numbers to explain it. Putting those numbers into that formula does not reproduce the paper's own measurements or graphs. The link drawn to the giant resistance change is therefore not yet shown.

## 2. What the paper establishes

- Torque curves are strongly non-sinusoidal with a hard c axis, and the derivative has two maxima either side of in-plane, seen in two crystals and up to 9 T (B-01, B-02, B-05, B-08). A single-K1 macrospin cannot do this (B-03), a point the reviewer confirmed numerically.
- ESR branches at three field angles are concave-down to 60 GHz (C-01).
- The ferrimagnetic transition is near 78 K (A-02); CAMR and neutron evidence for canting exist in the cited work (A-03, A-05).
- The remark that a crossing of K2 and K3 is not in itself unphysical is correct (D-07).
- In a narrower form: the low-field torque is consistent with the roughly 10 degree canting that neutrons report (D-01, B-04).

## 3. Main problems

Reviewer model for all numbers below: F/M = k1 sin^2(theta_M) + k2 sin^4(theta_M) + k3 sin^6(theta_M) - H cos(theta_H - theta_M), k in tesla, 5 K values (-2.40, 1.40, 0.92) unless stated; single domain, equilibrium.

### 3.1 Critical

#### I-1: The anisotropy coefficients do not reproduce the torque data, and the need for K3 is not shown (D-02, D-03, D-04, D-05, D-06)

theta_c is half the separation of the maxima of d(tau/H)/dtheta_H, with tau/H proportional to sin(theta_H - theta_M).

| mu0 H (T) | measured, Fig. 3d (deg) | model K1-K3 (deg) | model K1-K2 (deg) |
|---|---|---|---|
| 2 | 16.4 | 40 | 54 |
| 5 | 14.4 | 40 | 48 |
| 9 | 12.5 | 40 | 45 |

The zero-field cone angle from Fig. 3e is 42, 43, 47 degrees at 5, 20, 40 K; neutrons report about 10 [C-001]. The orange "K1-K2" points in Fig. 3d equal this zero-field angle for k3 = 0, not the measured quantity (D-04), so they do not test K1-K2. With k1 = -2.4 T, k2 = 0.5 T and no k3, which has no zero-field canting, the maxima still split (9 and 11 degrees at 5 and 9 T, not at 2 T). A coarse search found no K1-K2 set matching all three fields, so a further term may be needed; the quoted one does not work. K3 as quoted keeps M canted for H//ab up to 6.3 T, not 9 T (D-03). The blue curves in Fig. 3d are on an "a.u." axis, at 0 and 15 T, and do not follow from Fig. 3e (D-06).

*Would resolve it:* a fit in which theta_c(H,T) is computed from the model as from the data, with and without K3.

#### I-2: Fig. 4b is not computed from the extracted parameters, and the mapping runs opposite to the interpretation (E-01, E-02, E-04, F-01, F-02)

At theta_H = 0 and 1 T Fig. 4b shows theta_M of about 82 degrees. That is not a stationary point of F with the extracted values (minima at 41 degrees with K3, 50 without). The curves behave like a single K1 of about -2.3 T with an offset of about 5.5 degrees; that is within the error of the extracted K1 but omits K2 and K3, against the Conclusion. Near the plane the plotted slope dtheta_M/dtheta_H is about 0.14 at 1 T and 0.6 at 9 T, below 1, so a range of field angle maps to a narrower range of magnetization angle. A narrow feature in theta_H therefore does not become broader in theta_M, and the 1 T peak is about five times steeper against cos theta_M than against cos theta_H. The mapping accounts for the field dependence of the near-plane slope (E-04, F-01), not for why the features are sharp.

*Would resolve it:* recomputed curves with stated parameters, and a restated conclusion.

### 3.2 Major

#### I-3: The ESR analysis does not determine the coefficients (C-04, C-05, C-06, C-07)

| mu0 H (T), H//ab | K1-K2 (GHz) | K1-K3 (GHz) | red line in Fig. 3a (GHz, +/-3) |
|---|---|---|---|
| 0.2 | 13 | 35 | 35 |
| 0.4 | 16 | 50 | 47 |
| 0.6 | 14 | 61 | 59 |

The text says the red lines are the K3 = 0 fit; the quoted -2.40 and 1.40 T (also the basis of the orange points) have a soft mode at 0.8 T instead (C-04). With K3 = 0.92 T the same values match at 90 and 80 degrees. But K2 = -0.43 T with K3 = 0 also matches within a few GHz, so ESR alone fixes neither K2 nor K3 (C-05, C-06). For H//c, a uniaxial free energy gives zero uniform-mode frequency below saturation, so neither that red line nor g_c = 0.68 follows from the stated treatment (C-07). K1/M = -2.40 T implies saturation along c at 4.8 T; reported values are about 9 T [C-006], above 13 T [C-005], and 5.7-8 T from resonance [C-002].

*Would resolve it:* the fitted expression, parameters for each line, resonance fields and residuals.

#### I-4: The torque and ESR arguments do not isolate zero-field canting (D-01, B-04, C-02, C-03)

The H//c linear law used as the collinear expectation holds only above saturation, not reached at 1.5 T. A collinear easy-plane Kittel law (g = 2.01, anisotropy field 6.5 T) gives 33, 47 and 58 GHz at 0.2, 0.4, 0.6 T for H//ab, matching the data without canting. The torque split excludes a single-K1 macrospin, not every collinear state; low-field splitting is the better indication, and demagnetization, domains and in-plane terms are not examined. "Coherent" is not tested.

*Would resolve it:* zero-field moment direction on these crystals and a side-by-side collinear and canted fit.

#### I-5: The common near-plane slope holds only over part of the range (E-03)

Slopes are about 41-54 for cos theta_M of 0.05-0.3, but about 46, 39, 29, 17 (+/-5) for 0-0.05 at 1, 2, 3, 5 T. Data at 7 T are left out, the offset correction is not described, and theta_M is not from the stated model.

## 4. Minor and cosmetic points

- The introduction calls the temperature evolution of the anisotropy unresolved without comparing the reported anisotropy fields (A-04).
- The g-factor discrepancy is set aside on support that does not hold (C-08).
- The gap expansion rests on one unstated temperature (E-05).
- Fig. S1 and Sample#4 data are not available (B-07, B-09).
- Fig. 2a caption reverses the colour order relative to its own arrow (B-06).
- Fig. 1a schematic labels the vertical (c) axis [100] and an in-plane axis [001] (noted at extraction).
- The text calls theta_H = 80 degrees "H//ab" (p.4).
- Fig. 4a does not state the transport temperature.

## 6. References

[21] supports the canting it is cited for, at about 10 degrees [C-001]. [25] supports a g_c larger than the paper's [C-002]. [22] supports the setup and global-fit approach, on a different material [C-003]. [9] was read as an abstract only: CAMR is supported; the replotted data were not checked [C-004]. Two uncited works report c-axis fields that the paper's K1 should be compared with [C-005, C-006].

## 7. Methods

Sound: split torque maxima seen in more than one crystal; a clearly defined angle metric; ESR maps at three orientations. Gaps: no processing description or theta_c uncertainty; no check of the model against its own observable; no M(H) comparison; no demagnetization treatment; transport replot without stated temperature or correction; no data or code statement; supplement not provided.

## 8. What would settle the open questions

Smallest set for the main findings (1-3):
1. Publish the code, or the exact expressions and parameters, behind Figs. 3a-c, 3d and 4b.
2. Refit theta_c(H,T) with theta_c computed from the model as from the data.
3. Refit ESR with a dispersion valid for each orientation, and check against c-axis M(H) to saturation.
4. Measure the zero-field moment direction on the same batch and compare with the cone angle.
5. Redo the transport mapping with validated parameters, all fields, at a stated temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: coherent canted ferrimagnet stabilized by K1, K2 | established in part |
| D-02: torque requires a sixth-order term | not established |
| D-03: K3 sustains canting at high fields | established in part |
| D-04: K1-K2 cannot reproduce theta_c | established in part |
| C-05: ESR gives K1/M, K2/M | established in part |
| D-05: K1-K3 give a quantitative description | contradicted |
| E-01: theta_M computed from extracted parameters | contradicted |
| F-01: magnetic basis for sharp angular features | established in part |
| F-02: quantitative basis linking canting, anisotropy, transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | One growth batch | 1 | Supported | none | Medium |
| A-02 | Curie temperature | 1 | Supported | none | High |
| A-03 | Neutron canting | 2 | Supported | none | High |
| A-04 | Open question framing | 2 | Partially Supported | Minor | Medium |
| A-05 | CAMR exists | 1 | Supported | none | Medium |
| B-01 | Non-sinusoidal torque | 1 | Supported | none | High |
| B-02 | Split derivative maxima | 2 | Supported | none | High |
| B-03 | Single-term behaviour | 1 | Supported | none | High |
| B-04 | Offset as canting | 2 | Partially Supported | Major | Medium |
| B-05 | Persistence to 9 T | 2 | Supported | none | High |
| B-06 | Colour order | 1 | Contradicted | Cosmetic | High |
| B-07 | Hysteresis robustness | 1 | Cannot Evaluate | Minor | High |
| B-08 | Separation at 9 T | 2 | Supported | none | High |
| B-09 | Reproducibility | 1 | Cannot Evaluate | Minor | High |
| C-01 | ESR dispersions | 2 | Supported | none | High |
| C-02 | Wrong reference behaviour | 2 | Unsupported | Major | High |
| C-03 | ESR as canting evidence | 2 | Unsupported | Major | High |
| C-04 | Red lines from K1-K2 | 2 | Contradicted | Major | Medium |
| C-05 | ESR anisotropy fields | 2 | Partially Supported | Major | Medium |
| C-06 | ESR insensitivity to K3 | 2 | Partially Supported | Major | Medium |
| C-07 | g along c | 2 | Contradicted | Major | High |
| C-08 | Discrepancy harmless | 2 | Unsupported | Minor | Medium |
| D-01 | Canted ground state | 2 | Partially Supported | Major | Medium |
| D-02 | Necessity of K3 | 2 | Unsupported | Critical | High |
| D-03 | K3 sustains canting | 2 | Partially Supported | Major | High |
| D-04 | K1-K2 exclusion | 2 | Partially Supported | Major | High |
| D-05 | Quantitative description | 2 | Contradicted | Critical | High |
| D-06 | Simulated theta_c(T) | 2 | Unsupported | Major | High |
| D-07 | Coefficient crossing | 1 | Supported | none | High |
| E-01 | Curves in Fig. 4b | 2 | Contradicted | Critical | High |
| E-02 | Direction of mapping | 2 | Contradicted | Major | High |
| E-03 | Common slope | 2 | Partially Supported | Major | Medium |
| E-04 | Origin of peakiness | 2 | Partially Supported | Major | Medium |
| E-05 | Gap expansion | 2 | Unsupported | Minor | Medium |
| F-01 | Basis for sharp features | 2 | Partially Supported | Major | Medium |
| F-02 | Overall conclusion | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ye et al. 2022 | full_text (arXiv) | confirmed |
| C-002 | Tanaka et al. 2025 | full_text (arXiv) | confirmed |
| C-003 | Cho et al. 2023 | full_text (arXiv) | confirmed |
| C-004 | Seo et al. 2021 | abstract | confirmed |
| C-005 | Ni et al. 2021 | full_text (arXiv) | confirmed |
| C-006 | May et al. 2017 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- No Supplementary Information was available; the authors' fitting procedures (Sections 4-6) could answer some findings, for example by a formula that differs from the printed one.
- Data were read from figures; reading uncertainties are about +/-2 degrees, +/-3 GHz, +/-5 in slope.
- The model calculations are the reviewer's, macrospin only; not every K1-K2 combination was searched.
- [9] read as abstract only; published versions of the other sources were not opened (arXiv copies read). [23], [24] and the background references were not opened.
- Reference records 6-8, 14, 15, 19 were not checked.
- Ad hoc checklist items P-8, P-9, P-12 rest on unverified judgement.
