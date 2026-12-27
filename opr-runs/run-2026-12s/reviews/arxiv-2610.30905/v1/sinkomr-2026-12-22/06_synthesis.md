# Review of "Broadband emitter localization and prefabrication two-photon interference from InAs/InP quantum dots monolithically grown on an InGaAsP/InP distributed Bragg reflector"

| | |
|---|---|
| Paper | arXiv:2610.30905v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports InAs/InP dots on an InGaAsP/InP Bragg reflector, optical localization of a dot, antibunching and two-photon interference from one charged exciton without intentional Purcell enhancement. The central measurements hold: the structure works, and the raw histograms support visibilities of roughly 40-50% with g²(0) near 0.06. The main problems are that the statements about the platform rest on one dot (I-1), no comparison shows the reflector is "crucial" for the localization (I-2), and the abstract's purity of 94.7% does not follow from the quoted g²(0) (I-3). Among smaller points, the fitted two-photon interference model implies about 22% integrated visibility where the data give about 41%, and quoted errors on g²(0) and visibility look too small for the plotted counts.

**In plain language.** The authors built a chip that helps single photons from tiny semiconductor dots escape upward, and measured how pure and identical those photons are. The basic results look right. Only one dot was tested, one analysis of the "identical photons" test disagrees with another, and a few numbers and references need correcting.

## 2. What the paper establishes

- A monolithic InGaAsP/InP reflector with dots and near-design layer thicknesses (A-01, A-02, A-03, G-07), with a measured stopband near 1.54 µm (B-01).
- Simulated upward extraction of about 13%, above 10% over about 48 nm (B-03, B-04). A separate transfer-matrix calculation made for this review reproduces the magnitude.
- A few-nanometre statistical fit precision for the imaged dot, correctly distinguished from placement accuracy (C-03).
- A neutral exciton with 70 µeV splitting and a 1.2 ns charged-exciton decay (D-01, D-05).
- Antibunching with raw g²(0) near 0.06-0.08 (E-01, E-04).
- Raw two-photon interference of about 51% (2 ns) and 41% (4 ns) without intentional Purcell enhancement (F-01, F-05), reported without corrections and with the window dependence shown.
- No higher comparable pulsed planar InAs/InP result was found (G-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The platform conclusion rests on one emitter (F-06)

All correlation data are from one selected dot; the number screened and the selection rule are not given (p. 6-9). The data show what one dot on this wafer can do, not what the platform typically retains.

#### I-2: "Crucial" enhanced extraction is not tested (C-04)

No dot is imaged without the reflector, and no photon budget is given. From the usual scaling of precision with photon number [C-009], removing a four-fold gain would give about 5 nm (shot-noise limited) or 10 nm (background limited). The reflector plausibly helps; that the result depends on it is not shown.

#### I-3: Purity of 94.7% does not follow from g²(0) (E-03)

The quoted quasi-resonant g²(0) = 0.059 gives 1 − g²(0) = 94.1% (Abstract; p. 8), and Fig. 4b prints 95%. Purity of about 94% stands if 0.059 is right; the 95% label would instead fit 0.053, so one of the two numbers needs correcting. This is a simple correction; it is rated Major only because the rubric requires that of any headline claim that holds in narrower form.

## 4. Minor and cosmetic points

- The HOM fit does not reproduce the measured visibility (F-03). With its own parameters the model integrates to V = V0·T_HOM/(2·T1) = 0.22±0.08, against 0.41 measured in long windows; for a ±1 ns window it gives 0.39 against 0.51. The zero-delay visibility of 94% and the 0.6 ns parameter should not be used until a joint fit of both polarizations reproduces the integral, as the same model does in [47] [C-003]. The abstract and conclusions use only the raw values.
- Residual blinking: adjacent peaks are several times the +131 ns peaks; with a 39 ns blinking time the reference is still about 18% bunched, so g²(0) may be nearer 0.070 (E-06). This estimate assumes a single exponential.
- Errors of ±0.002 on g²(0) and ±1% on visibility look incompatible with the counts plotted; expect about ±0.01 and ±4% (E-05, F-02). Bin width and counts would decide.
- The simulated stopband (Fig. 2b) is about twice as wide as the measured one (B-02).
- Fig. 3b shows many more than three spots (C-01).
- X to X- separation is 4.9 meV, not 5.5; the negative charge sign is not established (D-03).
- The planar 14% result is cited to [43], which only relays it; the primary work is [52].
- Table 1: the [31] device parameters match [47]'s and were not found in [31]; the [50] entries need checking (G-04).
- References [39]-[42] do not evidently support the sentence they are attached to (G-05). Six works are listed twice. [38] page and [37] article number are wrong.
- The biexciton evidence, the other dots' spectra, the Purcell calculation and the ±60 nm budget are not shown in the material available (D-02, D-04, B-05, C-05).
- Excitation comparison was not power-matched (E-07). The shape claim uses uncapped surface dots (A-04).
- Fig. 4 caption names panels (c) and (e) that do not match the image; the drawn integration window is about 3 ns, not 2 ns; the 44.2 µeV linewidth in Table 1 has no described measurement; the 1.2-times diffraction limit is nearer 1.1 on the Airy width (C-02).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[46] and [47] support their use [C-001, C-003]; [46]'s full-period value is 29%, below the 35% quoted for 4 ns. [31] supports the 91.7% visibility but the other parameters in its row were not found in it [C-004]. [43] gives the planar 14% only as a value from [52] [C-002]. [50] was checked only as a preprint [C-005]. [52] could not be opened (unverified) [C-007]. Identifier lookups matched for the records checked; [4] was not resolved.

## 7. Methods

Sound: calibrated growth with SEM and AFM checks; raw, uncorrected correlation values; visibility shown against window; an explicit statement that localization precision is not placement accuracy. Gaps: fit inconsistent with integrated data; error bars and counts; blinking normalization; FDTD inputs and collection angle (into NA 0.7 the review's estimate is about 5%, not 13%); one emitter; no reflector-free control; no data statement; supplementary material unavailable.

## 8. What would settle the open questions

There are no Critical findings.

1. HOM and g² for several dots, with the selection rule (I-1).
2. Localization on a reflector-free reference under identical conditions (I-2).
3. Correct the purity value or g²(0) (I-3), and the meV separation.
4. A joint, response-convolved fit of parallel and orthogonal histograms that reproduces V against window, with raw counts and bin width (F-03; also the error bars).
5. g²(0) normalized at delays of 0.5 µs or more.
6. The supplementary material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-07: monolithic QD-on-DBR C-band platform | established |
| B-04: simulated extraction above 10% over 40 nm | established |
| C-03: about 3 nm statistical precision | established |
| C-04: enhanced extraction is crucial for it | established in part |
| E-03: purity up to 94.7% | established in part |
| E-04: raw g²(0) = 0.059 | established |
| F-01: raw visibility 51% and 41% | established |
| F-05: without Purcell enhancement | established |
| F-06: platform supports competitive coherence | established in part |
| G-06: among the highest without Purcell enhancement | established |
| G-08: paves the way for deterministic fabrication | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | DBR materials and indices | 1 | Supported | none | Medium |
| A-02 | SEM layer thicknesses | 1 | Supported | none | Medium |
| A-03 | Dot density | 1 | Supported | none | Medium |
| A-04 | Square-based, high-symmetry shape | 2 | Partially Supported | Minor | Medium |
| B-01 | Measured stopband | 1 | Supported | none | Medium |
| B-02 | Simulation against measurement | 1 | Contradicted | Minor | Medium |
| B-03 | Peak extraction and enhancement | 1 | Supported | none | Medium |
| B-04 | Above 10% across 40 nm | 1 | Supported | none | Medium |
| B-05 | Near-unity Purcell factor | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Number of spots | 1 | Contradicted | Minor | Medium |
| C-02 | Spot size | 1 | Supported | none | High |
| C-03 | About 3 nm statistical precision | 2 | Supported | none | Medium |
| C-04 | Is enhanced extraction crucial? | 2 | Partially Supported | Major | Medium |
| C-05 | ±60 nm integration accuracy | 2 | Cannot Evaluate | Minor | High |
| D-01 | Neutral exciton | 1 | Supported | none | Medium |
| D-02 | Biexciton assignment | 1 | Cannot Evaluate | Minor | High |
| D-03 | X to X- separation and charge sign | 1 | Contradicted | Minor | High |
| D-04 | Other dots show the same pattern | 1 | Cannot Evaluate | Minor | High |
| D-05 | X- decay time | 1 | Supported | none | Medium |
| E-01 | Non-resonant g²(0) | 1 | Supported | none | Medium |
| E-02 | CW g²(0) | 1 | Supported | none | Low |
| E-03 | Purity 94.7% | 2 | Partially Supported | Major | High |
| E-04 | Raw g²(0) = 0.059 | 2 | Supported | none | Medium |
| E-05 | Uncertainty ±0.002 | 1 | Unsupported | Minor | Medium |
| E-06 | Is 131 ns long enough? | 2 | Partially Supported | Minor | Medium |
| E-07 | Best excitation scheme | 1 | Partially Supported | Minor | Medium |
| F-01 | Raw visibility 51% and 41% | 2 | Supported | none | Medium |
| F-02 | Visibility uncertainties of ±1% | 1 | Unsupported | Minor | Medium |
| F-03 | HOM fit against the integrated visibility | 2 | Contradicted | Minor | Medium |
| F-04 | Fit T1 against TRPL | 1 | Supported | none | High |
| F-05 | No Purcell enhancement | 1 | Supported | none | Medium |
| F-06 | Coherence of the platform | 2 | Partially Supported | Major | Medium |
| G-01 | Cavity-device visibilities | 1 | Supported | none | High |
| G-02 | Mesa-device visibility | 1 | Supported | none | High |
| G-03 | The planar 14% citation | 1 | Supported | none | Medium |
| G-04 | Comparison table | 1 | Partially Supported | Minor | Medium |
| G-05 | References for strain-reducing-layer dots | 1 | Partially Supported | Minor | Medium |
| G-06 | Among the highest without Purcell | 3 | Supported | none | Medium |
| G-07 | Monolithic platform demonstrated | 2 | Supported | none | High |
| G-08 | Route to deterministic fabrication | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vajner et al. 2024 [46] | full_text | confirmed |
| C-002 | Holewa et al. 2024 [43] | full_text | corrected |
| C-003 | Kim et al. 2025 [47] | full_text | confirmed |
| C-004 | Hauser et al. 2026 [31] | full_text | confirmed |
| C-005 | Joos et al. [50], preprint | full_text | confirmed |
| C-007 | Nawrath et al. 2021 [52] | metadata | unverified |
| C-008 | Kiraz, Atatüre, Imamoglu 2004 (dropped) | full_text | removed |
| C-009 | Thompson, Larson, Webb 2002 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available (not in the PDF, no arXiv ancillary files).
- No raw data. Counts, areas and widths were estimated from rendered figures; the error-bar and blinking findings depend on those estimates and on an unstated bin width.
- The transfer-matrix check is a simplified model (lossless, no dispersion), not a reproduction of the FDTD.
- [50] was read as a preprint, the [31] supplement was not read, [52] was not opened, [4] was not resolved, and other background references were checked by record only.
