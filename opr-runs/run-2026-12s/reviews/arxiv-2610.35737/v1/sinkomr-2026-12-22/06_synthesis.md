# Review of "Local Broadband Gigahertz Spectroscopy via SQUID-on-Tip DC Readout"

| | |
|---|---|
| Paper | arXiv:2610.35737 v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a tapping-mode SQUID-on-tip microscope that detects GHz signals through Shapiro steps and Ic suppression read at low frequency, and applies it to one Nb λ/4 resonator. The detection principle works: steps fall at nΦ0f, Ic tracks the resonator through its power-dependent shift and bifurcation, and maps show a microwave response around the shorted end with a pickup that extends well beyond the SQUID loop. The wider claims are stronger than the data. Response across a broad band is not shown, the comparison with transmission has an unreported offset of about 0.6 MHz and an undefined axis, the static-field features are identified without controls, and no correlation with local structure is demonstrated. The main reason is that the probe's coupling to fields is uncalibrated, frequency dependent and extended.

**In plain language.** The authors built a tiny magnetic sensor on a scanning tip that can "hear" microwave signals on a chip using only slow electronics, and it does pick up the resonance of a test circuit. It picks up signals through its wiring over a region much larger than the sensor, and it responds well only at some frequencies. Some of the finer things the images are said to show still need checks.

## 2. What the paper establishes

- Shapiro steps at the expected voltages identify the drive (A-02), with both odd and even orders, which with the small loop area points to a current drive (B-01). RSJ modelling reproduces the linear Ic suppression (B-03), and the quoted 13.9 µA amplitude agrees with an independent integration done for this review (B-05).
- The drive coupled into the SQUID is read with DC electronics as an effective current; the paper states that its relation to the field at the sample is unknown (A-03, p. 5).
- Around 4.10 GHz the SQUID Ic is suppressed only across the resonance (C-06), with a resonance frequency and Q from transmission that fit the data (C-04).
- Maps show the response over the shorted end, recorded with a noisy but recognizable height image (D-01, D-05, F-05), an extended pickup set by the probe rather than the loop (E-01), and a flux model that reproduces the tail toward the upper right at the bend (E-04).
- No closer implementation opened here combines this with topography (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A broadband local probe is not yet demonstrated (C-01)

In Fig. 8, swept from 2 to 6 GHz at 0 dBm supplied, Ic dips only near 2.2, 2.37, 2.56, 2.87, 3.09 and 4.10 GHz; SI 7.3 attributes the first five to probe self-resonances and the last to non-local coupling, and notes that a self-resonance is not needed at the resonator. The title and Sec. 3 do not carry these limits. A calibrated response versus frequency and position would resolve this.

#### I-2: Agreement with transmission is qualitative, with an unreported offset (C-02)

Extrema read from Fig. 2c and 2d (± 0.05 MHz) are 4.10241/4.10183, 4.10197/4.10137 and 4.10074/4.10050 GHz at -40, -33 and -26 dBm. The low-power offset, about 0.6 MHz, is about 0.7 of the linewidth of 0.82 MHz. The shift and jump appear in both, but probe loading, temperature or cooldown differences are untested. Separately, the Fig. 2c axis (C-03) is not defined well enough to check. Simultaneous sweeps and a tip-retracted trace would resolve it.

#### I-3: Static features are identified without controls (D-02, D-03)

dV/dI structure is recorded under microwave drive in a channel that depends on drive amplitude. Its sharp features, and the granular contrast far from the resonator (Fig. 3f), are plausibly static, but calling the edge contrast Meissner currents, with no static field stated and no microwave-off or field-reversal control, is not established. Vortices have a plausible density for an ambient field but no field dependence. Microwave-off maps at two fields would resolve this.

#### I-4: Resolution analysis and the platform conclusion go beyond the model and the maps (E-02, F-04)

The flux model integrates a probe-free field over the superconducting arm surfaces without screening or electric coupling, is compared only after normalization, and gives no resolution figure or simulated design. No map relates a microwave feature to a structural or magnetic one. A screening-inclusive simulation and one measured correlation would settle this.

## 4. Minor and cosmetic points

- A-01 (Partially Supported): Effective area 0.080 µm² is a third larger than the SEM 0.06 µm²; agreement is only rough.
- A-03 is Supported as an effective current; no calibration against frequency or uncertainty is given.
- A-04 (Partially Supported): The junction timescale allows 1–20 GHz; the assembled probe was shown to respond only at a few frequencies up to 4.1 GHz.
- B-02 (Partially Supported): Pickup by an extended part of the probe is well supported; the route (inductive, capacitive or through wiring) is not separated.
- B-04 (Unsupported): No thermal model, temperature dependence or noise measurement is shown for the floor.
- B-06 (Partially Supported): The arithmetic is right, but the loss budget and field model carry unquantified uncertainty.
- C-03 (Cannot Evaluate): The plotted changes, in µW, are 2.4 to 3.4 times the legend power. They are possible only if "Pin" means the generator power, as in Table 1; the paper should define the axis.
- C-05 (Partially Supported): Response at the magnetic antinode supports magnetic pickup; the open end, needed to test electric coupling, is not measured.
- C-07 (Partially Supported): The resonance is visible over the feedline; attributing it to lead pickup of the distant resonator is one of two explanations.
- C-08 (Partially Supported): Coupling resonances outside the sample line are indicated; that they belong to the probe is not tested.
- D-04 (Unsupported): No field dependence, count or profile analysis supports a one-to-one assignment.
- D-06 (Partially Supported): The signal falls to zero only toward negative x; along y it is still about 0.13 and 0.65 of the maximum at the scan limits.
- E-03 (Partially Supported): Peak and decay are reproduced in outline, with differences up to about a quarter of full scale.
- E-05 (Unsupported): The cancellation explanation is argued from colour maps and not computed.
- F-02 (Unsupported): "Limited primarily by the probe temperature" is not tested: one SQUID temperature, no noise measurement or sensitivity figure.
- F-03 (Partially Supported): Reference [31] reports a Josephson junction on a tip with Shapiro-step, voltage-tracked, field-free GHz imaging at sub-micron resolution and detection above 200 GHz, without topography [C-001]. The paper groups it with largely static and low-frequency work; a direct comparison is needed.
- The dashed threshold in Fig. 1d is drawn near -30.7 dBm but labelled -31.8 dBm; the text calls the Ic fall linear in "microwave power" (p. 6) where it is linear in amplitude.
- The design frequency 4.8 GHz against 4.10 GHz measured is not explained.
- Fig. 4: the text says AFM topography is overlaid, the caption says resonator edges; measurement power and frequency are not given.
- The cryostat is called a closed-cycle helium refrigerator (SI 7.2) and a Bluefors cryostat (p. 6); this may be one system.
- Reference [13] carries a DOI [C-008] that resolves to a different paper; the correct one is 10.1063/1.118033 [C-007].

## 6. References

[31] does not fit the "static signals and low-frequency excitations" description of its reference group, which the paper hedges with "largely" (C-001). [32] supports the setup (C-005). [61] supports probe resonances in part (C-003). [65] supports the even-step argument at zero static flux (C-002). Reference [62] carries a published correction to a reduced-frequency definition, which affects no verdict here (C-009).

## 7. Methods

Step detection and RSJ matching are sound for an effective current. Coupling calibration, the transmission comparison, controls for the static channels, screening in the probe model, uncertainties and a data statement are missing.

## 8. What would settle the open questions

1. Calibrated SQUID response versus frequency (2 to 6 GHz or wider) and tip position.
2. Simultaneous S21 and ΔIc sweeps, with the tip engaged and retracted; raw S21 units.
3. ΔIc at the open end of the resonator.
4. dV/dI and height maps with microwaves off and at two cooling fields.
5. A screening-inclusive probe simulation with a resolution figure.
6. Threshold versus SQUID temperature.
7. One measured correlation between the microwave map and a known structural or magnetic feature.

No finding is Critical; items 1, 2, 4, 5 and 7 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: The resulting Shapiro steps provide a direct measure of the microwave frequency | established |
| A-03: and a means to quantify the coupled microwave power, using only low-frequency el | established |
| C-01: demonstrates that the SOT can serve as a local broadband microwave probe | established in part |
| C-02: local spectroscopy reproduces the power-dependent resonance and nonlinear bifurc | established in part |
| D-01: Spatially resolved measurements map the microwave response while simultaneously  | established |
| D-02: while simultaneously recording topography and static magnetic features, includin | established in part |
| E-02: Electromagnetic simulations reveal how coupling through the superconducting prob | established in part |
| F-04: these capabilities establish a platform for correlating microwave circuit dynami | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | in good agreement with the geometrical area of the device as | 1 | Partially Supported | Minor | High |
| A-02 | The resulting Shapiro steps provide a direct measure of the  | 1 | Supported | none | High |
| A-03 | and a means to quantify the coupled microwave power, using o | 2 | Supported | none | Medium |
| A-04 | the device is ideally suited for probing the 1–20 GHz freque | 2 | Partially Supported | Minor | Medium |
| B-01 | the device is predominantly driven by an oscillating microwa | 2 | Supported | none | High |
| B-02 | We propose that the superconducting leads contacting the SQU | 2 | Partially Supported | Minor | Medium |
| B-03 | The simulations reproduce the observed linear suppression of | 1 | Supported | none | Medium |
| B-04 | Below the detection limit of −31.8 dBm, the critical current | 2 | Unsupported | Minor | Medium |
| B-05 | we find that a reduction in Ic of 12.3 µA corresponds to a m | 2 | Supported | none | Medium |
| B-06 | this power results in a microwave magnetic field amplitude o | 2 | Partially Supported | Minor | Medium |
| C-01 | demonstrates that the SOT can serve as a local broadband mic | 2 | Partially Supported | Major | High |
| C-02 | local spectroscopy reproduces the power-dependent resonance  | 2 | Partially Supported | Major | Medium |
| C-03 | Figure 2c shows the change in transmission (S21 ), scaled by | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | The sample shows a resonance frequency of fr = 4.1024 GHz (r | 1 | Supported | none | Medium |
| C-05 | In the previous section, we demonstrated that the SOT is sen | 2 | Partially Supported | Minor | Medium |
| C-06 | A reduction in Ic (black dots) is observed only at the reson | 1 | Supported | none | High |
| C-07 | due to the non-local coupling of the superconducting contact | 2 | Partially Supported | Minor | Medium |
| C-08 | these resonances are attributed to self-resonances of the wh | 2 | Partially Supported | Minor | Medium |
| D-01 | Spatially resolved measurements map the microwave response w | 2 | Supported | none | High |
| D-02 | while simultaneously recording topography and static magneti | 2 | Partially Supported | Major | Medium |
| D-03 | These are Meissner currents flowing along the edge of the re | 2 | Unsupported | Major | Medium |
| D-04 | each red and white feature corresponds to an individual vort | 2 | Unsupported | Minor | Medium |
| D-05 | a pronounced increase in ∆Ic is observed above the shorted e | 1 | Supported | none | High |
| D-06 | Away from the resonator and into the ground plane, ∆Ic recov | 1 | Partially Supported | Minor | High |
| E-01 | it is the contact lead geometry which determines the PSF, no | 2 | Supported | none | Medium |
| E-02 | Electromagnetic simulations reveal how coupling through the  | 2 | Partially Supported | Major | Medium |
| E-03 | The resulting normalized total flux through the probe, shown | 2 | Partially Supported | Minor | Medium |
| E-04 | the simulations reproduce the smearing out into the upper ri | 2 | Supported | none | Medium |
| E-05 | This inconsistency arises because the model considers only t | 2 | Unsupported | Minor | Medium |
| F-01 | these implementations do not combine microwave detection wit | 2 | Supported | none | Low |
| F-02 | the current detection sensitivity is limited primarily by th | 2 | Unsupported | Minor | Medium |
| F-03 | Previous approaches to circumvent these limitations often re | 2 | Partially Supported | Minor | Medium |
| F-04 | these capabilities establish a platform for correlating micr | 2 | Partially Supported | Major | High |
| F-05 | spatial scanning establishes the capability for microwave im | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Zhang et al., Ultra-broadband near-field Josephson microwave microscopy, Nati | full_text | confirmed |
| C-002 | T. Kondo et al., Microwave induced steps in RF-field-driven DC SQUID and its pot | abstract | confirmed |
| C-003 | S. I. Davis, J. R. Kirtley, K. A. Moler, Influence of Resonances on the Noise Pe | full_text | confirmed |
| C-004 | R. C. Black et al., Imaging radio-frequency fields using a scanning SQUID micros | abstract | confirmed |
| C-005 | M. Rog et al., Tapping-Mode SQUID-on-Tip Microscopy with Proximity Josephson Jun | full_text | confirmed |
| C-006 | J. Ullmann et al., Spatial resolution and point spread function of high-resoluti | full_text | confirmed |
| C-007 | C. P. Vlahacos et al., Near-field scanning microwave microscope with 100 um reso | abstract | confirmed |
| C-008 | Schilling et al., Biomagnetic measurements with an integrated YBa2Cu3O7 magnetom | abstract | confirmed |
| C-009 | Correction to: Panghotra et al., Giant fractional Shapiro steps, Communications  | full_text | confirmed |
| C-010 | P. Zhang et al., Near-Field Probing of Microwave Oscillators with Josephson Micr | abstract | confirmed |

## Appendix C: Limits of this review

Raw data are not available; frequencies and heights were read from figure pixels. The passband of the input filters could not be checked (manufacturer site not reachable). Books and theses cited were not opened; most background references were checked by record only. The search for prior work was brief.
