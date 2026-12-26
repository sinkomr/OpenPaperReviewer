# Review of "Microwave-Induced Optomagnetism in High-Temperature Superconductors"

| | |
|---|---|
| Paper | arXiv:2608.31127v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the first observation of a microwave-driven inverse Faraday effect in a YBCO film, read out as a Hall voltage. The data shown do not establish it. The quantity plotted as "Hall voltage" (Fig. 2B) is the lock-in magnitude at −4.5 dBm minus the magnitude at each other power: the measured signal falls where the theory predicts a rise, which could be a Hall signal only if a larger background of opposite phase were present, and no phase data show this. No Meissner-state point is more than 2 standard errors from zero once the baseline uncertainty is included. The simulation it is compared with is not referenced the same way. The headline conversion of 1.75 T/(W cm⁻²) divides an assumed theoretical threshold field by a free-space intensity; no magnetic field is measured. The vortex-entry and mode-locking account has no shielding, longitudinal-voltage or I-V data behind it.

**In plain language.** The authors shone rotating microwaves on a superconducting film and looked for the small magnet this should create. The voltage they recorded is mostly the same at every microwave power. A rising signal appears only after subtracting each measurement from the first one, and each such difference is less than twice its uncertainty. The experiment may be worth repeating, but it has not yet shown the effect.

## 2. What the paper establishes

- A helicity-switched, lock-in measurement on a 300 nm YBCO film was built and run over 30 powers at 80 K and 110 K, with a linear-polarization on-off control; the averaging scheme and link budget are stated and the latter reproduces (methods, Topics 3 and 5).
- A-01: the two-fluid formula gives a strongly suppressed normal-fluid term at 5 GHz for a scattering time near 10 fs.
- B-03 and B-04, in narrower form: the linear on-off control shows no resolved power trend, at about 0.07 nV per point; the two-port switching is not tested.
- E-01: above −1 dBm the referenced values are compatible with zero apart from +1 and +3 dBm.
- E-07: in the plotted model, the onsets of orders 1 and 2 lie below the threshold crossing.
- F-03: no earlier experimental report of the steady-state effect was found (low confidence).
- The raw data show a power-independent lock-in level that is larger at 80 K (0.89 nV) than at 110 K (0.26 nV). Its origin is open.

## 3. Main problems

### 3.1 Critical

#### I-1: The Hall signal is a reversed baseline difference below 2σ (C-02, C-05, C-01, C-04, B-05)

Digitizing Fig. 2A gives 0.976, 0.921, 0.833, 0.817, 0.805, 0.783 nV from −4.5 to −2 dBm. Fig. 2B's 0, 0.056, 0.143, 0.159, 0.172, 0.193 are the first value minus each of these; all 18 plotted points follow this rule. Eq. (1) predicts a magnetization that rises with power. A fixed antiphase background could turn a growing Hall term into a falling magnitude, but no phase or X/Y data are given. The Fig. 2B bars are each point's own SEM. With the −4.5 dBm SEM (0.084 nV) propagated, the points from −3.5 to −2 dBm are 1.4-1.9σ from zero. The same subtraction on the 110 K and linear-control series gives excursions up to 0.15 and 0.14 nV. The six-point slope is −0.070 ± 0.032 nV/dB (2.2σ). The plotted SEMs are also 1.6-2.6 times smaller than the stated 4 nV/√Hz and 270 s imply.

Resolution: signed X and Y at +I, −I and 0 bias, repeated randomized sweeps, a source-off record.

#### I-2: Nothing isolates a field-induced Hall voltage (B-02, B-01, B-03, B-04)

Ohmic contacts read the electrochemical potential, which is constant through the condensate; the Meissner-state Hall potential has been observed capacitively [C-011]. The paper gives no demonstration that its contacts can register the voltage of Eq. (3) at 80 K. There is no bias reversal, zero-bias or source-off run. A power-independent signal of 0.9 nV (helical) and 0.46 nV (linear on-off) is present. The on-off control shows no power trend for the H port, but it does not reproduce switching between two hybrid ports, so port imbalance is not excluded, and it shows excursions comparable to the claimed effect. Eq. (3) keeps the finite modulation frequency, but its derivation is in the missing supplement.

Resolution: a calibrated ac field test at 83 kHz; bias reversal; an H/V switching control.

#### I-3: Neither the temperature dependence nor the first observation is established (C-06, C-08, F-01, F-02)

Data exist at 80 and 110 K only, Tc is not reported, and the difference between the two is a level that does not depend on power. The first-observation and application claims rest on these and on I-1, I-2 and I-7.

Resolution: R(T) of the device and the power-dependent voltage at several temperatures through Tc.

#### I-4: The conversion efficiency and benchmark comparison are not measurements (D-03, D-05, D-04, D-02, A-02)

1.75 T/(W cm⁻²) is 0.82 µT (a theoretical Bc1, no formula given) divided by 0.468 µW/cm² (the computed incident intensity at the power where the signal is said to vanish). The arithmetic holds; the field is not measured. The paper argues that fields permeate the film because it is thin, but the Pearl length is 3.2 µm on an 18 mm film. An infinite-sheet estimate with the paper's λ leaves 3.4×10⁻⁴ of the incident tangential field inside, about 10⁻⁷ in intensity. The "optical benchmark" [28] is a numerical study [C-006], no values are compared, and the intrinsic coefficient inherits both problems. The geometric origin of β is asserted without a field map.

Resolution: magnetometry of the induced field against incident intensity; in-film field maps.

#### I-5: Vortex entry is not shown and ambient field is not addressed (E-02, A-04)

No shielding, residual field or cooling history is stated. An unshielded laboratory field (tens of µT) exceeds the claimed 0.82 µT entry field. Wide films keep vortices above fields of order Φ0/w² [C-012], here about 6×10⁻¹² T by scaling from narrow Nb strips. The "collapse" is the raw signal returning to its first-point value. No longitudinal voltage is shown for the phase-slip regime. Why the Hall voltage should vanish there (A-04) cannot be judged: [26] was not read and the derivation is missing.

Resolution: zero-field cooling in a shield, an applied-field test, longitudinal resistance versus power.

#### I-6: Washboard mode-locking has no supporting measurement (E-05, E-04, E-09, E-10)

The first harmonic needs vortices drifting at 125 m/s. The 1 mA bias over 18 mm × 300 nm is 19 A/cm², which gives of order 0.02 m/s even in free flux flow (assumed ρn ≈ 100 µΩ cm, Bc2 ≈ 10 T). The paper attributes the velocity to the microwave-induced current density and flux-flow viscosity (p. 7), but an alternating current gives no net drift, and the relation behind Fig. 2C's steps is in the missing supplement. No I-V steps are shown. Washboard experiments used dc and ac currents on a depinned lattice [C-008]. The mode-locked state is supported by a study of a charge-density wave [C-010]. Of the two "peaks", +3 dBm is 3.0σ and +1 dBm 1.6σ. The source of a0 = 25 nm could not be read.

Resolution: I-V locking steps that move with drive frequency.

### 3.2 Major

#### I-7: Model and data are processed differently, so β and the threshold crossing are poorly fixed (D-01, C-03, E-03)

The data are zeroed at −4.5 dBm; the simulation reads about 0.073 nV there and is not. With the baseline error carried as common to all points, both the plotted and the referenced curve are compatible with the data (chi2 2.1 and 3.5 for six points), so the visual agreement is not a test. Refitting from −4 to −2 dBm with consistent referencing gives β² = 86 ± 40, against 29.2; other windows and weightings give about 60 to 120. The simulated field scales as β² times power, so the 80 K crossing of 0.82 µT could lie anywhere from about −1 to −7 dBm. Its coincidence with the signal loss is therefore not established.

Resolution: one referencing for both, or signed voltages; a refit with an uncertainty.

## 4. Minor and cosmetic points

- C-07: a 110 K null with 0.07 nV errors is consistent with Eq. (2) but cannot show quantitative agreement with a 10⁻⁷ suppression.
- E-06: no point lies at +5.2 dBm, and the +6.5 dBm excursion (0.24 ± 0.11 nV) is weak against the model continuation (about 0.9 nV) but not resolved as a re-emergence from scatter.
- E-08: the linear control's slope above +4 dBm is −0.005 ± 0.010 nV/dB, so the cited downward trend is not resolved.
- A-03: the mixed state has a Hall component as well as a longitudinal one.
- E-11: the 65 K prediction is testable but inherits β and Bc1.
- p. 4: "B ∝ β²|E0i|" should have the field squared.
- γ denotes coefficients with different units in Eq. (2) and p. 6; the "per W" values do not say which power.
- Ref. [23] has a placeholder URL; Fig. 3 is a rendering.
- Tc is never given.

## 6. References

[15], [16] support their use as theory. [28] supports it in part: it is simulation. [30] and [31] support it in part, under conditions this experiment does not show. [33] does not support it. [25], [26], [27], [32] could not be assessed.

## 7. Methods

The helicity-switched lock-in concept, the averaging scheme and the stated link budget are sound starting points. Gaps: no bias or phase tests; data and model processed differently; SEMs below the implied noise floor; no magnetic shielding or vortex diagnostics; no screened-field calculation; no device characterization; supplement, data and code absent.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-4):

1. Signed X and Y versus power at +I, −I, 0 bias and source off, repeated in random order.
2. A calibrated ac-field test showing the contacts register a Hall voltage at 80 K.
3. An independent measurement of the induced field (NV or SQUID) against incident intensity.
4. Temperature series through a measured Tc in a shielded cryostat.
5. I-V curves with locking steps and their frequency dependence.
6. The supplement, simulation inputs and in-film field maps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: first observation of the steady-state microwave IFE | not established |
| C-06: response only below Tc | not established |
| B-04: no power-dependent counterpart under linear drive | established in part |
| D-03: 1.75 T/(W cm⁻²) | not established |
| D-05: exceeds optical benchmarks | not established |
| E-02: collapse above Bc1 | not established |
| E-05: re-emergence at washboard harmonics | not established |
| F-01: route to magnetic control and vortex spectroscopy | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Normal-fluid suppression at 5 GHz | 1 | Supported |  | Medium |
| A-02 | Fields permeate the whole film | 2 | Partially Supported | Major | Medium |
| A-03 | Moving vortices give longitudinal, not Hall, voltage | 1 | Partially Supported | Minor | Medium |
| A-04 | Hall voltage is quenched above Bc1 | 2 | Cannot Evaluate | Major | Low |
| B-01 | Apparatus isolates a genuine helicity response | 2 | Partially Supported | Major | High |
| B-02 | Contacts measure the optomagnetic Hall voltage | 3 | Unsupported | Critical | Medium |
| B-03 | Rectification and heating are excluded | 2 | Partially Supported | Major | Medium |
| B-04 | No power-dependent counterpart under linear drive | 2 | Partially Supported | Major | High |
| B-05 | Error bars are the SEM of independent blocks | 1 | Partially Supported | Major | Medium |
| C-01 | Monotonic change well outside the SEM | 2 | Partially Supported | Major | High |
| C-02 | Strict scaling with Eq. (1) | 3 | Unsupported | Critical | High |
| C-03 | Excellent agreement with simulation | 2 | Partially Supported | Major | High |
| C-04 | Low-power points are separated from the baseline | 2 | Partially Supported | Major | High |
| C-05 | The low-power signal is a genuine field-induced effect | 3 | Unsupported | Critical | High |
| C-06 | Response only below Tc | 3 | Unsupported | Critical | High |
| C-07 | Normal-state extinction matches Eq. (2) | 2 | Unsupported | Minor | High |
| C-08 | First observation of the steady-state microwave IFE | 3 | Unsupported | Critical | High |
| D-01 | Field enhancement factor β = 5.40 | 2 | Unsupported | Major | Medium |
| D-02 | Enhancement comes from geometry and contacts | 2 | Unsupported | Major | Medium |
| D-03 | Effective conversion 1.75 T/(W cm⁻²) | 3 | Unsupported | Critical | High |
| D-04 | Intrinsic gyration coefficient 59.9 mT/(W/cm²) | 3 | Unsupported | Major | High |
| D-05 | Exceeds optical benchmarks by orders of magnitude | 3 | Unsupported | Critical | Medium |
| E-01 | Signal clusters around zero above −1 dBm | 1 | Supported |  | High |
| E-02 | Collapse when the self-generated field exceeds Bc1 | 3 | Unsupported | Critical | High |
| E-03 | Simulated field crosses Bc1 at the suppression point | 3 | Unsupported | Major | High |
| E-04 | Two distinct re-emergent peaks at +1 and +3 dBm | 2 | Partially Supported | Major | High |
| E-05 | Peaks are the n = 3 and 4 washboard harmonics | 3 | Unsupported | Critical | High |
| E-06 | n = 5 absent and n = 6 weak | 2 | Unsupported | Minor | Medium |
| E-07 | n = 1 and 2 lie below the Bc1 threshold | 1 | Supported |  | Medium |
| E-08 | Thermal loading above +4 dBm | 2 | Unsupported | Minor | High |
| E-09 | Vortex lattice mode-locks into a sliding state | 3 | Unsupported | Major | High |
| E-10 | Pinning spacing a0 = 25 nm | 2 | Cannot Evaluate | Major | Low |
| E-11 | Threshold should shift to +3.25 dBm at 65 K | 2 | Partially Supported | Minor | Medium |
| F-01 | Route to contactless control and vortex spectroscopy | 3 | Unsupported | Critical | High |
| F-02 | Pathway to coherent control of qubits | 3 | Unsupported | Major | High |
| F-03 | Steady-state regime not previously observed | 1 | Supported |  | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [15] Majedi 2021 (preprint read) | full_text | confirmed |
| C-002 | [16] Mironov 2021 (preprint read) | full_text | confirmed |
| C-003 | [25] Chapman 1995 | abstract | unverified |
| C-004 | [26] Wördenweber 2006 | metadata | unverified |
| C-005 | [27] Doria 2008 | abstract | unverified |
| C-006 | [28] Yang 2022 | abstract | confirmed |
| C-007 | [30] Bogush 2025 (preprint read) | full_text | confirmed |
| C-008 | [31] Harris 1995 | abstract | confirmed |
| C-009 | [32] Pantoja and Strickland 2023 | abstract | unverified |
| C-010 | [33] Mallayya 2024 (preprint read) | full_text | confirmed |
| C-011 | Lipavsky et al., cond-mat/0104192 | full_text | confirmed |
| C-012 | Stan, Field, Martinis 2004 | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information was not available, so derivations, simulation setup and any further data were not assessed.
- No raw data exist publicly; values come from digitizing the embedded Fig. 2 raster (about 0.003 nV).
- Full text was not reached for [25], [26], [27], [28], [31], [32] and Stan et al.; [15], [16], [30], [33] were read as preprints.
- The network refused several publisher and repository hosts.
- Repository copies of [27] listed by OpenAlex were not reachable.
- The screening, noise-floor and vortex-speed figures are order-of-magnitude estimates with the assumptions stated.
- Priority was checked by web search only.
- References [1], [12], [13], [17], [24], [36], [37] were not record-checked.
