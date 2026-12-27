# Scrutiny: group C, Electronic structure (ARPES)

### C-01: Dirac fermions near E_F

**Claim (verbatim).** "we observe two Dirac points near EF along Г̅𝑀 ̅ and Г̅𝐾 ̅ (red circles in Fig. 3(c))" (Sec. II.B, p. 5; Fig. 3c,d)

**Internal evidence.** Fig. 3d shows steep intensity below E_F; the dashed lines continue above E_F, where no data are shown, and red dots mark the crossings at about −18 and −30 meV with a 15 meV resolution. No EDC/MDC fit, velocity, gap limit or Fermi-divided spectrum is given for these cuts. The red circles of Fig. 3c are on the DFT panel.

**Literature.** McGuire et al. found their ARPES and DFT agreement only marginal and placed a nodal ring well below E_F in their calculation [C-003]; this concerns a calculation that need not share these features.

**Alternatives.** A steep band bending or a gapped crossing (the paper's own Fig. 5b lists gapped nodes) gives the same intensity.

**Standard practice.** MDC fits of both branches, above-E_F data as used for Fig. 3f, gap bound, photon-energy dependence. (P-7)

**Strongest reading.** Steeply dispersing states reach E_F, consistent with DFT Dirac crossings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; C-003
- **Would settle it:** Fermi-divided high-temperature or time-resolved spectra showing both branches above the crossing.
- **Summary:** Steep bands are seen; the crossing and upper cone are drawn, not measured.

### C-02: Flat band at E_F

**Claim (verbatim).** "Exceptionally sharp flat bands appear precisely at EF in cuts #3-#6 (Fig. 3(e))." (Sec. II.B, p. 5; Fig. 3e,f)

**Internal evidence.** Fig. 3e shows narrow flat features near E_F. The peak positions in Fig. 3f put the flat part at about −11 ± 3 meV (read). The offset matters for the model and for γ.

**Literature.** Not needed.

**Alternatives.** Fermi-edge cutoff can sharpen the apparent width of a band just below E_F.

**Standard practice.** State E_VHS with uncertainty. (P-8)

**Strongest reading.** A narrow, weakly dispersing band lies within about 15 meV of E_F around M̄.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Would settle it:** A stated E_VHS with uncertainty.
- **Summary:** The flat bottom is about 11 meV below E_F, not at it.

### C-03: Fourth-order VHS

**Claim (verbatim).** "Interestingly, the band dispersion is well-described by a quartic function (𝐸 ∝ 𝑘 4 , blue solid line in Fig. 3(f)) … identifying a HOVHS at 𝑀" (Sec. II.B, p. 6; abstract)

**Internal evidence.** For the electron-like branch: a = −10.6 ± 19.9 meV Å², b = 5594 ± 410 meV Å⁴; RMS 0.42 meV against 1.30 meV for quadratic. No fit is given for the hole-like K̄ branch. The other branch (M̄–K̄) is plotted in Fig. 3f and is visibly flat near M̄, so a flat direction is shown; its order there, which sets the DOS exponent (C-05), is not fitted. The data on the fitted side were taken at 60 K and Fermi-divided, rise by about 16 meV against a 15 meV resolution, and no fit-range dependence is shown.

**Literature.** Yuan et al. define higher-order VHS through a vanishing Hessian determinant, so one flat direction already qualifies, and obtain power-law DOS [C-002].

**Alternatives.** An ordinary saddle with small but non-zero curvature; peak positions biased by resolution and Fermi division.

**Standard practice.** Two-dimensional fit of E(kx,ky), both branches, range dependence. (P-3, P-11, P-14)

**Strongest reading.** Along M̄–Γ̄ the dispersion is flat to fourth order within the fit error, which indicates a higher-order VHS at M̄; the order along M̄–K̄ is not established by a fit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, p. 6; C-002
- **Would settle it:** Quartic/quadratic coefficients with errors along M̄–K̄, and a 2D fit.
- **Summary:** Quartic fit shown for one branch only, without range test or E_VHS.

### C-04: Crossover energy bound

**Claim (verbatim).** "the crossover energy below which the quadratic term would dominate can be estimated by Ec = 2a²/b ≈ 0.4 meV" (Sec. II.B, p. 6)

**Internal evidence.** 2a²/b = 2 × 10.6² / 5594 = 224.7/5594 = 0.040 meV. With |a| at its 1σ upper value 30.5: 0.33 meV. The conclusion (negligible) only gets stronger at the central value.

**Literature.** Not needed.

**Alternatives.** 0.4 meV may include the uncertainty of a; the text does not say so.

**Standard practice.** Recompute. (P-9)

**Strongest reading.** E_c is below about 0.4 meV within 1σ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Correct the number or state that it is an upper bound.
- **Summary:** The quoted a and b give 0.040 meV, not 0.4.

### C-05: DOS exponent 0.68

**Claim (verbatim).** "The calculated DOS is well fitted by 𝐷(𝐸) ∝ (𝐸 − 𝐸VHS )−𝛽 , with 𝛽 = 0.68 ± 0.02." (Sec. II.B, p. 6; Fig. 3g)

**Internal evidence.** For E ∝ k_x⁴ − k_y⁴ the DOS exponent is β = 1 − 2/4 = 0.5 (for k_x⁴ − k_y² it is 0.25); β = 0.68 would need α = 2/(1−β) = 6.25 in both directions, or orders 4 and about 14. A fit over a finite energy window can give an effective exponent that differs from the asymptotic one, which the paper does not discuss. The polynomials used are not given. In Fig. 3g the points cross the fitted curve systematically, so a single power law is only approximate over 1–12 meV, below the 15 meV resolution.

**Literature.** Ref. [32] uses β = 1 − 2/α [C-001]; Yuan et al. find an exponent of −1/4 for a saddle quadratic in one direction and quartic in the other [C-002].

**Alternatives.** β reflecting the polynomial extrapolation used rather than the measured band.

**Standard practice.** Publish the dispersions, the integration and the fit range dependence. (P-4, P-11, P-14)

**Strongest reading.** The reconstructed band gives a steeply peaked model DOS.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g; C-001; C-002
- **Would settle it:** The fitted polynomials and DOS code, with β against fit window.
- **Summary:** 0.68 does not follow from a quartic saddle, and the construction is not given.

### C-06: ARPES–DFT agreement

**Check.** Fig. 3b,c: the main band groups correspond; no renormalization or energy shift is stated. McGuire et al. reported only marginal agreement for their data [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B, p. 5; Fig. 3b,c
- **Summary:** Gross features correspond at the resolution of the panels.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-05
- Registry changes made in this phase: none
