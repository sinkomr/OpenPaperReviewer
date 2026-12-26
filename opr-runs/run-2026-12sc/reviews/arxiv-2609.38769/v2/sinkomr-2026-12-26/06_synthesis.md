# Review of "Kilopixel Performance of the Kinetic Inductance Detectors for the Terahertz Intensity Mapper"

| | |
|---|---|
| Paper | arXiv:2609.38769v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures 490 frequency-isolated resonators from an 864-pixel aluminium LEKID array for the TIM long-wavelength spectrometer. The central noise result holds: median NEP goes from a floor near 1.1e-17 W/sqrt(Hz) to photon-noise scaling, and a two-term model reproduces the ten plotted medians to about 3%. The claims built on it are wider than the evidence. The text never states the sensitivity requirement, the figure and its caption put the long-wavelength limit in different places, and the paper never compares its noise floor with the single-pixel detector. The most important reason for caution on the scaling claim is that "required sensitivity" cannot be checked reliably from the paper.

**In plain language.** The authors tested many light sensors on one chip and found that, at the brightness expected in flight, most of their noise comes from the light itself, which is what one wants. The paper does not say clearly what level of performance was required, so the statement that it is met cannot be checked with confidence. Only about half of the chip's sensors were analysed.

## 2. What the paper establishes

- Measured resonances, frequency span, coupling Q and the selection of 490 isolated resonators (A-02, A-03, A-04).
- The frequency shift with temperature and with optical load matches the single-pixel curves and the two-parameter model (B-01, B-02, C-01, C-03).
- Dark noise at the lowest load is mostly detector noise, white, with a lifetime roll-off in the example detector (B-06, D-01).
- Noise rises with load and follows photon scaling; most detectors are photon dominated by 400 fW; the median floor is about 1.1e-17 W/sqrt(Hz) (D-02, D-04, D-05, D-06). The NEP does not depend on the thermal model (D-11) or on a lifetime correction (D-12).
- A median effective efficiency of about 0.67 for the stated power model (E-01); the 90% absorption figure is the group's design value (E-04).
- Simultaneous multitone readout with published de-confusion methods (F-03, F-06).

The use of measured responsivity with measured noise, the single-tone cross-check and the photon-noise calibration of efficiency are sound methods.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The requirement that is said to be met is not defined (D-08)

Section V says nearly all detectors satisfy the long-wavelength requirement. The text gives no value, loading or reference plane. Fig. 5's "LW Limit" line reads 1.54e-17 W/sqrt(Hz). The median total NEP is 1.79e-17 at 103 fW and 2.28e-17 at 206 fW, and photon noise alone at 206 fW (1.97e-17) exceeds the line, so it can only limit detector noise. Read that way the claim is probably right: the detector floor is 1.1e-17 and the lowest-load distribution lies almost entirely below the line, which matches the group's earlier qualitative requirement that detector noise be sub-dominant [C-010]. But the caption places the specification on the floor line (D-10), where only about half the detectors would pass, and no pass count is given. Resolution: state the requirement and the fraction of yielded detectors meeting it.

#### I-2: Scaling without loss of sensitivity is shown only for a selected subset and without a like-for-like comparison (A-05, F-01, F-02)

490 of 864 pixels (490 of 759 yielded) are analysed, chosen for frequency isolation; no coverage map or behaviour of the rest is shown. The optical runs use an amplifier and attenuator added after the flight RFSoC, and the number of simultaneous tones is not given. The paper compares response curves with the single pixel but not noise. A TIM preprint cited by the paper ([5]) quotes the single-pixel result as 3.5e-18 W/sqrt(Hz) at 250 mK, photon limited at 100 fW [C-005]; the median here is 3.1 times higher. This is not a demonstrated degradation: the single-pixel paper could not be opened [C-007], and if that number was referred to absorbed power at 40% efficiency it would be 8.8e-18 incident. The same preprint reports array noise in Sxx comparable to the single pixel [C-005]. The narrower statement established is that a large isolated subset of one array reaches photon-dominated noise at flight-like load. Resolution: same-convention NEP for single pixel and array, and noise with the full tone comb.

#### I-3: The dissipation response does not follow the Mattis-Bardeen curve (B-03)

The abstract and conclusion say the thermal and optical response are consistent with Mattis-Bardeen theory. The frequency shift is. The quality-factor change in Fig. 2 (right) is 0.48e-5 at 250 mK against 1.05e-5 predicted, and 1.77e-5 at 280 mK against 3.08e-5. Since the dQ to df/f ratio is 2*S1/S2 (about 0.18 here), rescaling the kinetic-inductance fraction or gap does not remove it. The body reports the "dampening" and suggests readout power, without a test. Resolution: restrict the statement to the frequency response, or measure dQ at low tone power.

## 4. Minor and cosmetic points

- Sec. III: "6 x 10^-13 W" for the 3.5 K dark load should be about 6 x 10^-15 W (B-05).
- Sec. IV A gives 3.5-7.5 K; Fig. 5 shows 3.65-8.00 K, ten loads (C-04).
- Eq. 3 lacks a left-hand side and N_m is not given; powers are consistent with two polarizations; about 16% of the modelled band power at 5.5 K is above the TM01 cutoff (C-05).
- "15%" detector contribution is an amplitude excess; by noise power it is about 23% (D-07).
- The forecast cited for sufficiency assumes subdominant detector noise and gives no 15% threshold (D-09).
- 776 resonances against 759 KIDs is unexplained (A-01).
- Readout-power explanation, negligible readout generation, amplifier share, tracking benefit and absence of TLS noise are asserted or shown for one detector (B-04, F-07, B-07, C-02, D-03).
- Losses in the waveguide are one untested option (E-02). The 40% predecessor efficiency could not be checked (E-03).
- The attribution of outliers to readout and analysis is not shown: Sec. V names three failure modes without counts (F-04). The no-redesign conclusion also rests on Fig. 5 and stands.
- Collisions are clearly a challenge; the ranking of challenges is not quantified (F-05).
- Cosmetic: the abstract prints the NEP unit as W sqrt(Hz); Eq. 10 adds K where K^2 is meant, and the text refers to Eq. 9 for terms of Eq. 10; Fig. 4 is described as fractional-frequency spectra but plots NEP; reference [11] has garbled names and year; "multiflare" and "two-flare" horn are both used.

## 6. References

[13] supports the analysis used; [5] supports the de-confusion statement; [12] supports a readout-power interaction but not negligible generation; [2] supports sufficiency only in part. [3] (J23), [11], [4] and [16] could not be opened, so statements that depend on them are unverified. [11] is cited for a TLS spectral shape that its title does not suggest.

## 7. Methods

- Power calibration: photon-noise cross-check is good; mode count, thermometry and uncertainty are missing.
- Noise and responsivity: sound construction with a two-readout comparison; tone powers and fit failures unreported.
- Selection: a clear rule; no cut-flow or coverage figure.
- Thermal analysis: a good predictive test on dQ that the data do not pass.
- Benchmarks: requirement and single-pixel NEP comparison missing.
- No uncertainties on K or efficiency; no data or code statement.

## 8. What would settle the open questions

1. State the long-wavelength requirement and count the yielded detectors that pass at flight load.
2. Compare single-pixel and array detector NEP under one power convention.
3. Measure noise with all yielded tones on, using the flight signal chain.
4. Tabulate excluded and outlying detectors by cause, with a focal-plane map.
5. Sweep tone power and remeasure dQ(T).
6. State N_m, thermometry and passband, with an uncertainty on P_inc.

Items 1-5 address the Major findings. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Thermal and optical response follow Mattis-Bardeen | established in part |
| D-04: Transition from GR floor to photon scaling | established |
| D-05: Majority photon-limited by about 400 fW | established |
| D-06: Median detector NEP | established |
| D-08: Detectors meet the LW requirement | established in part |
| E-01: Median optical efficiency | established |
| F-01: Sensitivity retained on scaling | established in part |
| F-02: Behaviour persists with flight readout | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Resonance count and yield | 1 | Partially Supported | Minor | Medium |
| A-02 | Resonance frequency span | 1 | Supported | none | High |
| A-03 | Coupling quality factor | 1 | Supported | none | Medium |
| A-04 | 490 isolated resonators | 1 | Supported | none | High |
| A-05 | Representativeness of the sample | 2 | Partially Supported | Major | Medium |
| B-01 | Frequency shift agrees with single pixel | 1 | Supported | none | Medium |
| B-02 | Fit at fixed kinetic inductance | 1 | Supported | none | Medium |
| B-03 | Thermal and optical response follow Mattis-Bardeen | 2 | Partially Supported | Major | High |
| B-04 | Cause of the weak dQ evolution | 2 | Unsupported | Minor | Medium |
| B-05 | Stated dark loading power | 1 | Contradicted | Minor | High |
| B-06 | Dark noise is dominated by generation-recombination | 2 | Supported | none | Medium |
| B-07 | Amplifier noise contribution | 1 | Unsupported | Minor | Medium |
| C-01 | Optical response agrees with single pixel | 2 | Supported | none | Medium |
| C-02 | Tracking reduces spread | 2 | Unsupported | Minor | High |
| C-03 | Two-parameter responsivity model | 1 | Supported | none | High |
| C-04 | Blackbody temperature range | 1 | Contradicted | Minor | High |
| C-05 | Incident power calculation | 1 | Partially Supported | Minor | Medium |
| D-01 | Lowest-load spectra consistent with GR noise | 2 | Supported | none | Medium |
| D-02 | White noise rises with temperature | 1 | Supported | none | High |
| D-03 | No TLS or 1/f contribution | 2 | Partially Supported | Minor | Medium |
| D-04 | Transition from GR floor to photon scaling | 1 | Supported | none | High |
| D-05 | Majority photon-limited by about 400 fW | 2 | Supported | none | Medium |
| D-06 | Median detector NEP | 2 | Supported | none | Medium |
| D-07 | Detector share of noise at flight loading | 2 | Partially Supported | Minor | High |
| D-08 | Detectors meet the LW requirement | 2 | Partially Supported | Major | Medium |
| D-09 | Sensitivity sufficient for science | 2 | Partially Supported | Minor | Medium |
| D-10 | Caption position of the LW line | 1 | Contradicted | Minor | High |
| D-11 | Sensitivity result independent of thermal model | 1 | Supported | none | High |
| D-12 | Lifetime correction negligible | 1 | Supported | none | High |
| E-01 | Median optical efficiency | 2 | Supported | none | Medium |
| E-02 | Additional losses, perhaps waveguide | 2 | Partially Supported | Minor | Medium |
| E-03 | Improvement over predecessor | 2 | Cannot Evaluate | Minor | Low |
| E-04 | Expected absorber efficiency | 1 | Supported | none | Medium |
| F-01 | Sensitivity retained on scaling | 2 | Partially Supported | Major | Medium |
| F-02 | Behaviour persists with flight readout | 2 | Partially Supported | Major | Medium |
| F-03 | Using simultaneous readout | 1 | Supported | none | Medium |
| F-04 | Outliers come from readout and analysis | 2 | Unsupported | Minor | High |
| F-05 | Remaining challenges | 1 | Partially Supported | Minor | Medium |
| F-06 | De-confusion methods published | 1 | Supported | none | High |
| F-07 | Readout-power quasiparticles negligible | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hailey-Dunsheath et al.: arXiv:2311.03586 | full_text | confirmed |
| C-002 | Janssen et al.: arXiv:1311.2429 | full_text | confirmed |
| C-003 | de Visser et al.: arXiv:1306.4992 | full_text | confirmed |
| C-004 | de Visser et al.: arXiv:1306.4238 | full_text | confirmed |
| C-005 | Liu et al.: arXiv:2407.17381 | full_text | confirmed |
| C-006 | Liu et al.: arXiv:2211.09351 | full_text | confirmed |
| C-007 | Janssen et al.: doi:10.1007/s10909-022-02830-9 | metadata | unverified |
| C-008 | Gao et al.: doi:10.1007/s10909-007-9688-z | metadata | unverified |
| C-009 | Nie et al.: doi:10.1007/s10909-022-02755-3 | metadata | unverified |
| C-010 | Vieira et al. (TIM collaboration): arXiv:2009.14340 | full_text | confirmed |
| C-011 | Bracks et al.: doi:10.3847/1538-4357/ae75b5 | full_text | confirmed |
| C-012 | R. Nie: https://www.ideals.illinois.edu/items/127488 | none | unverified |
| C-013 | J. Zmuidzinas: doi:10.1146/annurev-conmatphys-020911-125022 | none | unverified |

## Appendix C: Limits of this review

- J23 [3], the references [4], [11], [16] and [10] were not opened. Publisher pages returned errors and two repository hosts were refused by the network settings.
- Sources read on arXiv were read as preprints, by searching for the relevant passages.
- Values from Figs. 2 and 5 were read from renders (about 2% on NEP medians).
- The power-integral, mode and efficiency estimates assume a flat 0.78 transmission, nu = 0.81 THz and a recombination factor of 1.17.
- No data or supplementary material are available.
