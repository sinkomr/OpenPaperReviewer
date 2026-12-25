# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482v2 |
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

The paper reports dc and ac magnetization and transport on Cu-Nb alloys and argues that micrometre-scale or smaller Nb precipitates form a three-dimensional Josephson-junction array, seen as a double transition and as critical-current oscillations of period about 24 Oe. The magnetization and resistance curves show a superconductor in Cu whose zero-resistance state is fragile in field, which is compatible with weakly linked Nb. The central result, the oscillations, is not established: the paper contains no plot or table of critical current against field (the text points to "Ref. [XX]" and a "figure 26"), the 24 Oe period is said to be read from a model curve, and the quoted model constant gives 97 Oe. Several quoted numbers also conflict with the paper's own figures.

**In plain language.** The samples are copper containing small pieces of niobium, and they do become superconducting. The headline finding, a regular rise and fall of the maximum supercurrent as a magnetic field is increased, is never shown. The graphs do show that this current drops as the field grows. Some other numbers do not agree with the graphs or with simple arithmetic. The data and a corrected analysis are needed before the conclusions can be relied on.

## 2. What the paper establishes

- Zero-field-cooled magnetization of the Cu10 sample shows two stages that move to lower temperature as the field increases (B-01, Figs. 1-2).
- At 2 K the current needed to reach the voltage criterion in Cu20 is largest at zero field and falls with positive field, with a low tail (narrower form of E-10, Fig. 16).
- The Cu20 sample reaches zero resistance at low field, with a normal-state resistance near 1.56e-4 ohm (D-02, Figs. 14-15). Its resistive onset is near 8 K (narrower form of B-03).
- The general picture of superconducting Nb in a non-superconducting Cu matrix fits these data (F-02).
- Methods shown well: ZFC and FCC branches with directions, R(T) over a wide field range at three angles, a stated and drawn voltage criterion, and a measurement of the magnet's remanent field.

## 3. Main problems

### 3.1 Critical

#### I-1: The critical-current oscillations are not shown, and the period is not measured (E-01, E-02, E-04, E-06)

No I_c(H) data appear (p. 30-33). The period is read "from this curve (dashed line for the exponent 2)", after the exponent was changed from 1/2 to 2; the curve is also absent. With the stated zeta = 0.065 per Oe, sin(zeta H) has period 2 pi / zeta = 97 Oe. The interference interpretation and the damping at H_c2J therefore have no shown effect to explain. The paper says the oscillations are clearly seen in a "figure 26" that is absent. The V(I) sets do not substitute: Fig. 16 (2 K, every 5 Oe) shows no visible 24 Oe recurrence in the range where its curves can be separated (up to about 45 Oe); in Fig. 18 the threshold falls from 0.163 A at 0 Oe to 0.095 A at 14 Oe and reads about 0.25 at 22 Oe on a separately scaled panel. Resolution: the I_c(H) data for both field directions over several periods, repeated.

#### I-2: The model is not compared with data and is inconsistent as printed (E-03, E-05)

Eqs. 45 and 53-55 go to zero at H = 0 (both the factor H/H1 and the bracket vanish), the opposite of a central maximum. No overlay with data is in the paper. Resolution: the corrected expression, independently fixed parameters, and a fit on the measured points.

#### I-3: Quantum fluctuations are announced but never studied (F-03)

The title and abstract name quantum fluctuation properties; the paper contains no measurement, analysis or estimate of them. Resolution: supply one or remove the claim.

### 3.2 Major

#### I-4: Critical-current values conflict with the plotted currents (D-06, D-07)

406 A/cm² on a 0.002 cm² cross-section is 0.81 A, but Fig. 16 reaches the criterion near 0.17 A. No Cu10 V(I) data are shown for 152.5 A/cm². Figs. 17 and 18, both Cu20 at 4 K, disagree (take-off moving from about 40 to 30 mA between 0 and 20 Oe, against 0.095-0.163 A for 0-16 Oe). Table 1 implies densities of 22 and 26 g/cm³. Resolution: corrected geometry and a table of I_c with its processing.

#### I-5: The microstructure numbers do not hold together (A-01, A-02, A-03, E-09)

The diameter is given as above 2.2 µm, as 1.0475 µm and as below 1 µm. A density of 1.785 per µm² at 2.2 µm diameter would cover 6.8 times the area (1.5 times even at 1.0475 µm). The cited report [C-001] gives D_m below 2.2 µm and already lists 1.0475 µm as a precipitate size, so the agreement claimed between transport and microscopy is not shown to be independent; it also compares a diameter with a spacing. Reproducibility is asserted without replicate data. Resolution: images, histograms and counting rules.

#### I-6: A Josephson array of nano grains is not separated from simpler explanations (F-01, B-02, B-08, E-07)

Transport shows one broad transition, and the ac data have no second drop or loss peak. Work on Cu-rich Cu-Nb attributes superconductivity to percolating Nb chains, with little proximity contribution in as-cast samples and a critical concentration of 10-12 wt% Nb for fast cooling (abstract read [C-002]; the present samples are also annealed). The paper itself reports Nb migrating to the sample surface. No measurement isolates the intergranular response or shows a flux-gradient mechanism. Resolution: the unshown x = 3, 5, 15 series, a sample with the Nb-rich skin removed, and ac-amplitude dependence.

#### I-7: Characteristic temperatures and fields (B-03, B-07, B-09)

Fields are quoted to 0.01 Oe from loops sampled about every 20 Oe, with no criterion; Fig. 9 places them elsewhere. The Cu10 H-T diagram has the upper line ending near 5.85 K although Figs. 1-2 show diamagnetism to about 7.5 K. The 8.2 K onset is resistive, without uncertainty, and above the magnetic onsets. Resolution: criteria, uncertainties and the curves behind each point.

#### I-8: A literature bound on resistivity is reported as found (D-03)

1e-24 ohm cm is taken from textbooks and inserted into Eq. 19 (which then evaluates to 5e-23 ohm, not 5e-24). The data resolve zero only to about the noise level. Resolution: quote the noise-limited bound.

#### I-9: The novelty claim is unsupported (D-09)

The result called unprecedented is not shown, and the paper's own reference list includes earlier work on quantum interference in granular superconductors and 3D contact arrays [C-005, C-006], used here as the source of the model but not compared with when novelty is claimed. Those abstracts do not mention periodic oscillations.

#### I-10: The central maximum and tail are only partly shown (E-10)

Fig. 16 supports a threshold current that falls from zero field at 2 K. No I_c(H) curve is compiled, negative fields are absent, so a peak centred on zero is not demonstrated, and at 4 K the 22 Oe threshold in Fig. 18 reads above the zero-field one. Resolution: plot I_c(H) for both field signs.

## 4. Minor and cosmetic points

- Coherence lengths: Eq. 6 with the stated v_F gives 168 nm, not 122 nm; Nb's intrinsic value is about 40 nm [C-007] (C-02). "21 Å" should read 210 Å (C-03). Eq. 12 gives 129 Å, not 187.5 Å (C-04). kappa = 2.86 is about four times Nb's intrinsic value (C-05).
- Eq. 5 gives 2 eV, not 1 eV (C-01). E_J uses T_c values as T_cJ (C-06).
- Maxwell limit should be (1 - f)/(1 + 2f) (D-04); the cubic-law explanation does not apply (D-05).
- T_cJ labels lack a criterion (B-05); chi does not show full exclusion (B-06); Cu10 fields are unresolved (B-10).
- Cooling-rate inputs missing (A-04); spatial uniformity and absence of defect effects asserted (A-05, A-06); Tc depression cause asserted (B-04).
- Angle dependence similar but not identical (D-01); calibration data missing (D-08); R/lambda asserted (E-08).
- Wording and labels: the arXiv listing abstract says emphasis on 5 and 15 and micrometre-cubed sensor dimensions, the PDF says 10 and 20 and mm³; Fig. 12 caption says Cu10, panel says Cu20; Fig. 9 field axis says kOe; Fig. 18 mixes A and mA; anneal 1-2 h against 48 h; "Ref. [XX]" placeholders; the supplementary section is a drafting note in Portuguese; T_c of Nb "9.25 ± 2.02 K" is cited to 1911-1922 work on other matters (recalled, not checked).

## 6. References

[16] supports the preparation and grain numbers in part, with D_m inequality reversed in this paper [C-001]. [47] does not support the use made of it (surface barrier, not critical-state profile) [C-004]. [34] supports the double-transition remark only for cuprate crystals, not, judging by its abstract, the critical-state model [C-003]. [23] and [24] could be read only as abstracts. [18], cited for the intrinsic Josephson effect and for sample images, is by title a fuel-cell anode paper; only the title was seen [C-008]. [44], a layered-superconductor model cited for the granular Hamiltonian, was not opened.

## 7. Methods

Sound: ZFC/FCC protocol, broad field and angle coverage in R(T), stated voltage criterion, remanent-field measurement. Gaps: no microstructure evidence in the paper, unnormalized susceptibility with a large ac drive, no criteria or uncertainties for fields and temperatures, conflicting V(I) sets, derived values that do not follow from their inputs, no data availability.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3):

1. Plot measured I_c(H) at 2 and 4 K, both field signs, steps of a few oersted, repeated, with offset handling stated.
2. Extract the period from those data and fit a stated, corrected model on the same plot.
3. Either analyze quantum phase fluctuations or drop the claim.
4. Show SEM images, grain histograms and composition; correct Table 1.
5. Measure the x = 3, 5, 15 samples and a skin-removed sample to test percolation.
6. Vary the ac amplitude; show virgin M(H) with stated criteria.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: reproducible preparation route | established in part |
| A-02: arrays of nanometric Nb | established in part |
| B-02: double transition in magnetization and transport | established in part |
| B-03: Tc(0) = 8.2 K for the grains | established in part |
| B-07: four characteristic fields | established in part |
| E-01: I_c oscillations of 24 Oe | not established |
| E-10: central maximum and long tail in I_c(H) | established in part |
| E-05: effective-medium description | not established |
| E-06: quantum interference | not established |
| E-07: flux gradients destroy coherence | established in part |
| F-01: 3D Josephson junction array | established in part |
| F-03: quantum fluctuation properties | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | preparation route | 2 | Partially Supported | Major | High |
| A-02 | nanometric Nb array | 2 | Partially Supported | Major | High |
| A-03 | grain statistics | 1 | Contradicted | Major | High |
| A-04 | cooling rate | 1 | Unsupported | Minor | High |
| A-05 | constant geometry and spacing | 1 | Unsupported | Minor | Medium |
| A-06 | defects and coherence | 2 | Unsupported | Minor | Medium |
| B-01 | two features in M(T) | 1 | Supported | none | High |
| B-02 | double transition | 2 | Partially Supported | Major | High |
| B-03 | Tc = 8.2 K | 1 | Partially Supported | Major | Medium |
| B-04 | cause of the Tc depression | 2 | Unsupported | Minor | Medium |
| B-05 | field dependence of T_cJ | 1 | Partially Supported | Minor | Medium |
| B-06 | full flux exclusion at low T | 1 | Contradicted | Minor | High |
| B-07 | four characteristic fields | 2 | Partially Supported | Major | High |
| B-08 | response attributed to coupling | 2 | Unsupported | Major | Medium |
| B-09 | H-T diagram of Cu10 | 2 | Contradicted | Major | High |
| B-10 | Cu10 intergranular fields | 1 | Unsupported | Minor | Medium |
| C-01 | coherence-volume energy | 1 | Contradicted | Minor | High |
| C-02 | coherence length from v_F | 1 | Contradicted | Minor | High |
| C-03 | 21 Å difference | 1 | Contradicted | Minor | High |
| C-04 | coherence lengths from H_c2 | 2 | Contradicted | Minor | High |
| C-05 | ξ, λ, κ near pure Nb | 2 | Contradicted | Minor | High |
| C-06 | coupling energy E_J | 1 | Contradicted | Minor | High |
| D-01 | no anisotropy | 2 | Partially Supported | Minor | Medium |
| D-02 | normal resistance | 1 | Supported | none | High |
| D-03 | resistivity of 1e-24 Ω cm | 2 | Unsupported | Major | High |
| D-04 | Maxwell mixing limit | 1 | Contradicted | Minor | High |
| D-05 | cubic temperature law | 1 | Unsupported | Minor | Medium |
| D-06 | critical current densities | 2 | Contradicted | Major | High |
| D-07 | extraction of I_c | 1 | Partially Supported | Major | High |
| D-08 | residual field | 1 | Cannot Evaluate | Minor | Medium |
| D-09 | unprecedented oscillations | 3 | Unsupported | Major | Medium |
| E-01 | 24 Oe oscillations | 3 | Unsupported | Critical | High |
| E-02 | origin of the 24 Oe period | 2 | Contradicted | Critical | High |
| E-03 | model expression | 2 | Contradicted | Major | High |
| E-04 | damping at H_c2J | 2 | Unsupported | Major | High |
| E-05 | effective-medium description | 2 | Unsupported | Critical | High |
| E-06 | quantum interference | 3 | Unsupported | Critical | High |
| E-07 | flux gradients and phase | 2 | Partially Supported | Major | Medium |
| E-08 | R/λ = 1.5 typical | 1 | Unsupported | Minor | Medium |
| E-09 | agreement with SEM | 2 | Unsupported | Major | High |
| E-10 | central maximum and tail | 2 | Partially Supported | Major | Medium |
| F-01 | 3D Josephson junction array | 2 | Partially Supported | Major | Medium |
| F-02 | grains in a non-superconducting matrix | 1 | Supported | none | Medium |
| F-03 | quantum fluctuations | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. L. de Almeida, J. Albino Aguiar, C. A. C. Passos, Investigating the 'Cocoon Effect' in Niobium-Copper Alloy, arXiv:2309.06385 | full_text | confirmed |
| C-002 | Roberge and Fihey, Origin of superconductivity in copper niobium alloys, J. Appl. Phys. 48, 1327 (1977) | abstract | confirmed |
| C-003 | Wen et al., Josephson-Coupling Origin for the Upward Curvature of the Pseudo-Upper-Critical Field in Bi2Sr2-xLaxCuO6+d Crystals, Phys. Rev. Lett. 82, 410 (1999) | abstract | confirmed |
| C-004 | Bean and Livingston, Surface Barrier in Type-II Superconductors, Phys. Rev. Lett. 12, 14 (1964) | abstract | confirmed |
| C-005 | Feyral (cited as Peyral) and Rosenblatt, Interference quantique dans un supraconducteur granulaire, J. Phys. Colloques 39, C6-583 (1978) | abstract | confirmed |
| C-006 | Rosenblatt, Coherent and paracoherent states in Josephson-coupled granular superconductors, Rev. Phys. Appl. 9, 217 (1974) | abstract | confirmed |
| C-007 | McFadden et al., Niobium's intrinsic coherence length and penetration depth revisited using low-energy muon spin spectroscopy and secondary-ion mass spectrometry, arXiv:2511.02913 | abstract | corrected |
| C-008 | Kulkarni et al., Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells, Int. J. Hydrogen Energy 37, 19092 (2012) | metadata | unverified |
| C-009 | Araujo-Moreira, Ortiz, de Lima, Exponential critical state model applied to ac susceptibility data for the superconductor YBa2Cu3O7-d, J. Appl. Phys. 80, 3390 (1996) | abstract | confirmed |
| C-010 | Lawrence and Doniach, Proc. 12th Int. Conf. Low Temp. Phys. (Kyoto, 1971), p. 361 (ref. [44]) | none | unverified |
| C-011 | H. Kamerlingh Onnes, Commun. Phys. Lab. Univ. Leiden, Nos. 120b, 124c, 159 (ref. [1]) | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists with the paper; calibration data and grain statistics it refers to were not available.
- [23] and [24] were read as abstracts only; the HAL and journal hosts were blocked. [18] was seen by title only. Most other references were not opened.
- Handbook values (densities of Cu and Nb, bulk Nb Tc) and several field-knowledge statements are from recall and marked so.
- Fig. 16 is dense; its thresholds were read by eye and curves above about 45 Oe could not be separated.
- Plot readings carry the uncertainties given in the extraction; no raw data were available.
- Citation verification is partial because C-008, C-010 and C-011 are unverified; the remarks on [44] and [1] rest on recall.
