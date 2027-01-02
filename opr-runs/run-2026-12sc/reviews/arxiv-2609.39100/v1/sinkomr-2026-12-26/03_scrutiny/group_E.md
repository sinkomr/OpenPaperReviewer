# Phase 3: Group E, Readout white noise

### E-01: Open-SQUID white noise

**Claim (verbatim).** "We observe white noise performance of roughly 34 pA Hz−1/2 for the dark stare scan, and roughly 35 pA Hz−1/2 for the on-sky CMB scan." (§6.3.1; Fig. 11)

**Internal evidence.** Fig. 11 labels 33.97 and 34.78 pA/√Hz; the spectra sit on those lines. One UFM.

**Literature.** Dutcher et al. [C-005] find module readout distributions peaking at 35 pA/√Hz.

**Alternatives.** Spikes are excluded from the white-level estimate by the median.

**Standard practice.** Adequate.

**Strongest reading.** As written, for one UFM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11; C-005
- **Summary:** Fig. 11's labels and spectra agree with the text.

### E-02: Knee under scanning

**Claim (verbatim).** "these changes do not appreciably impact the computed knee frequency." (§6.3.1)

**Internal evidence.** (13.80/33.97)^(1/0.52) = 0.18 Hz; (5.62/34.78)^(1/0.88) = 0.13 Hz. Scanning steepens the index and raises the 0.01 Hz level but does not raise the knee. Both knees are above the 0.1 Hz of the readout requirement in [C-002], but the white level there is half the 65 pA/√Hz of that requirement, which raises the knee. In absolute terms the fits give about 57 (dark) and 55 (on sky) pA/√Hz at 0.1 Hz, against about 92 for a spectrum with 65 pA/√Hz white noise and a 0.1 Hz knee, so these data do not show the low-frequency requirement being missed.

**Literature.** McCarrick et al. [C-002] state the 0.1 Hz requirement.

**Alternatives.** One UFM and one scan of each kind.

**Standard practice.** Adequate for the comparison made.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Summary:** Knees of 0.18 and 0.13 Hz; the fit labels recompute to these.

### E-03: Spike contribution

**Claim (verbatim).** "While we observe a large number of spikes, we find that they are narrow in frequency space and therefore make a small contribution to the signal’s variance." (Fig. 11 caption)

**Internal evidence.** Many lines between 1 and 100 Hz reach several hundred pA/√Hz, about 10 times the floor, i.e. 100 times in power per bin. Width alone does not settle the integral; tens of such bins at a few mHz each could add from a few percent to order unity of the white-noise variance in the science band (rough estimate).

**Literature.** None.

**Alternatives.** Plotted extremes overlay many channels, so a typical channel may be much lower.

**Standard practice.** Variance claims are shown by integrating.

**Strongest reading.** The spikes are narrow; their total variance is not quantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11
- **Would settle it:** Integrate each spectrum with and without the spike bins and quote the ratio.
- **Summary:** No integrated variance with and without the spikes is given.

### E-04: Median readout NEI

**Claim (verbatim).** "We measure a median readout white noise of 68.1 pA Hz−1/2 ." (§6.3.2; Fig. 13)

**Internal evidence.** Fig. 13 peaks near 60 pA/√Hz with a long upper tail, consistent with a median near 68. Johnson term at 200 mK with R_N = 8 mΩ: sqrt(4 k_B × 0.2 / 8.4e-3) = 36 pA/√Hz; a 10% error in T or R_N moves the result by about 1 pA/√Hz. 37 UFMs are used and the other two are not explained.

**Literature.** Satterthwaite et al. [C-004] reported 57.3 pA/√Hz on 16 UFMs by a similar method; the change is not discussed.

**Alternatives.** Residual non-readout noise in the normal state would raise the value.

**Standard practice.** P-2: an uncertainty or module spread would be expected.

**Strongest reading.** As written, for 37 UFMs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13
- **Summary:** The histogram is consistent with the median; no uncertainty is given.

### E-05: Readout noise meets specification

**Claim (verbatim).** "readout noise-equivalent current consistent with pre-deployment specifications." (Abstract; §6.3.2 ("performing as expected"))

**Internal evidence.** §6.3.2 names a target of 65 pA/√Hz, taken by McCarrick et al. from map-noise specifications, and reports a median of 68.1, 5% higher, with no uncertainty or module spread. Fig. 13 shows readout at a percent level of on-sky noise.

**Literature.** McCarrick et al. [C-002] draw the baseline requirement as white noise below 65 pA/√Hz with a 0.1 Hz knee (Fig. 5). Their Sec. 4 states what it serves: readout may reduce mapping speed by less than 18%, a target of 10% on total detector noise. With their design detector noise of 160 pA/√Hz, 68.1 adds sqrt(1 + (68.1/160)²) − 1 = 8.7%, inside 10% (the limit is about 73). Satterthwaite et al. [C-004] treat 65 as a level to be below, goal 45.

**Alternatives.** The 3 pA/√Hz excess would need T or R_N wrong by about 30% to come from the Johnson subtraction alone; other calibration errors were not assessed.

**Standard practice.** P-13: the readout knee of detector-coupled channels is not compared (the open-SQUID data are discussed under E-02).

**Strongest reading.** The median is about 5% above the nominal 65 pA/√Hz and within the noise-degradation budget from which the requirement derives.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §6.3.2; paper: Fig. 13; C-002
- **Summary:** 68.1 is 5% above the nominal 65 pA/√Hz but meets the noise budget behind it; the text should say so.

### E-06: Q degradation explanation

**Claim (verbatim).** "this may be due in part to the fact that resonator quality factor has been shown to decrease upon coupling to detectors (D. Dutcher et al. 2026)." (§6.3.2)

**Internal evidence.** 68.1 against about 34 pA/√Hz is a factor of two on noise amplitude. The open-SQUID value is from one UFM and the 68.1 from 37.

**Literature.** Dutcher et al. [C-005] confirm a Q_i decrease on coupling (9%, UHF modules) but state it has a negligible effect on noise; they also mention a different, 4–8 GHz design in which Q_i nearly halved and noise rose substantially. McCarrick et al. [C-002] saw no Q_i degradation in their prototype.

**Alternatives.** Module-to-module spread, pickup through the TES loop, residual Johnson or other detector-circuit noise, or a different tone setting. None is tested.

**Standard practice.** P-5.

**Strongest reading.** Q falls somewhat on coupling; it is not shown to account for the noise difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-002
- **Would settle it:** Readout NEI against measured Q_i for the same channels before and after coupling, in the field.
- **Summary:** The cited work reports a 9% Q drop with a negligible effect on noise.

### E-07: Attenuation optimization

**Claim (verbatim).** "We performed this optimization once following the installation of the detector modules and readout system to the LATR, and we use the attenuations which produce the minimum measured white noise for all subsequent data acquisition." (§6.3.2; Fig. 12)

**Internal evidence.** Fig. 12: minimum about 66 pA/√Hz at (18, 24), rising to 74 at the ends. The text says the minimum total attenuation and then calls it 'this maximal value'.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Summary:** Fig. 12 shows a smooth minimum for one band.

### E-08: Percent-level contribution

**Claim (verbatim).** "Figure 13 shows that that readout is on the order of a percent-level contribution to overall on-sky in-transition noise." (§6.3.2; §7)

**Internal evidence.** The on-sky histogram peaks near 380 pA/√Hz with a tail; a median near 450 gives (68.1/450)² = 2.3% of variance, 1.2% of amplitude. Even at 350 it is under 4% of variance.

**Literature.** McCarrick et al. [C-002] budgeted a larger readout fraction.

**Alternatives.** Detectors in the low tail of on-sky noise receive a larger share.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13
- **Summary:** (68/400 to 500)² is 2 to 3% of the variance, about 1% of the amplitude.

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
