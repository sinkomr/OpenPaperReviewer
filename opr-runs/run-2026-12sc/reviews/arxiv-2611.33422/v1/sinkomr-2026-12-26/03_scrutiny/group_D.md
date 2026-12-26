# Group D: Density-wave scattering model

"Re-implementation" below means my evaluation of Eqs. 6–8 with Table II and III on a 96³ grid (64³ and 128³ agree), at ω = −50 meV, with each of the eight Lorentzian-squared peaks normalized to unit weight (the choice that reproduces the Fig. 3d widths). No neighbour-zone weighting was added. The authors' code is not available.

### D-01: the model describes the features

**Claim (verbatim).** "We show that these features can be well described by a model where electrons couple to fluctuating density wave modulations with short-range coherence along a (π, π, π)-oriented wavevector." (Abstract)

**Internal evidence.** The comparison is by eye. Qualitatively, Fig. 3d and 3h share features with Fig. 3b and 3f: a 45° intensity period and common maxima at ΓX in BKBO, and intensity maxima along ΓX with width maxima along ΓM in BPBO. Magnitudes differ: BKBO widths 0.13–0.24 Å⁻¹ against 0.19–0.31 measured; BPBO 0.064–0.112 against 0.23–0.40, three to four times too narrow. In the re-implementation |Im Σ| around the contour varies by only 3% when γ = 1/a, while Re Σ varies with angle and reshapes the dispersion. The simulated BKBO intensity minima of Fig. 3d were not reproduced (contrast 0.92 against about 0.46), so the re-implementation may differ from the authors' code.

**Literature.** The model form follows work with correlation lengths of about ten lattice constants [C-011]; here it is one.

**Alternatives.** Zero coupling with a constant broadening gives the same sense of ΓX/ΓM width anisotropy from the bands alone, but a flat intensity. The paper shows no such comparison.

**Standard practice.** A null model, a goodness-of-fit measure and the parameter search (P-5, P-20).

**Strongest reading.** A density-wave simulation with hand-tuned Δ and Q reproduces the angular patterns qualitatively (Fig. 3). It is not shown to describe the magnitudes or to be needed for the width pattern.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d, 3f, 3h; Table III
- **Would settle it:** the authors' code, with Im Σ(φ) plotted separately from v(φ), and the same curves at Δ = 0.
- **Summary:** Fig. 3 shows a qualitative resemblance only; no null comparison, and BPBO widths miss by 3–4 times.

### D-02: the momentum distribution P(q)

**Claim (verbatim).** "P (q) is a 3D Lorentzian" (Methods)

**Internal evidence.** Eq. 8 is a squared Lorentzian with prefactor 1/(π²γ²). The normalized three-dimensional form is γ/π² times the same denominator, so the printed one is not normalized, and Table III gives Δ in eV^1/2, which fits neither an energy gap nor Eq. 6. With total weight normalized to one, the re-implemented widths are about ten times smaller than Fig. 3d. With unit weight per peak they match BKBO, but BPBO at Δ = 0.50 gives 0.20–0.29 Å⁻¹, not 0.064–0.112 (Δ near 0.35 comes close).

**Literature.** The cited precedents use a normalized distribution [C-011], [C-012].

**Alternatives.** A transcription error in Eq. 8 or Table III.

**Standard practice.** A normalized, dimensionally consistent definition (P-19).

**Strongest reading.** A short-range distribution peaked at the eight ±Q positions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 6–8; Table III
- **Would settle it:** the normalization and q-sum convention used in the code.
- **Summary:** Prefactor and units are inconsistent, and Table III does not reproduce the BPBO widths.

### D-03: Q = 0.667 for BKBO

**Claim (verbatim).** "good agreement between the simulations and the ARPES measurements is obtained for a scattering vector Q = 0.667(π, π, π)/a." (p. 4)

**Internal evidence.** Fig. 3c–d resembles Fig. 3a–b qualitatively. No other Q is shown and no measure of agreement or range is given. In the re-implementation Q from 0.45 to 1.0 all give a ΓX-to-ΓM width ratio near 1.5 to 2.2 for BKBO (measured 1.48; zero coupling 1.5 to 1.8), so the widths do not select Q; the intensity does depend on Q.

**Literature.** A competing preprint places the fluctuation at Q = 1 [C-013].

**Alternatives.** Other Q, or no density wave.

**Standard practice.** Agreement as a function of Q (P-20), with an uncertainty (P-3).

**Strongest reading.** Q = 0.667 is one tuned value that gives a resemblance (p. 4 says Δ and Q are tunable).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Table III
- **Would settle it:** a fit of Σ''(φ) with a goodness-of-fit curve against Q.
- **Summary:** A resemblance at this Q is shown; no search, error range or comparison with other Q.

### D-04: Q = 0.575 for BPBO

**Claim (verbatim).** "good agreement with the ARPES data is found when assuming a scattering wavevector oriented along the Q0 direction with Q = 0.575(π, π, π)/a." (p. 4)

**Internal evidence.** Fig. 3h has the phase of Fig. 3f (intensity maxima along ΓX, width maxima along ΓM), but widths are 0.064–0.112 Å⁻¹ against 0.23–0.40 and the 180° and 220° features are absent. In the re-implementation the BPBO width ratio ΓX/ΓM does depend on Q (1.03 at 0.45, 0.86 at 0.575, 0.66 at 0.667, 0.42 at 1.0; measured 0.79), but zero coupling gives 0.69. Three decimals are quoted with no range.

**Literature.** As D-03.

**Alternatives.** Velocity alone gives the width anisotropy, though not the intensity modulation.

**Standard practice.** As D-03 (P-3, P-20).

**Strongest reading.** The simulation at this Q has the angular phase of the BPBO data, not its magnitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, 3h; Table III
- **Would settle it:** as D-03.
- **Summary:** Angular phase agrees; widths are 3–4 times too small and Q is not shown to be preferred.

### D-05: neighbour sheets give the positive correlation

**Check.** Fig. 3d shows common maxima at 0°, 90° and 180°. No simulation without the neighbouring sheets is shown, the weighting factor is not stated (P-14), and my evaluation did not reproduce the Fig. 3d pattern closely enough to test the attribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The simulation shows the feature; the weight used is not stated.

### D-06: hot spots arise from density-wave scattering

**Claim (verbatim).** "the anticorrelated hot spot regions are also reproduced by the model, where they arise from scattering electrons on the Fermi surface by the density wave Q vector." (p. 4)

**Internal evidence.** Fig. 3d, h show anticorrelated regions; the self-energy is not shown. In the re-implementation the intensity is flat at Δ = 0 and modulated at the listed Δ and Q, so in the model the intensity modulation does come from the coupling. But |Im Σ| on the contour is nearly constant (0.34–0.35 eV BKBO, 0.61–0.63 eV BPBO), as expected for a coherence length of one lattice constant; the angle dependence enters through Re Σ (about −0.36 to −0.30 eV BKBO, −1.7 to −1.5 eV BPBO), which reshapes the dispersion.

**Literature.** none needed.

**Alternatives.** Velocity anisotropy already gives the width pattern.

**Standard practice.** Plot Σ(φ) (P-5).

**Strongest reading.** The coupling produces the model's intensity modulation; an angle-dependent scattering by Q is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 6–8; Tables II, III
- **Would settle it:** Im Σ(φ) from the authors' code.
- **Summary:** The coupling shapes the model intensity, but an independent evaluation gives an almost isotropic scattering rate.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
