# Group A: Samples, transport and heating

### A-01: PXRD and EDS confirmation

**Check.** The only evidence is Figs. S1-S4, which were not supplied (arXiv listing has no ancillary files). The polymorph is relevant: p. 3 calls the C2/m (monoclinic) phase o-TaS3 and says so openly; the related work cited as ref. 46 uses the same naming [C-013].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; C-013
- **Would settle it:** Release of Figs. S1-S4 with the refined space group and lattice parameters.
- **Summary:** Evidence is in supplementary figures that are not available.

### A-02: Room-temperature spectra and crystallinity

**Claim (verbatim).** "The well-identifiable Raman-active modes are observed, confirming the crystallinity and structural quality of the samples." (Sec. II, p. 5; Fig. 1d-f)

**Internal evidence.** Fig. 1d-f shows clear peaks for o-TaS3 and (TaSe4)2I. The NbSe3 spectrum (Fig. 1f) has noise comparable to several fitted components (179, 185 cm-1), while features near 52 and 262 cm-1 are not among the shaded fits.

**Literature.** Mode assignments are cited to earlier work; not checked mode by mode.

**Alternatives.** Components of the NbSe3 fit could be fits to noise; a spectrum from the bulk source crystal, or a longer integration, would decide.

**Standard practice.** No integration time, resolution or fit window is given (P-2, P-8).

**Strongest reading.** Raman modes of the three compounds are visible; the NbSe3 spectrum does not by itself establish all nine fitted modes or a level of structural quality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** A higher signal-to-noise NbSe3 spectrum with the fit residual.
- **Summary:** Modes are visible, but the NbSe3 spectrum is too noisy to support all fitted components or to grade structural quality.

### A-03: Nonlinear I-V in all three

**Check.** Figs. 3a, 3c, 4a and 5a each show current rising above the low-bias line. For NbSe3 the excess is smallest: 20.2 uA at 120 mV against about 17 uA extrapolated (about 19 %). Transport is two-terminal (Methods), so the voltages include contact drops; this does not remove the nonlinearity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3-5
- **Summary:** All plotted I-V curves depart upward from their low-bias lines.

### A-04: Threshold measured under illumination

**Check.** Stated on p. 8 and p. 10. No dark comparison is shown, which the claim does not need. No criterion for extracting Vth is given (P-19); thresholds are read from departure from a straight line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Summary:** Stated clearly; the thresholds in Figs. 3-5 are the ones used to normalise the Raman data.

### A-05: Joule heating of o-TaS3

**Claim (verbatim).** "we estimate a temperature rise Δ𝑇 below 1 K. This small increase indicates that Joule heating is negligible and cannot account for the observed phonon softening response." (Sec. II, p. 10)

**Internal evidence.** Recomputed with the paper's values: R_T = (Tox/kox + 1/G)/(L W) = (3.0e-7 + 6.7e-8) m2K/W / (2.25e-10 m2) = 1.63e3 K/W; P = 0.75 V x 95 uA = 71 uW; dT = 0.12 K. The 95 uA point lies beyond the I-V range in Fig. 3a (230 mV).

**Literature.** Not cited for a specific result.

**Alternatives.** The one-dimensional model ignores poor contact of a 150 um exfoliated wire with the substrate, contact heating and a suspended section. An RT frequency near 281 cm-1 (Fig. 1d) against about 290 cm-1 at 100 K suggests roughly -0.045 cm-1/K (a reading of this review, not a calibration), so a 1-3 cm-1 softening would need tens of kelvin, far above the estimate. Softening is already present at 2.5 Vth (0.25 V), where the power is smaller still.

**Standard practice.** A measured temperature (Stokes/anti-Stokes or the Si peak under bias) would be better (P-17).

**Strongest reading.** Self-heating is very unlikely to produce the o-TaS3 softening. The estimate says nothing about NbSe3 or (TaSe4)2I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 9-10
- **Summary:** The estimate reproduces (about 0.12 K) with a margin of orders of magnitude.

### A-06: Laser heating of about 6 K

**Check.** The evidence is Fig. S8, not supplied. The calibration was made on o-TaS3 only (Methods), so it does not give the temperature of the NbSe3 or (TaSe4)2I devices.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 10, 20
- **Would settle it:** Fig. S8 and the same calibration for the other two devices.
- **Summary:** Fig. S8 is not available, and the calibration covers one material.

### A-07: Laser heating as a constant offset

**Claim (verbatim).** "its contribution represents a baseline temperature offset rather than a bias-dependent heating effect." (Sec. II, p. 10)

**Internal evidence.** Incident power was held constant (p. 20). Absorbed power depends on the optical response, which the paper itself says changes with bias (p. 17, F_opt(V)).

**Literature.** The (TaSe4)2I study cited as ref. 29 reports about 30 K of heating inferred from Raman shifts in its in situ measurement [C-005]; a different sample and power.

**Alternatives.** A bias-dependent absorption would give a bias-dependent laser temperature. For o-TaS3, a few per cent change on a 6 K rise is negligible; for the other two devices no rise is measured.

**Standard practice.** P-17, P-18.

**Strongest reading.** Constant incident power removes drive-power changes as a cause; it does not by itself show constant temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 10, 17, 20; C-005
- **Would settle it:** Temperature from the anti-Stokes ratio or the frequency calibration at several biases in each device.
- **Summary:** Constant incident power is not constant absorbed power when the paper argues optics change with bias; the effect on o-TaS3 is small.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
