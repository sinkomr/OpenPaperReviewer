# Review of "Single-photon polarization tomography with an integrated metal-superconductor nanowire array"

| | |
|---|---|
| Paper | arXiv:2607.06047v1 |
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

The paper reports gold-capped NbTiN nanowire detectors whose U- and S-shaped pixels respond differently to linear and circular polarization, and a four-pixel array used to reconstruct polarization states with a mean fidelity above 98%. The photon-counting data do show polarization dependence of one U pixel and one S pixel (D-01), and that is the firmest result. Several of the supporting figures, however, do not agree with themselves: the "measured" reflection curves of the two different geometries are the same curves (Fig. 2c, 2f); the density matrices plotted in Fig. 4c are not those of the states printed above them (though the input and reconstructed states agree); and the photon-number axis of Fig. 4b cannot be right. The 98% figure is plausible from Fig. 4b but is not yet verifiable, because the calibration matrix, test states and reference uncertainties are not given. No claim was found that removes a headline result outright; several must be narrowed or supported.

**In plain language.** The authors built a light detector that can partly tell which way single particles of light are polarized, without extra filters in front of it. The basic effect is visible in their counting data. Some figures that are meant to back up the explanation and the accuracy contain errors that need to be fixed with the original data.

## 2. What the paper establishes

- A self-aligned gold/NbTiN nanowire process giving working detector pixels (A-01).
- A U-shaped pixel with a linear-polarization count-rate visibility of about 0.27 (C-06) and an S-shaped pixel with a roughly 3:1 count-rate ratio between circular handednesses, fitted closely over a quarter-wave-plate scan (C-08, D-01).
- Simulations giving about 15% and 5% NbTiN absorption for the two helicities in the S geometry (B-01) and 44% for H in the U geometry (B-02).
- Reconstructions of the test states that settle late in the integration window (D-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured reflection spectra are duplicated between two devices (B-04, B-05, B-06, A-02)

The dashed (experiment) curves for |R⟩ and |L⟩ on the S-shaped array (Fig. 2c) coincide with those for |V⟩ and |H⟩ on the U-shaped array (Fig. 2f) over the whole 1350-1850 nm range, to about a line width, after shifting one panel by the panel spacing. The two geometries, bases and simulated curves differ, so at least one measured pair is mislabelled or misplotted. The measured reflection therefore cannot confirm the helicity response, the linear response or the FDTD model. That gold plasmonics causes the selectivity (A-02) then rests on simulation; the count-rate data still show the selectivity itself. Resolution: the raw spectra for both arrays.

![Fig. 2c and 2f with their dashed curves overlaid](figures/fig2cf_overlay.png)

*Left: panels c and f; right: their dashed strokes overlaid (teal: c, orange: f, black: both). From Fig. 2 of Brosseau et al., arXiv:2607.06047v1; cropped, enlarged, and with an added overlay.*

#### I-2: The fidelity and completeness claims lack what is needed to check them (D-04, F-04)

Fig. 4b does reach about 98-99% for the plotted mean. Missing are the instrument matrix, the list of 19 states, their uncertainty and whether test data are separate from the six-state calibration. All test states are pure; a full-rank linear calibration would cover mixed states too, so testing one is advisable rather than required. Resolution: matrix and per-state results.

#### I-3: The array's measurement basis is not shown (D-02)

Only one U and one S response are shown; the D and V pixels and the instrument matrix are not. The shown responses are weak or tilted (visibility 0.27), so they are not projectors onto the named states. The quoted κ = 3.23 is the value for the ideal target axes (D-03, minor); with the measured visibilities (0.27 linear, assumed for V and D; 0.49 circular) it is about 9.4. Resolution: the calibrated matrix and its κ.

#### I-4: The three-pixel plateau is not forced by the stated analysis (E-01)

Count rates are normalized to the input flux. Then H, D and L (or V, D and L) still span S1, S2 and S3, so removing H or V loses no rank. A plateau is expected for removing D or L, or if the flux is treated as unknown. The paper does not say which pixel was removed or whether Fig. 5c is data. Resolution: all four removals with the equations.

#### I-5: Retention of conventional detector performance is shown only against one bare wire (C-05)

No maximum count rate, dark count rate in Hz or detection efficiency is given. What is shown: similar pulses (hence a similar recovery time) and dark counts per (unstated) bin, and count rates up to about 65 kHz.

## 4. Minor and cosmetic points

- D-09: Fig. 4c does not show the matrices of the states printed above it. ψ = 52.6°, χ = 24.7° gives diagonals 0.41 and 0.59 and an imaginary part of 0.38; the bars read about 0.83, 0.15 and 0.1, in both panels. Input and output do agree (stated angles, 99.57%), so the figure needs replotting. Exchanging S1 and S3 reproduces the input bars but not fully the output ones.
- D-10: the 19-state mean at 15 ms is about 92%, so the 99.57% state is not representative; the mean passes 98% near 30 ms.
- D-07: the top axis of Fig. 4b reads 1.5×10³ photons near 1 ms and 1.5×10⁶ near 75 ms, a factor 1000 for a factor 75 in time. A first label of 1.5×10⁴ would be consistent; the flux should be stated.
- D-06: the early dips to about 20% fidelity are not shown to be shot noise. Per-pixel counts and a Poisson simulation would tell.
- D-03: κ = 3.23 applies to the ideal target axes, not to the realized array (about 9).
- F-01: "All single photon detection technologies" lack polarization discrimination is too broad: a four-pixel nanowire array for linear states was reported in 2020-2021 [C-001]. The next sentences show that complete discrimination is meant, which that work does not anticipate.
- B-03: Fig. 2e's labels give linear visibility 0.28, not 0.4.
- B-07: the attribution of simulation-experiment differences to roughness is untested.
- C-01: no method for measuring R_m = 4.1 kΩ at 3 K.
- C-02, C-03: the hybrid pulse decays somewhat more slowly; a 4.1 kΩ branch cannot constrain L_m.
- C-04: dark counts have no bin width; Fig. 3b caption swaps the panels.
- C-07: visibility 0.27 is not a projective measurement.
- C-09: the "circularity" 0.86 halves the linear term; 0.75 on an equal footing.
- D-08: faster convergence along informative axes is not shown.
- E-02: fidelity levels off near 98.5% in the window shown.
- E-03, E-04: the framework is in an absent supplement; η and V of designs A and B are not given.
- E-05: Fig. 5d shows about 1.5 times more photons than tetrahedral, not 3.5.
- E-06: the κ = 14.15 points do not follow V⁻².
- F-02 (cosmetic): refs [7-11] do not demonstrate linear polarimetry.
- F-03: refs [16,17] are not plasmonic resonators added on detectors.
- F-05, F-06: outlook statements without data.
- Ref. [20] is cited as Nano Lett. 10, 3596 (2010); the work of that title is Science 325, 1513 (2009) [C-010].

## 5. Concerns raised at intake

None: standard review.

## 6. References

[16] and [17] do not support the sentence they carry [C-002, C-003]. Of [7-11]: [8] supports geometric anisotropy only [C-005]; [9] and [11] concern other quantities [C-004, C-006]; [10] could not be judged from its abstract [C-008]; [7] was not read [C-007]. [23] could not be judged from its abstract [C-009]. [12] was not read. Benchmarks used: qubit tomography and error analysis [C-011], detector tomography [C-012].

## 7. Methods

The fabrication is simple and self-aligning, a bare reference wire was made, calibration is overcomplete and the estimator physical. Gaps: duplicated measured spectra; no device dimensions, flux, bin widths or efficiency; no instrument matrix, state list or uncertainties; numbers that disagree between figures and text; no data or code statement; the Supplementary Information is not supplied.

## 8. What would settle the open questions

No finding is Critical. Most decisive first:

1. Raw reflection spectra of both arrays (I-1).
2. Per-pixel counts, instrument matrix, list of prepared and reconstructed states, and matrices for Fig. 4c (I-2, I-3; D-06, D-07, D-09).
3. Test states held apart from calibration, including partially polarized ones.
4. All four single-pixel removals (I-4).
5. Dark count rate in Hz, maximum count rate and efficiency against the bare wire (I-5).
6. The same geometry without gold, measured optically (I-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: self-aligned metal-superconductor fabrication | established |
| A-02: resonant plasmonic absorption gives selectivity | established in part |
| C-05: count rates and dark counts retained | established in part |
| D-01: linear and circular selectivity | established |
| D-02: four-pixel simultaneous projection | established in part |
| D-04: mean fidelity above 98% | established in part |
| F-04: complete on-chip tomography without extrinsic optics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Self-aligned metal-superconductor fabrication | 1 | Supported | none | Medium |
| A-02 | Resonant plasmonic absorption gives polarization selectivity | 2 | Partially Supported | Major | Medium |
| B-01 | Simulated circular dichroism of S pixel | 1 | Supported | none | Medium |
| B-02 | Simulated peak absorption of U pixel | 1 | Supported | none | Medium |
| B-03 | Linear visibility of simulated U pixel | 1 | Contradicted | Minor | High |
| B-04 | Measured R and L reflection diverge | 2 | Unsupported | Major | High |
| B-05 | Measured spectra confirm the FDTD model (chiral) | 2 | Unsupported | Major | High |
| B-06 | Measured H and V reflection separation | 2 | Unsupported | Major | High |
| B-07 | Deviations due to fabrication imperfections | 1 | Unsupported | Minor | Medium |
| C-01 | Metallic branch resistance at 3 K | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | Hybrid and bare wire transients | 1 | Partially Supported | Minor | Medium |
| C-03 | Metal inductance much smaller than kinetic inductance | 2 | Partially Supported | Minor | Medium |
| C-04 | Dark counts unchanged by the gold | 2 | Partially Supported | Minor | Medium |
| C-05 | High count rates and low dark counts retained | 2 | Partially Supported | Major | Medium |
| C-06 | Linear pixel follows Malus law | 2 | Supported | none | Medium |
| C-07 | Linear pixel is a projective H/V measurement | 2 | Partially Supported | Minor | Medium |
| C-08 | Fit of chiral pixel response | 2 | Supported | none | Medium |
| C-09 | Circularity 0.86 | 2 | Partially Supported | Minor | High |
| D-01 | Linear and circular selectivity of the two geometries | 2 | Supported | none | High |
| D-02 | Four-pixel simultaneous projection | 2 | Partially Supported | Major | Medium |
| D-03 | Condition number of the measurement basis | 2 | Partially Supported | Minor | High |
| D-04 | Ensemble fidelity above 98% | 2 | Partially Supported | Major | Medium |
| D-05 | All reconstructions converge | 1 | Supported | none | Medium |
| D-06 | Early fluctuations are photon statistics | 2 | Unsupported | Minor | Medium |
| D-07 | Photon-number axis of Fig. 4b | 2 | Contradicted | Minor | High |
| D-08 | Faster convergence along informative axes | 2 | Unsupported | Minor | High |
| D-09 | Reconstructed density matrix matches input | 2 | Partially Supported | Minor | High |
| D-10 | 99.57% shows millisecond near-unity tomography | 2 | Partially Supported | Minor | High |
| E-01 | Removing any pixel caps fidelity | 2 | Partially Supported | Major | Medium |
| E-02 | Full array converges to near unity | 2 | Partially Supported | Minor | Medium |
| E-03 | Three regimes of fidelity | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Detector B information advantage | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | 3.5 times more photons than tetrahedral | 2 | Contradicted | Minor | High |
| E-06 | Inverse-square visibility scaling for all bases | 1 | Partially Supported | Minor | High |
| F-01 | No single-photon detector discriminates polarization | 2 | Contradicted | Minor | High |
| F-02 | SNSPDs limited to linear polarimetry, with citations | 1 | Partially Supported | Cosmetic | Medium |
| F-03 | Earlier metamaterial work added resonators on top for absorption | 2 | Unsupported | Minor | High |
| F-04 | Complete on-chip tomography without extrinsic optics | 2 | Partially Supported | Major | Medium |
| F-05 | Near-field shaping generalizes to other degrees of freedom | 1 | Unsupported | Minor | Medium |
| F-06 | Metal branch can tune jitter and reset | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sun et al., arXiv:2005.09820 (nanowire linear polarimeter) | full_text | confirmed |
| C-002 | Akhlaghi et al. 2015 [16], preprint | full_text | confirmed |
| C-003 | Najafi et al. 2015 [17], preprint | full_text | confirmed |
| C-004 | Renema et al. 2013 [9], preprint | full_text | confirmed |
| C-005 | Meng et al. 2022 [8], preprint | full_text | confirmed |
| C-006 | Yun et al. 2020 [11], preprint | full_text | confirmed |
| C-007 | Semenov et al. 2001 [7] | metadata | unverified |
| C-008 | Xiao et al. 2023 [10] | abstract | confirmed |
| C-009 | Hasan et al. 2013 [23] | abstract | confirmed |
| C-010 | Gansel et al. 2009 [20] | abstract | confirmed |
| C-011 | James et al., Measurement of qubits, preprint | full_text | confirmed |
| C-012 | Lundeen et al., detector tomography, preprint | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information was not available (no arXiv ancillary files); E-03 cannot be judged.
- Values from plots carry the reading errors stated. The duplication in Fig. 2 was tested on the embedded raster image, not source data.
- [7] and [12] were not read; [10] and [23] from abstracts only. Cited sources with preprints were read as preprints.
- The prior-work search was limited to a few web searches; it is not a systematic survey.
- No simulation was rerun; no data or code are available.
