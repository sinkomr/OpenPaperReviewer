# Review of "A broadband superconducting rectenna based on nonreciprocal transport in infinite-layer nickelates"

| | |
|---|---|
| Paper | arXiv:2612.05350, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a field-odd second-harmonic resistance in an Nd0.8Sr0.2NiO2 film, a two-regime interpretation and phase diagram, and DC voltages under microwave irradiation up to 34.6 GHz at source powers it converts to a few µW. The second-harmonic signal and a switched DC response to RF are shown. The interpretations and performance figures are shown more weakly: thermal origins are not tested and current scaling is not shown, the vortex-to-paraconductivity assignment rests on two narrow fits at one field, the high-frequency response has no control tying it to superconductivity, and the µW sensitivity rests on an attenuation measurement that was not supplied. The most important single gap is the absence of measurements that separate superconducting nonreciprocity from heating-driven voltages with the same symmetry. Several panels also disagree with each other or with the text.

**In plain language.** A thin superconducting film turns some microwave signals into a small steady voltage, and it does so differently depending on the direction of a strong magnetic field. That much is visible in the data. Why it happens, how faint a signal it can pick up, and whether the effect at the highest frequencies has the same cause are not yet shown.

## 2. What the paper establishes

- The reduced film has the infinite-layer structure and becomes superconducting with an onset near 12 K (A-01, A-02).
- A second-harmonic resistance, odd in in-plane field, appears with superconductivity and vanishes in the normal state (B-01, B-03, C-06).
- The first harmonic has two-fold out-of-plane and four-fold in-plane anisotropy, and the second harmonic has narrow features near the in-plane orientation in one rotation (D-01, D-02, D-04).
- Under RF drive a DC voltage appears and switches with the source (E-01, E-04, F-03); the rectification algebra is correct (E-03).
- The frequencies used exceed those of the three devices the paper names (G-01).
- A possible structural source of inversion breaking is stated as a possibility (C-05).

The disclosure of the antisymmetrization, the labelled rescaling in Fig. 5a and the attempt to estimate attenuation with a network analyser are sound practice.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that fails as written keeps a narrower form, or could not be evaluated.

### 3.2 Major

#### I-1: Origin of the second-harmonic signal is not isolated (B-02)

The signal has the expected symmetry, but R2ω proportional to current is not shown, and the excitation current, frequency and phase are not given. A vortex Nernst voltage driven by Joule heat flowing into the substrate would also appear at 2ω, be odd in an in-plane field perpendicular to the current, peak near the transition and vanish above it. This is an unexcluded alternative (hypothesis), not a demonstrated one [C-001, C-002]. Current, frequency and thermal-anchoring tests on a patterned bar would decide it.

#### I-2: The two regimes and the phase diagram are under-determined (C-01, C-03, C-04)

The only fits are at 1 T, over about 2.2-3.2 K and 8-16 K, without T_BKT, parameters or residuals [C-001]. The phase diagram's vortex, paraconductivity and BKT markers have no stated criteria, and a BKT point appears at 0 T where γ is undefined. No BKT analysis is shown, and in a film about 10 nm thick the in-plane vortex lines of Fig. 2a are expected to be unstable (estimate d/ξ ≈ 1.3-2 against about 4.4) [C-003]. Vortex dissipation in a parallel field is not thereby excluded: the same source describes activated perpendicular vortices, and it has been reported in related films [C-004].

#### I-3: High-frequency response is sparse and not tied to superconductivity (F-01)

Above 14 GHz only isolated frequencies leave the noise band, at 100 mW source power; at 34.6 GHz the step is about 0.65 µV. Temperature and field are not stated for Fig. 5, and no field reversal or above-T_C measurement is shown.

#### I-4: Low-power detection is not established from what is supplied (F-06)

The "few µW" figure is source power minus 15-20 dB of attenuation from Figure S8, not supplied, measured between two emitters. The arithmetic is right (0.3 mW less 15-20 dB is 3-10 µW); the loss to the film is the unverified part.

#### I-5: Advance statements go beyond the evidence (G-02, G-03)

A preprint had already reported rectification at 75 GHz by a niobium superconducting diode [C-005], so the paper's device does not open the tens-of-GHz regime for nonreciprocal superconducting conversion. "Broadband" and "ultralow-power" inherit I-3 and I-4.

## 4. Minor and cosmetic points

- Fig. 1e gives an in-plane 50 % critical field of 8.5 T at 5 K, while Figs. 2d and 1f put it above 9 T at that temperature (A-03).
- The 2D analysis implies a thickness near 17 nm for a 10 nm film, and paramagnetic limiting is not considered (A-04, A-05) [C-004].
- The excitation current needed to reproduce γ is not given; about 0.14-0.16 mA is implied by the plots (B-04).
- Intermediate-field |γ|(T) curves have a broad maximum that the text does not describe (B-05).
- The on/off switching by out-of-plane field rests on one sweep (D-03).
- Fig. 3f shows 38 % of the maximum signal with B nominally parallel to I, against "nearly zero" in the text; the phase is off by about 22° (D-05).
- The sign of V_DC against B is opposite in Figs. 4b and 4c (E-02).
- The load power peaks near 400 Ω, but the film is about 75 Ω at 4 K and 9 T; a series resistance in the loop may explain it (E-05).
- The load curve differs from the plotted model by up to about a factor of two, and the model is not given (E-06).
- A departure from a line through the origin is used as a detection limit (F-05).
- The responsivity has no stated power reference in the main text (F-07).
- That the emitter, not the film, sets the cutoff rests on the missing Supplementary Note 5 (F-02).
- The about 1-2 µV read at −20 dBm in Fig. 5c is the size of the voltage with the source off in Figs. 4e and 5b (1.1-1.5 µV) (F-04).
- Picowatts at 4 K and 9 T from a nearby driven emitter do not indicate ambient harvesting (G-04).

## 5. Concerns raised at intake

None; the run was automated and the question was not asked.

## 6. References

The comparison devices [16], [43] (read as preprint) and [18] support the frequencies attributed to them [C-006, C-007, C-008]. Ji et al. [35] supports the four-fold anisotropy [C-009]. Nishida et al. [40] supports, for superlattices, that asymmetric reduction and nickelate nonreciprocity occur [C-002]. Itahashi et al. [8] is the source of the standard form of the fits and also shows the checks missing here [C-001]. Three outside sources were added: Wang et al. [C-004], the 75 GHz rectification preprint [C-005] and a thin-film vortex criterion [C-003]. References [37], [38] and [41] were not opened; no verdict rests on them.

## 7. Methods

Phase identification is adequate. Harmonic transport shows symmetry but lacks current, frequency, phase and geometry. Critical-field panels disagree. The scaling analysis lacks independent parameters. RF power is not calibrated at the film, raw data and RF-off levels are not shown, and several panels omit temperature, field or frequency. There is no data-availability statement and no uncertainties.

## 8. What would settle the open questions

1. RF on/off differences for both field signs, above and below T_C, at 2.05 and 34.6 GHz (with 2 and 3, the smallest set for the main findings).
2. R2ω against current and frequency on a patterned Hall bar, with thermal-anchoring variation.
3. Figure S8, Supplementary Notes 5 and 7, and in-situ calibration of power in the film, with noise-equivalent power.
4. V(I) and R(T) BKT analysis at each field and the criterion for every phase-diagram marker.
5. Raw sweeps behind Fig. 1e; labels of Fig. 4c; load-loop resistance for Fig. 4f.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: field-odd second harmonic, enhanced near the transition | established |
| B-02: observation of nonreciprocal superconducting transport | established in part |
| C-01: crossover from vortex motion to paraconductivity | established in part |
| C-03: nonlinear transport phase diagram | established in part |
| E-01: rectenna converts microwaves to DC | established |
| F-01: broadband sensing up to 34.6 GHz | established in part |
| F-06: incident powers down to a few µW | not established |
| G-02: extends conversion into tens of GHz | established in part |
| G-03: platform for broadband, ultralow-power sensing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | infinite-layer phase formed | 1 | Supported | none | High |
| A-02 | onset temperature 12.1 K | 1 | Supported | none | High |
| A-03 | critical fields in Fig. 1e, 50 % criterion at 5 K | 1 | Contradicted | Minor | High |
| A-04 | two-dimensional superconductivity from the angular fit | 2 | Partially Supported | Minor | Medium |
| A-05 | agreement with the 2D Ginzburg-Landau form | 2 | Partially Supported | Minor | Medium |
| B-01 | odd-in-field second harmonic, enhanced near the transition | 2 | Supported | none | High |
| B-02 | observation of nonreciprocal superconducting transport | 2 | Partially Supported | Major | Medium |
| B-03 | linear resistance even in field | 1 | Supported | none | High |
| B-04 | quantification by γ | 2 | Partially Supported | Minor | High |
| B-05 | field dependence of the shape of γ(T) | 1 | Partially Supported | Minor | High |
| C-01 | crossover from vortex motion to paraconductivity | 2 | Partially Supported | Major | Medium |
| C-02 | fits of the two regimes in the inset | 2 | Partially Supported | Minor | High |
| C-03 | the phase diagram | 2 | Partially Supported | Major | High |
| C-04 | BKT transition and field-generated vortices in the low-temperature regime | 2 | Unsupported | Major | Medium |
| C-05 | nonuniform reduction as a source of inversion breaking | 2 | Supported | none | Medium |
| C-06 | signal vanishes with superconductivity | 1 | Supported | none | High |
| D-01 | two-fold first harmonic in the yz plane | 1 | Supported | none | High |
| D-02 | sharp second-harmonic peaks near 90° and 270° | 2 | Supported | none | High |
| D-03 | switching the response with the out-of-plane component | 2 | Partially Supported | Minor | Medium |
| D-04 | four-fold first harmonic in the plane | 1 | Supported | none | High |
| D-05 | maximum perpendicular, nearly zero parallel | 2 | Contradicted | Minor | High |
| E-01 | conversion of microwaves to a DC voltage | 2 | Supported | none | Medium |
| E-02 | DC response resembles the second harmonic | 2 | Partially Supported | Minor | High |
| E-03 | the expansion giving a common factor | 1 | Supported | none | High |
| E-04 | the switched signal modulates the DC response | 1 | Supported | none | High |
| E-05 | load power peaks when the load matches the sample | 1 | Contradicted | Minor | High |
| E-06 | load curve fits theory | 1 | Partially Supported | Minor | High |
| F-01 | broadband sensor up to 34.6 GHz | 2 | Partially Supported | Major | High |
| F-02 | cutoff set by the emitter, not the material | 2 | Cannot Evaluate | Minor | High |
| F-03 | the switched signal comes from the input RF | 1 | Supported | none | High |
| F-04 | non-zero response down to −20 dBm | 2 | Unsupported | Minor | High |
| F-05 | lowest detection power 0.3 mW at 3.6 GHz | 2 | Unsupported | Minor | High |
| F-06 | incident powers down to a few µW | 2 | Cannot Evaluate | Major | High |
| F-07 | responsivity 10⁻²–10⁻¹ V/W | 1 | Cannot Evaluate | Minor | High |
| G-01 | higher frequency than the listed earlier rectifiers | 2 | Supported | none | Medium |
| G-02 | extends superconducting conversion into tens of GHz | 2 | Partially Supported | Major | Medium |
| G-03 | platform for broadband, ultralow-power sensing | 2 | Partially Supported | Major | Medium |
| G-04 | promise for ambient-RF energy harvesting | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Itahashi et al. 2020 | full text | confirmed |
| C-002 | Nishida et al. 2026 | full text | confirmed |
| C-003 | arXiv:1510.03259 | full text | confirmed |
| C-004 | Wang et al. 2021 (preprint) | full text | confirmed |
| C-005 | Hovhannisyan et al. 2025 (preprint) | full text | corrected |
| C-006 | Zhang et al. 2020 | full text | confirmed |
| C-007 | Lou et al. (preprint version) | full text | confirmed |
| C-008 | Lustikova et al. 2018 | full text | confirmed |
| C-009 | Ji et al. 2023 | full text | confirmed |

## Appendix C: Limits of this review

Supplementary Figures S1 and S8, Notes 5-7 and Table S1 were not available. No raw data exist publicly. Plot values were read from rendered figures, with the uncertainties given in the extraction. "All" in the citation line refers to the outside sources this review relies on; the paper's other references were checked for their records only (one lookup failed) and not for content. The checklist card benchmarks of the method were not re-opened and no statement here rests on them. The journal version of reference [43] was not read.
