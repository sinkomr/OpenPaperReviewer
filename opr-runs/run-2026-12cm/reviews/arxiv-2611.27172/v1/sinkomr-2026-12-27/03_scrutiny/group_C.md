# Group C: Model

### C-01: model reproduces the temporal decay

**Claim (verbatim).** "the model quantitatively reproduces both the experimentally observed temporal decay of vorticity [Fig. 3(a)]" (p. 5)

**Internal evidence.** The dashed lines in Fig. 3(a) are t^-0.8 power laws, each with its own level (they differ by about 2, not the 4.2 of Eq. 7). Evaluating Eq. 7 as printed, with H = 0.40, nu = 7.4e-6 m^2/s, sigma = 2.2 um and d = 0.125 sigma:
- K = 3 pi nu sigma H(3-4H) Gamma(0.7)/(pi^1.5 (4 nu)^0.8) = 8.4e-8 (SI).
- At 1.6 sigma, t = 0.93 s: omega = K d/(t^0.8 r^2.4) = 0.30 s^-1; measured 0.0107 (28 times smaller).
- At 2.9 sigma, t = 0.93 s: 0.072; measured 0.0055 (13 times smaller).
- With nu = 1e-6 the model is still 19 and 9 times too large.
The leading term is set by the fBM velocity at delays of order r^2/nu ~ microseconds before t, far below the measured 0.05 s. The same integral's quasi-steady part, (3 sigma H d)/(4 r^2 t), is 0.016 s^-1 at t = 0.93 s, about 5 % of the leading term.

**Literature.** fBM covariance as in [C-009].

**Alternatives.** A slow power law near t^-1 also follows from kinematics (B-08, B-02) without the model.

**Standard practice.** A quantitative claim needs absolute values from independently fixed parameters (P-12).

**Strongest reading.** A t^-2H line with H = 0.4 and free level follows the data roughly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 6-7, p. 5, Fig. 3(a)
- **Would settle it:** Plot Eq. 7 with all constants fixed over the data; agreement within errors at both radii would support it.
- **Summary:** Exponent only; Eq. 7 as printed gives 13 to 33 times the measured values.

### C-03: model reproduces the spatial decay

**Claim (verbatim).** "and its spatial decay with r (see Supplemental Fig. S4 [21])" (p. 5)

**Internal evidence.** Eq. 7 gives omega ~ r^-(4-4H) = r^-2.4, so the 1.6 sigma to 2.9 sigma ratio should be (2.9/1.6)^2.4 = 4.2. Fig. 3(a) gives 1.9-2.2 at all ten lags (exponent 1.1-1.35); the slopes in Fig. 3(b) give 2.4 (exponent 1.5).
Fig. S4 was not supplied. The text also says the fitted nu depends on r, which lets the level be adjusted radius by radius.

**Literature.** None needed.

**Alternatives.** Binning (0.41 sigma), near-field effects or the averaging of vorticity magnitudes (p. 8, biased upward where the signal is small) could flatten the measured profile; the paper does not argue this. Fig. S4 might show agreement at larger r, but not at the two radii plotted.

**Standard practice.** P-7, P-12.

**Strongest reading.** None for these two radii.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 7, Fig. 3(a), Fig. 3(b)
- **Would settle it:** Fig. S4 with a single nu and level for all r.
- **Summary:** The two plotted radii differ by 2, not the 4.2 that r^-2.4 requires.

### C-02: long-time asymptote of Eq. 5

**Check.** Re-derived: the integral of tau^(2H-1) G0 over tau is r^(4H-3) Gamma(3/2-2H)/((4 nu)^(2H) pi^(3/2)); its radial derivative gives Eq. 6. The neglected term is about 5 % at t = 0.93 s, r = 1.6 sigma. The result extrapolates fBM to microseconds (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 4-7
- **Summary:** Eq. 6 follows from Eq. 5.

### C-04: H = 0.43 from the MSD

**Claim (verbatim).** "The short-time MSD measured from our experiments yields H = 0.43 ± 0.02 (Supplemental Fig. S5 [21]), consistent with H = 0.40 within experimental uncertainty." (p. 5)

**Internal evidence.** The MSD is in Fig. S5, not supplied. 0.43 +/- 0.02 and 0.40 differ by 1.5 of the quoted uncertainty.

**Literature.** A static position error gives apparent subdiffusion in a viscous fluid [C-001].

**Alternatives.** Localization error, or short-to-long-time crossover at Phi = 0.12. No error analysis is reported.

**Standard practice.** MSD with static and dynamic errors quantified (P-9).

**Strongest reading.** Not judgeable.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Fig. S5 and the MSD of immobilized particles under the same imaging settings.
- **Summary:** The MSD is not shown and no localization-error correction is described.

### C-05: fitted effective viscosity

**Claim (verbatim).** "The effective ν, determined from fitting Eq. 7, is found to be r-dependent, but saturates at ν ∼ 7.4 × 10−6 m2 /s, consistent with expectations" (p. 5)

**Internal evidence.** The paper's own estimate is nu ~ 1e-6 m^2/s (p. 7), 7.4 times smaller. A solvent viscosity cannot depend on distance from a source. In Eq. 7 the level goes as nu^(1-2H) = nu^0.2, so a fit of nu magnifies any level error to the fifth power. At the two radii of Fig. 3, nu = 7.4e-6 does not reproduce the data (C-01).

**Literature.** None needed.

**Alternatives.** The r dependence absorbs the mismatch of the spatial law (C-03).

**Standard practice.** P-2, P-12.

**Strongest reading.** A fitting parameter, not a viscosity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 7, Eq. 7
- **Would settle it:** Fig. S6 with the fit function and data.
- **Summary:** 7.4 times the paper's own estimate, r-dependent, and very weakly constrained by Eq. 7.

### C-06: isolated colloids are anti-persistent

**Claim (verbatim).** "Anti-persistent Brownian motion (H < 1/2) is well established for isolated colloidal particles, arising from hydrodynamic memory associated with momentum diffusion in the solvent" (pp. 5-6)

**Internal evidence.** Asserted by citation.

**Literature.** [C-004] measures anticorrelated thermal force and, in a trap, a negative position autocorrelation; it reports persistent correlations, not free-particle subdiffusion. [C-005] finds that hydrodynamic memory delays the ballistic-to-diffusive transition, which is persistence of velocity. [C-006] contrasts negative Brownian-dynamics tails with the hydrodynamic ones. [C-007] gets negative regimes from an added exponential kernel.

**Alternatives.** The free-particle velocity autocorrelation has a positive t^-3/2 tail, so H_eff >= 1/2 at short times.

**Standard practice.** Citation must match the quantity (P-4).

**Strongest reading.** Hydrodynamic memory makes the thermal force colored and anticorrelated; it does not make a free particle subdiffusive.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; C-005; C-006
- **Would settle it:** A source showing subdiffusion of an untrapped sphere in a Newtonian fluid from hydrodynamic memory.
- **Summary:** The cited mechanism gives positive velocity correlations for a free particle.

### C-07: anti-persistent hydrodynamic memory is classic

**Claim (verbatim).** "For H < 1/2, corresponding to anti-persistent hydrodynamic memory, a classic feature of hydrodynamically correlated motion in complex fluids" (p. 4)

**Internal evidence.** Asserted by citation.

**Literature.** [C-004] does not report it for free particles; [C-006] is a simulation without hydrodynamics; [C-007] attributes negative regimes to an extra exponential kernel.

**Alternatives.** Subdiffusion in crowded or viscoelastic fluids comes from excluded volume or elasticity.

**Standard practice.** P-4.

**Strongest reading.** Anticorrelated motion occurs in dense or viscoelastic fluids; the cited works do not tie it to hydrodynamic memory.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; C-006; C-007
- **Would settle it:** A source tying H < 1/2 to hydrodynamic interactions in a Newtonian suspension.
- **Summary:** The three cited works do not show hydrodynamic anti-persistence.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: abstract-level model claim merged into C-01 (temporal) and C-03 (spatial), split from one sentence
