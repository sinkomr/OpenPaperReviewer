# Phase 3: Group B, Equilibrium model and energy balance

### B-02: Equilibrium model reproduces the unexcited data

**Check.** Blue lines track the blue symbols within about 1 mÅ in all four panels. d0 and Ttr are also adjusted; the parameters are stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Blue lines follow the pre-excitation data within about 1 mÅ.

### B-03: Absorbed energy from low-temperature expansion

**Claim (verbatim).** "We determine Qabs for each sample and fluence from the expansion at low T, where VFM remains at its residual value." (p. 3)

**Internal evidence.** No Qabs is printed. The low-T expansion read from Fig. 2 is 5.4 and 10.2 mÅ (bare, 3 and 10 mJ/cm²) but 1.9 and 2.3 mÅ (capped): a 3.3-fold fluence step gives only a 1.2-fold step in the capped film, which the text does not discuss.

**Literature.** None needed.

**Alternatives.** Different Pt absorption at 514 and 1028 nm could explain part of the capped-film ratio.

**Standard practice.** Report the calibrated values (P-3).

**Strongest reading.** The procedure is reasonable; its output cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** A table of Qabs, ∆T and δ for the four cases.
- **Summary:** The Qabs values are not given and the data repository does not resolve.

### B-04: Latent heat fitted to the data

**Claim (verbatim).** "We determine a single latent heat Qtr = 2.3 × 108 J m−3 for all datasets from the step-like increase of d(50 ps) near 355 K" (p. 3)

**Internal evidence.** Clausius–Clapeyron with the paper's numbers: Q = Ttr (∆V/V)/(∂Ttr/∂P) = 369 K × 9.7e-3 / (40e-9 K/Pa) = 8.9e7 J/m³. The value used is 2.6 times this. The step it is read from (Fig. 2b) is about 2 mÅ above the background slope, a small quantity read against curvature from two phases.

**Literature.** Cooke et al. quote the previously measured ∆S = 17 ± 3 J/(kg K) and find their specific-heat data agree with it [C-002]; with 9.93 g/cm³ and 368 K this is Q = 6.2e7 J/m³, 3.7 times smaller. Ref [36], by an overlapping author group, used 4.2 J/g, about 4.2e7 J/m³ [C-003].

**Alternatives.** Q_tr may be absorbing something else in the energy balance: an error in Qabs, in the heat capacity or in α near the transition. In that case it is an effective fit parameter and not a latent heat.

**Standard practice.** A fitted thermodynamic constant is compared with independent values (P-26).

**Strongest reading.** Within this model, a sink of about 2e8 J/m³ reproduces the step. That it is the latent heat is not shown. With Q = 6.2e7 J/m³ and the data held fixed, the midpoint estimate of the required ∆Ttr rises by about 20 K (bare) and 6 K (capped): (2.3e8 − 6.2e7) × 0.41 / C, with C = 3.5e6 and 1.09e7 J/(m³ K).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 1, p. 3; C-002; C-003
- **Would settle it:** A calorimetric or magnetometric latent heat for these films, and the model curves and ∆Ttr recomputed with it.
- **Summary:** Calorimetry and the paper's own Clapeyron inputs give a latent heat about 2.6–3.7 times smaller.

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
