# Review of "Real-Time Correlation of Relaxation, Dephasing, and Two-level System Dynamics in Transmon Qubits"

| | |
|---|---|
| Paper | arXiv:2610.34485, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports co-timed T1, T2E, CPMG noise and AC-Stark TLS measurements on Ta-on-Si transmons over many days. The observation that relaxation and dephasing rise together for minutes to hours is well supported (B-01). The attribution of these joint excursions to one or a few TLS moving into resonance is established only in part, and only for relaxation: the single excursion shown with spectroscopy (dataset 7) halves T1 but changes T2E little (D-02, D-03), and no excursion with strong excess dephasing is shown with spectroscopy. The reported absence of correlation at long T1 is not shown: the fit function forces one side to be flat (B-03).

**In plain language.** The qubits sometimes get worse for a while, losing energy and losing phase information faster at the same time, and the paper shows this convincingly. It argues that a single tiny material defect drifting into tune with the qubit causes both. The data make that plausible for the energy loss in one case, but do not yet show it for the loss of phase information.

## 2. What the paper establishes

- Joint increases of relaxation and dephasing lasting minutes to hours in several datasets, measured by shot-level interleaving that removes the obvious timing artefact (A-01, B-01, B-04).
- Non-Gaussian T1 statistics with long excursions, with every dataset shown (A-03, A-04).
- A four-fold rise of low-frequency noise in one excursion, with a fitted corner near 365 kHz (C-01, C-02).
- TLS-like resonances that drift and jump, and a Lorentzian-sum model that follows the measured Gamma_1 (D-01, D-04).
- A measurement protocol that delivers these quantities on a common time axis (E-03).

The authors' own appendices report the cases that do not fit (upward-sloping spectra, stretched exponents below one), which makes the limits of the model visible.

## 3. Main problems

### 3.1 Critical

#### I-1: The dephasing excursions are not shown to come from TLS (D-03, C-04, C-05)

The abstract attributes the joint excursions to strongly coupled TLS. No spectroscopy of an excursion with strong dephasing is shown: the datasets used for Figs. 2, 3 and S9-S11 have no Stark data, and datasets 8 and 9, which do, on a qubit with deep joint excursions, are not shown (Table I, Fig. S3). In the one excursion with spectra, median T2E goes about 51, 47 to 49, and 51 to 53 us while T1 goes 404, 210, 408 us (read from Fig. S3 panel 7), leaving an excess dephasing of about 0.2 to 0.5 +/- 0.8 kHz against a 2.3 kHz rise in Gamma_1. A response as large as in the joint excursions of Figs. 3c and S10a would have shown; a smaller one is not firmly excluded, since T2E on this qubit is far below T1.

![Dataset 7: T1 halves near 27 h while T2E stays near 50 us](figures/figS3_dataset7.png)

*Compare the orange dip near 27 h with the blue trace at the same time. From Fig. S3, panel 7, of Yang et al., arXiv:2610.34485v1; cropped and resized.*

An estimate from the paper's own model says a resonance of the size seen by spectroscopy (on another qubit) is too weak to make the noise measured in Fig. 3: a weakly coupled Lorentzian resonance with excess loss L shifts the qubit by at most L/4 rad/s, about 1e3 rad/s here; switching of that size at the measured 365 kHz corner dephases at under 1 /s, against about 1.4e3 /s observed. A further low-frequency fluctuator or a different coupling would be needed (the interacting-TLS picture of Schlör et al. and Müller et al.), and the paper does not establish one. The inference from stretched exponents to "a small number" of fluctuators (C-04) is weak because the authors' single-fluctuator simulation does not give n < 1 without an unexplained shot-to-shot variation. For the Fig. 3 excursion, photon shot noise is dismissed only on the ground that it cannot relax the qubit; it is not excluded as the source of the excess dephasing, since that qubit's resonator linewidth is not given. App. E4 does argue against photons for two other excursions (C-05).

**Resolution.** Show the Stark maps during the joint excursions of datasets 8 and 9, and measure the resonator photon population during an excursion.

### 3.2 Major

#### I-2: Relaxation attribution rests on one event with a broadband component (D-02, D-05)

One excursion in one qubit supports both the mechanism and most of the variance statistics. The feature appears and disappears abruptly, which the paper reads as a jump, and the linecut and fit in Fig. 4d are from after it. Loss also rises by about 0.6 to 0.9 kHz at detunings of -9 to -5 and +3.5 to +5 MHz, read from the colour scale, with the same start and stop. The fitted broadband term in Fig. 4c falls at that time, so the fitted Lorentzians take up this rise.

![Fig. 4b around the excursion: loss rises at all detunings, not only near zero](figures/fig4b_excursion.png)

*The vertical band spanning all detunings, with the dark feature near the dashed line. From Fig. 4b of Yang et al., arXiv:2610.34485v1; cropped to about 22-34 h and resized.*

Without the excursion the model still follows Gamma_1 (r about 0.74, r_c about 0.62), so the spectroscopy does carry information; but the claim that individual TLS dominate the fluctuations needs the statistics without the event, a test of the peak-fit choices, and the other Stark datasets.

#### I-3: "Uncorrelated at long T1" is imposed by the fit (B-03)

A one-ReLU function is constant on one side for any parameters. The markers below the breakpoint in Fig. S8, dataset 1, still trend upward (Spearman about 0.2, slope about half that above the break), and the median in Fig. 2f rises there. Both are read from overlapping markers, and with autocorrelated data they may not differ clearly from zero; so the claim is not refuted, but it is not shown. A two-slope hinge fitted to the raw points, with a block bootstrap, would decide it.

## 4. Minor and cosmetic points

- The capacitor/junction model is not tested here (E-02): no measurement varies or locates the TLS. Earlier participation work supports surface TLS for the average loss, with the bulk substrate at most about a fifth; the junction origin of instability is a hypothesis, and the introduction's "give rise to a model" should read as the hedged wording of Sec. IV.
- The slope 0.89 +/- 0.02 appears to ignore the 34 min autocorrelation; an effective sample size near 46 would give about 0.16 (B-02).
- No fit or linewidth supports the thermal-photon reading of the outside spectrum in Fig. 3d (C-06).
- "Variable correlation times" rests on spectra from different qubits (C-03).
- Junction-lead location is a hedged inference from another device (E-01). The fitted coupling implied by Fig. 4d is about g/2pi = 11 kHz, well below the linewidth, so "strongly coupled" should be defined and g reported.
- Fig. 2 caption reverses the correlated and uncorrelated regimes; 72 h/74 h and 54 h/53 h mismatches; a reversed description of the broadband term in App. H6; panel-letter and colour errors in the Fig. 3 and S9 captions (methods Topic 5).
- No device parameter table and no data or code statement (methods Topic 5).

## 6. References

Bland et al. supports the thermal-photon mechanism on this platform, on another qubit. Schlör et al. supports TLS-related dephasing only with slower fluctuators taking part. Carroll et al. supports the Stark method and TLS diffusion. Müller et al. supplies the interaction model (abstract read). Lisenfeld et al. found 58 % of located surface TLS on junction leads in an aluminium-on-sapphire device, which supports the location argument in part.

## 7. Methods

The shot-level interleaving is sound. CPMG analysis follows the usual narrow-filter approximation, and the authors report where its assumptions fail. The Stark maps and fitting pipeline are described in detail but not tested for robustness. The correlation fits need a model that can express a non-zero low-side slope and uncertainties that respect autocorrelation.

## 8. What would settle the open questions

1. Stark maps and linecuts during joint T1 and T2E excursions (datasets 8, 9). This, with item 2, is the smallest set that addresses the Critical finding.
2. Resonator photon population and kappa, per qubit, inside and outside excursions.
3. Single-shot frequency tracking during an excursion, to see discrete switching.
4. D-05 statistics without the dataset 7 event and with varied peak-fit bounds.
5. Two-slope hinge fit and block bootstrap for Fig. 2f.
6. Devices with different junction-lead and capacitor participation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: correlated relaxation and dephasing increases | established |
| D-02: T1 excursions from a TLS moving into resonance | established in part |
| D-03: dephasing excursions have the same TLS cause | not established |
| D-05: Gamma_1 fluctuations dominated by TLS diffusion | established in part |
| E-03: protocol is a useful tool | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Interleaving gives near-simultaneity | 1 | Supported | none | High |
| A-02 | 45.5 % of time below fidelity milestone | 1 | Supported | none | Medium |
| A-03 | Non-Gaussian T1 with excursions | 1 | Supported | none | High |
| A-04 | Autocorrelation time 34 min | 1 | Supported | none | High |
| B-01 | Correlated increases | 2 | Supported | none | High |
| B-02 | Spearman 0.51, slope 0.89 +/- 0.02 | 2 | Partially Supported | Minor | Medium |
| B-03 | Uncorrelated above 683 us | 2 | Unsupported | Major | Medium |
| B-04 | Same on other qubits | 2 | Supported | none | Medium |
| C-01 | Flat spectrum outside | 1 | Supported | none | High |
| C-02 | Excess noise, 365 kHz corner | 2 | Supported | none | Medium |
| C-03 | Variable correlation times | 2 | Partially Supported | Minor | Medium |
| C-04 | Few individual fluctuators | 2 | Unsupported | Major | Medium |
| C-05 | Other mechanisms ruled out | 2 | Partially Supported | Major | Medium |
| C-06 | Thermal-photon roll-off | 1 | Unsupported | Minor | Medium |
| D-01 | TLS drift and jumps | 1 | Supported | none | High |
| D-02 | T1 excursions from TLS | 2 | Partially Supported | Major | Medium |
| D-03 | Dephasing excursions from TLS | 2 | Unsupported | Critical | Medium |
| D-04 | r_c = 0.831 | 2 | Supported | none | Medium |
| D-05 | TLS dominate Gamma_1 fluctuations | 2 | Partially Supported | Major | Medium |
| E-01 | TLS near junction | 2 | Partially Supported | Minor | Medium |
| E-02 | Capacitor/junction model | 2 | Partially Supported | Minor | Medium |
| E-03 | Protocol is powerful | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bland et al. 2025 | full_text | confirmed |
| C-002 | Schlör et al. 2019 | full_text | confirmed |
| C-003 | Carroll et al. 2022 | full_text | confirmed |
| C-004 | Müller et al. 2015 | abstract | confirmed |
| C-005 | Lisenfeld et al. 2026 | full_text | confirmed |
| C-006 | Klimov et al. 2018 | abstract | confirmed |
| C-007 | Burnett et al. 2019 | abstract | confirmed |
| C-008 | Krantz et al. 2019 | full_text | confirmed |
| C-009 | Bylander et al. 2011 | full_text | confirmed |

## Appendix C: Limits of this review

- All nine sources this review relies on were opened and support what they are cited for: six in full text, three (C-004, C-006, C-007) as abstract or opening only, all as arXiv preprints rather than the published versions. The paper's other references were not checked.
- Values from Figs. 2f, 4b, S3, S8 and S20 were read from the embedded raster images; overlapping markers and the colour-scale inversion limit their accuracy. No raw data are available.
- Datasets 8 and 9 spectroscopy, device parameters and fitted TLS parameters are not in the paper.
- The dephasing-size estimate assumes a weakly coupled resonance of the Eq. (4) form; a strongly detuned or longitudinally coupled fluctuator is outside it.
