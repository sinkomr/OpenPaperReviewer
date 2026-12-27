# Group B: Field-effect transport and pinch-off

Re-read before this group: pp. 6, 11–13, Fig. 4, Fig. S9, Table S1, and Ref. 25 [C-005] in full.

### B-01: Linear I-V

**Check.** Fig. 4b shows linear I-V over ±9 mV at gate voltages 5.05–49.95 V for device A. Only device A is shown, and only at positive gate voltages; for the purpose of the two-terminal fits this is adequate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Mobility extraction method

**Claim (verbatim).** "The dashed lines are fits used to extract the mobility, based on the formula: … 𝐶 is the gate capacitance estimated from the device geometry … Following Ref. 25, we used a finite element model that incorporates a 20% reduction of the classical capacitance to account for quantum confinement." (p. 12)

**Internal evidence.** The formula G⁻¹ = Rs + L²/(µC(VBG − Vpf)) and the capacitances (Table S1) are given; C/L is about 26.0, 26.0, 24.7 and 24.9 aF/µm for devices A–D, consistent between devices. Not stated: the gate-voltage fit range, the fitted Rs values, the filter series resistance that was subtracted, the sweep rate, and gate leakage. Fig. S9 shows the fits over most of each curve, with visible deviation near threshold.

**Literature.** Ref. 25 [C-005] (full text) uses the same formula with the range restricted to G⁻¹ ≤ 100 kΩ, and derives the 20% reduction for solid ~100 nm InSb wires. Applying the same factor to a ~20–26 nm InAs shell around an insulating core, with surface accumulation, is not justified by a calculation for this geometry (P-39). Ref. 25 states that capacitance uncertainty "affects the extracted mobility directly".

**Alternatives.** A gate-dependent contact resistance would bias µ; the fit assumes a constant Rs (P-30, P-34).

**Standard practice.** Fit range, Rs, correlation between µ and Rs, and capacitance uncertainty reported (P-4, P-31, P-34). Because both compositions use the same model, the relative comparison is affected less than the absolute values.

**Strongest reading.** A standard two-terminal field-effect mobility extraction, applied identically to all four devices, with an absolute scale uncertain by at least the capacitance-model uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12, Table S1, Fig. S9; C-005
- **Would settle it:** the fit range and fitted Rs for each device, and a Schrödinger-Poisson capacitance for the tubular shell geometry.

### B-03: Mobility 3850 → 4800 cm²/Vs

**Claim (verbatim).** "the field-effect mobility increases from 3850 cm2/Vs to 4800 cm2/Vs" (Abstract; pp. 4, 12–13; Fig. 4e)

**Internal evidence.** Recomputed from Table S1, up-sweeps: (4910 + 4700)/2 = 4805 and (3980 + 3710)/2 = 3845 cm²/Vs; ratio 1.25, matching "approximately 25%". The headline uses the up-sweep only; the down-sweep means are (4180 + 4210)/2 = 4195 and (3630 + 3230)/2 = 3430 cm²/Vs (ratio 1.22), which the abstract does not give. Each mean is of two devices. The text calls the error bars "standard deviations"; the Fig. 4 caption says "mobility differences between the two devices"; the bars in Fig. 4e are about half the difference (e.g. ±135 for 3980/3710), i.e. the population standard deviation of two values, so the caption wording is inaccurate. The y-axis of Fig. 4e starts at 3.0 × 10³ cm²/Vs, which visually enlarges the difference. Fit uncertainties on each µ are not given.

**Literature.** None needed for the values themselves. For scale, Ref. 25 [C-005] lists best low-temperature field-effect mobilities of 1.6–2.5 × 10⁴ cm²/Vs for InAs-based wires; 4800 cm²/Vs is not exceptional.

**Alternatives.** The values are arithmetic on the reported devices; alternatives concern their interpretation (B-04, D-04).

**Standard practice.** The number of devices is stated (P-19); uncertainties on the effect size and the choice of sweep direction for the headline are not discussed (P-20, P-21).

**Strongest reading.** The two x = 0.35 devices have a mean up-sweep field-effect mobility of 4800 cm²/Vs and the two x = 0.15 devices 3850 cm²/Vs; down-sweep means are lower (4195 and 3430 cm²/Vs).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 4e, p. 13

### B-04: Higher mobility at x = 0.35 for both sweep directions

**Claim (verbatim).** "For both sweep directions, the mobilities of InAs nanowires on a GaAs0.65Sb0.35 core (red bars) are higher than those of nanowires on a GaAs0.85Sb0.15 core (blue bars)." (p. 13)

**Internal evidence.** In Table S1 every x = 0.35 value exceeds every x = 0.15 value in the same sweep direction (up: 4700, 4910 vs 3710, 3980; down: 4180, 4210 vs 3230, 3630). A Welch t-test on two devices per group, computed here, gives t ≈ 5.6 (df ≈ 1.9, two-sided p ≈ 0.03) for the up-sweep and t ≈ 3.8 (df ≈ 1.0, p ≈ 0.16) for the down-sweep; with n = 2 these numbers are fragile. Within each composition the wider wire has the higher mobility (A 65.2 nm > C 59.5 nm; B 67.1 nm > D 62.0 nm), but the x = 0.15 wires are not narrower than the x = 0.35 wires, so total radius does not explain the difference between compositions. Shell thickness and core radius are not given for B, C or D.

**Literature.** None.

**Alternatives.** As a statement about these four devices, none is needed. As a material property it rests on one growth per composition and two devices each (P-36); batch-to-batch variation is unknown.

**Standard practice.** More devices per composition, ideally from more than one growth run (P-22, P-36), would be needed to generalise; the claim as written is about the devices measured.

**Strongest reading.** As written, for the four devices reported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 4e, Fig. S9

### B-05: Lattice constants and mismatches

**Check.** Vegard's law with a(GaAs) = 5.653 Å and a(GaSb) = 6.096 Å gives 5.720 and 5.808 Å for x = 0.15 and 0.35, matching the stated values. The quoted mismatches 6.8%, 5.6% and 4.2% are reproduced only when the difference is divided by the mean of the two lattice constants (e.g. 0.40/5.85 = 6.8%); dividing by a(InAs) gives 6.6%, 5.5%, 4.1%, and the introduction's "7%" divides by a(GaAs). InAs is 6.058 Å, rounded here to 6.05. These conventions change no conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: GaAs/InAs mobility "generally below 500 cm²/Vs"

**Claim (verbatim).** "literature reported mobility of GaAs/InAs core-shell nanowires (x=0) to be generally below 500 cm2/Vs 21, significantly smaller than that of both cases here." (p. 13)

**Internal evidence.** No x = 0 wires were grown or measured in this work. The comparison rests entirely on Ref. 21.

**Literature.** Ref. 21 [C-001], an unpublished master's thesis, could not be found or opened. A single thesis cannot by itself show what the literature "generally" reports; no published GaAs/InAs core-shell mobility is cited. Measurement conditions (temperature, capacitance model, contact geometry) of the benchmark are unknown, so whether the comparison is like for like cannot be judged (P-37).

**Alternatives.** Differences in growth, shell thickness, contacting and extraction between laboratories could produce an order-of-magnitude difference unrelated to Sb.

**Standard practice.** An x = 0 control grown and measured in the same way (P-6), or several published benchmarks with their conditions.

**Strongest reading.** Not assessable from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 13; C-001
- **Would settle it:** GaAs/InAs core-shell wires (x = 0) grown, fabricated and measured with the same procedure.

### B-07: GaAs/InAs core-shell wires difficult to pinch off

**Claim (verbatim).** "In fact, GaAs/InAs core-shell nanowires are difficult to pinch off using electrostatic gates, limiting their use in quantum devices21." (pp. 3–4)

**Internal evidence.** Not measured in this work.

**Literature.** Ref. 21 [C-001] could not be opened. Ref. 16 [C-004] (abstract) reports gate control of the conductance of GaAs/InAs core/shell wires between oscillation extrema, which neither confirms nor contradicts full pinch-off.

**Alternatives.** Pinch-off depends on shell thickness, gate geometry and dielectric as well as disorder.

**Standard practice.** An x = 0 control (P-6).

**Strongest reading.** Not assessable from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: pp. 3–4; C-001
- **Would settle it:** transfer curves of x = 0 GaAs/InAs wires measured in the same back-gate geometry.

### B-08: x = 0.15 wires can be pinched off

**Check.** Figs. 4d and S9b, d show G falling to zero below about −40 to −50 V for both x = 0.15 devices on 307 nm SiO2; the threshold definition (G = 0.01 × 2e²/h) is stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: More negative threshold at x = 0.15

**Check.** Table S1: up-sweep Vth −47.78 and −45.83 V (x = 0.15) against −9.65 and −6.48 V (x = 0.35); down-sweep −35.55, −26.40 against −4.35, −0.85 V. The difference (~38 V up, ~29 V down) is far larger than the device-to-device spread. Hysteresis between sweep directions is 12–19 V at x = 0.15 and 5–6 V at x = 0.35; sweep rate is not stated (P-32).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-10: Threshold shift caused by mismatch

**Claim (verbatim).** "indicating that the devices are harder to pinch off when the core-shell lattice mismatch is larger." (p. 13)

**Internal evidence.** That x = 0.15 devices need more negative gate voltage to pinch off is shown (B-09). The link to mismatch is asserted. Vth depends on electron density in the shell, which is set by surface and interface charge, unintentional doping, shell thickness and the core/shell band alignment as well as by defect-related charge. None of these is measured. The larger hysteresis at x = 0.15 points to more charge trapping, which could be defect-related, but trapping at the oxide or surface would also produce it.

**Literature.** Ganjipour et al. [C-007] (abstract) show that in Sb-rich-core/InAs-shell wires carrier type and transport path change with shell thickness and with the core-shell band alignment; the GaAs1-xSbx/InAs band offsets change with x, so an electrostatic shift of Vth with x is expected without any change in disorder.

**Alternatives.** Band-alignment-driven charge transfer; different unintentional doping between growth runs; different shell thickness (not reported for B, C, D). Nothing in the paper excludes them (P-8, P-38).

**Standard practice.** Carrier density from a Hall or capacitance measurement, or Schrödinger-Poisson modelling of Vth versus x.

**Strongest reading.** The x = 0.15 devices are harder to pinch off than the x = 0.35 devices; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13, Fig. 4f, Table S1; C-007
- **Would settle it:** a band-structure calculation of the equilibrium electron density versus x together with measured shell thickness of each device, compared with the measured Vth.

### B-11: Sb makes wires easier to pinch off, enhancing tunability

**Claim (verbatim).** "The incorporation of Sb makes the nanowire easier to pinch off via the gate voltage, enhancing the electric field tunability over the nanowire." (Abstract)

**Internal evidence.** Within the paper, x = 0.35 devices reach threshold at gate voltages about 30–38 V less negative than x = 0.15 devices (B-09). "Incorporation of Sb" as compared with no Sb (x = 0) is not measured; it depends on Ref. 21 (B-07). "Electric field tunability" is not defined or quantified (no transconductance, subthreshold swing or gate lever arm is compared); the conductance swing over the gate range is similar for both compositions (Fig. 4d, 0 to ~4–5 × 2e²/h).

**Literature.** C-001 not accessible; C-007 indicates an electrostatic alternative (B-10).

**Alternatives.** As for B-10.

**Standard practice.** An x = 0 control; a defined tunability metric (P-6, P-14).

**Strongest reading.** Increasing x from 0.15 to 0.35 moves the threshold voltage of these back-gated devices about 30–38 V closer to zero, so they pinch off at smaller negative gate voltage.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, 4f, Table S1; C-001
- **Would settle it:** transfer curves of x = 0 wires from the same process, plus a quantitative tunability measure compared across x.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05, B-06, B-07
- Registry changes made in this phase: none
