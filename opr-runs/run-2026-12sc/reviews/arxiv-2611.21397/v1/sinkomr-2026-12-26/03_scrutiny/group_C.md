# Group C: Sensing with dispersively coupled qubits

### C-01: Full numerical simulation

**Claim (verbatim).** "we prefer not to use any approximation and fully simulate the Hamiltonian" (p. 7)

**Internal evidence.** The transmon-resonator system of Eqs. 7 and C1 is solved numerically, but the conversion to voltage uses a linear LC transmon (Fig. 3(a)), H_r uses linear elements (SM C.3), and truncation sizes and decay rates used are not given.

**Literature.** [19] (C-004) compares perturbative and master-equation treatments.

**Alternatives.** Not applicable.

**Standard practice.** State truncation, drive convention, collapse operators and convergence.

**Strongest reading.** The shift itself is computed numerically without perturbation theory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, SM C.1-C.3
- **Would settle it:** Give Hilbert-space sizes, rates and a convergence test.
- **Summary:** Numerical for the shift; the power conversion uses linear approximations.

### C-02: Photon rate to resonator voltage

**Check.** SM C2-C9 are algebraically consistent: V_r = (1 + C/Cg) ħA/Q_zpf. The resonator is treated as a source; its loading is carried in H_r.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Derivation is consistent.

### C-03: HP attenuation values

**Claim (verbatim).** "In Fig. 4(b) we show the best estimates and the uncertainties of the line attenuation AL derived from measurements of all three HP qubits." (p. 8, Fig. 4(b), Table 1)

**Internal evidence.** 84.2 ± 1.4, 73.3 ± 3.1 and 70.4 ± 2.0 dB for one line at one frequency. Weighted mean 78.9 dB, chi^2 = 35.7 on 2 dof (p = 2e-8). The stated uncertainties therefore do not cover the error. H_r differs by 2.2, 10.9 and 7.7 dB between the two simulation methods at 6 GHz (Fig. C3(b)). HP1 is driven 50 MHz from its own resonator (5.95 GHz), where H_r changes by about 0.2 dB/MHz; that sensitivity is not propagated.

**Literature.** Not applicable.

**Alternatives.** Errors in H_r, in Eq. 8 capacitances, or in the STS power chain.

**Standard practice.** A measured resonator response to anchor H_r, and uncertainties that pass a consistency test (P-17, P-21).

**Strongest reading.** The method yields attenuations in the range 70-84 dB from three qubits; the individual uncertainties are not credible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. C3(b)
- **Would settle it:** Measure each resonator frequency and linewidth, propagate them through H_r, and repeat at several STS frequencies.
- **Summary:** Three values disagree far beyond their uncertainties.

### C-04: Transfer-function uncertainty recipe

**Claim (verbatim).** "We take the difference between these two simulation techniques as the uncertainty of Hr ." (p. 8; SM C.3)

**Internal evidence.** Read from Fig. C3, the method differences are 2.2, 10.9, 7.7 dB (6 GHz) and 3.7, 5.6, 7.1 dB (8 GHz). Taking the full difference in linear voltage as u(H_r) gives u(A_L) = 2.5, 6.2, 5.1, 3.0, 4.1, 4.9 dB. Table 1 has 1.4, 3.1, 2.0, 1.5, 2.1, 2.2: about half. Half the difference reproduces most of them (1.3, 3.1, 2.6, 1.5, 2.1, 2.4).

**Literature.** Not applicable.

**Alternatives.** A half-difference convention, which is not stated.

**Standard practice.** State the distribution assumed.

**Strongest reading.** The uncertainties appear to use half the difference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. C3(b,d), Table 1, p. 8
- **Would settle it:** State the formula that turns the two H_r values into u(A_L).
- **Summary:** Table values are about half of what the stated recipe gives.

### C-05: HP fit procedure

**Check.** The model curves follow the measured ridge in Figs. 4(a), C4 and C5. No residuals or fit uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Model curve follows the data.

### C-06: Fig. 4(a) axes

**Claim (verbatim).** "with respect to the output power of the instrument at RT, PRT , (lower x-axis) and the corresponding simulation with respect to Pfeed (upper x-axis)." (p. 8, Fig. 4(a))

**Internal evidence.** Vector tick positions: 3.74 pt/dB (bottom), 3.40 pt/dB (top). The implied A_L runs from 86 dB at P_RT = -30 dBm to 82 dB at +10 dBm; the quoted HP1 value is 84.2 dB.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Twin axes linked by the constant A_L.

**Strongest reading.** The axes agree with the quoted value near the centre only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Regenerate the upper axis from the lower one.
- **Summary:** Upper axis mis-scaled by about ±2 dB.

### C-07: HP power range

**Claim (verbatim).** "In practice, with the qubit design presented in this work, we can sense microwave powers at the feedline in the range −95 dBm to −55 dBm." (Abstract; p. 9)

**Internal evidence.** Usable Stark shifts are seen over tens of dB of instrument power. The conversion to feedline power uses A_L values that differ by 14 dB between qubits at 6 GHz (C-03), so the absolute range limits are uncertain by about ±7 dB. The range also depends on the STS detuning, as the paper says.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Range with an uncertainty, per STS frequency.

**Strongest reading.** A response spanning roughly 40 dB of power, located near -95 to -55 dBm to within several dB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 4(a)
- **Would settle it:** Anchor the HP scale to a calibrated reference.
- **Summary:** Span shown; absolute limits uncertain by several dB.

### C-08: Off-resonant sensing

**Check.** Shown at 6 and 8 GHz here, and in [19] (C-004) with a fixed-frequency transmon.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established and shown qualitatively at two frequencies.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
