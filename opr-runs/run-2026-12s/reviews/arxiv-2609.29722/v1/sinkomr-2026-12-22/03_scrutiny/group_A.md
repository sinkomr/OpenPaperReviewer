# Group A

### A-01: Coupling strength from the supercell anticrossing

**Claim (verbatim).** "The interaction strength g between the cavity mode and the waveguide mode is then extracted directly from the frequency splitting at this anticrossing point" (Sec. II.C, Eq. (1))

**Internal evidence.** Fig. 3 shows clean anticrossings and App. C gives the extraction. The waveguide is normalized per unit cell (Sec. II.C) while the coupled cell is 11a long.

**Literature.** Roache's review frames error estimation and convergence as part of verifying a simulation (abstract only) [C-006].

**Alternatives.** A splitting could carry mesh or interpolation error; nothing in the paper bounds it. The smallest quoted values (about 3e-5 MHz near 3 GHz in Fig. 6, a fraction 1e-8 of the frequency) need this most.

**Standard practice.** P-17, P-18 are not met. Derivation: a cavity mode normalized to unit energy couples to a waveguide Bloch mode normalized over N cells with amplitude proportional to 1/sqrt(N). So 2g belongs to N = 11; a supercell of 22a would give about 2g/1.41 at the same crossing. Ratios between modes at fixed N are unaffected.

**Strongest reading.** 2g measures the coupling of the L0 cavity mode to one waveguide Bloch mode normalized over an 11a period. It is a sound relative measure between modes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B and II.C; Eq. (1); App. C
- **Would settle it:** The same two or three splittings computed for two supercell lengths and two mesh densities.
- **Summary:** The splitting is valid for an 11a supercell but scales with its length, and no convergence test is shown.

### A-02: Localized mode counts

**Claim (verbatim).** "The largest cavity (L2) supports 23 localized modes, while the L1 and L0 designs support 14 and 7 modes, respectively." (Sec. III.A)

**Internal evidence.** Counting the labels of Fig. 2(a): L2 = 23 (agrees), L0 = 7 (agrees), L1: SSS 3, SSA 1, SAS 1, SAA 2, ASS 3, ASA 1, AAS 1, AAA 1 = 13.

**Literature.** Not applicable.

**Alternatives.** A degenerate or unlabelled L1 mode; the figure shows none.

**Standard practice.** P-12: counts should agree between text and figure.

**Strongest reading.** L2, L1 and L0 support 23, 13 and 7 listed modes; the trend with cavity size stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** A corrected count or the missing L1 mode.
- **Summary:** Fig. 2(a) lists 13 L1 frequencies, not 14.

### A-03: Effective masses and zero-point amplitudes

**Check.** Recomputed x_zpf = sqrt(hbar/2 m ω) for SSA (19.194 fg, 2.41 GHz) = 13.47 fm and SAA (16.826 fg, 3.06 GHz) = 12.77 fm, matching Table III; the range 16.8–169.1 fg matches the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table III, App. B
- **Summary:** Table III follows from Eq. (B2) on spot checks.

### A-04: Group velocities

**Check.** Fig. 2(c) shows the SS curve peaking near 4.5 km/s at large k, consistent with Table I (4533 m/s at k = 0.772 π/a). No convergence data are given (see A-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Summary:** Fig. 2(c) shows the quoted maximum.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
