# Group B: Photon swaps

### B-01: One-, two- and four-photon conversion

**Claim (verbatim).** "We activate the conversion of one, two, or four photons of a high-Q mode into a single photon of a lossy mode." (Abstract; Fig. 2c-e)

**Internal evidence.** The dashed lines sit at the voltages computed from independently measured ωa, ωb (7.3, 1.1 and 17.9 µV), and the dips follow them. Every order has the same slope dωJ/dω, so the identification rests on the offset. Review calculation: with the design g4 = EJ φa⁴φb/48h ≈ 2.3 kHz at EJ/h = 0.5 GHz, a weak probe with the memory in vacuum would give a dip of order 10⁻⁵ in |r|, far smaller than the visible line in Fig. 2e. A strong probe that populates the memory could account for this, but the probe power is not stated.

**Alternatives.** A coincidence with a spurious mode near 16.2 GHz is not excluded by a second observable; the offset match makes the four-photon reading the natural one.

**Standard practice.** Probe power and a line-strength estimate would be normal (P-10). 'High-Q' here means Q ≈ 8×10⁴, which the paper calls well below the state of the art (S VII A).

**Strongest reading.** Claim holds as a spectroscopic observation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-e
- **Summary:** Buffer absorption appears at the bias voltages required for n = 1, 2 and 4; the strength of the 4-photon line is not modelled.

### B-02: One-photon splitting reaches 85 MHz

**Check.** The two absorption branches are separated by about 80 to 90 MHz at |cos| = 0.2, consistent with design g1. Evidence: Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The two absorption branches are separated by about 80 to 90 MHz at |cos| = 0.2, consistent with design g1.

### B-03: Critical-coupling fit values

**Claim (verbatim).** "yields a swap rate g1 c /2π = 4.8 MHz and a Josephson-frequency linewidth σJ /2π = 1.5 MHz." (p. 3; Fig. 2b)

**Internal evidence.** Review calculation: numerical Gaussian convolution of Eq. (S6), which reproduces Eq. (S7), with κb/2π = 85 MHz, κa/2π = 0.05 MHz, σJ/2π = 1.5 MHz and g1/2π = 4.8 MHz gives |r(0)| = 0.31. The data point is about 0.04 and the plotted curve reaches about 0 (read from Fig. 2b, ±0.02). A zero needs g1/2π ≈ 6.3 MHz at σJ/2π = 1.5 MHz, or σJ/2π ≈ 0.86 MHz at g1/2π = 4.8 MHz. The same code reproduces the three circle fits of Fig. S8 from their quoted g1.

**Severity.** σJ comes independently from the emission linewidth (Sec. III C), g1 has a design estimate (p. 3), and the swaps are shown directly in Fig. 2a, c-e. A corrected g1c leaves every conclusion standing.

**Alternatives.** The fit may have used a different κb or σJ from the quoted ones; σJ varied between 1.1 and 1.5 MHz (S III C), which gives |r(0)| ≥ 0.14, still not the plotted value.

**Standard practice.** State all fit parameters and residuals (P-11).

**Strongest reading.** A single-photon swap with g1 of a few MHz and noise of order 1 MHz gives critical coupling near this flux; the quoted pair of values does not reproduce the plotted fit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (S7), Fig. 2b; paper: Fig. S8
- **Would settle it:** Publish the fit parameters, data and code for Fig. 2b; re-run the fit.
- **Summary:** Eq. (S7) at these values gives |r| ≈ 0.31 on resonance, not the near-zero dip plotted.

### B-04: Agreement with two independent estimates

**Claim (verbatim).** "This measured rate agrees both with the value" (p. 3)

**Internal evidence.** The formula follows from Eq. (S7) with w(z0/√2σJ) ≈ 1. At these values w is about 0.77, and the exact zero is at g1/2π ≈ 6.3 MHz (review calculation). The design estimate 5.9 MHz (7.1 MHz if the SQUID asymmetry ε = 0.016 is included) is closer to 6.3 than to 4.8.

**Alternatives.** None.

**Strongest reading.** All estimates are of the same order, within about 30 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; paper: Eq. (S7)
- **Would settle it:** State the exact critical-coupling condition.
- **Summary:** The 5 MHz value is a small-coupling approximation; solving Eq. (S7) exactly gives 6.3 MHz.

### B-05: Supplementary swap-rate fits

**Claim (verbatim).** "We find g1 /2π = 3 ± 1 MHz, g1 /2π = 6 ± 1 MHz" (Fig. S8 caption)

**Internal evidence.** Fig. S8 gives g1/2π = 3, 6, 10 MHz at |cos| = 0, 0.058, 0.110. Fig. 2a and g1 ∝ |cos| give about 42.5 MHz at 0.20, hence about 23 MHz at 0.11 (branches separated by about 45 MHz there, read from Fig. 2a, ±8 MHz). The design formula gives 27 MHz. With g1 = 10 MHz < κb/4 = 21 MHz no splitting would be resolved, but Fig. 2a resolves one. Fig. S8b is also near critical coupling at |cos| = 0.058, while the main text places critical coupling at 0.024.

**Severity.** No conclusion of the paper uses the Fig. S8 values: the splitting is read from Fig. 2a and g2max is fitted to the decay traces (Sec. VIII B).

**Alternatives.** Flux labels in the Fig. S8 caption could be wrong, or the circle data could be from a cooldown with a different flux calibration; neither is stated.

**Standard practice.** One flux calibration used consistently (P-14).

**Strongest reading.** The circle fits are consistent with Eq. (S7) as fits; their flux assignment conflicts with Fig. 2a.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: Fig. S8
- **Would settle it:** Reconcile the flux values of Fig. S8 with the flux axis of Fig. 2a.
- **Summary:** At |cos| = 0.110 the fit gives 10 MHz, while Fig. 2a shows a splitting implying about 23 MHz.

### B-06: Probe photons converted into 2 and 4 memory photons

**Claim (verbatim).** "confirming the conversion of probe photons into 2 and 4 memory photons." (p. 3)

**Internal evidence.** Energy matching identifies the order. No memory-side measurement of pairs or quartets is made for this claim.

**Alternatives.** As for B-01.

**Strongest reading.** Supported through the voltage of the resonance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-e
- **Summary:** Lines follow the energy-matching conditions; memory photon number is not measured directly.

### B-07: Three-photon swap masked

**Claim (verbatim).** "however, its effect on the buffer spectroscopy is masked by a bright 1-photon swap between the buffer and the 3/4-wavelength mode of the memory resonator" (p. 3)

**Internal evidence.** No figure in the main text or supplement shows it.

**Alternatives.** Not testable here.

**Strongest reading.** Nothing can be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, no figure
- **Would settle it:** Show the spectroscopy at 2eV = 3ħωa − ħωb.
- **Summary:** No data for the three-photon bias point are shown.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
