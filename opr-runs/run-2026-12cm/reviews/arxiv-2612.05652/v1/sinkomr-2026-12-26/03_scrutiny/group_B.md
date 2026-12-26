# Phase 3: Group B, Phase-field simulation

### B-01: Simulation-guided design

**Claim (verbatim).** "We also use phase-field simulations to guide micro-to-nano domain design to construct switchable polar nano region that delay polarization saturation" (Abstract)

**Internal evidence.** Methods give Landau coefficients for NaNbO3 (modified, modification not stated) and for a 'second paraelectric phase' from ref. [32], which is a Ba1-xSrxTiO3 potential [C-012] with no Ca or Zr. No mixing rule, defect model, noise amplitude or time step is given. Loop maxima in Fig. 2b match the Weibull fields, so the loops are experimental; no simulated loop is compared with them.

**Literature.** Ref. [32] abstract: a potential for Ba1-xSrxTiO3 [C-012].

**Alternatives.** The simulated break-up can follow from any dilution of a polar phase by a paraelectric one, whatever its chemistry.

**Standard practice.** A design claim needs a parameterised prediction that could have failed (P-5).

**Strongest reading.** A phase-field model of a polar matrix diluted by a paraelectric component shows smaller, separated polar regions as the paraelectric fraction rises.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1; paper: Methods, pp. 16-18; C-012
- **Would settle it:** State how x enters the model and show a prediction made before the measurement, with parameters.
- **Summary:** The simulations illustrate domain break-up, but no parameterisation or prediction shows that they guided the composition.

### B-02: Simulated domain break-up

**Check.** Visible in Fig. 2a(ii) as a model result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows the simulated domains shrinking and separating with x.

### B-03: Spherical simulation region

**Claim (verbatim).** "phase-field modeling of polarization (i) magnitude and (ii) direction distribution in a spherical region with 6.6×104 nm3 in volume of NN-xBCS" (Fig. 2 caption, p. 7)

**Internal evidence.** 256 x 256 x 1 nm3 = 6.55e4 nm3, which equals the caption's volume. A single-layer periodic grid is not a spherical region, and rhombohedral variants out of plane are then constrained.

**Literature.** No outside source bears on this beyond what is noted above.

**Alternatives.** None needed beyond the above.

**Standard practice.** The missing material or analysis named below is what a careful demonstration would show. (checklist P-10)

**Strongest reading.** As stated in the summary.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, p. 17; paper: Fig. 2 caption
- **Would settle it:** State the true geometry, or show a 3D simulation.
- **Summary:** The grid is 256 x 256 x 1 at 1 nm, a single layer whose volume is 6.55e4 nm3, not a sphere.

### B-04: Simulated reversibility

**Claim (verbatim).** "in situ phase-field simulations that confirm highly reversible domain evolution - the mesoscopic origin of high efficiency" (§3, p. 15)

**Internal evidence.** Fig. 2c compares 40 and 60 % charged with 50 % discharged states; no pair at the same field, no difference map, and no NN or x = 0.10 counterpart.

**Literature.** No outside source bears on this beyond what is noted above.

**Alternatives.** A model with little hysteresis by construction returns similar states.

**Standard practice.** A quantitative comparison of simulated and measured loops. (checklist P-5, P-7)

**Strongest reading.** The model at x = 0.16 passes through similar-looking states on charge and discharge.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; paper: §2.1
- **Would settle it:** Simulate full loops for NN and x = 0.16 and compare hysteresis area and state overlap at equal field.
- **Summary:** Snapshots look similar after partial discharge, but with no metric and no lossy control this does not establish the origin of η.

### B-05: Simulation matches STEM

**Claim (verbatim).** "the simulated sub-nanometer fluctuation of polar directions aligns well with the statistical distribution of atomic displacements measured experimentally" (§2.2, p. 11)

**Internal evidence.** No common histogram or correlation length. The grid spacing is 1 nm.

**Literature.** No outside source bears on this beyond what is noted above.

**Alternatives.** None needed beyond the above.

**Standard practice.** The missing material or analysis named below is what a careful demonstration would show. (checklist P-2)

**Strongest reading.** Both show several polar directions at x = 0.16.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Plot simulated and measured angle distributions on common axes at matched resolution.
- **Summary:** No quantitative comparison is shown, and a 1 nm grid cannot resolve sub-nanometre fluctuations.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
