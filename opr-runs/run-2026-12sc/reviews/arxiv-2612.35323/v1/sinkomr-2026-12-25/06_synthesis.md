# Review of "Orbital hybridization, electron–phonon coupling and magnetic excitations in trilayer nickelates"

| | |
|---|---|
| Paper | arXiv:2612.35323 v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports XAS and RIXS on Pr4Ni3O10, with some La4Ni3O10 comparison, and concludes that Pr substitution strengthens planar and weakens out-of-plane Ni–O hybridization, leaves the magnetic scale (60 meV bandwidth) unchanged, and shows substantial electron–phonon coupling to a 40 meV buckling mode. A flat mode near 39 meV in Pr4Ni3O10 whose weight follows the expected buckling form, a broad 0.4 eV excitation in both compounds and a larger plotted in-plane prepeak in Pr hold. The out-of-plane half of the central contrast is not established (I-1): it rests on one fitted component in σ-polarized spectra at one momentum, a geometry that does not excite the apical pz orbital at the absorption step. Several statements also disagree with, or are not borne out by, the paper's own figures or the cited sources (La phonon energies, O K dd features, the bilayer-only stretching mode, the explanation of ultrafast coupling strengths).

**In plain language.** The researchers shone X-rays on two closely related nickel oxide crystals to see how swapping one rare-earth element for another changes them. Some basic observations look sound. The main conclusion, that the swap changes two kinds of nickel–oxygen bonding in opposite directions, is only half supported by what is shown. Some magnetic and vibration numbers are stated more firmly than the data allow.

## 2. What the paper establishes

- Standard sample growth and instrument values (A-01, A-02) and the in-plane character of the σ prepeak (A-03).
- A broad response near 0.4 eV in both compounds (C-01) and two low-energy shoulders (C-03).
- For Pr4Ni3O10, a non-dispersive mode near 39 meV (C-04, C-08) whose relative weight follows cos²(πh) within errors (C-09). This momentum series is the strongest new result shown.
- Elastic-region intensity rising towards (1/3, 1/3) (B-05), resonance and polarization dependence (B-06), dd weight near 1.1–1.6 eV at Ni L3 (B-01, B-03).
- Agreement of the upper O K feature between La and Pr (C-06) and its energy at Ni L3 (D-06).
- Literature-based statements on lattice constants, bond angles and Tc (A-05, E-02, E-04) and the hedged density-wave suggestion (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The opposite-trend hybridization result is not established (E-01, E-03, C-02)

The only evidence for weaker out-of-plane hybridization is a smaller fitted Gaussian near 1 eV in Fig. 3a against 3b, at Q = (0.05, 0). The raw intensities near 1.1–1.2 eV differ by about 10% (≈0.34 against ≈0.37), although the La spectrum levels off there while Pr keeps a shoulder; the Pr spectrum keeps rising to the edge of the fit window, and the fitted component depends on the single linear background. All O K data shown are σ polarized; the cited orbital study [36] saw the out-of-plane feature only at grazing incidence with π polarization. No E ∥ c absorption is shown. The independent Pr study [46], using both polarizations, describes a similar overall Ni–O response in Pr and La. Settled by polarization-resolved XAS and RIXS on both compounds under matched conditions, with background variants.

![Fig. 3a,b of the paper](figures/fig3ab.png)

*What to look at: the raw points near 1.1 eV are close in the two panels, while the blue fitted components differ. From Fig. 3 of Chan et al., arXiv:2612.35323v1; cropped.*

### 3.2 Major

#### I-2: In-plane prepeak comparison lacks normalization (A-04)

Fig. 1c shows a Pr prepeak about 1.4–1.5 times the La one, both with σ polarization at normal incidence, but the normalization and detection mode are not stated (the La curve is taken from [23]), and the curves differ strongly elsewhere. The narrower statement: the plotted prepeak is larger.

#### I-3: La4Ni3O10 does not show the stated agreement in phonon energy (C-05, C-07)

Fig. 3g places the La lower-mode points at 20 and 48 meV (±3, pixel reading), against a Pr mean of 39.0 ± 2.7 meV. A "non-dispersive 40 meV mode in both compounds" is shown for Pr only. [35] gives 53 meV for the La buckling mode, which the text does not mention. A La momentum series would settle it.

![Fig. 3g,h of the paper](figures/fig3gh.png)

*What to look at: the dark filled circles at 20 and 48 meV in (g). From Fig. 3 of Chan et al., arXiv:2612.35323v1; cropped.*

#### I-4: Coupling strength and its comparison with other nickelates (C-10, C-11, C-13)

No coupling value is extracted, so "substantial" and "dominant" are not shown. The fitted 40 meV component is about three times wider than the resolution, so other modes could lie inside it. [42] finds the trilayer coupling constant (0.12–0.16) about twice the bilayer one (0.05–0.07); an extra bilayer mode would not by itself explain that, and [35] reports the stretching mode in La4Ni3O10 too.

#### I-5: Magnetic bandwidth and dispersion are not resolved (D-01, D-02, D-03, D-04, D-05)

At 81 meV resolution the fitted lower feature lies at 45–68 meV with ±12–19 meV bars and no dispersion (Fig. 4e,f). The spin-wave branch falling to zero is therefore not tested, and 60 meV is a scale, not a measured bandwidth. [46], at 24.5 meV resolution, fits about 20–85 meV with softening at the ordering vector, while also finding exchange scales similar to La4Ni3O10, which supports comparability in a rough sense.

#### I-6: The outlook on Tc rests on factors not established here (E-05)

The hedged suggestion is reasonable, but the hybridization factor depends on I-1 and the density-wave factor comes from other work.

## 4. Minor and cosmetic points

- A-06: the fluorescence-weight comparison with La is made against another study's map, with no overlay or ratio.
- B-02, B-04: the O K spectrum in Fig. 2a shows no feature at 1.6 eV and at most a weak shoulder near 1.1 eV, against the text's "both edges".
- C-12: [35] finds the bond-stretching mode in La4Ni3O10 as well; it is stronger in the bilayer, so "additionally" should read "more pronounced".
- D-07: the bimagnon assignment is tentative. [36] supports it at the O K edge in La4Ni3O10; [23] reads the Ni L3 feature near 0.1 eV as a local spin excitation, which the paper does not discuss.
- C-14: the coupling information is relative, one mode, one direction.
- E-07: the "consistent" independent study resolves a wider magnetic energy range and reports no La–Pr hybridization contrast.
- Error bars and ± values are undefined; the Fig. 2a O K curve has no stated conditions; no data availability statement; supplementary notes are not included.

## 6. References

[23], [39], [38], [22], [21], [9], [24], [28] support their use. [35], [36], [46] and [42] support it in part (see I-1, I-3, I-4). [2] supports the La Tc (abstract). Other references were not read.

## 7. Methods

Sound: momentum series of the Pr phonon and its comparison with the buckling form; raw data plotted with fits. Gaps: XAS normalization; single polarization and one linear background for the orbital claim; coarse resolution for magnetism; no coupling-strength analysis; undefined uncertainties.

## 8. What would settle the open questions

1. (Critical) O K XAS with E ∥ c and E ⊥ c, and π- and σ-polarized RIXS, on Pr and La crystals in one session, with stated normalization and background variants.
2. La4Ni3O10 O K momentum series with fitted energies and uncertainties.
3. Higher-resolution Ni L3 data with outgoing-polarization analysis, and temperature dependence of the ~110 meV feature.
4. Detuning study of the phonon, with a stretching component in the fit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: stronger planar hybridization | established in part |
| C-02: weaker 1.1 eV feature | established in part |
| C-04: flat Pr modes and energies | established |
| C-07: 40 meV buckling mode in both | established in part |
| C-10: substantial electron–phonon coupling | established in part |
| D-02: 60 meV bandwidth | established in part |
| D-04: comparable magnetic scales | established in part |
| E-01: reduced out-of-plane hybridization | not established |
| E-03: orbital-dependent effect | not established |
| E-05: other factors influence Tc | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth method | 1 | Supported | none | Medium |
| A-02 | Energy resolution | 1 | Supported | none | Medium |
| A-03 | Prepeak orbital character | 1 | Supported | none | High |
| A-04 | Stronger planar hybridization | 2 | Partially Supported | Major | Medium |
| A-05 | Lattice constants as cause | 1 | Supported | none | Medium |
| A-06 | Enhanced fluorescence-like weight | 2 | Unsupported | Minor | Medium |
| B-01 | dd excitations at the Ni L3 edge | 1 | Supported | none | Medium |
| B-02 | dd excitations at the O K edge | 1 | Contradicted | Minor | High |
| B-03 | Assignment of dd features | 1 | Supported | none | Medium |
| B-04 | Hybridization from similar energies | 1 | Unsupported | Minor | High |
| B-05 | Quasielastic momentum dependence | 1 | Supported | none | Medium |
| B-06 | Resonance and polarization dependence | 1 | Supported | none | Medium |
| C-01 | 0.4 eV response in both compounds | 1 | Supported | none | High |
| C-02 | 1.1 eV feature weaker in Pr | 2 | Partially Supported | Major | Medium |
| C-03 | Two features below 0.2 eV | 1 | Supported | none | Medium |
| C-04 | Flat energies and means in Pr | 2 | Supported | none | Medium |
| C-05 | La energies agree with Pr | 1 | Contradicted | Major | High |
| C-06 | La upper-mode energy agrees | 1 | Supported | none | Medium |
| C-07 | Non-dispersive 40 meV buckling mode in both | 2 | Partially Supported | Major | High |
| C-08 | Optical phonon assignment | 1 | Supported | none | High |
| C-09 | cos² momentum dependence | 2 | Supported | none | Medium |
| C-10 | Substantial electron-phonon coupling | 2 | Partially Supported | Major | Medium |
| C-11 | Dominant coupling to buckling mode | 2 | Unsupported | Major | Medium |
| C-12 | Bilayer-only stretching mode | 2 | Partially Supported | Minor | High |
| C-13 | Explains ultrafast coupling strengths | 2 | Unsupported | Major | Medium |
| C-14 | EPC information for theory | 2 | Partially Supported | Minor | Medium |
| D-01 | Lower mode disperses to 60 meV | 2 | Partially Supported | Major | High |
| D-02 | 60 meV bandwidth comparable to La | 2 | Partially Supported | Major | Medium |
| D-03 | Spin-wave calculation captures dispersion | 2 | Unsupported | Major | High |
| D-04 | Comparable magnetic energy scales | 2 | Partially Supported | Major | Medium |
| D-05 | Bandwidth well determined | 2 | Unsupported | Major | Medium |
| D-06 | Upper feature energy | 1 | Supported | none | Medium |
| D-07 | Bimagnon at both edges | 2 | Partially Supported | Minor | Medium |
| E-01 | Reduced out-of-plane hybridization | 2 | Unsupported | Critical | Medium |
| E-02 | Tilting and bond angle | 1 | Supported | none | High |
| E-03 | Orbital-dependent effect of substitution | 2 | Unsupported | Critical | Medium |
| E-04 | Different optimal Tc | 1 | Supported | none | High |
| E-05 | Other factors influence Tc | 2 | Partially Supported | Major | Medium |
| E-06 | Density-wave competition hypothesis | 2 | Supported | none | Medium |
| E-07 | Independent study consistent | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [23] arXiv:2604.04643 | full_text | confirmed |
| C-002 | [21] doi:10.1103/PhysRevX.15.021008 | abstract | confirmed |
| C-003 | [2] doi:10.1038/s41586-024-07553-3 | abstract | confirmed |
| C-004 | [36] arXiv:2509.20727 | full_text | confirmed |
| C-005 | [22] arXiv:1904.10048 | full_text | confirmed |
| C-007 | [9] doi:10.1038/s41467-024-53863-5 | full_text | confirmed |
| C-008 | [46] arXiv:2610.09210 | full_text | confirmed |
| C-009 | [35] arXiv:2609.04532 | full_text | confirmed |
| C-010 | [42] arXiv:2403.05012 | full_text | confirmed |
| C-011 | [39] arXiv:1906.01270 | full_text | confirmed |
| C-012 | [38] arXiv:1605.03129 | full_text | confirmed |
| C-013 | [28] doi:10.1038/s41467-025-62294-9 | abstract | confirmed |
| C-014 | [24] arXiv:2602.03658 | abstract | confirmed |
| C-015 | Correction to [9], doi:10.1038/s41467-024-54993-6 | full_text | confirmed |
| C-016 | Correction to [28], doi:10.1038/s41467-026-69758-6 | full_text | confirmed |

The checklist cards' benchmark sources were not opened in this run.

## Appendix C: Limits of this review

- Supplementary figures and notes (including the fitting details) were not available.
- Raw data are not available; values were read from figures.
- Long sources were read by section and search, not cover to cover. [42] and [39] were read in their arXiv versions.
- No quantitative RIXS or cluster calculation was made; the polarization argument in I-1 concerns the absorption step and experts may weigh it differently.
