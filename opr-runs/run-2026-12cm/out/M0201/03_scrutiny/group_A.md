# Group A: Sample, measurement and processing

### A-01: Circular conductivities from THz-TDS

**Check.** Standard two-analyzer, two-polarity analysis with a substrate reference and the thin-film formula. The formula is the usual Tinkham form and the two channels agree at 0.1 T. The level of polarization mixing is not quantified (P-18), which matters for B-02 and C-02, not for the formula itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. S1–S3
- **Summary:** Standard thin-film analysis; 0.1 T channels agree.

### A-02: Hole density

**Claim (verbatim).** "The low-temperature hole density is 10^17 cm−3, consistent with the thickness-independent density reported for films from 300 nm [55] up to 1.6 µm [32]." (Sec. S1 A, p.10)

**Internal evidence.** No measurement of the density of this film is shown. The measured spectra carry far more Drude weight than 10^17 cm^-3 allows. Sum rule: ∫σ1 dω = π n e²/2m. Integrating only 0.6–2.0 THz of the 0.1 T σ+ spectrum (digitised from the vector paths of Fig. 2b; my value at 0.47 THz from a fit, 2.18×10^3, matches the quoted 2.11×10^3 Ω^-1 cm^-1) gives 0.93×10^3 Ω^-1 cm^-1·THz, so n ≥ 5×10^17 cm^-3 with m = 0.039 me (from mt = 0.027, ml = 13 mt), with no extrapolation and no model (about 4.9×10^17 after subtracting the tail of a 0.062 THz TO line, about 0.05×10^3 of the 0.93×10^3). A Drude extrapolation gives 2×10^18. From the paper's own numbers: σ_D1 = 2.11 kS/cm at 0.47 THz with γ = 0.4 THz gives σ0 = 5 kS/cm and n = σ0 m/(e²τ) ≈ 1.7×10^18 cm^-3. The other way round, n = 10^17 with µ = 10^4 cm²/Vs gives 0.16 kS/cm, 30 times less than the Drude dc value.

**Literature.** The Baydin preprint main text [C-002] states no density for its 1.6 µm film; [55] could not be opened.

**Alternatives.** A second conducting channel (interface or surface layer) or a much higher density; an error in the thickness of order 10 is not plausible (electron microscopy).

**Standard practice.** A Hall measurement of this film.

**Strongest reading.** The mobility estimate from the CR width is unaffected; the density is wrong or is not the only conducting population.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b and S2, Sec. S5, Table S4; C-002
- **Would settle it:** Hall measurement on this film, or the Drude weight quoted as n/m.
- **Summary:** The paper's own conductivity implies at least about 5×10^17 cm^-3, and about 10^18 on a Drude fit.

### A-03: Processing uncertainty from 60 windows

**Claim (verbatim).** "We use the mean conductivity over these windows, and their spread measures the processing uncertainty." (Sec. S1 C, p.11)

**Internal evidence.** All 60 windows are Gaussians with σ_t between 3.35 and 3.85 ps. A bias shared by all of them does not appear in their spread. A line of intrinsic FWHM Γ decays as exp(−πΓt), with 1/(πΓ) = 5 ps for Γ = 0.062 THz, longer than σ_t = 3.6 ps. A toy calculation (05_methods.md, Topic 1) applies the paper's window to a synthetic film whose phonon is constant and uncoupled, then fits with Eqs. S4–S6. Without a window the fit returns the input exactly; with a 3.6 ps window a 0.025 THz line is fitted as 0.064 THz, 1/q as +0.08 instead of 0, Ωp as 25.5 instead of 23 THz, and all of these drift with the cyclotron frequency alone.

**Literature.** The cited windowing paper [C-001] reports that the window length changes the lineshape ("shorter windows cause artificial broadening/attenuation") and picked 3.33 ps for a 1.6 µm film as a compromise; it does not show that this length leaves linewidths unbiased.

**Alternatives.** The window also suppresses the substrate echo (Fig. S1a), which is a reason to use one, and [C-001] judges 3.33 ps a credible compromise; but then the fit model must include the window. Fig. S1b shows that the two extreme windows change σ1 by only about 6-7% of the peak. That does not answer the point: the toy film changes by 8-15% between the same windows and still carries a common width bias near 0.04 THz. The toy is not a quantitative match to the data (05, Topic 1).

**Standard practice.** Fit the windowed model to the windowed data, or show parameters versus σ_t over a factor of several (P-16).

**Strongest reading.** The spread measures sensitivity to a ±7% change of window length only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. S1 C, Fig. S1; C-001
- **Would settle it:** Refit with the model transmission convolved with the same window (or remove the echo and use a long record) and show Γp, q^-1, νp versus σ_t.
- **Summary:** Windows differing by ±7% cannot measure the bias common to all of them, which a toy model shows is large.

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
