# Review of "Hidden interfacial magnetism in RuO2 heterostructures revealed by a superconducting spin switch"

| | |
|---|---|
| Paper | arXiv:2611.13579v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses a GdN/Nb/RuO2 superconducting spin switch and reports an 8 mK shift in Tc whose sign is set by cooling in 9 T. That observation is well supported: the shift reverses with the cooling field, appears along three in-plane directions, is nulled in the orthogonal geometry and is reset by a field between 400 and 500 mT. The controls place the hard magnetic subsystem on the RuO2 side near the Nb. The identity and nature of that subsystem are much less secure. No RuOx layer, oxygen vacancy, moment or anisotropy is observed, so the description of a weak ferromagnet with vacancy-induced anisotropy is a hypothesis. No finding is rated Critical. The main ones are that the redox layer and its vacancy-induced anisotropy are a model without direct measurement, that ferromagnetic order and a small moment are not shown, and that the current enhancement is matched to a model only on an uncalibrated axis.

**In plain language.** The authors found a small, controllable magnetic effect hidden where two thin films meet, and that effect looks real. Their explanation of what produces it, a thin oxygen-poor magnetic layer, has not been directly observed. Some supporting checks are worded more strongly than the data allow.

## 2. What the paper establishes

- A zero-field Tc shift of about 8 mK whose sign follows the cooling field (B-01). Values read from Fig. 2 (+8.8 and -7.9 mK) agree with the text.
- The reference state survives 400 mT and is reversed by 500 mT (B-05, B-06), and the shift is present along [001], [1-10] and 45 degrees (B-07).
- The rotated-device geometry gives a near-null (C-01); removing GdN or RuO2 removes the reversal to within about 2 mK (C-04, C-05); a 50 nm RuO2 film keeps the polarity (C-06).
- Together these place the hard subsystem near the Nb/RuO2 interface (C-08) and argue against bulk altermagnetic order as the source (C-07).
- The shift roughly doubles from 0.05 to 0.225 mA (D-04).
- The response of Tc to the hidden field can be tuned with current (F-03).
- The S12 fit reproduces numerically: tau_sf = 1.80 ps and h_RuOx = -0.0041 meV (D-02).

## 3. Main problems

No finding is rated Critical.

### 3.1 Major

#### I-1: The proposed layer and its mechanism are not observed (E-02, E-04, E-05)

No chemical, structural or magnetic measurement of an interfacial RuOx layer is shown: no depth-resolved XPS, STEM-EELS, reflectometry or dichroism. Thermochemistry makes oxygen transfer to Nb plausible (E-01), but NbOx defect moments, metallic Ru, defective RuO2 or intermixing are not separated from the proposal. The vacancy-induced random anisotropy (E-04) rests on the S11 model, which takes 25 % oxygen deficiency; the XANES valence it cites (about +3.4, other samples) would correspond to about 15 %. The measurements establish a hard, in-plane-isotropic reference (Figs. 3b, S5), not its vacancy origin, so the abstract and conclusions should state that origin as a proposal. The itinerant ferromagnetic order (E-05) has no calculation or observation. A study of a comparable RuO2 interface found the magnetism in an interfacial oxide of the other metal, identified by microscopy and reflectometry [C-002, preprint].

#### I-2: "Weak ferromagnet" is not bounded by the magnetometry (E-03)

Fig. S2b shows a background-subtracted curve of about 0.4 mA moment per area in the Nb/RuO2 bilayer. Taking 1 muB per Ru in 31 A^3 gives M = 3.0e5 A/m, so this equals about 1.4 nm of fully polarised Ru. The paper does not assign the signal, and the substrate drift (Fig. S2c) is real; but the data therefore do not show that the moment is small compared with such a layer. A small exchange field in Nb does not measure moment, and ferromagnetic order is not shown.

#### I-3: The sign of the exchange field is relative to the cooling field (D-01)

The data show that the hard layer's effective field in Nb opposes the cooling direction (given a positive GdN field). The direction of the RuOx moment is not measured. It is natural to take a ferromagnet cooled in 9 T as aligned with the field, but ferromagnetism is itself not shown, and a moment coupled antiparallel to the cooling field with positive exchange would give the same curves. "Negative exchange field" as a property of the Nb/RuOx coupling needs an element-specific measurement.

#### I-4: The model match to the current enhancement is untested (D-05)

Fig. 4b is plotted against q*xi0 with no link to current, as the paper says. In a re-solution of Eqs. S4-S7, the shift is 8.0 mK at q = 0 and 8.4 mK at q*xi0 = 0.2, and doubles only near 0.56, where Tc has fallen to about 1.2 K. Measured Tc(I) is not shown; it would test the model directly. The conclusions nonetheless attribute the amplification to this interplay.

#### I-5: "Quantitative probe" rests on imported, unpropagated parameters (F-01)

h_RuOx scales inversely with h_GdN, taken from another group's films [C-007, unverified], and moves from -0.0065 to -0.0029 meV for tau_so between 0.1 and 0.4 ps. No uncertainty is given. The value is good to perhaps a factor of two within the model.

## 4. Minor and cosmetic points

- B-02: Fig. 4a has ZFC |dTc| of 2.9 and 2.3 mK at 0.05 mA, so the shift does not clearly vanish.
- B-04: the Fig. 3a features are bursts of scatter in single sweeps, not resolved peaks.
- C-02: at 12 nm Nb, Fig. S8 reads about +2.4 and -1.5 mK at 0 mT and +1.5 and -0.9 mK at 50 mT, not exactly zero. This is at the level of the GdN/Nb control residual, and S8 itself says "strongly suppressed".
- C-03: the thickness comparison alone does not rule out stray fields or quasiparticles. The 12 nm film has Tc about 5.9 K, where scaling the S12 interface terms by 1/d predicts about 3.9 K and a shift near 4 mK, so the two devices differ in more than thickness. The GdN/Nb control (Fig. S9a,b) carries that exclusion, to about 2 mK.
- C-04: the GdN/Nb control reads about +1.7 and -1.9 mK (+-1 mK); state it as a limit.
- D-02, D-03: h_RuOx and the 30-fold ratio need an uncertainty.
- D-04, F-03: values differ by up to about 5 mK between current directions; repeat scatter at each current is not given.
- A-04: xi = 11.35 +- 0.02 nm depends on the Hc2(0) extrapolation. With the dirty-limit factor of about 0.69 (recalled, not verified) it would be about 13.6 nm, placing 12 nm below it.
- F-05: ref. 25 studies RuO2/Fe and RuO2/Ni, not oxygen vacancies in RuO2/Py [C-002, preprint].
- F-06: the muon data [C-001] are from free surfaces without Nb.
- Cosmetic: the main text cites ref. 37 for h_GdN, S12 cites ref. 39; S11 says S5 for S4; S10 says S8 for S7; no data availability statement was found.

## 6. References

Refs. 22 and 53 support their use (preprint versions). Ref. 25 does not support the p8 statement about oxygen vacancies in RuO2/Py (preprint). Ref. 42 supports domain-related effects (abstract). Ref. 37 and ref. 39, the sources tied to h_GdN, could not be read well enough to judge.

## 7. Methods

The transport design is sound for showing a cooling-field-set shift, with several geometry and stack controls. The substrate background problem in magnetometry is shown openly in Fig. S2c. Gaps: no uncertainties or repeat counts for dTc, no quantified limits for the controls, no direct probe of the interface, no sensitivity analysis of the fit.

## 8. What would settle the open questions

1. Depth-resolved XPS or STEM-EELS of the Nb/RuO2 interface, and Ru XMCD after field cooling (settles I-1 and I-3; an angular switching-field study, including out of plane, would test the anisotropy).
2. A device with a thin inert spacer at the Nb/RuO2 interface.
3. A matched Nb thickness series, with dTc and uncertainty for every device and control.
4. Measured Tc against current beside the model Tc(q).
5. GdN/Nb calibration films from the same system.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: cooling-field-set Tc shift | established |
| B-06: hard reference up to 400 mT | established |
| C-08: subsystem at the Nb/RuO2 interface | established |
| D-04: current amplifies the shift | established |
| E-02: attributed to a RuOx redox layer | established in part |
| E-03: weak ferromagnet | established in part |
| E-04: vacancy-induced anisotropy | established in part |
| F-01: quantitative probe | established in part |
| F-03: sensitivity tunable in situ | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Surface magnetism in RuO2 reported | 1 | Supported |  | Medium |
| A-02 | Epitaxial RuO2 | 1 | Supported |  | Medium |
| A-03 | GdN properties | 1 | Supported |  | High |
| A-04 | Nb thinner than coherence length | 1 | Partially Supported | Minor | Medium |
| B-01 | Switch set by FC direction | 2 | Supported |  | High |
| B-02 | No shift after ZFC | 2 | Partially Supported | Minor | Medium |
| B-03 | Switching at 50 mT | 1 | Supported |  | Medium |
| B-04 | Hysteretic anomalies in R(H) | 2 | Partially Supported | Minor | Medium |
| B-05 | Preset field reverses the sign | 2 | Supported |  | Medium |
| B-06 | Magnetically hard reference | 2 | Supported |  | Medium |
| B-07 | Insensitive to crystal direction | 2 | Supported |  | Medium |
| C-01 | Orthogonal geometry | 2 | Supported |  | Medium |
| C-02 | Shift vanishes at 12 nm | 2 | Partially Supported | Minor | Medium |
| C-03 | Thickness rules out other mechanisms | 2 | Unsupported | Minor | Medium |
| C-04 | GdN/Nb control | 2 | Partially Supported | Minor | Medium |
| C-05 | Nb/RuO2 control | 2 | Supported |  | Medium |
| C-06 | 50 nm RuO2 keeps polarity | 2 | Supported |  | Medium |
| C-07 | Not bulk altermagnetism | 2 | Supported |  | Medium |
| C-08 | Subsystem at Nb/RuO2 interface | 2 | Supported |  | Medium |
| D-01 | Negative exchange field | 2 | Partially Supported | Major | Medium |
| D-02 | h_RuOx = -0.004 meV | 2 | Partially Supported | Minor | Medium |
| D-03 | 30 times weaker field detectable | 2 | Partially Supported | Minor | Medium |
| D-04 | Current amplifies the shift | 2 | Supported |  | Medium |
| D-05 | Model reproduces enhancement | 2 | Partially Supported | Major | Medium |
| D-06 | ZFC shift stays small | 1 | Supported |  | Medium |
| E-01 | Nb can scavenge oxygen | 1 | Supported |  | Medium |
| E-02 | RuOx redox layer is the source | 3 | Partially Supported | Major | High |
| E-03 | Weak ferromagnet | 3 | Partially Supported | Major | Medium |
| E-04 | Vacancy-induced anisotropy | 3 | Partially Supported | Major | Medium |
| E-05 | Itinerant ferromagnetism from Stoner | 3 | Unsupported | Major | Medium |
| E-06 | Domains beyond Imry-Ma length | 2 | Supported |  | Low |
| E-07 | Sign consistent with Ru3+ | 2 | Supported |  | Low |
| F-01 | Quantitative probe | 2 | Partially Supported | Major | Medium |
| F-02 | Magnetometry cannot see it | 2 | Supported |  | Medium |
| F-03 | Sensitivity tunable in situ | 2 | Supported |  | Medium |
| F-04 | Missing probe supplied | 2 | Supported |  | Low |
| F-05 | Applies to RuO2/Py | 2 | Unsupported | Minor | Medium |
| F-06 | Explains earlier muon results | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Akashdeep A. et al. (2026) | full_text | confirmed |
| C-002 | Fields S. S. et al. (2026) | full_text | confirmed |
| C-003 | Mazanik A. A. (2026) | full_text | confirmed |
| C-004 | Li B. et al. (2013) | abstract | confirmed |
| C-005 | Flokstra M. (2009) | abstract | confirmed |
| C-006 | De Gennes P. G. (1966) | metadata | unverified |
| C-007 | Zhu Y. (2017) | metadata | unverified |
| C-008 | Werthamer N. R. (1966) | abstract | unverified |

## Appendix C: Limits of this review

- Zhu et al. (C-007), de Gennes (C-006) and the 0.69 factor (C-008) are unverified. Li and Flokstra were read as abstracts only; Akashdeep, Fields and Mazanik as arXiv versions.
- dTc values "read from the image" come from pixel positions in embedded figures, with about +-1 mK uncertainty; raw data are not available.
- The severity of E-04 is a judgement: read as a separate headline claim asserted as fact, it would be Critical (see the verification log).
- References without identifiers in the paper were not record-checked.
- The novelty search was a single web search.
