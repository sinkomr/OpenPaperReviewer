# Review of "Position- and Temperature-Dependent Responsivity in a KID-Based Phonon-Mediated Detector"

| | |
|---|---|
| Paper | arXiv:2610.39338v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper scans a light spot over the back of a one-resonator phonon detector and measures its pulses from 10 to 340 mK. The measured pattern is clear: the response peaks behind the resonator and levels off a few millimetres away, at 0.34 of the peak in fractional frequency shift. The paper concludes that the detector is limited by a uniform loss in the crystal and not by inactive metal or mounts. The data fit a uniform loss, but do not exclude those sinks: without an added face loss the sinks were simulated only at nominal strength, and by the paper's own film table those are stronger than the inferred loss, not weaker (A-02, C-04, C-05). The 0.34 and the 0.2% loss probability also depend on the energy estimator, and the paper's own Appendix E shows a 40% difference (B-02, C-06, F-03).

**In plain language.** The authors shine a small light on different parts of a sensor chip and see how strong a signal arrives. The signal is strongest near the sensing strip and about the same everywhere far from it. That pattern is solid. What causes the missing energy is not yet pinned down, and some numbers depend on how the signal is converted into energy.

## 2. What the paper establishes

- The scanner works as described and resolves the resonator hot spot and the holder in both continuous and pulsed modes (A-01, B-01).
- Within about 10 mm the response is roughly isotropic (B-03).
- G4CMP reproduces the zero-bounce solid-angle curve (C-02), and models with a uniform surface loss match the profile beyond 2 mm (C-01), with the stated non-uniqueness (C-03). In the model, film absorption mainly sets the absolute efficiency (C-07).
- A Dynes-broadened density of states describes f_r(T) and Q_i(T) where plain Mattis-Bardeen does not (D-01, D-02).
- Peak heights rise steeply with temperature (E-01). A two-term heat-capacity fit describes them above 150 mK, with C0 = 34 µJ/mol/K as a fit parameter (E-05); the integral behind a flat term from a 1/E density of states is correct (E-07).
- Low surface coverage makes the design loss-sensitive, and a thicker absorber is a reasonable next step (G-01, G-02).
- Methods done well: randomised scan order, a built-in clamp/no-clamp asymmetry, forward modelling of resonator ring-up, and noise-correlation weighting of fit residuals.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Dead metal and mounts are not excluded (C-04, C-05)

Without an added face loss each sink was simulated only at its nominal strength; a weaker Nb value appears only together with face loss (model F, Table III). In Fig. 11 the models that include the copper mounts (A, C) give a far-field response of about 0.12 to 0.16 against a measured 0.34: at nominal strength they remove too much. From Table II, the loss chance per surface encounter in a well-mixed estimate is area fraction times absorption probability: 5.7×10⁻³ for Nb and 1.8×10⁻² for Cu, against the 2×10⁻³ the paper infers. With the Nb area implied by the volume stated in Sec. II.A (2.6 mm², not the 7.39 mm² of Table II; see A-02) the Nb value is 2.0×10⁻³. This estimate is mine, assumes well-mixed phonons and ignores re-emission; it shows that sinks of the needed size are not ruled out, not that they are the cause. An earlier consortium paper says position data imply much weaker position dependence than its simulation of a related design, suggesting film absorption well below nominal [C-002], and the modelling work the paper follows fits a wall absorption probability to data [C-005]. A feedline-only model at full strength (B) does show more horizontal–vertical difference than the data, which counts against that particular case.

**What would resolve it:** G4CMP runs with Nb and Cu absorption varied and no face loss; or the same scan on chips that differ only in Nb area or surface finish.

#### I-2: The off-KID ratio depends on the energy estimator (B-02, C-06, F-03)

Appendix E states that the ΔT estimator gives a far-field relative efficiency about 40% higher than δf_r/f_r (Fig. 15: about 0.45 against 0.33). Appendix F nevertheless says the two analyses lead to identical conclusions, which holds for the shape of the profile and not for the number. The V-scan reads 0.36 to 0.43 at 5–8 mm. The quoted 0.340 ± 0.005 is the precision of one mean in one estimator. With 0.45 to 0.48 the curves of Fig. 3 (absorption probability near 0.1) give a loss probability nearer 0.001 to 0.0015 than 0.002. The paper itself says in Sec. IV.B that the peak frequency shift is not proportional to absorbed energy at low temperature. No LED-amplitude sweep shows which estimator is linear in energy.

**What would resolve it:** pulse height against LED amplitude at both positions, then one stated estimator and an uncertainty that covers the others.

#### I-3: The thermal picture and temperature-independent phonon dynamics are stated more strongly than shown (E-09, F-01)

"The response is thermal ... not a quasiparticle lifetime" rests on a constant temperature rise that is flat only from about 110 to 220 mK (Fig. 6; see E-03 below) and on fitted heat-capacity terms. The paper rules out one alternative, a saturating quasiparticle temperature (Sec. V.A), but no measurement separates the two pictures in general. For the phonon dynamics, the slow off-KID time constant rises by about a factor of ten below 100 mK (Fig. 20), assigned by the paper to the sensor, and the corrected ratio spans 0.4 to 0.6 up to 320 mK and 0.25 at 340 mK. The narrower statement that holds: from about 110 to 320 mK the data are consistent with a temperature-independent off/on ratio to about ±25%, given the assumed assignment of time constants.

**What would resolve it:** pulse-energy sweeps at several temperatures, propagated uncertainties on Fig. 7, and position scans at elevated temperature.

## 4. Minor and cosmetic points

- B-04: the two diagonal arms agree to about 11 mm; toward the clamped corner the response then reads slightly lower (about 0.03–0.07 up to 13 mm). The larger gap at 14 mm compares a point past one corner with a point not past the other, which sit at 13.1 and 14.0 mm from the KID.
- A-02: 1.8×10⁵ µm³ of Nb at 70 nm is 2.6 mm²; Table II lists 7.39 mm².
- A-03: the text gives 12 µs and 20 Hz for both scans; Table I gives 10 µs/20 Hz (L) and 12 µs/0.5 Hz (V).
- A-04: agreement between the two cooldowns is stated but not shown (Cannot Evaluate).

![Radial response with the two diagonal arms](figures/fig2_clamp_arms.png)

*B-04: red triangles (arm with clamp) and open blue triangles (arm without); note the unequal corner distances (dotted lines). From Fig. 2 (bottom) of Smith et al., arXiv:2610.39338v1; cropped.*

- B-05: a 0.02 branch difference cannot bound the feedline's share of a diffuse loss.
- D-03: disorder and field shielding as the cause of gap smearing is untested.
- E-02: departure from a fixed δn_qp is shown; non-proportionality to energy is inferred.
- E-03: the on-KID temperature rise is flat only from about 110 to 220 mK and varies by nearly a factor of two below 100 mK; the paper calls the agreement qualitative and excludes these points from its two-term fit.
- E-04: ΔT is said to be constant from 150 to 280 mK; Fig. 6 shows about 49 falling to 31–34 mK.
- E-06: E_abs = 12.8 ± 1.2 keV carries fit error only and has no independent energy check.
- E-08: in Fig. 21 the Schottky term is the largest only near 15–35 mK, not everywhere below 150 mK.
- E-10: the fitted TLS population (7.4×10⁹ at 1.2 GHz, about 10 ppm of the Al atoms) and a flat TLS term are not what standard TLS physics gives.
- F-02: the corrected ratio has no error bars and an outlier at 340 mK.
- G-03: a resolution gain at higher temperature has no noise data behind it (the paper says more study is needed).
- G-04: the 3% prompt fraction follows from the paper's equations only for f_abs of about 0.1 or less, which is not stated; f_abs = 1 gives 8%.
- Cosmetic: App. D cites Fig. 13 curves (0.001Δ0, 0.012Δ0) that differ from its legend; the MB χ² is 615.1 in the table and 615.81 in the legend of Fig. 4; III.C refers to a dashed line "in Fig. 2" that is in Fig. 3; App. C refers to "Fig. 4a" for the on/off positions; Fig. 20 cites "Eq. 6" for what is Eq. 7; Sec. V uses δE = 2Δ δn_qp V although Eq. D8 counts quasiparticles, for which the factor would be 1.

## 6. References

Temples et al. 2025 [C-002], Temples et al. 2024 [C-001], Tabassum et al. [C-003] and Moore et al. [C-004] support their use. Yelton et al. [C-005] supports the modelling approach but not fixing sink strengths. Faoro and Ioffe [C-006] supports a broad TLS distribution, not the flat heat capacity. Gao et al. [C-008] was not opened, Tamura [C-009] was read as an abstract only, and Florang et al. [C-010] could not be identified. One source was brought in by this review: Yu and Carruzzo [C-007] on the standard TLS model.

## 7. Methods

Scanning design and randomisation are sound; the clamp comparison is a good control, but the paper reports it only as isotropy and does not discuss the small difference near the corners. The main gap is the lack of an energy-linearity test (Topic 2). The simulation tries several loss geometries but not several sink strengths. Resonator fits are sound. Pulse fitting is detailed and careful in its noise treatment, but the time-constant assignment carries the temperature conclusion. The heat-capacity model has as many free terms as the features it explains. No data or code availability is stated.

## 8. What would settle the open questions

No Critical findings. In order of weight for the Major ones:

1. Simulations scanning sink absorption probabilities and Nb area (I-1; no new data needed).
2. LED-amplitude sweeps on- and off-KID at 10, 100 and 250 mK (I-2, I-3).
3. A second chip with different Nb area or surface treatment (I-1, I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: steered scanning maps the position response | established |
| B-01: signal strongest at the KID | established |
| B-02: off-KID response 34% of on-KID | established in part |
| B-03: largely independent of direction | established |
| C-04: discrete sinks cannot describe the loss | established in part |
| C-05: limited by crystal losses, not dead metal | established in part |
| F-01: phonon dynamics not temperature dependent | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Steered optical scanning | 1 | Supported | none | High |
| A-02 | Nb volume reduction | 1 | Contradicted | Minor | Medium |
| A-03 | Scan pulse settings | 1 | Contradicted | Minor | High |
| A-04 | Run-to-run consistency | 2 | Cannot Evaluate | Minor | High |
| B-01 | Peak response at the KID | 1 | Supported | none | High |
| B-02 | 34% off-KID response | 2 | Partially Supported | Major | High |
| B-03 | Independence of direction | 2 | Supported | none | Medium |
| B-04 | No excess loss at clamps | 2 | Partially Supported | Minor | Medium |
| B-05 | Feedline loss subdominant | 2 | Partially Supported | Minor | Medium |
| C-01 | Uniform loss reproduces the profile | 2 | Supported | none | High |
| C-02 | Unreflected phonons follow solid angle | 1 | Supported | none | High |
| C-03 | Best-fit model is not unique | 1 | Supported | none | High |
| C-04 | Sinks cannot describe the loss | 2 | Partially Supported | Major | High |
| C-05 | Crystal losses, not dead metal | 2 | Partially Supported | Major | High |
| C-06 | Inferred loss probability | 2 | Partially Supported | Major | Medium |
| C-07 | Absorption affects efficiency, not position dependence | 1 | Supported | none | Medium |
| D-01 | Mattis-Bardeen fails above 100 mK | 1 | Supported | none | High |
| D-02 | Gap-smeared fit parameters | 1 | Supported | none | High |
| D-03 | Origin of gap smearing | 2 | Unsupported | Minor | Medium |
| E-01 | Rise of peak height | 2 | Supported | none | High |
| E-02 | Not a fixed quasiparticle response | 2 | Partially Supported | Minor | Medium |
| E-03 | Constant temperature rise at low temperature | 3 | Partially Supported | Minor | High |
| E-04 | ΔT constant to 280 mK | 2 | Contradicted | Minor | High |
| E-05 | Fitted constant heat capacity | 2 | Supported | none | Medium |
| E-06 | Absorbed energy | 2 | Partially Supported | Minor | Medium |
| E-07 | TLS as origin of constant term | 2 | Supported | none | High |
| E-08 | Schottky term dominates below 150 mK | 2 | Contradicted | Minor | High |
| E-09 | Thermal response, not quasiparticle lifetime | 3 | Unsupported | Major | Medium |
| E-10 | Plausibility of a TLS reservoir | 3 | Unsupported | Minor | Medium |
| F-01 | Phonon dynamics independent of temperature | 2 | Partially Supported | Major | Medium |
| F-02 | Flat fall-time-corrected ratio | 2 | Partially Supported | Minor | High |
| F-03 | Both analyses agree at low temperature | 2 | Partially Supported | Major | High |
| G-01 | Low coverage makes the detector loss-sensitive | 2 | Supported | none | High |
| G-02 | Thicker absorber needed | 1 | Supported | none | High |
| G-03 | Resolution gain at higher temperature | 2 | Unsupported | Minor | High |
| G-04 | Appendix B prompt fraction | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Temples et al. 2024, Phys. Rev. Applied 22, 044045 | full text (arXiv) | confirmed |
| C-002 | Temples et al. 2025, arXiv:2509.25544 | full text | confirmed |
| C-003 | Tabassum et al. 2025, arXiv:2504.06995 | full text | confirmed |
| C-004 | Moore et al. 2012, Appl. Phys. Lett. 100, 232601 | full text (arXiv) | confirmed |
| C-005 | Yelton et al. 2024, Phys. Rev. B 110, 024519 | full text (arXiv) | confirmed |
| C-006 | Faoro and Ioffe 2015, Phys. Rev. B 91, 014201 | full text (arXiv) | confirmed |
| C-007 | Yu and Carruzzo, arXiv:2101.02787 | full text | confirmed |
| C-008 | Gao et al. 2008, J. Low Temp. Phys. 151, 557 | metadata | unverified |
| C-009 | Tamura 1985, Phys. Rev. B 31, 2574 | abstract | confirmed |
| C-010 | Florang et al. 2026, IEEE Trans. Appl. Supercond. 36 | none | unverified |

## Appendix C: Limits of this review

- Gao et al. (which the paper cites for the thermal/quasiparticle equivalence) was not opened; Tamura was read only as an abstract; Florang et al. was not found. No verdict of Contradicted rests on any of them.
- Published versions of C-001, C-004, C-005 and C-006 were not opened; arXiv versions were read.
- Values were read from rendered figures; uncertainties of about ±0.02 in ε and ±2 mK in ΔT apply.
- No raw data, code or G4CMP setup was available; no simulation was rerun. The sink estimate in I-1 is an order-of-magnitude calculation.
- Phase 0 to 6 were done in one context; Phase 7 in a separate one.
