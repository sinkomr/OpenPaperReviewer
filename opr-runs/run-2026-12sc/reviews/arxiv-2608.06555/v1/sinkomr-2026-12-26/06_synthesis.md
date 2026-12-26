# Review of "Temperature-tunable spin-wave refraction using superconducting control elements"

| | |
|---|---|
| Paper | arXiv:2608.06555v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images spin waves in yttrium iron garnet (YIG) passing under NbTiN islands, using diamond NV centres, and reports temperature-tunable, positive and negative refraction and wavefront shaping, explained by a screening-modified dispersion. The central observation is well shown: at a 45° edge the refracted wave vector rotates from about 60° to 85° as the sample is cooled through the superconducting transition, with the wave-vector component along the edge conserved. The quantitative account is much weaker. The same film is assigned penetration depths of 0.27, 0.4 and 0.8 µm; the model curve of Fig. 3 uses a value fitted to the data it is compared with; for negative refraction the model reproduces the sign but gives a perpendicular wave vector about nine times smaller than measured; and tilted fringes of the same sense seen above the transition are not analysed.

**In plain language.** Cooling a superconductor placed on a magnetic film changes the direction of microwave-frequency magnetic waves passing under it, and the images show this clearly. The numbers used to explain how much they bend do not agree with one another. The claim that the waves can be bent "backwards" is likely, but it needs one more comparison and a model that matches the measured size.

## 2. What the paper establishes

- A temperature-dependent change of refraction at a superconductor edge, seen directly in the maps and switching on below Tc (B-01, B-02, F-02).
- The wave-vector component along the edge is conserved for the 45° device (B-05), and the refracted wave turns away from the normal at non-zero incidence (C-02).
- The ratio of refractive indices measured from angles over six edge orientations (C-01); the reference line in Fig. 3B is correctly labelled as the constant wave-number-ratio case (C-04).
- Below Tc the covered-region fringes rotate from positive to negative perpendicular wave vector as field rises and frequency falls (D-02).
- Tilted wavefronts beyond a 10° element follow its edge and fit edge emission known from earlier work (E-03, E-04).
- Curved wavefronts appear beyond a concave edge below Tc (E-07).
- Methods done well: direct two-dimensional imaging of both regions at once, above-Tc reference maps, laser and microwave power checks, and a fully written-out dispersion model with anisotropy.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quantitative account does not rest on one set of parameters (B-04, C-05, C-06, D-03, F-01)

At 4-6 K the paper uses λ_L = 0.27 µm (Figs. 2, S2B), 0.4 µm (Fig. 4D) and 0.8 ± 0.15 µm (Fig. 3, SS 4) for the same NbTiN. Temperature explains only part of the spread (Fig. S2B gives 0.40 µm at 5.4 K). The Fig. 3 curve uses 0.8 µm fitted to the same below-Tc points; it follows the angle ratios well, but in Fig. S3B the 40° wave vector sits about five error bars from it. The Fig. 2E points lie on their line because each was obtained by inverting that model. In Fig. 4D the model gives a refracted perpendicular wave vector of about −0.08 rad/µm, against about −0.72 measured at the same setting (Fig. 4E, Fig. S9J; read from the figures). The anisotropy also differs between data sets (B_u^YIG −6.7 against +1.5 mT). The geometrical picture is right in kind (B-05), but the paper has not shown that one set of parameters accounts for its data. **Resolution:** a joint fit of Figs. 2-4 with common λ_L(T) and B_u, then predictions with nothing left free, overlaid on Fig. 4E.

#### I-2: Negative refraction: a control is not analysed (D-01)

Below Tc at 13.3-15.3 mT the covered region shows a strong Fourier peak with negative perpendicular wave vector whose parallel component matches the incident one (Fig. S9 J-L). Above Tc, at 13.3 and 14.3 mT, the same region already shows weaker oblique fringes of the same sense (Fig. S7 E, F), which the paper does not discuss. A rough Fourier transform of the rendered maps made for this review finds them 3-7 times weaker and without one dominant peak, which favours the authors, but it is not an analysis of the data. The incident wave is faint at these fields and the model does not match the size of the effect (I-1). Negative refraction is likely; its assignment is not closed. **Resolution:** Fourier analysis of Fig. S7 and a temperature series at 13.3 mT.

## 4. Minor and cosmetic points

- The text says the effective refractive index decreases with angle; with the paper's own Snell law and Fig. 3B the index ratio n_SC/n_YIG rises, from about 0.70 to 0.87 (C-03). A correction of the sentence is enough.
- For the 10° device the |k| values in Fig. S3B give a ratio of 1.14 where the angles give 1.42 ± 0.09; the other devices agree (C-01). A table of |k| and angle per device would settle it.
- "Diverging optical element" is a model expectation: intensity is not measured, and the curved fronts may be emission along the edge (E-08).
- Fig. 2 caption: 13 mT and 2.75 GHz need the diamond to be rotated from the stated geometry (about 10° in-plane); no orientation or spectrum is given (B-07). Fig. S19 (12.9 mT, 2.5184 GHz) does not match the aligned-axis line (computed 2.427 GHz).
- The 6 mW laser-heating threshold is stated, but Fig. S5 shows only 1.7 and 3.7 mW (A-05).
- Above-Tc anisotropy from strain or damage is a fit, not an established cause (B-03); it is about a third of the total refraction angle, so "small" undersells it.
- B_u^YIG = −6.7 mT conflicts with the Fig. 3 value (B-06).
- Peak selection, FFT uncertainty rule and FFTs for Figs. 3 and 5 are missing (A-03); Fig. 4E has no error bars and one point breaks the trend (D-05).
- The sign change of refraction is obtained by field and frequency, not by tuning the superconductor (D-06).
- Return to the original direction after the second edge is visual only (E-01); phase shifting and beam translation are not measured (E-02).
- Above Tc the signal fades across the lens element (E-06).
- The microwave-power check (A-06) and the 2 K thermometry offset (A-07) are not quantified; the 0.3 mT calibration figure has no data (A-04).
- No data or code availability statement.

## 6. References

[21] supports the dispersion model and the edge-emission mechanism [C-001]. supp [6] supports a low-temperature anisotropy change in part; its correction notice was not read, and the preprint's cubic value and sign convention differ from Table S1 [C-003]. [14] supports the introductory statement [C-004]. The penetration-depth sources [39], [40] and supp [5] were not opened, so the literature range quoted for λ_L is unverified [C-005, C-006, C-008].

## 7. Methods

Imaging and FFT analysis are sound where one peak dominates and depend on judgement where several do. Most field-frequency pairs match the NV Hamiltonian [C-002]; Fig. 2 needs an unstated diamond rotation and Fig. S19 does not match. Above-Tc and power controls are a strength but not all are analysed. The dispersion model is detailed; its parameters are fitted separately per data set. Uncertainties omit model systematics and device spread; one chip, one map per condition; no data statement.

## 8. What would settle the open questions

1. Joint fit of all data with one λ_L(T) and one B_u per region, then parameter-free predictions of Figs. 3B and 4E (I-1).
2. FFTs of the above-Tc field series and a temperature sweep at 13.3 mT (I-2).
3. Table of |k| and θ per device with uncertainties.
4. ESR spectrum, membrane orientation and fit inputs for the Fig. 2 setting.
5. Amplitude mapping and a modified drive geometry for the lens.

No Critical findings, so no minimal set is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: temperature-controlled refraction | established |
| C-01: refractive index characterised | established |
| C-05: angular dependence accurately captured | established in part |
| D-01: positive and negative refraction | established in part |
| E-07: wavefront shaping below Tc | established |
| F-01: explained by geometrical analysis | established in part |
| F-02: tunable spin-wave optical elements | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | NV membranes | 1 | Supported |  | High |
| A-02 | Imaging by ESR contrast | 1 | Supported |  | High |
| A-03 | Wave vectors by 2D FFT | 1 | Partially Supported | Minor | High |
| A-04 | Field calibration 0.3 mT | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Laser-power threshold | 1 | Unsupported | Minor | High |
| A-06 | Microwave-power control | 1 | Partially Supported | Minor | Medium |
| A-07 | 2 K thermometry offset | 1 | Partially Supported | Minor | Medium |
| B-01 | Temperature-controlled refraction | 2 | Supported |  | High |
| B-02 | Increasing change on cooling | 2 | Supported |  | High |
| B-03 | Above-Tc refraction from anisotropy | 1 | Partially Supported | Minor | Medium |
| B-04 | λ_L = 0.27 µm | 2 | Partially Supported | Major | Medium |
| B-05 | Parallel component conserved (45°) | 1 | Supported |  | High |
| B-06 | B_u^YIG = −6.7 mT | 1 | Partially Supported | Minor | Medium |
| B-07 | Fig. 2 field and frequency | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Refractive index characterised | 2 | Supported |  | Medium |
| C-02 | Refraction away from the normal | 1 | Supported |  | High |
| C-03 | Direction of the index change | 2 | Contradicted | Minor | High |
| C-04 | Reference-line label | 1 | Supported |  | High |
| C-05 | Angular dependence accurately captured | 2 | Partially Supported | Major | Medium |
| C-06 | λ_L = 800 ± 150 nm | 2 | Partially Supported | Major | High |
| D-01 | Positive and negative refraction | 2 | Partially Supported | Major | Medium |
| D-02 | Sign change with frequency | 2 | Supported |  | Medium |
| D-03 | Geometric analysis reproduces negative refraction | 2 | Partially Supported | Major | High |
| D-04 | Group velocity stays positive | 1 | Supported |  | Medium |
| D-05 | Conservation at all frequencies | 2 | Partially Supported | Minor | Medium |
| D-06 | Superconductor tunability enables negative refraction | 2 | Partially Supported | Minor | High |
| E-01 | Return to original direction after second interface | 2 | Partially Supported | Minor | Medium |
| E-02 | Phase shifters or beam translators | 1 | Unsupported | Minor | Medium |
| E-03 | Fronts parallel to the far edge | 1 | Supported |  | High |
| E-04 | Edge screening current excites secondary waves | 2 | Supported |  | Medium |
| E-05 | Secondary dominates at small angle | 1 | Supported |  | Low |
| E-06 | Metal above Tc largely without effect | 1 | Partially Supported | Minor | Medium |
| E-07 | Converging pattern below Tc | 2 | Supported |  | High |
| E-08 | Element diverges intensity | 2 | Unsupported | Minor | Medium |
| F-01 | Refraction explained by geometrical analysis | 2 | Partially Supported | Major | Medium |
| F-02 | Tunable spin-wave optical elements | 2 | Supported |  | High |
| F-03 | Smaller λ_L would enhance tuning | 1 | Supported |  | Medium |
| F-04 | Thickness modulates the index | 1 | Supported |  | High |
| F-05 | Realize, image and control refraction | 2 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Borst et al. 2023 (preprint read) | full_text | confirmed |
| C-002 | Doherty et al., NV centre review (preprint read) | full_text | confirmed |
| C-003 | Serha et al. 2024 (preprint read) | full_text | confirmed |
| C-004 | Stigloher et al. 2016 (preprint read) | full_text | confirmed |
| C-005 | Lee et al. 2024 | metadata | unverified |
| C-006 | Yu et al. 2005 | metadata | unverified |
| C-007 | Yu and Bauer 2022 (preprint read) | full_text | confirmed |
| C-008 | Dubs et al. 2020 | none | unverified |

## Appendix C: Limits of this review

- Raw data and code are not available; all values from plots are readings from rendered figures.
- Refs [39], [40], supp [5] not opened: Lee et al. has a repository copy on a host that could not be resolved from this environment; no open copy of Yu et al. was found. The literature λ_L range is unchecked.
- Sources C-001, C-002, C-003, C-004 and C-007 were read as preprints.
- The correction to Serha et al. was not read.
- The dispersion model was not re-implemented, so whether one parameter set can fit all data is untested.
- The comparison of Fig. S7 with Fig. S8 is visual, plus a rough Fourier transform of the rendered maps (colour converted back to contrast) made in Phase 7.
- The k⊥ values of Figs. 4D, 4E and S9J are read from the figures; whether another λ_L closes the gap was not tested.
