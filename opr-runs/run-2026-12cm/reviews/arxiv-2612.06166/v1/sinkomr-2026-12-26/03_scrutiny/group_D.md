# Phase 3: Group D, Electronic response and interpretation

### D-01: Calculated response anisotropy

**Claim (verbatim).** "It is strongly anisotropic at both temperatures and evolves nonuniformly with momentum across the Lifshitz transition (Fig. 5(a-b))." (Sec. III, p. 5)

**Internal evidence.** Fig. 5 shows elongation along qx and temperature changes that differ along X-S and Gamma-X. The colour scales of (a) and (b) differ, which exaggerates or hides differences to the eye.

**Literature.** Consistent with pockets lying along Gamma-X [C-001].

**Alternatives.** Smearing and k-mesh effects shape the sharp 17 K features.

**Standard practice.** Common colour scale; convergence test (P-10).

**Strongest reading.** As claimed, for this calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** The plotted calculation shows this; its normalization is addressed in A-04.

### D-02: Lifshitz attribution

**Claim (verbatim).** "We attribute this behavior to the temperature-induced Lifshitz transition around 160K" (Abstract)

**Internal evidence.** Data exist only at 17 and 297 K. The shift of mu is put into the calculation, and |g|^2 at each temperature is obtained by dividing by that calculation. Thermal Fermi broadening, mu shift, fit noise and subtraction error all change between these points. No calculation separates them (for example 297 K smearing at mu = 0).

**Literature.** The authors' reply is that the reported transition lies between the two temperatures (Sec. III). Ref. [19] supports that a transition exists near 160 K [C-001], not that it causes these linewidth changes; it also reports all hole pockets vanishing, which the model does not reproduce (A-06).

**Alternatives.** Listed above; none excluded.

**Standard practice.** Temperatures bracketing 160 K with several points, and a model decomposition (P-7, P-12).

**Strongest reading.** The modelled response changes between the temperatures, so a Fermi-surface contribution is plausible.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-5, two temperatures only; C-001
- **Would settle it:** Linewidths at several temperatures across 160 K, and calculations varying mu and smearing separately.
- **Summary:** Two temperatures and an imposed chemical-potential shift cannot isolate the transition as the cause.

### D-03: Reduced response at 297 K

**Claim (verbatim).** "resulting in a drastically reduced density of states near Fermi surface and overall electronic response" (Sec. III, p. 4)

**Internal evidence.** On Gamma-X, -Im chi is roughly half at 297 K. On X-S, between about 0.3 and 0.6 of the segment, it is higher at 297 K. No density of states is plotted.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Plot the DOS (P-14).

**Strongest reading.** Reduced response over much of Gamma-X.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-d
- **Would settle it:** DOS at both chemical potentials.
- **Summary:** Response falls on Gamma-X but rises on part of X-S; no density of states is shown.

### D-04: Zone-boundary EPC

**Claim (verbatim).** "the comparable linewidths observed along X–S–Y and X–Γ–Y, despite the more limited electronic phase space along X–S–Y, require substantially larger EPC matrix elements near the zone boundary" (Sec. III, p. 5)

**Internal evidence.** The arithmetic follows from Eq. (3). But the premise that the widths are all electronic is not shown (B-06).

**Literature.** Resolution scale 1.3-1.7 meV [C-002].

**Alternatives.** A common instrumental or disorder floor would give comparable widths everywhere.

**Standard practice.** Background subtraction (P-19).

**Strongest reading.** Conditional on the widths, |g|^2 must be larger where chi is small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 5d; C-002
- **Would settle it:** As B-06.
- **Summary:** It follows only if the comparable widths are electronic and resolved.

### D-05: Explanation of sign change

**Claim (verbatim).** "This momentum-selective redistribution provides a natural explanation for why the temperature dependence is particularly pronounced near the zone boundary and why its sign differs between X–S and S–Y." (Sec. III, p. 6)

**Internal evidence.** The X-S sign change at the middle point tracks the calculated drop of chi at 17 K, which is a property of the divisor. Changes on Gamma-X LM1 (up to 107x) and Gamma-Y TM3 (73x) exceed any on the boundary (up to 31x). On S-Y the chi curves cross, yet |g|^2 is higher at 297 K at all three points.

**Literature.** None.

**Alternatives.** Scatter in sub-resolution widths.

**Standard practice.** Predict Gamma(T) from a model and compare (P-7).

**Strongest reading.** chi changes differently at different q.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, 5d
- **Would settle it:** A forward prediction of linewidth ratios with fixed matrix elements.
- **Summary:** No quantitative link is made, and the largest changes are not confined to the boundary.

### D-06: Weyl carrier robustness

**Claim (verbatim).** "the Weyl carriers remain robust along some directions but are markedly more vulnerable to phonon-mediated decoherence along others" (Sec. III, p. 6)

**Internal evidence.** No Weyl node is located, no electron self-energy or lifetime computed, and |g|^2 is averaged over all electronic states.

**Literature.** No reference supports it.

**Alternatives.** Not applicable.

**Standard practice.** Electron linewidths of Weyl states, measured or calculated (P-12).

**Strongest reading.** Phonon coupling is direction dependent, within the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** k-resolved electron-phonon scattering rates at the Weyl points.
- **Summary:** Nothing measured or calculated concerns Weyl states, their lifetimes or decoherence.

### D-07: Probe of topology

**Claim (verbatim).** "establish mode-resolved EPC measurements as a sensitive probe of Fermi-surface topology" (Abstract)

**Internal evidence.** mu(T), and with it the topology change, is taken from ref. [19] and built into chi. No Fermi-surface property is inferred from the phonon data and checked. No control without a transition is measured.

**Literature.** Phonon anomalies can reflect Fermi-surface geometry in general; that is not shown here.

**Alternatives.** Same data with another mu would give other |g|^2, not a contradiction.

**Standard practice.** A blind inversion or an observable in the raw linewidths that changes at the transition (P-12).

**Strongest reading.** The method could be tested as a probe in future work.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II (mu taken from [19]); Figs. 3-5
- **Would settle it:** A linewidth signature that changes sharply across 160 K and is absent in a reference compound.
- **Summary:** The Fermi-surface change is an input of the analysis, so the analysis cannot demonstrate detection of it.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: 
- Registry changes made in this phase: none
