# Phase 3: Group C, Wet phonon collection

### C-01: Wet collection efficiencies

**Claim (verbatim).** "we compute ECEs of 0.164% and 0.158% for the film and bulk states respectively" (III B, p. 3; Fig. 4)

**Internal evidence.** ECE follows from the mean response to identical laser settings and dP/dI in each state, on the stated assumption that helium does not change the mean number of absorbed photons. The orange film and bulk histograms in Fig. 4 centre at 61 eV (digitized Gaussian fit 60.5 ± 2 eV), as the construction requires. Film and bulk, two separate fills, agree.

**Alternatives.** Fewer photons reaching the chip when wet would raise the true ECE. No independent flux monitor is reported. A superfluid film or bulk helium (refractive index near 1.03) is not expected to change absorption of 3.06 eV light in silicon by anything near a factor of ten (judgement). Scattered photons absorbed directly in the metal would only raise the measured wet value, so lower the true phonon-mediated one.

**Standard practice.** A flux monitor or a second, non-wetted sensor would close P-15; this is desirable, not essential, given the optics. The quoted ±0.001 % is statistical only.

**Strongest reading.** As written, under the stated assumption.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III B; Fig. 4
- **Summary:** Follows from the measured response if the photon number is unchanged, which the optics make likely.

### C-02: Suppression by over 99 %

**Claim (verbatim).** "we show that the superfluid suppresses the collection of the phonon signal by over 99%" (Abstract)

**Internal evidence.** 1 − 0.164/19.19 = 99.15 %; 1 − 0.158/19.19 = 99.18 %. Resolution degrades by 112 (film) and 121 (bulk), matching the ECE ratios 117 and 121 to within 5 % (not an independent check: both use the transferred calibration). The same conclusion is stated as 'two orders of magnitude' in Sec. V.

**Literature.** The HeRALD calorimeter, also a QET on silicon, lost about 13 % of a 5.9 keV peak with a helium film (read from its Fig. 2) [C-003]. The geometry and film conditions differ; the paper does not discuss this.

**Alternatives.** A lower photon number when wet. The paper's Poisson calibration (App. C) would give ECE 1.67 % and 3.37 %, that is suppression by only 11.5 and 5.7. Position dependence can only inflate that ECE, so those factors are a floor that needs no assumption about photon number; the figure above 99 % needs the assumption.

**Standard practice.** One calibration method carries the number (P-9); an independent photon-flux check is the missing one.

**Strongest reading.** Over 99 % given unchanged photon delivery, which is stated in III B and physically expected.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; III B; C-003
- **Summary:** Recomputes from Fig. 4; rests on the stated and plausible equal-photon assumption.

### C-03: Wet resolutions

**Check.** Laser-off distributions with Gaussian fits. A digitized fit of the Fig. 4 histograms gives widths in the same ratio. These are laser-off widths; see G-03 for how they compare with the Fig. 8 intercepts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Shown directly by the histograms.

### C-04: Faster energy arrival

**Claim (verbatim).** "the TES impulse response pulse shape is a weak function of the fill state, while energy arrives to the tungsten TES much faster on average when wet" (III B, p. 4; Fig. 5)

Fig. 5 shows nearly identical dashed impulse responses and a much narrower wet arrival distribution. Fall times also drop (43.5 to 28-31 µs). The bottom panel applies dP/dI to the current pulses, a deconvolution although called a convolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Visible directly in Fig. 5.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
