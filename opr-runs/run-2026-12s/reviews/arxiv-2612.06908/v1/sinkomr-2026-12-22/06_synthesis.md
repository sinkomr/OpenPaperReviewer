# Review of "Exceptionally low thermal conductivity of ultra-thin amorphous SrTiO3 films on Si substrate"

| | |
|---|---|
| Paper | arXiv:2612.06908, v1 |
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

The paper measures, by time-domain thermoreflectance, the thermal resistance of 2, 4 and 8 nm crystalline and amorphous SrTiO3 films between Pt and Si. It reports a conductivity of about 0.26 W m⁻¹ K⁻¹ for amorphous SrTiO3, below two minimum-conductivity estimates, and a substrate "apparent conductivity" that changes with the overlying film. The data clearly show that the amorphous films add much more resistance per nanometre than the crystalline ones. The number 0.26 is less secure: it is the slope between two films, with no uncertainty and no third point to test the line. The substrate effect is clear only for one partly crystalline sample, so the proposed spectral-phonon explanation is a hypothesis.

**In plain language.** Very thin glassy films of this oxide hold back heat much more than crystalline ones. Exactly how poorly they conduct rests on only two film thicknesses. A second finding, about how the film changes heat flow into the silicon underneath, is mostly within the measurement scatter.

## 2. What the paper establishes

- The measured conductances fall with thickness, much faster for the amorphous series (B-03), and this reflects resistance inside the film (C-01).
- The 4 nm pair is shown to be crystalline and amorphous (A-01).
- Treating each film with its interfaces as one resistance is justified by the film thinness (B-04).
- The two model limits reproduce on recomputation (C-10, C-11), and the density ratio matches the cited measurements (C-15).
- Conductances are reproducible over five modulation frequencies (B-01, as a repeatability result), and all fitted Si values lie below bulk (D-02), with one sample frequency-dependent (D-01).
- The exclusion of the partly crystalline film from the fit is disclosed and the point is still plotted.

## 3. Main problems

### 3.1 Critical

None. Each affected headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The amorphous conductivity and intercept rest on two thicknesses (C-02, C-07, C-12)

The a-SrTiO3 line uses only the 2 and 4 nm films (Fig. 3). It reproduces 0.26 W m⁻¹ K⁻¹ and about 154 MW m⁻² K⁻¹, but two points cannot show linearity or test that both films have the same interfaces. This review's propagation of the plotted error bars gives about 0.23–0.30 W m⁻¹ K⁻¹ and 128–192 MW m⁻² K⁻¹, before any interlayer or thickness uncertainty. The excluded 8 nm film lies about 9.7 m² K GW⁻¹ below the line; including it would give about 0.47, still below both minimum-conductivity estimates. Its exclusion is reasonable if it is partly crystalline, but it leaves no test. The comparison with the estimates also survives the assumed sound velocity. Resolution: three or more fully amorphous thicknesses, measured thickness and interlayer, and fit uncertainties.

#### I-2: Substrate differences are mostly unresolved (D-03, D-04, D-05)

Five of six five-frequency averages lie between about 114 and 124 W m⁻¹ K⁻¹ with plotted bars of about ±6 to ±9. Only the 8 nm amorphous film (about 104, falling about 30% with frequency) stands apart; it is partly crystalline and its two fit parameters are correlated there. With differences this small, neither a dependence on the film nor the absence of a relation with Geff can be established from these samples. The paper's literature points (Fig. 4c) could not be checked (D-06). Resolution: a Pt/Si reference, repeated measurements, defined relative uncertainties.

#### I-3: The spectral-transmission explanation is a hypothesis (D-07, D-08)

No transmission spectrum is measured or computed for these stacks. The cited calculation is for Al/Si [C-010]. The abstract says "may"; the conclusion says the behavior "suggests" the layer modifies the spectrum, and neither rests on an analysis of these samples (the text defers it to future work).

## 4. Minor and cosmetic points

- The higher a-SrTiO3 Gd=0 is attributed to bonding and anharmonicity without a test; the cited simulation is for Au on Si and SiO2 [C-007], and different interlayers are not excluded (C-04).
- The linearity offered for neglecting quasi-ballistic transport is empty for a-SrTiO3 (two points); the cited a-Si and a-Ge linearity is confirmed [C-019] (C-09).
- The introduction's "effective values for the 2 and 4 nm films" are not defined. If they are d·Geff (this review computes 0.14 and 0.18 W m⁻¹ K⁻¹), they include both interfaces, and the crystalline films (0.14–0.44) also fall below 0.59 (C-13).
- A confinement contribution is asserted and not shown; the disorder contrast is supported (C-14).
- c-SrTiO3 κ ≈ 2 has no uncertainty; thickness pairs give 1.3 and 2.9 (C-05).
- Boundary scattering is cited to a silicon study (C-06).
- "Among the lowest" inherits the uncertainty of 0.26 (C-08).
- The anharmonicity mechanism is stated as untested (C-18); the localized-mode remark has no direct support (D-10).
- "49 nm" and "17 nm" read as penetration depths but match the thickness limits; reword (B-04).
- The c-SrTiO3 Gd=0 (~70) is not close to the quoted 111–145 (C-03).
- Frequency constancy does not test common systematic errors (B-01).
- The general "spectral characteristics" implication rests on D-07 (E-03).
- Items resting on the missing supplement or unread sources: A-02, A-03, A-04, B-02, C-03, C-16, D-06.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs. 21, 22, 23, 24, 26 and 32 report what they are cited for. Refs. 17, 20, 30 and 31 support narrower or different-system statements. Refs. 3, 11 (specific numbers), 16 (values) and 29 could not be read well enough to judge. Ref. 24's densities come from thick, off-stoichiometric films. Ref. 23 carries a Publisher's Note (APL Mater. 10, 069901) that was not read.

## 7. Methods

Five-frequency TDTR with well-matched fits is sound as a measurement of the stack conductance. The gaps are: two-thickness amorphous analysis; no uncertainty on derived quantities; no reference sample for the substrate comparison; film density, composition and thickness not reported as measured; model sound velocity assumed; supplement unavailable.

## 8. What would settle the open questions

1. Fully amorphous films at three or more measured thicknesses, with interlayer characterization and fit uncertainties (smallest set for I-1).
2. A Pt/Si reference and repeated spots, with relative κapp uncertainties (I-2).
3. A thick amorphous film to separate disorder from confinement (C-14).
4. Measured density and sound velocity.
5. A phonon transport or interface calculation for Pt/SrTiO3/Si (C-04, I-3).
6. Posting S1–S5 and Table S2.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: conductance falls with thickness, faster when amorphous | established |
| C-02: zero-thickness conductance about twice as high for amorphous | established in part |
| C-07: amorphous conductivity about 0.26 W m⁻¹ K⁻¹ | established in part |
| C-12: below both minimum-conductivity estimates | established in part |
| D-03: substrate κapp varies with the film | established in part |
| D-05: Geff not the primary factor | established in part |
| D-07: may be due to spectral transmission | established in part |
| D-08: film modifies spectral transmission | established in part |

For D-07 and D-08, "established in part" means only that the mechanism is a candidate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 4 nm films are crystalline and amorphous | 1 | Supported | none | High |
| A-02 | 8 nm "amorphous" film is partly crystalline | 1 | Cannot Evaluate | Minor | High |
| A-03 | Interlayer of 1–2 nm at the SrTiO3/Si interface | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Pt is about 92 nm in all samples | 1 | Cannot Evaluate | Minor | High |
| B-01 | Frequency independence shows robustness | 1 | Partially Supported | Minor | High |
| B-02 | Geff and κapp are weakly correlated | 1 | Cannot Evaluate | Minor | High |
| B-03 | Geff falls with thickness, faster for amorphous films | 1 | Supported | none | High |
| B-04 | Film plus interfaces may be fitted as one interface | 1 | Supported | none | Medium |
| C-01 | Film adds thermal resistance | 1 | Supported | none | High |
| C-02 | Zero-thickness conductance is twice as high for a-SrTiO3 | 2 | Partially Supported | Major | Medium |
| C-03 | Gd=0 comparable to Al/oxide/Si values | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | Higher a-SrTiO3 Gd=0 attributed to bonding and anharmonicity | 2 | Unsupported | Minor | Medium |
| C-05 | c-SrTiO3 conductivity about 2 W/mK | 2 | Partially Supported | Minor | High |
| C-06 | c-SrTiO3 reduction is due to boundary scattering | 1 | Partially Supported | Minor | Medium |
| C-07 | a-SrTiO3 conductivity about 0.26 W/mK | 3 | Partially Supported | Major | High |
| C-08 | Among the lowest values reported | 2 | Partially Supported | Minor | High |
| C-09 | Quasi-ballistic transport negligible, shown by linearity | 2 | Partially Supported | Minor | High |
| C-10 | Cahill minimum is 0.94 W/mK | 1 | Supported | none | High |
| C-11 | Diffuson limit is 0.59 W/mK | 1 | Supported | none | High |
| C-12 | a-SrTiO3 lies below both minimum-conductivity models | 3 | Partially Supported | Major | Medium |
| C-13 | 2 and 4 nm effective values lie below the limits | 3 | Partially Supported | Minor | Medium |
| C-14 | Disorder and confinement strongly suppress transport | 2 | Partially Supported | Minor | High |
| C-15 | Density ratio 0.75 is at the upper end of measured values | 1 | Supported | none | High |
| C-16 | Other amorphous materials are not below their limits | 1 | Cannot Evaluate | Minor | High |
| C-17 | Amorphous Si below the Cahill minimum has been reported | 1 | Supported | none | Medium |
| C-18 | Anharmonicity may explain the low conductivity | 2 | Unsupported | Minor | High |
| D-01 | κapp independent of frequency except the 8 nm a film | 1 | Supported | none | High |
| D-02 | All averages are below bulk Si | 1 | Supported | none | High |
| D-03 | κapp varies with crystallinity and thickness | 2 | Partially Supported | Major | High |
| D-04 | Variations reflect the film and interfaces | 2 | Partially Supported | Major | Medium |
| D-05 | Geff is not the main factor controlling κapp | 2 | Partially Supported | Major | Medium |
| D-06 | Literature data also show no correlation | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Variation may be related to spectral transmission | 2 | Partially Supported | Major | Medium |
| D-08 | Conclusion: SrTiO3 layer modifies spectral transmission | 3 | Partially Supported | Major | Medium |
| D-09 | BTE work: long-mean-free-path injection raises κapp | 1 | Supported | none | Medium |
| D-10 | 8 nm a result linked to localized modes | 3 | Unsupported | Minor | High |
| E-01 | Heat transport in a-SrTiO3 is poorly understood | 1 | Supported | none | Medium |
| E-02 | Low conductivity may concentrate Joule heat | 1 | Supported | none | Medium |
| E-03 | Spectral characteristics must be considered | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu, J. et al., Rev. Sci. Instrum. 84, 034902 (2013) | metadata | unverified |
| C-002 | Jiang, P., Qian, X., Yang, R., Tutorial: Time-domain thermoreflectance (TDTR)..., J. Appl. Phys. 124, 161103 (2018) | full_text | confirmed |
| C-003 | Hanzig, F. et al., J. Appl. Crystallogr. 48, 393 (2015) | full_text | confirmed |
| C-004 | Ci, P. et al., Anomalously Low Thermal Conductivity in Undercoordinated Amorphous Silicon, Phys. Rev. Lett. (2026) | abstract | confirmed |
| C-005 | Medvedeva, J. E. et al., Phys. Rev. Materials 6, 075605 (2022) | abstract | confirmed |
| C-006 | Scott, E. A. et al., APL Materials 6, 058302 (2018) | abstract | confirmed |
| C-007 | El Hajj, J. et al., Phys. Rev. B 110, 115437 (2024) | full_text | confirmed |
| C-008 | Ghosh, K. et al., Phys. Rev. B 101, 214305 (2020) | full_text | confirmed |
| C-009 | Li, Q. et al., Sci. Rep. 7, 13747 (2017) | full_text | confirmed |
| C-010 | Jeong, D. G., Tadano, T., Lee, J. S., Apparent thermal conductivity governed by interface-injected phonon spectra, arXiv (2026) | full_text | confirmed |
| C-011 | Hua, C. et al., Phys. Rev. B 100, 085203 (2019) | abstract | confirmed |
| C-012 | Haas, B. et al., Nano Lett. 23, 5975 (2023) | abstract | confirmed |
| C-013 | Jeong, C., Datta, S., Lundstrom, M., J. Appl. Phys. 111, 093708 (2012) | abstract | confirmed |
| C-014 | Ihlefeld, J. F., Brown-Shaklee, H., Hopkins, P. E., Grain size and porosity effects on the thermal conductivity of SrTiO3 thin films (SAND2011-7422C) | full_text | confirmed |
| C-015 | Cheaito, R. et al., Phys. Rev. B 91, 035432 (2015) | metadata | unverified |
| C-016 | Agne, M. T., Hanus, R., Snyder, G. J., Energy Environ. Sci. 11, 609 (2018) | metadata | unverified |
| C-017 | Cahill, D. G., Watson, S. K., Pohl, R. O., Phys. Rev. B 46, 6131 (1992) | metadata | unverified |
| C-018 | Huang, J. D. et al., J. Appl. Phys. 94, 7341 (2003) | abstract | unverified |
| C-019 | Peng, W., Wilson, R. B., APL Mater. 10, 041111 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Information S1–S5 and Table S2 were not available.
- Publisher and some repository hosts were unreachable: refs. 3, 12, 15, 29 were confirmed only as records; refs. 11, 16, 20, 25, 30, 31, 26 only as abstracts; ref. 23 was read as its arXiv version.
- Values read from figures carry the reading uncertainties given in the extraction.
- The sound velocities (7.9 and 4.9 km s⁻¹) and film heat capacity used in this review's checks are assumptions of the review, not verified values.
- No data or code were available.
