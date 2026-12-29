# Review of "Competition between superconductivity and ferromagnetism in two-dimensional electron gases at (111) KTaO3/LaTiO3 interfaces"

| | |
|---|---|
| Paper | arXiv:2612.32500v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ferromagnetism and superconductivity in electron gases at LaTiO3/KTaO3(111) and a competition between them. Superconductivity, its large and strongly anisotropic critical field, and hysteretic magnetotransport in thin films are shown. The magnetometry argument for interfacial ferromagnetism does not hold: the low-field kink said to vanish above 20 K is in every loop up to 80 K. The competition is not established either, since films that superconduct also show the anomalous Hall signal the paper reads as ferromagnetism.

**In plain language.** The interface does superconduct. There are signs of magnetism in how the thinnest samples conduct electricity. The separate magnetic measurement offered as confirmation does not show what the text says, and the data do not show that magnetism is what suppresses superconductivity.

## 2. What the paper establishes

Metallic films (A-04), superconductivity with zero resistance and a measured critical current (D-01, D-03), no superconductivity seen at 2.2 nm apart from an axis-label problem (D-04, in part), strong critical-field anisotropy and a Pauli-limit excess of about four (F-01, F-03), square-root in-plane critical field (F-06), a mobility of order 235 cm2/Vs in one film (A-06), and, as calculations, an interfacial ferromagnetic state and a Ta/Ti-derived 2DEG (C-02, C-06). The spin-orbit remark is suitably hedged (F-09). Showing all temperature loops (Fig. S4) and the Hall processing steps (Fig. S2) lets a reader check the work.

## 3. Main problems

### 3.1 Critical

#### I-1: The magnetometry does not isolate interfacial ferromagnetism (B-04, B-05, B-06, B-08)

Fig. S4 shows a central kink, with a shoulder near ±1 µemu, in all loops from 2 to 80 K, and Fig. 2d's arrows point to it at 50 and 80 K. The step is flatter at 2-10 K, but the zero-field remanence does not fall on warming. What grows below 15 K is a high-field rise with little added hysteresis, which Fig. 2e samples at 0.2 T. So the kink cannot be matched to the Hall loop that fades by 20-50 K, on a film of another thickness. The large signal is assigned to the substrate without a substrate measurement, and the in-plane easy axis is that of this unidentified total [C-003, C-009]. A growth-annealed bare substrate, subtracted at each temperature, would settle it.

![Temperature series of magnetization loops with a central kink at every temperature](figures/figS4.png)

*What to look at: the narrow feature at zero field in every panel, 2 K to 80 K. From Fig. S4 of Marzouk et al., arXiv:2612.32500v1; cropped.*

#### I-2: Competition between the two orders is not shown (E-01, E-02, E-03, E-04, E-07)

In Fig. 4c, films with larger ρAHE do not have lower Tsc: 4.12 nm has more of both than 3 nm, and 7 nm has the highest Tsc with a clear ρAHE. Five superconducting films show nonzero ρAHE, against the statement of mutual exclusion. The 0.5 K magnetoresistance is too noisy and suppressed to test for a 0.1 % butterfly, and no exchange field is estimated. Tuning both in one device, or a local magnetic probe below Tsc, would decide.

### 3.2 Major

#### I-3: The anomalous Hall magnitude and processing are inconsistent (B-02)

145 and 117 µΩ cm at 2.2 and 2.48 nm correspond to about 660 and 470 Ω. The sheet resistance of these films is not given; with that of nearby films (about 270 Ω/sq at 2.5 nm, about 1000 at 1.8 and 3 nm) the Hall angle would be about 0.5 to above 1. The processing example (2.8 nm) gives about 1 µΩ cm. Raw traces and the conversion are needed.

#### I-4: Intrinsic 2DEG ferromagnetism is only partly supported (B-09)

Hysteretic transport remains, but vacancy or impurity moments are not excluded [C-005].

#### I-5: The overlayer's identity as Mott-insulating LaTiO3 is not shown (A-02, A-03)

The Ti XAS in Fig. S5a has the sharp, well-separated peaks of Ti4+ rather than the broad Ti3+ shape of stoichiometric LaTiO3 [C-002], and the 8 nm film's XRD peak implies a spacing 2.5 % below KTaO3 (A-02, on its own a Minor correction). The SI's appeal to STO/LaTiO3 spectra does not settle the valence. Capped films with valence fits and reciprocal-space maps would settle it.

#### I-6: The thickness dependence and its dome reading need more than one film per point (D-02, D-05)

The maximum rests on one 7 nm film. Earlier work on this interface found Tc falling with thickness, with superconductivity near 2 nm [C-001]; this is not discussed. The dome is a guide curve, and thickness is not a doping axis.

#### I-7: Tilting as the origin is a model result (C-04)

One 8-layer slab, no measured tilt, and calculated Ti moments of about 0.7 µB against an XMCD estimate of 0.011 µB.

#### I-8: Defects are not ruled out (E-05, E-06)

Mobility at 20 K ranges from about 38 to 230 cm2/Vs, so it is not consistently high, and nominally equal growth does not exclude film-to-film differences.

#### I-9: Earlier vacancy magnetism is misdescribed (G-01)

Both cited studies assign it to electrons at the interface, not to decoupled bulk moments, and one already reports coexistence and competition with superconductivity [C-003, C-011]. The paper's framing of what was open should be narrowed.

## 4. Minor and cosmetic points

- A-01: epitaxy shown only for some thicknesses. A-02: the 8 nm film spacing is not "very close" to KTaO3. A-05: two-fold MR does not by itself show 2D transport.
- B-01: Fig. 2a sample and temperature unstated. B-03: ρAHE is not monotonic. B-07: XMCD is noisy; the L2/L3 labels in Fig. S5a are reversed.
- C-01: no surface tilt is shown. C-05: the thickness mechanism is the paper's own conjecture. C-03: Fig. S6b gives about 0.6 µB per vacancy, not 0.06.
- D-04: Fig. S8a axis in µV implies about 1.3 Ω.
- F-02, F-04, F-05: Hc2,⊥(0) is extrapolated; γ, ξ and the channel thickness inherit this. F-07: one of two reasons fails. F-08: the cited literature argues for reduced moments. G-02: novelty cannot be checked. G-03: no Tsc(ns) is shown.
- Stray "[19]" and "[45][19][45]" citations on p. 7; the mean-free-path formula omits e.

## 6. References

Refs 26, 38, 19 and 43 support their use. Refs 24, 37 and 41 support in part. Refs 28 and 29 do not support the bulk attribution.

## 7. Methods

Transport and in-plane critical-field work are sound in outline. Gaps: no substrate control in magnetometry, unclear Hall processing, no Ti valence or oxygen determination, one film per thickness, extrapolated perpendicular critical field, one-thickness DFT, no data statement.

## 8. What would settle the open questions

1. Growth-annealed bare substrate magnetometry, subtracted at each temperature (smallest set, I-1).
2. Raw Hall and longitudinal loops for the thin films and the conversion used (I-1, I-3).
3. One gate-tunable or local-probe experiment relating magnetism and superconductivity in one film (smallest set, I-2).
4. Capped-film Ti valence and reciprocal-space maps.
5. Repeat films across the thickness series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: The films are antiferromagnetic Mott-insulating LaTiO3 | established in part |
| B-02: Square anomalous Hall loop | established in part |
| B-04: Square low-field magnetization component is interfacial and vanishes above 20 K | contradicted |
| B-05: Matching coercive fields show the 2DEG orders | not established |
| B-06: High-temperature magnetism comes from substrate oxygen vacancies | not established |
| B-09: Ferromagnetism emerges intrinsically within the 2DEG | established in part |
| C-04: Interfacial magnetism likely arises from TiO6 tilting | established in part |
| D-01: Superconductivity at KTO(111)/LTO | established |
| D-02: Tsc varies non-monotonically with thickness, maximum near 7 nm | established in part |
| D-05: Phase diagram resembles those of unconventional superconductors | established in part |
| E-01: Clear competition between ferromagnetism and superconductivity | not established |
| F-01: Strongly anisotropic upper critical field | established |
| F-03: Pauli limit exceeded about fourfold | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxy over a wide thickness range | 1 | Partially Supported | Minor | High |
| A-02 | Lattice constants close to KTaO3 | 2 | Contradicted | Minor | Medium |
| A-03 | The films are antiferromagnetic Mott-insulating LaTiO3 | 2 | Partially Supported | Major | Medium |
| A-04 | Metallic sheet resistance | 1 | Supported |  | High |
| A-05 | Two-fold angular magnetoresistance indicates 2D transport | 1 | Partially Supported | Minor | Medium |
| A-06 | Mobility up to 240 cm2/Vs, consistent with KTO(100)/LTO | 1 | Supported |  | Medium |
| B-01 | Butterfly magnetoresistance indicates magnetic ordering | 2 | Partially Supported | Minor | Medium |
| B-02 | Square anomalous Hall loop | 2 | Partially Supported | Major | Medium |
| B-03 | ρAHE falls rapidly with thickness | 2 | Partially Supported | Minor | High |
| B-04 | Square low-field magnetization component is interfacial and vanishes above 20 K | 3 | Contradicted | Critical | High |
| B-05 | Matching coercive fields show the 2DEG orders | 3 | Unsupported | Critical | High |
| B-06 | High-temperature magnetism comes from substrate oxygen vacancies | 3 | Unsupported | Critical | High |
| B-07 | XMCD shows only a very small Ti moment | 2 | Partially Supported | Minor | Medium |
| B-08 | In-plane easy axis is consistent with the interfacial ferromagnetism | 2 | Unsupported | Major | Medium |
| B-09 | Ferromagnetism emerges intrinsically within the 2DEG | 3 | Partially Supported | Major | Medium |
| C-01 | DFT: reduced tilt and metallic layers at interface and surface | 2 | Partially Supported | Minor | Medium |
| C-02 | DFT: interfacial ferromagnetic ground state | 2 | Supported |  | Medium |
| C-03 | DFT: 0.06 µB per oxygen vacancy | 1 | Contradicted | Minor | High |
| C-04 | Interfacial magnetism likely arises from TiO6 tilting | 2 | Partially Supported | Major | Medium |
| C-05 | Tilting dictates the thickness evolution of both orders | 3 | Unsupported | Minor | High |
| C-06 | 2DEG formed by Ta 5d and Ti 3d states | 1 | Supported |  | Medium |
| D-01 | Superconductivity at KTO(111)/LTO | 2 | Supported |  | High |
| D-02 | Tsc varies non-monotonically with thickness, maximum near 7 nm | 2 | Partially Supported | Major | Medium |
| D-03 | Critical current up to 150 µA | 1 | Supported |  | High |
| D-04 | No superconductivity at tLTO ≤ 2.2 nm | 2 | Partially Supported | Minor | Medium |
| D-05 | Phase diagram resembles those of unconventional superconductors | 3 | Partially Supported | Major | High |
| E-01 | Clear competition between ferromagnetism and superconductivity | 3 | Unsupported | Critical | High |
| E-02 | The two orders are mutually exclusive across the series | 3 | Contradicted | Major | High |
| E-03 | Butterfly MR vanishing below Tsc shows competition | 3 | Unsupported | Major | High |
| E-04 | Exchange field from magnetism precludes superconductivity in thin films | 3 | Unsupported | Major | Medium |
| E-05 | Mobility consistently high across the series | 1 | Contradicted | Major | High |
| E-06 | Disorder and oxygen vacancies are ruled out as causes | 3 | Unsupported | Major | High |
| E-07 | The two orders are intrinsically coupled because both are interfacial | 3 | Unsupported | Major | High |
| F-01 | Strongly anisotropic upper critical field | 1 | Supported |  | High |
| F-02 | γ ≈ 20 from extrapolated Hc2(0) | 2 | Partially Supported | Minor | Medium |
| F-03 | Pauli limit exceeded about fourfold | 2 | Supported |  | High |
| F-04 | Coherence lengths 30.7 and 1.51 nm | 1 | Partially Supported | Minor | Medium |
| F-05 | Condensate confined to an ultrathin interfacial channel | 2 | Partially Supported | Minor | Medium |
| F-06 | In-plane exponent shows two-dimensional behaviour | 1 | Supported |  | Medium |
| F-07 | Pure spin-triplet pairing is unlikely | 2 | Partially Supported | Minor | Medium |
| F-08 | A reduced g-factor is an unlikely explanation | 2 | Unsupported | Minor | Medium |
| F-09 | Spin-orbit effects may help the condensate survive high fields | 1 | Supported |  | Medium |
| G-01 | Earlier coexistence reports involve decoupled bulk vacancy magnetism | 2 | Contradicted | Major | High |
| G-02 | Thickness-tuned dome not seen before in KTO interfaces | 2 | Cannot Evaluate | Minor | Low |
| G-03 | Similar Tsc(ns) behaviour to KTO/LaMnO3 | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maryenko et al., APL Mater. 11, 061102 (2023), doi:10.1063/5.0151227; https://arxiv.org/abs/2305.08304. "The superconductivity transition temperature increases with decreasing the thickness of LaTiO3." | full_text | confirmed |
| C-002 | Scheiderer et al., Excess oxygen doping of a prototypical Mott insulator, Adv. Mater. (2018); https://arxiv.org/abs/1807.05724. "The Ti3+ x-ray absorption spectrum exhibits a rich multiplet structure resulting in broader features compared to the Ti4+ spectrum." | full_text | confirmed |
| C-003 | Ning et al., Nano Lett. 24, 7134 (2024), doi:10.1021/acs.nanolett.4c02500; https://arxiv.org/abs/2302.01549 | full_text | confirmed |
| C-004 | Al-Tawhid et al., Nano Lett. 23, 6944 (2023), doi:10.1021/acs.nanolett.3c01571; https://arxiv.org/abs/2304.14426 | full_text | confirmed |
| C-005 | Al-Tawhid et al., J. Electron. Mater. 51, 7073 (2022), doi:10.1007/s11664-022-09941-9; https://arxiv.org/abs/2109.08073 | full_text | confirmed |
| C-006 | Liu et al., Science 371, 716 (2021), doi:10.1126/science.aba5511; https://arxiv.org/abs/2004.07416 | full_text | confirmed |
| C-007 | Maznichenko et al., Phys. Rev. Lett. 132, 216201 (2024), doi:10.1103/PhysRevLett.132.216201; https://arxiv.org/abs/2401.16813 | full_text | confirmed |
| C-008 | Zou et al., APL Mater. 3, 036104 (2015), doi:10.1063/1.4914310; https://www.osti.gov/servlets/purl/1191184 | full_text | confirmed |
| C-009 | Garcia et al., J. Appl. Phys. 105, 013925 (2009), doi:10.1063/1.3060808; https://arxiv.org/abs/0811.1127. "some spurious effects that are not critical for bulk materials with large magnetic signals may become important when measuring small signals (typically below 10-4 emu)" | full_text | confirmed |
| C-010 | Arnault et al., Sci. Adv. 9, eadf1414 (2023), doi:10.1126/sciadv.adf1414; https://pmc.ncbi.nlm.nih.gov/articles/PMC9931206 | full_text | confirmed |
| C-011 | H. Zhang et al., Nat. Commun. 16, 3035 (2025), doi:10.1038/s41467-025-58300-9; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11953368/fullTextXML | full_text | confirmed |

## Appendix C: Limits of this review

Ref 21 was checked as a record only. Values from plots are read by eye. Full texts of outside sources were read in the passages relevant to the use made of them. No raw data were available. Phase 7 verification was done separately; see 07_verification.md.
