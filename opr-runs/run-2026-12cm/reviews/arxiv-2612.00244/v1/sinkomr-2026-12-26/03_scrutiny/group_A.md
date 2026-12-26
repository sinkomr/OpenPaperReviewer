# Group A: bulk susceptibility

### A-01: six-lobed pattern

**Check.** Fig. 1b shows six equal lobes in parallel and cross configurations, rotated by 30° from each other, for both materials. This is what a normal-incidence D3 (001) face and a GaAs (111) face should give (cos² 3θ and sin² 3θ) (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The pattern shown has the expected symmetry.

### A-02: bulk intensity ratio 2.6 ± 0.4

**Check.** Five crystals are stated. Petal lengths in Fig. 1b give about 3.1 ± 0.2 if the radial axis is linear in intensity; the panel has no radial labels and may show one crystal, so this is compatible with the quoted spread. The meaning of ± 0.4 is not stated (P-14, P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the one pattern shown; basis of the uncertainty not stated.

### A-03: χxxx = 460 ± 60 pm/V

**Claim (verbatim).** "we estimate χxxx = 460 ± 60 pm/V for AgCrP2 Se6 at this wavelength" (p. 3)

**Internal evidence.** The arithmetic holds: (2.6/4.76)^½ × 620 = 458 pm/V, and relative errors (0.4/2.6 and 0.9/4.76, halved, in quadrature) give ± 56. Eq. 1 is the correct semi-infinite limit of the paper's own Green's-function model (checked numerically) (P-4, P-20). The film data disagree: with the same model, thick flakes need 0.99 χGaAs (614 pm/V), all flakes 0.85 (527), and the two surface fits 1.06 (657) and 0.95 (589). I rebuilt the model, fitting n and k of the film to the solid curve of Fig. 2a (n = 3.51 + 0.39i at 800 nm, 3.10 + 1.14i at 400 nm; SiO2 108 nm). It reproduces that curve, gives the Eq. 1 factor 4.78 (paper 4.76) and predicts a bulk ratio of 2.63 at 460 pm/V but 4.7 at 614 pm/V, against 2.6 ± 0.4 measured. The two routes therefore differ by 33% in χ. The same follows from the paper's own Eq. 1 without any rebuild: (4.76 ± 0.9) × 0.99² = 4.7 ± 0.9 against 2.6 ± 0.4, about 2σ with the index uncertainty counted in full. The indices are fitted here because the paper's are in the SI.

**Literature.** The GaAs value carries its own uncertainty. A later paper quotes d36 = 310 ± 50 pm/V at 800 nm from Bergfeld and Daum [C-003], that is χ = 620 ± 100 pm/V, or 16%. The original [C-002] was read only as an abstract. The same later paper's own measurement is d36 = 267 ± 20 pm/V (χ ≈ 534), which would put AgCrP2Se6 near 400 pm/V. The ± 60 omits this term; adding it in quadrature (12% and 16%) gives about ± 95 pm/V (P-18).

**Alternatives.** Surface quality, tilt or roughness of bulk crystals could lower the bulk ratio; a 50x against 10x objective or power dependence (A-05) could shift the film ratios. Nothing in the paper tests either.

**Standard practice.** A second route to the absolute value, tabulated indices and a full error budget including the reference. The second route exists (films) and does not agree.

**Strongest reading.** |χxxx| at 800 nm is several hundred pm/V, about 460 from bulk crystals and about 530 to 660 from film fits, with an uncertainty of at least ± 20%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3 Eq. 1, p. 4, Fig. 2 caption, Fig. 3c; C-003
- **Would settle it:** an absolute measurement of bulk and thick flakes with the same objective and power, with n and k tabulated and the GaAs uncertainty carried.
- **Summary:** The films need up to 33% more than bulk, and the error bar omits the GaAs reference uncertainty.

### A-04: χxyz/χxxx

**Check.** The measurement and analysis are only in the SI, which is not available (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** the SI off-normal data and fit.
- **Summary:** Evidence is in supplementary material that was not supplied.

### A-05: no saturation up to 3 mW

**Claim (verbatim).** "Linearity of the log-log plot indicates that SHG conversion is not saturating at the laser powers tested, up to 3 mW." (Fig. 1c)

**Internal evidence.** The plot is straight with no roll-over, but the exponent is 1.77, not 2, with no uncertainty; (2 − 1.77)/2 = 11.5%, as stated (P-19).

**Literature.** Not needed.

**Alternatives.** A constant sub-quadratic exponent can come from a background in the detector (pump leakage or luminescence, exponent ≤ 1), heating, or power-dependent absorption. No spectrum of the 400 nm signal is shown and no filtering is described.

**Standard practice.** A spectrum at 400 nm and an exponent with error, for AgCrP2Se6 and GaAs. If GaAs gives 2.0 and the flake 1.77, the ratio scales as P^−0.23, about 15% for a factor of two in power.

**Strongest reading.** No knee is seen up to 3 mW.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** background-subtracted power series with exponent uncertainty, and a detected spectrum.
- **Summary:** Straight line, but sub-quadratic and unexplained.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
