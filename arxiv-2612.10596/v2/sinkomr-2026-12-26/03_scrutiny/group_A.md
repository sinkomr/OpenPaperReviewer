# Group A: Platform, preparation and simulation inputs

### A-01: Effective U(1) lattice gauge theory

**Claim (verbatim).** "on a Kagome Rydberg atom array realizing an effective (2+1)D U(1) lattice gauge theory" (Abstract)

**Internal evidence.** Eqs. (4)-(10) derive the charges and Gauss law; checked: Q = +1 on a down triangle and on an up triangle follows from the sign convention of Eq. (7). ED Fig. 6 shows three-excitation triangles near zero. About 28 % of triangles hold 0 or 2 excitations, so vacuum pairs are common.

**Literature.** Surace et al. establish the chain version of the Rydberg to U(1) mapping [C-004]; González-Cuadra et al. use a 2D Rydberg U(1) model [C-003].

**Alternatives.** None for a mapping of the Hamiltonian; 'effective' covers the neglected virtual processes, which the paper states.

**Standard practice.** P-8: the word effective matches what is shown.

**Strongest reading.** The Rydberg array at facilitation is described by a U(1) LGT in its low-energy sector.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Lattice Gauge Theory Mapping; ED Fig. 6
- **Summary:** The mapping is derived and three-excitation triangles are measured to be near zero.

### A-02: Three-excitation triangles are negligible

**Check.** ED Fig. 6 plots the three-excitation fraction for both triangle orientations; it stays close to zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ED Fig. 6 shows the fraction near zero at all times.

### A-03: Edge vacancy injects one spinon of chosen charge

**Check.** Fig. 2c and ED Fig. 11 show negative mean charge at the end of the rooted cluster. ED Fig. 9 is the no-defect comparison. Xu and Zhang propose the edge pinning [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Charge maps show a negative charge rooted at the defect; the vacuum run shows what happens without it.

### A-04: Value of the string tension

**Check.** Recomputed: (√3)^-6 − 2^-6 = 0.0370 − 0.0156 = 0.021 (units of V0). A direct sum of V0 (a/r)^6 over string configurations (r up to 12a) gives 0.020 V0 per added site for a zigzag string and 0.011 V0 for a diagonal one. The text's symbol is printed like 'v'. González-Cuadra et al. give the same expression [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** V(√3a) − V(2a) = 0.021 V0; a direct lattice sum gives 0.020 V0 per site for a zigzag string.

### A-05: Disorder widths said to follow from trap frequencies

**Claim (verbatim).** "standard deviations σ x = σy = 5 % of a and σz = 15 % of a, according to the measured radial and axial trapping frequencies of the optical tweezers" (Methods, Numerical Simulation, p. 11)

**Internal evidence.** Thermal width σ = sqrt(kB T/m)/ω. sqrt(kB×1 µK/1.443e-25 kg) = 9.8 mm/s. Frequencies of 80 and 10 kHz are quoted at 15 MHz (≈720-800 µK) depth; at the 50 µK release depth they scale as sqrt(depth) to 20 and 2.5 kHz. Then σ_r = 9.8e-3/(2π×2.0e4) = 78 nm = 1.2 % of a and σ_z = 0.62 µm = 9.3 % of a. Using the unscaled frequencies gives still smaller values (0.3 %, 2.3 %). A 5 % radial width needs about 18 µK at 50 µK depth. Monte Carlo of V = V0 (a/r)^6 for a pair: widths 5 %/15 % give std(V)/V0 = 0.47; 1.2 %/9.3 % give 0.11. The paper also reports an 'about 12 %' relative spread of V0 across the array (p. 15). That is a static, bond-to-bond spread, not a measure of shot-to-shot thermal motion; added in quadrature to 0.11 it gives about 0.16, still far below 0.47.

**Literature.** Marcuzzi et al. report widths of 120 nm radial and 1 µm axial at 50 µK [C-002]; scaling a thermal width by sqrt(1/50) to 1 µK gives about 17 nm and 0.14 µm in their traps, far below 0.34 µm and 1.0 µm. (Their 50 µK axial width, 1 µm, equals the one used here at a stated 1 µK.)

**Alternatives.** The trap frequencies or the temperature printed in the paper could be wrong, or the widths could be meant to absorb other noise. Neither is stated.

**Standard practice.** P-13: widths should follow from measured trap parameters or be declared as fitted.

**Strongest reading.** The simulations include Gaussian position disorder of the stated widths; those widths do not follow from the stated trap parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods (trap frequencies, temperature, Numerical Simulation); SI Spatial Distribution of Interaction Strengths; C-002
- **Would settle it:** Recompute the widths from trap frequency and temperature at release, or rerun TDVP with them.
- **Summary:** The stated trap frequencies and 1 µK give about 1 % and 9 % of a; the used 5 % radial width implies a 47 % spread in V0, against about 12 % static variation measured across the array.

### A-06: Bond-dimension convergence of observables

**Check.** ED Fig. 4: cluster size at 1 µs moves from about 5.65 (χ = 256) to 5.8 (χ = 1536), under 3 %. Energy is not conserved (stated). Only single-spinon-type observables are shown; convergence of the rarer multi-spinon classes is not. Paeckel et al. describe the error sources [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ED Fig. 4 shows cluster size and mean population changing by a few per cent up to χ = 1536.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04, A-05
- Registry changes made in this phase: none
