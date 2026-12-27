# Review of "Visualizing d-wave pairing symmetry at the atomic scale in a cuprate high-Tc superconductor by Josephson tunneling"

| | |
|---|---|
| Paper | arXiv:2611.11339v1 |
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

The paper scans a Pb-coated superconducting tip over optimally doped Bi2Sr2Ca2Cu3O10+δ and reports that the Josephson signal is strong above the oxygen sites of the CuO2 plane and nearly absent above Cu sites and plaquette centres, as predicted for an s-wave tip on a d-wave sample. The sub-unit-cell pattern is well supported: point spectra in three regions and a current map show it, with the periodicity and position of the oxygen sublattice, and it is evidence for d-wave pairing. One headline statement is narrower than written: in the map, the current on the predicted zero lines is about a third of the oxygen-site value, not nearly zero. Competing gap symmetries were not modelled, so the evidence favours d-wave without a quantitative exclusion of admixtures.

**In plain language.** The experiment sees a pattern inside each repeating tile of the crystal that theory expects if the superconducting pairs have the "d-wave" shape. The pattern is clear. The places where it should disappear entirely are only partly dark in the full image.

## 2. What the paper establishes

- A Pb tip with a 1.41 meV gap, behaving as expected for Josephson tunnelling on Pb (B-01, B-02), and a phase-diffusive Josephson-like peak on Bi-2223 with Im proportional to gJ (B-03, B-04).
- Clear signal above O sites and, at the sampled Cu and hollow points, signal at the noise level, in three regions (C-01, C-02, C-03).
- Maps whose dominant modulation has the O-sublattice period, registered to the lattice within about 0.04 nm, with equal means on the two O sublattices (C-04, C-05, C-06).
- Gap variations of about 2 % that cannot explain the contrast (D-01, D-02, D-03).
- Qualitative agreement with the published d-wave calculation, and on that basis real-space evidence for d-wave pairing (E-02, E-03, E-04, E-05).
- SJTM resolving a symmetry-sensitive pattern in this compound; the comparison with s-wave samples rests on the cited preprint (F-05).
- A surface and two-gap spectrum in line with earlier work (A-02 to A-05), and accurately reported background (F-01 to F-04).

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

#### I-1: The diagonal signal in the maps is reduced, not nearly zero (C-07)

Inverting the colour scales of Fig. 4b, c gives mean |current| at ±90 µV of about 0.19 pA near O positions, 0.07 pA at plaquette centres and 0.06 pA around Cu (the Cu pixels are hidden under the overlaid markers). The point spectra of Fig. 3 show a contrast above 10. Finite resolution, drift, a smooth background or an s-like admixture could each leave a residual, and none is separated. Related: map currents are typically 3-4 times smaller than point-spectrum currents at the same setpoint magnitude and current, and the peak current varies about four-fold between O sites. These figures come from the published images, not from the data. Site averages and line cuts of the raw grids, with a noise floor, would resolve it.

## 4. Minor and cosmetic points

- E-05, F-05 (supported): the paper does not compute what a sign-preserving or mixed gap would give through the same surface Wannier function and setpoint, gives no normal-resistance normalisation, and its own null is on Pb, a different lattice. The symmetry argument (no cancellation without a sign change) and ref. 25 carry the interpretation; model maps would strengthen it.
- A-01: no Tc or doping characterization supports "optimally doped".
- B-05: on Bi-2223, gJ ∝ Iset^(2.8 ± 0.1) (read from Fig. 2d, assuming evenly spaced setpoints), against 2 expected for Ic ∝ GN. Signal ratios should not be converted to Ic² ratios without a calibration.
- E-01: |Wk(r)|² is invariant only when k and r are transformed together; the conclusion is unaffected.
- F-04: ref. 23 already reports the same pattern on Bi-2212; saying so would help the reader place this result.
- The theory used is for Bi-2212 (E-03); the text does not say so.
- The number of crystals and tips, the rule for choosing spectral points and drift correction are not stated.
- ED Fig. 6 caption says Cu spectra are blue; the plot shows yellow.
- Wording: "hase been demonstrated", "signals at be detected", "refection", "These leads".

## 6. References

Ref. 25 supports the theoretical prediction, for Bi-2212. Ref. 23 (a preprint) supports the statement it is cited for. Refs. 31, 14 and 15 support their use in part. Background refs. 2, 4-13, 24, 26, 27 and 29 were checked at abstract level. The other references were checked only as records (ref. 28 not at all).

## 7. Methods

Sound: tip calibration on Pb, agreement of both bias polarities, lattice registry, the gap-variation control. Gaps: no junction-conductance scaling on Bi-2223, no normal-resistance normalisation, no quantitative map statistics or model comparison, no Tc or replication counts, data only on request.

## 8. What would settle the open questions

1. Site averages and line cuts of the raw current grids with noise floor and offsets (I-1).
2. Calculated |Ic/G| maps for d-wave, s, extended-s and d+s gaps with the same orbital and setpoint, fitted to Fig. 4 (I-1; would also strengthen E-05).
3. An RN(r) map in the same field and Im·RN².
4. gJ against measured GN on Bi-2223 O sites.
5. Tc of the crystals, numbers of crystals and tips, and deposited data.

Items 1 and 2 are the smallest set for the Major issue.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: distinct signal above O sites | established |
| C-04: maps peak above O sites | established |
| C-06: pronounced intra-unit-cell modulation | established |
| C-07: signal nearly vanishes on diagonals | established in part |
| E-04: pattern agrees with d-wave theory | established |
| E-05: evidence for d-wave pairing | established |
| F-05: SJTM established as a powerful approach | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample is optimally doped | 1 | Unsupported | Minor | High |
| A-02 | BiO surface lattice and supermodulation | 1 | Supported | — | High |
| A-03 | two-gap spectrum | 1 | Supported | — | Medium |
| A-04 | mean gaps 43.8, 52.8 meV | 1 | Supported | — | High |
| A-05 | Bi-2223 has highest Tc in family | 1 | Supported | — | Medium |
| B-01 | tip calibration on Pb | 1 | Supported | — | High |
| B-02 | tip gap 1.41 meV | 1 | Supported | — | High |
| B-03 | phase-diffusive junction | 1 | Supported | — | High |
| B-04 | Im proportional to gJ | 1 | Supported | — | High |
| B-05 | gJ, Im proportional to Ic² | 2 | Partially Supported | Minor | Medium |
| C-01 | signal above O sites | 2 | Supported | — | High |
| C-02 | point spectra vanish on Cu and hollow | 2 | Supported | — | High |
| C-03 | reproduced in other regions | 2 | Supported | — | Medium |
| C-04 | maps peak at O sites | 2 | Supported | — | High |
| C-05 | Cu positions under Bi | 1 | Supported | — | Medium |
| C-06 | intra-unit-cell modulation | 2 | Supported | — | High |
| C-07 | signal nearly vanishes on diagonals | 2 | Partially Supported | Major | Medium |
| D-01 | gap spread 0.87, 0.78 meV | 1 | Supported | — | High |
| D-02 | site spectra similar | 1 | Supported | — | High |
| D-03 | gap variation not the cause | 2 | Supported | — | High |
| E-01 | γ and |W|² invariant | 1 | Partially Supported | Cosmetic | High |
| E-02 | symmetry zeros on diagonals | 2 | Supported | — | High |
| E-03 | theory: maximum above O | 1 | Supported | — | High |
| E-04 | pattern agrees with d-wave theory | 2 | Supported | — | Medium |
| E-05 | evidence for d-wave pairing | 2 | Supported | — | Medium |
| F-01 | phase-sensitive background | 1 | Supported | — | Medium |
| F-02 | c-axis Pb/cuprate currents | 1 | Supported | — | Medium |
| F-03 | twist-junction questions | 1 | Supported | — | Medium |
| F-04 | prior SJTM demonstration | 2 | Supported | — | Medium |
| F-05 | SJTM established as powerful approach | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Choubey & Hirschfeld, Theory of Josephson scanning microscopy with s-wave tip on unconventional superconducting surface: application to Bi2Sr2CaCu2O8+δ, Phys. Rev. B 110, 184519 (2024) (doi:10.1103/PhysRevB.110.184519) | full_text | confirmed |
| C-002 | Wei et al., Direct real-space imaging of sign-reversal superconducting state by scanning Josephson tunneling, arXiv:2610.38421 (2026) (arXiv:2610.38421) | full_text | confirmed |
| C-003 | Jäck et al., Critical Josephson current in the dynamical Coulomb blockade regime, Phys. Rev. B 93, 020504 (2016) (doi:10.1103/PhysRevB.93.020504) | full_text | confirmed |
| C-004 | O'Mahony et al., On the Electron Pairing Mechanism of Copper-Oxide High Temperature Superconductivity, arXiv:2108.03655 (2021) (arXiv:2108.03655) | full_text | confirmed |
| C-005 | Kimura et al., Scanning Josephson Tunneling Microscopy of Single-Crystal Bi2Sr2CaCu2O8+δ with a Conventional Superconducting Tip, Phys. Rev. Lett. 101, 037002 (2008) (doi:10.1103/PhysRevLett.101.037002) | full_text | confirmed |
| C-006 | Choubey et al., Universality of scanning tunneling microscopy in cuprate superconductors, Phys. Rev. B 96, 174523 (2017) (doi:10.1103/PhysRevB.96.174523) | full_text | confirmed |
| C-007 | Tsuei & Kirtley, Pairing symmetry in cuprate superconductors, Rev. Mod. Phys. 72, 969 (2000) (doi:10.1103/RevModPhys.72.969) | abstract | confirmed |
| C-008 | Van Harlingen, Phase-sensitive tests of the symmetry of the pairing state in the high-temperature superconductors, Rev. Mod. Phys. 67, 515 (1995) (doi:10.1103/RevModPhys.67.515) | abstract | confirmed |
| C-009 | Wollman et al., Experimental determination of the superconducting pairing state in YBCO from the phase coherence of YBCO-Pb dc SQUIDs, Phys. Rev. Lett. 71, 2134 (1993) (doi:10.1103/PhysRevLett.71.2134) | abstract | confirmed |
| C-010 | Tsuei et al., Pairing Symmetry and Flux Quantization in a Tricrystal Superconducting Ring of YBa2Cu3O7-δ, Phys. Rev. Lett. 73, 593 (1994) (doi:10.1103/PhysRevLett.73.593) | abstract | confirmed |
| C-011 | Sun et al., Observation of Josephson pair tunneling between a high-Tc cuprate and a conventional superconductor (Pb), Phys. Rev. Lett. 72, 2267 (1994) (doi:10.1103/PhysRevLett.72.2267) | abstract | confirmed |
| C-012 | Kouznetsov et al., c-Axis Josephson Tunneling between YBa2Cu3O7-δ and Pb, Phys. Rev. Lett. 79, 3050 (1997) (doi:10.1103/PhysRevLett.79.3050) | abstract | confirmed |
| C-013 | Mößle & Kleiner, c-axis Josephson tunneling between Bi2Sr2CaCu2O8+x and Pb, Phys. Rev. B 59, 4486 (1999) (doi:10.1103/PhysRevB.59.4486) | abstract | confirmed |
| C-014 | Zhu et al., Presence of s-Wave Pairing in Josephson Junctions Made of Twisted Ultrathin Bi2Sr2CaCu2O8+x Flakes, Phys. Rev. X 11, 031011 (2021) (doi:10.1103/PhysRevX.11.031011) | abstract | confirmed |
| C-015 | Wang et al., Prominent Josephson tunneling between twisted single copper oxide planes of Bi2Sr2-xLaxCuO6+y, Nat. Commun. 14, 5201 (2023) (doi:10.1038/s41467-023-40525-1) | abstract | confirmed |
| C-016 | Zhu et al., Persistent Josephson tunneling between Bi2Sr2CaCu2O8+x flakes twisted by 45° across the superconducting dome, Phys. Rev. B 108, 174508 (2023) (doi:10.1103/PhysRevB.108.174508) | abstract | confirmed |
| C-017 | Wang et al., Correlating the charge-transfer gap to the maximum transition temperature in Bi2Sr2Can-1CunO2n+4+δ, Science 381, 227 (2023) (doi:10.1126/science.add3672) | abstract | confirmed |
| C-018 | Zou et al., Effect of Structural Supermodulation on Superconductivity in Trilayer Cuprate Bi2Sr2Ca2Cu3O10+δ, Phys. Rev. Lett. 124, 047003 (2020) (doi:10.1103/PhysRevLett.124.047003) | abstract | confirmed |
| C-019 | Hao et al., Anomalous Doping Evolution of Superconductivity and Quasiparticle Interference in Bi2Sr2Ca2Cu3O10+δ Trilayer Cuprates, Phys. Rev. Lett. 125, 237005 (2020) (doi:10.1103/PhysRevLett.125.237005) | abstract | confirmed |
| C-020 | Naaman et al., Fluctuation Dominated Josephson Tunneling with a Scanning Tunneling Microscope, Phys. Rev. Lett. 87, 097004 (2001) (doi:10.1103/PhysRevLett.87.097004) | abstract | confirmed |
| C-021 | Ingold et al., Cooper-pair current through ultrasmall Josephson junctions, Phys. Rev. B 50, 395 (1994) (doi:10.1103/PhysRevB.50.395) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data: numbers for Figs. 2 and 4 were read from the published images (colour-scale inversion for Fig. 4; fit errors quoted exclude reading and inversion error). The scripts used are not part of this folder.
- Many sources were read only as abstracts, and ref. 28 was not reached. Refs. 1, 3, 16-22, 30 and 32 were checked as records only.
- Full-text sources were read in the relevant passages, from arXiv or OSTI copies, not the publisher versions.
- No calculation of alternative order parameters was done here.
