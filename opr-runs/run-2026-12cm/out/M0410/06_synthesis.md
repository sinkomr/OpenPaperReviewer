# Review of "Anisotropic magnetic-field modulation of hysteretic sheet resistance in few-layer ferroelectric WTe2"

> **Unverified draft. Phase 7 (verification) was not done.** No independent check of the sources, numbers, quotations or Major findings has been made, and no defence pass. The citation-verification line below reflects only what was opened while writing. See `FAILED.txt`.

| | |
|---|---|
| Paper | arXiv:2611.34259v1 |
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

The paper reports that the gate-sweep resistance hysteresis of four WTe2 devices grows in a perpendicular magnetic field, hardly changes for a field along the current (D1, D2), and follows the temperature dependence of magnetoresistance. The growth of the loop area is clearly shown in all four devices (B-01, E-08) and the fitted exponents reproduce from the plotted points (B-04, B-05). Two headline statements need narrowing: "in-plane" means only field parallel to the current (B-02), and the branch-resolved fits show distinct field responses of the two states in D1, D2 and most of D4 but not in D3 (C-02). The most important reason is that the argument from the fit coefficient β does not work: β and the exponent m must be taken together (C-03). The closing reference to a nonlinear magnetoelectric coupling has no measurement behind it (E-06).

**In plain language.** The devices show two resistance states that can be switched with a gate voltage, and a magnetic field pushes these states further apart in ohms. That is shown well. Why it happens is less settled: it may simply be that the two states have somewhat different ordinary magnetoresistance, and nothing shows that the field acts on the ferroelectricity itself.

## 2. What the paper establishes

- In all four devices the area of the resistance loop grows in a field along c, by factors of about 2 to 5.7 at 12 T (B-01, C-06, E-08).
- Each device's growth is well described by a power law with its own exponent, 0.94 to 2.67 (B-04, B-05, B-06).
- In D1 the area is flat within about 12% for a field along the current (B-07), and the growth fades to nothing near 300 K (D-01), with a normalised temperature dependence close to that of the magnetoresistance (D-03, D-04, D-02).
- The devices are metallic and show gate hysteresis that resembles published ferroelectric switching (A-06, A-07, A-01).
- The association between magnetotransport and hysteresis (E-01), the reading that transport governs the effect (E-09) and that field changes the contrast (E-07) are stated with suitable caution.

Using several devices, symmetrising in field, fitting each branch separately and plotting fit uncertainties are useful practice. The review's recomputation of D1's branch difference from the fit parameters agrees with the loops of Fig. 2a.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Only one in-plane field direction was tested (B-02)

The abstract says an in-plane field yields a negligible response. The only in-plane orientation is B ∥ I (p. 2). For current along a, bulk WTe2 keeps a large magnetoresistance when the field is in the plane along b (320% at 9 T, 10 K; Thoutam et al., arXiv:1506.02214), so "in-plane" and "parallel to the current" are not interchangeable. Thin flakes may behave differently; the paper does not test it. Also, D3's value for B ∥ I reaches about 0.5 at 8 T (inset of Fig. 2d), against 1.24 perpendicular. What stands: a field along the current changes the loop area little in D1 and D2 and much less than a perpendicular field in D3. A B ∥ b series would settle it.

#### I-2: The branch analysis does not show what is read from β (C-02, C-03, C-04, C-05)

β has units Ω T^-m, and m is fitted separately for each branch, so β values are not comparable amplitudes. Evaluating β·12^m from the parameters in Fig. 3:

- D2 at 2 V: β is 7.10 and 7.13, yet ∆R(12 T) is 239 and 310 Ω; the difference is all in m. At 6 V one β is twice the other while its ∆R is smaller. This contradicts the inference that amplitude, more than field scaling, depends on the branch (C-03).
- D3: the β branches differ, but β·12^m agrees within 4 Ω on 161–234 Ω at every gate voltage. The fits therefore do not show distinct responses in D3 (C-02, C-04).
- D1, D2 and most of D4 do show differences of tens of ohms (up to 198 Ω), so the headline survives in that narrower form.
- "Direct explanation" (C-05): at fixed gate voltage the loop separation at field B is the zero-field separation plus the difference of the two ∆R. This is an identity, so it restates the area growth and does not explain its cause.

These are central values; the fit covariance is not given. Branch ∆R(B) with uncertainties, a shared-exponent fit and Hall data would resolve it.

#### I-3: A magnetoelectric coupling is presupposed but not shown (E-06)

The conclusion says the microscopic origin of "the nonlinear magnetoelectric coupling mechanism" remains to be established. No magnetoelectric quantity is measured, and the switching voltages do not move with field. The evidence offered, evenness in B, is required by Onsager reciprocity for a linear longitudinal resistance in a nonmagnetic conductor (arXiv:2509.13277), with or without such coupling (see E-04, E-05). The paper's own p. 4 reading, different magnetotransport in two structural states, needs no coupling. Removing the sentence or measuring the coercive voltage and polarisation against field would settle it.

## 4. Minor and cosmetic points

- A-05 (Contradicted): the paper says interlayer sliding is along a. It is along b (de la Barrera et al.; Xiao et al.; the paper's ref. [18]), and the cited [48] places the polar axis along b and does not discuss sliding. No headline depends on it.
- A-04: thickness is a tentative optical estimate with no data; sheet resistances differ twelve-fold between devices.
- B-03, E-10: cannot be evaluated (supplement missing; [43] not reached).
- C-01: β is hysteretic over only part of the loop; in D2 not where the loop is widest.
- C-07: switching voltages are unchanged, but the two lobes grow by different factors (about 3.5 and 8) and the background changes.
- E-02: different compensation in the two states is a fair hypothesis without carrier data.
- E-04: even parity needs only reciprocity; broken inversion symmetry is irrelevant.
- E-05: field parity cannot favour a higher-order coupling.
- Beyond the claims: the absolute area grows, but by the review's estimate the area relative to resistance falls in D3 while rising in the other three (methods, Topic 3). Reporting S/R would separate a change of contrast from ordinary magnetoresistance.
- Citations: [42] concerns boron nitride, not WTe2; [59] does not treat coupling to a magnetic field; [53] could not be found by its DOI; [22] could not be checked for the sentence it supports.
- No data or code statement; excitation current, sweep rate, probe configuration and geometry are not given.

## 6. References

Support their use: [9], [17], [25], [26], [35], and [18] for ferroelectricity in WTe2. Do not support: [48] for the sliding direction, [59] for higher-order coupling, [42] as a reference on WTe2. Could not be read: [22], [36], [43], [53]; [3], [12] and [15] were also not opened.

## 7. Methods

Sound: assembly in inert atmosphere; four devices; field symmetrisation; a simple, reproducible area measure; temperature series with magnetoresistance from the same device. Gaps: thickness, wiring and axis identification; no test separating polarisation switching from other gate hysteresis; S not compared with R and without uncertainty; branch fits judged by coefficient rather than ∆R; one in-plane direction; supplement and data not available.

## 8. What would settle the open questions

1. Branch-resolved ∆R(B) with uncertainties for all four devices, shared-exponent fits, and Hall data on both branches (I-2). No finding is Critical, so no minimal set for Critical findings applies.
2. Loop area for B ∥ b (I-1).
3. Coercive voltages and, ideally, polarisation (capacitance) against B (I-3).
4. S/R against B for each device.
5. Post the supplement; give thickness, geometry and axis identification; dual-gate or sweep-rate tests of the hysteresis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: FE from sliding, seen as resistance hysteresis | established |
| B-01: out-of-plane field enhances hysteresis | established |
| B-02: in-plane field response negligible | established in part |
| B-06: power-law field dependence | established |
| C-02: distinct responses of the two states | established in part |
| C-06: resistance separation grows | established |
| D-03: temperature evolution like MR | established |
| E-01: association of magnetotransport and hysteresis | established |
| E-08: reproducible across devices | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ferroelectricity in few-layer WTe2 , a polar semimetal, originates fro… | 1 | Supported | none | High |
| A-02 | making it one of the few examples of a ferroelectric van der Waals sem… | 1 | Supported | none | Medium |
| A-03 | Yet the role of magnetic fields in this transport signature remains la… | 1 | Supported | none | Low |
| A-04 | their thicknesses were tentatively estimated to be below 10 nm [32, 45… | 1 | Unsupported | Minor | Medium |
| A-05 | longitudinal resistance was measured along the crystallographic a axis… | 1 | Contradicted | Minor | High |
| A-06 | (c) Temperature dependent sheet resistance normalized at room temperat… | 1 | Supported | none | High |
| A-07 | This transport signature is consistent with FE switching reported in f… | 2 | Supported | none | Medium |
| B-01 | Applying an out-of-plane magnetic field produces a pronounced hysteres… | 2 | Supported | none | High |
| B-02 | while an in-plane field yields a negligible response. | 2 | Partially Supported | Major | Medium |
| B-03 | as demonstrated by the nearly identical responses under positive and n… | 1 | Cannot Evaluate | Minor | High |
| B-04 | The out-of-plane field dependence is described by an empirical power-l… | 1 | Supported | none | High |
| B-05 | The extracted exponents are n = 1.79 ± 0.07, 2.67 ± 0.20, 0.94 ± 0.04,… | 1 | Supported | none | High |
| B-06 | The enhancement exhibits a robust power-law field dependence | 2 | Supported | none | Medium |
| B-07 | In contrast, the FE hysteresis area under B ∥ I configuration remains … | 1 | Supported | none | High |
| C-01 | The coefficient β exhibits pronounced gate-voltage dependence and hyst… | 2 | Partially Supported | Minor | High |
| C-02 | Analysis of the individual hysteresis branches reveals distinct magnet… | 2 | Partially Supported | Major | High |
| C-03 | In contrast, the exponent m shows comparatively weaker and less consis… | 2 | Contradicted | Major | High |
| C-04 | Therefore, at a given Vg , the higher-resistance branch exhibits a lar… | 2 | Partially Supported | Major | High |
| C-05 | Consequently, the resistance difference between the two branches incre… | 2 | Partially Supported | Major | High |
| C-06 | which increase their resistance separation under magnetic field. | 2 | Supported | none | High |
| C-07 | increasing the resistance contrast between the branches while largely … | 1 | Partially Supported | Minor | Medium |
| D-01 | The enhancement gradually decreases with increasing temperature and be… | 1 | Supported | none | High |
| D-02 | following a trend similar to the temperature dependence of magnetoresi… | 1 | Supported | none | Medium |
| D-03 | a temperature evolution closely resembling that of magnetoresistance. | 2 | Supported | none | Medium |
| D-04 | suggests that the magnetic-field-induced enhancement of the transport-… | 2 | Supported | none | High |
| E-01 | Our results reveal a close association between anisotropic magnetotran… | 2 | Supported | none | High |
| E-02 | Accordingly, the two FE states may exhibit different carrier compensat… | 2 | Unsupported | Minor | High |
| E-03 | It has already been demonstrated that the spontaneous polarization dep… | 1 | Supported | none | High |
| E-04 | This is expected in cases with where the time reversal symmetry is not… | 1 | Partially Supported | Minor | High |
| E-05 | the observed field symmetry is compatible with such higher-order contr… | 2 | Unsupported | Minor | High |
| E-06 | Although the microscopic origin of the nonlinear magnetoelectric coupl… | 3 | Unsupported | Major | High |
| E-07 | these findings highlight the potential of anisotropic magnetotransport… | 2 | Supported | none | Medium |
| E-08 | The phenomenon is reproducible over several few layer devices. | 2 | Supported | none | High |
| E-09 | point to the underlying electronic transport response as a key factor … | 2 | Supported | none | High |
| E-10 | In that study, a Berry-connection-polarizability (BCP)-driven nonlinea… | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Fei et al., Ferroelectric switching of a two-dimensional metal, Nature 560, 336 (2018) (doi:10.1038/s41586-018-0336-3) | full_text | confirmed |
| C-002 | S. C. de la Barrera et al., Direct measurement of ferroelectric polarization in a tunable semimetal, Nature Communications 12, 5298 (2021) (doi:10.1038/s41467-021-25587-3) | full_text | confirmed |
| C-003 | Y.-C. Chiang et al., Spatially tunable interfacial ferroelectricity in low-symmetric WTe2, Nano Letters 26, 864 (2026) (doi:10.1021/acs.nanolett.5c05610) | full_text | confirmed |
| C-004 | J. Xiao et al., Berry curvature memory through electrically driven stacking transitions, Nature Physics 16, 1028 (2020) (arXiv:1912.01037) | full_text | confirmed |
| C-005 | J.-K. Kim et al., Intrinsic supercurrent non-reciprocity coupled to the crystal structure of a van der Waals Josephson barrier, Nature Communications 15, 1120 (2024) (doi:10.1038/s41467-024-45298-9) | full_text | confirmed |
| C-006 | L. R. Thoutam et al., Temperature-dependent three-dimensional anisotropy of the magnetoresistance in WTe2, Phys. Rev. Lett. 115, 046602 (2015) (doi:10.1103/PhysRevLett.115.046602) | full_text | confirmed |
| C-007 | S. Das et al., Odd-parity longitudinal magnetoconductivity in time-reversal symmetry broken materials, arXiv:2509.13277 (2025) (arXiv:2509.13277) | full_text | confirmed |
| C-008 | Y. Wang et al., Direct evidence for charge compensation-induced large magnetoresistance in thin WTe2, Nano Letters 19, 3969 (2019) (doi:10.1021/acs.nanolett.9b01275) | full_text | confirmed |
| C-009 | N. A. Benedek and T. Birol, Ferroelectric metals reexamined: fundamental mechanisms and design considerations for new materials, J. Mater. Chem. C 4, 4000 (2016) (doi:10.1039/C5TC03856A) | full_text | confirmed |
| C-010 | J. F. Linnartz et al., Fermi surface and nested magnetic breakdown in WTe2, Physical Review Research 4, L012005 (2022) (doi:10.1103/PhysRevResearch.4.L012005) | full_text | confirmed |
| C-011 | K. Yasuda et al., Stacking-engineered ferroelectricity in bilayer boron nitride, Science 372, 1458 (2021) (doi:10.1126/science.abd3230) | full_text | confirmed |
| C-013 | S. Lai et al., Third-order nonlinear Hall effect induced by the Berry-connection polarizability tensor, Nature Nanotechnology 16, 869 (2021) (doi:10.1038/s41565-021-00917-0) | metadata | unverified |
| C-014 | X.-G. Ye et al., Current-induced anomalous Hall effect and nonlinear magnetoelectric effect in the Weyl semimetal WTe2, Physical Review B 111, 085430 (2025) (doi:10.1103/PhysRevB.111.085430) | metadata | unverified |
| C-015 | Q. Yang, M. Wu and J. Li, Origin of two-dimensional vertical ferroelectricity in WTe2 bilayer and multilayer, J. Phys. Chem. Lett. 9, 7160 (2018) (doi:10.1021/acs.jpclett.8b03654) | metadata | unverified |
| C-016 | P. W. Anderson and E. I. Blount, Symmetry considerations on martensitic transformations: ferroelectric metals?, Physical Review Letters 14, 217 (1965) (doi:10.1103/PhysRevLett.14.217) | metadata | unverified |
| C-017 | N. A. Spaldin and R. Ramesh, Advances in magnetoelectric multiferroics, Nature Materials 18, 203 (2019) (doi:10.1038/s41563-018-0275-2) | metadata | unverified |
| C-018 | A. Manna and S. Mukhopadhyay, High-order angular Hall response in multiband semimetals, Phys. Rev. B 114, 045111 (2026) (doi:10.1103/PhysRevB.114.045111) | none | unverified |
| C-019 | R. Wang et al., Nonvolatile electrical switching of nonreciprocal transport in ferroelectric polar metal WTe2, Nature Communications 16, 11298 (2025) (doi:10.1038/s41467-025-66464-7) | metadata | unverified |
| C-020 | Y. L. Wang et al., Origin of the turn-on temperature behavior in WTe2, Phys. Rev. B 92, 180402 (2015) (doi:10.1103/PhysRevB.92.180402) | metadata | unverified |
| C-021 | S. Thirupathaiah et al., Temperature-independent band structure of WTe2 as observed from angle-resolved photoemission spectroscopy, Phys. Rev. B 96, 165149 (2017) (doi:10.1103/PhysRevB.96.165149) | metadata | unverified |

## Appendix C: Limits of this review

- The supplement ([51], S1–S3) was not available: raw ±B loops, loops in field for D2–D4, branch R(B) data and fits, temperature loops.
- No data files; values were taken from the figures' vector drawing commands or from image crops.
- Sources read only as arXiv preprints: [9], [17], [25], [26], [35], [42], [48], [59] and the two added by the review.
- Publisher sites refused or failed for [3], [12], [15], [22], [36], [43]; [53] was not found. Statements resting on them are marked unverified.
- The literature search for prior field studies of this hysteresis was not exhaustive (A-03).
