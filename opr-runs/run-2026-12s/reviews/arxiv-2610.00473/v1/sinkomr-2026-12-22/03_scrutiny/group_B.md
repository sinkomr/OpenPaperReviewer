# Group B: superconducting cavity

### B-01: Novelty of broadside geometry

**Claim (verbatim).** "The first component is a novel cavity geometry consisting of two layers of a high kinetic inductance (KI) superconductor (SC) arranged in a parallel-plate or “broadside” geometry." (p.1)

**Internal evidence.** Fig. 1a and 2b show a thin dielectric between two high-kinetic-inductance films.

**Literature.** A superconducting thin-film parallel-plate line with a slow propagation mode was solved in 1961 [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Prior work on the geometry should be cited (P-7).

**Strongest reading.** Using this known slow-wave structure as a van der Waals cavity, with NbN and hBN, may be new; the geometry is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.1; C-006
- **Would settle it:** Citation of earlier superconducting parallel-plate lines and a statement of what differs.
- **Summary:** The slow superconducting parallel-plate line is long known.

### B-02: Velocity scaling formula

**Check.** The product εLk/d has units (F/m)(H)/m = s^2/m^2, so (εLk/d)^-1 is a velocity squared. A two-plate line gives vp = sqrt(d/(2 εLk)) for equal sheet inductances Lk, a power of -1/2 (P-3).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3
- **Would settle it:** Correct the exponent to -1/2.
- **Summary:** The written exponent is dimensionally wrong; should be -1/2.

### B-03: Phase velocity 3.4e6 m/s

**Claim (verbatim).** "the KIBC modes in Fig. 2e indicate remarkably low phase velocities corresponding to approximately 3.4 × 106 m/s." (p.4; Fig. 2 caption)

**Internal evidence.** vp = 2Lf = 2 x 34 µm x 50 GHz = 3.4e6 m/s (c/88). L = 34 µm is printed for the graphene devices; the bilayer NbN device length is not stated in the main text. No uncertainty (P-11).

**Literature.** Slow propagation in superconducting parallel-plate lines is expected [C-006].

**Alternatives.** A wrong mode index would change vp by integer factors; the harmonics near 100 and 150 GHz exclude that.

**Standard practice.** State device length and uncertainty (P-11).

**Strongest reading.** vp is about 3.4e6 m/s, given a 34 µm cavity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** Recomputes from the 50 GHz mode and 34 µm length.

### B-04: Volume compression of 1e7

**Claim (verbatim).** "Superconducting layers define self-cavity structures with electromagnetic volume compression of order 107 ." (Abstract)

**Internal evidence.** The number is stated in the abstract. Fig. 1a labels the structure ≈λ/1000 vertically and ≈λ/100 laterally; taking both lateral directions as λ/100 gives λ^3/V = 1000 x 100 x 100 = 1e7. This definition is implied, not stated. The printed 34 µm length is λ0/176 at 50 GHz. My estimate with assumed width 10 µm and thickness 30 nm (neither stated), V = 1.0e-17 m^3, gives λ0^3/V = 2.2e10 and (λ0/2)^3/V = 2.7e9, so 1e7 is on the conservative side.

**Literature.** No source applies.

**Alternatives.** Other definitions (for example compression along only some axes) give very different numbers.

**Standard practice.** State the definition and the device dimensions (P-3, P-7).

**Strongest reading.** The cavities are deeply subwavelength in all three dimensions, with compression of order 1e7 by the scales of Fig. 1a, and probably more.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 1a
- **Summary:** Follows from the schematic scales of Fig. 1a; definition and dimensions are not stated.

### B-05: Vacuum field two orders larger

**Claim (verbatim).** "the high KI layers enable out-of-plane vacuum electric field fluctuations about two orders of magnitude larger than longitudinal fluctuations in typical coplanar resonators (Fig. 2c)." (p.3, Fig. 2c)

**Internal evidence.** Fig. 2c puts this device near 600 V/m and coplanar strips at about 3-130 V/m, a ratio from about 5 to 200 (read from the log axes). The caption says the comparison is out-of-plane field for KIBC against longitudinal field for strips. A check, E = sqrt(ħω/C)/d with assumed W = 10 µm, d = 26 nm, εr = 3.5 at 100 GHz, gives about 500 V/m.

**Literature.** Parameters of the comparison are in the Supplementary Information.

**Alternatives.** The transverse field of a narrow-gap strip line, not compared, would narrow the gap.

**Standard practice.** State the typical coplanar case used (P-3).

**Strongest reading.** The KIBC out-of-plane field is one to two orders above the longitudinal field of coplanar strips, depending on which strip case is 'typical'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** The parameter table and a named reference coplanar design.
- **Summary:** Fig. 2c supports one to two orders, not specifically two.

### B-06: Mode assignment

**Check.** Peak near 50 GHz, bump near 105 GHz and dip near 150 GHz follow 1:2:3 harmonics to within a few GHz; Fig. 2e fit reproduces them (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, 2e
- **Summary:** Harmonic ratios and fit support the assignment.

### B-07: Circuit model fit

**Check.** Fig. 2e overlay follows the data from 10 to 150 GHz, with visible differences of about 0.01 near 105 and 150 GHz. It is a multi-parameter fit whose parameters and uncertainties are in the unsupplied material (P-9, P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** The fit reproduces every feature in the fitted window.

### B-08: Low loss and high Q

**Claim (verbatim).** "The ultra-low mode volume and low loss intrinsic to the NbN KIBCs" (p.6, conclusion; also "high quality factors" p.3)

**Internal evidence.** No quality factor or internal loss is reported. From the I-V peak at 103 µV (Fig. 2d, width about 4 µV, read ±50%) the loaded λ/2 mode has Q of order 25. The fitted shunt resistance is not given.

**Literature.** Below-gap dissipation in NbN is expected to be small, but disorder, dielectric and coupling losses are not separated here.

**Alternatives.** The linewidth may be set by coupling to the junction circuit, by NbN loss or by the dielectric; none is isolated.

**Standard practice.** Report Q with internal and external parts (P-13).

**Strongest reading.** Resonances are well resolved (loaded Q of order 10-30); 'low loss' of the NbN itself is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2e
- **Would settle it:** Fitted internal and external Q for the bare cavity.
- **Summary:** No Q or loss value is reported to back 'low loss'.

### B-09: Two-dimensional mode

**Check.** The dip sits near 165 GHz in Fig. 2d/2e (text says near 160) and lies outside the fit window; the mode calculation is in unsupplied material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** The Supplementary Information mode calculation.
- **Summary:** Evidence only in unsupplied material.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: B-03 and B-08 set to Headline no
