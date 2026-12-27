# Phase 3: Group A, Sample, instrument, calibration and statistics

### A-01: Fermi surface by single-electron ARPES

**Check.** Fig. 2b shows arcs where the parametrization of Fig. 2a puts them. The comparison is visual; Tc = 93 K is stated with no transition measurement, which is routine for crystals of known origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Constant-energy maps show the expected Bi-2212 arcs.

### A-02: Energy resolution

**Claim (verbatim).** "Our purpose-built 2e-ARPES setup combines a high-flux, 525-kHz XUV source with better than 15-meV energy resolution" (Introduction, p.2; Methods and [29])

**Internal evidence.** The Methods section contains no resolution measurement. SI Eq. (7) has a Gaussian width sigma fitted to single-electron edges at 33 K, but its value is not reported. Review fit (calculation): the markers of the eight most nodal-coloured EDCs in Fig. S1a were extracted from the PDF vectors and fitted with (A + B E) x Fermi function at 33 K convolved with a Gaussian over ±100 meV. Best sigma is about 16 meV pooled and 14-17 meV per curve (FWHM 33-41 meV); error-weighted fits give up to about 24 meV. This fit includes gaps and inelastic background and is at about 18 eV kinetic energy. Time-of-flight energy resolution normally improves at lower energy (as E^1.5 at fixed timing error), so at about 7 eV the analyzer could be several times sharper. The fit is therefore no test of the 2e figure.

**Literature.** [29] is the only support. Its accepted manuscript [C-001] reports "double photoemission energy resolution of < 25 meV", from a room-temperature TiSe2 edge fitted with a Gaussian of standard deviation 25±15 meV, at 50 kHz. The laser and repetition rate differ here, so the resolution may have improved. A corrigendum exists and was not read [C-002].

**Alternatives.** The figure may refer to one analyzer, to a standard deviation, or to the source linewidth alone; the paper does not say.

**Standard practice.** P-13 is not met: no value measured in the configuration used, no FWHM or sigma definition, no E+ and E- resolution.

**Strongest reading.** The instrument may resolve about 15 meV in some sense; the paper does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p.5-6; paper: Fig. S1a; C-001
- **Would settle it:** A Fermi-edge or nodal-edge measurement in the 2e configuration, at about 7 eV kinetic energy, with the fitted Gaussian width and its definition.
- **Summary:** No resolution measurement in the two-electron configuration is shown, and the only cited source reports under 25 meV for an earlier configuration, not better than 15 meV.

### A-03: Energy zero of the two-electron maps

**Claim (verbatim).** "We determine the photoelectron kinetic energy corresponding to the Fermi level by analyzing the Fermi–Dirac cutoff across this nodal Fermi edge on both detectors. This calibration establishes the Fermi-level reference, relative to which E1 and E2 are defined" (Results, p.3; Methods)

**Internal evidence.** Energy conservation (calculation): Ek1 + Ek2 = hv - 2Φ - binding, while the single-electron Fermi edge sits at E_F,kin = hv - Φ. The pair zero is therefore Ek1 + Ek2 = E_F,kin - Φ, and SI Table 1 takes hv/2 - Φ per electron. (For energies as measured by the analyzer, the Φ that enters is the analyzer's work function.) With hv = 22.8 eV and an assumed Φ near 4.5 eV the electrons have about 6.9 eV, against 18.3 eV in the calibration run. The paper gives neither Φ nor its uncertainty, nor the time-of-flight energy accuracy at 7 eV. An error δΦ moves E+ by δΦ (or 2δΦ, depending on how Φ enters), so tens of meV are enough to move the peak off zero.

**Literature.** The earlier instrument paper [C-001] quotes work functions of 4.6 and 4.76 eV in different contexts, a spread far above the peak width; these concern other samples or analyses and are cited only to show that Φ is not negligible.

**Alternatives.** Φ may have been measured (for example from the low-energy cutoff) but not reported.

**Standard practice.** P-3: a calibration that enters the headline position needs its procedure and uncertainty.

**Strongest reading.** The single-electron Fermi level was located on both detectors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3; paper: SI Table 1; C-001
- **Would settle it:** State the work function used, its uncertainty, and how E = 0 maps from the single-electron edge near hv - Φ to two electrons near hv/2 - Φ each.
- **Summary:** The single-electron edge does not fix the two-electron zero without the work function, which is never given, and no conversion or uncertainty is stated.

### A-04: Accidental background from pulse offsets

**Claim (verbatim).** "Because electrons from different pulses cannot originate from the same microscopic emission event, this provides a direct estimate of the uncorrelated background." (Methods, p.6; SI III.A and III.C)

**Internal evidence.** Time-of-flight window (about 0.6-1.4 µs) lies within 1/525 kHz = 1.90 µs. Recomputed from Fig. S5b markers: mean about 67,650, reduced chi-squared about 0.89, agreeing with 0.891. The grey band is ±sqrt(N) about the mean (total width 2 sigma).

**Literature.** The same offset method is described in [29] [C-001].

**Alternatives.** Slow drifts and intensity noise common to neighbouring pulses would affect l = ±1 and l = 0 alike to good approximation; l = 0 itself is not shown.

**Standard practice.** Met for the background. The excess at l = 0 is not reported (see A-07).

**Strongest reading.** The offset estimate of accidentals is sound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5; paper: SI III.C
- **Summary:** Offset subtraction is standard; the time window fits within one period and the offset totals scatter as counting noise.

### A-05: Structure of the accidental background

**Check.** Fig. S3 shows no localized feature at the origin. The judgement is visual, with an unlabelled colour scale and smoothing; no residual test is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** The six-offset map shows no localized feature, judged by eye.

### A-06: What P(2) measures

**Claim (verbatim).** "The data are analyzed using the normalized correlation measure P (2) , which quantifies the relative intensity of true coincidence events after subtraction of the uncorrelated background" (Results, p.3; Eq. (2))

**Internal evidence.** Calculation: with d = I - Iacc, P = d^2/(I + Iacc + eps). With two offsets Var(d) = 1.5 B and I + Iacc is about 2 B, so pure noise gives a mean P of about 0.75 (large counts, independent bins). This matches the floor of Fig. 3c (about 0.5-1.3). For excess S much below background, P is proportional to S^2: a Gaussian excess of width w gives a P profile of width w/sqrt(2); a Lorentzian is narrowed by sqrt(sqrt(2)-1) = 0.64. The width also depends on the signal-to-noise ratio. SI Eq. (20) uses a different denominator (N_true + 1.5 N_acc) from Eq. (2).

**Alternatives.** Fig. 4 is normalized, which does not remove the squaring.

**Standard practice.** P-6: the statistic is defined, but the unsquared excess is never shown.

**Strongest reading.** P(2) is a significance-like map of where same-pulse coincidences differ from offset coincidences.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2); paper: Fig. 3c
- **Would settle it:** Show the signed excess I - Iacc with counting errors, and fit widths to it.
- **Summary:** P(2) is a squared, noise-weighted excess: it loses sign, has a noise floor near 0.75 and does not preserve line shapes, so it is not a relative intensity.

### A-07: Sign and size of the excess

**Claim (verbatim).** "The features analyzed in this work correspond to a positive excess of same-pulse coincidences before the difference is squared." (Methods, p.6)

**Internal evidence.** Fig. S5b plots only l = 1 to 10 (about 67,650 each). M0 is not given, nor any count for the peak bin or per temperature.

**Literature.** [29] displays same-pulse, offset and difference histograms [C-001], so the format exists.

**Alternatives.** A negative or mixed-sign excess would give the same P(2).

**Standard practice.** P-12 and P-10 are not met.

**Strongest reading.** The statement may be true; it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p.6; paper: Fig. S5b
- **Would settle it:** Report M0, the offset mean and their difference, in the peak bin and integrated, per temperature.
- **Summary:** No signed excess, coincidence count or M0 value is shown anywhere, so neither the sign nor the size of the signal can be checked.

### A-08: Bootstrap intervals

**Check.** The procedure is described and the bands are plotted in Fig. 3c. A bootstrap of a squared statistic is biased upward near zero excess, and the bands are not shown on Fig. 4d,e.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI III.E; paper: Fig. 3c
- **Summary:** Percentile bootstrap intervals are described and plotted; they are not carried into Fig. 4.

### A-09: Repetition-rate model

**Check.** Calculation: at fixed λf, P is proportional to λf/(P_C + 1.5 λ P_S^2), which rises with f. The plotted λ values give λP_S of order 0.5, which strains the stated low-occupancy assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Eqs. (14)-(20)
- **Summary:** At fixed flux the model signal-to-noise rises with repetition rate.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-06, A-07
- Registry changes made in this phase: none
