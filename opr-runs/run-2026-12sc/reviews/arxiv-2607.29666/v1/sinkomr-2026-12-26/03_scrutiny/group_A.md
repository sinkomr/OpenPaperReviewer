# Phase 3: Group A, Design and model

### A-01: Mode below the sound cone

**Claim (verbatim).** "The mode lies below the substrate sound cone defined by surface and bulk acoustic waves (SAW and BAW), so it cannot phase-match to any propagating substrate mode" (Sec. II)

**Internal evidence.** Fig. 1b places the mode below the shaded continuum. This is the infinite-lattice statement.

**Literature.** App. J of the paper shows that a finite cavity has Fourier weight at low k and that the SAW continuum starts near 0.53 π/a in silicon, so leakage is finite (simulated radiation Qi ≈ 1e5).

**Alternatives.** None needed beyond the paper.

**Standard practice.** Correct as a statement about the Bloch mode; 'cannot phase-match' should not be read as no radiation from the cavity.

**Strongest reading.** The Bloch mode is index guided; the finite cavity is only quasi-bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; paper: App. J, Fig. 16c
- **Would settle it:** Wording that the statement applies to the periodic structure.
- **Summary:** Holds for the periodic-structure Bloch mode; the finite cavity has low-k components that radiate, as App. J says.

### A-02: Design not radiation limited

**Claim (verbatim).** "Across a wide range of initial conditions the optimization returns high-Qi modes, indicating that radiation loss does not limit the release-free architecture" (Sec. II)

**Internal evidence.** No optimisation results over initial conditions are shown. Fig. 16a shows radiation Qi saturating near 1e5 and App. J quotes 5e5 for a longer cavity.

**Literature.** [17] (C-001) gives the design method and simulated radiation-limited Q.

**Alternatives.** Disorder, sidewall angle and electrode misalignment can lower radiation Q; Sec. V of the paper itself says devices are likely radiation limited.

**Standard practice.** Ideal-geometry simulations; missing distribution of optimised Qi and any disorder study for this device (P-7).

**Strongest reading.** Ideal designs with radiation Q about 1e5 exist, ten times the measured 1e4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 16a; paper: App. J
- **Would settle it:** Simulated Qi of this geometry with the measured fabrication errors.
- **Summary:** Simulated ideal cavities reach radiation Q about 1e5; no optimisation runs are shown and the statement does not cover fabricated devices.

### A-03: Simulated coupling for a 10 fF resonator

**Claim (verbatim).** "simulate an external feedline coupling rate γc/(2π) up to 67 kHz – equivalent to gem/(2π) = 63 MHz if coupled to a 10 fF microwave resonator" (Sec. II)

**Internal evidence.** App. F: gem² = γc/(4 Z0 Cµ,tot) with Cµ,tot = Cµ + CIDT. A 10 fF resonator plus the IDT (CIDT = 3.3 fF, Table I) gives 13.3 fF, and γc = 2π × 67 kHz then gives gem/2π = 63 MHz.

**Literature.** Not a literature question.

**Alternatives.** Reading 10 fF as the total capacitance would give 73 MHz, but App. E and F use about 10 fF for the bare resonator.

**Standard practice.** P-16: the number is recomputable once CIDT is added.

**Strongest reading.** As written, with 10 fF the bare resonator capacitance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; paper: App. E, App. F; paper: Table I
- **Would settle it:** Nothing further needed.
- **Summary:** The App. F formula with 10 fF plus the 3.3 fF IDT capacitance gives 63 MHz.

### A-04: Cavity length trade-off

**Check.** App. J shows the simulated trends and a fractured coupon; yield and mode density are argued, not counted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. J, Fig. 16
- **Summary:** App. J shows the simulated trends and a fractured coupon; yield and mode density are argued, not counted.

### A-05: High-impedance resonator parameters

**Check.** sqrt(64.2 nH/13.4 fF) = 2.19 kΩ and 1/(2π sqrt(LC)) = 5.43 GHz agree with App. E; these are model values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. E, Table I
- **Summary:** sqrt(64.2 nH/13.4 fF) = 2.19 kΩ and 1/(2π sqrt(LC)) = 5.43 GHz agree with App. E; these are model values.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
