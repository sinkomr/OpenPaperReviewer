# Group A: Detector, data and threshold

### A-01: Segmented detector

**Check.** Fig. 1 shows the diced wafer and a resonator map (57 identified resonators of 60), matching the description and the source paper [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Description agrees with Fig. 1 and the source paper.

### A-02: Exposure inputs

**Check.** The source reports the same 290 h, 15 dice and two main dice [C-001]; 2 x 0.34 g = 0.68 g.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the source paper and the arithmetic.

### A-03: Quoted background level

**Check.** The cited paper reports (6.8 ± 0.4) x 10^4 DRU with ±0.1 x 10^4 systematic from 600 eV to 2 keV [C-001]. Whether the spectrum replotted here has that level is judged in B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited source states this value.

### A-04: Energy calibration

**Claim (verbatim).** "The energy of the events is given by the amplitude of vfilt in the time domain, after a calibration procedure based on X and γ-rays peaks induced by the internal lead shield [21]." (Measurement section, p. 4)

**Internal evidence.** The paper gives one sentence and no number, spectrum of the lines, or uncertainty.

**Literature.** The cited work [C-001] describes a preliminary LED calibration that the lead lines cross-check to better than 10%, with fitted response factors 0.90 (die 47) and 1.02 (die 49). An earlier run of the same group quotes an 8% systematic on the LED calibration [C-005]. The lines used lie at 10 keV and above, more than 60 times the threshold.

**Alternatives.** A scale error moves every event and the signal spectrum relative to the threshold; nothing in the paper excludes a shift of several per cent at 0.155 keV, or shows how the new multi-channel filter was recalibrated.

**Standard practice.** Calibration uncertainty carried into the result (P-9). A simple recalculation (methods topic 1) gives about 15-20% in coupling at 1 GeV/c2 and up to about 40% near 0.55 GeV/c2 for a ±10% scale shift. These change no conclusion but belong on the limits.

**Strongest reading.** A calibration exists and is validated at the 10% level; it is LED-based with a lead-line cross-check.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Measurement section, p. 4; C-001; C-005
- **Would settle it:** State the energy-scale uncertainty at 0.155-0.6 keV for each die under the new filter, and repeat the limits with the scale moved by it.
- **Summary:** The scale is LED-based, checked by lead lines at 10 keV and above; its roughly 10% uncertainty is not stated or propagated.

### A-05: New filter lowers the threshold

**Claim (verbatim).** "In order to increase the sensitivity to light DM, a new analysis technique to lower the energy threshold based on a multi-dimensional channel filtering is implemented." (Introduction, p. 2; Measurement section, p. 4)

**Internal evidence.** The filter is written out and resolutions of about 31 eV are quoted; the claimed gain over the previous analysis is about 9%.

**Literature.** A two-channel noise-correlated optimum filter of this kind is documented and lowers the baseline resolution [C-004]. The previous analysis of the same data set its threshold at 225 eV, the lowest energy where negative (noise) triggers were not comparable with real triggers [C-001].

**Alternatives.** On the paper's own 9%, resolution alone would move 225 eV to about 205 eV, the rest coming from adopting "roughly 5 times the baseline resolution". Using the source's "~6 times" (about 37 eV, see A-07), resolution and criterion contribute about equally. The online acquisition used a 4.5 sigma trigger [C-001], which an offline filter cannot undo.

**Standard practice.** A lowered threshold is normally shown with an efficiency curve and a noise-trigger rate at the new value (P-11). Neither is shown.

**Strongest reading.** The multi-channel filter improves the baseline resolution; the 155 eV analysis threshold follows partly from a changed criterion, which the paper states (p. 4). The missing efficiency demonstration is carried by A-08.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Measurement section, p. 4; C-001; C-004
- **Would settle it:** Show trigger and selection efficiency versus energy from 0.1 to 0.6 keV under the new filter, and the negative-trigger spectrum after it.
- **Summary:** The filter improves resolution; part of the drop from 225 to 155 eV (most of it, on the paper's 9%) is a different threshold criterion.

### A-06: Baseline resolution values

**Claim (verbatim).** "In particular, the resolution is (31.25 ± 0.05) eV and (30.95 ± 0.05) eV on the two main dice respectively" (Measurement section, p. 4)

**Internal evidence.** No noise histogram is shown. The values are plausible against the 33 eV quoted for one die with the single-channel filter [C-001].

**Literature.** The source validates the energy scale only to better than 10% [C-001], about 3 eV here, sixty times the quoted error.

**Alternatives.** The quoted error can be a statistical width error; it cannot be the uncertainty of the resolution in eV.

**Standard practice.** Uncertainty should include calibration (P-9).

**Strongest reading.** The filtered noise width is about 31 eV on both dice, with an energy-scale uncertainty of several per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Measurement section, p. 4; C-001
- **Would settle it:** Quote the resolution with the calibration uncertainty included, and show the noise distributions.
- **Summary:** The ±0.05 eV is a fit error; the eV scale itself is known to about 10%.

### A-07: Size of the improvement

**Claim (verbatim).** "with an improvement of ∼ 9% with respect to the previous analysis [21]" (Measurement section, p. 4)

**Internal evidence.** The paper gives only the new values.

**Literature.** The cited paper gives 33 eV for die 47 [C-001] (5-6% above the new values) and implies an average near 37 eV from "~6 times" at 225 eV (an improvement of about 17%). Neither reproduces 9%, and die 49 is not given.

**Alternatives.** The earlier value may come from a different calibration or processing that is not stated.

**Standard practice.** A comparison needs both numbers (P-8).

**Strongest reading.** The new resolutions are about 31 eV; the size of the gain cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Measurement section, p. 4; C-001
- **Would settle it:** A table of per-die resolution before and after, on the same calibration.
- **Summary:** The cited paper does not give the two earlier per-die resolutions.

### A-08: 155 eV threshold

**Claim (verbatim).** "The detector combines a highly segmented monolithic silicon target with phonon-mediated kinetic inductance detectors, reaching an energy threshold of 155 eV." (Abstract; Measurement section, p. 4; Fig. 2)

**Internal evidence.** Fig. 2 plots points from 155 eV; 155 eV is 4.98 to 5.0 times the quoted resolutions. After noise subtraction the first bin is (3.0 ± 0.8) x 10^6 DRU on one die and (-0.5 ± 0.6) x 10^6 on the other, a difference of 3.5 standard errors between nominally equivalent channels.

**Literature.** The same data had threshold 225 eV under a noise-trigger criterion [C-001]. The acquisition triggered at 4.5 sigma of a single-channel matched filter [C-001]; with sigma of 33 eV (die 47) that is about 150 eV, so the trigger would still be turning on at 155 eV. Efficiencies are referred to [C-001], whose Fig. 11 shows a flat combined trigger and analysis efficiency from LED pulses down to about 0.23 keV, under the earlier filter and selection; it shows nothing near 155 eV.

**Alternatives.** Residual noise triggers or a falling trigger efficiency would both shape the first bins. Every plotted point, including the lowest, is an integer count times one common factor (1.06 x 10^4 DRU), so no energy-dependent efficiency correction appears in Fig. 2.

**Standard practice.** A threshold is normally demonstrated with an efficiency curve and a noise-rate estimate at that energy (P-11, P-12).

**Strongest reading.** An analysis window starting at 155 eV was used; detector performance at that energy is not yet demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Measurement section, p. 4; paper: Fig. 2; C-001; C-005
- **Would settle it:** Trigger and selection efficiency measured down to 155 eV, and per-die positive- and negative-trigger spectra around threshold.
- **Summary:** The 155 eV cut is applied, but efficiency there is not shown and the first bin is noise-affected, with the two dice disagreeing.

### A-09: Exposure

**Check.** 290 h x 0.68 g = 8.22 g days, so 3.79 is an efficiency of 46%, in line with the quoted ~50% and the source's >45% [C-001]. Fig. 2 points are integer counts over exactly this exposure. The ±0.04 is statistical only, as the paper says; a note that a trigger-efficiency systematic is not quoted (see A-08).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic and the Fig. 2 normalisation agree with the value.

### A-10: Noise subtraction

**Claim (verbatim).** "The contribution of noise over-fluctuations on the event rate, which can be estimated by triggering on under-fluctuations [34], has been statistically subtracted from the energy spectrum." (Measurement section, p. 4)

**Internal evidence.** Only the first-bin results are given. The limit section says the observed events are used unbinned and all are treated as signal candidates.

**Literature.** Negative triggering to estimate noise false positives is used in [C-005].

**Alternatives.** If the unsubtracted events enter the limit it is conservative and the subtraction affects only Fig. 2; if events were removed, a background model has entered a limit described as needing none.

**Standard practice.** The subtracted rate and its use should be stated (P-11).

**Strongest reading.** A negative-trigger subtraction was applied to the plotted spectrum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Measurement and limit sections, pp. 4-5; C-005
- **Would settle it:** State how many events were subtracted per bin and per die, and whether the list given to the optimum interval method includes them.
- **Summary:** The method is established, but how a binned subtraction enters an unbinned limit is not stated.

## Group A summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-08, A-09
- Registry changes made in this phase: none
