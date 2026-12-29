# Phase 3: Group C: Excitation conditions

### C-01: Near-edge pumping lowers density

**Check.** Photon budget: 6.2 uJ/cm^2 / 4.97e-19 J = 1.25e13 cm^-2; with 25% reflection (assumed) over 2 um this is 4.7e16 cm^-3, matching the stated 4.6e16.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c
- **Summary:** Ellipsometry penetration depths differ greatly and the photon budget reproduces the stated density.

### C-02: Well below Mott transition

**Claim (verbatim).** "The maximum pump fluence used here remains well below the Mott-transition regime." (p. 8-9)

**Internal evidence.** Fig. 4e draws a temperature-independent line near 7-8e18 cm^-3. Scaling 4.6e16 at 6.2 uJ/cm^2 linearly gives about 3.9e17 cm^-3 at 52.4 uJ/cm^2.

**Literature.** A 1s-2p resonance can survive above the Mott density (bulk Si) [C-006], so seeing it at every fluence (Fig. 3) does not by itself place the densities well below the transition.

**Alternatives.** Estimates (assumptions: isotropic hydrogen, E_b 3.1 meV, static screening, bound state lost at kappa a = 1.19, 3 K). The gas is degenerate at these densities and temperature, so the screening length is computed with Fermi-Dirac statistics for masses 0.8 and 4.3 m0 [C-003]: about 1e18 cm^-3 for permittivity 111 (a = 2.1 nm) and 3e16 for permittivity 50 (a = 4.6 nm). A criterion n^(1/3) a = 0.25 gives 1.7e18 and 1.6e17. The highest density, about 3.9e17, lies between these values. Static screening by all carriers tends to give low estimates, and the free-carrier share falls as excitons form.

**Standard practice.** The criterion and inputs are normally stated (P-12).

**Strongest reading.** The fluences lie below the paper's estimate; whether that is 'well below' depends on unstated inputs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4e; C-006
- **Would settle it:** State the criterion and compute it for the carrier temperature and permittivity; show linewidth and binding energy against fluence.
- **Summary:** No Mott density, criterion or screening temperature is given; estimates with plausible inputs range from below to a few times above the densities used.

### C-03: Fluence and density

**Claim (verbatim).** "The incident pump fluence was adjusted as 6.2 μ𝐽 ⋅ 𝑐𝑚−2 , and the corresponding spatially averaged photocarrier density was approximately 4.6×1016 𝑐𝑚−3" (p. 5)

**Internal evidence.** Initial rho_eh: 5.0 (Fig. 2d, 6.2 uJ/cm^2 by the text) and 5.4 (Fig. 3a, 9.4), ratio 1.08 against a fluence ratio of 1.52. Peak rho_X is 2.7 in both. The Fig. 3b slope (about 0.62e16 per uJ/cm^2) predicts 3.9 at 6.2.

**Literature.** No outside source is needed.

**Alternatives.** A nonlinear density-fluence relation or a mislabelled fluence would each explain it; the paper says neither. The temperature series does not state its fluence.

**Standard practice.** Fluence calibration uncertainty should be given (P-2).

**Strongest reading.** The absorbed-density estimate agrees with the photon budget; the fluence-to-signal scaling between figures does not agree to better than about 30%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3a, 3b
- **Would settle it:** Confirm the fluence of Figs. 2 and 4 and plot them on Fig. 3b.
- **Summary:** The densities plotted at 6.2 and 9.4 uJ/cm^2 are nearly equal, so fluence labels or density scaling need checking.

### C-04: Density proportional to fluence

**Claim (verbatim).** "The initial 𝜌𝑒ℎ is proportional to pump fluence (Fig. 3b)." (p. 9)

**Internal evidence.** Fig. 3b: 5.6, 11.3, 23.5, 33.5 at 9.4, 21.5, 35.2, 52.4; per unit fluence 0.60, 0.53, 0.67, 0.64.

**Literature.** None needed.

**Alternatives.** Fluence uncertainty could account for it.

**Standard practice.** No error bars are shown.

**Strongest reading.** Approximately proportional.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Error bars and a fit statistic for Fig. 3b.
- **Summary:** Points deviate from the line through the origin by up to about 20%.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
