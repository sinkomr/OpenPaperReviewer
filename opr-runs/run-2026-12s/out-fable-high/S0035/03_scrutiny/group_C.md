# Group C: Mechanism: avalanche and regeneration

### C-01: Photocurrent maximum at one junction

**Check.** Fig. 1e shows a single band of current at 6.2 ± 0.2 µm that grows with anode voltage up to 3.9 V, with much weaker signal elsewhere, including at the other dotted lines. The map is not registered to an image of the device and the dotted lines are unlabelled, so that the band is J2 is the natural reading and not a shown one. The same panel supports the statement that the other junctions give little photocurrent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The map shows one localized photocurrent maximum that grows with bias, consistent with a single reverse-biased junction.

### C-02: Avalanche shown by an exponential rise of photocurrent

**Claim (verbatim).** "The avalanche multiplication of carriers across the junction J2 is evidenced from the exponential increase of IAK with photo-illumination." (p. 5)

**Internal evidence.** The only photocurrent data before Fig. 4 are the map of Fig. 1e, whose voltage axis ends at 3.9 V. The breakover voltages in the paper are 29 to 183 V at CG = 0 V. The map is therefore taken at a tenth or less of the voltage at which multiplication is claimed. No plot of photocurrent against voltage or power is given, so an exponential dependence is not shown; the colour scale rises smoothly with voltage. No gain (photocurrent per absorbed photon above unity) is reported.

**Literature.** None cited for this inference.

**Alternatives.** A reverse-biased junction collects photocarriers more efficiently as the bias widens its depletion region; that gives a photocurrent localized at the junction and rising with bias, with no multiplication. Nothing in the paper separates the two.

**Standard practice.** Multiplication is shown by a photocurrent gain above the unity-gain plateau as the bias approaches breakdown (P-8, P-13).

**Strongest reading.** The photoresponse is concentrated at one junction and increases with reverse bias up to 4 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e, p. 5
- **Would settle it:** Photocurrent against anode voltage at fixed power up to the breakover voltage, showing a unity-gain plateau and the rise above it.
- **Summary:** The photocurrent map stops at 3.9 V, far below breakover, and shows collection at a junction, not gain; no exponential plot is given.

### C-03: Fit giving an ionization index n = 32

**Claim (verbatim).** "The avalanche breakdown under open-gate conditions is further verified by fitting the I-V data to the empirical model36, [ln(1-1/M) vs. ln (VDS)], yielding an ionization index of n=32 (Fig. 1f), …" (p. 5; Fig. 1f)

**Internal evidence.** The caption says the fit is "for Fig. d". Read from Fig. 1f, the fitted points span ln(VAK) = 2.845 to 2.93, that is 17.2 to 18.7 V, and the points lie at ln(1-1/M) = 0 from 20 to 24 V. Fig. 1d has no data below about 31 V and breaks over at 183 V, where ln(VAK) = 5.21, far off the axis of Fig. 1f. The fitted data cannot be the trace of Fig. 1d. The line covers eight points over 1.5 V; its slope read from the plot is 36 ± 5, consistent with the printed 32. M and its baseline current are not defined.

**Literature.** The model is M = (1-(V/VB)^n)^-1 with "M = IDS/Isat; Isat is the saturation current" [C-001], applied there to a single-channel transistor. In a four-layer device the current below breakover is also amplified by the transistor gains, so current over a baseline is not M alone.

**Alternatives.** Any current rising steeply over a narrow voltage range gives a straight segment on these axes.

**Standard practice.** State the baseline current, fit range and device (P-28, P-11).

**Strongest reading.** Some I-V data rising steeply between 17 and 19 V give a slope near 32 on these axes.

Not headline: a fitted parameter absent from the listed abstract; the headline it serves is C-10.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1f and caption, Fig. 1d; C-001
- **Would settle it:** The fitted I-V trace with its device, baseline current and fit range, and the same fit on the 183 V trace.
- **Summary:** The fit spans 17 to 19 V while the trace it is said to describe starts at 31 V and breaks over at 183 V; M and its baseline are undefined.

### C-04: Avalanche that outperforms conventional semiconductors

**Claim (verbatim).** "A high impact ionization index (n ≈ 32) was recorded under open-gate conditions, demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors." (Conclusion, pp. 10 to 11)

**Internal evidence.** No value for any other semiconductor appears in the main text; references 39 to 45, which would supply them, are in the list but are never cited, and the comparison mentioned on p. 9 is not shown (G-07). The value of n itself is not tied to the device (C-03).

**Literature.** The reading that a larger n means more efficient multiplication is taken from reference 36, which says its n of 6 to 16 "is considerably higher than for silicon, confirming more efficient avalanche multiplication in MoS2" [C-001]. In the model's own form, however, a larger n gives less multiplication at a given fraction of the breakdown voltage: at V = 0.9 VB, M = 1/(1-0.9^4) = 2.9 for n = 4 and 1/(1-0.9^32) = 1.04 for n = 32. The exponent describes how abruptly M diverges, not how much gain is available.

**Alternatives.** A steep rise of current over a narrow voltage range, from any cause, gives a large n.

**Standard practice.** A claim to exceed established materials (tier 3) needs the comparison values, their sources and a figure of merit that measures the thing compared, such as an ionization coefficient at a stated field (P-12, P-15).

**Strongest reading.** A steep current rise was fitted with a large exponent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: pp. 9 to 11, reference list; C-001
- **Would settle it:** Ionization coefficients against field for this device beside cited values for Si, GaAs, SiC and GaN.
- **Summary:** No comparison values are given, the fit is not tied to the device, and in the model a larger n means a sharper onset, not more gain.

### C-05: Causes of the large n

**Claim (verbatim).** "It is attributed to reduced dielectric screening, a high electric field within the narrow depletion region, and quantum confinement at the 1D interface36,37." (p. 5)

**Internal evidence.** No measurement in the paper varies screening, field or confinement, so the attribution is not tested. The "narrow depletion region" is given as about 1 µm (A-06).

**Literature.** Reference 36 offers the first and third causes for a MoS2 transistor with the word "possibly" [C-001]; it has no lateral heterojunction. Reference 37 is a theoretical study of exciton transport across the WSe2-MoSe2 interface [C-008]; its preprint text does not mention impact ionization or avalanche.

**Alternatives.** The large n may reflect the fit and not the material (C-03).

**Standard practice.** An attribution of this kind is normally labelled as a hypothesis (P-8).

**Strongest reading.** The causes are possibilities carried over from the cited transistor work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: p. 5; C-001; C-008
- **Would settle it:** The same analysis on devices with different dielectric environments or junction widths.
- **Summary:** The attribution is untested here; one cited source offers it as a possibility for a different device and the other concerns excitons.

### C-06: VBO rises with temperature at CG = 0 V

**Check.** Fig. 1g shows breakover at 29, 39, 54, 61, 67 and 71 V (± 1 V) for 21, 40, 60, 80, 100 and 120 °C, a monotonic rise in one device. The order of the measurements and a return to 21 °C are not shown, and there are no statistics for this trend, unlike for the opposite trend at CG = +2 V (Fig. 3e).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1g shows VBO rising monotonically from 29 to 71 V between 21 and 120 °C in one device.

### C-07: The positive temperature coefficient indicates avalanche

**Claim (verbatim).** "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication." (Fig. 1g caption; p. 8)

**Internal evidence.** The sign is right for impact ionization, whose rate falls as phonon scattering increases. The size is large: VBO rises by a factor of 2.4 over 99 K (0.42 V/K, or 1.5% of the 21 °C value per kelvin). The on-state voltage in the same panel also rises with temperature, from about 1.5 to 12.5 V, which the avalanche argument does not address. At CG = +2 V both trends reverse (Fig. 3). One device is shown, measured in air, with no return to the starting temperature.

**Literature.** Reference 36 uses the same argument for MoS2 transistors, where the critical voltage rises and saturates with temperature [C-001]; the same source reports that defect states shift these devices' characteristics during sweeps.

**Alternatives.** Heating in air desorbs water and oxygen and changes the doping of the domains, and trap occupancy changes with temperature; either could shift VBO in one direction and not reverse on cooling. The paper has no test for these (P-30).

**Standard practice.** A cooling sweep that recovers the first curve, and measurement in vacuum or inert gas, separate a property of the junction from a change of the sample (P-8).

**Strongest reading.** The sign of the trend at CG = 0 V is the one an impact-ionization-limited breakdown would show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, Fig. 3a; C-001
- **Would settle it:** The 21 °C curve repeated after the heating cycle, and the same series in vacuum.
- **Summary:** The sign of the trend fits impact ionization, but one device heated in air with no return sweep does not show that avalanche dominates.

### C-08: Switching driven by a regenerative process

**Claim (verbatim).** "The switching from the high- to low-impedance (“OFF” to “ON” state) is driven by a regenerative process." (pp. 4 to 5)

**Internal evidence.** The evidence is the snapback itself, read through the two-transistor picture of Fig. 2b. Regeneration between the inner n1 and p2 regions is not measured: no gains of the constituent three-layer segments are reported, although the device of Fig. 1d has a fourth electrode that would allow it, and no device with fewer junctions is shown. What regeneration predicts for the on-state, all junctions forward biased and a voltage of about one junction drop, is not what most panels show (C-09).

**Literature.** Reference 35 is cited for J2 as the controlling junction of a thyristor; it does not bear on whether this device regenerates. Thyristor-like curves also arise without junctions [C-004].

**Alternatives.** (a) Avalanche snapback of a single three-layer segment, which holds at a sustaining voltage of many volts. (b) A bulk or trap-related S-shaped characteristic. (c) Self-heating: the paper's own numbers argue against this for the nanoampere devices, since snapback occurs at about 1 µW (53.8 V × 23 nA) and at a fixed current, not a fixed power. Nothing excludes (a) or (b).

**Standard practice.** Measure the three-layer segments and a single junction under the same conditions, and show the on-state voltage expected of a latched four-layer device (P-6, P-26, P-27).

**Strongest reading.** A snapback needs positive feedback of some kind. The curves are compatible with the regeneration between the inner layers that the paper describes (pp. 3 and 5) and equally with the avalanche snapback of one three-layer segment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4 to 5, Fig. 1d inset, Fig. 2a, 2d; C-004
- **Would settle it:** I-V curves of the p1-n1-p2 and n1-p2-n2 segments and of one junction, using the existing electrodes, under the same current-sourced sweep.
- **Summary:** Regeneration is inferred from the snapback alone; no control device or segment gain is shown and the on-state voltage is not that of a latched four-layer device.

### C-09: On-state conduction through two forward-biased junctions

**Claim (verbatim).** "After snapback, in the ON state, the n1 and p2 regions are heavily flooded with the injected electrons and holes … nearly eliminating the depletion region at J2. The device conduction is then sustained primarily through the two forward-biased junctions (i.e., J1, J3)." (p. 5)

**Internal evidence.** A forward-biased junction cannot drop more than about its band gap, about 1.5 to 1.6 V for these materials [C-002], so J1 and J3 together account for at most about 3 V. The on-state voltages are 19.1 V (Fig. 2a, CG = 0 V), a median of 23 V with a range of 17 to 28 V (Fig. 2d), 32.3 V (Fig. 4b, dark) and 5 to 6 V (Fig. 1d); only Fig. 1g at 21 °C, 2c and 2h are near 3 V or below. The excess is not a series resistance: in Fig. 2a the branch sits at 19.27 V at 0.2 µA and 19.11 V at 0.45 µA, where a resistance would more than double the drop. A fixed drop of this size means some part of the device still supports many volts in the on-state.

**Literature.** The emission energies, 1.53 eV (MoSe2) and 1.6 eV (WSe2), are for monolayers [C-002]; bilayer gaps are smaller.

**Alternatives.** The remaining voltage could fall across J2 in sustained breakdown or across a contact barrier; either conflicts with the paper's picture.

**Standard practice.** Compare the on-state voltage with the sum of the forward drops (P-27).

**Strongest reading.** After snapback the device conducts at a voltage well below breakover; where that voltage falls is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2d, 4b, 1d; C-002
- **Would settle it:** The potential profile along the channel in the on-state, by KPFM under bias or from the voltage of the fourth electrode.
- **Summary:** The on-state holds a fixed 17 to 32 V in most panels, several times the roughly 3 V that two forward-biased junctions of these materials can drop.

### C-10: The avalanche mechanism is validated

**Claim (verbatim).** "Gate modulation, temperature-dependent transport, and spatial photocurrent mapping reveal field-driven carrier dynamics and validate the avalanche mechanism across atomically sharp 1D lateral junctions." (Conclusion, p. 10; Abstract 5, 6)

**Internal evidence.** Three lines are offered. (1) Photocurrent mapping shows where the field is at up to 3.9 V; it does not show multiplication (C-02). (2) The fit of Fig. 1f gives a steep exponent, but for data between 17 and 19 V that cannot be the 183 V trace, with M undefined (C-03). (3) At CG = 0 V the breakover voltage rises with temperature in one device (C-06), the sign expected for impact ionization (C-07). The gate dependence (D-01) is described by the paper itself as an alternative trigger that replaces avalanche, so it does not validate it. The paper is also not consistent about light: the body says illumination triggers switching "via avalanche photomultiplication" (p. 9) and the conclusion says it works by "suppressing avalanche strength" (p. 11).

**Literature.** The argument follows reference 36, which combined the same fit and temperature trend with spatially resolved electroluminescence in single-material transistors [C-001]. No light emission, gain or noise measurement is reported here.

**Alternatives.** The depletion region reaching the neighbouring junction (B-05), and trap- or adsorbate-controlled breakdown that drifts with temperature and sweep rate (C-07, D-10). Neither is tested.

**Standard practice.** Two independent signatures, such as a photocurrent gain above unity near breakdown and a reversible positive temperature coefficient (P-8, P-13).

**Strongest reading.** The field is concentrated at one junction, and at CG = 0 V the breakover voltage rises with temperature as an impact-ionization-limited breakdown would. That makes avalanche a reasonable candidate; it is not validated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 1f, 1g, pp. 9 and 11; C-001
- **Would settle it:** Photocurrent gain against voltage up to breakover, with a reversible temperature series in vacuum on the same device.
- **Summary:** Field localization and the sign of one temperature trend fit avalanche, but the photocurrent map stops at 4 V and the n = 32 fit is not tied to the device.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-08, C-10
- Registry changes made in this phase: none
