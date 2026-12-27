# Review of "Magnetization and Josephson current coupling drives the Josephson diode effect in FeTe0.55Se0.45 van der Waals junctions"

| | |
|---|---|
| Paper | arXiv:2610.29124v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Josephson junction made by restacking two cleaved FeTe0.55Se0.45 flakes. It shows a diode-like asymmetry of the switching current (35.2 against 28.9 µA at zero applied field), a sweep-direction-dependent interference pattern, a finite-voltage feature near 170 µV, and half-integer Shapiro steps whose ±1/2 members differ. These observations are largely shown. What is not established is the title claim, that coupling between interfacial magnetization and the Josephson current causes the diode effect. The most important reason is that the model offered for it, as written, gives no diode effect at zero field, while no measurement separates magnetization from a few-gauss field offset, trapped flux or self-field. The paper's own data put the centre of the diode curve about 4 G from zero applied field, and most of the zero-field value sits in a fast oscillation of Ic(B) that the paper sets aside.

**In plain language.** The device lets more supercurrent flow one way than the other, and that is convincingly measured in one device. The paper says tiny magnets at the contact between the two crystals are the cause. The evidence does not yet rule out more ordinary causes, and the calculation offered in support does not reproduce the main effect.

## 2. What the paper establishes

- A cold, inert-atmosphere restacking recipe (A-01) giving a junction with the expected layer spacing in STEM (A-02) and Josephson coupling below about 6 K (A-03).
- A switching-current asymmetry of 9.8 % at zero applied field with fully separated 100-sweep distributions (B-01), giving stable rectification over 5,000 cycles (B-02). The switching-current procedure is clearly described.
- A sweep-direction-dependent interference pattern (D-01), and a feature at a fixed voltage near 170 µV (D-04; 82 GHz, D-07) that is unlikely to be a junction Fiske mode (D-05).
- Half-integer Shapiro steps with a ±1/2 asymmetry at low rf power (E-02), reproduced by a phenomenological two-harmonic RCSJ model with a phase shift (E-04).
- Equation (1) is a legitimate φ0-junction form (C-01) that can give a diode when the moment is fixed and nonzero (C-02). The quoted benchmark I2/I1 ≤ 0.4 for short ballistic junctions is correct (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The magnetic origin of the diode effect is not shown (F-01, F-02, C-03, F-04)

*Calculation from the paper's equations.* Eq. (S1) couples the two moments antiferromagnetically, so at rest mt = -mb and m+ = 0. Supp. Note 3B gives m+ = η(h + αΓ sin φ) to first order. At h = 0 the moment is induced by the current and odd in φ, so sin(φ - α·m+) + i2 sin 2φ is odd in φ and Ic+ = |Ic-|. The stated model therefore has no zero-field diode unless a remanent net moment is added, which the model does not contain. Consistently, the simulated patterns (Supp. Fig. 3c-d) read about 2 % or less at zero flux against about 10 % measured (C-03). The simulated Bx pattern is also off-centre (peaks at Φ/Φ0 = -0.07 and -0.13, nodes at -1.08 and +0.90), which the equations' field-reversal symmetry does not allow without an unstated offset or initial moment.

The three data sets are matched with different inputs: α = (-15, 75), (-6, 30), (40, 20); i2 = -0.2, -0.1, +0.1. So "unified mechanism" (F-02) and a route that pinpoints the mechanism (F-04) are not shown; the probes are a reasonable set, but none is paired with a result that would differ under a non-magnetic cause.

*What would resolve it:* change the magnetization at fixed effective field and follow the diode sign; show a simulation with one parameter set and a stated initial state that yields the measured η(B) including η(0).

### 3.2 Major

#### I-2: Field zero, trapped flux, self-field and replication (B-03, B-04, B-07)

*Read from figures.* The η(Bx) curve (Fig. 2d) crosses zero near -3.5 G and is most nearly antisymmetric about -4 G; η goes from about 0 there to +10 % at zero applied field. The interference maximum moves from -6 to +22 G with sweep direction (Fig. 3a), so a few-gauss offset is well within this device's history dependence. No remanence calibration, warm-up control, contact exchange or second device is reported. Golod and Krasnov obtain zero-field diodes in non-magnetic Nb junctions from self-field plus a trapped vortex [C-001]; in their modelling vortex stray field alone is not enough, nonuniformity is also needed, and this device's pattern (Fig. 2c) suggests nonuniformity. Qiu et al. had already reported a field-free diode in stacked Fe(Te,Se) junctions, switching between thermal cycles [C-002], which the paper does not mention; it makes repeatability across cooldowns the relevant test.

*What would resolve it:* degauss, warm above Tc, measure Ic±(B) from small fields, repeat for both histories, several cooldowns, a second device and swapped contacts.

#### I-3: The set-aside oscillation carries most of the zero-field signal (B-08)

*Read from figures.* Removing the 10-15 G component with the paper's own filter (Supp. Fig. 3a) takes the zero-field η from about 10 % to about 2 ± 1 % (read at 900 dpi: filtered curves about 31.0 and 29.6 µA). The paper calls that component not directly relevant to the diode effect. The filtered envelopes are still offset in field, so the offset itself does not depend on the component, but the size of the zero-field value largely does.

*What would resolve it:* show η(B) before and after filtering and account for the fast component.

#### I-4: The magnetic reading of the dc data and the proposed magnetic structure (D-02, D-06, D-08, D-09, F-03)

Hysteresis is consistent with interfacial magnetism, and surface ferromagnetism in this material has Kerr evidence [C-004] (polar, so out-of-plane, while the model uses in-plane moments), but magnet remanence and flux pinned in the flakes are not excluded (D-02). The 170 µV feature follows the Josephson current, yet nothing tests that it is magnetic; an electromagnetic mode would also be field-direction independent (D-06). The simulation takes ωM as input, shows no voltage scale, and its ωM/ωJ = 0.87 is about half what the measured IcR ≈ 100 µV suggests (this review's estimate; R is not stated) (D-08). The antiferromagnetic structure is an assumption (D-09, F-03). (S4) gives BM = 2000 G, which for g = 2 corresponds to about 6 GHz, not 82 GHz; the µ0 convention in the printed definitions is inconsistent, so this check carries that caveat.

*What would resolve it:* temperature and large-field dependence of the feature; independent magnetometry of the interface; stated R, I1, Jex, K1, Ms.

#### I-5: What the microwave data say about the current-phase relation (E-05, E-07, E-08, E-09)

At 75 G, near a minimum where Ic is about 3 µA rather than zero, a nonuniform junction in a field can give both an effective second harmonic and a phase shift without magnetism [C-001, C-005]. The controls in Supp. Fig. 8 cover only a uniform CPR with one ingredient removed. No Ic(T) is shown to exclude a 0-π effect (E-07). No uncoupled simulation or effective harmonic is given for the claimed enhancement (E-08); this review's static estimate from (S4) and (S10) gives I2/I1 ≈ -0.28, an enhancement in magnitude over the intrinsic 0.1 but not the fitted +0.7. The coupled run uses α mainly along x although Supp. Note 1 assumes it mainly along y (E-09).

*What would resolve it:* data at -75 G and away from the node; a Jc(y) fit without magnetism; a Γ = 0 run.

## 4. Minor and cosmetic points

- B-05: the text gives maxima at -6 and -10 G and antisymmetry about -8 G; Fig. 2c puts the maxima near -2 and -5 G, and Fig. 2d reads η = -10 % at -8 G, with the best antisymmetry about -4 G.
- B-06: Fig. 2d spans about -15 % to +18 %, not ±20 %.
- D-03: Qiu et al. report hysteresis after large field bias with ill-developed patterns [C-002].
- E-01: at 75 G η is about +5 % on a steep slope.
- E-03: the asymmetry is not resolved for ±5/2 and ±7/2.
- F-05: the device-design implication is not demonstrated.
- Fig. 3a caption says "differential conductance (dV/dI)"; it is resistance.
- Supp. Fig. 7 caption cites Fig. 3c and 3d for data of Fig. 4.
- Fig. 1d marks Tc,FTS near 13 K; the text says 13.5 K.

## 6. References

Qiu et al. [C-002] supports the hysteresis statement in part. Buzdin [C-003] (abstract), Farhang [C-004], Zhang [C-005], Hart [C-006], Stoutimore [C-007] (abstract), Ai [C-008] and Shukrinov [C-009] (abstract) support the statements they were checked for. The linked corrections on Zaki et al. [C-010] and Willsch et al. [C-011] were not read; no finding rests on either. Record lookups on the other references checked found no mismatch; a few were not checked. The supplement relies on an unpublished theory paper for part of the model.

## 7. Methods

Switching statistics are sound and clearly described; raw curves are shown beside filtered ones; Shapiro sweep directions are compared at more than one frequency. Gaps: no field-zero calibration or history protocol; flake thicknesses and number of devices not stated, so the flux scale (first minimum near 78 G, an effective magnetic thickness of about 16 nm by this review's estimate) cannot be checked; self-field and nonuniform current not addressed; model parameters vary between data sets; data only on request and no code statement.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical finding.

1. Zero-field diode after degaussing and warm-up, over several cooldowns and both field histories, with a change of magnetic state that is shown to flip or remove it.
2. A simulation with a single parameter set, stated initial state and released code that produces η(B) including η(0).
3. A second device and a current-contact exchange.
4. η(B) with and without the fast component, and its origin.
5. Shapiro data at -75 G and other fields; fit with nonuniform Jc.
6. Temperature and large-field dependence of the 170 µV feature.
7. Flake thicknesses, R, raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: robust zero-field diode response | established in part |
| D-01: hysteretic interference pattern | established |
| D-06: resonance evidences magnetism coupled to the current | established in part |
| E-02: asymmetric half-integer Shapiro steps | established |
| E-05: second harmonic and magnetization-induced phase shift | established in part |
| F-01: diode effect originates from magnetization-current coupling | not established |
| F-04: transport route that pinpoints the mechanism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cold stacking procedure | 1 | Supported | none | High |
| A-02 | Interface spacing in STEM | 2 | Supported | none | Medium |
| A-03 | Two-step transition and Josephson coupling | 1 | Supported | none | High |
| B-01 | Zero-applied-field switching asymmetry | 2 | Supported | none | High |
| B-02 | Rectification is stable | 1 | Supported | none | High |
| B-03 | Robust zero-field diode in "our devices" | 2 | Partially Supported | Major | High |
| B-04 | Zero-field diode assigned to the interface | 3 | Unsupported | Major | High |
| B-05 | Stated symmetry field and maxima | 2 | Contradicted | Minor | High |
| B-06 | Range of diode efficiency | 1 | Partially Supported | Minor | High |
| B-07 | Envelope offset assigned to magnetoelectric coupling | 3 | Unsupported | Major | Medium |
| B-08 | The 11 G oscillation is set aside | 2 | Partially Supported | Major | Medium |
| C-01 | φ0 form of the current-phase relation | 2 | Supported | none | Medium |
| C-02 | Both terms give a diode | 1 | Supported | none | High |
| C-03 | Simulated Fraunhofer nonreciprocity | 2 | Partially Supported | Major | Medium |
| D-01 | Hysteretic Fraunhofer pattern | 2 | Supported | none | High |
| D-02 | Hysteresis read as interfacial magnetism | 2 | Partially Supported | Major | Medium |
| D-03 | Prior hysteretic patterns in FTS junctions | 2 | Partially Supported | Minor | High |
| D-04 | Fixed-voltage feature | 2 | Supported | none | High |
| D-05 | Exclusion of Fiske steps | 2 | Supported | none | Medium |
| D-06 | Resonance identified as magnetic | 3 | Partially Supported | Major | Medium |
| D-07 | Frequency conversion | 1 | Supported | none | High |
| D-08 | Simulated resonance steps | 2 | Partially Supported | Major | Medium |
| D-09 | Softened antiferromagnetic resonance | 3 | Unsupported | Major | Medium |
| E-01 | Choice of 75 G | 1 | Partially Supported | Minor | Medium |
| E-02 | Asymmetric half-integer steps | 2 | Supported | none | Medium |
| E-03 | Asymmetry in higher half steps | 2 | Partially Supported | Minor | Medium |
| E-04 | Phenomenological RCSJ simulation | 1 | Supported | none | Medium |
| E-05 | CPR contributions and magnetic origin of the phase shift | 3 | Partially Supported | Major | Medium |
| E-06 | Benchmark of 0.4 | 2 | Supported | none | Medium |
| E-07 | No 0-π transition, hence an extra contribution | 2 | Unsupported | Major | Medium |
| E-08 | Feedback enhancement of the second harmonic | 2 | Partially Supported | Major | Medium |
| E-09 | Coupled simulation of the asymmetry | 2 | Partially Supported | Major | Medium |
| F-01 | The diode originates from magnetization-current coupling | 3 | Unsupported | Critical | High |
| F-02 | Unified mechanism | 3 | Unsupported | Major | High |
| F-03 | Interfacial magnetic structure | 3 | Unsupported | Major | Medium |
| F-04 | A route to pinpoint the mechanism | 2 | Partially Supported | Major | Medium |
| F-05 | Device design implication | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Golod and Krasnov, Nat. Commun. 13, 3658 (2022) | full_text | confirmed |
| C-002 | Qiu et al., Nat. Commun. 14, 6691 (2023) | full_text | confirmed |
| C-003 | Buzdin, PRL 101, 107005 (2008) | abstract | confirmed |
| C-004 | Farhang et al., PRL 130, 046702 (2023) | full_text | confirmed |
| C-005 | Zhang et al., SciPost Phys. 16, 030 (2024) | full_text | confirmed |
| C-006 | Hart et al., PRB 100, 064523 (2019) | full_text | confirmed |
| C-007 | Stoutimore et al., PRL 121, 177702 (2018) | abstract | confirmed |
| C-008 | Ai et al., Nat. Commun. 12, 6580 (2021) | full_text | confirmed |
| C-009 | Shukrinov et al., PRB 99, 224513 (2019) | abstract | confirmed |
| C-010 | Correction to Zaki et al., PNAS (2021) | metadata | unverified |
| C-011 | Publisher correction to Willsch et al., Nat. Phys. 20 (2024) | metadata | unverified |

## Appendix C: Limits of this review

- Values from plots were read or digitized from the PDF figures; uncertainties are about ±1 G and ±1 % unless stated.
- No raw data or code were available. The model arguments are analytic or simple static estimates, not a re-run of the simulations.
- The unpublished theory paper cited in the supplement could not be read.
- Several texts were read as arXiv versions, and only in the passages relevant here.
- Citation verification is partial: the two correction notices (C-010, C-011) were not read, the benchmark sources on the core checklist cards were not opened, and the paper's background references were checked at record level at most.
