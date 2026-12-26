# Review of "Entropy mapping under uniaxial pressure utilizing the elastocaloric effect"

| | |
|---|---|
| Paper | arXiv:2608.17777, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines 10 Hz (strong-coupling) and 613 Hz (quasi-adiabatic) elastocaloric data on Sr2RuO4 under strain to build maps of (∂s/∂ε)T, entropy and specific heat from 1 to 4 K. The mapping idea works and the entropy surface agrees with earlier work above Tc. The quantitative claims are weaker than worded. The absolute level rests on outside inputs that are not all given, and the printed sample amount does not convert the plotted raw signal into the plotted entropy (a factor of about 1.8 to 2). The smaller specific-heat jump has no uncertainty, the reason offered for the earlier, larger value does not follow from that work's method, and the elastocaloric derivative cannot exclude a strain-independent second transition.

**In plain language.** The authors squeeze a superconducting crystal rhythmically, measure the tiny temperature swings, and from them rebuild how much disorder (entropy) the electrons have at each squeeze and temperature. The method looks useful and the broad picture is sound. Some numbers lack error bars or cannot be reproduced from the graphs, and one "nothing else is there" conclusion is stronger than this kind of measurement allows.

## 2. What the paper establishes

- 10 Hz is well below the thermal corner frequency, and the thermal link depends very little on strain (A-02, A-03, A-06).
- The 613 Hz and 10 Hz signals are related by a nearly constant factor plus a smooth residual, and the mapped data are visibly less noisy (C-01, C-03).
- An entropy surface down to 1 K, with the entropy maximum near -0.45 % above Tc as in Ref. [12], lower entropy in the superconducting state, and the largest quench near the critical strain (D-01, D-02, D-03, D-08).
- The normal-state c/T rises towards the Van Hove strain (E-03).
- A check made in this review: at -0.19 % the reconstructed jump stays close to the separately measured zero-strain jump, which supports the overall scale of Figs. 9 and 10 if the jump barely changes over that range, as Ref. [21] reports (A-01) [C-002].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Absolute scale not reproducible from the paper (A-01, B-01, B-02, E-01)

Entropy per mole from Eq. 2 is (Ts/ε) k/(ω T n). Using the 10 Hz markers of Fig. 4, k from Fig. 5b and n = 0.76 µmol, the change from 0 to -0.44 % is 54 to 57 mJ mol^-1 K^-1 at 4 K and 41 to 44 at 2 K (two digitizations); Fig. 9 shows 30 and 22 (ratios 1.8 to 2.0). A peak-to-peak or similar convention in Fig. 4, or n ≈ 1.4 µmol instead of 0.76, would each explain it; the paper does not say. This bears on the comparison with the geometric estimate (1.04 µmol) behind the "within 30 %" claim. That claim also rests on one sample with no error budget. The absolute s and c further depend on ∂s11^-1/∂T, γ, β and a separate c(0,T), none given with values. Resolution: state conventions and constants, show one worked conversion, give an error budget.

#### I-2: Specific-heat jump without uncertainty (E-05, E-06)

ce/cn peaks at 1.66 to 1.70 for 0 to -0.34 % and about 1.80 at -0.44 %, with point scatter of ±0.1 or more and hand-drawn guides. A small increase is suggested. It is clearly smaller than Ref. [21]'s (about 0.63 to 1.2), but which is right is not shown [C-002]. The abstract calls the earlier experiments "more indirect", the conclusion "more direct". Resolution: entropy-conserving fits with errors, and both methods on one crystal.

#### I-3: Explanation of the discrepancy (E-07)

Ref. [21] takes its ratio from superconducting and normal amplitudes at the same strain, so a strain dependence of κ cancels; its preprint supplement assumes κn ≈ κs [C-002] [C-006]. A strain-dependent κs/κn below Tc could bias the ratio, but that is not what the paper says, and no conductance data are shown. The published supplement was not reached. Resolution: show κ through Tc at several strains.

#### I-4: Second transition not excluded (D-06)

A second-order transition has no entropy step, and Δ(∂s/∂ε) = -(Δc/T*) dT*/dε. If T* does not move with strain, the elastocaloric data show no step there, at most a change of slope if Δc varies with strain; a strain-independent part enters only through the zero-strain calorimetry used as input. The muon-spin transition is reported to depend weakly on stress and to be near 0.8 K close to the Tc maximum, below the 1 K floor here [C-005]. What stands is the absence of a visible, strongly strain-dependent anomaly. Resolution: an injection test giving a detection limit.

#### I-5: Offset between Tc and entropy maxima (D-04)

The sign of the 0.01 % offset shows in Fig. 9 (maximum at -0.455 %, superconducting minima at -0.436 to -0.445 %), but the curves are flat at that level and no uncertainty or filter test is given. Resolution: plot Δ(∂s/∂ε) along the boundary with errors.

#### I-6: Magnetic entropy jump (D-07)

"No significant change" in the magnetic entropy jump down to 2 K is stated without numbers; dashed extrapolations are drawn only at 4, 3.5 and 3 K. Resolution: tabulate ΔS/T with errors down to 2 K.

## 4. Minor and cosmetic points

- The factor-of-two shift of ω1 at transitions is not shown (A-05).
- Filter parameters and B - BF are missing (C-02).
- Colour scales of Figs. 6 and 8 are per 0.1 % strain, unlabelled (B-03); Fig. 7b, c label a temperature residual in entropy units.
- γ1 should be in J m^-3 K^-2 (B-01).
- Eq. 14 needs a minus sign (D-09).
- The text and the Fig. 9 caption disagree on which arrows mark superconductivity (D-08).
- The offset attribution is not demonstrated and is worded differently in two places (D-05).
- "Currently not possible through other approaches" is not established (E-02).
- The weak initial strain dependence of the jump lacks its broadening analysis (E-04).
- Conductance data are not shown (E-08); the data DOI returned 404 (F-01).

## 6. References

Ref. [12] supports the calibration route and the entropy above Tc; the offset in its model was not found in the preprint text (C-001). Ref. [21] supports the comparison and the absence of a second calorimetric anomaly, but not the reason given for its overestimate (C-002). Ref. [16] reports the muon-spin transition (C-005). Ref. [15] supports the finite-thermal-length argument (C-003). All were read as arXiv versions.

## 7. Methods

The two-frequency design is sound and the fit window is a useful known case. Gaps: no measured frequency sweep; constants and amplitude convention not stated; raw and calibrated figures not reconciled; filter undocumented; no error propagation; no detection limit for transitions; data link not live.

## 8. What would settle the open questions

1. (Smallest set, with 2.) Conventions, constants and one worked conversion from raw signal to entropy derivative.
2. An error budget and error bands on Figs. 8 to 10.
3. Entropy-conserving jump fits, and κ through Tc under strain.
4. An injection test for hidden transitions.
5. Filter-variation tests for the 0.01 % offset.
6. A second crystal, or both methods on one crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: framework for absolute entropy and specific heat | established in part |
| B-02: 30 % absolute accuracy without a Fermi-liquid regime | established in part |
| D-01: absolute entropy map into the superconducting state | established |
| D-03: quench strongest at the critical strain | established |
| D-04: Tc maximum offset from entropy maximum | established in part |
| D-06: no further transition in the dome | established in part |
| E-01: absolute specific heat derived | established in part |
| E-05: jump increases at the VHs strain | established in part |
| E-06: increase much weaker than inferred before | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Framework for absolute entropy and specific heat | 2 | Partially Supported | Major | Medium |
| A-02 | 10 Hz lies in the strong-coupling regime | 1 | Supported | none | Medium |
| A-03 | Characteristic frequency of order 100 Hz | 1 | Supported | none | Medium |
| A-04 | Quasi-adiabatic systematics in the model | 1 | Supported | none | Medium |
| A-05 | Corner frequency shifts by a factor of two | 1 | Unsupported | Minor | Medium |
| A-06 | Thermal link set by epoxy, nearly strain independent | 1 | Supported | none | High |
| B-01 | Fitted amount of strained sample | 2 | Partially Supported | Major | Medium |
| B-02 | Strong coupling alone gives 30 % accuracy | 2 | Partially Supported | Major | Medium |
| B-03 | Low-frequency map is accurate in absolute value | 2 | Partially Supported | Minor | Medium |
| C-01 | Weakly varying linear map between frequencies | 1 | Supported | none | High |
| C-02 | Filter preserves shape | 1 | Unsupported | Minor | Medium |
| C-03 | Mapped data combine accuracy and signal-to-noise | 2 | Supported | none | Medium |
| D-01 | Absolute entropy map into the superconducting state | 2 | Supported | none | Medium |
| D-02 | Entropy maximum consistent with earlier work | 1 | Supported | none | High |
| D-03 | Quench strongest at the critical strain | 1 | Supported | none | Medium |
| D-04 | Tc maximum offset from entropy maximum | 2 | Partially Supported | Major | Medium |
| D-05 | Offset attributed to Fermi-surface anisotropy | 2 | Unsupported | Minor | Medium |
| D-06 | No further transition inside the dome | 3 | Partially Supported | Major | High |
| D-07 | Magnetic entropy jump unchanged on cooling | 2 | Unsupported | Major | High |
| D-08 | Superconducting entropy below the normal extrapolation | 1 | Supported | none | High |
| D-09 | Ehrenfest relation as written | 1 | Partially Supported | Cosmetic | High |
| E-01 | Absolute specific heat derived | 2 | Partially Supported | Major | Medium |
| E-02 | Not obtainable by other approaches | 2 | Unsupported | Minor | Medium |
| E-03 | Normal-state specific heat rises with strain | 1 | Supported | none | Medium |
| E-04 | Jump depends weakly on strain at first | 2 | Partially Supported | Minor | Medium |
| E-05 | Normalized jump increases at the VHs strain | 2 | Partially Supported | Major | Medium |
| E-06 | Increase much weaker than inferred before | 2 | Partially Supported | Major | Medium |
| E-07 | Why the earlier jump was overestimated | 2 | Unsupported | Major | Medium |
| E-08 | Preliminary conductance data | 2 | Cannot Evaluate | Minor | High |
| F-01 | Data openly available | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al. 2022, Nature (arXiv v2) | full_text | confirmed |
| C-002 | Li et al. 2021, PNAS (arXiv:2103.02295v1) | full_text | confirmed |
| C-003 | Straquadine et al. 2020 (arXiv v1) | full_text | confirmed |
| C-004 | Ikeda et al. 2019 (arXiv v1) | full_text | confirmed |
| C-005 | Grinenko et al. 2021 (arXiv v2) | full_text | confirmed |
| C-006 | Li et al., earlier preprint arXiv:1906.07597v2 | full_text | confirmed |
| C-007 | JCGM 100:2008 | metadata | unverified |

## Appendix C: Limits of this review

- All journal sources were read as arXiv preprints; the published PNAS supplement was not reached (E-07 rests partly on the preprint supplement).
- Sources were searched and read at the relevant passages, not cover to cover.
- The data deposit was not reachable, so no reanalysis of raw data was possible; values are read from rendered figures.
- JCGM 100:2008, used as a general benchmark, was not opened.
- No supplementary material exists or was referred to.
- One published page (the PNAS article on PMC) was read through a web-fetch helper agent whose model the tool did not report; it gave quotations only.
