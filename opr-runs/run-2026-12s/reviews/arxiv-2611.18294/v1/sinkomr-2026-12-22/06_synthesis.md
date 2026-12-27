# Review of "Thermally Hysteretic Room-Temperature Nonlinear Hall Effect in Bulk EuTe4"

| | |
|---|---|
| Paper | arXiv:2611.18294v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a second-harmonic Hall voltage in EuTe4 crystals up to 400 K, strongly dependent on thermal history, with a warming/cooling voltage ratio of 4.7 at 340 K, and interprets it as a nonlinear Hall effect (NLHE) tied to the polar charge density wave (CDW). The voltage, its quadratic current dependence, its hysteresis and the 4.7 ratio are shown in the figures. Its identification as an NLHE of the crystal is not isolated from thermoelectric or contact voltages. Several statements built on it disagree with the paper's own data: the hysteresis does not close where the resistivity hysteresis does, the forbidden components are not always small, and the fit used to argue that skew scattering dominates has the constant term as the larger part at room temperature. The single most important reason for caution is that no control separates the signal from a thermal voltage in a material with a very large, hysteretic Seebeck coefficient.

**In plain language.** The crystals give a small voltage at twice the drive frequency that depends on whether the sample was last heated or cooled. That is clearly seen. Whether it is the particular quantum transport effect claimed, or partly a side effect of the current heating the sample, has not been tested. Some figures also disagree with each other.

## 2. What the paper establishes

- A second-harmonic voltage, close to quadratic in current, in a Hall geometry at 100 and 300 K (B-01), persisting to 400 K (B-03).
- A sign change of V_abb between 180 and 220 K on warming (B-09).
- Pronounced thermal hysteresis of these voltages (C-02), 4.7 in V_abb at 340 K (C-03, recomputed from Fig. 3(c)).
- Resistivity hysteresis consistent with earlier work (A-02); a correct symmetry analysis for a polar mm2 domain (A-05, A-06), and a hedged link to the CDW state (E-08).
- Reproducible fit parameters for the plotted scaling data (D-04).
- A frequency sweep in which V_abb is nearly unchanged from 14 Hz to 1.4 kHz (part of B-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The NLHE is not separated from thermal or contact voltages (B-02, B-08, C-06)

Only a frequency sweep is offered. Frequency independence does not exclude a Joule-heating voltage that follows the drive. EuTe4 has a reported Seebeck coefficient of 550 (heating) and 400 (cooling) uV/K at 300 K [C-007], so about 6.5-9 mK of second-harmonic temperature difference between the Hall contacts would give the 3.6 uV seen (calculation, assuming that Seebeck value applies to these crystals). No harmonic phase or lead-reversal test is reported [C-011, C-012 show the usual practice]. Sharing the hysteresis of rho_bb does not show the signal is intrinsic, since such artefacts would share it too. This does not show the signal is thermal; it shows the question is open. Resolve with phase, reversal and thermometry controls on a second device.

#### I-2: Forbidden components are not uniformly small, and their origin is not shown (B-05, B-06)

At 200 K, V_bbb (-2.35 uV warming, -1.9 uV cooling) exceeds V_abb (+0.92, -1.15 uV) in magnitude (Fig. 3(c)). At 100 K V_bbb is -15 uV against V_abb +28 uV (Fig. 2(a)), and in Fig. S1 (13.7 Hz, warming) V_baa exceeds V_aaa at 100 K (-5.0 against -1.7 uV) and 140 K (-9.2 against -7.8 uV). The text says the allowed components dominate "throughout the entire thermal cycle". The misalignment explanation has no angle estimate. Resolve with angle-dependent measurements.

#### I-3: The nonlinear hysteresis does not follow the resistivity hysteresis (C-01, C-05, C-07)

rho_bb on warming and cooling coincides below about 200 K (Fig. 1(d)), but V_abb differs about 5 times at 100 K and 7 times at 180 K (Figs. 2(c), S4(a); seen also in Fig. S1(a)), and chi_abb about 4.8 times at 100 K (Fig. 4(a)). The text says the hysteresis converges near where the resistivity does and that chi is hysteretic above about 250 K "similar to" V and rho (that hysteresis is there; the likeness is not). Also, at 340 K |chi_abb| is about ten times larger on cooling while |V_abb| is 4.7 times larger on warming: the voltage ratio is set largely by rho (V = chi rho^3 I^2 / (w d^2)). Fig. 3 starts at 200 K. Resolve by reporting V, chi and rho for one device over the whole range and restating the link to the CDW.

#### I-4: The scaling analysis does not carry the mechanism stated (D-03, D-05)

With the paper's own parameters, at 300 K warming xi sigma^2 = 0.75 um/V and eta = 2.7 um/V: the constant is 78% of the total (60% on cooling). The text concludes that skew scattering dominates and the intrinsic part is negligible. The warming slope is set mainly by two points (380, 400 K), the cooling residuals are curved, and temperature changes carrier density [C-003] and domains, outside the one-source linear form [C-001]. The narrower statement that stands: an empirical linear correlation over the chosen window. Resolve with a disorder or thickness series and a law with the relevant scattering sources.

#### I-5: The benchmark comparison is stronger than the paper's own table allows (E-04)

Table S1 lists bulk BaMnSb2 (170 um/V) and CdGeAs2 (85-100 um/V) at 300 K, 14-50 times EuTe4; both sources report strong room-temperature bulk NLHE [C-005, C-006], and [C-006] states 2200 um/V. The WTe2 entries are at 2-10 K and strained WSe2 at 140 K, so they do not support a room-temperature comparison. What stands: EuTe4 exceeds many listed room-temperature values, including TaIrTe4 (0.0047 um/V as listed, source not opened). The abstract's narrower gap, a response both giant and tunable, is not contradicted by these sources (E-02).

#### I-6: The device-platform conclusion rests on one cycle (E-05)

Two states at 300 K (-3.6 and -1.3 uV) are shown once per device; no retention, repeat cycles or second device. The narrower statement: a candidate material with a history-dependent second-harmonic voltage.

## 4. Minor and cosmetic points

- B-14: the V_abb(I) curves of Fig. S4(c), labelled cooling, coincide with those of Fig. S3(a), labelled warming, at all five temperatures including the irregular 3 K trace (one linear map of the vector coordinates; rms residual about 0.04-0.16 pt). The low-temperature V_abb of one branch is therefore not shown and the panel needs correcting. It is rated Minor because no conclusion uses data below 100 K (SI Note 6 confines the analysis to 100 K and above) and the cooling V_aaa (Fig. S4(d)) does show the stated deviation.
- A-03: equal rho at 100-200 K does not show equal domain configuration. A-04, B-10, D-07, D-08, D-10: mechanisms proposed without a measurement that tests them.
- B-04: V_baa at 300 K warming is -0.8 uV (Fig. 2(b)), about +3 uV (Fig. 3(b)) and -3.35 uV (Fig. 3(d)).
- B-07: V_baa at 300 K varies about 8-fold with frequency.
- B-11, B-12: contact argument is two-terminal; 150 Ohm cannot follow from the described ratio with a 1 kOhm series resistor.
- C-04: 4.7 is not the maximum V_abb ratio below 260 K.
- D-01, D-02, E-03: no sample dimensions; Fig. 4(a) is 1.41-1.46 times below Fig. 4(b)/Table S1.
- E-06: the responsivity passes through zero near 200 K.
- E-07: [26] is on 6R-TaS2, cited under 1T-TaS2.
- Fig. 4(b) inset y labels are ten times too small; Fig. 2 caption factor 0.2 conflicts with Fig. 2(d); Fig. S1 caption mentions an inset not present.

## 6. References

[36] and [37] support their use. [12] supports the framework but not the linear form in this regime. [35] refines P21cn at 81 K and Pmmn near room temperature; the room-temperature polar group rests on [36]. [30] and [23] report strong room-temperature bulk NLHE, so size alone is not new; neither was found to report the tunability the abstract also names. [23]'s headline value is far above the table entry. [26] was checked by title only (no abstract could be opened). [16], [39], [40] were not opened.

## 7. Methods

Sound: quadratic fits, a frequency sweep, a correct tensor analysis, warming and cooling both recorded. Gaps: no phase or reversal tests, no thermal control, no dimensions or rho_a, two-terminal contact test, one device per direction, a repeated panel, no data statement.

## 8. What would settle the open questions

1. Harmonic phase, current/voltage-lead reversal and a measured 2-omega temperature gradient (smallest set addressing I-1; no Critical findings exist).
2. Raw sweeps for Figs. S3 and S4 and for V_baa.
3. Angle-dependent (disc) measurement of the tensor.
4. V, rho (both axes) and Hall density on one device over 3-400 K, both branches, with dimensions.
5. Disorder or thickness series for scaling.
6. Repeated cycles and retention at 300 K on several devices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: NLHE in bulk EuTe4 | established in part |
| B-03: persists to 400 K | established |
| C-02: pronounced thermal hysteresis | established |
| C-03: ratio 4.7 at 340 K | established |
| C-01: signal coupled to the hysteretic CDW | established in part |
| E-08: could be related to the inversion-broken CDW | established |
| E-02: giant tunable bulk room-temperature NLHE elusive | established (within the sources read) |
| E-04: responsivity above other materials | established in part |
| E-05: promising platform | established in part |
| D-03: high-temperature scaling law | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal quality and orientation | 1 | Supported | none | High |
| A-02 | Resistivity hysteresis | 1 | Supported | none | High |
| A-03 | Resistivity restored at 100-200 K | 2 | Partially Supported | Minor | Medium |
| A-04 | Metallic domain boundaries | 2 | Unsupported | Minor | Medium |
| A-05 | Symmetry-allowed tensor elements | 1 | Supported | none | High |
| A-06 | CDW symmetry permits an NLHE | 1 | Supported | none | High |
| B-01 | Quadratic current dependence | 1 | Supported | none | Medium |
| B-02 | NLHE in bulk EuTe4 | 2 | Partially Supported | Major | Medium |
| B-03 | Persists to 400 K | 2 | Supported | none | Medium |
| B-04 | Symmetry constraints followed at 300 K | 2 | Partially Supported | Minor | Medium |
| B-05 | Magnitude relations over the whole cycle | 2 | Contradicted | Major | High |
| B-06 | Origin of forbidden signals | 2 | Unsupported | Major | Medium |
| B-07 | Consistency across frequencies | 1 | Partially Supported | Minor | High |
| B-08 | Artefacts ruled out | 2 | Unsupported | Major | Medium |
| B-09 | Sign reversal of V_abb | 2 | Supported | none | High |
| B-10 | Meaning of the sign change | 2 | Unsupported | Minor | Medium |
| B-11 | Cause of low-temperature deviation | 2 | Partially Supported | Minor | Medium |
| B-12 | Ohmic contacts above 100 K | 1 | Partially Supported | Minor | Medium |
| B-13 | Response on cooling at high temperature | 1 | Supported | none | High |
| B-14 | Low-temperature cooling behaviour | 1 | Partially Supported | Minor | High |
| C-01 | Signal follows the CDW hysteresis | 2 | Partially Supported | Major | Medium |
| C-02 | Pronounced thermal hysteresis | 2 | Supported | none | Medium |
| C-03 | Ratio 4.7 at 340 K | 2 | Supported | none | Medium |
| C-04 | V_aaa ratio and maxima | 2 | Partially Supported | Minor | High |
| C-05 | Hysteresis closes where resistivity does | 2 | Contradicted | Major | High |
| C-06 | Convergence shows the signal is intrinsic | 2 | Unsupported | Major | High |
| C-07 | Hysteresis of the conductivities | 2 | Partially Supported | Major | High |
| D-01 | Extraction of conductivities | 1 | Partially Supported | Minor | High |
| D-02 | Plotted chi_abb values | 2 | Contradicted | Minor | High |
| D-03 | Scaling law at high temperature | 2 | Partially Supported | Major | Medium |
| D-04 | Fit parameters | 2 | Supported | none | High |
| D-05 | Skew scattering dominates | 2 | Contradicted | Major | High |
| D-06 | Gapped CDW state | 1 | Supported | none | High |
| D-07 | Berry curvature dipole negligible | 2 | Unsupported | Minor | Medium |
| D-08 | Slopes and domain configurations | 2 | Unsupported | Minor | Medium |
| D-09 | Low-temperature breakdown observed | 1 | Supported | none | High |
| D-10 | Cause of the breakdown | 2 | Unsupported | Minor | Medium |
| E-01 | NLHE potential | 1 | Supported | none | Medium |
| E-02 | Gap in the field | 2 | Supported | none | Medium |
| E-03 | Room-temperature and 400 K responsivity | 3 | Partially Supported | Minor | Medium |
| E-04 | Above other materials | 3 | Partially Supported | Major | High |
| E-05 | Platform for tunable devices | 2 | Partially Supported | Major | Medium |
| E-06 | Giant response across the range | 2 | Partially Supported | Minor | High |
| E-07 | 1T-TaS2 citation | 1 | Partially Supported | Cosmetic | Medium |
| E-08 | Inversion-broken CDW link | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Du et al. 2019 | full_text | confirmed |
| C-002 | Lv et al. 2022 | full_text | confirmed |
| C-003 | Wu et al. 2019 | full_text | confirmed |
| C-004 | Liu et al. 2024 | full_text | confirmed |
| C-005 | Min et al. 2023 | full_text | confirmed |
| C-006 | Lee et al. 2026 | full_text | confirmed |
| C-007 | Takahashi et al., arXiv:2508.16017 | full_text | confirmed |
| C-008 | Wu et al. 2025 (title only) | metadata | unverified |
| C-009 | Zhang et al. 2023 | full_text | confirmed |
| C-010 | Dong et al. 2026 | full_text | confirmed |
| C-011 | Kang et al. 2019 | full_text | confirmed |
| C-012 | Ma et al. 2019 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; figure values are read from plots or vector paths.
- [16], [39], [40] and the other comparison-table sources were not opened; the Table S1 values were not audited beyond BaMnSb2 and CdGeAs2.
- Preprint versions were read for several sources.
- [26] was checked by title only, so E-07 rests on an unverified source.
- The thermoelectric estimate assumes literature Seebeck values apply to these crystals.
