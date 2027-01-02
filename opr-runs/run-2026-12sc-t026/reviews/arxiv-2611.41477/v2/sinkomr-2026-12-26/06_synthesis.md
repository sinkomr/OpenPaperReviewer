# Review of "Magnetic feedback cooling of a Meissner-levitated micromagnet"

| | |
|---|---|
| Paper | arXiv:2611.41477v2 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports cold-damping of a librational mode (about 130 Hz) of a 1.4 µg NdFeB sphere in a lead Meissner trap, with SQUID readout and a magnetic feedback coil, down to 6 ± 1 mK. The cooling itself is well shown: the in-loop spectra broaden, lose area and squash, and the model ratio T_eff/T ≈ 7×10⁻⁴ reproduces in an independent numerical integration. The absolute temperature is weaker than quoted. It rests on an inferred zero-gain temperature (7.9 K) that assumes the total magnetic coupling and readout gains did not change between the two pressure runs; other assumptions about what changed give about 4 to 13 K (about 3 to 9 mK). The out-of-loop channel, which could have checked this, yields no temperature and departs from the model at high gain.

**In plain language.** The team slowed the tiny rocking motion of a floating magnet using magnetic pushes timed from a sensor, and the motion clearly quietened by about a thousand times. How cold that makes it in absolute terms depends on an assumption about how the sensor's sensitivity behaved when the air was pumped out. The second sensor, not part of the control loop, does not fully match the paper's model. Several numbers elsewhere in the text are inconsistent.

## 2. What the paper establishes

- Magnetic feedback from a coil integrated in the trap cools the libration mode (D-01), with cross-talk into the in-loop coil measured and negligible (A-02).
- Quality factors of about 770 and 1.6×10⁵ (C-01, D-03).
- A second detector outside the loop that monitors the motion and shows squashing and cross-talk (D-06).
- In-loop squashing below the noise floor (D-05); gain g linear in G (C-04); thermalization at high pressure is a sound calibration reference (A-04).
- The linear model and the T_eff/T scaling are correct and give about a thousandfold energy reduction at low pressure (B-01, B-02, E-02), with near-equal kinetic and potential energies (B-03) and operation at the model's optimum gain (E-04).
- The conditional statement that ground-state cooling is possible in principle from 4.2 K survives the corrections below (G-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute temperature scale rests on an untested calibration transfer (D-10, E-01, E-03)

No calibration or zero-gain measurement is reported at low pressure; only c = a²T is fitted. App. B assigns the change in c_A/c_B (3.03/1.75, Fig. 8) entirely to a 6° rotation of the magnet (D-10), with unchanged total coupling and readout gains. A pure rotation would do that, and the paper calls the change "compatible with" one while saying the mechanism is not fully understood (Sec. VI A), but no measurement tests it and the quoted errors leave it out. Calculation: the same fit values give T = 8.0 K under that assumption, 12.7 K if a_A is unchanged, 7.4 K if a_B is unchanged, and 4.2 K if the couplings changed with no extra noise. T_eff is proportional to T, so the range is about 3 to 9 mK; the quoted ±1 mK does not include this. The paper's gain ratios do not settle it: a rotation predicts g_lo/g_hi ≈ 244 for detector A, against about 192 from the fitted slopes (point by point 160 to 215). Hence E-03 stands in a weaker form (a few mK).

Resolve by: a known drive at both pressures, or a zero-gain thermal record at low pressure long compared with the 190 s energy damping time.

#### I-2: The model does not follow the out-of-loop channel at high gain (D-07)

Detector A fits well. Detector B at low pressure does not at G = 100 and 200: at G = 200 the data at 126 Hz are about twice the curve (about 2.4 times near 125 Hz), stay above it from 125 to 129 Hz and fall below it above 132 Hz; at G = 100 the peak is about 1.4 times the curve. G = 100 is the headline point. The cause is not known from the paper: cross-talk model, loop phase, or extra motion. No T_eff is derived from B, so there is no independent check of the in-loop inference. Resolve by measuring the coil C to SQUID B transfer (amplitude and phase), refitting, and integrating B.

![Detector B spectra at low pressure with fitted curves](figures/fig6b_detectorB_low_pressure.png)

*Look at the purple (G = 200) and blue (G = 100) points against their curves. From Fig. 6b of Marchese et al., arXiv:2611.41477v2; cropped and enlarged.*

## 4. Minor and cosmetic points

- D-08: the pressure-ratio check of g does not close for both detectors. From the fitted slopes (read from Figs. 5 and 7) g_lo/g_hi is about 192 for A and 130 for B, against a damping ratio of 202. The cooling ratio uses A and is insensitive to g near the optimum (Sec. V), so no conclusion changes beyond I-1.
- A-03: cross-talk ratio is 0.22%, not "less than 0.2 percent".
- B-04: Fig. 11 plots half of E/(k_B T/2).
- C-05: g(A) and g(B) at G = 200 are 26.1 ± 0.7 and 31.6 ± 1.0, not the same within errors.
- D-02: the pressure was lowered by a factor 171, not three orders.
- D-04: ringdown uncertainty is "much lower than 1%" in App. A and 3.6% in Sec. IV C.
- D-09: the frequency-shift explanation is not "confirmed".
- E-05: high-pressure cooling is about a factor of 25-30 (not two or three orders).
- F-01: a libration mode of a levitated micromagnet was already cooled to 830 ± 200 mK (ref. 47).
- F-02: ref. 47 reports 830 mK (libration) and about 7 K, not about 300 mK.
- F-03: refs. 47 and 48 used about 2×10⁻⁸ kg and 3.5×10⁻⁷ kg, not 10⁻⁵ to 10⁻⁴ kg.
- F-05: negligible heating and easy on-chip integration of magnetic feedback are not measured; ref. 56 shows integrated readout.
- G-02: S_τ^BA should be about 3×10⁻⁴⁶ N² m²/Hz; 7×10⁻⁴⁷ breaks Eq. (26).
- G-04: 2 nK is below the zero-point value ħω₀/2k_B = 3.1 nK at 130 Hz; about 3.3 nK follows from the corrected back-action.
- Cosmetic: Fig. 7 caption says "high-pressure, p(lo)"; Fig. 9 shows five points for six gain data sets; ref. 56 year (2023, not 2003), ref. 35 year (2023), ref. 57 title (it is the title of ref. 62); θ̃0 = 26.3° printed while the stated inputs give 26.0°; the sign of the g z_c γ0 term in Eq. (C4) appears reversed (negligible numerically).

## 6. References

Ref. 46 supports its use. Ref. 48 supports the temperatures and the comparison but not the mass range. Ref. 47 contradicts the value and mass range attributed to it. Ref. 56 supports the on-chip readout, not feedback actuation; a correction is recorded for it that was not read. Refs. 27, 53 and 68 support their use (Γ values are in s⁻¹ in the sources). Ref. 57's printed title belongs to a different paper than the one at its DOI record.

## 7. Methods

Sound: high-pressure equipartition calibration, measured cross-talk, ringdown for low damping, correct linear model. Gaps: low-pressure calibration; no out-of-loop temperature; no description of PSD estimation or fitting, residuals or spectral convention; no data or code statement.

## 8. What would settle the open questions

1. Driven or thermal calibration of both channels at low pressure (resolves I-1 and the D-08 mismatch).
2. Measured C-to-B transfer function and T_eff from B at G = 100 (resolves I-2).
3. Slopes, c values and their covariances in a table; residuals; repeats.
4. Correct S_τ^BA, T_min, Fig. 11 and the prior-work statements.

No finding is Critical, so no smallest set for Critical findings is marked; items 1 and 2 address all Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: magnetic feedback cooling of libration | established |
| C-01: Q ≈ 7.7×10² | established |
| D-03: Q ≈ 1.6×10⁵ | established |
| D-05: in-loop squashing | established |
| D-06: dual detection reveals squashing and cross-talk | established |
| D-07: model explains all spectral features | established in part |
| E-01: T = 7.9 ± 1.3 K | established in part |
| E-02: three orders of magnitude of cooling | established |
| E-03: 6 ± 1 mK | established in part |
| G-03: ground state possible in principle | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sphere mass, radius, I | 1 | Supported | none | High |
| A-02 | C-to-A cross-talk negligible | 1 | Supported | none | Medium |
| A-03 | cross-talk below 0.2% | 1 | Contradicted | Minor | High |
| A-04 | thermalized at high pressure | 1 | Supported | none | Medium |
| A-05 | noise floors pressure-independent | 1 | Supported | none | Medium |
| B-01 | power spectra | 1 | Supported | none | High |
| B-02 | T_eff/T scaling | 1 | Supported | none | High |
| B-03 | near equipartition | 1 | Supported | none | High |
| B-04 | Fig. 11 energies | 1 | Contradicted | Minor | High |
| C-01 | Q high pressure | 1 | Supported | none | High |
| C-02 | angle 20 deg | 1 | Supported | none | Medium |
| C-03 | fits at high pressure | 1 | Supported | none | Medium |
| C-04 | g linear in G | 1 | Supported | none | High |
| C-05 | same g for A and B | 2 | Contradicted | Minor | High |
| D-01 | magnetic feedback cooling | 2 | Supported | none | High |
| D-02 | pressure down three orders | 1 | Contradicted | Minor | High |
| D-03 | Q low pressure | 1 | Supported | none | High |
| D-04 | ringdown uncertainty | 1 | Contradicted | Cosmetic | High |
| D-05 | in-loop squashing | 1 | Supported | none | High |
| D-06 | dual detection | 2 | Supported | none | Medium |
| D-07 | model explains all spectra | 2 | Partially Supported | Major | High |
| D-08 | gain ratio confirms analysis | 2 | Contradicted | Minor | Medium |
| D-09 | frequency shift cause confirmed | 2 | Unsupported | Minor | High |
| D-10 | 6 deg rotation | 2 | Partially Supported | Major | Medium |
| E-01 | T = 7.9 K | 2 | Partially Supported | Major | Medium |
| E-02 | three orders of cooling | 2 | Supported | none | Medium |
| E-03 | 6 mK | 2 | Partially Supported | Major | Medium |
| E-04 | optimal cooling reached | 1 | Supported | none | High |
| E-05 | two or three orders at two pressures | 1 | Contradicted | Minor | High |
| F-01 | first mK libration | 2 | Partially Supported | Minor | Medium |
| F-02 | prior temperatures | 1 | Contradicted | Minor | High |
| F-03 | prior masses | 1 | Contradicted | Minor | High |
| F-04 | comparable to strongest | 1 | Supported | none | High |
| F-05 | advantages of magnetic feedback | 2 | Unsupported | Minor | Medium |
| G-01 | coupling and imprecision | 1 | Supported | none | High |
| G-02 | back-action noise | 1 | Contradicted | Minor | High |
| G-03 | ground state possible | 2 | Supported | none | Medium |
| G-04 | T_min 2 nK | 2 | Contradicted | Minor | High |
| G-05 | damping achieved | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Timberlake (doi:10.1103/PhysRevResearch.6.033345) | full_text | confirmed |
| C-002 | D. G. Uitenbroek (arXiv:2605.28479) | full_text | confirmed |
| C-003 | S. Tian et al. (doi:10.1063/5.0189219) | full_text | confirmed |
| C-004 | A. Vinante et al. (doi:10.1103/PhysRevApplied.13.064027) | full_text | confirmed |
| C-005 | M. Gutierrez Latorre et al. (doi:10.1103/PhysRevApplied.19.054047) | full_text | confirmed |
| C-006 | J. K. Jose et al. (doi:10.1126/sciadv.aee6434) | full_text | confirmed |
| C-007 | M. Poggio et al. (doi:10.1103/PhysRevLett.99.017201) | full_text | confirmed |
| C-011 | F. Tebbenjohanns (doi:10.1103/PhysRevLett.122.223601) | full_text | confirmed |
| C-012 | E. Hebestreit et al. (doi:10.1063/1.5017119) | full_text | confirmed |
| C-013 | R. H. Koch (doi:10.1103/PhysRevLett.45.2132) | abstract | confirmed |
| C-014 | A. Pontin et al. (doi:10.1038/s41567-023-02006-6) | abstract | confirmed |

## Appendix C: Limits of this review

- Plot values were read by eye from 300 dpi crops; raw spectra are not available.
- Sources read as preprints: refs. 27, 46, 47, 48, 53, 56, 68, and the Hebestreit and Tebbenjohanns benchmarks. The published version of ref. 47 was checked only through its Crossref abstract.
- The paper's other references, on which no finding rests, were checked for their record only; refs. 1, 4, 49, 59, 61 were not checked. The correction on ref. 56 was not read.
- The prior-work search for F-01 was one web search, not exhaustive.
- Items P-13 and P-14 are unverified judgement.
