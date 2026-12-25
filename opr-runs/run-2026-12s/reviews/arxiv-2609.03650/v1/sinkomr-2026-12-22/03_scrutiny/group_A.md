# Phase 3: Group A, Method and benchmark

### A-01: flank method

**Check.** Ref. [20] [C-012] measures current noise on the sides of Coulomb peaks and checks near the peak maximum that the signal is charge noise. Fig. 1(b,c) shows the same geometry here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-012
- **Summary:** The flank method is established; Connors et al. use it on Si/SiGe dots.

### A-02: integrated noise as a metric

**Claim (verbatim).** "This quantity does not require the noise to follow a strict 1/f γ spectrum, since it integrates over the measured PSD Sµ (f ), and hence accounts for nonlinearities in the spectrum. This makes σµ a robust metric for comparison." (p. 2, Eq. (1))

**Internal evidence.** Eq. (1) integrates from 1/Tm to fs. Neither value is given, and fs is above the Nyquist frequency of a trace sampled at fs. The median fit (S1 = 1.35 µeV²/Hz, γ = 0.97) integrated from 1/60 s to 1 kHz gives about 4 µeV; the median of the 85 plotted σµ values is 6.5 µeV (vector reading of Fig. 3). The difference must come from parts of the spectrum the power law does not describe.

**Literature.** No outside source is needed.

**Alternatives.** Amplifier or shot noise at high frequency, or drift at low frequency, would enter σµ; the main text does not say that a floor is subtracted.

**Standard practice.** State cut-offs and floor handling (P-11, P-23).

**Strongest reading.** σµ is a model-free summary of the measured PSD for a stated band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 3
- **Would settle it:** Tm, fs and PSDs at flank, peak top and blockade with σµ recomputed after floor subtraction.
- **Summary:** σµ avoids assuming 1/f but depends on unstated cut-offs and on any noise floor in the PSD.

### A-03: median amplitude

**Claim (verbatim).** "Across an ensemble of measurements covering various tuning configurations, we extract a median charge-noise amplitude at 1 Hz" (p. 2; abstract)

**Internal evidence.** The 85 circle markers of Fig. 3 (19 + 26 + 11 + 29), read from the vector graphics, have median S1 = 1.38 µeV²/Hz, so 1.17 µeV/√Hz. The 10-90 band (0.41 to 2.24 µeV/√Hz) is stated. The line in Fig. 2 is labelled "mean" although caption and text say median. No uncertainty is given on the median, and the number of spectra is not in the main text. Medians of the individual sweeps range from about 0.72 to 2.2 µeV/√Hz, so the value depends on the mix of sweeps.

**Literature.** Not needed for the measured value.

**Alternatives.** A current-noise floor would raise S1 where the slope is small; the peak-top trace in Fig. 1(c) is noisy and no floor subtraction is described. This would raise, not lower, the quoted value.

**Standard practice.** An uncertainty, n and the floor treatment (P-3, P-19, P-23); none changes the order of magnitude.

**Strongest reading.** A device-1 median near 1.2 µeV/√Hz with a factor of a few spread.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Summary:** The 85 plotted operating points give 1.17 µeV/√Hz, matching 1.16.

### A-04: within the reported range

**Claim (verbatim).** "Our value for S1 places bilayer graphene well within the reported range." (p. 3; abstract)

**Internal evidence.** Fig. 2 shows literature points from about 0.08 to 7.5 µeV/√Hz around the BLG value.

**Literature.** Ref. [10] [C-006] states that GaAs, SiMOS, Si-donor and Si/SiGe dots show 0.1 to 10 µeV/√Hz at 1 Hz. The record of [10] carries a correction notice that was not read. Ref. [23] [C-013] gives 57.1 µeV²/Hz (7.6 µeV/√Hz), matching the upper GaAs point.

**Alternatives.** Differences in extraction between works can shift points by factors of a few, which the paper says; the claim is only of range.

**Standard practice.** Complete.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-006
- **Summary:** 1.16 lies inside the 0.1-10 µeV/√Hz range that the cited review states.

### A-05: not elevated despite fabrication

**Claim (verbatim).** "The observed agreement indicates that low-frequency electrostatic fluctuations are not elevated in BLG despite its distinct fabrication process" (p. 3)

**Check.** Fig. 2 supports this at order-of-magnitude precision. The paper itself cautions that device-to-device comparisons of single points are uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** At the factor-of-a-few level the BLG value is not higher than typical literature values.

### A-06: platform largely unexplored

**Check.** The abstract of Ref. [52] [C-002] calls the origin and magnitude of BLG charge noise largely unexplored. No wider search was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Ref. [52], the other recent BLG noise study, says the same of BLG charge noise.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
