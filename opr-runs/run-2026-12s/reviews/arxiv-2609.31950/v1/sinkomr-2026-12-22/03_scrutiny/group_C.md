# Group C: Stray-field model and quantitative interpretation

### C-01: Edge-field formula

**Check.** As printed, Bz at x = w is -mu0 Ms t w/(2 pi z^2): about 160 mT for Ms t = 1.56e-3 A, w = 2.5 um, z = 70 nm, while the simulation in Fig. 4c gives zero there and the text places the extrema at w +/- z. The source gives Bz = -(mu0 Ms t/2 pi) x/(x^2 + z^2) with x measured from the edge [C-001]; only the denominator was shifted. Fig. 4c comes from simulation, so results are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2), p. 8; C-001
- **Would settle it:** Correct Eq. (2).
- **Summary:** The Bz numerator should be the distance from the edge (|x| - w), not x.

### C-02: Positions of extrema

**Check.** d/dx [x/(x^2+z^2)] = 0 at x = +/-z, and z/(x^2+z^2) peaks at x = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** True of the correct edge formula: x/(x^2+z^2) peaks at x = +/-z.

### C-03: Centre field vanishes

**Claim (verbatim).** "For a film with w ≫ t, NDs near the center experience negligible change due to the vanishing stray field" (p. 8)

**Internal evidence.** Two edges at 2.5 um with Ms t = 1.3e-3 A give 2 x 2 x 2e-7 x 1.3e-3/2.5e-6 = 0.42 mT for the step; the simulation gives 0.33 mT. It falls off as t/w, not to zero at this width.

**Literature.** Same edge-current formula [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Compare the predicted value with the measurement bound.

**Strongest reading.** The centre step is smaller than near the edges.

**Authors' best reply.** 0.33 mT is about 12% of the near-edge step in Fig. 4c, and w >> t is assumed. 'Smaller' is shown; 'vanishing' is not, and 0.33 mT is comparable with the signals measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Quote the predicted ND5 step and compare it with a fitted value.
- **Summary:** The centre step is small but not vanishing: 0.33 mT in the paper's own simulation.

### C-04: Sign of the step across the edge

**Check.** For magnetization along +z the bound edge current gives Bz along +z inside and -z outside, so reversal along the applied field raises |B| inside and lowers it outside. Fig. 4c agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-001
- **Summary:** Edge-current physics requires opposite signs inside and outside the edge.

### C-05: Simulation parameters

**Claim (verbatim).** "The material parameters for CoFeB are chosen as follows: saturation magnetization Ms = 1.3 × 106 A/m, damping constant α = 0.008, and exchange stiffness A = 1.8 × 10−11 J/m." (p. 8)

**Internal evidence.** The values are chosen without citation. Ms t = 1.3-1.56 mA for t = 1-1.2 nm.

**Literature.** Comparable Ta/CoFeB(1 nm)/MgO films gave Ms t = 0.90-0.93 mA by NV calibration [C-001, C-002], 30-40% lower. Those stacks differ (thickness, Ta thickness, processing, and composition for C-002), so this shows sensitivity, not error.

**Alternatives.** Not applicable.

**Standard practice.** P-10: measure or justify Ms t and give its effect.

**Strongest reading.** The values are assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-001; C-002
- **Would settle it:** Magnetometry of this stack, and the full OOMMF input file.
- **Summary:** No source or measurement is given for Ms, and the anisotropy constant is not stated.

### C-06: Inferred ND1 distance

**Claim (verbatim).** "For ND1 with ∆B ≈ 0.6 mT, the most probable lateral distance from the sample edge is ∆x ≈ 740 nm." (p. 8, Fig. 4c)

**Internal evidence.** In the authors' simulation (Fig. 4c) the step does reach about 0.6 mT near 0.74 um from the edge, so the number follows from their model. Thin-film formula for two edges at z = 70 nm: step = 2 (mu0 Ms t/2 pi)[d/(d^2+z^2) + (W-d)/((W-d)^2+z^2)], W = 5 um. With Ms t = 1.3 mA, a 0.6 mT step needs d = 1.11 um (1.47 um for 1.56 mA), not 0.74 um; at 0.74 um the step is 0.82 mT. The plotted simulation is about 0.8 of this formula both at x = 0 (0.167 vs 0.208 mT) and at x = 2.0 (0.45 vs 0.57 mT). With Ms t = 0.92 mA, d = 0.71 um (0.89 um for 1.1 mA, a 1 nm literature value scaled to 1.2 nm). A 0.6 +/- 0.1 mT input alone moves d by several hundred nm. 'Most probable' has no probability analysis behind it.

**Literature.** Edge formula and literature Ms t [C-001].

**Alternatives.** Film Ms t, dead layer, edge damage or a different sensor height each change d.

**Standard practice.** P-10, P-11.

**Strongest reading.** In the authors' simulation, ND1's 0.6 mT corresponds to a position about 740 nm inside the edge; this is a model value, compatible with some hundreds of nm to about 1.5 um once the inputs are varied.

**Authors' best reply.** The caption of Fig. 4c states that the distance is obtained by matching the simulation, and the curve supports that. It does not supply an uncertainty, an independent position or a measured Ms t.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, p. 8; C-001
- **Would settle it:** An independent ND position, measured Ms t, and an error budget.
- **Summary:** Fig. 4c gives 740 nm as a model value, but it has no uncertainty or independent check and shifts by hundreds of nm with Ms t.

### C-07: Inferred ND2 distance

**Claim (verbatim).** "For ND2, we notice that the frequency jump > 1 mT is higher than ND1, which could be explained by a closer distance ∼ 300 nm from the edge." (pp. 8-9)

**Internal evidence.** Fig. 4c gives a step of about 1.2 mT at 300 nm outside, consistent with '> 1 mT'. The fitted value is not reported, so the distance is only a bound-compatible example. The plotted 34 MHz on a branch of about 18 MHz/mT is larger than 1 mT x 18, but ND2's axis angle means step/slope is not the change in |B|.

**Literature.** None needed.

**Alternatives.** Ms t uncertainty shifts the distance as in C-06.

**Standard practice.** Give value and uncertainty.

**Strongest reading.** ND2's step is consistent with a position within a few hundred nm outside the edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 3a-b
- **Would settle it:** Report the fitted ND2 step with uncertainty.
- **Summary:** A closer distance is plausible; the field step is only bounded and is called a frequency jump in mT.

### C-08: Quantitative explanation

**Claim (verbatim).** "These contrasting signals are quantitatively explained by magnetostatic boundary fields from micromagnetic simulations." (Abstract)

**Internal evidence.** ND1: the distance is chosen so that the simulation matches 0.6 mT, so there is no test. ND2: '> 1 mT ... could be explained'. ND5: the simulation gives 0.33 mT, and no number is compared. Positions are not measured (B-08).

**Literature.** The sign pattern follows from edge currents [C-001].

**Alternatives.** Any Ms t over a wide range can be matched by moving the unmeasured ND positions.

**Standard practice.** A quantitative comparison needs independent inputs and uncertainties.

**Strongest reading.** The pattern of signs, and the decrease away from edges, agree qualitatively with magnetostatics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, pp. 8-9
- **Would settle it:** Predict each ND's step from independently measured positions and compare with fitted values with errors.
- **Summary:** Signs are explained; magnitudes are not independently tested: one is fitted, one bounded, one predicted nonzero but reported as negligible.

### C-09: Independent validation

**Claim (verbatim).** "These observations are quantitatively reproduced by independent micromagnetic simulations, validating both the physical interpretation and the robustness of the sensing approach." (Conclusions)

**Internal evidence.** The simulation is computed separately, but its comparison with data uses a free position per ND (pp. 8-9). Nothing in it tests the fitting procedure.

**Literature.** No outside source needed.

**Alternatives.** As C-08.

**Standard practice.** Validation of a sensor needs a known field or independently fixed geometry.

**Strongest reading.** Simulations support the interpretation of the signs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 4c
- **Would settle it:** A blind prediction at measured positions.
- **Summary:** The simulation inputs include a position read off the data, so it is a consistency check of signs, not an independent validation of accuracy or robustness.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06, C-08
- Registry changes made in this phase: none
