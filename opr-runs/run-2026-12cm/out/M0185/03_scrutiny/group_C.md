# Phase 3: Group C: Spectral decomposition

### C-01: Two-part decomposition

**Claim (verbatim).** "The local tunneling spectra at 5 K near the Fermi energy on the surfaces exhibit characteristic features consisting of a co-tunneling lineshape ... and an additional central peak." (Abstract; Sec. IV)

**Internal evidence.** Fig. 6 fits five Surface#1 spectra at one position to a Fano curve plus two Gaussians. No α, β or γ fit appears anywhere, so 'on the surfaces' and 'commonly decomposed' are shown for Surface#1 only. Residuals are visible, for example at 10 nA between -12 and -6 mV, where the black curve misses the step. Fit range, E0, Γ, amplitudes and widths are not given.

**Literature.** Fano forms are the usual description of Kondo-lattice tunneling [C-006, C-007, C-008].

**Alternatives.** The same step-shoulder-step shape could come from two or three ordinary peaks or edges on a smooth background; no alternative model is compared.

**Standard practice.** Residuals, parameters and a model comparison (P-6).

**Strongest reading.** The Surface#1 spectra can be described approximately by one Fano term plus a near-zero feature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; Fig. 4(a)
- **Would settle it:** Fits with parameters and residuals for all four sites, against at least one alternative model.
- **Summary:** Only Surface#1 spectra are decomposed; no Surface#2 fit is shown.

### C-02: Subtracted central peak

**Claim (verbatim).** "By subtracting the co-tunneling lineshape, the remaining data exhibit an asymmetric peak feature, which we call the central peak." (Sec. III.2)

**Internal evidence.** The Fig. 6 caption says the yellow curve is the sum of the two Gaussians. The subtracted data are not shown. The raw spectra do show a shoulder near zero (Fig. 8(b)).

**Literature.** None.

**Alternatives.** The asymmetry depends on the background parameters.

**Standard practice.** Plot data minus Fano.

**Strongest reading.** A near-zero shoulder exists in the raw data; its isolated shape is model-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Show the background-subtracted data.
- **Summary:** The plotted 'central peak' is the fitted Gaussian sum, not the subtracted data.

### C-03: Distance dependence

**Claim (verbatim).** "On the homogeneous surface, the shape of the central peak depends on the tip-surface distance" (Abstract)

**Internal evidence.** Fig. 8(b) shows a clear, ordered change from 10 to 30 nA, and Fig. 8(c) a repeat. Digitised (about ±0.5 mV), the shoulder moves from about 0 to -2.5 mV, the fall above it from +1.5 to -1.25 mV, and the lower step from -9.5 to -6.0 mV. The structure narrows about a nearly fixed midpoint. The paper describes a change of weight between two Gaussians held at fixed positions (their widths also differ visibly between currents); the separated central peak depends on the accompanying Fano curve, whose width also changes visibly.

**Literature.** Wölfle et al. expect tip-distance-dependent broadening and hybridization [C-007].

**Alternatives.** A distance-dependent shift or width change of one feature (tip-induced potential, changed coupling) would produce the same redistribution under a fixed-position fit.

**Standard practice.** A model with free position, compared with the fixed two-Gaussian one.

**Strongest reading.** The near-EF spectral structure of Surface#1 changes systematically with setpoint current.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 8(b)
- **Would settle it:** Fit with free peak position and width; report all parameters against It.
- **Summary:** The raw near-zero structure changes and moves with distance; a change of peak shape as such is a fit-model result.

### C-04: Two Gaussians

**Claim (verbatim).** "The central peak of Surface#1 can be further decomposed into two Gaussian curves with common peak positions in the tip-surfacedistance dependent spectra." (Sec. IV; Fig. 6(b))

**Internal evidence.** The centres read from Fig. 6(b) are about -2.3 and -0.65 mV. At 5 K, thermal broadening is 1.5 meV FWHM; a 1 mV modulation adds 1.7 mV (peak) or 2.4 mV (rms), giving 2.3-2.9 mV combined. No two maxima are seen in any spectrum. At 25 and 30 nA only one component is drawn. Positions were imposed as common; two Gaussians were used, in the paper's words, 'for simplicity' (Sec. III.2). The apparent raw shoulder moves by about 2.5 mV (Fig. 8(b)), more than the separation; part of that motion may come from the changing co-tunneling background, and the fit does not separate the two.

**Literature.** Broadening formulae are standard (05_methods.md).

**Alternatives.** One asymmetric or shifting line; an asymmetry left by an imperfect background.

**Standard practice.** A unique decomposition needs a criterion the data can test.

**Strongest reading.** The central peak can be approximately parametrised by two Gaussians with common positions; this does not show that two states exist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 8(b), Sec. II
- **Would settle it:** Lower-temperature, smaller-modulation spectra resolving two maxima, or a statistical comparison with a one-peak moving model.
- **Summary:** A fit with two common Gaussians exists, but their 1.6 mV separation is below the resolution, so it shows no two states.

### C-05: Fano q

**Claim (verbatim).** "With decreasing the tip-surface distance, the fitting parameter q for the co-tunneling lineshape decreases from − 0.9 to −2.1" (Sec. III.2)

**Internal evidence.** |q| rises (the signed value falls). The blue curves also narrow: from their extrema I estimate Γ ≈ 9 meV at 10 nA and ≳5 meV at 30 nA (my reading, ±30%).

**Literature.** Theory ties asymmetry to the tunneling ratio t_f/t_c [C-006].

**Alternatives.** q, Γ, E0, a linear background and the Gaussians are correlated.

**Standard practice.** Table of parameters with uncertainties.

**Strongest reading.** The fitted asymmetry grows as the tip approaches, in this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Would settle it:** Full parameter table with covariance.
- **Summary:** Only end values are given, with no uncertainties, E0 or Γ, and the fits have visible residuals.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
