# Review of "Visualizing Chiral Edge Modes in Twisted Cuprate Superconductors via Scanning-Probe Quantum Sensing"

| | |
|---|---|
| Paper | arXiv:2609.13070v3 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material the paper cites (ref. 40) was not available.

## 1. Summary

The paper uses a scanning single-spin (NV) probe on twisted Bi-2212 devices and reports chiral topological edge modes, a gap of about 4 meV, twist-angle-dependent topological transition temperatures and field-induced chiral domains. What holds is that spin relaxation is enhanced at both boundaries of the overlap region of the 45° device, that this enhancement varies with temperature, is seen at 40-45° and not at 37°, and that a field-odd periodic static signal appears under in-plane field. The identification with topological edge modes, the gap value and the Josephson-vortex domain picture do not follow. The clearest reason: the stripe period of about 0.8 µm at 20 G is at least 15 times, and more likely tens to hundreds of times, shorter than flux quantization allows for Josephson vortices in flakes this thin.

**In plain language.** A very sensitive magnetic probe sees extra flickering magnetic noise along the edges where two twisted superconducting flakes overlap. That is a real and interesting observation. It does not yet show that the noise comes from the special one-way "topological" currents theory predicts, or measure an energy gap. The striped pattern seen in a magnetic field is spaced far too closely to be what the paper says it is.

## 2. What the paper establishes

- Meissner response and Tc near 86 K in the 45° device (A-05, A-06, A-07).
- Enhanced relaxation at both boundaries of the overlap region, flat elsewhere and across single-flake boundaries (B-01, B-02, B-05); critical fluctuations can reasonably be neglected at 50 K (B-04).
- In the devices shown, the edge signal is similar at low T for 45° and 43°, disappears near 70 K at 43°, and is absent at 37° (D-01, D-02, D-04); the angle trend of the onset temperatures is compatible with a Ginzburg-Landau form with one adjusted constant (D-10).
- A periodic static signal under ±20 G in-plane field whose sign reverses with the field (E-01, E-02).

Done well: linecuts at many temperatures, a single-flake null line, and a non-45° device showing no signal.

## 3. Main problems

### 3.1 Critical

#### I-1: The stripe period is incompatible with a Josephson-vortex domain lattice (E-04)

Fig. 4 shows a period of about 0.8 µm at By = 20 G. Volkov et al. [C-003] give l = Φ0/(B d). A 0.8 µm period needs a magnetic thickness d of about 1.3 µm; the flakes are about 10 and 30 nm (p. 2). With d = 40 nm, the whole stack, the period would be 26 µm; with a thin-flake London estimate of about 22 nm [C-001], about 48 µm. Second-harmonic coupling would halve these and still leave a factor of at least 15. The pattern is therefore not evidence for field-induced alternating chiral domains. What it is (topography, cracks or wrinkles carrying screening currents, a gradiometry artefact) is not determined. A field series testing period ∝ 1/B, with topography of the area, would settle it.

#### I-2: Edge noise is not shown to come from topological or chiral edge modes (B-06, B-07, F-02)

The data show excess noise at the boundaries. T1 relaxometry as reported measures noise power and carries no information on propagation direction, and no time-reversal-odd quantity is reported for the edges. The identification with topological modes rests on a fit to a model that is only in the Supplement, so its absolute amplitude cannot be checked (Eq. 1; block B-06). Pair-breaking edge states [C-004] and disorder at flake steps are not excluded. The nulls (single-flake boundaries, 37°, above Tc) show the signal is tied to the superconducting state and to particular devices or angles, which is worth following up, but not which excitation causes it. The abstract's platform statement (F-02) inherits this. Resolution: the model's absolute normalization, matched-orientation control devices and zero-field static edge-current imaging.

#### I-3: The 4 meV topological gap is not measured (C-04, F-01, D-07, C-05)

The value carries no uncertainty and comes from an undisclosed fit to noise whose source is not identified. At hf ≪ kBT ≪ gap the thermal noise of a gapless channel does not depend directly on the bulk gap, so the low-temperature rise does not by itself determine it. The data bend away from linearity near 20 K, well below 46 K, and the 40° signal collapses by 30 K with the same quoted gap. The identical values at 40-45° and the step-like theory line differ from the continuous gap dome of Can et al. [C-002] (D-07). The agreement with calculations (C-05, minor) cannot be checked beyond order of magnitude.

### 3.2 Major

#### I-4: The temperature model is not borne out in detail (C-01, C-02, C-03, F-03)

The stated linear regime up to T ≈ εΔ contradicts Fig. 3C. The fitted curves miss the data above 55 K by several Hz (45° at 81 K: 6 Hz against about 0; 43° at 55 K: 17.5 against about 26). The proposed relaxation by scattering between edge modes carrying opposite currents is untested: no rate or parameters are given. "Rationalized well by theory" holds only for the low-temperature and angle trends.

#### I-5: The twist-angle dependence rests on one device per angle (D-06, D-08)

The narrower statement supported is that, in these devices, edge noise appears at 40-45° and not at 37°, and its disappearance temperature rises toward 45°. No replicates, verified angles or per-device Tc are given, and calling these temperatures topological transitions depends on I-2.

## 4. Minor and cosmetic points

- D-03 (cosmetic): "θ = 37° ... ~30 K" should read 40°.
- A-03: ref. 26 concerns vortex-lattice melting and does not support nodal d-wave down to monolayers [C-010].
- A-04: d ± id is stated as fact; other junction experiments read their data as an isotropic component [C-006] [C-007].
- B-03: the inverse-square law is asserted, not fitted; the profile is about 1.4 times wider than 1/d² at 60 nm.
- E-05, E-06: the current values appear too small to produce the Bc maps, and Jy/Jx of about 2.5 does not discriminate between sources.
- A-01, A-02, C-06, D-05, D-09, E-03: rest on the missing Supplement or unshown data (twist accuracy, NV height, pristine T², 24° data, per-device Tc, zero-field null).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. 6 and 55 support their use. Refs. 7, 27, 34 and 22 support it in part: ref. 7 predicts a continuous gap, ref. 27 implies a field period far longer than observed, ref. 34 concerns static currents. Ref. 26 does not support its sentence. Ref. 40 (Supplement) was not supplied. Most background references were not checked.

## 7. Methods

NV relaxometry and the nulls are a sound basis for reporting edge-localized noise. Gaps: no error bars, no intrinsic NV rate or height calibration, no absolute-magnitude check, undisclosed fit, one device per angle, no topography or field series for Fig. 4, Supplement and data not posted.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1-3.

1. Fig. 4 at several in-plane fields, with topography, testing period ∝ 1/B.
2. The full noise model with absolute normalization, parameters and residuals.
3. Controls: non-45° overlaps with matched edge orientation and thickness; several devices per angle.
4. Zero-field static imaging of edge currents after field cooling with opposite fields.
5. An independent gap measurement on the same devices.
6. The Supplement and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: direct evidence of topological edge modes | not established |
| B-07: the edge modes are chiral | not established |
| C-04: gap of about 4 meV | not established |
| D-06: narrow twist window for edge states | established in part |
| D-08: topological Tc rises to Tc at 45° | established in part |
| E-04: alternating chiral domains (Josephson vortex lattice) | contradicted |
| F-01: method to evaluate the topological gap | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | twist-angle accuracy | 2 | Cannot Evaluate | Minor | High |
| A-02 | NV height | 1 | Cannot Evaluate | Minor | High |
| A-03 | pristine BSCCO nodal to monolayer | 1 | Partially Supported | Minor | Medium |
| A-04 | 45° hybrid order parameter | 2 | Partially Supported | Minor | Medium |
| A-05 | Tc about 86 K | 1 | Supported | none | High |
| A-06 | Meissner response | 1 | Supported | none | High |
| A-07 | weaker field over top flake | 1 | Supported | none | Medium |
| B-01 | faster relaxation on edge | 2 | Supported | none | High |
| B-02 | edge peaks, flat bulk | 2 | Supported | none | High |
| B-03 | inverse-square distance dependence | 2 | Partially Supported | Minor | Medium |
| B-04 | critical fluctuations negligible | 1 | Supported | none | Medium |
| B-05 | no variation over pristine flakes and substrate | 2 | Supported | none | Medium |
| B-06 | direct evidence of topological edge modes | 3 | Unsupported | Critical | Medium |
| B-07 | the edge modes are chiral | 3 | Unsupported | Critical | High |
| C-01 | linear rise up to T of order the gap | 2 | Contradicted | Major | High |
| C-02 | high-temperature decrease mechanism | 2 | Unsupported | Major | Medium |
| C-03 | theory fits the temperature data | 2 | Partially Supported | Major | High |
| C-04 | gap of about 4 meV | 3 | Unsupported | Critical | Medium |
| C-05 | agreement with earlier gap calculations | 2 | Partially Supported | Minor | Medium |
| C-06 | pristine T² dependence | 2 | Cannot Evaluate | Minor | High |
| D-01 | 43° follows 45° at low T | 2 | Supported | none | High |
| D-02 | 43° signal vanishes near 70 K | 2 | Supported | none | Medium |
| D-03 | angle misprint for 30 K | 1 | Contradicted | Cosmetic | High |
| D-04 | no edge signal at 37° | 2 | Supported | none | Medium |
| D-05 | no edge signal at 24° | 2 | Cannot Evaluate | Minor | High |
| D-06 | narrow twist window for edge states | 2 | Partially Supported | Major | Medium |
| D-07 | constant 4 meV gap above the critical angle | 3 | Unsupported | Major | Medium |
| D-08 | topological Tc rises to Tc at 45° | 3 | Partially Supported | Major | Medium |
| D-09 | Tc independent of twist angle | 2 | Cannot Evaluate | Minor | High |
| D-10 | agreement with Ginzburg-Landau expectation | 2 | Supported | none | Medium |
| E-01 | periodic field pattern under in-plane field | 2 | Supported | none | Medium |
| E-02 | polarity reverses with field | 2 | Supported | none | Medium |
| E-03 | pattern absent at zero field | 2 | Cannot Evaluate | Minor | High |
| E-04 | alternating chiral domains (Josephson vortex lattice) | 3 | Contradicted | Critical | High |
| E-05 | current-density values | 2 | Partially Supported | Minor | Medium |
| E-06 | Jy about twice Jx supports the picture | 2 | Unsupported | Minor | Medium |
| F-01 | method to evaluate the topological gap | 3 | Unsupported | Critical | Medium |
| F-02 | material platform for quantum technology | 3 | Unsupported | Major | Medium |
| F-03 | results rationalized by theory | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Y. F. Zhao et al., Time-reversal symmetry breaking superconductivity between twisted cuprate superconductors, Science 382, 1422 (2023); preprint arXiv:2108.13455 (earlier title) | full_text | confirmed |
| C-002 | O. Can et al., High-temperature topological superconductivity in twisted double layer copper oxides, Nat. Phys. 17, 519 (2021); preprint arXiv:2012.01412 | full_text | confirmed |
| C-003 | P. A. Volkov et al., Current- and field-induced topology in twisted nodal superconductors, Phys. Rev. Lett. 130, 186001 (2023); arXiv:2212.02389 | full_text | confirmed |
| C-004 | V. Pathak, O. Can, M. Franz, Edge currents as probe of topology in twisted cuprate bilayers, Phys. Rev. B 110, 014506 (2024); arXiv:2403.14851 | full_text | confirmed |
| C-005 | Y. Yu et al., High-temperature superconductivity in monolayer Bi2Sr2CaCu2O8+δ, Nature 575, 156 (2019) | abstract | confirmed |
| C-006 | Y. Zhu et al., Presence of s-wave pairing in Josephson junctions made of twisted ultrathin Bi2Sr2CaCu2O8+x flakes, Phys. Rev. X 11, 031011 (2021); arXiv:1903.07965 | abstract | confirmed |
| C-007 | Y. Zhu et al., Persistent Josephson tunneling between Bi2Sr2CaCu2O8+x flakes twisted by 45° across the superconducting dome, arXiv:2301.03838 (2023) | abstract | confirmed |
| C-008 | Z. Liu et al., Quantum noise spectroscopy of superconducting dynamics in a cuprate thin film, arXiv:2502.04439 | full_text | confirmed |
| C-009 | K. Agarwal et al., Magnetic noise spectroscopy as a probe of local electronic correlations in two-dimensional systems, Phys. Rev. B 95, 155107 (2017); arXiv:1608.03278 | abstract | confirmed |
| C-010 | N. Avraham et al., 'Inverse' melting of a vortex lattice, Nature 411, 451 (2001) | abstract | confirmed |

## Appendix C: Limits of this review

The Supplemental Material was not available, so the noise model, fit parameters, device details, zero-field and field-dependence data were not seen. Raw data were not available. Plot values were read by eye and pixel sampling. The distance-law, field-period and field-amplitude estimates are the review's own. Some sources were read as preprints or abstracts only. Most background references were not checked.
