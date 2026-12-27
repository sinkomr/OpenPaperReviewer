# Review of "Kink boundary-induced polarity revealed by nonreciprocal charge transport in FeTe0.7Se0.3 superconductor"

| | |
|---|---|
| Paper | arXiv:2610.14728, v1 |
| Notices on the paper | none found. A published version exists (Phys. Rev. Lett. 137, 156302, doi:10.1103/73y1-qmwg) with no correction in its Crossref record; its text was not read [C-015] |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a second-harmonic voltage, odd in out-of-plane field, in FeTe0.7Se0.3 flakes with a grown-in ridge, and little of it in a flat flake. It attributes this to an in-plane polarity from unequal strain on the two sides of the ridge. The measurements show a clear signal near the superconducting transition that follows the out-of-plane field component. They do not show that the ridge polarity causes it. The most important reason: with the polarity across the ridge and the field out of plane, the paper's own rule (P×B)·I gives no signal for current across the ridge, yet that is where the largest signal is. Also, Fig. 1g disagrees with Fig. 4c by about a factor of 14 and in sign.

**In plain language.** The authors grew thin superconducting flakes with a sharp ridge and found that they conduct slightly differently for the two current directions in a magnetic field. A flat flake did much less. The effect is visible, but the data do not yet show that the ridge's bent shape is the reason, and one key figure does not match another.

## 2. What the paper establishes

- A ridge with unequal flanks and a continuous lattice in plan view (A-01, A-03); superconductivity near 12.5 K with BKT-like V-I scaling (B-01, B-02).
- The flat flake broadens more in field than the kinked devices (B-03, B-05), and its γ is far lower (C-06).
- In the kinked devices a field-antisymmetrized second harmonic of tens of mΩ appears near the transition (E-01), follows the out-of-plane component (D-04, D-07), and does not vanish merely because resistance vanishes (D-06).
- The orthogonality rule quoted for polar systems is standard (D-09).
- Methods done well: simultaneous first and second harmonic, a flat-flake comparison, rotation in both polar and azimuthal planes, two devices for the angle dependence.

## 3. Main problems

### 3.1 Critical

#### I-1: Kink polarity is not revealed by the transport (D-02, C-08, D-01)

The paper writes ΔR ∝ (P×B)·I (p. 4) and places P across the ridge. Take the ridge along y, current across it along x and B along z. A straight, uniform ridge has the mirror y → -y, which leaves I_x unchanged and flips B_z, so the B_z-odd longitudinal signal must be zero. Fig. 2d shows about 63 mΩ in that configuration, against about 18 mΩ for current along the ridge (Fig. 2e). A nonzero value needs a further asymmetry, or one-sided voltage probes near the ridge picking up a transverse second harmonic; the paper shows neither. The along-ridge signal is what the rule allows. The shape does permit an in-plane polar axis (D-01), but its direction and size are never measured. Edge-barrier vortex ratchets [C-008] and thermoelectric second harmonics [C-009] are not tested. The text calls the angular data supporting evidence; they establish which field component matters, not where P points. A real ridge can be curved or tilted, which would lift the mirror, but then the signal is not evidence for the stated polarity. Resolve with a straight-ridge device showing the selection rule, and reversal between opposite asymmetries.

### 3.2 Major

#### I-2: Fig. 1g conflicts with the rest of the data (C-03)

Fig. 1g (D1, 10 K) gives +123 mΩ at 47 µA and +4 T. Fig. 4c (D1, 10 K) gives about -9 mΩ at 50 µA and +4 T, and at most 16 mΩ at any current. Fig. 4d is also not proportional to current. The panels need stated contacts, configuration and sign convention.

#### I-3: Intrinsic origin and control are not secured (C-01, C-02, C-07)

Oddness in B is imposed by antisymmetrization (p. 13). The 2ω phase, frequency dependence, raw data and contact resistances are not given, so Nernst or Joule-heating signals [C-009] are not excluded. The signal's fall above Tc and the weak flat-flake response count against the simplest artefact. The control is one flake with different contacts and unstated thickness.

#### I-4: Strain is inferred, not measured (A-05)

Pure elastic bending with t ≈ 50 nm and R = 550 and 90 nm would give t/2R ≈ 5% and 28%, which suggests plastic relaxation. No strain map or model is shown.

#### I-5: The two mechanisms are not separated (E-03, E-07, E-08)

Eq. (2) ties γs to the 12 K value and states no parameter, fit range or uncertainty. Its source also fits this form above an effective in-field Tc0 and ascribes the lower-temperature excess to vortices, but takes γs as a free fit [C-001]. Here the curve meets the data only above 12.4 K, where γ is small, so the residual is weakly constrained. γ peaks well below the transition (Fig. 4b,e), so its enhancement does not single out fluctuations.

#### I-6: Generality is not shown (F-01)

One material, two kinked devices, no variation of kink geometry. The supported statement is about kinked FeTe0.7Se0.3 flakes.

## 4. Minor and cosmetic points

- A-02: No growth series, stress estimate or in-situ observation shows that stress relaxation during growth forms the ridge.
- A-04: Superconductivity near 12.5 K is shown; composition FeTe0.7Se0.3 is not measured anywhere in this paper.
- B-04: One flat flake of unstated thickness and geometry cannot separate a kink effect from flake-to-flake differences.
- C-04: The responses are visible; their antisymmetry follows from the stated antisymmetrization and is not an observation.
- C-05: γ agrees only within a factor of about two to five.
- D-03: In Fig. 3b the -10° trace has the largest amplitude, and Fig. 3g is flat from 10° to 90°.
- D-05: The in-plane signal is small, but 90° and 270° show opposite-sign steps that vanish near 0°.
- D-08: The agreement is with the orthogonality rule; [39,40] use in-plane fields and NbSe2 [11] is not presented as polar.
- E-02: At 12.7 K the resistance is 45 to 53 ohms of 59, which is not robust superconductivity.
- E-04: From 50 to 100 µA the signal grows 1.6-fold, not twofold.
- E-05: Saturation is seen; a drop of 0.7 mΩ at one point and no pinning measurement do not show weakened pinning.
- E-06: A vortex contribution is plausible, but R2ω does not follow Rω: it peaks and collapses while Rω keeps rising.
- F-02: The supplement is cited with a placeholder URL and was not available.
- Ref. [9] article number should read e1602390, not 054510 [C-014].
- Ref. [36] has a placeholder URL.
- Methods quote an 8 T magnet; data run to 7 T (no effect).

## 6. References

[39] and [40] support the orthogonality rule with the field in plane, not out of plane [C-001, C-002]; [11] shows perpendicular-field nonreciprocity in NbSe2, not presented as polar [C-003]. [39] supports the form of Eq. (2) and the reading of a low-temperature excess as a vortex term. [41] supports a vortex-ratchet reading in part [C-004]. [37] and [38] concern chiral transport [C-006, C-007]. [8], [32], [33], [43] support their general uses [C-005, C-012, C-011, C-010]. [13], [42], [44], [45] were not read.

## 7. Methods

Growth recipe and imaging are stated, but composition and per-device geometry are not. The harmonic measurement lacks phase, frequency and raw-data information. The control is a single flake. γ carries no uncertainty or width normalization. No data or supplement is available.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. Straight-ridge devices with current along and across, showing the selection rule, and reversal of sign between opposite asymmetries.
2. Raw ±B second harmonic with lock-in phase, two frequencies, swapped probes and contact resistances.
3. Contacts, configuration and sign convention for Fig. 1g and Fig. 4.
4. Several matched flat flakes.
5. Strain mapping and composition of measured devices.
6. A fit of γ above the in-field transition, with range and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Nonuniform strain field | established in part |
| C-01: Nonreciprocal transport under out-of-plane field | established in part |
| C-02: Negligible response in flat sheets | established in part |
| C-07: Response tied to symmetry breaking, not resistance | established in part |
| D-01: Asymmetric curvature gives in-plane polarity | established in part |
| D-02: Polarity revealed by transport (title) | not established |
| D-07: Response couples to Bz | established |
| E-08: Combined vortex and fluctuation origin | established in part |
| F-01: General route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cusp-like asymmetric ridge | 1 | Supported | none | High |
| A-02 | Growth origin of the kink | 2 | Unsupported | Minor | Medium |
| A-03 | Crystalline continuity | 1 | Supported | none | Medium |
| A-04 | Flat composition and quality | 1 | Partially Supported | Minor | Medium |
| A-05 | Nonuniform strain field | 2 | Partially Supported | Major | Medium |
| B-01 | Zero-field Tc | 1 | Supported | none | High |
| B-02 | BKT temperature | 1 | Supported | none | Medium |
| B-03 | Faster resistive onset in flat sheet | 1 | Supported | none | High |
| B-04 | Kink suppresses vortex motion | 2 | Unsupported | Minor | Medium |
| B-05 | Resistance fractions at 7 T | 1 | Supported | none | High |
| C-01 | Nonreciprocal transport under out-of-plane field | 2 | Partially Supported | Major | Medium |
| C-02 | Negligible response in flat sheets | 2 | Partially Supported | Major | High |
| C-03 | Linear current dependence and sign reversal (Fig. 1g) | 2 | Contradicted | Major | Medium |
| C-04 | Antisymmetric responses in both orientations | 2 | Partially Supported | Minor | High |
| C-05 | Comparable γ in two orientations | 2 | Partially Supported | Minor | Medium |
| C-06 | Flat γ two orders lower | 2 | Supported | none | Medium |
| C-07 | Response tied to symmetry breaking, not resistance | 2 | Partially Supported | Major | Medium |
| C-08 | Multiple tensor components | 3 | Unsupported | Major | Medium |
| D-01 | Asymmetric curvature gives in-plane polarity | 2 | Partially Supported | Major | Medium |
| D-02 | Polarity revealed by transport (title) | 3 | Unsupported | Critical | Medium |
| D-03 | Monotonic decrease with tilt | 2 | Contradicted | Minor | High |
| D-04 | Sign follows Bz | 2 | Supported | none | Medium |
| D-05 | No azimuthal evolution | 2 | Partially Supported | Minor | Medium |
| D-06 | Not explained by vanishing dissipation | 2 | Supported | none | Medium |
| D-07 | Response couples to Bz | 2 | Supported | none | High |
| D-08 | Agreement with polar superconductors | 2 | Partially Supported | Minor | Medium |
| D-09 | Orthogonality rule in polar systems | 1 | Supported | none | Medium |
| E-01 | Temperature dependence of R2ω | 1 | Supported | none | High |
| E-02 | Robust superconductivity up to 12.7 K | 1 | Partially Supported | Minor | High |
| E-03 | Fluctuations amplify γ | 2 | Unsupported | Major | Medium |
| E-04 | Linear below 100 µA | 2 | Partially Supported | Minor | High |
| E-05 | Weakening pinning at high current | 2 | Unsupported | Minor | Medium |
| E-06 | Vortex ratchet contribution | 2 | Partially Supported | Minor | Medium |
| E-07 | Deviation from paraconductivity fit is vortex term | 2 | Unsupported | Major | Medium |
| E-08 | Combined vortex and fluctuation origin | 2 | Partially Supported | Major | Medium |
| F-01 | General route | 3 | Partially Supported | Major | High |
| F-02 | Supplement shows more orientations and devices | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Itahashi et al., Nonreciprocal transport in gate-induced polar superconductor SrTiO3, Sci. Adv. 6, eaay9120 (2020) | full_text | corrected |
| C-002 | Yasuda et al., Nonreciprocal charge transport at topological insulator/superconductor interface, Nat. Commun. 10, 2734 (2019) | full_text | confirmed |
| C-003 | Zhang et al., Nonreciprocal superconducting NbSe2 antenna, Nat. Commun. 11, 5634 (2020) | full_text | confirmed |
| C-004 | Itahashi et al., Quantum and classical ratchet motions of vortices in a 2D trigonal superconductor, arXiv:1904.00611 (2019) | full_text | confirmed |
| C-005 | Hoshino et al., Nonreciprocal charge transport in two-dimensional noncentrosymmetric superconductors, arXiv:1805.05735 (2018) | abstract | confirmed |
| C-006 | Yokouchi et al., Electrical magnetochiral effect induced by chiral spin fluctuations, Nat. Commun. 8, 866 (2017) | full_text | confirmed |
| C-007 | Guo et al., Switchable chiral transport in charge-ordered kagome metal CsV3Sb5, arXiv:2203.09593 (2022) | abstract | confirmed |
| C-008 | Hou et al., Ubiquitous superconducting diode effect in superconductor thin films, Phys. Rev. Lett. 131, 027001 (2023) | abstract | confirmed |
| C-009 | Terashima et al., Apparent nonreciprocal transport in FeSe bulk crystals, arXiv:2502.08928 (2025) | abstract | confirmed |
| C-010 | Wang et al., Parallel magnetic field suppresses dissipation in superconducting nanostrips, arXiv:1802.05673 (2018) | abstract | confirmed |
| C-011 | Li et al., Field-free superconducting diode effect and magnetochiral anisotropy in FeTe0.7Se0.3 junctions, arXiv:2410.12624 (2024) | abstract | confirmed |
| C-012 | Hu et al., Chemical vapor deposition of superconducting FeTe1-xSex nanosheets, Nano Lett. 21, 5338 (2021) | abstract | confirmed |
| C-013 | Tokura and Nagaosa, Nonreciprocal responses from non-centrosymmetric quantum materials, Nat. Commun. 9, 3740 (2018) | abstract | confirmed |
| C-014 | Wakatsuki et al., Nonreciprocal charge transport in noncentrosymmetric superconductors, Sci. Adv. 3, e1602390 (2017) | metadata | unverified |
| C-015 | Li et al., Kink-Boundary-Induced Polarity Revealed by Nonreciprocal Charge Transport in FeTe0.7Se0.3 Superconductor, Phys. Rev. Lett. 137, 156302 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- Review of arXiv v1. The published version's text was not accessible (HTTP 403).
- The supplemental material was not available.
- No raw data; values were read from figures, with log-axis readings uncertain by about ±30%.
- Several sources were read only in relevant passages or abstracts; [13], [42], [44], [45] and most background references were not read.
- Device dimensions are not given, so γ could not be compared with other materials.
