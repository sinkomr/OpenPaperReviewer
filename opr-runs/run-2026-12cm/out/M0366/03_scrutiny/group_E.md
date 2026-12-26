# Phase 3: Group E, Model

### E-01: Scaled calculation agrees with experiment

**Claim (verbatim).** "The calculated spectral weights are in good quantitative agreement with the experimental results, reproducing the dominance of the AP branch for IX↓ and the RP branch for IX↑" (p. 10; Fig. 4d)

**Internal evidence.** AP↓ and RP↑ curves lie within or near the error bars at 0.4-0.9e12 after scaling n by 1.23. The calculated AP↓ point at 0.5e12 (about 0.47 against 0.59 ± 0.09) lies slightly outside its error bar. RP↓ is left out of Fig. 4d (Fig. 4b gives about 0.61 to 0.40 against 0.89 to 0.30, within its large errors). Energies are not compared: calculated AP↓ moves from about 1.981 to 1.970 eV by the equivalent of 3.4e12 cm⁻², while measured AP↓ stays at 1.980-1.982 eV with 1-2 meV errors. Calculated RP energies also lie several meV below the data.

**Literature.** The method is standard [C-001].

**Alternatives.** With one adjustable scale and large error bars, weights alone discriminate weakly between models.

**Standard practice.** Overlay calculated on measured energies and list all adjusted parameters (P-18, P-19).

**Strongest reading.** The calculation reproduces the measured ordering and, after one fitted factor, the three weight series, approximately, over 0.4-0.9e12.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 4a, Fig. 4d
- **Would settle it:** Overlay of calculated and fitted peak energies and all three weights, with and without scaling.
- **Summary:** Two weight curves agree after a fitted density scale; calculated energies visibly differ from measured ones.

### E-02: Origin of the density scale factor

**Claim (verbatim).** "To account for uncertainties in the spin-valley degeneracy used to estimate EF and in the experimental calibration of the carrier density, a constant scaling factor of 1.23 is applied" (p. 10)

**Internal evidence.** E_F = πħ²n/m* for two-fold degeneracy; changing degeneracy rescales by 2. The factor 1.23 is therefore an empirical fit, which the density calibration (thickness from optical contrast, assumed ε) could plausibly absorb.

**Literature.** No source needed.

**Alternatives.** The factor also absorbs any model error.

**Standard practice.** Call it a fitted parameter and show the unscaled curves (the paper says S6 does).

**Strongest reading.** One empirical density scale is applied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, Methods p. 14
- **Would settle it:** Independent density calibration from quantum oscillations or measured thickness.
- **Summary:** A calibration error of this size is plausible; a degeneracy ambiguity changes E_F by factors of two, not 1.23.

### E-03: Hole-side binding energies of 58 and 70 meV

**Claim (verbatim).** "with experimentally inferred binding energies of ET,h = 58 and 70 meV, assigned to the intravalley and intervalley configurations, respectively" (p. 11; Fig. 4 caption)

**Internal evidence.** Extrapolating the two faint traces of Fig. 3b to F_z = 0 gives roughly 50-68 meV below the neutral IX, depending on the slope used (0.56-0.62 e·nm).

**Literature.** Duan et al. [C-005] quote 115.5 ± 1.2 meV for the same configuration, defined as the attractive-repulsive separation extrapolated to zero field at 3.2e12 cm⁻², which includes the density shift of the repulsive branch; the two numbers are not directly comparable, and the paper does not discuss it.

**Alternatives.** Definition and density dependence of the separation.

**Standard practice.** Zero-density extrapolation with uncertainty (P-17).

**Strongest reading.** The hole-side bound state lies several tens of meV below IX.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-005
- **Would settle it:** AP and RP energies against density extrapolated to zero, at F_z = 33 mV/nm.
- **Summary:** The order of magnitude is visible in Fig. 3b, but the derivation, definition, uncertainty and valley assignment are not given.

### E-04: E_F stays far below E_T,h over the accessible range

**Check.** With E_F = 4-5 meV per 1e12 cm⁻²: E_F/E_T = 0.06-0.09 at 1e12, 0.20-0.30 at 3.5e12 (end of Fig. 2c) and about 0.6-0.9 near 1e13 (top of Fig. 2a).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10-11, Figs. 2a, 2c
- **Would settle it:** State the density range over which the inequality is meant.
- **Summary:** True at the densities used for the weights, not across the whole range plotted.

### E-05: Low-density attractive weight scales as E_F/E_T

**Check.** For Σ = a/ln(E_T/(-ω)) with a proportional to E_F, the pole near -E_T has residue ≈ a/E_T when a ≪ E_T. Efimkin et al. [C-001] show the corresponding flow of weight from repulsive to attractive branch with doping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the two-dimensional ladder T-matrix.

### E-06: Calculation attributes the contrast to E_T against E_F

**Claim (verbatim).** "Calculations based on the ladder T-matrix approximation attribute this contrasting spectral-weight redistribution to the interplay between the binding energy of the underlying IX-electron bound state and the Fermi energy" (abstract; pp. 10-11)

**Internal evidence.** Fig. 4b, c at the scaled 1.1e12: RP weight about 0.40 (IX↓) and 0.65 (IX↑); at 4.7e12: 0.19 and 0.22, with 0.68 of IX↑ in the intervalley AP. The contrast in the model is a low-density effect: in Fig. 4c the intervalley AP overtakes RP↑ near 2.3e12, and the two AP together exceed it near 1.8e12 (figure's density axis), although pp. 10-11 say IX↑ keeps a dominant RP throughout the accessible range because E_F ≪ E_T,h. Data reach 2.2e12 (Fig. 3c) and beyond. The E_T values are inputs from experiment.

**Literature.** Larger E_T giving less transfer at fixed E_F is standard [C-001].

**Alternatives.** Energy-dependent B admixture [C-003] enhances RP↑ and suppresses AP↑, contributing to the measured contrast in the same direction (the RP↓-RP↑ difference at 0.89e12 goes from 0.38 to about 0.31, so most of it remains). A reviewer's simplified two-channel T-matrix reproduces the ordering (total AP at 1.1e12: about 0.4 for IX↓, 0.16 for IX↑) but not the figure's absolute values or high-density behaviour; the difference may lie in details of S5.

**Standard practice.** Include the optical coupling, or show it is negligible (P-15).

**Strongest reading.** The binding-energy difference is a sufficient qualitative reason for slower transfer from IX↑ at low density; it is not shown to be the whole of the measured contrast.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c; C-001; C-003
- **Would settle it:** Repeat the calculation with the IX-B coupling included and give the S5 equations and parameters.
- **Summary:** The binding-energy effect gives the right direction at low density, but optical admixture is left out and the model's own RP↑ stops being dominant near 2e12.

### E-07: Stronger attraction need not mean stronger AP

**Claim (verbatim).** "a stronger microscopic attraction does not necessarily lead to a stronger attractive polaron response" (p. 11; abstract)

**Internal evidence.** The general statement follows from E-05 and matches the direction of Fig. 2d.

**Literature.** Consistent with [C-001].

**Alternatives.** None affect the general statement.

**Standard practice.** Met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-001
- **Summary:** A standard property of polaron theory at E_F below the binding energy, and consistent with the data.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
