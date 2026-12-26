# Group C: Coherent-tone results

### C-01: Coherent deamplification depth and bands

**Claim (verbatim).** "we observe deamplification exceeding 25 dB locally and greater than 10 dB over continuous signal-idler mode-separation bands up to the 1 GHz limit of our acquisition system." (Abstract)

**Internal evidence.** Fig. 7c traces reach about -27 dB. Tuning 2 is below -10 dB from about 12 to 982 MHz (97 % of positive separations). Fig. S.4 reaches -26 dB after rotation (about -18 dB raw).

**Literature.** Not needed for the observation.

**Alternatives.** Values beyond the ideal -15 dB need processes outside the ideal model; the paper says so.

**Standard practice.** P-12: each frequency uses its own phase (Fig. 7d spans about 96-105 degrees), as the caption states, so the band is not what one fixed setting gives.

**Strongest reading.** The claim as written, with "at the optimal phase for each frequency".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 7c, S.4b
- **Summary:** At the per-frequency optimal phase the traces support both figures; this is mean-field transfer, not noise squeezing.

### C-02: Probe sweep gives independent control

**Check.** Figs. 5-7 show independent sweeps of θ and Δ with a phase-coherent source. Novelty of sweeping a probe was not separately established or refuted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5-7
- **Summary:** The sweeps over phase and separation are shown.

### C-03: Sharp breakdown in both modalities

**Claim (verbatim).** "We demonstrate each modality undergoes a sharp breakdown above a critical pump setting" (Abstract)

**Internal evidence.** Coherent tone: Fig. 5c and Fig. S.4 show deamplification collapsing within about 1 dB above the optimum. Vacuum: Fig. 8 has -46.2 and -45.7 dBm only. The higher setting is above the pump-off level over much of the band but below it at small separations.

**Literature.** None needed.

**Alternatives.** A smooth loss-driven degradation, or a change of optimal LO phase with pump power (App. E notes the axes rotate with pump), would also raise the noise at a fixed θ.

**Standard practice.** A critical setting needs a sweep; two points cannot show sharpness.

**Strongest reading.** Coherent deamplification breaks down sharply; vacuum noise in the monitored port rises between two nearby pump powers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Fig. 8a; Fig. 8f
- **Would settle it:** Vacuum squeezing spectra at several pump powers spanning the optimum.
- **Summary:** A sharp breakdown is shown for the coherent tone; vacuum data have only two powers 0.5 dB apart.

### C-04: Coherent tuneup finds the squeezing point

**Claim (verbatim).** "provide a rapid method for selecting the pump, bias, and phase conditions required for squeezing." (Sec. VII; also Sec. III)

**Internal evidence.** The vacuum run uses G and θ taken from coherent measurements. No vacuum data at other settings show that these are optimal. Coherent deamplification exceeds the ideal value by over 10 dB and the paper says it does not establish equal vacuum squeezing, so the proxy does not track squeezing quantitatively.

**Literature.** The loss model [C-007] links gain to squeezing but omits the processes the paper invokes for the excess.

**Alternatives.** The chosen point may be far from the squeezing optimum.

**Standard practice.** P-10.

**Strongest reading.** The coherent tone is a practical way to choose a starting point at which sub-vacuum noise was then seen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI D; Fig. 8
- **Would settle it:** Map vacuum squeezing against pump power, pump frequency and θ and compare its optimum with the coherent-tone optimum.
- **Summary:** Used to pick a point; never shown that the coherent optimum is the vacuum optimum.

### C-05: Ripple causes the oscillations

**Claim (verbatim).** "Oscillations in the optimal deamplified quadrature gain and optimal phase result from the squeezer gain ripple and corresponding signal-idler gain asymmetry." (Fig. 6 caption)

**Internal evidence.** Sec. VI C calls the correspondence nontrivial and the microphysics unconfirmed. Sec. VI D reports a flatter response on a device with less ripple. No gain spectrum of the first-stage device is shown.

**Literature.** Nothing further.

**Alternatives.** Reflections between components and phase ripple.

**Standard practice.** P-12.

**Strongest reading.** Ripple is a likely contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. VI D
- **Would settle it:** Overlay the measured signal and idler true gains of the same device and tuning on Fig. 6g.
- **Summary:** Plausible and supported by the lower-ripple second device; no ripple trace is shown.

### C-06: Gain ratio decides deamplification

**Claim (verbatim).** "when the linear gain ratio Gi,+ /Gs,+ is greater than unity deamplification is impeded or destroyed" (Fig. 7 caption)

**Internal evidence.** Fig. 7c shows collective quadrature gains only; the ratio is not plotted or defined from data.

**Literature.** Nothing further.

**Alternatives.** Asymmetry of the response between positive and negative separation could come from phase ripple or reflections.

**Standard practice.** P-7.

**Strongest reading.** Deamplification differs strongly between the two tunings and between separation signs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c
- **Would settle it:** Plot measured Gi/Gs against separation next to the deamplification.
- **Summary:** Neither signal nor idler gain is shown separately.

### C-07: Breakdown at lower power for larger separations

**Claim (verbatim).** "larger mode separations (≳ 100 MHz) break down at lower pump powers (∼ 3 dBm lower than in Fig. 5)" (Sec. VI B, p. 8)

**Internal evidence.** Only the 60 MHz sweep (Fig. 5) is shown.

**Literature.** Nothing further.

**Alternatives.** Device-to-device or tuning differences.

**Standard practice.** P-8.

**Strongest reading.** Reported, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI B
- **Would settle it:** Show the power sweeps at several separations.
- **Summary:** The sweeps behind the statement are not shown.

### C-08: Excess coherent deamplification

**Claim (verbatim).** "deamplification beyond -15 dB, sometimes in excess of -25 dB, indicates that the ideal coherent-transfer model alone is insufficient; it does not establish an equal amount of vacuum-noise squeezing." (Sec. VI D, pp. 10-11)

**Internal evidence.** With amplified gain near 15 dB, Eq. 4 allows -15 dB; traces reach -27 dB.

**Literature.** None needed.

**Alternatives.** Gain extraction errors at deep nulls would not change the caution.

**Standard practice.** P-7.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7c; Eq. 4
- **Summary:** The bound follows from Eq. 4 and the traces exceed it; the caution is correct.

### C-09: Excess also seen in Josephson TWPAs

**Claim (verbatim).** "deamplification in excess of the expected value is observed with both KTWPA squeezers – which has also been observed in Josephson junction TWPA squeezers [31]." (Sec. VI D, p. 10)

**Internal evidence.** Cited only.

**Literature.** [31] reports a 56 dB phase-sensitive extinction ratio; a search of its text found no statement that deamplification exceeds the ideal value [C-001]. It could be implicit in a figure.

**Alternatives.** Implicit in the extinction ratio.

**Standard practice.** P-7.

**Strongest reading.** [31] reports a large extinction ratio.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Point to the figure or passage of [31] that shows it.
- **Summary:** No explicit statement of excess deamplification was found in the cited paper.

### C-10: Two-level-system origin of excess nonlinearity

**Claim (verbatim).** "Excess nonlinearity from two-level system defects in dielectrics for wideband parametric amplifiers are know to cause excess nonlinearities" (Sec. VI D, p. 11)

**Internal evidence.** The paper says only that these may contribute.

**Literature.** [50] supports a two-level-system nonlinearity in a Josephson parametric amplifier [C-008]; [46] addresses parasitic Josephson processes [C-009]. [51, 52] not opened.

**Alternatives.** 4WM conversion, which the paper also names.

**Standard practice.** P-6.

**Strongest reading.** Two-level systems can cause excess nonlinearity in some parametric amplifiers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008, C-009
- **Would settle it:** Cite sources that tie two-level systems to frequency conversion, or separate the two effects.
- **Summary:** [50] ties two-level loss to intermodulation in a JPA; [46] does not concern two-level systems.

### C-11: Independence from the second stage

**Claim (verbatim).** "the performance of the squeezer (the 1st-stage KTWPA) is independent of the operating state of the 2nd-stage KTWPA" (Sec. VI C, p. 10)

**Internal evidence.** Isolators are present (Fig. S.2); no comparison is shown.

**Literature.** Nothing further.

**Alternatives.** Pump leakage between stages.

**Standard practice.** P-4.

**Strongest reading.** Isolation makes it plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI C
- **Would settle it:** Show the squeezer response with the second stage on and off.
- **Summary:** Stated without data.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
