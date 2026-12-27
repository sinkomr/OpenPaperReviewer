# Phase 3: Group C

### C-01: Stress largest with field parallel

**Check.** [C-001] computes the transverse stress as Jc B cos θ with θ from the tape plane, largest near θ = 0; it notes a small ab-plane tilt that shifts the true optimum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the stress formula in the cited method.

### C-02: Island delamination at 2.5 MPa

**Claim (verbatim).** "delamination was first detected by sudden drop of torque values at about 2.5 MPa (in 7 T magnetic field)" (Sec. III C, p. 3)

**Internal evidence.** The island physically detached (Fig. 6), so delamination happened. The value rests on the torque drop; no torque trace, current density or formula is given (P-5). Two island samples are mentioned but one value is given. From σ = K B, 2.5 MPa at 7 T means a sheet current density K of about 3.6e5 A/m (1.4 kA per 4 mm width).

**Literature.** The formula is in [C-001]; its K values near 9 T (about 4-5e5 A/m, read from its Fig. 5a) make this size reasonable.

**Alternatives.** The paper itself says a flux jump cannot be told from delamination (C-10); a jump could have caused the drop, with detachment later in the run.

**Standard practice.** P-2, P-10, P-11: trace, formula, both samples' values and uncertainty expected.

**Strongest reading.** An island sample delaminated during a test in which the computed stress reached of order 2.5 MPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, IV; Fig. 6
- **Would settle it:** Torque and temperature traces for both island samples with the stress calculation.
- **Summary:** Delamination is shown; the onset stress rests on an unshown drop that may not be unique.

### C-03: Lower than the earlier 3.6 MPa

**Check.** [C-001] reports 3.6 MPa for an island sample at 9 T; the comparison of numbers is correct. Whether the difference exceeds sample-to-sample scatter is unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the cited value.

### C-04: Fracture mostly within REBCO (island)

**Claim (verbatim).** "both sides of the delamination show black residual REBCO suggesting that delamination occurred mostly within the REBCO layer." (Sec. III C, p. 3, Fig. 6)

**Internal evidence.** Fig. 6: the substrate side is uniformly black; the copper side is black only in bands at two edges and bright over its central region. The text says both sides show black residue. Only one island is shown.

**Literature.** [C-001] found delamination within REBCO and also at the buffer interface in its island sample.

**Alternatives.** The bright area could be glare, or exposed silver, meaning fracture at or near the REBCO/Ag interface there.

**Standard practice.** P-9: a microscope image or composition analysis would identify the faces.

**Strongest reading.** The substrate side retained material over the whole island, so the fracture did not run mainly along the buffer there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** EDS or cross-section of both faces.
- **Summary:** The copper-side face is largely bright, not black, in Fig. 6.

### C-05: No delamination up to 3.8 MPa

**Check.** No torque trace is shown, and no inspection is reported between the 9 T and 12 T runs, so the statement rests on the absence of a sudden drop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** The torque trace, or inspection of the sample after the 9 T run.
- **Summary:** Absence of a torque drop is the only evidence, and the trace is not shown.

### C-06: Degradation by 12 T

**Check.** The 12 T signal and its comparison are not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III C
- **Would settle it:** The 9 T and 12 T torque curves.
- **Summary:** The torque data are not presented.

### C-07: Collapse indicating vacuum

**Claim (verbatim).** "When the copper layer was chemically removed, the bubble collapsed (Fig. 7(b)) indicating vacuum inside the bubble." (Sec. III C, p. 3-4)

**Internal evidence.** Fig. 7(b) shows wrinkled silver after copper removal. That it collapsed does not measure pressure.

**Literature.** [C-002] reports the opposite kind of behaviour, bubbles appearing on copper removal, and suggests trapped gas.

**Alternatives.** A plastically deformed 20 µm copper shell can hold a raised shape; when it is removed, 1.5 µm of silver has little stiffness and sags whatever the gas did, since gas can leave through it or the cut. A true vacuum would more likely have let atmospheric pressure flatten a soft bubble before etching.

**Standard practice.** P-4: gas analysis or puncture test.

**Strongest reading.** The copper held the raised shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-002
- **Would settle it:** Puncturing a bubble under liquid or in a residual-gas analyser.
- **Summary:** Collapse on removing the copper does not show a vacuum.

### C-08: Delamination confirmed by cutting

**Check.** Fig. 7(c) shows the opened bubble with dark inner surfaces and a lifted flap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The photograph shows a separated layer.

### C-09: Torque experiment proves bubbles from EM stress

**Claim (verbatim).** "This torque magnetometry experiment proves that the delamination bubble can happen in REBCO by electromagnetic stress." (Sec. III C, p. 4)

**Internal evidence.** One edge-copper sample had a large bump after testing up to 12 T (Fig. 7a), confirmed as delamination (Fig. 7c). There is no image before the test, no torque trace, and the bump was found only afterwards.

**Literature.** [C-001] delaminated an island sample by the same method (but reports no bubble with edge copper), and [C-002] attributes coil bubbles to screening-current stress.

**Alternatives.** The paper reports flux jumps with about 0.3 K stage temperature rises in this setup and says they can damage REBCO; a local quench with gas expansion, or damage during etching or clamping, is not excluded by any control (P-4).

**Standard practice.** P-10, P-11: one sample, no control run without field sweep. 'Proves' needs more.

**Strongest reading.** A bubble-type delamination was found in a short sample after a test in which screening-current stress was applied; electromagnetic stress is the likely cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, IV; Fig. 7
- **Would settle it:** Repeat with edge-copper samples, imaging before and after, with torque and temperature logged, plus a control with no rotation in field.
- **Summary:** One sample, no before image, and flux-jump damage not excluded.

### C-10: Flux jumps hard to separate

**Check.** A stated limitation, supported by the Cernox temperature steps the paper reports; [C-001] also saw flux-jump oscillations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated limitation consistent with the cited method.

### C-11: Strengths of 3.8 and 2.5 MPa

**Claim (verbatim).** "The torque magnetometer measured delamination strength to be 3.8 and 2.5 MPa for samples with and without surrounding edge copper respectively." (Sec. IV, p. 4)

**Internal evidence.** Sec. III C says of the edge-copper sample that 'no delamination occurred up to 3.8 MPa (in 9 T magnetic field)', that at 12 T there was no sudden drop but a much lower signal, 'indicating considerable degradation already occurred', and that a bubble was found afterwards. Sec. IV defines the reported strength as 'the stress at the REBCO/buffer interface just before delamination occurred'. Read with that definition, 3.8 MPa is the last stress reached without detected delamination: a lower bound. The stress at which the bubble formed is not known.

**Literature.** [C-001] words the same situation as a bound ('greater than 7.1 MPa').

**Alternatives.** The damage could also come from a flux jump (C-10), in which case the sample gives no delamination strength at all.

**Standard practice.** P-2, P-8, P-10.

**Strongest reading.** The edge-copper sample showed no detected delamination up to 3.8 MPa, so its strength is at least that if the later damage was electromagnetic; an island sample showed delamination at about 2.5 MPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; Sec. IV
- **Would settle it:** A detected onset (torque trace or interrupted inspection) for the edge-copper sample.
- **Summary:** 3.8 MPa is the last stress without detected delamination, so it is a lower bound rather than a measured strength.

### C-12: Edge copper raises strength

**Claim (verbatim).** "This positive effect of surrounding edge copper on delamination agrees with the results in [13]." (Sec. IV, p. 4)

**Internal evidence.** One edge-copper sample (at least 3.8 MPa, see C-11) against one new island value (2.5 MPa). The earlier island value was 3.6 MPa [C-001], so island results alone span 2.5-3.6 MPa, and the lower bound for edge copper is only just above the higher one.

**Literature.** The abstract of [13] [C-005] shows it compared edge geometry and edge copper by anvil test; it says as background that the surrounding Cu stabilizer helps prevent delamination, but gives no result of the comparison. In [C-001] a sample with its copper intact did not delaminate at 7.1 MPa (field ramp), which points the same way without measuring a strength.

**Alternatives.** Sample-to-sample scatter; flux-jump damage.

**Standard practice.** P-10, P-14: several samples of each type.

**Strongest reading.** The few results are in the direction expected if edge copper helps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, IV; C-001; C-005
- **Would settle it:** Several samples of each type with detected onsets.
- **Summary:** One new sample per type, and island values alone differ by about 1 MPa; the result of [13] could not be read.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-09
- Registry changes made in this phase: none
