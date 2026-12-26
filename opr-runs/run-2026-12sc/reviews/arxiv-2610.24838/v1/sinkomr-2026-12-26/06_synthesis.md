# Review of "An Enhanced Intersecting-Lines Method for Optical Loss Characterization in SIS Heterodyne Receivers"

| | |
|---|---|
| Paper | arXiv:2610.24838v1 (published version: doi:10.1109/tthz.2026.3757457, not opened) |
| Notices on the paper | none found on the arXiv page or in Crossref; publisher page not opened |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper applies the SIS intersecting-lines method bin by bin to hot/cold IF spectra taken at nine pump levels and many LO tunings, reports an effective input noise temperature across 281-359 GHz (median 33 K of a 57 K DSB noise temperature), and measures the loss of an added room-temperature window. The demonstration that a window of about 3 % loss is detected holds, and its band-average transmission agrees with simulation. What does not yet hold is the step from "crossing temperature" to "input loss" with a known accuracy: the internal checks cannot see a mixer noise term proportional to gain, no uncertainty budget or repeat is given, and the reference spectrum of the window test sits about 6 K below the spectrum of Fig. 6a without explanation.

**In plain language.** The paper shows a way to estimate how much noise a very sensitive radio receiver picks up before the signal reaches its detector. It can notice when an extra piece of plastic is put in front. How accurate the absolute number is, and how much of it is really lost signal, has not been shown.

## 2. What the paper establishes

- At 305 GHz and 10 GHz IF the nine hot/cold lines meet at nearly one point; the crossing temperature is 30.1 K and the per-pump values stay within about ±1 K (C-04). The raw lines and the whole crossing cloud are shown.
- The median of pairwise crossings is a robust estimator: it is the Theil-Sen line fit of intercept against slope (calculation in C-01).
- The added window is clearly detected, at about 3 % loss on band average, using only two hot/cold configurations (F-04), with the right conversion formula (F-01).
- The closure test across adjacent tunings is a real internal test, and its failure at some tunings is reported (D-02).
- The descriptions of [8], [10] and the pump sweep are consistent with what could be read (A-05, A-06, B-02, B-04, B-05); the premises A-01 and A-02 are standard.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The crossing temperature is not shown to be input loss (C-03, E-01, E-05; also C-02)

The paper's Eq. 8 says, and its text states, that the crossing gives TRF + T1/GRF, but the abstract and conclusion still read the result as input loss. A mixer output-noise term proportional to conversion gain keeps the lines concurrent and the Fig. 4a plot straight, so those plots cannot rule it out. Fig. 4a and 4b are moreover algebraically the same statement as the crossing: lines meet at (T*, P*) exactly when b = P* - m T*. The IF calibration cancels from the temperature. The abstract's "input losses over the full band" is a spectrum of effective noise temperature over 281-359 GHz, with no loss value for the receiver input, and the conclusion that input losses are a major contribution rests on reading 33 K as mostly loss. Abstracts of Tong et al. 2008 [C-003] (quantum noise and mixer match contribute to the intersecting temperature) and Shan 2024 [C-005] (mixer output noise varies with LO power, so the method overestimates) point the same way; only abstracts were read. Resolution: an attenuator step at 4 K or a mixer model that bounds T1/GRF, and a loss budget of the optics. Until then "effective input-referred noise temperature" is what has been measured.

#### I-2: No uncertainty or repeatability for the headline numbers (C-01, E-02, E-03)

The spread of 36 strongly correlated crossings measures how well nine points lie on a line at one bin. It does not include load temperatures, compression or run-to-run change. No repeat is reported. The one internal comparison available is unfavourable: the reference spectrum of Fig. 7a lies on average 6.4 K below the Fig. 6a spectrum over 282-358 GHz (7.7 K below 325 GHz), with a tracing uncertainty of about 0.5 K. The paper does not say whether these are different runs, optics or processing. A difference of this size would change a transmission inferred against the wrong reference by about 2 % (0.3 % per kelvin), most of the window signal. The pair-rejection rule, solver settings and code are also not given. Resolution: repeated reference runs, an explanation of the two spectra, a systematic budget, and released code.

![Effective input noise temperature traced from Fig. 6a and Fig. 7a](figures/trf_fig6_vs_fig7.png)

*What to look at: the gap between the blue curve (Fig. 6a) and the green curve (Fig. 7a reference). From Figs. 6a and 7a of Joint et al., arXiv:2610.24838v1; redrawn by this review from values traced from the figure pixels and overlaid; about ±0.5 K.*

## 4. Minor and cosmetic points

- D-03: the text gives C ≃ -9.7 K at 325 GHz; Fig. 6b shows -9.3 K.
- F-02: ΔTsys is a second analysis but not independent data: by Eq. 5, Tnoise is the ordinary Y-factor noise temperature from the same spectra. It exceeds ΔTRF by about 2.5 K above 325 GHz, more than the window explains (about 0.8 K expected).
- F-03: the band means agree (0.970 measured, 0.971 simulated, 283-364 GHz), but the simulated ripple is not reproduced (correlation about 0.1-0.2) and, TRF not using the IF gain, the comparison does not check that calibration. The cited window paper reports measured transmissions [C-007], though not stated to be of the same sample.
- C-02: a gain-proportional mixer term would leave Fig. 4a straight; the paper states this term (Eq. 8).
- B-03: the stated sign of the mismatch bias on TIF has no model; the simplest model gives a bias upward. TRF is unaffected.
- A-07: Eq. 1 omits the RF-section gain carried in Eqs. 6-8.
- A-04: "access to RF/input loss" is, by Eq. 8, access to an effective temperature.
- A-03: the only support for the difficulty of direct loss measurement is a 22 GHz radiometer paper whose full text was not reached.
- C-05: no region or pump range is ever identified as invalid, and the full pump set is used although the method is said to apply only at low LO drive.
- C-06: Fig. 5a runs about 26-37 K with shading of roughly ±10 K, against the quoted 30-35 K and ±8 K.
- C-07: P* and TIF share a ripple period; no overlay is shown.
- D-01: per-bin Y-factor data are as frequency-resolved, and Fig. 6a shows at least as much structure in the noise temperature.
- D-04: unequal sideband gain and drift are also consistent with the closure failure.
- E-04: the 57.0 K depends on a pump setting that is not stated (about 49 to 92 K between the extreme lines of Fig. 3a).
- B-01: 3 × 118 GHz is 354 GHz, not 365 GHz.
- Not tied to a claim: the two dotted lines in Fig. 6a are not explained; with LOs up to 355 GHz and IF up to 16 GHz, a 366 GHz bin (Fig. 7) would not meet the stated three-tuning rule; C is not defined by an equation.

## 6. References

[8] and [10] support their use as far as their abstracts go (A-05, A-06). [11] supports the noise decomposition in part, and its abstract's warning bears directly on I-1. [9] supports the reformulation; its caveat on what the intersecting temperature contains is not carried into the paper's loss reading. [16], read as arXiv:2510.15680v1, supports the description of the window and obtains a similar transmission with Y-factor differences. [6] could not be judged from its abstract. [7] and [18] were not opened.

## 7. Methods

The raw lines, crossing cloud and closure are shown, and the DSB equal-sideband assumption is stated; these are sound practice. Gaps: gain-proportional mixer noise is not separated; no systematic budget (by calculation, a 1 K cold-load error moves TRF by about 1.5 K and 1 % hot-load compression by about 1.6 K); no null repeat of the window test; solver settings, data and code are absent.

## 8. What would settle the open questions

1. Reference, window, reference, repeated, with the spread quoted; say how Figs. 6 and 7 are related. (Smallest set for I-2 includes this.)
2. An attenuator step ahead of the mixer, or an independent mixer model, to bound T1/GRF (I-1).
3. A budget for load temperatures, compression and sideband ratio.
4. Window transmission measured independently on the same sample, compared as a band average (F-03).
5. An account of why the plain Y-factor transmission (the ΔTsys curve of Fig. 7c) and the straight-line one differ above 325 GHz, to show what the method adds for relative measurements.
6. Release of spectra and pipeline, with the pump setting used for Tnoise.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: input losses characterised over the full band | established in part |
| E-02: reproducible framework for characterisation and relative loss | established in part |
| E-03: TRF = 33 K, closure 4.1 K | established in part |
| E-05: input losses a major contribution | established in part |
| F-04: small added losses can be resolved | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | losses matter | 1 | Supported |  | High |
| A-02 | hot/cold data alone mix the contributions | 1 | Supported |  | High |
| A-03 | direct loss measurements are difficult | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | loss without calibrated IF or loss model | 1 | Partially Supported | Minor | Medium |
| A-05 | Ke and Feldman | 1 | Supported |  | Medium |
| A-06 | component loss from the change in TX | 1 | Supported |  | Medium |
| A-07 | Eq. 1 | 1 | Partially Supported | Minor | High |
| B-01 | LO coverage | 1 | Contradicted | Cosmetic | High |
| B-02 | purpose of the pump sweep | 1 | Supported |  | High |
| B-03 | direction of the mismatch bias | 1 | Unsupported | Minor | Medium |
| B-04 | mean TIF | 1 | Supported |  | Medium |
| B-05 | backend usable to 16 GHz | 1 | Supported |  | High |
| C-01 | uncertainty from the crossing cloud | 2 | Partially Supported | Major | High |
| C-02 | what Fig. 4a shows | 2 | Partially Supported | Minor | High |
| C-03 | the "complementary checks" | 2 | Partially Supported | Major | High |
| C-04 | pump independence at this bin | 1 | Supported |  | High |
| C-05 | diagnosing invalid regions | 2 | Unsupported | Minor | High |
| C-06 | values at 305 GHz | 2 | Partially Supported | Minor | Medium |
| C-07 | P* and the IF standing wave | 1 | Partially Supported | Minor | Medium |
| D-01 | structure hidden from Y-factor analysis | 2 | Unsupported | Minor | High |
| D-02 | closure rms | 1 | Supported |  | High |
| D-03 | largest closure deviation | 1 | Contradicted | Minor | High |
| D-04 | origin of the closure failure | 1 | Partially Supported | Minor | High |
| E-01 | input losses over the full band | 2 | Partially Supported | Major | High |
| E-02 | reproducible framework | 2 | Partially Supported | Major | High |
| E-03 | TRF = 33 K | 2 | Partially Supported | Major | High |
| E-04 | median DSB noise temperature | 1 | Partially Supported | Minor | High |
| E-05 | input losses are a major contribution | 2 | Partially Supported | Major | Medium |
| F-01 | transmission formula | 1 | Supported |  | High |
| F-02 | a second independent estimate | 1 | Partially Supported | Minor | Medium |
| F-03 | agreement with simulation | 2 | Partially Supported | Minor | High |
| F-04 | resolving small losses | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Blundell et al. 1992 [7] | metadata | unverified |
| C-002 | Ke and Feldman 1994 [8] | abstract | confirmed |
| C-003 | Tong et al. 2008 [9] | abstract | confirmed |
| C-004 | Tong et al. 2020 [10] | abstract | confirmed |
| C-005 | Shan 2024 [11] | abstract | confirmed |
| C-006 | Filinis et al. 2026 [6] | abstract | unverified |
| C-007 | Joint et al. 2026 [16] | full_text | confirmed |
| C-008 | López-Fernández et al. 2024 [15] | abstract | confirmed |
| C-009 | Honingh et al. 1997 [18] | none | unverified |
| C-010 | Published version of this paper | metadata | unverified |

## Appendix C: Limits of this review

- The publisher's version was not opened; only arXiv v1 was reviewed.
- The network refused nrao.edu (refs [9], [18]), amt.copernicus.org (ref [6]) and research.chalmers.se. [9], [8], [10], [11] were read as abstracts only; findings that lean on them are Medium where so marked.
- [1]-[5], [12]-[14], [17] were checked for record only, or not at all.
- Values traced from figures carry the stated reading uncertainties; no raw data are available.
- No user concerns were given.
