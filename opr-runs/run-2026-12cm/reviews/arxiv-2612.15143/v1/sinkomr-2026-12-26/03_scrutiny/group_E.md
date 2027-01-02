# Group E: Single-qubit performance

### E-01: 99% at every site

**Claim (verbatim).** "obtain single-qubit gate fidelities of 99% at every site." (Abstract)

**Internal evidence.** Table S3: Fg = 99.47(8), 98.99(3), 99.72(2), 99.03(6)% (D3, D4, D3L, D4L), from FC in Fig. 3f-i divided by 1.875 primitives. The raw files in the record [C-001] were read: compiled sequences hold 2.000 X pulses and about 1.84 Z rotations per Clifford, so per physical pulse (Z taken as virtual, an inference) 1-(1-FC)/2 gives 99.5, 99.05, 99.75, 99.1%. The number is therefore not inflated by the gate counting.

The D4L value does not come from the run described. The file the figure script assigns to Fig. 3i (uuid 1773238867869255110) is titled "Vertical PSB vs ramptime", dated 2026-03-11 (other RB and Ramsey files: 2025-12-15/16), with 20.0 mT along the magnet z axis (December Ramsey files: x = 10.0, y = 0.3, z = 17.3 mT; in the paper's frame θ = 90.75°, ϕ = -30° in December against θ = 90.0°, ϕ = 0° in March), a drive at 98.62 MHz with a 270 ns, amplitude-8 pulse (Table S3 D4L: 72.58 MHz, amplitude 15), 5 random sequences of 600 shots (SI 5.4: 10 of 400). 31 of 35 DC gate settings differ from the seven December files (which agree with each other), by up to 311 mV. A fit of its stored fractions gives FC = 0.9819, matching Fig. 3i's 0.982.

**Alternatives.** The run may be D4L at another operating point, but the file does not show which dot it drove (its label, q9, is used by none of the other seven). Reviewer fits to the record's tracked resonances reproduce the four December drive frequencies within 1.6%, yet give D4L 52 MHz (Fig. 3 data) or 70 MHz (March data) for 20 mT along the magnet z axis, not 98.6; tensors change with gate voltage, so this does not exclude D4L.

**Standard practice.** Per-site fidelities are compared at stated, matching conditions (P-24).

**Strongest reading.** Three sites show about 99% or better at the stated setting; the D4L panel's 99% comes from a run at other settings, not tied to D4L's stated operating point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i, Table S3, SI 5; C-001
- **Would settle it:** D4L randomized benchmarking at the Table S3 setting, or an explicit statement of the Fig. 3i conditions.
- **Summary:** The D4L panel matches a run at different field orientation, gate voltages, frequency and pulse than reported; the other three sites stand.

### E-02: identical conditions

**Claim (verbatim).** "The voltage and magnetic field conditions remain identical throughout the evaluation of the Rabi frequency, Ramsey and Hahn-echo coherence times and the single-qubit gate fidelity." (SI 5)

**Internal evidence.** The deposited Fig. 3i data [C-001] have a different magnet setting, DC gate voltages (31 of 35 settings) and drive than the December data, as in E-01. The Fig. 3 caption gives ϕ = -30° for all panels. December RB files carry no magnet readings.

**Alternatives.** A different sample mounting in March could reconcile the field direction, and a stale magnet reading is possible; neither would remove the differences in gate voltages, or the 26 MHz between the drive and Table S3.

**Strongest reading.** Conditions hold for the other measurements examined, not for the D4L benchmarking.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI 5, Fig. 3 caption, Table S3; C-001
- **Would settle it:** the authors' record of the Fig. 3i operating point.
- **Summary:** The deposited D4L benchmarking run differs in field orientation, gate voltages and drive from the other runs of Fig. 3.

### E-03: no layer dependence

**Claim (verbatim).** "the single-qubit gate fidelities show no systematic dependence on the layer, with the lower quantum well performing at least as well as the upper" (Sec. III)

**Internal evidence.** D3L (99.72) beats D3 (99.47) at matching conditions; D4L (99.03) against D4 (98.99) compares different operating points (E-02). Two dots per layer, one device (P-17).

**Alternatives.** Fidelity varies with field orientation and operating point, so the D4 pair cannot separate layer from setting.

**Strongest reading.** At the stated setting, the one matched pair shows the lower dot no worse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Table S3; C-001
- **Would settle it:** matched D4L benchmarking.
- **Summary:** Only one vertical pair is compared at matching conditions.

### E-04: dephasing times

**Check.** Fig. 3f-i and Table S3 give 3.64(14) to 10.42(24) µs; the Ramsey files read carry the stated December settings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** Values match table and figure.

### E-05: gate set

**Claim (verbatim).** "The Clifford gates are generated with a set of I, Xπ/2 , Zπ/2 primitives, giving on average Ngate = 1.875 primitives per operation." (SI 5.4)

**Internal evidence.** With positive π/2 X and Z rotations and one identity, the shortest decompositions of the 24 Cliffords average 3.125 primitives; allowing ± rotations, 2.2 (reviewer breadth-first search). 1.875 is the figure for decompositions into ±X/2, ±Y/2, X and Y [C-003]. The deposited sequences use ±X90 and ±Z90, no identity, 2.000 X and about 1.84 Z per Clifford [C-001].

**Strongest reading.** 1.875 is a conservative divisor for physical pulses (2 per Clifford), but the described set does not give it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 5.4; C-003; C-001
- **Would settle it:** the compiled gate set and the divisor used.
- **Summary:** The stated primitive set cannot average 1.875; the deposited sequences use a different set, and the error is in the conservative direction.

### E-06: 73Ge modulation

**Check.** Fitted modulation frequencies imply 21.0(8) and 18.9(12) mT against 20.00 mT applied (Fig. S13), consistent with 73Ge. The D4L modulation is weak (a0 = 0.069(20)).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI 5.3
- **Summary:** Modulation frequencies match the 73Ge precession expected at the applied field.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
