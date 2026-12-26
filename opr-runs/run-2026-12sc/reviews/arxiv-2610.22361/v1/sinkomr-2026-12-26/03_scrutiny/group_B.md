# Phase 3: Group B, Specific heat and gap magnitudes

### B-01: Deviation from a single isotropic gap

**Claim (verbatim).** "Subtracting the lattice contribution from the 0 T data (teal curve, see SM for more details) isolates the electronic specific heat, which exhibits clear low-temperature deviations from an isotropic single-gap BCS description" (p. 2; Fig. 1(a) inset)

**Internal evidence.** The dashed curve sits about 6% below the data in the inset. Recalculating the published two-gap model and fitting a single isotropic gap to it between 0.8 and 5.8 K gives an rms difference in C/T of 5.7% with no residual term and 1.9% (∆ = 11.9 K, residual 0.94) with a free one. The dashed curve matches a 12.1 K gap with the residual held at 0.75.

**Literature.** α-model practice [C-016].

**Alternatives.** Residual term; lattice subtraction (the lattice is about 70% of C at T² = 2 K²).

**Standard practice.** State the residual used and show residuals of both fits (P-8).

**Strongest reading.** A smaller but probably resolvable departure from one isotropic gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a); paper: Table S1
- **Would settle it:** Both fits with a free residual, with residual plots and data uncertainties.
- **Summary:** The deviation exists but is much smaller if the single-gap fit is given the same free residual term.

### B-02: Two-gap model describes the specific heat

**Check.** With Table S1 and Eq. (14) the model gives C/T = 6.5, 8.9 and 14.4 mJ K-2 mol-1 at T² = 1.5, 2 and 3 K², matching the inset data. It is a standard two-band α-model [C-016].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a); C-016
- **Summary:** The curve follows the data, and recomputing the model from Table S1 reproduces it.

### B-03: Two gap magnitudes of 13 and 8 K

**Claim (verbatim).** "yielding a dominant gap ∆e /kB = (13.0±0.1) K and a smaller gap ∆h /kB = (8.1±0.2) K" (p. 2; abstract; Fig. 1(a); Table S1)

**Internal evidence.** The fit is good (B-02). The values are those of one model: isotropic gaps with BCS temperature dependence, an empirical T-dependent Debye term and a residual γres. ±0.1 K reflects the fit only; lattice and model choices are not propagated. 13.0 K and 8.1 K are 2.18 and 1.36 kBTc, one above and one below 1.76, as a two-band solution should be.

**Literature.** Field-angle-resolved heat capacity [C-002], µSR [C-003], [C-004] and photoemission [C-005] (abstract) describe an anisotropic gap, with µSR maxima near 9 K and minima near 4 K.

**Alternatives.** A continuous spread of gap values on one or several sheets gives a heat capacity close to that of two gaps.

**Standard practice.** A comparison with an anisotropic-gap model under equal freedom (P-8), and uncertainties including the lattice term.

**Strongest reading.** The data require a spread of gap values; two isotropic gaps near 13 and 8 K are one adequate description.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; C-002; C-003; C-004
- **Would settle it:** Fit anisotropic single-gap and two-gap models with the same residual and lattice freedom, to data extending below 0.8 K.
- **Summary:** A two-gap isotropic fit yields these values, but an anisotropic single gap, favoured by earlier work, is not tested.

### B-04: Sum rule and thermodynamic consistency

**Claim (verbatim).** "the extracted weights satisfy (ae + ah )γn + γres ≈ γn , confirming entropy conservation and full thermodynamic consistency with the normal-state Sommerfeld coefficient extracted at 7 T." (SM, specific heat analysis)

**Internal evidence.** (0.83 + 0.18)(28.1) + 0.75 = 29.1 mJ K-2 mol-1, 3.6% above γn, about three times its quoted uncertainty. Entropy conservation is tested by integrating C/T to Tc.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Integrate the measured entropies (P-6).

**Strongest reading.** Approximate agreement, to about 4%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Entropy integral of the 0 T and 7 T data to Tc.
- **Summary:** The left side is 29.1 against 28.1 ± 0.3, and a weight sum is not an entropy-balance test.

### B-05: Why earlier studies saw smaller second gaps

**Claim (verbatim).** "prior studies typically characterized the order parameter using an anisotropic single-band model, and because the modest gap ratio (∆e /∆h ≈ 1.6) produces subtle thermodynamic inflection points that are easily obscured without high-resolution low-temperature data." (p. 2)

**Internal evidence.** No re-analysis of earlier data or of these data with an anisotropic model is given.

**Literature.** Kittaka et al. measured heat capacity to 90 mK [C-002]; Fig. 1(a) starts near 0.77 K. µSR fits compare isotropic and anisotropic gaps explicitly [C-003].

**Alternatives.** Sample differences; method-dependent definitions of a minimum gap.

**Standard practice.** Show that an anisotropic model fails on these data.

**Strongest reading.** A possible explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** The same two models fitted to these and to published low-temperature data.
- **Summary:** No analysis shows this, and earlier heat capacity reached far lower temperature than Fig. 1(a).

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
