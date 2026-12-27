# Review of "Coexistence of superconductivity and magnetic order in BaFe2S3: evidence for orbital-selective delocalization"

| | |
|---|---|
| Paper | arXiv:2610.38966, version v1 (28 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-14) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim cards removed for an ablation test |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: 12 outside sources were opened (4 in full text, 8 as abstracts) and confirmed; one erratum (C-013) could not be read and the full text of the authors' own ref 23 was not reachable. The statements resting on them are marked below.

## 1. Summary

The paper combines single-crystal x-ray diffraction, powder neutron diffraction, Fe Kβ x-ray emission spectroscopy (XES) and resistivity on BaFe2S3 under pressure to argue that stripe antiferromagnetic order (ordered moment about 1.4 µB) persists to 7.7 GPa while the XES local moment falls by about 80%, that superconductivity sets in while order is still present, and that localized and itinerant Fe 3d electrons separate (orbital-selective delocalization). The measurements are real and several are well documented: a Pb21m to Cmcm symmetry change between 0.3 and 1.5 GPa, a magnetic Bragg peak at the stripe position up to 7.7 GPa that is gone at 9.9 GPa, a steady loss of Kβ' weight with pressure, and a large resistive transition at 8.2 GPa. The conclusions go further than these data. Coexistence is inferred by overlapping pressure windows from different samples, media and pressure scales, with the neutron pattern at 7.7 GPa taken at 10 K, close to the onset temperature of the weak 7.5 GPa transition, and with no neutron data at 8.2 GPa where the transition is clear; the superconducting nature of the resistive drops is not tested; and the orbital-selective reading is not separated from a spin-state crossover. Two sources are also misused (the 24 K Tc and the BaFe2Se3 moment).

**In plain language.** Under pressure, this iron sulphide changes from an insulating magnet into a metal and then a superconductor. The authors measured how magnetism, the size of the iron magnetic moment, and the electrical resistance change with pressure. They find the magnetic order survives to higher pressure than the iron moment does, and they say superconductivity and magnetism briefly exist together. The data are consistent with that, but they come from different samples and pressure gauges, so the claim of coexistence is not yet shown.

## 2. What the paper establishes

- The crystal symmetry differs between 0.3 GPa (Pb21m, extinction-violating reflections present) and 1.5 GPa (Cmcm, absent), and the Cmcm refinements give smooth lattice parameters to 16.5 GPa (B-02, B-03). The structure and neutron raw data are deposited.
- A magnetic Bragg reflection at the stripe position is present at 2, 5.5 and 7.7 GPa and absent at 9.9 GPa, with a moment of 1.3-1.4 µB (±0.2) if the stripe model is assumed (C-01; C-02 in narrower form).
- The Fe Kβ' weight decreases with pressure, to about 15-25% of its ambient value above 12 GPa, with a method that is standard for localized 3d spin (D-01, D-05 in narrower form).
- The resistivity goes from insulating to a partly metallic state near 7 GPa (E-01), shows a large resistive decrease below about 22 K at 8.2 GPa (E-03, probably superconducting but untested) and approximately quadratic temperature dependence at 9.8 and 12 GPa (E-06).
- The authors state plainly that none of their probes is orbital-resolved and that the orbital-selective picture is an interpretation.

## 3. Main problems

### 3.1 Critical

None. The headline claims survive in narrower forms; the main one (F-01) is Major.

### 3.2 Major

**Coexistence is not shown on one sample (F-01, E-02, E-04, A-03, F-03).** The overlap is between a magnetic peak at 7.7 GPa (powder, 10 K, ethanol-methanol, Pb scale) and a resistive downturn at 7.5 GPa (about 3% below the maximum; E-02) and 8.2 GPa (single crystal, Daphne 7373, ruby scale). Cell volumes in Tables S1 and S2 imply that the neutron "7.7 GPa" sample is at about the pressure of the x-ray "6.2 GPa" (A-03), a shift equal to the overlap. The neutron pattern at 7.7 GPa (10 K) sits at or just below the interpolated transport onset (about 13 K) only if the transport Tc(P) transfers to the neutron sample; there are no neutron data at 8.2 GPa. Phase separation is dismissed (F-03) without a test. Would settle it: neutron or µSR data below Tc on the sample used for transport at 8.2 GPa, with one pressure gauge.

**Superconductivity is inferred from resistance only (E-02, E-03).** No zero resistance, field or current dependence, or susceptibility is shown. The earlier work they cite showed those at 13-14.5 GPa [C-001] and found superconductivity at 10-15 GPa, several GPa above where this paper finds it and where it finds none (9.8 and 12 GPa) (E-05). Would settle it: zero resistance and field dependence at 8.2 GPa.

**The "decoupling" and its orbital-selective reading (D-02, D-05, D-06).** The XES moment is at 300 K, the ordered moment at 10-20 K; S0 in µB is not stated; the reference is FeS2; the same method gives a spin-state change in FeS [C-005] and a crystal-field alternative (S = 1) is raised by the same group for BaFe2Se3 [C-003]. On the scale used there (S0 = 4 µB) the local moment at 7.1 GPa (about 1.2 µB) already approaches the ordered moment (1.3 µB at 7.7 GPa), so at the pressures where order persists the data show convergence rather than divergence. At ambient pressure the two moments already differ by a factor of about three. The reduction of "nearly 80%" refers to pressures above 12 GPa, where there is no order. Would settle it: low-temperature XES, XES simulation with covalency and spin-state change, an orbital-resolved probe.

**Ordered moment from one reflection (C-02).** The persistence of the stripe fingerprint peak is sound (C-01), but the moment value rests on one peak at about 2θ = 30° with an assumed collinear stripe model, an R(mag) of 46% at 2 GPa and a change of diffractometer at 7.7 GPa; the authors' own ambient work reports a non-collinear structure [C-010]. "Abruptly" is not constrained between 7.7 and 9.9 GPa. Would settle it: more reflections, a model comparison and a finer pressure series.

**Pressure metrology (A-03).** The Pb scale is calibrated to 8.9 GPa [C-008]; the 9.9 GPa value lies beyond it; transport pressures are from ruby only.

**Superconducting window bounds (E-04).** The "6.5 ± 1" and "9.0 ± 0.8 GPa" are brackets between sampled pressures, not uncertainties.

## 4. Minor and cosmetic points

- A-01: composition and purity are not shown here; ref 23's full text could not be read.
- A-04: ref 44 (Klotz 2009) covers Daphne 7474, not 7373 (abstract lists the fluids); at 7.5-8.2 GPa the medium is solid.
- B-01: the transition is bracketed only (0.3-1.5 GPa); cell volume drops 5.1% across it; Table S1 volume errors at 0.3 and 10 GPa (0.03, 0.13) are much smaller than the lattice-parameter errors imply (about 1.2 and 0.8 Å3).
- B-04, B-05: ref 24 reports an anomaly at about 0.95 GPa but refines Cmcm on both sides [C-002]; Zheng 2018 found a gradual change [C-007], not mentioned in the text; no Fe-S-Fe angle or exchange value supports the "natural explanation".
- C-04, F-02, F-05: interpretive sentences with no measurement behind them.
- D-03, D-04: the "30% at 8 GPa" has no spectrum at 8 GPa; the data are step-like between 1.8 and 3.2 GPa and non-monotonic at 9.4 GPa.
- E-06: Fermi-liquid slopes agree with the plots, but ρ changes 3.5-5%, residuals are systematic, and there is no exponent or error on A.
- F-04 (Contradicted): ref 22 reports 2.1(2) and 1.9(3) µB under pressure for BaFe2Se3; 2.8 µB is the ambient moment [C-003].
- G-01: "Tc ≈ 24 K" is cited to ref 9 (14 K); the 24 K value is ref 11's [C-001, C-006]. G-02: ref 16 does not match its record, and 1.3-1.5 µB is above the neutron values read (1.20, 1.04 µB). G-03: ref 22 used non-resonant XES, not RIXS.
- Reference list: ref 22 page range, ref 12 authors, ref 15 "e. a.".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened and compared with the paper's use: ref 9 (supports in part; the 24 K is not from it), ref 24 (supports in part; no structural transition in it), ref 22 (contradicts the 2.8 µB value; supports in part otherwise), ref 28 (supports in part; abstract), ref 26 (supports; also gives the alternative), ref 44 (does not support; abstract). Ref 16 could not be identified. Ref 23 (the authors' own) was read as an abstract only. Ref 11, ref 40 and the SI's Zheng 2018 were read as abstracts. Records of 22 references matched.

## 7. Methods

Sound: the structural refinements and their deposit; the XES set-up and the reference scheme; the resistivity curves themselves. Gaps: pressure cross-calibration and medium (Topic 1); a magnetic structure from one reflection (Topic 2); no XES temperature dependence, window sensitivity or S0 (Topic 3); no test of the superconducting nature of the resistive drops (Topic 4); no replicates and no error budget for S/S0 and A (Topic 8); XES and transport data are available only on request (Topic 9).

## 8. What would settle the open questions

1. Same-sample neutron (or µSR) and transport data at 8.2 GPa, below Tc, with one pressure gauge (settles F-01, F-03; smallest set for the Major findings together with item 2).
2. Zero resistance, field dependence and susceptibility at 7.5 and 8.2 GPa (E-02, E-03).
3. Low-temperature XES and a spectral simulation separating a spin-state change from orbital selectivity, with S0 stated (D-02, D-05, D-06).
4. More magnetic reflections or model comparison, and neutron patterns between 7.7 and 9.9 GPa on one instrument (C-02).
5. Corrected citations and Table S1; ambient properties of each piece (G-01 to G-03, F-04, A-01, B-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: stripe AFM order robust to 7.7 GPa | established |
| C-02: ordered moment constant at 1.4 µB, then abruptly suppressed | established in part |
| D-05: local moment suppressed by nearly 80% | established in part |
| D-06: orbital-selective mechanism | established in part |
| E-03: superconducting onset near 22 K at 8.2 GPa | established in part |
| F-01: superconductivity and order coexist | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Purity and composition verified | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Same-batch samples make probes comparable | 2 | Partially Supported | Minor | Medium |
| A-03 | Pressure uncertainty below 0.3 GPa | 2 | Partially Supported | Major | Medium |
| A-04 | Daphne 7373 quasi-hydrostatic (cited to ref 44) | 1 | Unsupported | Minor | Medium |
| B-01 | Structural transition near 1 GPa | 2 | Partially Supported | Minor | Medium |
| B-02 | Extinction-violating reflections vanish at 1.5 GPa | 1 | Supported | none | Medium |
| B-03 | Cmcm stable to 16.5 GPa | 1 | Supported | none | Medium |
| B-04 | Transition coincides with reported TN anomaly | 1 | Partially Supported | Minor | Medium |
| B-05 | Structural basis for magnetic reinforcement | 2 | Unsupported | Minor | Medium |
| C-01 | Stripe order robust to 7.7 GPa | 2 | Supported | none | Medium |
| C-02 | Ordered moment constant at 1.4 muB, then abruptly suppressed | 2 | Partially Supported | Major | Medium |
| C-03 | No broadening or gradual intensity loss | 1 | Partially Supported | Minor | Medium |
| C-04 | Localized electrons shielded from metallization | 2 | Unsupported | Minor | Medium |
| D-01 | XES measures the local moment | 1 | Supported | none | Medium |
| D-02 | XES tracks total moment incl. itinerant | 2 | Partially Supported | Major | Medium |
| D-03 | Half at 5 GPa, 30% at 8 GPa | 2 | Partially Supported | Minor | Medium |
| D-04 | Dramatic, continuous suppression | 2 | Partially Supported | Minor | Medium |
| D-05 | Local moment suppressed by nearly 80% | 2 | Partially Supported | Major | Medium |
| D-06 | Orbital-selective mechanism | 2 | Partially Supported | Major | Medium |
| E-01 | Incomplete metallization near 7 GPa | 1 | Supported | none | Medium |
| E-02 | Superconductivity, onset 10 K at 7.5 GPa | 2 | Unsupported | Major | Medium |
| E-03 | Onset near 22 K at 8.2 GPa | 2 | Partially Supported | Major | Medium |
| E-04 | SC range 6.5 to 9.0 GPa | 2 | Partially Supported | Major | Medium |
| E-05 | Similar behaviour reported earlier | 1 | Partially Supported | Minor | Medium |
| E-06 | Fermi-liquid behaviour, A coefficients | 1 | Partially Supported | Minor | Medium |
| F-01 | Superconductivity and order coexist | 3 | Partially Supported | Major | Medium |
| F-02 | Itinerant DOS gives superconductivity | 2 | Unsupported | Minor | Medium |
| F-03 | No need for phase separation or criticality | 2 | Unsupported | Major | Medium |
| F-04 | BaFe2Se3 ordered moment about 2.8 muB | 1 | Contradicted | Minor | High |
| F-05 | BaFe2S3 as a model system | 2 | Unsupported | Minor | Medium |
| G-01 | Tc about 24 K (ref 9) | 1 | Partially Supported | Cosmetic | High |
| G-02 | Ambient TN and moment (ref 16) | 1 | Partially Supported | Minor | Medium |
| G-03 | BaFe2Se3 RIXS and neutrons (ref 22) | 1 | Partially Supported | Cosmetic | High |
| G-04 | Previous studies limited to low pressure | 1 | Supported | none | Medium |
| G-05 | First iron SC without square lattice | 1 | Supported | none | Medium |

Totals: 7 Supported, 19 Partially Supported, 7 Unsupported, 1 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi et al., Nat. Mater. 14, 1008 (2015), doi:10.1038/nmat4351 | full_text | confirmed |
| C-002 | Chi et al., PRL 117, 047003 (2016), doi:10.1103/PhysRevLett.117.047003 | full_text | confirmed |
| C-003 | Zheng et al., Commun. Phys. 5, 183 (2022), doi:10.1038/s42005-022-00955-7 | full_text | confirmed |
| C-004 | Vankó et al., J. Phys. Chem. B 110, 11647 (2006), doi:10.1021/jp0615961 | abstract | confirmed |
| C-005 | Rueff et al., PRL 82, 3284 (1999), doi:10.1103/PhysRevLett.82.3284 | full_text | confirmed |
| C-006 | Yamauchi et al., PRL 115, 246402 (2015), doi:10.1103/PhysRevLett.115.246402 | abstract | confirmed |
| C-007 | Zheng et al., PRB 98, 180402 (2018), doi:10.1103/PhysRevB.98.180402 | abstract | confirmed |
| C-008 | Strässle et al., PRB 90, 014101 (2014), doi:10.1103/PhysRevB.90.014101 | abstract | confirmed |
| C-009 | Klotz et al., J. Phys. D 42, 075413 (2009), doi:10.1088/0022-3727/42/7/075413 | abstract | confirmed |
| C-010 | Oubaid et al., Front. Phys. 21, 055201 (2026), doi:10.15302/frontphys.2026.055201 | abstract | confirmed |
| C-011 | Caron et al., PRB 85, 180405 (2012) (record at the paper's ref 16 location), doi:10.1103/PhysRevB.85.180405 | abstract | confirmed |
| C-012 | Rueff et al., PRB 63, 132409 (2001), doi:10.1103/PhysRevB.63.132409 | abstract | confirmed |
| C-013 | Erratum to Yamauchi et al., PRL 116, 159901 (2016), doi:10.1103/PhysRevLett.116.159901 | none | unverified |

## Appendix C: Limits of this review

- The full text of the authors' ref 23 (sample characterization, structure) was not reachable (publisher host refused); A-01 is Cannot Evaluate for that reason.
- Abstract-only sources: C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012. The erratum C-013 to Yamauchi et al. could not be read.
- The intended source of ref 16 was not identified.
- CIF files and ILL neutron raw data were not retrieved; values were taken from the paper and SI. Pressures-equivalent comparisons in A-03 and values read off Figs. 3b and 4b are my readings from the plots (about ±0.1 in S/S0).
- References 17-21, 32-36 (theory) and the background references were not read.
- No sub-agents were available; the whole method ran in one agent (see 07_verification.md).
