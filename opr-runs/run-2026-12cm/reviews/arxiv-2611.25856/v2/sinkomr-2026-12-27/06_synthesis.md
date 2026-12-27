# Review of "Precise experimental investigation of the reflection properties caused by s-polarized evanescent waves and the Casimir puzzle"

| | |
|---|---|
| Paper | arXiv:2611.25856v2 (listed as Phys. Rev. A 114, 062805, 2026) |
| Notices on the paper | none found on the arXiv listing or in the record lookup; publisher page not reachable |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the magnetic field that a copper plate "reflects" from a small oscillating coil at 12-50 Hz and compares it with classical electrodynamics using the Drude permittivity. It concludes that Drude is excluded, both in size and, qualitatively, in phase, and that this explains the Casimir puzzle. The qualitative conclusion does not stand. The theory is written with exp(-i omega t), where a positive phase is a lag; the lock-in reading, where a positive phase is a lead, is compared with it directly. Reversing the sign of one of them makes the measured phases agree with Drude theory to 1.7 degrees rms over all 150 points, and the imaginary part then has the predicted sign. Read as the paper reads it, the plate would have to supply energy, against passivity, or respond in a sharply resonant way that copper is not known to do. What remains is a magnitude deficit of 9-41% for which the paper offers no control separating copper's response from the apparatus. The extension to the Casimir effect does not follow in either case.

**In plain language.** The experiment checks a textbook description of how metals respond to slowly changing magnetic fields and reports that it fails. The most striking part of the failure appears to come from two different ways of counting the timing of a wave, not from the metal. The measured signals are still somewhat weaker than predicted, and the experiment does not show why. So these results do not show that the textbook description is wrong.

## 2. What the paper establishes

- The lateral field at the coil height depends only on the s-polarized (evanescent) reflection coefficient (A-02), and the stated Drude calculation is correct: it was reproduced independently here (C-05).
- The readings have clear, smooth trends with height, frequency and separation and are repeatable (C-01, D-01). The phase data are a useful result: up to a sign convention they agree closely with Drude theory.
- Measured magnitudes lie below the Drude calculation at all 150 points (the narrower part of C-02 and C-03).
- A plasma-model response is far from the magnitude data at these frequencies (E-01).
- Point-dipole and plate-size corrections are small (B-07, B-08), the theory-band propagation is sound (B-10), and the statement of the theoretical origin of the Casimir discrepancy matches the cited theory (A-01, F-03).
- Plotting every point as vector graphics made a full re-analysis possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The phase and imaginary-part disagreement is a sign-convention mismatch (D-02, D-03, D-04)

Eqs. (13)-(23) use exp(-i omega t + i phi) and set the lock-in reading equal to +phi. A dual-phase lock-in with a sine reference reports signal phase minus reference phase, so a lead is positive [C-006]; in the theory's convention that reading is -phi. At x = h = 42 mm the data and minus the Drude phase are, in degrees: 32.4 and 33.6 (12 Hz), 29.4 and 30.2 (15 Hz), 26.5 and 26.3 (20 Hz), 23.8 and 23.8 (25 Hz), 17.7 and 17.8 (50 Hz). Over all points the difference is -5.0 to +0.9 degrees.

A check that does not depend on the instrument: a passive plate must have Im R_s >= 0 for evanescent waves [C-005]. The weight in Eq. (5) is then almost entirely of one sign, so Im B_x is negative unless Im R_s is concentrated at k x above 3.8. With Im R_s between 0 and 1 a positive Im B_x could reach about 3 nT at x = h = 42 mm (estimate by this review), against the +109 nT read.

The "opposite trends" with height and frequency disappear with the same change (D-02), as does most of the one with separation; a difference of a few nT in the separation trend remains at h = 62 mm (D-05, Minor). E-02 (Minor) has the same origin.

![Measured phase against the Drude phase with its sign as published and reversed](figures/phase_sign.png)

*Dots: data read from Fig. 5 of Dhital et al., arXiv:2611.25856; lines: Drude phase computed by this review from the paper's Eqs. (5), (26), (27), dashed as published and solid with the sign reversed. Redrawn plot.*

What would resolve it: a known lag (an RC element) inserted in the sensor line, with the change of reading compared with Eq. (22); or a measurement at a few kHz, where the reading should fall toward zero from positive values.

#### I-2: "Drude is excluded", and the Casimir conclusion, are not established (F-01, F-02)

With I-1, the remaining evidence is the magnitude deficit (I-3), whose origin is undetermined, and phase residuals of up to 5 degrees, which exceed the quoted errors but have no control either. Even a confirmed anomaly here would sit at ck/omega of 1e7-1e9 and tens of hertz, while the paper states that the Casimir contribution comes from 1e2-1e4 (Sec. VII); at a typical 500 nm separation that means frequencies of roughly 1e10-1e13 rad/s against 75-314 rad/s here (estimate by this review). No relation between the two regimes is given. What would resolve it: the controls of I-3, then a response model fitted to these data that also predicts the force data.

### 3.2 Major

#### I-3: The magnitude deficit has no control against the apparatus (C-02, B-01, B-09)

All magnitudes are 10-37 nT below the Drude values (C-02). This exceeds the repeatability arms, but those do not include absolute accuracy (B-09). The AC calibration cross-check is reported without numbers (B-01). No measurement with a known answer was made after assembly. A single factor of 0.86 on the theory fits all 150 magnitudes to 4.3% rms (this review's fit), so a scale error is a live explanation, though the residual structure shows it is not the whole of it. A height offset alone fits less well and finite plate size contributes about 1%. A genuine change of copper's response would need to alter magnitudes by 10-40% while leaving phases nearly unchanged. What would resolve it: the direct-field readings already taken in the reference configuration compared with the dipole formula; the same geometry at 1-10 kHz, where the plate acts as a mirror; a second conductor.

#### I-4: The quoted deviation range does not match the figures (C-03)

Eq. (28) applied to the plotted data gives 8.9% to 41%, not 11% to 28%; 134 of the 150 points fall inside the quoted range (for example 61.8 nT against 87.3 nT at 12 Hz, x = h = 62 mm, visible in Fig. 4(a)). Deviations exist; the headline numbers need correction.

#### I-5: Passivity does constrain evanescent waves (F-04)

Sec. VIII says causality, Kramers-Kronig relations and passivity impose no constraint on the phase of the reflection coefficient for evanescent waves. The cited work says that one particular sufficient condition gives no simple condition there [C-004]. Passivity at real frequency and wave vector requires Im R_s >= 0 [C-005].

#### I-6: Conclusions about nonlocality and the plasma model go beyond the data (F-05, F-06)

At k of order 1/h the nonlocal correction in copper is of order (kl)^2, about 3e-12 with a mean free path near 80 nm (estimate by this review). The data do not measure anything near the Casimir region, so they cannot show that the plasma model's success there is fortuitous.

## 4. Minor and cosmetic points

- A-03: induced-field amplitude and phase above conductors have been measured before [C-007], so the statement that this wave region is unexplored is too strong.
- B-05: the plotted magnitudes match the emf values before background subtraction (381 nV gives 203 nT; 360 nV gives 192 nT). Subtract as a vector (X, Y) and say which was plotted.
- B-02: coil moments quoted to 0.02-0.4% without a budget.
- B-03: phase zeroing removes circuit phases but the data-theory residual (up to 5 degrees) exceeds the quoted 0.02 degrees.
- B-04, B-06: the RC/RL sign test and the 0.0085 degree alignment are asserted without data.
- B-08: the finite-plate argument should use plate size over h, not k_d r.
- C-04: Eq. (29) gives 6.5-38%, not 7-26% (148 of 150 points are inside 7-26% after rounding).
- D-05: the "opposite tendency" with separation does not hold for all heights and frequencies.
- E-02: in the paper's own convention a zero phase is closer to the data than the Drude curve; the statement is right only after I-1.
- Cosmetic: Sec. IV refers to Eq. (9) for the sensor area (it is in Eq. (8)); Sec. VII refers to the relative deviation as (30) where (28) is meant; "lateral force magnitude" should be "lateral field magnitude".
- Not stated: whether lock-in rms readings were converted to peak values.

## 6. References

The theory papers (C-001, C-002) support their use. The authors' earlier Letter (C-003) reports the same kind of magnitude deficit from the same apparatus and is not independent evidence; its preprint does not state the 11-28% range. Gralak et al. (C-004) support only a narrower statement than Sec. VIII attaches to them. A measurement reporting agreement with Drude in Casimir forces (C-008) is not mentioned. References without identifiers were not record-checked, and [59], [60] and the Casimir experiments were not opened.

## 7. Methods

Sound: the theory calculation, its error propagation, the full display of all data, and repeated readings with stated statistics. Gaps: phase convention between instrument and theory; no known-answer control of the assembled apparatus; scalar background subtraction that does not match the plotted numbers; incomplete absolute uncertainty; no data statement.

## 8. What would settle the open questions

1. **(Smallest set, Critical)** A known-lag test of the lock-in sign against Eq. (22).
2. **(Smallest set, Critical)** The same geometry at 1-10 kHz, where any good conductor must give the image field with a phase near zero.
3. The direct-field readings compared with the dipole formula at each x.
4. A second conductor or plate thickness.
5. A table of raw X and Y with and without the plate.
6. A finite-element model of the actual coils and 30 cm plate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: field probes only s evanescent waves | established |
| B-09: high-precision measurement | established in part |
| C-02: quantitative disagreement with Drude | established in part |
| C-03: deviations of 11-28% | established in part |
| D-03: qualitative disagreement in phase | contradicted |
| D-04: Im B positive against Drude | contradicted |
| F-01: Drude response excluded | not established |
| F-02: explains the Casimir puzzle | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Casimir puzzle exists | 1 | Supported | none | Medium |
| A-02 | Lateral field probes only s evanescent waves | 1 | Supported | none | High |
| A-03 | Regime never probed | 2 | Contradicted | Minor | Medium |
| B-01 | Two calibrations agree | 1 | Unsupported | Major | High |
| B-02 | Calibration uncertainties | 2 | Unsupported | Minor | Medium |
| B-03 | Phase zeroing removes systematic shifts | 2 | Partially Supported | Minor | Medium |
| B-04 | Lock-in sign tested with RC and RL circuits | 1 | Unsupported | Minor | Medium |
| B-05 | Background subtracted | 1 | Contradicted | Minor | Medium |
| B-06 | Misalignment tolerance met | 2 | Unsupported | Minor | Medium |
| B-07 | Point-dipole approximation | 1 | Supported | none | Medium |
| B-08 | Finite plate size has no effect | 1 | Partially Supported | Minor | Medium |
| B-09 | High-precision measurement; errors are random | 2 | Partially Supported | Major | High |
| B-10 | Theoretical band error | 1 | Supported | none | Medium |
| C-01 | Magnitude trends | 1 | Supported | none | High |
| C-02 | Quantitative disagreement with Drude | 3 | Partially Supported | Major | High |
| C-03 | Range 11-28 percent | 3 | Partially Supported | Major | High |
| C-04 | Real part deviation 7-26 percent | 2 | Contradicted | Minor | High |
| C-05 | Theory computed as stated | 1 | Supported | none | High |
| D-01 | Phase readings and trends | 2 | Supported | none | High |
| D-02 | Theory phase trend contrary to data | 3 | Contradicted | Major | High |
| D-03 | Qualitative disagreement in phase | 3 | Contradicted | Critical | High |
| D-04 | Im B positive against Drude | 3 | Contradicted | Critical | High |
| D-05 | Im B separation trend opposite to theory | 2 | Contradicted | Minor | High |
| E-01 | Plasma model worse in magnitude | 1 | Supported | none | High |
| E-02 | Plasma phase worse | 1 | Contradicted | Minor | High |
| F-01 | Drude excluded | 3 | Unsupported | Critical | High |
| F-02 | Explains the Casimir puzzle | 3 | Unsupported | Critical | High |
| F-03 | Puzzle arises from s evanescent waves | 2 | Supported | none | Medium |
| F-04 | No passivity constraint for evanescent waves | 3 | Contradicted | Major | High |
| F-05 | Nonlocal response is needed | 3 | Unsupported | Major | Medium |
| F-06 | Plasma success is fortuitous | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Klimchitskaya et al., Universe 8, 574 | full_text (preprint) | confirmed |
| C-002 | Klimchitskaya et al., EPL 139, 66001 | full_text (preprint) | confirmed |
| C-003 | Dhital et al., EPL 151, 26002 | full_text (preprint) | confirmed |
| C-004 | Gralak et al., JOSA A 32, 456 | full_text (preprint) | confirmed |
| C-005 | Joulain et al., Surf. Sci. Rep. 57, 59 | full_text (preprint) | confirmed |
| C-006 | Harvie and de Mello, arXiv:2211.08889 | full_text | confirmed |
| C-007 | Wickenbrock et al., arXiv:1603.05067 | full_text | confirmed |
| C-008 | Sushkov et al., Nature Physics 7, 230 | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- The published version and the publisher page were not opened. All journal sources were read as preprints, in the parts relevant here rather than in every section.
- The SR830 manual could not be reached; the lead-positive convention rests on C-006 and on standard lock-in practice. The finding also rests on passivity, which does not depend on the instrument.
- The data were recovered from the figures' vector graphics, not from a data file.
- The sheet model used for plate size is approximate and was used only for differences.
- The origin of the magnitude deficit was not identified.
- Casimir experiments cited by the paper, and most other references, were not opened.
