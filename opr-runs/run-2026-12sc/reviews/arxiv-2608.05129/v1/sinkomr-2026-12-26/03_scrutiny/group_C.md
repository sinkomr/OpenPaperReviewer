# Group C: Simulations

### C-01: Nb gives much higher Q than Au

**Claim (verbatim).** "…the wafers will be metallized with superconducting Nb, which significantly improves Q compared to Au, even with more surface roughness." (§2.2)

**Internal evidence.** Fig. 3b: at 700 µm coupler length Nb gives Q ≈ 6430 (smooth) to 2640 (60 nm rms) against ≈ 1050 for smooth Au; at 300 µm all curves are within about 420–620. The advantage holds only where coupling Q is high. Measured scallops are ≈140 nm (WR3 recipe) and ≈300 nm (WR6); taking rms ≈ peak-to-valley/3 (assumption), these are about 50 and 100 nm, the latter outside the simulated range.

**Literature.** A room-temperature Au-plated filter measured Qloss = 1116 [C-010], consistent with the scale of the Au curve. Nb film quality (Tc, residual resistance) is not measured.

**Alternatives.** A porous columnar Nb film (Fig. 6c) may not reach bulk superconducting loss.

**Standard practice.** State the surface-impedance model and frequency (P-11).

**Strongest reading.** In this simulation Nb with ≤60 nm rms roughness beats smooth Au, mainly at weak coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 6; C-010
- **Would settle it:** measured Q of a Nb cavity, or the model and rms roughness matched to the measured profile.
- **Summary:** Holds within an unstated model and roughness range.

### C-02: Roughness dependence in Fig. 3b

**Claim (verbatim).** "Resonator Q as coupler length l is varied, for superconducting Nb and room-temperature Au. The Nb surface roughness is varied 0–60 nm." (Fig. 3b caption)

**Internal evidence.** At 700 µm, 20 nm rms halves Q (6430 → 3160), and 40 and 60 nm give 2750 and 2640, below half the smooth value. Calculation: if roughness only multiplies conductor loss by K at fixed coupling, 1/Qr = 1/Qc + K/Qloss, so K ≤ 2 implies Qr ≥ Q0/2 ≈ 3215. The 40 and 60 nm curves fall below that. Also, 20 nm is small against a 129 nm penetration depth, so a large effect at 20 nm with little further change is unexpected for a geometric roughness correction.

**Literature.** The common Hammerstad–Jensen correction saturates at K = 2 [C-016, recalled, not verified in this run]; other roughness models need not share that cap. The verdict does not rest on it: it follows from the model not being stated.

**Alternatives.** Another roughness model; a changed geometry or frequency between runs; a superconductor represented by a very high conductivity (tiny skin depth); mesh non-convergence. The paper does not allow a choice among them.

**Standard practice.** State conductor boundary, roughness model, frequency and convergence (P-11).

**Strongest reading.** The curves are the output of some HFSS model; their roughness dependence cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** the HFSS boundary and roughness settings, with a convergence check.
- **Summary:** Roughness model unstated; the drop exceeds what a loss factor capped at 2 (recalled, unverified) would allow.

### C-03: Ten-resonator simulation

**Check.** Fig. 4 is labelled as a simulation and shows ten channels from about 115 to 155 GHz. The caption says it uses the design of Fig. 8a, which is a one-resonator device; presumably the unit cell. Material, loss model and channel dimensions are not given (P-9, P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The figure shows what the sentence says.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
