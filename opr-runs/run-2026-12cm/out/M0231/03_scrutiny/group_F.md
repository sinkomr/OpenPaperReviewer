# Group F: Time-resolved PL and mechanism

### F-01: Only the slow lifetime follows the illumination

**Claim (verbatim).** "τ₂ follows the CW modulation, whereas τ₁ does not." (Fig. 6 caption, p. 15; §2.6, p. 14)

**Internal evidence.** In the expanded view of Fig. 6D (600 dpi), τ1 steps up when the LED goes off and down when it goes on, in step with τ2. Its levels are labelled 1.66 and 1.77 ns (about 6%) against 9.5 and 11.9 ns for τ2 (about 22%). Fig. 6E assigns 33% of τ1 variance to short-term illumination features. So τ1 is modulated, more weakly.

**Literature.** None needed.

**Alternatives.** Parameter correlation in a biexponential-plus-offset fit: a change of offset or amplitude shifts both lifetimes.

**Standard practice.** P-10: no uncertainties or correlations of the fitted parameters are given.

**Strongest reading.** τ2 changes more than τ1 under background illumination.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6D expanded view; Fig. 6E
- **Would settle it:** Fit parameters with uncertainties and correlation matrix, per illumination state.
- **Summary:** Fig. 6D shows τ1 stepping with the LED as well.

### F-02: Modulation is not the direct effect of added carriers

**Claim (verbatim).** "its change cannot be attributed to a direct shift in the recombination rate under added excitation" (§2.6, p. 14)

**Internal evidence.** Two arguments are given. (1) The offset C is small and changes little: in Fig. 6C, C = 0.0091 is about an eighth of the total peak (~0.07), which is the paper's comparison, but about half of the τ2 amplitude (~0.02), and Fig. 6E attributes 53% of the variance of C to the illumination features; its size of change is not shown. (2) τ2 keeps evolving after transitions: Fig. 6D shows a slow tail, but the larger part of each step occurs at the switch, within the 60 s scan. The slow tail supports an additional slow process; it does not exclude a direct one for the step. LED intensity at this setup and pump fluence are not given.

**Literature.** Lifetime changes under added continuous light can follow from trap filling (reviewer knowledge, not verified here).

**Alternatives.** CW-induced trap filling; CW PL adding to the gated background and biasing the fit.

**Standard practice.** P-10.

**Strongest reading.** A slow component of τ2 change exists beyond the immediate step.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6C, 6D
- **Would settle it:** CW-intensity series with background-subtracted gates and stated fluences.
- **Summary:** Most of the step in τ2 is immediate at the resolution of the scan, and the offset argument is not quantitative.

### F-03: Defect-mediated mechanism

**Claim (verbatim).** "Instead, the behavior points to a defect-mediated process." (§2.6, p. 14)

**Internal evidence.** The inference rests on τ1 being unaffected (F-01) and on the change not being a direct carrier effect (F-02). No spectral, temperature or intensity dependence, and no independent defect probe, is shown. The TRPL experiment has no methods section.

**Literature.** The paper's ref 30 concerns defects under light (not opened); long-lived trapped charge affects perovskite TRPL [C-006].

**Alternatives.** Trapped-charge accumulation without defect creation, photodoping, CW background.

**Standard practice.** P-10.

**Strongest reading.** Defect or trap states are a plausible cause of the lifetime changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.6
- **Would settle it:** Intensity- and temperature-dependent TRPL with background illumination, fitted with a rate-equation model.
- **Summary:** The two arguments for it fail; no defect-specific measurement is made.

### F-04: Coupling across timescales in lifetimes

**Claim (verbatim).** "the multiplicative coupling across timescales found for the PL intensity is already present in the excited-state kinetics" (§2.6, p. 14)

**Internal evidence.** Fig. 6F shows quadratic ridge weights for τ2 between 10 s and ~2500 s, mostly a band beside the empty diagonal. No hold-out error for this fit is given and it is not compared with a linear fit. The pattern differs from Fig. 3F.

**Literature.** None needed.

**Alternatives.** Ridge weights on highly correlated neighbouring features form such structures regardless of physics.

**Standard practice.** P-2.

**Strongest reading.** A quadratic model of τ2 assigns weight to feature products.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6F
- **Would settle it:** Show hold-out improvement of quadratic over linear for τ2.
- **Summary:** A weight map without out-of-sample skill or significance does not establish coupling.

## Group F summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
