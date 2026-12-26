# Group C: Transport and RF

### C-01: Well-defined Coulomb blockade

**Claim (verbatim).** "these islands show well-defined Coulomb blockade" (Abstract, p. 1; Fig. 3, Fig. 5a, 5c)

**Internal evidence.** Fig. 5c, offered as the current-voltage signature, is close to linear through zero bias with no gap: about 1.9 mA at +3 mV, a slope near 0.6-0.7 A/V (about 1.5 ohm; e2/h = 39 uS, so about 17,000 e2/h). Several traces carry current at zero bias. Even if the axis were microamperes, the conductance (about 17 e2/h) would exceed what blockade allows. The paper's own C = 62 fF gives e2/C = 2.6 ueV against kT = 26 meV at 300 K, a ratio of 1e-4. Fig. 5a shows periodic oscillations (about 11 mV), and Fig. 3 shows patterns in gate space (C-08), but neither gives a charging energy.

**Literature.** The cited graphene quantum-dot works (refs. 32, 33) were not opened (recollection: cryogenic devices); no verdict rests on them.

**Alternatives.** Conductance modulation from instrumental or interference effects in a gate sweep; none is tested, and no temperature dependence or Coulomb diamonds are shown.

**Standard practice.** Bias-gate stability diamonds, charging energy from them, temperature dependence, R greater than h/e2 (P-13). All are needed for this claim.

**Strongest reading.** Conductance (arbitrary units) oscillates with gate voltage in two sweeps.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5c; p. 3 (C = 62 fF)
- **Would settle it:** Stability diagram in source-drain and gate voltage with calibrated current, at several temperatures.
- **Summary:** The I-V curves are linear and highly conducting, and the stated capacitance gives a charging energy 10,000 times below kT.

### C-02: Crossover to resonant tunnelling near 200 MHz

**Claim (verbatim).** "RF reflectometry reveals a sharp crossover from low-frequency Coulomb-blockade-dominated transport to resonant tunneling near 200 MHz" (p. 3; pp. 8-9; Conclusion)

**Internal evidence.** Fig. 3 shows maps with few features at 50 MHz, more at 100 and 150 MHz (the 100 MHz inset already has red spots, although the text puts the onset at 150 MHz), most at 200 MHz and few again at 300 MHz. How a conductance in e2/h is obtained while driving at RF, the circuit, calibration and drive power are not described. The maps are plotted against gate voltages yet called scanning gate microscopy, which maps tip position.

**Literature.** The cited Büttiker and Nigg works describe the charge-relaxation admittance of a coherent capacitor, not a DC conductance that turns on at f = 1/(2 pi RC) (C-008).

**Alternatives.** The frequency response of the wiring, probes and pads, which can peak near 200 MHz; rectification; drive-dependent heating. None is excluded: no calibration and no reference line.

**Standard practice.** Calibrated reflection data with the bare circuit, power dependence, and a model of the measured quantity (P-3, P-5).

**Strongest reading.** The number of high-conductance pixels in the maps depends on the stated drive frequency and is largest at 200 MHz.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3; no methods section
- **Would settle it:** De-embedded S11 of device and open reference, with power dependence.
- **Summary:** The frequency dependence is not separated from the circuit response, and the measurement is not described.

### C-03: Island capacitance 62 fF

**Claim (verbatim).** "the island capacitance C ≈ 62 fF" (p. 3)

**Internal evidence.** No measurement or fit is shown. 1/(2 pi x 200 MHz x h/2e2 = 12.9 kohm) = 61.7 fF, so the value is what follows from assuming Rq and the peak frequency. It is far above the self-capacitance of a 2 nm island (8 eps0 eps_r r with eps_r 2.45, r = 1 nm: 0.17 aF, about 3.6e5 times smaller) and incompatible with blockade at 300 K (C-01). The paper also reports 1 fF capacitance steps without saying how they relate to 62 fF.

**Literature.** Not needed.

**Alternatives.** The capacitance of pads and leads (tens of fF is typical of on-chip parasitics) rather than an island.

**Standard practice.** Extract C and R separately from calibrated complex admittance.

**Strongest reading.** None: the number restates the assumed R and the observed frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; arithmetic in this block
- **Would settle it:** Complex impedance with de-embedding and an uncertainty.
- **Summary:** 62 fF equals 1/(2 pi f Rq): it is inferred from the assumption it is used to support.

### C-04: Quantized charge-relaxation resistance

**Claim (verbatim).** "quantized charge-relaxation resistance near h/2e²" (Abstract, p. 1; Conclusion, p. 15)

**Internal evidence.** No figure, table or fit gives a measured resistance, value or uncertainty. The text states Rq = h/2e2 as the universal value and combines it with 200 MHz to get C (C-03).

**Literature.** The universal value holds for a single coherent channel at zero temperature, and the departures with temperature are the subject of Nigg et al. (C-008). Gabelli et al. observed it at millikelvin temperature in a GaAs capacitor and report that classical behaviour returns at 4 K when kT is much larger than e2/C (C-009); with the paper's C, e2/C is 2.6 ueV. Neither supports it in graphene at 300 K.

**Alternatives.** Any R and C with RC = 0.8 ns give the same frequency.

**Standard practice.** Measure real and imaginary parts of the admittance and show R independent of transmission (P-14).

**Strongest reading.** None: the resistance is assumed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: no data; C-008; C-009
- **Would settle it:** A calibrated admittance measurement giving Rq with its uncertainty.
- **Summary:** The resistance is never measured; it is assumed.

### C-05: Discrete capacitance steps

**Claim (verbatim).** "together with discrete ~1 fF single-channel capacitance steps resolved by SGM" (p. 3; Abstract ('discrete capacitance steps'); p. 10)

**Internal evidence.** No figure, table or supplementary item shows capacitance against anything. The claim appears in the abstract, introduction, results and conclusion with no data.

**Literature.** Refs. 14 and 15 are theory and report no steps in this system.

**Alternatives.** Cannot be assessed without data.

**Standard practice.** Show capacitance against gate voltage with noise.

**Strongest reading.** None.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: no figure or table shows capacitance
- **Would settle it:** The capacitance traces.
- **Summary:** No capacitance data appear anywhere in the paper.

### C-06: Charge-relaxation time of 5 ns

**Claim (verbatim).** "consistent with a charge-relaxation time of ~5 ns" (Fig. 3 caption; p. 9)

**Internal evidence.** RC = 12.9 kohm x 62 fF = 0.80 ns. 5 ns is the period 1/(200 MHz); the two differ by 2 pi.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** State the relation used.

**Strongest reading.** The period of the 200 MHz drive is 5 ns.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 values; arithmetic
- **Would settle it:** The formula relating tau to f.
- **Summary:** The stated R and C give 0.8 ns, not 5 ns.

### C-07: Control strip shows no modulation

**Claim (verbatim).** "show zero conductance modulation across the entire 50–300 MHz frequency range (Fig. S4)" (pp. 9, 22; Conclusion)

**Internal evidence.** All six maps in Fig. S4 are one flat colour at exactly 0 e2/h, with no noise, offset or contact conductance. A continuous doped or neutral graphene strip conducts (of order e2/h or more), so a colour scale of conductance reading zero cannot be the measured conductance; if a background was removed or a threshold applied, the paper does not say. The same maps would result from an unconnected region.

**Literature.** Schedin et al. describe graphene as metallically conducting even with no net carriers (C-014).

**Alternatives.** Unconnected control; thresholding; subtraction.

**Standard practice.** Raw control maps with noise, on a two-terminal device measured in the same circuit (P-4).

**Strongest reading.** The paper reports blank control maps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; C-014
- **Would settle it:** Raw control data with the DC conductance of the strip and the processing applied.
- **Summary:** Perfectly zero, noise-free conductance on a conducting strip is unexplained, so it is not a usable null.

### C-08: Maps reveal the hourglass transport geometry

**Claim (verbatim).** "High-conductance regions (red/orange, ~1.0 e²/h) superimposed on a Coulomb-blockaded background (blue, 0.1–0.3 e²/h) reveal the hourglass-shaped transport geometry." (Fig. 4 caption; Fig. 3d)

**Internal evidence.** The axes of Figs. 3 and 4 are Vg1 and Vg2 (0-3 V). Gate voltages are not positions, yet at 200 MHz the features fill a sharp-edged hourglass, resembling the device outline, inside a rectangle. No mechanism or processing step that would map device shape onto gate space is given. The background colour is at 0 on the scale, not 0.1-0.3 e2/h.

**Literature.** Not needed.

**Alternatives.** Axes are really tip positions and mislabelled; or an outline or mask entered the processing.

**Standard practice.** Raw data with correct axes and the processing chain (P-6).

**Strongest reading.** Fig. 3d contains an hourglass-shaped pattern of features.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Fig. 4
- **Would settle it:** Raw map files with axis definitions and every processing step.
- **Summary:** An outline of the device in gate-voltage coordinates is unexplained and undermines what the maps show.

### C-09: Features strongest at 200 MHz, weak at 250-300

**Claim (verbatim).** "At higher frequencies (250 MHz and 300 MHz, panels e and f), the high-conductance features are strongly suppressed" (p. 9)

**Internal evidence.** Figs. 3e and 3f show far fewer features than 3d.

**Literature.** Not needed.

**Alternatives.** The interpretation is judged in C-02.

**Standard practice.** Not needed for this reading.

**Strongest reading.** As written, for the plotted maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d-f
- **Summary:** The plotted maps show this.

## Group C summary

- Verdicts: 1 Supported, 0 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-05, C-07
- Registry changes made in this phase: none
