# Phase 3: Group B: Resistive switching and transport

### B-01: Hysteretic

**Claim (verbatim).** "The device exhibits bipolar analog resistive switching under consecutive voltage sweeps with SET and RESET transitions occurring under negative and positive bias, respectively." (Abstract)

**Internal evidence.** Both polarities show gradual hysteresis; five successive sweeps raise current at negative bias and lower it at positive bias. A positive-bias hump between 2.5 and 3.5 V is visible.

**Alternatives.** The claim is about the two-terminal device, so an origin in Ag, the Si interface or the film does not affect it.

**Standard practice.** A bare Ag/Si control would show whether VO2 is the active element (note).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b
- **Summary:** Hysteretic, polarity-dependent, gradual current change is plainly visible in both figures.

### B-02: The plotted sweeps overlap

**Claim (verbatim).** "The switching characteristics remain reproducible over 200 cycles" (Abstract)

**Internal evidence.** Fig. 2a overlays 11 selected cycles of 200 and they coincide closely on a log axis spanning four decades. Fig. 3d shows the LRS current in blocks between about 14.5 and 20.5 mA with an outlier near 22.5 mA, so it varies by roughly ±15% while HRS stays near 8 mA. The two states stay separated. Sec. 3.3 itself notes "some cycle-to-cycle fluctuations and occasional outlying values"; the abstract and Sec. 5 say reproducible without that qualification, and apart from the outlier the LRS range (about 6 mA) is more than half the mean LRS to HRS gap (about 10 mA). Fig. 3d and the histograms contain about 212 points for "200 cycles", unexplained.

**Alternatives.** The block-like jumps could come from re-contacting, separate runs or drift; the paper does not say.

**Standard practice.** P-7: number of devices and device-to-device spread are absent.

**Strongest reading.** One device keeps two separated current levels over about 200 sweeps, with LRS scatter of roughly ±15%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3d, 3f
- **Would settle it:** Cycle-resolved read currents for all cycles on several devices.
- **Summary:** The plotted sweeps overlap, but read currents in Fig. 3d jump between about 14.5 and 22.5 mA, and only one unnamed device is shown.

### B-03: Both levels hold for 3000 s only under a continuous 2.5 V read bias

**Claim (verbatim).** "retention measurements demonstrate stable high- and low-resistance states for 3000 s" (Abstract)

**Internal evidence.** Fig. 3c: LRS about 18 to 17 mA, HRS about 7.9 mA, ratio about 2.2. The read is "at a constant read voltage of 2.5 V". +2.5 V is also the amplitude the paper uses to depress the device (Fig. 4c), so the read is not passive. In Figs. 3a-b the two branches coincide at 0.065 V (both near 2.5×10^-5 A).

**Alternatives.** Under bias a state can be held by injected charge, self-heating (2.5 V × 18 mA = 45 mW) or ionic drift that would relax at zero bias. Nothing in the paper excludes this.

**Standard practice.** P-10: program, remove bias, read at intervals at a small voltage.

**Strongest reading.** Under continuous 2.5 V bias the two current levels stay distinct for 3000 s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a-c
- **Would settle it:** Zero-bias retention with intermittent low-voltage reads.
- **Summary:** Both levels hold for 3000 s only under a continuous 2.5 V read bias; retention without bias, or at a low read voltage, is not shown.

### B-04: Non-volatility is never tested at zero bias

**Claim (verbatim).** "underscoring the suitability of the Ag/VO2 /Si device for non-volatile RS applications" (Sec. 3.3)

**Internal evidence.** No measurement removes the bias and returns later. Fig. 3 states coincide at low voltage and meet again at 5 V. The paper itself discusses fast relaxation after pulses (Sec. 3.6).

**Alternatives.** Volatile trapping or thermal effects would give the same bias-on retention and cycling.

**Strongest reading.** The device has a bias-dependent hysteresis of about a factor of two.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.3; Figs. 3a-c, 6b
- **Would settle it:** Hours-long zero-bias retention of HRS and LRS, read at 0.1 to 0.5 V.
- **Summary:** Non-volatility is never tested at zero bias, and the other data show states relaxing within seconds or indistinct at low voltage.

### B-05: Log-log slopes (1.15

**Claim (verbatim).** "Analysis of the conduction mechanism indicates a transition from ohmic to trap-controlled space-charge-limited conduction in the high-resistance state whereas the low-resistance state exhibits space-charge-limited and near-ohmic conduction regimes." (Abstract; Sec. 3.3)

**Internal evidence.** The piecewise power laws fit the plotted points over limited ranges, some under one decade in V. Fig. 3b draws two adjacent segments both labelled 2.10 while the text speaks of two regions. No uncertainties are given.

**Literature.** The cited works were not opened; the textbook SCLC signatures are recalled, not verified.

**Alternatives.** Series resistance of contacts and Si, barrier-limited injection at Ag or Si, self-heating (5 V × 55 mA = 0.28 W) and parallel shunts through film gaps can each give slopes between 1 and 4. The paper rejects Schottky and Poole-Frenkel without showing the plots.

**Standard practice.** Thickness, area and temperature dependence of J-V are the usual tests; none is given.

**Strongest reading.** The current follows a piecewise power law with the stated slopes; SCLC is one consistent reading.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3b
- **Would settle it:** J(V,T) on films of two or more thicknesses and electrode areas.
- **Summary:** Log-log slopes (1.15, 1.75, 3.56; 2.10, 1.22) are shown, but slopes from one temperature and unknown geometry do not identify space-charge-limited transport.

### B-06: The Schottky and Poole-Frenkel plots are not shown

**Claim (verbatim).** "the experimental data does not show satisfactory linear behaviour in support of either of these models" (Sec. 3.3)

**Internal evidence.** Neither log I against V^0.5 nor log(I/V) against V^0.5 appears in the paper or any supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Show both plots with fits for each branch.
- **Summary:** The Schottky and Poole-Frenkel plots are not shown.

### B-07: Sweeps and pulse trains show continuous current change

**Check.** The I-V branches and pulse responses change smoothly; no abrupt jump is visible. The positive-bias hump is a smooth feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b, 4b
- **Summary:** Sweeps and pulse trains show continuous current change.

### B-08: Reference [41] is titled as a TiO2−x study

**Claim (verbatim).** "A similar oxygen vacancy mediated filamentary switching model has been discussed in our previous study of Ag/VO2−x /Si devices [13, 41]." (Sec. 3.3)

**Internal evidence.** [13] is titled as a VO2−x study [C-005]; [41] as a TiO2−x study [C-002].

**Literature.** Only titles were reached, so what either discusses is unverified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-005
- **Would settle it:** Quote the model from [13]; drop or re-describe [41].
- **Summary:** Reference [41] is titled as a TiO2−x study, not VO2−x; neither source could be read beyond its title.

### B-09: Offered as tentative

**Claim (verbatim).** "The bipolar RS behaviour of the Ag/VO2 /n++ -Si device may be tentatively ascribed to the electric field driven migration and redistribution of oxygen vacancies within the VO2 layer." (Sec. 3.3)

**Alternatives.** Ag electrode migration (which the paper itself invokes in Sec. 3.6), charge trapping at the Ag or Si interface, Joule heating toward the VO2 transition and shunting through film gaps are not excluded. Area dependence, an inert electrode or temperature dependence would discriminate.

**Strongest reading.** A hypothesis, as the paper words it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Repeat with Au or Pt top electrodes and several areas.
- **Summary:** Offered as tentative; no measurement separates vacancy filaments from Ag migration, interface trapping or thermal effects.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
