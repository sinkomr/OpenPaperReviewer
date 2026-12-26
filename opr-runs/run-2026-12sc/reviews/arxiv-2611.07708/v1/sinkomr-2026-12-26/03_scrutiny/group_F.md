# Group F: Interpretation

### F-01: Josephson tunneling of a trio of electrons

**Claim (verbatim).** "indicating a Josephson tunneling process involving a trio of electrons (3e)." (Abstract)

**Internal evidence.** The evidence is the step spacing (B-01). A dominant sin(3φ/2) term with dφ/dt = 2eV/ħ gives that spacing. No other observable (flux periodicity, shot noise, Ic(T), field pattern) tests the charge.

**Literature.** A second harmonic appearing as hf/4e steps is the accepted analogue (E-02), but [25] shows that current-induced fractions including hf/3e voltages occur in such junctions and reads them as vortex or parallel-path effects (C-001), stating that multiple junctions seem intrinsically related to the short Josephson depth compared with the overlap area.

**Alternatives.** (a) Ordinary 2e junction locking at thirds (higher harmonic or parallel paths with trapped flux): the missing hf/2e step and cycling stability count against it; no field test or simulation excludes it. (b) Voltage-scale error: unlikely (A-05). (c) Junction networks: see F-02. (d) Underdamped or wide-junction dynamics (the I-V is hysteretic): no junction parameters or simulation.

**Symmetry.** Speculation and argument, not a finding of error: sin(3φ/2) has period 4π/3, not 2π, in the pair phase, and moving an odd number of electrons changes the fermion parity of each side, so a ground-state supercurrent of this form needs a mechanism that the paper does not supply (it notes the periodicity problem itself).

**Standard practice.** A tier-3 claim would normally need an independent probe of the charge and tests of the ordinary routes to fractions (P-11, P-14).

**Strongest reading.** Two junctions show a ladder spaced by hf/3e, which is what a dominant effective 3e response would give; this is a candidate, not an established mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-4, pp. 13-14; C-001
- **Would settle it:** flux periodicity of h/3e in a phase-sensitive loop containing such a junction, or the step ladder's field dependence with a parallel-path simulation.
- **Summary:** The step ladder is consistent with an effective 3e but does not establish three-electron tunneling.

### F-02: A network of standard junctions cannot go below hf/2e

**Claim (verbatim).** "the lowest possible step location for the total voltage cannot be smaller than hf/2e" (p. 13)

**Internal evidence.** True for junctions in series that each lock only on integer steps: voltages add to integer multiples of hf/2e. It is not true for junctions in parallel with trapped flux, or for junctions with higher harmonics.

**Literature.** [25] reports steps at ±1/3 of hf/2e and states that the vortex scenario applies if the device hosts parallel junctions (C-001).

**Alternatives.** Parallel or mixed networks are exactly the case not covered. The authors can reply that "standard" junctions means junctions that lock only on integer steps; in parallel with trapped flux, such elements still give fractional steps, so the reply does not cover the network case (p. 13 itself attributes added terms after annealing to trapped flux).

**Strongest reading.** A purely series chain of ordinary junctions cannot produce hf/3e.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: p. 13
- **Would settle it:** a field interference pattern of A1 showing whether current flows uniformly.
- **Summary:** Holds for series chains only.

### F-03: Two identical 6e junctions in series are implausible

**Check.** There is one artificial interface, but one interface of 1095 µm² can carry non-uniform current. The argument that two identical series junctions are unlikely is reasonable; it rests on the geometry, not on a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The geometry offers only one artificial junction in series.

### F-04: Charge-6e occurs in a narrow temperature window

**Internal evidence.** Cited only.

**Literature.** [28] reports h/6e flux oscillations in kagome rings at temperatures approaching the onset of superconductivity (C-004). This is one material and a flux-quantization measurement, not a rule for Josephson junctions.

**Strongest reading.** In the one cited system, 6e signatures appear only near the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** wording limited to the cited system.
- **Summary:** One system's result stated as usual behaviour.

### F-05: Excitonic order could give sin(3φ/2)

**Internal evidence.** No model or calculation; the paper says "we speculate" and notes that lower harmonics should then coexist and are not seen.

**Literature.** The cited excitonic works concern other bilayers; not opened.

**Strongest reading.** A hypothesis to be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14
- **Would settle it:** a microscopic calculation of the current-phase relation, including parity, for the proposed state.
- **Summary:** Stated speculation with no calculation.

### F-06: Effect occurs only in the underdoped regime, implicating competing order

**Claim (verbatim).** "The occurrence of unconventional Shapiro steps only in the underdoped regime therefore indicates the importance of fine-tuning the interplay between superconductivity and other competing orders such as charge ordering" (p. 15)

**Internal evidence.** ED Table 2: hf/3e in A1 (77 K) and A2 (78 K); hf/2e in 12 others, including 80, 81 and 82 K (p ≈ 0.122-0.125 by the paper's formula, against 0.117-0.118). ED Table 1: Jc = Ic/area = 5.5 A/cm² (A1), 6.3 A/cm² (A2), 218 A/cm² (B), a factor of 35-40. Jc and coupling are thus confounded with doping; Jc is not given for the other devices. Two devices.

**Alternatives.** A weakly or non-uniformly coupled interface, rather than doping as such. The authors can reply that a low Jc may itself follow from underdoping; the paper does not show this, and gives no Jc for the 80-82 K devices with ordinary steps.

**Strongest reading.** The two anomalous devices have the lowest Tc of the set, and are far more weakly coupled than the one control with data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Tables 1 and 2
- **Would settle it:** more devices with p ≤ 0.12 and matched Jc, with Jc listed for all.
- **Summary:** Two devices, confounded with a 35-40-fold lower Jc, and no charge-order measurement.

### F-07: Highlights interplay of competing charge orders

**Internal evidence.** No charge order is measured. It rests on F-06 and literature on underdoped cuprates.

**Strongest reading.** A possibility worth testing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-06
- **Basis:** paper: Abstract, p. 15
- **Would settle it:** a measurement of charge order in the hf/3e devices, or tuning it and seeing the ladder follow.
- **Summary:** No result in the paper bears on charge order.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-06
- Registry changes made in this phase: none
