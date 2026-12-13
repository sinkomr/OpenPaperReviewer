# Group D: Spectral functions, fit quality and extracted optical parameters

Re-read: Sec. III D-E; Eqs. (5)-(8); Figs. 5, 6(a) (250 dpi); SM Sec. III A-B, IV; SM Figs. S2-S7 (S3 and S6 at 160 dpi). Reference files written first: `04_references/ref_36.md`, `ref_60.md`.

### D-01: Δεr reconstructed "largely from first principles"

**Claim (verbatim).** "The frequency-dependent ∆εr can be reconstructed, largely from first principles, following the partitioning of energy into subsystems with a well-defined temporal evolution." (Sec. III D, p. 7)

**Internal evidence.** The three spectral terms are phenomenological. Drude-Smith (Eq. 6) has an empirical m* ("an empirical fit parameter", SM IV) and an imposed CS(t). The band-filling term (Eq. 7) has an amplitude CBF fitted to the films and a fixed EF = 2.8 eV. The band-gap shift term (Eq. 8) has a coefficient tuned to the late-time spectra. The time dependence comes from the eTTM, whose Ce, Cp and mobility law are estimates (C-01).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** One states which parameters are fitted and how many the data must fix (P-31, P-36).

**Strongest reading.** Δεr is reconstructed from a physically motivated phenomenological model. Its amplitudes and some time dependences are set by the authors' fits and choices.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (6)-(8); SM Sec. III A, IV
- **Would settle it:** a count of the parameters adjusted against the transient data, set against the data they are fitted to.

### D-02: Drude-like response (CS = 0) at ≤ 1 ps

**Claim (verbatim).** "For carriers with excess kinetic energy that are populated at delay times ∆τ ≤ 1 ps (Fig. 5(a), blue), the optical response is approximately Drude-like (CS = 0)" (Sec. III D, p. 7)

**Internal evidence.** SM III A gives the form actually used: CS = −0.4(1 − ΔTp_norm), with ΔTp_norm = (Tp − Tl)/max(Tp − Tl). In Fig. 6(a), ΔTp ≈ 2.9 K at 1 ps against a maximum of ≈ 3.25 K, so ΔTp_norm ≈ 0.9 and CS ≈ −0.04 there: approximately Drude-like. At 0.1 ps, ΔTp ≈ 0.8 K, so ΔTp_norm ≈ 0.25 and CS ≈ −0.3. That is far from 0 at the earliest delays, where the carriers are hottest. No data before 1 ps are compared with the model (SM Figs. S2-S7 start at 1 ps).

**Literature.** C-007 (Cocker) defines c = 0 as the Drude limit.

**Alternatives.** Not applicable.

**Standard practice.** The parameter's time dependence should match the physical picture in all regimes claimed (P-14).

**Strongest reading.** At ~1 ps, the model's CS is close to zero.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Sec. III A; Fig. 6(a); C-007
- **Would settle it:** a plot of the CS(t) actually used in the model, with the sub-ps data compared.

### D-03: Constant CS ≈ −0.4 after ~5 ps

**Claim (verbatim).** "We find that after a delay time of approximately 5 ps the data can be fit with a constant Smith parameter (CS ∼ −0.4)" (Sec. III D, p. 7; repeated in the Conclusions)

**Internal evidence.** The SM contradicts this. SM III A: "The same function was used to describe the evolution of the Smith parameter, CS = −0.4 (1 − ∆Tp_norm)". In Fig. 6(a), Tp − Tl is at its maximum between ~2 and ~10 ps. In this form, then, CS ≈ 0 at 5 ps. Reading Fig. 6(a): at 30 ps, ΔTp ≈ 2.2 K and ΔTl ≈ 0.4 K, so CS ≈ −0.4(1 − 0.55) ≈ −0.18. At 100 ps, ΔTp ≈ 1.1 K and ΔTl ≈ 0.85 K, so CS ≈ −0.37. CS approaches −0.4 only beyond ~100 ps, when the optical phonons have equilibrated with the lattice. SM III B says the scaling factors were fixed "for all results shown", and SM III A describes this form as the one used, so the model behind Figs. 5 and S2-S3 does not have a constant CS after 5 ps. No fit with a free or constant CS is shown.

**Literature.** Cocker et al. [C-007] give the admissible range 0 to −1. That range is not at issue.

**Alternatives.** The text may describe an earlier, separate analysis. If so, it is not shown, and the stated "constant after ~5 ps" still does not describe the model whose output is presented.

**Standard practice.** A headline parameter value should come from the model whose results are shown, with its uncertainty (P-3, P-14, P-32).

**Strongest reading.** In the model, CS tends to −0.4 at long delays (≳ 100 ps). The value −0.4 is imposed, not fitted.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Sec. III A; Fig. 6(a); Sec. III D p. 7
- **Would settle it:** fits with CS free at each delay (other parameters fixed), showing when and to what value it settles.

### D-04: CS < 0 indicates relaxation into tail states

**Claim (verbatim).** "consistent with carrier relaxation into the tail states (Fig. 1(b))" (Sec. III D, p. 7)

**Internal evidence.** Negative CS suppresses the low-frequency free-carrier response, and the direction matches localization. But CS is tied by construction to the decay of Tp (SM III A). It is not determined independently of N: in SM Figs. S4/S7 the Drude amplitude scaling is also allowed to float by ±10% per delay, and a smaller N or a more negative CS both reduce |ΔεDS| at long wavelengths.

**Literature.** Cocker et al. [C-007, full text]: "c can vary between 0 and -1, where the Drude model is recovered for c = 0 and the DC conductivity is fully suppressed for c = −1". The same paper argues that the usual backscattering explanation is inconsistent, and derives the form from a restoring current in confined systems. That supports the parameter's meaning as suppressed long-range transport, in THz studies of nanomaterials.

**Alternatives.** The same spectral change could come from a lower free-carrier density (trapping) with an unchanged CS. The paper does not separate the two.

**Standard practice.** Inferring localization from a conductivity model calls for alternatives to be considered (P-25).

**Strongest reading.** The imposed negative CS at long delays is compatible with localization. The data shown do not single it out.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Sec. III A-B; C-007
- **Would settle it:** a fit comparing "trapping (lower N), constant CS" with "localization (CS < 0), conserved N" over the full probe range.

### D-05: Band-filling approximation verified

**Claim (verbatim).** "We verified that this approximation had minimal effect on the accuracy of our model." (Sec. III D, p. 8)

**Internal evidence.** No comparison is shown in the paper or the SM. A related point: with EF = 2.8 eV and T = 295 K (SM III A), the Fermi factor in Eq. (7) is 1/(exp[(ħω − 2.8 eV)/kBT] + 1) ≥ 0.999997 over the 1.24-2.48 eV probe range ((2.48 − 2.8)/0.0254 = −12.6). So the term reduces to −CBF ΔT_norm N ε2, a scaled copy of ε2. The SM also builds ΔT_norm from Tp, not Te. So the term peaks at ~5 ps, while the main text describes it as decaying "as the carriers thermalize".

**Alternatives / Standard practice.** One shows the result with the exact and the approximate term (P-10).

**Strongest reading.** Asserted only.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (7); SM Sec. III A
- **Would settle it:** fits with the full Te-dependent band-filling term, compared with the approximate one.

### D-06: dEg/dT = −(8 ± 1) × 10⁻⁴ eV/K

**Claim (verbatim).** "We determine the bandgap temperature coefficient dEg /dT = −(8 ± 1) × 10−4 eV K−1 by adjusting the magnitude of ∆EBG such that the contributions from ∆εBG are appropriate to reproduce the transient optical spectra at late times for several values of Tp." (Sec. III D, p. 8)

**Internal evidence.** Only the product (dEg/dT)·ΔTp enters Eq. (8). At late times ΔTp ≈ ΔTl ≈ 1 K (Fig. 6a), a shift of ~0.8 meV. ΔTp is itself computed from the absorbed energy and the assumed Cl = 1.87e6 J m⁻³ K⁻¹. Any error in the fluence-to-density calibration (how fluence was computed from pulse energy and the FWHM area is not stated; Q-6) or in Cl therefore rescales the extracted coefficient. The "± 1" is the bound within which dEg/dT was allowed to float in SM Figs. S4/S7 (SM III B), not an evaluated uncertainty. "Several values of Tp" means two films at one fluence each. The late-time fits in Figs. 5(f) and S3/S6 reproduce the short-wavelength rise.

**Literature.** Park and Han [C-005, abstract] report linear decreases of 4-8 × 10⁻⁴ eV/K for doped and undoped a-Si:H. The value lies at the upper end of that range.

**Alternatives.** Under-estimated heating (a larger ΔTp) with a smaller coefficient fits equally well. So would a non-thermal late-time contribution (e.g. trapped carriers) absorbed into ΔεBG.

**Standard practice.** One gives an uncertainty that includes calibration and model constants (P-4, P-37), and checks the coefficient against an independent static measurement (heated-stage R/T).

**Strongest reading.** Under the model's computed lattice heating, a coefficient of about −8 × 10⁻⁴ eV/K reproduces the late-time spectra of two films. The ± 1 × 10⁻⁴ is a preset window.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (8); Fig. 6(a); SM Sec. III B; C-005
- **Would settle it:** static temperature-dependent R/T or ellipsometry of the same films over a few tens of kelvin.

### D-07: Consistent with Park and Han

**Check.** Park and Han's abstract [C-005] reports optical-gap decreases "by about 4–8×10−4 eV/K" between ~20 and 100 °C. A value of −8 × 10⁻⁴ eV/K is at the edge of, and within, that range. Only the abstract was read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: Early-to-late reproduction without additional adjustment

**Claim (verbatim).** "Importantly, our functional form for ∆εr reproduces the experimentally measured ∆R/R, ∆T/T, and ∆Abs as the dominant terms evolve from early (Fig. 5(e)) to late times (Fig. 5(f)) without additional adjustment." (Sec. III E, p. 8)

**Internal evidence.** In Figs. 5(e,f), for the 233 nm film at 1 ps and 2000 ps, the model curves follow the sign changes, fringe positions and amplitudes of all three signals. SM Fig. S2 and S3 captions state "All fit parameters were fixed (identical lower and upper bounds) at every delay time". The dominant term changes from free-carrier and band-filling at 1 ps to band-gap shift at 2000 ps (Fig. 5a,b), and the same parameter set covers both. Fig. 5(f) is labelled 2000 ps, while SM Fig. S3's last panel is at 1000 ps. These are different delays, not an inconsistency.

**Literature.** Not needed.

**Alternatives.** Agreement across a change of dominant mechanism without re-tuning is a meaningful test. It does not show the decomposition is unique (see D-09, F-01).

**Standard practice.** Residuals or a fit metric would help (P-34). Their absence does not undo what the overlays show.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: Reproduces all wavelengths and times

**Claim (verbatim).** "The calculated εr (z, λ, t) is able to simultaneously reproduce the distinct functional forms of ∆R/R, ∆T/T, and ∆Abs for all measured wavelengths and times [44]." (Sec. III E, p. 8)

**Internal evidence.** The SM shows two data sets: 233 nm at 50 µJ/cm² and 355 nm at 21 µJ/cm². Shapes are reproduced, but with systematic amplitude misfits. For 355 nm (SM Fig. S6, fixed parameters), the model ΔR/R peak near 845 nm is ~12 × 10⁻³ against ~9 × 10⁻³ measured at 1 ps, ~11 vs ~8 at 10 ps and ~7.1 vs ~5.2 at 100 ps, about 30-40% too high. The 675 nm peak is also too high. For 233 nm at 1000 ps (SM Fig. S3), the model has a sharp ΔR/R dip to ~ −2.3 × 10⁻³ near 625 nm, while the data stay near zero. No residuals, goodness of fit or fit weighting are given (P-33, P-34). Delays below 1 ps and fluences other than one per film are not shown (P-19).

**Literature.** Not needed.

**Alternatives.** The 355 nm overshoot may come from a density calibration error (absorbed fraction or fluence). Floating the N-scaling by ±10% (SM Fig. S7) reduces it only partly, and that points the same way.

**Standard practice.** Normalised residuals across the whole range, for every data set fitted (P-34).

**Strongest reading.** With fixed parameters, the model reproduces the spectral shapes and their evolution from 1 to 1000-2000 ps for two films at one fluence each. Amplitudes are off by up to ~30-40% in places.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Figs. S3, S6; SM Figs. S2-S7 captions
- **Would settle it:** residual maps and a fit metric for every data set, including the other fluences mentioned in Sec. II D.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (E-07, F-06), D-06, D-08, D-09 (F-01)
- Registry changes made in this phase: none (D-03 headline flag cleared in Phase 7, see 07_verification.md)
