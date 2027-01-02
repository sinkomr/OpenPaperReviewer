# Phase 3: Group A

### A-01: Low-Q sound velocity

**Check.** Sette et al. [C-003, abstract] report the velocity changing from 2000 to 3200 m/s between 1 and 4 nm^-1, and Pontecorvo et al. [C-010] observe the transition at 2 nm^-1. Adiabatic propagation up to 4 nm^-1 is therefore not what the literature shows; the paper's own supplement (S3) says the LA mode 'starts to transition' below 4 nm^-1. The sentence should read that the adiabatic velocity applies only in the low-Q limit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: supplement S3; C-003; C-010
- **Would settle it:** State the Q below which c_s applies.
- **Summary:** The velocity is already changing within 1–4 nm^-1.

### A-02: Prior pressure range of high-resolution IXS

**Check.** The cited studies reach about 2 kbar [C-010] and 1.5 kbar [C-013]. Santoro et al. [C-007] used IXS up to 0.88 GPa and Krisch et al. [C-006] also went to high density; the paper calls these intermediate resolution. Their resolutions are not in the abstracts and the full texts could not be opened, so the statement cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007; C-006; C-013
- **Would settle it:** Quote the energy resolution of refs. [42] and [43].
- **Summary:** Depends on the resolution of earlier high-pressure IXS, not accessible here.

### A-03: Range covered

**Check.** Liquid D2O was measured at 1–7 kbar (0.1–0.7 GPa) and liquid H2O only at 2 and 4 kbar; the 1.0 GPa point is solid ice VI (S2-A). The sentence reads as liquid coverage to 1 GPa for both isotopes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: supplement S2-A
- **Would settle it:** State the liquid ranges per isotope.
- **Summary:** Liquid data cover 0.1–0.7 GPa (D2O) and 0.2–0.4 GPa (H2O).

### A-04: Large-volume cell

**Check.** S2-A and Fig. S4 describe the cell (about 15 mm^3, to about 10 kbar) and spectra were taken with it. Pressure comes from a ruby calibration against piston load, ±0.7 kbar (P-3); at 1 kbar that is 70 % of the value, which bears on the low-pressure end of every trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cell described and used as stated.

### A-05: Bayesian selection of two modes

**Check.** S2-B reports two chains per spectrum, trace plots (Fig. S9) and prior-sensitivity tests on the 21 hardest spectra. The statement is about the k ≤ 2 analysis and is reported as such. Its scope is that model family: with k ≤ 3, k = 3 is the most probable model in many spectra (Table S3), and no interference or non-Lorentzian central line was tried (P-12, P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct as a statement about the k ≤ 2 analysis.

### A-06: Frequentist tests

**Claim (verbatim).** "These tests show that a second inelastic contribution is required in every spectrum, at all Q and pressures" (supplement S2-C.2)

**Internal evidence.** Table S4: F-test p < 4×10^-5 in every spectrum, AIC favours two DHOs in all 56, BIC in 55–56. The best fits have χ²/N ≈ 0.55, so error bars are overestimated; the supplement says so.

**Literature.** Ishikawa and Baron [C-002] describe 301 K water at 0.77–4.20 nm^-1 without a second mode by including a quasi-elastic–acoustic interaction term.

**Alternatives.** A one-DHO model plus that interaction term, or a non-Lorentzian central line, could absorb the same residual intensity. Neither was fitted. The tests compare only one and two DHOs with a single Lorentzian.

**Standard practice.** P-12, P-13. Nested-model tests show that a term is missing from the one-DHO model, not which term.

**Strongest reading.** The one-DHO model with a single Lorentzian is inadequate in all spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S4, Table S3; C-002
- **Would settle it:** Refit the Q = 4 and 5.54 nm^-1 spectra with the interaction term of ref. [50] and compare evidences.
- **Summary:** Shows the one-DHO model is inadequate, not that the missing term is an inelastic mode.

### A-07: Least-squares cross-check

**Check.** Figs. S14 and S15 show agreement for most points within wide bars. Some least-squares points disagree grossly (Ω_LF ≈ 25 meV at 7 kbar, ≈ 30 meV for H2O at 2 kbar, Q = 4 nm^-1); the captions flag them as on a fit bound, and S2-C.2 says LF parameters at this Q come from the Bayesian fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Compatible apart from flagged Q = 4 points.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
