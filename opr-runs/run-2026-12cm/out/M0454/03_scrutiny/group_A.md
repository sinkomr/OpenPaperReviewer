# Phase 3: Group A: Probe dynamics, detection model and conditions

C-008 is the authors' own Zenodo dataset; recomputations below use its spreadsheets.

### A-01: Spin populations carry temperature

**Claim (verbatim).** "Temperature-dependent spin-exchange collisions map the bath temperature onto the internal spin populations of the probe atoms." (Abstract, p. 1)

**Internal evidence.** Fig. 2 shows the |-3> population completing near 0.5 s (TOF 630 nK) against about 1.2 s (975 nK); the deposited data give |-3> fractions of 1.00 and 0.52 at 0.505 s and 1.00 and 0.92 at 1.2 s [C-008].

**Literature.** The same Cs-Rb mechanism was used for thermometry in [C-001] and the unidirectional exchange is reported in [C-003].

**Alternatives.** Bath density also changes with temperature, so populations encode the product of rate coefficient and density; the paper models both, with Nb from TOF.

**Standard practice.** Met: two temperatures shown with full time series (P-22).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001; C-003
- **Summary:** Hot and cold baths give clearly different population trajectories.

### A-02: Rate model reproduces the dynamics

**Claim (verbatim).** "the modeled probabilities accurately reproduce the observed dynamics, as shown by the solid lines in Fig. 2." (Sec. II A, p. 4)

**Internal evidence.** Solving the rate chain with the rates deposited for the Fig. 2(b) inset and the measured initial populations reproduces both datasets to 1.3-1.5 atoms rms out of 27-29. In both, a temperature about 10-20 % below TOF fits better; the Nb behind the inset rates is not stated, so this is not treated as a finding [C-008].

**Literature.** [C-001] reports the same kind of model with scattering cross sections from coupled-channel theory.

**Alternatives.** A compensating error in density and temperature would also give agreement at one temperature.

**Standard practice.** A residual or reduced chi-square per dataset would quantify the agreement (P-23); optional for this claim.

**Strongest reading.** Qualitative agreement without fitted parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Agreement is visible; no residual measure is given.

### A-03: Error bars in Fig. 2

**Claim (verbatim).** "Error bars show Poissonian uncertainties." (Fig. 2 caption, p. 4)

**Internal evidence.** Caption and Sec. II A: each point is a mean of 15 images, so the Poisson standard error is sqrt(n/15). For the first point of the hot dataset n = 24.57 gives sqrt(24.57/15) = 1.28 atoms; the deposited error is 3.67. A single-image Poisson error would be sqrt(24.57) = 4.96. For other points the ratio to sqrt(n/15) runs from 1.7 to 7.9, and points with n = 0 carry errors near 1 [C-008].

**Alternatives.** The bars may include the uncertainty of the loss rescaling, or a small-count convention; neither is stated.

**Standard practice.** The error recipe should be stated (P-5).

**Strongest reading.** The bars are an uncertainty of unstated construction, larger than the Poisson standard error.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption; C-008
- **Would settle it:** The formula used for the error columns of the deposited figure_02 and figure_10 files.
- **Summary:** Deposited errors are 1.7 to 8 times the Poisson standard error of a 15-image mean.

### A-04: Intermediate-state populations

**Claim (verbatim).** "the intermediate states |2⟩ to |−2⟩ are transiently populated, reaching maximum fractional populations of 0.2 to 0.3." (Sec. II A, p. 3)

**Internal evidence.** Fig. 3(c) shows q0 peaking near 0.17. With the deposited rates the model maxima for |2> to |-2> are 0.16-0.26, and the data maxima 0.13-0.28 [C-008].

**Strongest reading.** Intermediate states reach about 0.13 to 0.28.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); C-008
- **Would settle it:** State the range per state.
- **Summary:** Maxima are about 0.13 to 0.28 across states and datasets, not 0.2 to 0.3.

### A-05: Reverse process suppressed

**Claim (verbatim).** "an energy level splitting that is about five times larger than the mean collision energy at the mean temperature of the probing interval." (Sec. II, p. 2)

**Internal evidence.** Q_SE = mu_B*B/4 = (1.400 MHz/G x 0.460 G)/4 x h = h x 161 kHz = k_B x 7.7 uK. Mean collision energy 1.5 k_B x 1 uK = k_B x 1.5 uK. Ratio 5.1. Fraction of Maxwell-Boltzmann collisions above Q_SE: about 0.15 % at 1 uK and 1.6 % at 1.5 uK.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Recomputed ratio is 5.1.

### A-06: Bath density range

**Claim (verbatim).** "This corresponds to mean bath densities of ⟨nb ⟩r = (0.54–1.58) × 1012 cm−3 ." (Sec. II A, p. 2)

**Internal evidence.** The paper states <nb> proportional to Nb T^(-3/2) with Nb = 6.6(3)e3. From 500 to 1500 nK that is a factor 3^1.5 = 5.2; the quoted range spans 1.58/0.54 = 2.9. The quoted widths give a volume ratio (2.9/1.6)^2 x (42/24) = 5.7. In the deposited Fig. 9 image the widths after 7 ms are 52 um (z, which reproduces 579 nK) and 77 um (x). If x holds the trap axis, its initial width is sqrt(77^2 - 52^2) = 57 um, against the stated 24 um at the cold end [C-008, C-006].

**Alternatives.** The densities may be an overlap with the probe distribution, or Nb may differ between temperatures; neither is stated. Imaging resolution could widen a cloud but would act on both axes.

**Standard practice.** The density formula, trap frequencies and probe distribution are needed (P-21, P-22). Rates are proportional to density, so a density error moves the inferred temperature.

**Strongest reading.** The bath density is of order 1e12 cm^-3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A; paper: Fig. 9(a); C-008
- **Would settle it:** Trap frequencies, the formula for <nb>, and Nb per dataset.
- **Summary:** The range does not follow the T^-3/2 scaling and sizes the paper gives.

### A-07: Likelihood describes the statistics

**Claim (verbatim).** "a minimal likelihood model accounting for fluctuations of the total probe atom number already successfully described the measurement statistics" (Sec. IV, p. 16)

**Internal evidence.** Eq. 7 takes the count as Poisson with mean mu*q, with mu measured without the bath. Sec. II A says three-body losses decay the total probe number and that the plotted data are rescaled to the tau = 0 total; the deposited Fig. 2 totals are exactly constant. Nothing says whether the loss enters mu in the likelihood or whether counts are rescaled before inference. No histogram test, dispersion test or goodness-of-fit of Eq. 7 is shown; the Fig. 2(a) inset is a histogram with no model overlay. Its deposited counts (30 shots, one setting) have mean 25.6 and variance 16.4, ratio 0.64: no sign of over-dispersion, but too few shots and settings to test Eq. 7 [C-008].

**Literature.** [C-001] computes a three-body loss rate of 0.66 Hz (lifetime 1.5 s) for similar conditions, comparable to the 0-1.2 s interaction times.

**Alternatives.** Fluctuations of Nb, of the initial polarisation and of detection efficiency would broaden the count distribution and make posterior widths too small.

**Standard practice.** A dispersion test of repeated shots, and the loss term written into Eq. 7 (P-18, P-19).

**Strongest reading.** The model is a plausible first description; its adequacy is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II A; paper: Sec. II B 1; C-001; C-008
- **Would settle it:** Variance over mean of the raw counts at fixed settings, and the loss correction used in the likelihood.
- **Summary:** No test of the count statistics is shown, and probe loss in the likelihood is not described.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
