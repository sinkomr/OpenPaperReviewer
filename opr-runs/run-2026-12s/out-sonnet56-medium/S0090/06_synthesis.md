# Review of "Nonlinear Photocurrent Spectroscopy and Polarization-Tunable Shift Current in the Layered Semiconductor CuScP2S6"

| | |
|---|---|
| Paper | arXiv:2609.16577, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one-photon and two-photon photocurrent in CuScP2S6, narrow sub-gap "excitonic" peaks spaced by a phonon energy, and a zero-bias photocurrent whose sign depends on photon energy and polarization, read as a shift current. The one-photon photocurrent, the higher-energy optical features and the switchable zero-bias current are shown. The two-photon and excitonic results are not: the three strong peaks lie at the three deepest minima of the excitation laser power (paper's Fig. A5), the current there is about 1 pA with no dark subtraction or power-law test, and the implied sideband energy (171 meV) is above every mode in the paper's own Raman spectrum. The shift-current reading is compatible with the data but not separated from currents of the two asymmetric Schottky contacts.

**In plain language.** The material does turn light into electric current, and in a sandwich device the current flips direction with light colour and polarization. The sharp infrared peaks probably reflect how bright the laser was at each colour, not the crystal. Whether the flipping current is the special "shift current" is still open.

## 2. What the paper establishes

- B-01: above-gap light gives photocurrent in the biased lateral device (near zero below about 2.1 eV, 3.5 uA/W at 4.0 eV).
- A-08, A-10: reflectance features near 3.35 and 3.71 eV and two strong sub-gap emission bands near 1.32 and 2.01 eV.
- D-01 to D-04: a zero-bias current that crosses zero at 3.41 eV and follows a clean 180 degree sinusoid with polarization angle, with opposite signs at 0 and 90 degrees. This is the most interesting result of the paper.
- B-08: the polarization purity of the 405 nm source was measured (9000:1), and wavelength and power calibrations are documented. It is the published power spectrum (Fig. A5) that makes the two-photon analysis checkable.

## 3. Main problems

### 3.1 Critical

#### I-1: The narrow peaks, the excitons and the phonon progression (C-04, C-05, C-06)

Peaks 1 to 3 (1.155, 1.225, 1.313 eV) coincide with the power minima of Fig. A5 (1.155, 1.228, 1.322 eV; values digitized for this review). The paper plots current divided by power; the product PR x P, the current, shows no maxima there. A genuine two-photon response of a smooth material would give current proportional to power squared and therefore a PR that dips at these minima. The spacing of the minima (mean 0.083 eV) is close to the reported 0.085 eV. Independently, the sidebands are spaced 2 x 85.4 = 170.8 meV (1378 cm^-1) in transition energy, while the highest mode in Fig. A1 is near 620 cm^-1 (plotted to 700 cm^-1); this contradicts the phonon assignment whatever the origin of the peaks. The paper states that the origin of the peaks cannot be determined conclusively, but the abstract and conclusion still present excitonic, phonon-mediated transitions. To resolve: constant-power scans with dark traces, and power dependence on and off the peaks.

#### I-2: Two-photon photocurrent not demonstrated (C-01, C-02, C-03)

No current-against-power measurement is shown and no dark current is reported for a device biased at 3 V whose dark I-V is of order 10 to 100 pA (Fig. 1b). Below 1.33 eV the current is about 0.6 to 2.4 pA while the power changes more than tenfold. Above that it reaches about 25 pA, so a two-photon or two-step contribution may exist there, but it is not isolated; much of the rise in PR above 1.5 eV (the "3.0 eV edge") comes from the falling power. The visual overlap of the 2PA and 1PA curves in Fig. 2a does not settle it: the two have separately scaled axes, and the current itself (about 17, 25 and 21 pA at 1.49, 1.70 and 1.80 eV) does not follow the 1PA rise. Deep levels at 1.3 and 2.0 eV offer one-photon routes. To resolve: slope-2 power law at several wavelengths with beam-blocked current.

#### I-3: Shift current as the established origin (D-12)

The title and introduction state a switchable shift-current contribution. The vertical device has two asymmetric Schottky junctions that drive opposite currents (Fig. 1c); depth-dependent, polarization-dependent absorption can reverse the net current with both energy and angle. No measurement separates this from a bulk current. To resolve: illumination from both sides, thickness series, symmetric contacts, position maps.

### 3.2 Major

#### I-4: The evidence offered for the shift-current mechanism (D-06, D-07, D-09, D-10, D-11)

The sign changes are attributed to individual terms of the shift vector, which are each gauge dependent [C-003, C-004]; only their sum is physical. The argument against contact currents (comparable 6.6 and -5.7 nA/W) does not work for two opposed junctions. The square-root regime covers less than a factor of two in power (digitized exponents about 0.83, 0.72, 0.52 at 0 degrees; 0.93, 1.07, 0.56 at 90 degrees), and sublinearity is generic. "Consistent with a shift current" holds only as "does not exclude one".

#### I-5: Direct gap and transition assignments (A-04, A-05, A-07, B-05)

An optical feature near 2.35 eV is shown; that it is a direct fundamental gap is not. Weak PL after 4.66 eV excitation does not establish direct transitions, and the PR fit was started from the PL and reflectance energies, so their agreement is not independent. To resolve: absorption edge analysis and unconstrained fits with uncertainties.

#### I-6: Non-centrosymmetry (B-02)

No structural or SHG data are in the paper. The space group rests on Refs. [3] and [4], which were not opened in this review, so whether they support it is not known. To resolve: show the refinement and SHG data for these crystals.

#### I-7: Application claim (E-01)

No response time, noise or detectivity is measured, so "ultrafast" and "2PA-enabled" are not shown. A polarization-dependent candidate remains.

## 4. Minor and cosmetic points

- A-01: no EDS numbers. A-02: Raman identifies the material but does not show phase purity.
- A-03: flux growth in Methods, "CVT grown" in Results.
- A-06: the strongest reflectance feature (3.35 eV) is called indirect.
- A-09: DFT arrows placed by energy after the fact.
- A-11 (cosmetic): 1.03 and 1.3 eV in the text, 1.30 and 2.03 eV in Table I.
- B-03, B-04, B-07: contact interpretation from single sweeps and unshown comparisons.
- B-06: no plotted data reach 5.0 eV. B-09: FWHM or sigma below 1.75 nm (a factor 2.36); Fig. A4 caption swaps panels b and c.
- C-07, C-09: speculation resting on the peaks. C-08: none of the stated range matches holds as listed, and "DB5" is undefined.
- D-05, D-08: a 180 degree period and its amplitude do not reveal lattice symmetry or shift distance. D-13: earlier sublinearity at 0 degrees, loosely defined.
- E-02: light-driven behaviour of CuScP2S6 was reported before [C-002].
- Also: Fig. 3a (about 4 nA/W at 3.06 eV) and the angle average of Fig. 3b (about 0.9 nA/W) differ; no spot sizes are given; a narrow PL line at 3.10 eV may be leaked pump second harmonic (hypothesis); text refers to a "Figure 1d" that does not exist.

## 6. References

[1] confirms the 2.23 eV computed bulk gap (abstract only). [2] supports traps and light response. [5] gives the shift-vector formula but not the split of roles between its terms. [38] and [41] report the linear-to-square-root transition in other BPVE systems. [3] and [4], the support for the space group, could not be read.

## 7. Methods

Power normalization without dark subtraction or power law (Topic 1) undoes the two-photon results. Peak positions are not independent (Topic 2). Contact and bulk currents are not separated (Topic 3). The angle dependence is symmetry-allowed but generic (Topic 4). Zero-bias scans disagree in scale without stated powers (Topic 5). One device of each type, few uncertainties, data on request (Topic 6). Source calibration is well documented.

## 8. What would settle the open questions

1. (Critical) Raw current and beam-blocked current against wavelength at constant source power.
2. (Critical) I against pulse energy at peaks and between them.
3. (Critical) Illumination from both sides, thickness series and symmetric contacts for the zero-bias current.
4. The single-crystal refinement and SHG data for these crystals.
5. Absorption-edge measurement; unconstrained fits.
6. Powers and spot sizes for Fig. 3; a second device; time-resolved response.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: direct gap 2.35 eV | established in part |
| A-08: higher-energy transitions | established |
| B-01: 1PA photocurrent | established |
| B-02: non-centrosymmetric | not established (cannot be evaluated here) |
| C-01: 2PA photocurrent | not established |
| C-05: sub-gap excitonic transitions | not established |
| C-06: 85 meV phonon progression | contradicted |
| D-01: zero-bias photocurrent | established |
| D-02: polarity set by energy and polarization | established |
| D-10: linear to square-root law | established in part |
| D-11: consistent with shift current | established in part |
| D-12: switchable shift current | not established |
| E-01: candidate platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS stoichiometry | 1 | Cannot Evaluate | Minor | High |
| A-02 | Phase purity from Raman and PL | 1 | Partially Supported | Minor | Medium |
| A-03 | Growth method | 1 | Contradicted | Minor | High |
| A-04 | Four transitions in all three spectra | 2 | Partially Supported | Major | Medium |
| A-05 | Direct transitions from PL | 2 | Unsupported | Major | Medium |
| A-06 | Indirect assignment of IB1, IB2 | 2 | Unsupported | Minor | Medium |
| A-07 | Direct band gap of 2.35 eV | 2 | Partially Supported | Major | Medium |
| A-08 | Higher-energy transitions | 1 | Supported | none | Medium |
| A-09 | Agreement with DFT | 1 | Partially Supported | Minor | Medium |
| A-10 | Two sub-gap emission bands | 1 | Supported | none | Medium |
| A-11 | Weak reflectance energies for SG1, SG4 | 1 | Contradicted | Cosmetic | High |
| B-01 | 1PA-induced photocurrent | 1 | Supported | none | High |
| B-02 | Non-centrosymmetric semiconductor | 2 | Cannot Evaluate | Major | Medium |
| B-03 | Lateral I-V: Schottky contacts and traps | 1 | Partially Supported | Minor | Medium |
| B-04 | n-type Schottky from excitation position | 1 | Unsupported | Minor | Medium |
| B-05 | PR fit agrees with PL and reflectance | 2 | Unsupported | Major | High |
| B-06 | Photocurrent to at least 5.0 eV | 2 | Unsupported | Minor | High |
| B-07 | Cause of the vertical I-V asymmetry | 1 | Partially Supported | Minor | Medium |
| B-08 | Polarization extinction ratio | 1 | Supported | none | High |
| B-09 | Monochromator linewidth | 1 | Contradicted | Minor | High |
| C-01 | 2PA-induced photocurrent | 2 | Unsupported | Critical | High |
| C-02 | Measurable PR down to 1.15 eV | 1 | Unsupported | Major | Medium |
| C-03 | Secondary edge near 3.0 eV | 2 | Unsupported | Major | Medium |
| C-04 | Three narrow peaks in the 2PA PR | 2 | Partially Supported | Major | High |
| C-05 | Sub-gap excitonic transitions | 3 | Unsupported | Critical | High |
| C-06 | 85 meV phonon progression | 3 | Contradicted | Critical | High |
| C-07 | Exciton-enhanced, dark-exciton reading | 3 | Unsupported | Minor | Medium |
| C-08 | Peak energies within DB ranges | 1 | Contradicted | Minor | High |
| C-09 | 50 meV exciton binding | 2 | Unsupported | Minor | Medium |
| D-01 | Zero-bias photocurrent | 2 | Supported | none | High |
| D-02 | Polarity set by energy and polarization | 2 | Supported | none | Medium |
| D-03 | Sign change at 3.41 eV | 1 | Supported | none | High |
| D-04 | Sinusoid with 180 degree period | 1 | Supported | none | High |
| D-05 | Two-fold symmetry of the Cu sublattice | 2 | Unsupported | Minor | High |
| D-06 | Sign reversal from change in Berry connection | 3 | Unsupported | Major | High |
| D-07 | Sign change from the phase-gradient term | 3 | Unsupported | Major | High |
| D-08 | Enhanced out-of-plane R at 180 degrees | 2 | Unsupported | Minor | Medium |
| D-09 | Contacts cannot explain the sign change | 3 | Unsupported | Major | High |
| D-10 | Linear to square-root power law | 2 | Partially Supported | Major | High |
| D-11 | Consistent with shift current | 3 | Partially Supported | Major | Medium |
| D-12 | Shift current is established and switchable | 3 | Unsupported | Critical | Medium |
| D-13 | Earlier crossover at 0 degrees | 2 | Partially Supported | Minor | Medium |
| E-01 | Candidate photodetector platform | 2 | Partially Supported | Major | High |
| E-02 | Active quantum-geometric platform | 3 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Oliveira 2023 | abstract | confirmed |
| C-002 | Ghosh 2026 | full_text | confirmed |
| C-003 | Tan 2016 | full_text | confirmed |
| C-004 | Young and Rappe 2012 | full_text | confirmed |
| C-005 | Liang 2023 | full_text | confirmed |
| C-006 | Zhou 2024 | full_text | confirmed |
| C-007 | Siebenaller CLEO 2024 | none | unverified |
| C-008 | Siebenaller thesis 2025 | none | unverified |
| C-009 | Regensburg thesis record | none | removed |

## Appendix C: Limits of this review

- Refs. [3] and [4] were not opened. For [3], the publisher host is outside the network policy and another fetch was denied by the session's permission mode. A thesis record seen only in a search result (C-009) was also not opened and is not used.
- Ref. [1] was read as abstract only; most other references only as records or not at all.
- Numbers from Figs. 2a, 3d and A5 were digitized from the images in the PDF; raw data are not available.
- The coincidence of peaks with power minima is read from two figures; that the peaks are an artefact is an inference that the constant-power and dark measurements would confirm or refute. Peaks 4 and 5 are weak and were not matched to a specific power minimum.
