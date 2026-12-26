# Review of "Non-monotonic Anomalous Hall Scaling and Anisotropic Magneto-transport in Textured Films of Noncollinear Antiferromagnetic Mn3SnN"

| | |
|---|---|
| Paper | arXiv:2612.39989, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an anomalous Hall effect (AHE) in a sputtered (001) Mn3SnN film that rises and then falls with temperature while the longitudinal conductivity changes monotonically, and attributes this to a temperature-driven rotation of the noncollinear spins. The Hall data and the dome in anomalous Hall conductivity stand, and the calculations reproduce the known symmetry rule (finite for Γ4g, zero for Γ5g). The attribution is shown only as a possibility: nothing measures the magnetic structure, the spin angle comes from a three-parameter sine fit whose solution is not unique, and the calculated conductivity is about 28 times the measured one. The angle-dependent data are on a resistivity scale 0.70 times that of the Hall film, which the paper does not explain.

**In plain language.** The film shows an electrical sideways signal that is largest at middle temperatures, and that observation is solid. The authors say tiny magnets inside the material turn as it cools and cause this. That is possible, but they did not look at the magnets directly. Another set of measurements in the paper does not match the first set in basic scale.

## 2. What the paper establishes

- A (001)-oriented film with c ≈ 4.031 Å (A-02) and metallic resistivity (B-01, B-03).
- A sign change of the ordinary Hall coefficient (C-01) and a low-field anomalous Hall term (C-03).
- A broad maximum of ρAHE and σAHE at intermediate temperature while σxx is monotonic (C-04, C-05). This is the firmest result: the values recompute from Figs. 3-4.
- A single pair of constant coefficients in the usual quadratic scaling cannot describe it (C-06).
- A sine curve with a linear angle follows the dome to within about 1.4 S/cm, as a description (D-01, D-02).
- The calculations give a maximum at Γ4g and zero at Γ5g, matching published symmetry analysis (E-01, E-02) [C-002].
- A twofold in-plane anisotropy up to 300 K and a dominant planar Hall term (F-01, F-03). The angular data are field-symmetrized and a sample tilt is estimated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No demonstrated link between temperature and magnetic structure (E-06)

The abstract says the calculations are "directly linking the nonmonotonic Hall response to temperature-driven magnetic restructuring." No measurement in the paper determines the magnetic structure at any temperature. The calculations have no temperature, and the temperature dependence of the angle is assumed in Eq. (7). The M(T) maximum is near 200 K, while the fitted Γ4g temperature is 133 K. The conclusion section words this more cautiously ("consistent with", "suggests"), and that cautious form is what the data can carry. Because this narrower form stands, the finding is Major and not Critical: the calculations (Fig. 5) show that a rotation could change the Hall conductivity, but "directly" is not supported. Rimmler et al. present spin rotation in Mn3SnN films as a conjecture in their abstract [C-004]. What would resolve it: neutron or resonant X-ray determination of the spin angle against temperature on these films.

#### I-2: Spin angle and calculations do not determine the mechanism (D-03, E-05, G-01)

- Eq. (7) depends on sin θ only, so θ and 180° − θ are equivalent: an angle that rises to 90° and returns fits the same data as the reported 23° to 176° sweep.
- The paper's p.4 says neutrons show rotation from Γ4g toward Γ5g on cooling; above 133 K the fitted model runs the opposite way. The 1977 source could be read only as an abstract [C-006]. A published survey lists Mn3SnN as Γ4g experimentally, with no temperature given [C-002].
- Calculated 305 S/cm against measured 10.85 S/cm; the cubic cell at the film's c parameter still gives 63 S/cm (that value rests on the missing supplement).
- Other sources of a dome (domain population or net moment, a minor magnetic phase, band filling: R0 changes sign) are not tested.

So rotation is a symmetry-allowed candidate, and the calculations show a possible mechanism. Resolution: the structure measurement of I-1, and a strained-cell, domain-weighted calculation.

#### I-3: Angular magnetotransport does not tie to the Hall film or show magnetic evolution (F-07, F-08; supporting F-05, F-09)

| T (K) | ρxx, Fig. 6 (µΩ cm) | ρxx, Figs. 3-4 (µΩ cm) | Ratio | PHE amplitude (Fig. 7b) | Δρ/2 (Fig. 7a) |
|---|---|---|---|---|---|
| 25 | 54.9 | 78 | 0.70 | 0.129 | 0.032 |
| 150 | 67.9 | 97 | 0.70 | 0.140 | 0.034 |
| 300 | 88.3 | 126 | 0.70 | 0.072 | 0.023 |

The paper does not say which film or device was rotated; it says the 6% N2 film has a lower resistivity (p.9), so it may be that one. The paper's arguments use the sign and temperature dependence of these coefficients, which hold as plotted, so the specimen and amplitude points alone are Minor (F-05, F-09). The Major part is the reading of them as magnetic evolution. The paper's Eqs. (8)-(9) require the planar Hall amplitude to be Δρ/2; it is 3.1 to 4.2 times that. Crystalline anisotropy in a (001) cubic film can separate the two amplitudes, but the current direction is not given. The raw coefficients peak broadly at 125-150 K, yet the normalized AMR ratio only falls in magnitude above 50 K (Fig. 7a inset), so the "enhancement" offered as evidence of magnetic evolution can follow from the rising resistivity. The planar Hall amplitude divided by the Fig. 6 ρxx also falls (0.23%, 0.21%, 0.08% at 25, 150, 300 K). Resolution: state specimen, current direction and geometry factors; compare normalized quantities on the Hall film.

## 4. Minor and cosmetic points

- A-01: a weak feature near 42.1° in Fig. 1(a) is not identified; no φ scan.
- F-05, F-09: specimen not identified; planar Hall amplitude 3-4 times Δρ/2 (see I-3).
- A-03: the bulk (002) position for a = 4.030 Å is 44.95°, not 44.60°.
- A-05: no magnetometry background procedure; the 300 K loop falls above 1 T.
- B-02: the claimed fit improvement from the T² term is not shown.
- C-07: the low-temperature scaling fit misses the 5 K point by about 50%; α and β carry no mechanism.
- F-02: the 350 K ρxx scatter (±6 µΩ cm) cannot show that a 0.04 µΩ cm modulation vanished.
- F-06: the Mn3Sn comparison values agree with the cited work; the present values inherit I-3.
- D-04, D-05, D-06, E-03, E-04: cannot be evaluated (missing supplement or unreadable source). The energies quoted for E-03 put some intermediate angle above Γ4g or below Γ5g, which is not discussed.

## 6. References

Gurung et al. supports the symmetry rule [C-002]; Sharma et al. supports the Mn3Sn values [C-001]; Zhou et al. supports periodic angle dependence for related nitrides, not Mn3SnN [C-003]; Tian et al. criticizes the simple form used in Eq. (6) [C-008]. Rimmler et al. [C-004], Fruchart et al. [C-006] and You et al. 2020 [C-005] were read only as abstracts. Feng et al. [C-009] was not read, so the bulk values taken from it are unverified. The supplement citation [36] is a placeholder.

## 7. Methods

Sound: a consistent Hall data set with a standard AHE extraction; field symmetrization and tilt estimate for angular data; a calculation whose symmetry result agrees with published work. Gaps: no structure probe, no in-plane epitaxy check, no magnetometry background, no uncertainties on Hall-derived quantities or fit angle, unidentified specimen for the angular data, supplement not posted, data on request only.

## 8. What would settle the open questions

1. Spin angle against temperature from neutron or resonant X-ray scattering on these films (resolves I-1 and most of I-2).
2. State which film and device gave Figs. 2, 6 and 7, with geometry factors and current direction (I-3).
3. Domain-weighted, strained-cell AHC calculation against angle.
4. Background-corrected out-of-plane M(H) compared with ρAHE at matching temperatures, and a phase check.
5. Post the supplement and numerical data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: ρAHE nonmonotonic | established |
| C-05: σAHE nonmonotonic, σxx monotonic | established |
| C-06: conventional scaling breaks down | established |
| D-01: sine model captures AHC(T) | established (as a description) |
| D-03: rotation toward Γ4g and back | established in part |
| E-01: Γ4g maximum, Γ5g cancellation | established |
| E-05: calculations support measured changes | established in part |
| E-06: direct link to magnetic restructuring | established in part (not as a direct link) |
| F-08: angular data as complementary evidence | established in part |
| G-01: findings establish role of symmetry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (001) texture and no secondary phase | 1 | Partially Supported | Minor | Medium |
| A-02 | c-axis parameter 4.031 Å | 1 | Supported | none | High |
| A-03 | bulk reference position | 1 | Contradicted | Cosmetic | High |
| A-04 | M(T) anomaly consistent with spin evolution | 2 | Supported | none | Medium |
| A-05 | weak uncompensated moments | 1 | Partially Supported | Minor | Medium |
| B-01 | metallic ρxx | 1 | Supported | none | High |
| B-02 | T² term improves the fit | 1 | Partially Supported | Minor | High |
| B-03 | no anomaly in ρxx(T) | 1 | Supported | none | High |
| C-01 | R0 sign change | 1 | Supported | none | High |
| C-02 | carrier density | 1 | Supported | none | High |
| C-03 | low-field nonlinearity indicates AHE | 1 | Supported | none | Medium |
| C-04 | ρAHE is nonmonotonic | 2 | Supported | none | High |
| C-05 | σAHE nonmonotonic, σxx monotonic | 2 | Supported | none | High |
| C-06 | breakdown of conventional scaling | 2 | Supported | none | Medium |
| C-07 | two branches with sign reversal | 2 | Partially Supported | Minor | High |
| D-01 | sine model captures AHC(T) | 2 | Supported | none | Medium |
| D-02 | angle runs 23° to 176° within the model | 2 | Supported | none | High |
| D-03 | rotation toward Γ4g and back toward Γ5g | 2 | Partially Supported | Major | Medium |
| D-04 | 6% film coefficient and temperature | 2 | Cannot Evaluate | Minor | High |
| D-05 | both films behave alike | 2 | Cannot Evaluate | Minor | High |
| D-06 | neutron rotation direction cited from [20] | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Γ4g maximum, Γ5g cancellation | 1 | Supported | none | High |
| E-02 | θ symmetry and equal components | 1 | Supported | none | High |
| E-03 | near-degeneracy | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | lattice-parameter dependence | 1 | Cannot Evaluate | Minor | High |
| E-05 | calculations support the measured changes | 2 | Partially Supported | Major | High |
| E-06 | direct link to magnetic restructuring | 2 | Partially Supported | Major | Medium |
| F-01 | twofold ρxx to 300 K | 1 | Supported | none | High |
| F-02 | modulation disappears at 350 K | 2 | Unsupported | Minor | High |
| F-03 | PHE dominates ρxy(φ) | 1 | Supported | none | High |
| F-04 | two extra terms added | 1 | Supported | none | Medium |
| F-05 | AMR coefficient and its temperature dependence | 2 | Partially Supported | Minor | High |
| F-06 | comparison with Mn3Sn | 1 | Partially Supported | Minor | Medium |
| F-07 | anisotropy enhanced in the same range | 2 | Partially Supported | Major | Medium |
| F-08 | angular data as evidence for magnetic evolution | 2 | Partially Supported | Major | Medium |
| F-09 | PHE amplitude | 2 | Partially Supported | Minor | High |
| G-01 | findings establish the governing role of symmetry | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sharma et al. 2023 | full text (arXiv) | confirmed |
| C-002 | Gurung et al. 2019 | full text (arXiv) | confirmed |
| C-003 | Zhou et al. 2019 | full text (arXiv) | confirmed |
| C-004 | Rimmler et al. 2023 | abstract | confirmed |
| C-005 | You et al. 2020 | abstract | confirmed |
| C-006 | Fruchart et al. 1977 | abstract | confirmed |
| C-007 | You et al. 2022 | full text (arXiv) | confirmed |
| C-008 | Tian et al. 2009 | full text (arXiv) | confirmed |
| C-009 | Feng et al. 2007 | metadata | unverified |

## Appendix C: Limits of this review

- The supplement (Figs. S1-S8, Table S1) was not available: the PDF has a placeholder, arXiv has no ancillary files, no published version is known.
- Feng et al. not read; Fruchart 1977, Rimmler 2023 and You 2020 read only as abstracts (publisher or repository refused or blocked). Full-text preprint versions were read for the other sources; published versions were not opened.
- Plot values were read from the figures; no raw data are available.
- Radiation for XRD assumed to be Cu Kα.
- No person has checked this review.
