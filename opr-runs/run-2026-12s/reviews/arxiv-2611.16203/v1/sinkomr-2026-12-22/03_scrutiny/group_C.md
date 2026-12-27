# Phase 3: Group C, Gating and mobility

### C-01: Linear I-V

**Check.** Fig. 4b shows straight lines through the origin for device A within ±9 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Straight I-V traces for device A over 5-50 V.

### C-02: Devices pinch off

**Check.** Both x=0.15 devices (and both x=0.35) reach G = 0 within the gate range in both sweeps (Fig. S9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d, Fig. S9
- **Summary:** All four devices reach zero conductance at negative gate voltage.

### C-03: Mobility 3850 to 4800

**Claim (verbatim).** "mobility increases from 3850" (Abstract; p.12; Fig. 4e; Table S1)

**Internal evidence.** Table S1 up-sweep means are 3845 and 4805 cm2/Vs (matches); down-sweep means are 3430 and 4195. The abstract does not say which. n = 2 per group; Welch t = 5.6 (up, about 1.9 degrees of freedom, p near 0.03) and 3.8 (down, about 1 degree of freedom, p near 0.16). Fig. 4e's axis jumps from 0 to 3.5 without a break mark. Error bars are called 'Standard deviations' in the text and 'differences between the two devices' in the caption (they equal half the difference).

Capacitance: C/L in Table S1 is 24.7-26.0 pF/m for all four. Wunnicke's effective permittivity 2.25 for a hexagonal wire on SiO2 [C-001] (fitted for t/R above 6; here about 5.2) gives 49.9 pF/m for R = 65.2 nm, t = 307 nm, without leads (my 2D finite-difference solve: 48.7). My 3D solve with assumed leads (800 nm wide) lowers C by a factor 0.76. With the 20% quantum reduction that is 31 aF for device A against 26.3 aF; without leads 40 aF.

**Literature.** Ref. 25 applies a 20% reduction to a 3D model that includes leads, for InSb [C-002].

**Alternatives.** Lead screening lowers C and can bring the tabulated values near agreement; lead geometry here is not given.

**Standard practice.** Capacitance model and sweep protocol should be stated (P-13). (P-2, P-9, P-13)

**Strongest reading.** Under one common model, the two x=0.35 devices have field-effect mobilities above the two x=0.15 devices by about 25% (up) and 22% (down). Absolute values carry a model systematic that could lower them by roughly 15-35%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1, Fig. 4e; C-001; C-002
- **Would settle it:** State sweep direction and capacitance model, give both sweeps, and measure more devices per composition.
- **Summary:** The numbers are up-sweep means of two devices each; down-sweeps give 3430 and 4195, and the absolute scale rests on an undescribed capacitance.

### C-04: Higher mobility in both sweeps

**Check.** Table S1: 4910, 4700 > 3980, 3710 (up); 4180, 4210 > 3630, 3230 (down). This is about these four devices only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** Both x=0.35 devices exceed both x=0.15 devices in each sweep direction.

### C-05: Enhancement attributed to mismatch

**Claim (verbatim).** "We attribute this enhancement to the" (p.13)

**Internal evidence.** Mobility and fault density both improve from x=0.15 to 0.35 (two compositions, two devices each). Threshold voltages differ by about 39 V (up sweep; 28 V down). With C about 26 aF over about 1 um, 39 V is of order 6×10^3 electrons per wire, about 9×10^17 cm^-3 in a shell of hexagonal area 7×10^3 nm2, so the groups are fitted at very different densities for a given gate voltage. The sample means of core diameter are 81 and 114 nm (A-04), but the measured devices have similar outer radii (59.5-67.1 nm, Table S1); core sizes of B-D are not given.

**Literature.** Fault and dislocation disorder is a plausible scattering source [C-005]; this does not show it dominates here.

**Alternatives.** Carrier density and screening; surface accumulation and core band offset changing with x; alloy composition; contact-region Ar etch; possibly core and shell thickness of the individual devices. None is excluded.

**Standard practice.** A causal statement needs one variable changed at a time (P-4, P-5). (P-4, P-5, P-9)

**Strongest reading.** Mobility is higher in the x=0.35 devices, consistent with, but not demonstrating, a mismatch effect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f, Table S1, Figs. S1-S3
- **Would settle it:** Mobility at matched carrier density, with per-device core and shell sizes, on more devices, ideally with a GaAs-core control.
- **Summary:** Higher x coincides with fewer faults and higher mobility, but carrier density and band alignment also change and are not separated.

### C-06: GaAs/InAs mobility baseline

**Claim (verbatim).** "literature reported mobility of GaAs/InAs core-shell" (p.13)

**Internal evidence.** No GaAs-core device was made. The baseline is 'below 500 cm2/Vs' from ref. 21.

**Literature.** Ref. 21 was not reached [C-008]. A search did not turn up an accessible mobility value for GaAs/InAs.

**Alternatives.** Differences in temperature, geometry and capacitance model can change field-effect mobility several times.

**Standard practice.** A benchmark should use comparable extraction. (P-4)

**Strongest reading.** Nothing about the size of the GaAs/InAs gap can be judged from this paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p.13; C-008
- **Would settle it:** Published GaAs/InAs field-effect mobilities with temperature, shell thickness and capacitance model.
- **Summary:** The only source is a master's thesis that could not be opened, and one thesis cannot show what is 'generally' reported.

### C-07: Lattice constants and mismatch

**Check.** Vegard between 5.653 and 6.096 A gives 5.720 and 5.808 A; against InAs 6.058 A the mismatches are 6.7, 5.6 and 4.1%. The quoted values agree within rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.13
- **Summary:** Vegard values reproduce 5.72 and 5.80 A and the mismatches to within about 0.2 percentage points.

### C-08: More negative thresholds at x=0.15

**Check.** Table S1: -47.8, -45.8 V against -9.7, -6.5 V (up sweep); -35.6, -26.4 against -4.4, -0.9 V (down).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 4f
- **Summary:** All x=0.15 thresholds lie well below all x=0.35 thresholds.

### C-09: Sb eases pinch-off and tunability

**Claim (verbatim).** "incorporation of Sb makes the nanowire easier to pinch off via the gate voltage, enhancing the electric field tunability over the nanowire" (Abstract)

**Internal evidence.** The x=0.35 devices turn off at smaller negative voltage (C-08). Transconductance at turn-on differs far less than the thresholds. No x=0 device.

**Literature.** GaAs/InAs wires without complete pinch-off have been reported [C-003], for a thick-geometry Josephson device.

**Alternatives.** Carrier density set by surface states, donors and core-shell band offset (which changes with x) moves the threshold without any change of disorder or gate efficiency.

**Standard practice.** Tunability is usually quantified by swing or capacitance (P-5). (P-4, P-5)

**Strongest reading.** The x=0.35 devices need less negative gate voltage to deplete than the x=0.15 ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,f, Table S1
- **Would settle it:** Subthreshold swing and carrier density at matched geometry for x = 0, 0.15 and 0.35.
- **Summary:** Threshold shifts toward zero between x=0.15 and 0.35; that is a change in gate offset, and no Sb-free or slope comparison shows better tunability.

### C-10: GaAs/InAs hard to pinch off

**Check.** The cited thesis was not reached [C-008]. Zellekens et al. report 'no complete pinch-off' in one GaAs/InAs Josephson device and blame wire thickness rather than disorder [C-003]. One device does not establish the general difficulty, and does not tie it to the mismatch, as the paragraph does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** One accessible GaAs/InAs device did not pinch off, attributed to thick geometry; the general statement rests on an unread thesis.

### C-11: Capacitance model

**Claim (verbatim).** "we used a finite element model that incorporates a 20% reduction" (p.12)

**Internal evidence.** No geometry, lead or permittivity inputs are given; C/L is nearly the same for all four lengths.

**Literature.** Ref. 25 found about 20% for InSb wires with its own 2D Schrodinger-Poisson calculation [C-002].

**Alternatives.** A tubular accumulation layer in a core-shell wire need not give the same factor.

**Standard practice.** State the model (P-13). (P-13)

**Strongest reading.** A finite-element value with a borrowed 20% correction was used; its accuracy for these shells is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.12, Table S1; C-002
- **Would settle it:** Model geometry, leads, permittivities and a Schrodinger-Poisson check for this tubular shell.
- **Summary:** The 20% factor is taken from an InSb study; the model itself is not described.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-07, C-08
- Registry changes made in this phase: none
