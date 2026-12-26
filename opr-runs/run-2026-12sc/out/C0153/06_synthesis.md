# Review of "Photon-Number Discrimination from Increasing Time-of-Arrival Separation in Wide Superconducting Microstrip Single-Photon Detectors"

| | |
|---|---|
| Paper | arXiv:2610.32154v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports arrival-time histograms from 3.2 and 6.4 µm wide NbN strips under pulsed 515 nm light, fits them with exponentially modified Gaussian (EMG) components labelled by photon number (up to 8), and offers a two-part phenomenological timing model. The multi-peak structure, the shortening tails and the earlier, better separated (relative to width) late components stand. The photon-number labels are not yet anchored: the annotated mean photon numbers are not proportional to optical power, and the Device A component areas do not follow Poisson weights at those means (at the middle power, at any mean). The separation that grows is the width-normalised one; absolute spacing shrinks. The model fits were made with a length of about 0.38 µm, not the 25 nm the text states, and with that value the traversal barrier turns negative.

**In plain language.** The detector's click comes earlier and more sharply when more light hits it, and this shows up as separate bumps in the timing data. That is promising for counting photons. The paper has not yet shown that each bump is exactly the number of photons it is labelled with, and its explanation of the timing has internal inconsistencies.

## 2. What the paper establishes

- Two devices of stated geometry and film were measured (A-01, A-02).
- EMG mixtures follow the histograms shown (B-01); weight moves to earlier components with power and no new peak appears at the highest powers shown (B-04, B-07).
- Tails shorten and component locations move earlier with component index (C-01, C-02), and Eq. (6) follows the overall fall in tail scale, though not every point (E-02).
- Width-normalised separation rises; pairs from index 3 up exceed 1 (D-02, D-03).
- The n=7/n=8 fitted distributions of Device B overlap very little, consistent with 2.15 and 99.6 % as properties of the fit (D-05, D-06).
- The literature length of about 25 nm is quoted correctly (E-11).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Photon-number labels are not established (B-02, B-03, F-01)

For coherent light the mean photon number is proportional to power. The annotated ⟨n⟩/P is 4.71, 1.58, 1.78 per µW (Device A) and 3.84, 4.43, 5.21 per µW (Device B). Areas traced from Fig. 2a also disagree with a conditional Poisson law: at ⟨n⟩ = 2.68 no n=1 component is drawn although 21 % is expected, the other ratios there (n3/n2 = 0.39, n4/n3 = 0.83, n5/n4 = 0.09) fit no Poisson mean, and at 9.08 the n=5 to n=4 area ratio is 0.94 against 1.8 or more [C-001 for the expected law]. The top component would also collect all higher photon numbers (probability of 8 or more is 0.67 at ⟨n⟩ = 8.96). Device B areas could not be checked (log axis without ticks). The Poisson fits are in a supplement that was not available and may explain part of this. What would resolve it: one µ proportional to calibrated power fitting all histograms, or detector tomography. Until then the result is eight ordered timing components, a candidate route to photon-number readout.

![Coloured components of Fig. 2a](figures/fig2a_components.png)

*What to look at: the middle row (⟨n⟩ = 2.68) has no n = 1 (purple) component; in the top row the n = 4 area is at least as large as n = 5. From Fig. 2a of Wu et al., arXiv:2610.32154v1; only the embedded fill image is shown (data points, total fit and labels removed). Red, orange, green, blue, purple are n = 5 to 1. Rows top to bottom: 5.11, 1.70, 0.21 µW.*

#### I-2: The headline wording on separation and on contrast with nanowires (D-01, D-04)

The title says time-of-arrival separation increases. Fig. 4a shows neighbouring spacings falling from 262 to 96 ps (A) and about 660 to 260 ps (B). The quantity that increases is spacing divided by width. The abstract's contrast with "compression of neighboring photon-number timing shifts" in narrow wires therefore holds only in degree: shifts here compress too, more gently than n^-1/2 [C-001].

#### I-3: The timing model as described does not match the fits, and its physical reading is not supported (E-01, E-04, E-05, E-06)

- The text fixes d_eff = 25 nm (β = 0.0078, 0.0039). Fig. 4b gives β = 0.12 and 0.06 (384 nm), and the reported T0, γ reproduce the plotted curves only with these. 25 nm is also a length along a narrow wire, not a transverse width [C-002]. Refitting with 25 nm does follow the µn points, but then collective redistribution changes the fit by at most 4 %.
- With β = 0.12/0.06 the barrier in Fig. 4c is negative from n=2 (A) and n=4 (B); an activated crossing time is then not meaningful.
- The τn reading assumes absorption uniform across the strip, but the stated spot (w0 ≈ 0.3 µm) covers a small part of 3.2 or 6.4 µm.

![Fig. 4b and 4c](figures/fig4bc_beta.png)

*What to look at: the legend values β = 0.12 and 0.06, and the negative barrier below. From Fig. 4 of Wu et al., arXiv:2610.32154v1; cropped.*

The fitted forms still describe the two trends; what has to change is the stated parameter values and the mechanism drawn from them.

## 4. Minor and cosmetic points

- Beam waist is asserted without measurement or position (A-03).
- Power of 0.21 µW at 100 kHz is 5.4×10^6 photons per pulse; say where P is measured (B-05).
- No power-resolved parameters or σn data (B-06, C-04).
- The reading of the µn shift as current redistribution is untested: faster pulse rise or residual timing walk are not excluded. The paper itself says the microscopic origin is not identified (E-07).
- Eq. (6) misses Device A at n=2 (about 250 against 160 ps) and lies above Device B at n=6-8 (E-02).
- "Comparatively uniform" spacing in B also compresses (C-03).
- Eq. (10) parameters: µc missing, γ 0.14 in text and 0.13 in legend (E-03); τ0 missing (E-02).
- The d_eff estimates from W/Nmax and Monte Carlo are conditional and the simulation is not described (E-08, E-09, E-10).
- Fig. 4c axis reads Udep, Eq. (9) defines Utrav; Fig. 2b has no y-axis values; error bars in Figs. 3-5 are undefined.

## 6. References

Refs. 17 and 19 support their use; 18, 20 and 21 support it in part (18: a longitudinal length used as a transverse width; 20 and 21: related but differently defined metrics). Read as arXiv versions. The paper does not cite earlier photon-number resolution with a superconducting microstrip detector (Kong et al. 2024), known here through ref. 20 [C-003]; the original was not reached [C-006, unverified].

## 7. Methods

Sound: devices and film described, constant-fraction timing, bin width distinguished from timing response, EMG form standard. Gaps: no calibrated photon-number or power reference, no spot measurement, no jitter budget or walk control, fitting constraints and residuals not given, no data or code statement, supplement not available.

## 8. What would settle the open questions

1. Global fit of a calibrated attenuation series with µ proportional to P and a top bin of n ≥ Nmax, or detector tomography (resolves I-1).
2. State the β actually used, refit, and restate the barrier model's validity (I-3).
3. Retitle and reword to width-normalised separation (I-2).
4. Spot scan and bias series with waveforms to test the mechanism.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: EMG sums describe the histograms | established |
| B-02: components assigned up to n = 8 | established in part |
| C-01: τn decreases | established |
| C-02: µn continues to shift | established |
| D-01: increasing time-of-arrival separation (title) | established in part |
| D-02: distinguishability relative to width increases | established |
| D-04: contrast with compression in nanowires | established in part |
| D-05: 2.15 and 99.6 % for fitted n=7, 8 | established |
| E-05: model captures the trends | established in part |
| F-01: platform for high-n discrimination | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two devices from one film | 1 | Supported | none | High |
| A-02 | CFD pickoff | 1 | Supported | none | High |
| A-03 | beam waist | 1 | Unsupported | Minor | High |
| B-01 | EMG mixture describes the histograms | 2 | Supported | none | Medium |
| B-02 | components assigned to n = 8 | 2 | Partially Supported | Major | Medium |
| B-03 | areas follow the conditional Poisson law | 2 | Contradicted | Major | Medium |
| B-04 | ⟨n⟩ rises with power | 1 | Supported | none | High |
| B-05 | incident power annotation | 1 | Unsupported | Minor | High |
| B-06 | parameters stable across power | 2 | Cannot Evaluate | Minor | Medium |
| B-07 | no new peaks at high power | 1 | Supported | none | Medium |
| C-01 | τn decreases | 2 | Supported | none | High |
| C-02 | µn continues to shift | 2 | Supported | none | High |
| C-03 | compressed in A, uniform in B | 2 | Partially Supported | Minor | Medium |
| C-04 | σn decreases to a floor | 1 | Cannot Evaluate | Minor | High |
| D-01 | increasing TOA separation (title) | 2 | Partially Supported | Major | High |
| D-02 | relative distinguishability increases | 2 | Supported | none | High |
| D-03 | all pairs n ≥ 3 exceed 1 | 1 | Supported | none | Medium |
| D-04 | compression contrast | 2 | Partially Supported | Major | Medium |
| D-05 | R = 2.15 and 99.6 % fidelity | 2 | Supported | none | Medium |
| D-06 | equal-prior fidelity is optimal | 1 | Supported | none | High |
| E-01 | d_eff fixed at 25 nm | 1 | Contradicted | Major | High |
| E-02 | Eq. (6) reproduces τn | 2 | Partially Supported | Minor | High |
| E-03 | Eq. (10) describes µn | 2 | Partially Supported | Minor | High |
| E-04 | activated traversal barrier | 2 | Unsupported | Major | High |
| E-05 | model captures the timing trends | 2 | Partially Supported | Major | High |
| E-06 | τn and edge absorption | 2 | Unsupported | Major | Medium |
| E-07 | µ shifts from current redistribution | 2 | Unsupported | Minor | Medium |
| E-08 | termination and d_eff estimate | 2 | Unsupported | Minor | Medium |
| E-09 | Monte Carlo beam-width result | 2 | Cannot Evaluate | Minor | Medium |
| E-10 | two estimates agree at several hundred nm | 2 | Unsupported | Minor | Medium |
| E-11 | hotspot length from literature | 1 | Supported | none | High |
| F-01 | platform for high-n discrimination | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Sidorova et al. | full_text | confirmed |
| C-002 | J. J. Renema et al. | full_text | confirmed |
| C-003 | T. Schapeler et al. | full_text | confirmed |
| C-004 | T. Schapeler et al. | full_text | confirmed |
| C-005 | J. J. Renema et al. | full_text | confirmed |
| C-006 | L.-D. Kong et al. | metadata | unverified |

## Appendix C: Limits of this review

The supplementary material (Poisson fits, σn) was not available. No raw data. Component areas were checked for Device A only, from the figure image, assuming the fills are drawn on a common scale per panel. Plot readings carry the uncertainties stated. Sources were read as arXiv versions, and mostly only the passages relevant to their use. Kong et al. was not reached. The checklist card benchmarks were not separately verified, as no finding rests on them.
