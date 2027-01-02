# Scrutiny: group C, Upper critical field and dimensionality

### C-01: Anisotropy factor

**Claim (verbatim).** "Bc2 along the in-plane direction is 10 times larger than that along the out-of-plane direction." (p. 3, Fig. 1c)

**Internal evidence.** The fitted T = 0 values give 2.75/0.30 ≈ 9; at T/Tc ≈ 0.53 the data give ≈ 1.95/0.14 ≈ 14. No criterion for Bc2 is stated. Reading Fig. S3: the in-plane points of Fig. 1c agree with the 50 % points divided by a Tc of ≈ 3.76 K. The out-of-plane points, at 0.02 T steps in Fig. 1c, do not: they lie where the resistance is roughly 30 % (0.02 T) down to 1 % (0.14 T) of the normal value, nearer to zero resistance than to the midpoint (within ≈ 0.04 in T/Tc). Fig. S3a labels its fields only as 0 to 0.18 T and shows eleven traces, so the assignment of traces to fields assumes 0.02 T steps.

**Literature.** The bulk anisotropy it is compared with, 1.27, is in [13] [C-002].

**Alternatives.** Different criteria would change the ratio, since B∥c transitions are broad: a midpoint criterion raises B∥c at T/Tc ≈ 0.6 by about a third (same assumption). A ratio near 10 would remain.

**Standard practice.** P-11, P-16.

**Strongest reading.** The in-plane critical field is roughly an order of magnitude above the out-of-plane one; the value depends on temperature and criterion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; Fig. S3
- **Would settle it:** Bc2 in both directions from one stated criterion, with the field of each curve labelled.
- **Summary:** A large anisotropy is clear, but "10" depends on temperature and on an unstated, apparently mixed, criterion.

### C-02: Two-dimensional superconductivity

**Claim (verbatim).** "The high anisotropy, compared to the bulk value of 1.3, demonstrates that the thin film PdTe behaves like a 2D superconductor due to dimensional confinement." (p. 3; Abstract ("two-dimensional superconducting behavior"))

**Internal evidence.** The anisotropy (C-01) and a parallel field close to (1 − T/Tc)^½ are what a thin superconducting layer gives. But the layer thickness the fit needs is d = 12.5 nm (Table S1), while the film is ≈ 40 nm (Fig. 1a caption; about 37 nm estimated from a 32 nm PdTe2 buffer plus the same amount of Pd; the Hall fit of Fig. S4 also reproduces with 40 nm). The paper does not compare the two. With the tabulated fit values and d = 37–40 nm, B∥ at T/Tc = 0.5 would be ≈ 0.6–0.7 T, against ≈ 2.0 T measured. Reading B∥c at the 50 % point instead (C-01), this review's refit gives d ≈ 15 nm, still well short of the film. From B∥c ≈ 0.30 T, ξ = [Φ0/(2π·0.30 T)]^½ ≈ 33 nm, comparable to the film thickness (≈ 29 nm with the 50 % points), so a uniform 40 nm film would be only marginally two-dimensional. The device measured also has Tc ≈ 3.7 K (Fig. S3), not the 4.4 K of Figs. 1 and 3, which the paper does not mention.

**Literature.** [13] gives bulk anisotropy 1.27 [C-002]. Other work on PdTe nanoflakes offers a Berezinskii–Kosterlitz–Thouless transition together with anisotropy as evidence of 2D superconductivity [C-009].

**Alternatives.** (a) Only part of the thickness, or a thin layer of different composition or strain, superconducts in the measured device; nothing excludes this. (b) The device film is thinner or altered by lithography; its thickness is not given. (c) Surface superconductivity in parallel field: its usual ratio, about 1.7, is too small to give 9 alone. (d) Field misalignment would lower, not raise, the in-plane value.

**Standard practice.** P-15: thickness against ξ, the angle dependence of Bc2 and a BKT analysis are the usual tests; only the two field directions were measured.

**Strongest reading.** The measured device has a strongly anisotropic, quasi-2D critical field consistent with a superconducting layer of effective thickness ≈ 13–15 nm. That the ≈ 40 nm film is two-dimensional because of its thickness is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 1a caption; p. 4 (32 nm buffer); Fig. S3
- **Would settle it:** The thickness of the Hall-bar film, with angle-dependent Bc2 (Tinkham cusp) or current–voltage BKT data, on films of two or more thicknesses.
- **Summary:** The anisotropy is real, but the fit needs a 13–15 nm layer in a roughly 40 nm film and the measured device has a lower Tc.

### C-03: Two-band WHH fit

**Claim (verbatim).** "The upper critical field is fit to the two-band Werthamer-Helfand-Hohenberg (WHH) model defined by" (SI p. 17, Eqs. 1–2, Table S1; p. 3)

**Internal evidence.** Eq. 1 as printed has w/λ0 where the model has 2w/λ0, λ0 = (λ−² − 4λ12λ21)^½ where the model has a plus sign, U(ηH) for U(ηh), and no "= 0". With Table S1 values the printed λ0 is imaginary. Table S1 heads a column √(λ12λ21), but 0.627 equals √(λ12λ21)/λ11 for the B∥c constants of [13]; λ11 is not given. With the correct equation and λ11 = 0.464, λ22 = 0.612, λ12λ21 = 0.0847, the tabulated η, D1 and d follow the B∥c points with rms relative deviations of about 5–8 % if Tc = 4.4 K, but lie about 20 % low if Tc = 3.75 K, the value of the measured device. The B∥ab points do not discriminate (rms 4–9 % either way). The ranges reflect two independent readings of Fig. 1c.

**Literature.** The correct form is in Gurevich [C-001]; the constants are in [13] [C-002].

**Alternatives.** The printed errors are transcription errors, since the curves are reproduced by the correct model; the Tc used in the fit remains open.

**Standard practice.** P-3, P-11, P-16.

**Strongest reading.** A two-band fit with borrowed coupling constants describes the data; as printed, it cannot be reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 17; C-001; C-002
- **Would settle it:** The corrected equation, λ11, the Tc used, and a refit with the device Tc.
- **Summary:** The printed model and table are wrong in places, and the tabulated D1 matches the B∥c points with Tc = 4.4 K, not the device's 3.7 K.

### C-04: Single band fails

**Claim (verbatim).** "This approach was necessary because the single-band WHH model, the standard approach for conventional superconductors, fails to fit Bc2 in both directions simultaneously." (p. 3–4)

**Internal evidence.** No single-band fit is shown. This review fitted the single-band dirty-limit form with Eq. 2 (free D and d) to points read from Fig. 1c: rms relative deviation 3–5 % (B∥c) and 7–11 % (B∥ab), largest 13–24 % (at the point nearest Tc), against 4–5 % and 4–7 % for a two-band refit with one more free parameter (η). The ranges reflect two independent readings of the figure.

**Literature.** [13] motivates two bands for bulk crystals by upward curvature [C-002]; the film data here show no clear upward curvature in B∥ab.

**Alternatives.** The difference may be within the uncertainty of the points and of the Bc2 criterion.

**Standard practice.** P-11: show both fits with residuals.

**Strongest reading.** A two-band form fits somewhat better than a single band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3–4 (no fit shown); Fig. 1c
- **Would settle it:** The single-band fit and residuals plotted beside the two-band fit, with uncertainties on Bc2.
- **Summary:** No single-band fit is shown, and a refit of points read from Fig. 1c follows them to about 3–11 % rms.

### C-05: Diffusivity ratio

**Claim (verbatim).** "This yielded a diffusivity ratio of η = D2/D1 = 0.21, where the D1 and D2 denote the diffusivities of each band. This indicates a strong asymmetry in quasiparticle transport between the two bands" (p. 4)

**Internal evidence.** η has no uncertainty. In this review's refits to points read from Fig. 1c, fixing η = 0.1, 0.21 or 0.4 and refitting D1 and d gives rms deviations of about 1–12 %, and η = 1 gives 3–5 % (B∥c) and 7–11 % (B∥ab). With η free the refit returns 0.17–0.23. The coupling constants are taken from bulk crystals with a different Tc.

**Literature.** [13] reports η ≈ 0.29–0.31 for bulk crystals [C-002].

**Alternatives.** Equal diffusivities with slightly different couplings or Bc2 values may also fit; not tested.

**Standard practice.** P-13.

**Strongest reading.** η below 1 is preferred by this model with borrowed constants; its value is weakly constrained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 1c; C-002
- **Would settle it:** A confidence interval on η from a fit with the couplings varied.
- **Summary:** η is quoted without uncertainty and the data constrain it only loosely.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
