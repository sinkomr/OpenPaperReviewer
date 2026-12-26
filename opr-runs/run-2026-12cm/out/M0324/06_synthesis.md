# Review of "Resonant terahertz absorption in a lateral AlGaAs/GaAs plasmonic crystal at temperatures up to 200 K"

| | |
|---|---|
| Paper | arXiv:2612.05333v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures THz transmission of one grating-gated AlGaAs/GaAs sample from 10 to 200 K and compares the second and third plasmon harmonics with a Kronig–Penney model using an effective mass m*(T) taken from earlier cyclotron-resonance work. The measurement of both harmonics up to 100 K is clear, and the model with no tuned parameter puts them within 4% of the data. The abstract and conclusion state that both modes persist to 200 K; the paper's own text, table and figure show that the third is gone by 150 K and the second is not resolved at 200 K. The temperature dependence and the damping explanation are weaker than stated: the shifts are near the 2 cm⁻¹ resolution with no uncertainties, and the calculated relaxation time does not reproduce the measured widths.

**In plain language.** The study shows that certain terahertz "ringing" modes of electrons in a semiconductor chip survive above liquid-nitrogen temperature, to about 100–150 K. It does not show that they survive to 200 K, although the summary says so. The simple theory matches the measured pitch of the ringing reasonably well. The explanations for how pitch and sharpness change with temperature need more checking.

## 2. What the paper establishes

- Second and third harmonics are observed at the predicted positions (B-01), and are lost in the order and near the temperatures the body text gives (B-02).
- Both are followed into a range where calculated phonon scattering is the larger part (E-08).
- The model frequencies of Table II reproduce exactly from the stated inputs (C-01), and the selection of bright modes follows from symmetry (C-02).
- With no tuned parameter the model lies within 4% of the measured positions, inside the stated resolution (D-01).
- The fundamental is correctly identified as outside the measured band (A-05).
- Supporting statements on parameters and literature stand (A-02, C-03, D-04, D-05, E-01, E-04, E-09, F-01, F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 200 K statement and the device conclusion drawn from it (B-03, F-04)

The abstract says "these higher-order modes persist up to 200 K"; the conclusion repeats it. Page 2 says the second harmonic "is no longer resolved at 200 K, while the third-harmonic resonance disappears by 150 K", Table I ends at 150 K and 100 K, and the 200 K trace of Fig. 2 has no assigned resonance. The 150 K second-harmonic feature lies only about 0.03 below the trace at 20 cm⁻¹, the size of the residual undulations. What stands: both modes to 100 K and a weak second harmonic at 150 K, still above 77 K. The further step to "viability" for emitters and detectors rests on passive transmission only; no emission or detection is measured.

#### I-2: The temperature dependence (D-02)

The downward drift agrees in sign and rough size with the model fed m*(T) from Ref. [37], but the test is weak. The model shifts N=2 by 0.6 cm⁻¹ from 10 to 100 K where 1.6 cm⁻¹ is measured, and N=3 by 0.8 against 0.8. All are below the 2 cm⁻¹ resolution and carry no uncertainty. The point with the largest mass change (150 K, N=2) is poorly constrained: refits of the published curve put it at 22.1–23.2 cm⁻¹ depending on the window (B-04). A temperature change of the electron density is not excluded. The mass values themselves could not be checked, since Ref. [37] was readable only as an abstract.

#### I-3: The damping explanation is not tested against the spectra (E-06)

This is an estimate by the review from the paper's numbers, assuming Eq. (11), a linewidth (γ+Γ)/2π and temperature-independent Γ. At 10 K the calculated relaxation time (about 4 ps) gives γ/2π = 0.04 THz, against a fitted width of 0.23 THz. Even the narrowest window fit at 10 K (4.9 cm⁻¹) gives only about 1.4 ps. Width and depth together imply τ of about 0.9, 0.9, 1.5 and 1.0 ps at 10, 50, 100 and 150 K, against 4.0, 3.0, 1.8 and 0.9 ps in Fig. 4b. The second-harmonic dip is deeper at 100 K than at 10 K. Loss of the resonances above 100 K agrees in sign with more scattering; the data do not show that τ(T) accounts for it. Inhomogeneous or radiative broadening, fit effects or the transmission scale could explain the mismatch. Predicted against measured width and depth at each temperature would resolve it.

## 4. Minor and cosmetic points

- D-01 (caveat to a supported claim): Ref. [28], on the same heterostructure at 5 K, uses 0.076 m0 [C-002] against 0.0716 m0 here; with 0.076 m0 and the same permittivity the model gives 24.6 and 34.8 cm⁻¹ against 26.4 and 35.7 cm⁻¹ measured. With the preprint's full parameter set (permittivity 12.8) the values are 24.0 and 34.0 cm⁻¹ (9% and 5% low). The paper should reconcile these.
- B-04: Table I has no uncertainties or fit windows; widths depend on the window and the 150 K fit is poorly constrained.
- A-01: the Ref. [28] preprint lists no 8 µm-period device with a 6.5 µm strip (6.6 µm is nearest).
- A-03: no raw spectra or filter parameters.
- A-04: transmission of 0.8–0.9 with an unpolarized beam and an 81% metal grating needs explanation.
- B-05: "about 0.1 THz" applies to N=2 only and uses the 150 K point; N=3 moves 0.02 THz.
- B-06: widths vary by up to 40% below 100 K.
- D-03, E-05: values attributed to Ref. [37] could not be checked; no τ comparison is shown.
- D-06: the polaron-effect reading has no evidence for GaAs.
- E-02: Ref. [4] does not give Γ ∝ 1/m; its Eqs. (47)–(48) depend on the filling factor [C-001].
- E-03: optical phonons dominate only above about 100 K.
- E-07: N=3 is weaker than N=2, but the argument uses the 1/m law.
- F-03: grating-gate plasmon resonances in GaAs/AlGaAs have been reported at 20 K [C-011], and GaAs plasmonic devices at higher temperatures in the paper's own Refs. [13], [14] (abstracts).
- Cosmetic: Ref. [14] and [37] are one work; [28] is cited for elevated-temperature resonances although it measured at 5 K; "Kroneg-Penni" on p. 4; "2DEG" and "2DES" mixed; m and m* in Eq. (7).
- Fig. 4b converts µ to τ with a constant mass, unlike the rest of the analysis.

## 6. References

[4] supports the line shape and Eq. (11) but not the mode-number law. [28] supports the sample parameters; it uses a different mass. [37] could be read only as an abstract. [40], [27], [7], [29], [39] and [44] support their use (27, 7, 44 from abstracts). [41], [42] (abstracts) and [43] support the GaN statement only.

## 7. Methods

Sound: grating-free reference, parameter-free model that reproduces, arithmetic of the mobility budget. Gaps: no uncertainties or raw spectra; unexplained transmission level; n2D(T) and sample thermometry not reported; one sample, no repeats stated; no data statement.

## 8. What would settle the open questions

1. Correct the 200 K statement, or show resolved resonances at 200 K. No Critical finding is open.
2. Fit overlays with uncertainties and a window test, especially at 150 K.
3. Predicted against measured linewidth and depth, with beam polarization and absolute transmission.
4. n2D(T) on the device and the Ref. [37] mass values with uncertainties; reconcile 0.0716 and 0.076 m0.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-08: modes tracked into the phonon-scattering regime | established |
| B-03: modes persist up to 200 K | established in part: to 100 K (N=2 weakly to 150 K); the 200 K figure is contradicted by p. 2 |
| F-04: viability for cooled emitters and detectors | established in part |
| D-01: excellent agreement with Kronig–Penney model | established |
| D-02: temperature dependence follows m*(T) | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same sample as Ref. 28 | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Density and mobility | 1 | Supported |  | Medium |
| A-03 | Fabry–Pérot removal | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Grating-free reference | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Fundamental out of band | 1 | Supported |  | High |
| B-01 | Harmonics 2 and 3 identified | 1 | Supported |  | High |
| B-02 | Disappearance temperatures | 1 | Supported |  | High |
| B-03 | Persist to 200 K | 2 | Partially Supported | Major | High |
| B-04 | Lorentzian fits | 2 | Partially Supported | Minor | Medium |
| B-05 | 0.1 THz shift | 2 | Partially Supported | Minor | High |
| B-06 | Widths nearly constant | 2 | Partially Supported | Minor | High |
| C-01 | Table II values | 1 | Supported |  | High |
| C-02 | Only bright modes couple | 1 | Supported |  | High |
| C-03 | Model validated earlier | 1 | Supported |  | Medium |
| D-01 | Agreement with model | 2 | Supported |  | Medium |
| D-02 | Follows m*(T) | 2 | Partially Supported | Major | Medium |
| D-03 | Masses from Ref. 37 | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | GaN shift comparison | 1 | Supported |  | Medium |
| D-05 | GaN mass T dependence | 1 | Supported |  | High |
| D-06 | Polaron effect | 2 | Unsupported | Minor | Medium |
| E-01 | Tmin formula | 1 | Supported |  | High |
| E-02 | Γ inverse in mode number | 1 | Contradicted | Minor | High |
| E-03 | Optical phonons dominate | 1 | Partially Supported | Minor | High |
| E-04 | Calculated mobilities | 1 | Supported |  | Medium |
| E-05 | Agreement with CR τ | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | τ explains suppression | 2 | Unsupported | Major | Medium |
| E-07 | Higher modes vanish first | 2 | Partially Supported | Minor | Medium |
| E-08 | Tracked into phonon regime | 2 | Supported |  | Medium |
| E-09 | Γ nearly temperature independent | 1 | Supported |  | Medium |
| F-01 | τ in GaN and GaAs | 1 | Supported |  | High |
| F-02 | High-T resonances elsewhere | 1 | Supported |  | Medium |
| F-03 | Earlier work ≤ 10 K | 2 | Contradicted | Minor | Medium |
| F-04 | Device viability | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mikhailov 1998 [4] | full_text | confirmed |
| C-002 | Khisameeva 2025 [28] | full_text | confirmed |
| C-003 | Dzhikirba 2023 [37] | abstract | confirmed |
| C-004 | Dub 2026 [40] | full_text | confirmed |
| C-005 | Armakavicius 2024 [43] | abstract | confirmed |
| C-006 | Muravjov 2010 [27] | abstract | confirmed |
| C-007 | Boubanga-Tombet 2020 [7] | abstract | confirmed |
| C-008 | Sai 2023 [29] | full_text | confirmed |
| C-009 | Dub 2024 [39] | full_text | confirmed |
| C-010 | Lee 1983 [44] | abstract | confirmed |
| C-011 | Shaner et al., SAND2007-6573C | full_text | confirmed |
| C-012 | Hopkins 1987 | abstract | confirmed |
| C-013 | Muravev 2022 [13] | abstract | confirmed |
| C-014 | Hofmann 2012 [41] | abstract | confirmed |
| C-015 | Pashnev 2020 [42] | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [37], the source of m*(T) and of measured τ, was read only as an abstract (publisher refused; no open copy found by OpenAlex, arXiv or web search).
- Refs. [4], [28], [29] were read as preprints; [27], [43] only as abstracts after repository hosts were unreachable.
- Refs. [41], [42] were read as abstracts only; [5], [31], [33] were not read.
- Curve values come from the vector paths of Fig. 2, not from raw data; refits and depth estimates inherit the authors' processing.
- The wire-grid transmission estimate (A-04) is textbook optics not checked against a source.
- No supplementary material or data exist to check.
