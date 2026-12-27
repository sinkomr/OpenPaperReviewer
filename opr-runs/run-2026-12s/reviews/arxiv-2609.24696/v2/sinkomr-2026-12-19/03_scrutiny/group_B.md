# Group B: B ∥ [100] baseline

### B-01: [100] spectra described quantitatively by Zeeman splitting

**Claim (verbatim).** "For B ∥ [100], the field evolution of the Raman active crystal field modes is quantitatively described by conventional Zeeman splitting of the Pr3+ ground state doublet, including the thermally populated upper Zeeman branch at elevated temperature." (Abstract; Sec. II.A)

**Internal evidence.** Fig. 1d plots the shifts of five modes against Eq. 1; Fig. 2 shows the 5 K data and simulation. Read from the 300 dpi crop of Fig. 1d: G1→E(1) ≈ 1.15 ± 0.05 meV at 14 T; the G1→G2 markers lie above the plotted line by about 0.25 meV at 4 T (0.97 against 0.7 meV) and agree with it near 14 T. The text restricts agreement to "about 2 T up to 8 T", reports deviations "below 10 % of the splitting" above 11 T, and uses a transverse term Δi = 0.3 meV taken from [10]. My zero-Δ diagonalization (Topic 2) gives G1→G2 = 2.56 meV at 14 T (observed 2.5) but a G1→E(1) shift of 1.40 meV against the observed 1.15 ± 0.05; I do not know what the paper's plotted line uses, so I cannot say where the difference comes from. No fit, residual or uncertainty is given anywhere.

**Literature.** [10] gives a Lorentzian distribution of transverse fields with Γ = 0.27(1) meV (C-002); the paper uses one value, 0.3 meV.

**Alternatives.** Field-induced distortion above 11 T is raised by the paper itself as a possibility for the high-field deviations; nothing tests it.

**Standard practice.** A quantitative statement needs peak positions with uncertainties and residuals (P-3, P-23). Optional: a distribution of Δi.

**Strongest reading.** The [100] mode shifts follow the Zeeman calculation to about 10 % between 2 and 8 T, and the 5 K thermal population is reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; p. 3–4; C-002
- **Would settle it:** a table of peak positions with uncertainties against the full CEF-plus-Zeeman calculation, with residuals.
- **Summary:** the Zeeman picture holds to about 10 % over 2–8 T; "quantitatively" is not backed by uncertainties or residuals, and the high-field deviations are unexplained.

### B-02: 5 K simulation

**Check.** Fig. 2c (data) and Fig. 2d (simulation) show the same sequence: the G2→E(1) line moving down and fading by about 7 T and the G1→E(1) line moving up, at the same fields to within the figure's resolution. The simulation uses a fixed 0.7 meV linewidth while the measured width falls to 0.4 meV; the paper says so. It is labelled "simulation". This supports the thermal-population treatment used later in Eq. 3 for the Boltzmann weights, and nothing else.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** simulation and data show the same G1/G2 line evolution at 5 K; linewidth is fixed by hand.

### B-03: Linewidth decrease against disorder

**Claim (verbatim).** "This decrease of about 0.3 meV is in agreement with the broadening which would be introduced by the disorder in a sample, estimated in Ref. [10]." (p. 4)

**Internal evidence.** The text gives 0.7 meV at 0 T falling to 0.4 meV at high field; no figure or fit shows it.

**Literature.** [10] reports a Lorentzian distribution of quenched transverse fields acting on the ground doublet with Γ = 0.27(1) meV, fitted to neutron spectra (C-002). That Γ is a width of a distribution of doublet splittings, not a Raman linewidth; the Raman broadening it would cause is not computed.

**Alternatives.** Any other field-dependent narrowing (for example a field-dependent lifetime) would give a similar 0.3 meV.

**Standard practice.** Compute the line broadening from the Δ distribution and compare (P-24).

**Strongest reading.** A decrease of the order of 0.3 meV is of the same size as the disorder scale found in [10]; agreement beyond order of magnitude is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3–4; C-002
- **Would settle it:** the Raman line shape computed from the Wen et al. Δ distribution at 0 T and in field.
- **Summary:** the two numbers are close, but they are different quantities and no calculation links them.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-01, D-07)
- Registry changes made in this phase: none
