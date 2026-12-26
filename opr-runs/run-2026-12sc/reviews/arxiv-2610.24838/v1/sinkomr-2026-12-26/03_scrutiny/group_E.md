# Group E: Headline results

### E-01: input losses over the full band

**Claim (verbatim).** "We repeat the analysis across the IF band and multiple LO tunings which provides a frequency-resolved characterisation of the input losses over the full band." (Abstract)

**Internal evidence.** Fig. 6a gives TRF,eff from 281 to 359 GHz; the receiver is described as covering about 220-375 GHz and the measurement focus as 275-375 GHz. No loss (fraction or dB) of the receiver input is given anywhere: the only transmission spectrum is that of an added window (Fig. 7c). TRF,eff includes T1/GRF (Eq. 8).

**Literature.** [C-003]: quantum noise and mixer match contribute to the intersecting temperature. [C-005]: the method tends to overestimate input noise.

**Alternatives.** Part of TRF,eff and of its rise with frequency (about 28 to 45 K) could come from mixer terms rather than optics.

**Standard practice.** Convert to loss with a stated model and bound the non-optical terms (P-20).

**Strongest reading.** A frequency-resolved spectrum of the effective input-referred noise temperature over 281-359 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 8, Fig. 6a; C-003; C-005
- **Would settle it:** A bound on the mixer terms at several frequencies, then loss versus frequency.
- **Summary:** It gives effective input noise over 281-359 GHz, not input loss over the receiver band.

### E-02: reproducible framework

**Claim (verbatim).** "Our implementation turns the straight-line technique into a reproducible framework for receiver characterisation and relative optical-loss comparison in low-loss front-end configurations." (Abstract)

**Internal evidence.** No repeat measurement is reported. The Fig. 7a reference TRF and the Fig. 6a TRF are for what the paper presents as the same receiver, yet traced values differ by 6.4 K on average over 282-358 GHz (7.7 K below 325 GHz); for example at 300 GHz 28.0 K against 21.5 K. The paper does not say whether the runs differ in date, optics or processing. The pair-rejection rule, the iteration parameters of Eq. 11 and the pump setting behind Tnoise are not given, and there are no code or data. A relative comparison of two configurations is demonstrated (F-04); the same window can also be characterised from the plain Y-factor noise temperature with the same formula [C-007].

**Literature.** [C-007] used Y-factor differences for the same kind of window.

**Alternatives.** The 6 K difference could be a real optical change between runs; then the paper needs to say so.

**Standard practice.** Repeatability with and without reconnection (P-6, P-17) and a complete recipe (P-2).

**Strongest reading.** An automated, largely described procedure that compared two configurations in one paired measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6a and 7a, Secs. II-B to II-E; C-007
- **Would settle it:** Repeated reference measurements, an explanation of the Fig. 6a/7a difference, and the analysis code.
- **Summary:** Reproducibility is not tested, and two presented spectra differ by about 6 K unexplained.

### E-03: TRF = 33 K

**Claim (verbatim).** "using the full pump set over the 4–16 GHz IF range, the median extracted effective input contribution was TRF = 33 K, with a closure value of 4.1 K" (Sec. III)

**Internal evidence.** The median of the Fig. 6a smoothed curve is 33.6 K. No uncertainty is given. The Fig. 7a reference spectrum has a median of 25.5 K over 282-358 GHz. Calculation: a common compression c of the hot-load power moves TRF from 30 to about 30.2 K (c = 0.1 %) or 31.6 K (c = 1 %); a 1 K error of the 77 K load moves it by about 1.5 K. Neither is discussed (P-21, P-22).

**Literature.** [C-005], [C-003].

**Alternatives.** Run-to-run change; systematic load or compression errors; mixer terms.

**Standard practice.** Value with an uncertainty budget (P-3, P-4).

**Strongest reading.** 33 K is the median effective temperature of the Fig. 6 data set, with unknown uncertainty of at least several kelvin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** D-02
- **Basis:** paper: Figs. 6a, 7a
- **Would settle it:** Repeats and a systematic budget, and the relation of the Fig. 6 and Fig. 7 runs.
- **Summary:** It is one data set's median; another reference spectrum in the paper gives about 25 K.

### E-04: median DSB noise temperature

**Claim (verbatim).** "the median measured Tnoise,DSB was 57.0 K" (Sec. III)

**Internal evidence.** The traced median of Fig. 6a is 57.7 K. Eq. 5 depends on the pump setting i, which is not stated (by Eq. 5, Tnoise = b/m is the Y-factor result of that pump line). Calculation from the extreme lines of Fig. 3a (P* about 1575 pW): slope 84.4 pW/K gives about 49 K, slope 25.5 pW/K about 92 K.

**Literature.** Not needed.

**Alternatives.** Probably the optimum or a median pump setting.

**Standard practice.** State the operating point (P-14).

**Strongest reading.** 57 K at an unstated pump selection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 5, Figs. 3a, 6a
- **Would settle it:** The pump setting or averaging rule.
- **Summary:** The number depends strongly on a pump setting that is not stated.

### E-05: input losses are a major contribution

**Claim (verbatim).** "they indicate that input losses represent a major contribution to the measured receiver noise" (Sec. III)

**Internal evidence.** 33/57 = 58 % is the ratio of the effective temperature to the noise temperature, and the paper says these "are not a noise-budget decomposition". TRF,eff includes T1/GRF, which nothing here bounds. Independent of that, the window result shows one warm element with about 3 % loss adds about 10 K (Fig. 7b), so warm and cold optics of this kind can plausibly account for a sizeable share.

**Literature.** [C-003] and [C-005], both abstracts, report non-loss contributions and overestimation.

**Alternatives.** Gain-proportional mixer noise and input match.

**Standard practice.** Compare with a loss budget of the listed optics (P-8, P-20).

**Strongest reading.** Losses contribute appreciably; the share is between unknown and the 33 K effective value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-03, E-04
- **Basis:** paper: Eq. 8, Sec. III; C-003; C-005
- **Would settle it:** A component-by-component loss budget compared with TRF,eff, or the attenuator method of [11].
- **Summary:** The 33 K is not shown to be mostly loss.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
