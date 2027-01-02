# Group D: Quantitative analysis and theory comparison

### D-01: Particle-in-a-box fit of QWS energies

**Claim (verbatim).** "The experimental data have been quantitatively analyzed by fitting them with the Nearly Free Electron (NFE) model" (Sec. 4, p. 9; Eq. 1; Fig. 5c)

**Internal evidence.** Fig. 5c fits each n separately with E0 and A free. Refitting the plotted points with E = E0 - (A/n^2) n^2/d^2 (d in nm) gives, for n = 1 to 5: A/n^2 = 4.8, 1.7, 1.4, 1.6, 1.8 eV nm^2 and E0 = -0.01, -0.13, -0.20, -0.14, -0.02 eV. The implied m* = hbar^2 pi^2/(2A/n^2) therefore ranges from about 0.08 to 0.28 m0. One common E0 and A for all 32 points leaves an rms residual of 0.08 eV and errors up to 0.19 eV. The fitted coefficient is negative (hole-like), while Eq. 1 and the text speak of electrons with positive mass. No fit parameters are reported.

**Second check.** A parabolic box has E proportional to n^2, so spacings grow as 2n+1. At 10 QL the marked peaks are spaced evenly (about 0.10 eV from n = 1 to n = 5, and similar to n = 10).

**Literature.** The paper cites [82] for the infinite well; that work compares the model with tight binding for oxide d electrons and finds it the poorer description there [C-006].

**Alternatives.** A non-parabolic M-shaped valence band, or a wrong assignment of n, would produce this. Sec. 4 (p. 9) says E0 and A are fitting parameters meant to absorb non-parabolicity and mass variation, and no stated conclusion uses their values.

**Standard practice.** One set of physical parameters for all n, reported with uncertainties (P-5, P-7).

**Strongest reading.** For each peak index, energy moves toward E_F with thickness and can be drawn with a 1/d^2 curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Eq. 1; C-006
- **Would settle it:** A global fit with one dispersion for all n and thicknesses, with parameters and residuals reported.
- **Summary:** The per-index curves follow the trends only empirically: each has its own offset and mass, and the even 10 QL spacing is not that of a box.

### D-02: PAM captures the QWS

**Claim (verbatim).** "The standard phase accumulation model accurately captures the characteristics of QWS" (Abstract, p. 1)

**Internal evidence.** Under the model E(k) is a single function. The paper's test, Fig. 5f, does not show one: points near -0.23 to -0.33 eV appear at k = 1.05, 1.57 and 3.14 nm^-1, and a line through the 14 points (slope -0.108 eV nm) has R^2 = 0.22. Pairwise Eq. 3 amplifies energy errors by about d/Δd, so this scatter reflects the estimator more than the data.

**Calculation (this review).** Putting all 32 energies of Fig. 5c into Eq. 2 as k = π(n+p)/(N+d0) nm^-1 and fitting one straight E(k) gives an rms residual of 0.060 eV with p = d0 = 0, and 0.043 eV (largest 0.10 eV) with p and d0 free, against a spread of 0.26 eV in the energies. The paper does not show this fit.

**Literature.** The method is established for metal films; nothing outside the paper is needed here.

**Defence.** The paper calls Fig. 5f qualitative (p. 11), yet the abstract and conclusion say the model captures the states accurately.

**Standard practice.** Collapse of all (n, d) energies onto one curve, with residuals (P-7).

**Strongest reading.** The marked energies are consistent with phase-accumulation quantization and one dispersion to about 0.05 eV; the paper's own Fig. 5f analysis does not show it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; Eq. 2; Fig. 5f
- **Would settle it:** A global fit of all states with phase function, residuals and uncertainties.
- **Summary:** The marked energies fit one dispersion to about 0.05 eV, but the paper's Fig. 5f analysis does not show this and its extracted band is unreliable.

### D-03: Dispersion extracted along Γ-L

**Claim (verbatim).** "extracts the electronic band dispersion, showing excellent agreement with density functional theory calculations." (Abstract, p. 1; Sec. 4, p. 11-12; Fig. 5f, 6f)

**Internal evidence.** The text says the QWS give the dispersion "along the along Γ − L direction" and compares with Fig. 6f, which plots F-Γ-L and no Γ-Z line. No calculated velocity is quoted. Reading the steepest part of the circled band in Fig. 6f gives very roughly 0.4 eV nm (about 6x10^5 m/s), against 0.11 eV nm (1.6x10^5 m/s) from Fig. 5f. The reading assumes a Γ-L length of 8.6 nm^-1.

**Own data.** The Fig. 5f slope does not follow from the paper's energies: a global fit of Fig. 5c (D-02) gives 0.44-0.52 eV nm, and forcing 0.108 leaves an rms residual of at least 0.17 eV.

**Defence.** The paper calls the Fig. 5f line "a qualitative indication" (p. 11), but then uses its slope to claim agreement with DFT (p. 12 and abstract). So the caveat does not remove the claim.

**Derivation.** Thickness confinement quantizes k along c. In the R-3m zone, Z = (π,π,π) in the reciprocal basis lies along c, while L = (π,0,0) does not [C-001]. With a = 0.426 nm and c = 3.04 nm, L has an in-plane component 2π/(√3 a) = 8.5 nm^-1 and an axial component π/c = 1.0 nm^-1: it is about 83° from the confinement axis. Z is at 3π/c = 3.1 nm^-1, which is π/d_QL and matches the k range of Fig. 5f.

**Alternatives.** "Γ-L" might be a slip for Γ-Z; the comparison band in Fig. 6f is nevertheless Γ-L.

**Standard practice.** Compare with the calculated dispersion along the confinement direction, overlaid on the data.

**Strongest reading.** A dispersion along the confinement direction could be extracted from these peak energies; the one published is not it, and no agreement with DFT is shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Fig. 5f; Fig. 6f; C-001
- **Would settle it:** Calculated bulk bands along Γ-Z overlaid on the reconstructed E(k) points.
- **Summary:** Confinement along c probes Γ-Z, not Γ-L; the published slope is inconsistent with the paper's own peak energies; no valid DFT comparison is shown.

### D-04: Group velocity 1.6e5 m/s

**Claim (verbatim).** "The slope of this dependence yields an approximate group velocity of vg = 1.6 × 105 m s−1" (Sec. 4, p. 11)

**Check.** 0.108 eV nm / hbar = 1.6x10^5 m/s, so the arithmetic from the red line agrees. The line rests on 14 scattered points (slope standard error 0.9x10^5 m/s). The same model applied to all 32 energies of Fig. 5c (D-02) gives 0.44-0.52 eV nm, 6.7-7.9x10^5 m/s; fits with rms residual below 0.065 eV span 0.33-0.77 eV nm. Every one is at least three times the quoted value.

**Defence.** "Approximate" and "qualitative" (p. 11) do not cover a factor of three or more, and p. 12 uses the value to validate the model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Eq. 2; Fig. 5f
- **Would settle it:** A global fit of all states with uncertainties.
- **Summary:** The paper's own peak energies, analysed together with its own phase equation, give a velocity at least three times the quoted one.

### D-05: Velocity agreement validates PAM

**Claim (verbatim).** "Agreement in curvature (velocity) between Fig. 5f and Fig. 6f confirms that the quantized states sample the bulk Γ–L band, and that the PAM provides an accurate boundary condition" (Sec. 4, p. 12)

**Check.** A straight line has no curvature to compare. Fig. 6f has no fitted slope, and Γ-L is not the confinement direction [C-001] (see D-03). A rough reading of Fig. 6f gives a velocity several times the published slope. The global fit of D-02 comes close to that reading, but along a different zone direction, so this validates nothing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03, D-04
- **Basis:** paper: Fig. 5f; Fig. 6f; C-001
- **Would settle it:** The calculated Γ-Z velocity with the fitted window stated.
- **Summary:** No curvature or calculated velocity is extracted, and the compared direction is not the confinement direction.

### D-06: Wave-vector uncertainty 0.2 nm^-1

**Check.** From Eq. 3, δk/k = δ(Δd)/Δd. With δd = 0.05 nm per flake, δ(Δd) = 0.07 nm and δk = 0.22, 0.06, 0.02, 0.01 nm^-1 for Δd = 1 to 4 nm. The 50 meV energy tolerance is not propagated, and no basis is given for δd = 0.05 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3; Fig. 5f
- **Would settle it:** An error budget per point.
- **Summary:** The value fits only pairs that differ by one layer, and omits the larger energy-matching error.

### D-07: Agreement of QWS energies with DFT

**Claim (verbatim).** "the experimentally observed QWS energies and their evolution with thickness exhibit excellent quantitative agreement with the calculated QW energy positions" (Sec. 4, p. 9; Fig. 5c)

**Internal evidence.** Comparing the two panels of Fig. 5c point by point (32 pairs; reading uncertainty about 0.02 eV): rms difference 0.17 eV, maximum 0.39 eV; 14 pairs differ by more than 0.1 eV. By thickness the rms is 0.27 eV for 3-5 QL, 0.15 eV for 6-8 QL and 0.05 eV for 9-10 QL. Examples: 3 QL, measured -0.50 and -0.85 eV, calculated -0.16 and -0.46 eV. The differences are comparable to the level spacing itself.

**Literature.** Not needed.

**Alternatives.** A rigid Fermi-level offset between doped flake and pristine Sb2Te3 slab does not account for it, since the difference changes from about 0.4 to 0 eV with thickness. Tip-induced band bending or substrate charge transfer could; neither is examined.

**Defence.** The authors could say the top calculated state is not observed in thin flakes. Renumbering the calculated states by one for 3-6 QL brings 3-5 QL within about 0.11 eV (rms 0.10 eV over all 32, largest 0.27 eV). The paper does not do or state this; Fig. 5c pairs states by the same index.

**Standard practice.** Overlay with a stated alignment and residuals (P-12).

**Strongest reading.** Both sets move toward E_F with thickness and agree to about 0.1 eV at 9-10 QL; thinner flakes agree only under a renumbering the paper does not make.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Fig. 5a
- **Would settle it:** An overlay with one stated energy alignment and the residual for every state.
- **Summary:** As labelled, agreement holds near 9-10 QL but differs by up to 0.4 eV below; renumbering states, which the paper does not do, reduces the gap.

### D-08: Agreement of level spacings with theory

**Check.** Fig. 5e does not say which pair each point is, so the comparison cannot be made from 5d and 5e alone. From Fig. 5c, the first spacing at 6 QL is 0.22 eV measured and 0.11 eV calculated; at 3 QL it is 0.35 and 0.30 eV. The trends agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d,e
- **Would settle it:** The two plots merged with matched state labels.
- **Summary:** The two clouds of spacings fall over a similar range, but state-by-state they differ by up to about 0.1 eV.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
