# Group D: Anisotropy map

### D-01: Isotropy at small amplitude

**Check.** Markers at A = 0–0.2 µm are blue across Π; colour reading limits precision to about ±0.1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** The lowest rows of Fig. 4(a) are at the bottom of the colour scale.

### D-02: Elongation at low Π

**Check.** Fig. 4(a) and 2(g) show the rise from 1 to above 2 at low θY.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Fig. 2(g)
- **Summary:** The low-Π column changes from the bottom to the top of the colour scale with A.

### D-03: Near circular at high Π

**Check.** At Π ≈ 80–100 mN/m, αR at the top row is about 1.1–1.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** High-Π markers at A = 4.2 µm are near the low end of the scale.

### D-04: Π and A govern anisotropy

**Claim (verbatim).** "corroborates that the droplet footprint anisotropy αR is governed primarily by the interplay between intrinsic wettability (Π) and wrinkling amplitude (A), rather than by fluid-specific physicochemical properties." (Sec. III B, p. 6)

**Internal evidence.** Symbols of the three fluid families overlap in Fig. 4(a); the fit has RMSE 0.11, close to the stated ±0.1.

**Literature.** Earlier work found anisotropy set mainly by the roughness aspect ratio [C-002].

**Alternatives.** θY alone orders Fig. 2(f) as well as Π might; A was varied while d ranged 28–40 µm, so A/d is not isolated.

**Standard practice.** P-6: no comparison of predictors.

**Strongest reading.** Fluid chemistry is secondary to wettability and topography in this set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. 2(f); C-002
- **Would settle it:** Residuals of the fit by fluid family, and a comparison of Π with θY alone as predictor.
- **Summary:** Wettability and amplitude explain the main trend; Π against θY as the variable, and residual fluid effects, are not tested.

### D-05: The fitted map equation

**Claim (verbatim).** "The footprint anisotropy αR is described as: αR (Π, A) = 1 + αR,min + (αR,max − αR,min ) · σ" (Sec. III B, Eq. 3, p. 6)

**Internal evidence.** The printed form is 1 + αmin + (αmax − αmin)σ((Π − Πc)/W), σ(x) = 1/(1 − e^−x), Π = 1 − cos θY, with p = [−50, 27.02, −2.54, 1.05, 2.23, 20.68].

**Literature.** No external source applies.

**Alternatives.** Evaluated with Π in mN/m it gives 3.35 at A = 0, Π = 0 and 8.1 at A = 2.1 µm, Π = 0, and diverges where Π = Πc. The form αmin + (αmax − αmin)/(1 + e^−(Πc − Π)/W) reproduces the plotted isolines: 1.81 at A = 3.4 µm, Π = 0 (1.8 isoline) and 1.89 at A = 4.2 µm. So the figure appears to come from a different expression from the one printed: the leading 1, the sign in σ, the sign of the argument and the definition of Π all differ.

**Standard practice.** Fit functions must be stated as used (P-7).

**Strongest reading.** Fig. 4(b) is a smooth empirical fit that the listed parameters reproduce in a corrected logistic form; this is a misprint to correct, after which the map stands as far as D-06 allows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 4(b)
- **Would settle it:** Printing the function actually fitted, and its code.
- **Summary:** Eq. 3 as printed, with its parameters, gives 3.35 on a flat surface at Π = 0, diverges at Π = Πc and does not give Fig. 4(b); a corrected logistic form does.

### D-06: The anisotropy map

**Claim (verbatim).** "We construct a map of droplet footprint anisotropy αR as a function of capillary energy density Π and wrinkling amplitude A (at constant periodicity 32±4 µm)." (Sec. IV, p. 8)

**Internal evidence.** Fig. 4(b) is a fit to the points of Fig. 4(a), RMSE 0.11.

**Literature.** No external source applies.

**Alternatives.** The reconstructed fit (D-05) gives αR = 1.15 at A = 0, Π = 0 and 1.05 as a floor at large Π, although planar surfaces are isotropic (B-06). At A = 4.2 µm, Π = 0 it gives 1.89, while the data there reach about 2.2. Fig. 4 stops at A = 4.2 µm, so the r = 1.19 surface is absent.

**Authors' best reply.** RMSE = 0.11 is stated (Sec. III B), and 1.15 is still inside the 'near-circular' regime, so the three regimes survive. The map therefore stands in a narrower form, which for a headline claim is Major under the rubric.

**Standard practice.** P-3 and P-7: no parameter uncertainties, no residual map, no statement of which points were fitted.

**Strongest reading.** An approximate guide to αR for this PDMS system, d ≈ 32 µm, A ≤ 4.2 µm, with errors of roughly 0.1–0.3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b), Eq. 3
- **Would settle it:** A fit constrained to αR = 1 at A = 0, with residuals and a validity range.
- **Summary:** The map follows the broad trend but predicts αR ≈ 1.15 on a flat surface and stops near 1.9 where data reach 2.2.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
