# Phase 3: Group E: Magnetic-field dependence and damping

### E-01: 1/cos theta

**Check.** Figs. 3e,f use B/Bd and give no Bd values. The expectation is reasonable for an Ising magnet but the data were not seen.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Extended Data Fig. 7.
- **Summary:** The Bd values are only in Extended Data Fig. 7, not obtained.

### E-02: proportionality

**Check.** Deposited Fig. 4 data [C-012]: at wall resistivity 0.2-0.4 uOhm cm, bin means of -Im range from 0.027 to 0.102 uOhm cm between angles and field signs; near 1 uOhm cm they are 0.13-0.16. A rising correlation with a plateau is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-012
- **Would settle it:** Fit per branch with residuals.
- **Summary:** The two rise together, but branches differ by factors of about two to four, so proportionality is only approximate.

### E-03: fit quality

**Check.** The deposited model curves [C-012] rise to a plateau near 0.16-0.17 uOhm cm. They do not show the dip to about 0.11 for B>0 (attributed elsewhere to domain patterns) or the spread between branches. No residuals are given; curves in Fig. 4 are symmetrised sweeps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 8; C-012
- **Would settle it:** Overlay of fit on data with residuals.
- **Summary:** The two-parameter fit follows the average trend but not the B>0 dip or the branch spread.

### E-04: saturation mechanism

**Claim (verbatim).** "This observed saturation of Im ρxx in the red region of Fig. 3f and 4 follows readily from our theoretical model, where the EEF — but not Re ρDW xx nor the DW length — is enhanced by a suppression" (p. 7)

**Internal evidence.** The fit gives C3 = 89 T^-2, so C3 B^2 = 1 at 0.106 T and 1.5 at Bd about 0.131 T, while the fit is applied to the data all the way up to Bd. Eq. (15) sets Omega_mod = Omega_ext(1 - 4 gamma^2 B^2/Omega_ext^2), which for C3 = 4 gamma^2/Omega^2 becomes negative there, while Eq. (18) uses the first-order inverse. Eq. (19) carries a different coefficient (63/2), so C3 is a current-dependent mix.

**Literature.** No source needed.

**Alternatives.** Domain-pattern changes (invoked for the B>0 dip), a field-dependent wall resistivity or volume fraction also give a plateau.

**Standard practice.** A test independent of the fit, e.g. frequency dependence at several fields. (P-12, P-13)

**Strongest reading.** A field-dependent factor multiplying wall density can describe the data phenomenologically.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (15,18,19,22), p. 23; C-012
- **Would settle it:** Solve Eqs. (13,14) numerically in B and compare, with Omega_ext fixed independently.
- **Summary:** The explanation rests on a small-B expansion whose correction exceeds unity inside the fitted range, and on a fitted coefficient.

### E-05: damping value

**Claim (verbatim).** "We extract the Gilbert damping parameter α = 10-3 ∼ 10-4" (p. 8)

**Internal evidence.** For alpha much below 1, the linear term (18) gives C3 = 4 gamma^2/Omega_ext^2, free of alpha; alpha enters only through the weight of term (19), which also needs j, P, Ms, lambda and Omega_ext, none stated. Taking C3 = 89 T^-2 gives Omega_ext about 4e10 s^-1 (up to 1e11 if term (19) dominates). Linear response then gives |Im/Re| of the wall emf = omega/(alpha Omega_ext) = 3e-6 to 3e-5 at 17 Hz. Measured |Im|/wall resistivity is about 0.1, and the model's real part is one part of that resistivity. The two differ by 3 to 4 orders; consistency needs alpha Omega_ext about 1e3 s^-1 or less. The published caption of Extended Data Fig. 5 uses Omega_ext = 1 MHz for an illustrative calculation [C-011]; with alpha = 1e-3 that would give about the measured ratio, but it would imply C3 of order 1e11 T^-2, not 89. Deposited numerics use alpha = 0.1 [C-012].

**Literature.** Cited benchmarks are judged in E-06.

**Alternatives.** Nonlinear (depinned-tilt) dynamics could change the estimate; the paper does not invoke it for this fit.

**Standard practice.** Parameters and uncertainty stated. (P-2, P-12)

**Strongest reading.** No value of alpha is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 23, Eqs. (11,12,18,19); C-011; C-012
- **Would settle it:** Independent measurement of alpha (FMR) or a stated, consistent parameter set.
- **Summary:** C3 depends on alpha only weakly and through unstated Omega_ext and current terms; the implied parameters cannot give the measured signal size.

### E-06: damping benchmark

**Check.** [C-007] (abstract) treats rare-earth metal Gd; [C-008] (full text) treats Fe, Co, Ni, their alloys and 5d impurities. Neither addresses semimetallic magnets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; C-007; C-008
- **Would settle it:** A source giving damping in a magnetic semimetal.
- **Summary:** The cited works compute damping for Gd and for 3d transition metals and alloys, not semimetals.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
