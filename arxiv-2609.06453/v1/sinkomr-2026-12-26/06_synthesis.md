# Review of "139La nuclear quadrupole resonance studies of pressurized La4Ni3O10"

| | |
|---|---|
| Paper | arXiv:2609.06453v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 139La(2) NQR on La4Ni3O10 at ambient pressure and at about 2.3 GPa. The ambient measurements hold up: a 1/T1T peak at 139 K agreeing with susceptibility, and a broadening of the lines that sets in above it. Under pressure the signal and the relaxation upturn move clearly to lower temperature. The interpretive layer is much weaker. The argument for intertwined spin and charge order rests on a linewidth separation that assumes a field direction, which the closest prior study rejects below the transition, and on a covariance that the failure of a two-term model cannot single out. The 2.3 GPa transition temperature has no 1/T1T maximum in the data, and the pressure rates come from two points without uncertainties. No superconductivity is measured. No headline claim fails outright; several stand only in narrower form.

**In plain language.** The authors listened to lanthanum nuclei inside a nickel oxide to see how two kinds of electronic ordering behave when it is cooled and squeezed. The data show that the ordering starts at a lower temperature under pressure. They do not by themselves show how the two kinds of order are linked, how fast each weakens, or that they fight against superconductivity.

## 2. What the paper establishes

- A density-wave transition near 139 K, seen by susceptibility on two samples and by a bracketed 1/T1T maximum (A-01, C-02).
- La(2) NQR frequencies consistent with each other and with earlier reports, a correct recovery law, and smooth frequency shifts with temperature (A-04, A-05, B-05).
- Lines that broaden and become asymmetric below about 150 K, with a much stronger relaxation spread at ambient pressure (B-01, D-01).
- At about 2.3 GPa the signal survives to 116 K, the 1/T1T upturn is displaced downward, and frequencies are about 1% higher (E-06; in part E-01).
- Suppression of spin and charge order together under pressure is consistent with earlier µSR and transport work [C-003] (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The linewidth argument does not establish intertwining (D-02, D-03, D-04, D-05, D-06)

Eq. (3) takes the magnetic width to be the same on all three NQR lines. That holds for a field along c. For a field in the ab plane the ±5/2↔±7/2 line is barely affected: in our diagonalization at 2 mT the three widths are 12.0, 12.4, 12.1 kHz for a field along z and 18.1, 5.7, 0.13 kHz for a field along x. Dou et al. conclude, for the ordered state, that the La(2) field in La4Ni3O10 is perpendicular to c [C-001]. The magnetic width from Eq. (3) is then found to fall, and a negative covariance is inferred. That rejects the two-term model but not specifically its zero covariance: the equal-width assumption or fit error would also explain the fall. Near w3G/w2G = 1.5 the magnetic width is very sensitive to the ratio: w_m/w2 = 0.48, 0.22, 0 at ratios 1.40, 1.48, 1.50. The review cited for the covariance term contains none that a full-text search finds [C-005]. The short-range CDW signature claimed at La(2) depends on the same split, and Wang et al. report no significant La(2) EFG change above about 133 K, the transition temperature of their crystal [C-002]. Intertwined long-range order in this compound is nevertheless established by diffraction, NQR and µSR [C-001, C-003, C-007]; what this paper does not add is independent proof, or evidence for the short-range regime.

**Would resolve it:** the La(2) field direction, then a simulation of all three lines with modulated EFG and hyperfine field.

#### I-2: The stated contrast with La3Ni2O7 is not shown (D-07)

The cited La3Ni2O7 NQR study concludes that charge and spin orders form simultaneously at about 153 K [C-004]. Other work finds that the La3Ni2O7 transition splits, and the spin transition rises, under pressure [C-011, C-012], unlike La4Ni3O10 [C-003]. The paper bases the contrast on two La3Ni2O7 transitions that respond differently to pressure (Sec. I), while calling the nature of the second one unclear. The supportable contrast is in lineshape and pressure response, much of it from other studies.

**Would resolve it:** say which property differs, at which pressure, and compare like with like.

#### I-3: Under pressure, the transition temperature and both rates are weakly determined (E-01, E-03, E-04)

The text says 1/T1T "appears to peak" at 116 K. It rises up to the last point, which is at 116 K. The signal is lost at 115 K, so 116 K is better read as an upper estimate.

![1/T1T at 0 and 2.3 GPa; the 2.3 GPa curve still rises at its lowest point](figures/fig3b_crop.png)

*Look at the left-hand end of the blue curve: there is no maximum. From Fig. 3(b) of Zhang et al., arXiv:2609.06453v1; CC BY 4.0; cropped.*

The 10 K/GPa rate is (139 − 116)/2.3 from two points. Earlier µSR and resistivity on polycrystals give about 13 K/GPa [C-003], which the paper does not compare. The 1 K/GPa rate is a 2 K difference between two onsets read by different criteria; allowing 2 to 3 K on each (our estimate) gives about 1 ± 1.5 K/GPa. That the onset moves much less than the transition is the part that stands.

**Would resolve it:** a second probe at the same pressure, one more pressure, and uncertainties.

#### I-4: Short-range order near 150 K is a fit-based reading (B-02)

A precursor broadening is visible and another group reports one [C-002]. Component weights, residuals and a single-asymmetric-line alternative are not given, so critical fluctuations or a spread of local environments are not excluded, and the onset temperature has no stated uncertainty.

#### I-5: Intertwining under pressure cannot be tested with one line (E-07)

Only the ±5/2↔±7/2 line was measured at 2.3 GPa (note [52]), so magnetic and quadrupolar broadening cannot be separated.

#### I-6: Competition with superconductivity is not tested (F-02, F-03, F-04)

No superconductivity is measured, and the pressures are far below the range where it appears (about 15 GPa and up in Fig. 4). Suppression of the density wave is compatible with competition, which transport studies already suggest [C-008, C-009], but cannot affirm it. That the La3Ni2O7 spin order does not compete does not follow from its rise at a few GPa [C-011, C-012], given suppression at higher pressure [C-010]. The link to a lower Tc is a hypothesis.

**Would resolve it:** order parameters and superconductivity followed through 10 to 20 GPa.

## 4. Minor and cosmetic points

- A-02, E-09: the pressure has no uncertainty; Fig. 4 plots the 2.3 GPa points at about 2.0 GPa, closer to the ref. [18] trend than at the stated 2.3 GPa.
- A-03: La4Ni3O10 is trilayer, not "double layers/bilayers".
- A-06: the plotted windows exclude where La3Ni2O7 second and third lines would fall.
- B-03: commensurability cannot be judged from spectra above T_DW; incommensurability is known from other work.
- B-04: others observe La(2) signals below the transition [C-001, C-002]; wipe-out is not demonstrated.
- B-06: the G-component offset is a property of the two-peak model.
- B-07: Fig. S2(a) shows a spurious second branch; η should carry about ±0.01. The quoted frequencies give 0.096.
- C-03, C-04, E-02: the shoulder and the bump are marginal and the onsets are not defined by a stated rule.
- E-05: the density-of-states reading is one possibility; the cited theory addresses much higher pressure.
- E-08: under pressure b departs clearly from 1 only at 116 K.
- Fig. 3(e) draws T* at about 155 and 150 K, not 150 and 148 K. Ref. [36] has a placeholder "***"; ref. [34] reads "Magnetis".

## 6. References

Support their use: [28], [30], [16], [18], [24], [37], [41]. Support in part: [29] (equal broadening only for one field direction), [42] (precursor yes, La(2) charge signature no), [23] (different widths and splitting, not a contrast in intertwining), [46], [25], [26], [10], [54]. Do not support: [47] for the covariance term; [53], [55], [56] for a density-of-states change at 2.3 GPa. Could not be judged: [44] (abstract only).

## 7. Methods

Sound: the in-situ Cu2O pressure gauge, the recovery law, the susceptibility cross-check and the ambient 1/T1T maximum. Gaps: two-component fits without diagnostics; an untested field direction in the width separation; onsets without criteria or errors; two pressures without uncertainties; NQR sample details and oxygen content not stated; data only on request.

## 8. What would settle the open questions

1. Susceptibility or resistivity on the same crystal at the same pressure, and 1/T1T below 116 K. Settles I-3.
2. The La(2) field direction and a joint three-line simulation. Settles I-1.
3. Fit weights and residuals for the two-component model. Settles I-4.
4. One or two further pressures with uncertainties.
5. La(1) spectra, to see charge and spin order separately.
6. Measurements across 10 to 20 GPa. Settles I-6.

Items 1 to 3 are the smallest set that would settle most of the Major findings; there are no Critical ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: short-range DW order near 150 K | established in part |
| C-02: long-range DW at about 139 K | established |
| D-06: spin and charge orders intertwined | established in part |
| D-07: stark contrast with La3Ni2O7 | established in part |
| E-01: T_DW about 116 K at 2.3 GPa | established in part |
| E-03: long-range rate 10 K/GPa | established in part |
| E-04: short-range rate 1 K/GPa | established in part |
| F-02: SDW and CDW compete with superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ambient transition from susceptibility | 1 | Supported | none | High |
| A-02 | pressure and pressure gauge | 1 | Partially Supported | Minor | Medium |
| A-03 | layer description | 1 | Contradicted | Cosmetic | High |
| A-04 | stretched recovery law | 1 | Supported | none | High |
| A-05 | frequencies at 180 K | 1 | Supported | none | High |
| A-06 | no other phases | 1 | Partially Supported | Minor | Medium |
| B-01 | lineshape changes below 150 K | 1 | Supported | none | Medium |
| B-02 | short-range order near 150 K | 2 | Partially Supported | Major | Medium |
| B-03 | incommensurability from no splitting | 2 | Partially Supported | Minor | High |
| B-04 | cause of signal loss | 1 | Unsupported | Minor | Medium |
| B-05 | linear frequency shift | 1 | Supported | none | High |
| B-06 | G-component frequency offset | 2 | Partially Supported | Minor | Medium |
| B-07 | asymmetry parameter | 1 | Partially Supported | Minor | High |
| C-01 | flat 1/T1T at high temperature | 1 | Supported | none | Medium |
| C-02 | long-range transition near 139 K | 1 | Supported | none | High |
| C-03 | shoulder from short-range SDW | 2 | Partially Supported | Minor | Medium |
| C-04 | upturn onset equals T* | 1 | Partially Supported | Minor | High |
| D-01 | width trends | 1 | Supported | none | Medium |
| D-02 | identical magnetic broadening of all three lines | 1 | Contradicted | Major | High |
| D-03 | magnetic-to-quadrupolar crossover | 2 | Partially Supported | Major | Medium |
| D-04 | short-range CDW seen at La(2) | 2 | Unsupported | Major | Medium |
| D-05 | negative covariance | 2 | Unsupported | Major | High |
| D-06 | intertwined spin and charge orders | 2 | Partially Supported | Major | Medium |
| D-07 | contrast with La3Ni2O7 | 2 | Partially Supported | Major | Medium |
| E-01 | T_DW ≈ 116 K at 2.3 GPa | 2 | Partially Supported | Major | Medium |
| E-02 | second peak and T* ≈ 148 K | 2 | Partially Supported | Minor | Medium |
| E-03 | long-range rate 10 K/GPa | 2 | Partially Supported | Major | Medium |
| E-04 | short-range rate 1 K/GPa | 2 | Partially Supported | Major | Medium |
| E-05 | density of states | 2 | Partially Supported | Minor | Medium |
| E-06 | 1% frequency increase | 1 | Supported | none | High |
| E-07 | intertwining under pressure | 2 | Unsupported | Major | High |
| E-08 | stretching exponent | 1 | Partially Supported | Minor | High |
| E-09 | agreement with transport | 1 | Partially Supported | Minor | Medium |
| F-01 | simultaneous suppression | 2 | Supported | none | Medium |
| F-02 | competing orders | 2 | Partially Supported | Major | High |
| F-03 | La3Ni2O7 spin order does not compete | 2 | Unsupported | Major | Medium |
| F-04 | competition lowers Tc | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [29] Dou et al., Phys. Rev. B 113, 054522 (2026) | full_text | confirmed |
| C-002 | [42] Wang et al., Nat. Commun. 17, 6422 (2026) | full_text | confirmed |
| C-003 | [30] Khasanov et al., Phys. Rev. Res. 8, 013249 (2026) | full_text | confirmed |
| C-004 | [23] Luo et al., Chin. Phys. Lett. 42, 067402 (2025) | full_text | confirmed |
| C-005 | [47] Chen, Int. J. Mol. Sci. 21, 5666 (2020) | full_text | confirmed |
| C-006 | [46] Grafe et al., Eur. Phys. J. Spec. Top. 188, 89 (2010) | full_text | confirmed |
| C-007 | [28] Zhang et al., Nat. Commun. 11, 6003 (2020) | full_text | confirmed |
| C-008 | [18] Zhu et al., Nature 631, 531 (2024) | full_text | confirmed |
| C-009 | [16] Zhang et al., Phys. Rev. X 15, 021005 (2025) | full_text | confirmed |
| C-010 | [25] Meng et al., Nat. Commun. 15, 10408 (2024) | full_text | confirmed |
| C-011 | [24] Zhao et al., Sci. Bull. 70, 1239 (2025) | full_text | confirmed |
| C-012 | [26] Khasanov et al., Nat. Phys. 21, 430 (2025) | full_text | confirmed |
| C-013 | [10] Shi et al., Nat. Commun. 16, 9141 (2025) | full_text | confirmed |
| C-014 | [44] Samila et al., Solid State Nucl. Magn. Reson. 110, 101700 (2020) | abstract | unverified |
| C-015 | [41] Kakoi et al., J. Phys. Soc. Jpn. 93, 053702 (2024) | full_text | confirmed |
| C-016 | [37] Kitagawa et al., J. Phys. Soc. Jpn. 79, 024001 (2010) | full_text | confirmed |
| C-017 | [53] Wang et al., Phys. Rev. B 109, 165140 (2024) | full_text | confirmed |
| C-018 | [54] LaBollita et al., Phys. Rev. B 109, 195151 (2024) | full_text | confirmed |
| C-019 | [55] Zhang et al., Phys. Rev. Lett. 133, 136001 (2024) | full_text | confirmed |
| C-020 | [56] Huo et al., Sci. China Phys. Mech. Astron. 68, 127411 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Most sources were read as arXiv preprints, not the published versions.
- [44] was read only as an abstract.
- Refs [34], [36], [45] and most background references were not opened.
- Values read from figures carry reading uncertainty; no raw spectra or recovery data are available.
- Pressure extrapolations and the ±2 to 3 K onset uncertainty are the reviewer's estimates.
- The diagonalization uses a static uniform field and is not a simulation of incommensurate order.
