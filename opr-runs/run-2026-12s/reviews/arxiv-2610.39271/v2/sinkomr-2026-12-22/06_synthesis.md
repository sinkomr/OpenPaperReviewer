# Review of "Enhanced SiV-phonon coupling in dissipation-diluted diamond nanomechanics"

| | |
|---|---|
| Paper | arXiv:2610.39271v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts SiV ensembles into van-der-Waals-tensioned diamond strings and reads static and driven strain through their photoluminescence. The central experimental result holds: dynamic strain concentrates at the clamps, clamp emitters couple about ten times more strongly than centre emitters at high stress, and tension raises both clamp coupling and mechanical Q. What is weaker than written is the quantitative layer on top. The revised susceptibility factor 0.356 has no uncertainty or fit description. The thousand-fold cooperativity gain follows for a different figure of merit than the one defined, C ≈ 100 cannot be checked because the orbital linewidth is never given, and the implantation comparison with earlier work does not hold as stated.

**In plain language.** The team built tiny stretched diamond strings containing light-emitting defects that feel the string vibrate. They show convincingly that the defects near the ends feel the vibration much more. Their new number for how sensitive the defect is to strain, and their estimates of how good a quantum interface this could become, need more support.

## 2. What the paper establishes

- Self-tensioned implanted strings with Q up to about 26e6 and Q_int about 0.9e6 at 4 K (A-01, A-02, A-03); resonant SiV damping is negligible in the stated model (A-06).
- Clamp localization of dynamic strain, shown by the large difference in modulation between both clamps and the centre under one drive (C-01, C-02), ten-fold at high stress against the centre (C-03), and a simultaneous rise of clamp coupling and Q with tension (D-03).
- A visibly weaker static tuning than the literature parameters predict in the paper's implementation (B-04), with a simpler and depth-independent static strain (B-01).
- A two-tone drive experiment whose PL-derived amplitude ratios agree with interferometry (C-08).
- The coupling numbers recompute from the quoted splitting, zero-point amplitude and displacement.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The revised susceptibility lacks an uncertainty budget (B-05, B-07)

The factor 0.356 comes from a global fit whose objective, residuals and uncertainty are not given. SI H reports that improper pairing of frames and expressions in Ref. [10] can change the response threefold; it says the conventions used were screened against Ref. [10]'s data, which is not shown, and other work reports a transposition in one set of expressions there [C-001, C-005]. The claim of greatly improved accuracy has no error bar to compare. The data support a substantially smaller response than the left panel of Fig. 2b; they do not yet fix it to the precision implied. Resolution: publish the fit, its uncertainty and the factor under each self-consistent convention.

#### I-2: Cooperativity claims lack support as defined (D-01, D-02)

The thousand-fold is (6)² × 30 from SI J, a calculated comparison with an equal-length cantilever. With C = 4g²/γΓ_m as defined, Γ_m = Ω_m/Q_m and the higher string frequency offsets most of the Q gain (C gain of order 15-20, not 1000); the 10³ applies to C/n_th. C ≈ 100 needs γ_GS/2π ≈ 14 MHz, which is not stated; an estimate from the paper's model with scaled Ref. [10] values [C-001] spans from about 5 to a few hundred at the stresses of the best devices. Resolution: state baseline and figure of merit, and measure orbital T1 at the operating strain.

#### I-3: Intrinsic-loss comparison (A-04, A-05)

0.91e6 is 30 % below the 1.3e6 the paper compares with, not within 20 %, and Ref. [9]'s own thickness series reads about 2.8e6 at 200 nm [C-002]. Implantation may or may not be the cause; no matched unimplanted control was measured. Resolution: matched control.

## 4. Minor and cosmetic points

- A-07: 810 kHz with L = 200 µm gives about 370 MPa, not about 500 MPa.
- A-08: implantation at 90 keV (SI A) against 76.5 and 96.5 keV (SI H).
- B-02: clamp bending adds about 7 to 15 % to the stress inferred from the string formula; no uncertainty given.
- B-03: local stress factors β_i are not reported.
- B-06: the "independent" 0.370 is reproduced for Δ_GS ≈ 60 GHz, the value Ref. [18]'s text gives [C-003]; the emitter used appears near 51.5 GHz in its Fig. 3c, giving about 0.43. SI E should state its inputs and an uncertainty.
- B-08: C falls eight-fold only where the linewidth is fixed independently of the susceptibility; a phonon-limited orbital linewidth scales with it.
- C-03 (verdict Supported): the discussion's "ten-fold" is clamp against centre, as the Fig. 3 caption says; the clamp rate itself rises about 3.5-fold over 68-395 MPa.
- C-04: agreement with a theory band a factor of about 2.7 wide, with an unstated emitter offset, is weak validation.
- C-05: D_ε is about 18 to 22 at the highest stresses, not 15.
- C-06: the central peak in the right-clamp spectrum is not shown to come from nonlinear modulation; a second emitter is not excluded.
- C-07: third-mode assistance of the comb is not shown.
- C-09: "uniquely" is not supported by a comparison.
- D-04: C_q = 1e-3 inherits the uncertainty of C_GS.
- D-05: the cross-clamp simulation is of a different geometry and its inputs are not given.
- D-06: SI I uses Q_int = 1e8 at 100 mK, where Ref. [9] shows about 1e7 [C-002] (giving C_q of about 8e3 to 3e4). At the 10 mK named in the main text, about 1e5 follows on paper for the simulated design if implanted strings keep pristine Q_int.
- D-07: Ref. [9] reports Q_int beyond 1e8, not 1e9 [C-002].
- D-09 (cosmetic): Ref. [19] is a trapped-ion experiment, cited for color centers [C-006].
- The golden-rule expression in SI E writes the matrix element without a modulus squared.
- No data or code availability statement; number of devices and Q measurement method not stated.

## 6. References

Refs. [8], [10] and [18] support their use (C-004, C-001, C-003; [18] read as preprint). Ref. [9] supports the device and coherence statements but not Q_int beyond 1e9, and its thickness data cut against the consistency statement (C-002). Ref. [19] does not support the sentence it is attached to on pp. 3-4 (C-006, abstract). Sources were read in the sections relevant to the claims. The paper's other references are not relied on by this review.

## 7. Methods

Displacement calibration and coupling extraction are sound and recompute. The stress-from-frequency approach is simple and removes the cantilever depth gradient for static strain. Gaps: the susceptibility fit, controls for Q_int, the inputs of the cooperativity estimates, device counts, uncertainties and data availability (05_methods.md).

## 8. What would settle the open questions

1. Fit code, residuals and uncertainty for 0.356, repeated under each convention (smallest set for I-1).
2. Measured orbital T1 of coupled SiVs at operating strain, with a stated cooperativity baseline (I-2).
3. Unimplanted against implanted strings of identical geometry (I-3).
4. x0, Δ_GS, d and f, β_i, implantation energies and a per-device table; Q_int of implanted strings near 10 mK.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: response lower by a factor 0.356 | established in part |
| B-07: greatly improved accuracy | established in part |
| C-01: dynamic strain localizes at clamps | established |
| C-02: ten-fold clamp over centre | established |
| C-03: static strain enables ten-fold enhancement | established |
| D-01: thousand-fold cooperativity | established in part |
| D-03: coupling and mechanical coherence together | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | vdW self-tensioned strings | 1 | Supported |  | High |
| A-02 | Dilution and maximum Q | 2 | Supported |  | Medium |
| A-03 | Q_int about 1e6 after implantation | 2 | Supported |  | Medium |
| A-04 | No degradation from implantation | 2 | Unsupported | Major | High |
| A-05 | Agreement with Ref. [9] | 2 | Contradicted | Major | High |
| A-06 | SiV relaxation damping negligible | 1 | Supported |  | Medium |
| A-07 | Stress quoted for the 810 kHz mode | 1 | Contradicted | Minor | High |
| A-08 | Implantation energy | 1 | Contradicted | Minor | High |
| B-01 | Depth-uniform strain | 1 | Supported |  | Medium |
| B-02 | Frequency as direct stress measure | 1 | Partially Supported | Minor | Medium |
| B-03 | Local stress calibration | 2 | Partially Supported | Minor | Medium |
| B-04 | Deviation from literature parameters | 2 | Supported |  | Medium |
| B-05 | Rescaling factor 0.356 | 3 | Partially Supported | Major | Medium |
| B-06 | Independent check 0.370 | 2 | Partially Supported | Minor | Medium |
| B-07 | Greatly improved accuracy | 2 | Partially Supported | Major | High |
| B-08 | Overestimated couplings and cooperativity | 2 | Partially Supported | Minor | Medium |
| C-01 | Clamp localization of dynamic strain | 1 | Supported |  | High |
| C-02 | Ten-fold clamp over centre | 2 | Supported |  | Medium |
| C-03 | Ten-fold enhancement from static strain | 2 | Supported |  | Medium |
| C-04 | Theory agreement validates correction | 2 | Partially Supported | Minor | Medium |
| C-05 | Dilution-like strain enhancement value | 1 | Partially Supported | Minor | Medium |
| C-06 | Non-ideal spectra from nonlinear modulation | 2 | Unsupported | Minor | Medium |
| C-07 | Comb assisted by third mode | 2 | Unsupported | Minor | Medium |
| C-08 | Two-tone ratios agree | 2 | Supported |  | Medium |
| C-09 | SiVs as unique strain probes | 2 | Unsupported | Minor | Medium |
| D-01 | Thousand-fold cooperativity | 3 | Partially Supported | Major | Medium |
| D-02 | C_GS about 100 | 3 | Unsupported | Major | Medium |
| D-03 | Coupling and coherence together | 2 | Supported |  | High |
| D-04 | Quantum cooperativity 1e-3 | 2 | Unsupported | Minor | Medium |
| D-05 | Clamp design for spin coupling | 2 | Partially Supported | Minor | Low |
| D-06 | Spin cooperativity 1e5 | 2 | Partially Supported | Minor | Medium |
| D-07 | Pristine Q_int beyond 1e9 | 2 | Contradicted | Minor | High |
| D-08 | Pathway to seconds-long coherence | 2 | Supported |  | Medium |
| D-09 | Citation for color centers in acoustic devices | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Meesala et al., Ref. [10] | full_text | confirmed |
| C-002 | Huang et al., Ref. [9] | full_text | confirmed |
| C-003 | Kuruma et al. preprint, Ref. [18] | full_text | confirmed |
| C-004 | Fedorov et al., Ref. [8] | full_text | confirmed |
| C-005 | Chin et al. 2026 | full_text | confirmed |
| C-006 | Flühmann et al., Ref. [19] | abstract | confirmed |
| C-007 | Sukachev et al., Ref. [27] | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code; the susceptibility fit was not repeated.
- Ref. [18] was read as a preprint, not the published version. Ref. [11] and Refs. [23]-[25] were not opened; no finding rests on them.
- Values read from plots carry the stated reading uncertainties.
- The cooperativity, Δ_GS and 0.370 recomputations use a bulk-phonon isotropic model and an assumed frame assignment; they are estimates.
- A-04 is treated as not headline (neither title nor abstract states it), although the introduction gives it as a finding; counted as headline it would have to be re-rated.
