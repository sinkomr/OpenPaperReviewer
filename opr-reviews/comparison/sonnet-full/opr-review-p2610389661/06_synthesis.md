# Review of "Coexistence of superconductivity and magnetic order in BaFe2S3: evidence for orbital-selective delocalization"

| | |
|---|---|
| Paper | arXiv:2610.38966, version v1 (28 Oct 2026) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), unmodified, run as the skill |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: eight outside sources were opened (three in full text and five at abstract level) and three were reached only as bibliographic records (C-008, C-010, C-011); statements that rest on those three are marked in the text.

## 1. Summary

The paper combines single-crystal XRD, powder neutron diffraction, Fe Kβ XES and resistivity on BaFe2S3 under pressure and concludes that superconductivity and stripe antiferromagnetic order coexist, and that an orbital-selective mechanism explains why the ordered moment (about 1.4 µB, constant to 7.7 GPa) is not accompanied by the local moment seen by XES (reduced by up to about 80%). What holds: magnetic scattering at the stripe position persists to 7.7 GPa at 10 K and is absent at 9.9 GPa, and the Cmcm structure is smooth to 16.5 GPa. What does not hold as written: the coexistence is inferred from separate samples, cells, media and pressure gauges, the superconducting evidence is a resistive drop without zero resistance (marginal at 7.5 GPa), the XES local moment is not shown to measure spin independently of covalency, and no probe distinguishes the orbital-selective picture from alternatives. The single most important reason is that the pressure scales of the neutron and transport experiments are not shown to agree, and earlier work places superconductivity about 3 GPa higher, where the order is already gone.

**In plain language.** The authors squeezed a small iron-based crystal and measured how its magnetism, its electrons and its electrical resistance change. They found that magnetic order survives up to about 8 GPa pressure and that resistance starts to fall at about 8 GPa, and they conclude that magnetism and superconductivity exist together. But the magnetic and electrical measurements were made on different samples under different conditions, so the overlap may be an artefact of how pressure was measured. Their explanation in terms of electrons that behave differently from one another is an idea the data are compatible with, not something the data show.

## 2. What the paper establishes

- Magnetic Bragg scattering at the stripe-order position is seen at 2, 5.5 and 7.7 GPa (10 to 20 K) and is absent at 9.9 GPa (C-01). The disappearance of order between 7.7 and 9.9 GPa agrees with an earlier, uncited Mössbauer study (C-005, abstract level).
- The refined moment is 1.3 to 1.4 µB (± 0.2) at 2, 5.5 and 7.7 GPa and is indistinguishable from earlier ambient values (C-04); in a narrower form this is the first half of C-02.
- The Cmcm structure is smooth between 5.5 and 16.5 GPa with no further transition (B-02); the refinements (Table S1) are internally consistent, and the lattice parameters reproduce the tabulated volumes at all six pressures. The diffraction data are deposited (CCDC; ILL), which allows reanalysis.
- Symmetry-violating reflections are seen at 0.3 GPa and not at 1.5 GPa in a helium medium at 15 K (B-01, narrower form).
- The Kβ' weight falls on compression, by about half at 5 GPa and to roughly 15 to 25% of its ambient value above 12 GPa (D-02, narrower form); the authors state, correctly, that none of their probes is orbital-resolved and that the IAD is sensitive to covalency.
- At a nominal 8.2 GPa the resistivity falls by about 60% below about 22 K without reaching zero in the range shown (E-01, narrower form); Fermi-liquid-like T² behaviour is compatible with the 9.8 GPa data (E-04).
- BaFe2S3 is a ladder compound without a square lattice (G-06).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; each of the six headline claims that was not Supported holds in a narrower form, so they are Major.

### 3.2 Major

**M-1. Coexistence is inferred across experiments, not shown (F-01, E-01, E-02, E-03, A-01, A-02, A-03, F-03).** The magnetic order (neutron powder, ethanol-methanol, Pb gauge, 10 K) and the superconducting drop (single crystal in a DAC, Daphne 7373, ruby at room temperature) come from different samples, cells and pressure scales. The neutron cell volumes at the nominal 5.5 and 7.7 GPa (Table S2: 468.3 and 447.8 Å³) match the paper's own XRD volumes at about 3.9 and 6.2 GPa (Table S1), so on one scale the 7.7 GPa magnetic point sits near the lower edge of the quoted superconducting range, not inside it. The superconducting evidence is a resistive drop with no zero resistance, field dependence, current dependence or shielding; at 7.5 GPa the drop is about 3% and does not support superconductivity (E-02), so the lower bound of "6.5 ± 1 GPa" rests on it. No measurement gives the magnetic or the superconducting volume fraction, so phase separation or a pressure gradient is not excluded (F-03). The narrower form that stands is: magnetic Bragg scattering at 7.7 GPa and a large resistive drop at 8.2 GPa occur at nominal pressures whose uncertainties overlap if a calibration offset of 1 to 2 GPa is allowed. What would resolve it: muon spin rotation or NMR (magnetic volume fraction) and ac shielding on one sample in one cell, with the pressure measured at low temperature.

**M-2. The pressure of superconductivity is about 3 GPa below every earlier report, without discussion (E-01, E-03, F-01).** Takahashi et al. (C-001) place the metal-insulator transition at 10 to 11 GPa and superconductivity from 11 GPa (Tc = 14 K, maximum 17 K at 13.5 GPa); Zheng et al. 2018 (C-004) also put it near 11 GPa; the Mössbauer study (C-005) quotes 24 K at 12 to 13 GPa and finds magnetic order gone at 9.9 GPa. In that scale there is no overlap. Here superconductivity appears at 7.5 to 8.2 GPa with an onset of 22 K and is absent at 9.8 GPa. The coexistence conclusion depends on this offset being a property of the pressure scale of the neutron work and not of the transport work.

**M-3. The "decoupling" and the orbital-selective reading are not established (D-03, D-04, F-02).** The XES local moment is a relative Kβ' quantity at 300 K; the Kβ lines are strongly affected by covalency (C-007), which the authors acknowledge; no reference spectra in a sulfide or conversion of S/S0 to µB is given (Fig. 3b places S/S0 = 1 level with 4 µB without comment). With that scale the XES moment at 7.1 GPa (about 1.2 µB) is level with the ordered moment (1.3 ± 0.2 µB at 7.7 GPa), so the decoupling in absolute terms is confined to pressures below about 6 GPa; the "nearly 80%" figure is reached only above 12 GPa, where no order is present, and at 7 to 9 GPa the reduction is about 55 to 70%. A spin-state change (S = 2 toward S = 1) or covalency change gives the same data. The authors' own earlier work (C-003), using the same S0 = 4 µB scale, read the ordered moment approaching the local moment as "most of the moment participates in the magnetic ordering". The supported statement is: the data are compatible with, and do not distinguish, an orbital-selective picture. What would resolve it: an orbital-resolved probe or a DFT+DMFT calculation of the Kβ' response, and XES at low temperature at the neutron pressures.

**M-4. The ordered moment's "abrupt" loss and the moment at 9.9 GPa are not shown (C-02).** The value, or an upper limit, at 9.9 GPa is absent from Table S2, SI Note 2 says the moment is 1.4(±0.2) µB "at all investigated pressures", and two points 2.2 GPa apart on different instruments cannot show how abrupt the loss is.

## 4. Minor and cosmetic points

- A-01: no ambient characterization of the crystals actually used; the compound is sample dependent (C-006, C-001).
- B-01, G-05: the transition is bracketed between 0.3 and 1.5 GPa, not located "near 1 GPa"; Fig. 1 is qualitative; the earlier study (C-002) refined Cmcm at 4 K at ambient pressure and 1.3 GPa with an unchanged structure across the 0.95 GPa magnetic anomaly.
- B-03: no Fe-S-Fe angles or exchange calculation support the structural explanation of the TN anomaly.
- C-03: "shielded from metallization" has no test.
- D-01, D-02: Fig. 3b is not monotonic (about 0.30 at 7.1 GPa, 0.44 at 9.4 GPa; about 1.0 at 1.8 GPa and 0.6 at 3.2 GPa); the guide line hides this; the "30% at 8 GPa" belongs to the 7.1 GPa point. The XES note in the SI promised in the main text is absent.
- E-04: the T² fit at 12 GPa curves away from the line (Fig. S3); no uncertainty on A.
- F-04, F-06, F-07: unsupported generalizations (itinerant density of states; a correlation from two compounds; "model system").
- F-05: the paper quotes "about 2.8 µB" under pressure for BaFe2Se3 from its ref. 22; that reference reports 1.9 to 2.1 µB under pressure and 2.8 µB only as the ambient literature value. The qualitative comparison with 1.4 µB survives (Contradicted on the number, Minor).
- G-01: "Tc ≈ 24 K" is attached to ref. 9, which reports 14 K (17 K maximum); the 24 K phase is the subject of ref. 11 (record only).
- G-02: ref. 16 as cited does not exist at the cited volume and page (that record is a selenide paper, C-009), and the moment range 1.3 to 1.5 µB is above the values in the opened sources (1.04 to 1.3 µB). Ref. 18 has no record at the DOI implied by its volume and page.
- G-03: Mössbauer magnetic order to 9.9 GPa (C-005) predates the paper and is not cited.
- G-04: ref. 22 used XES and neutron diffraction, not RIXS (Cosmetic).
- The arXiv metadata abstract contains stray LaTeX macros ("\revised{...}"); Fig. S2 shows unmodelled peaks near 15 to 16 degrees at 7.7 and 9.9 GPa; R(mag) is 46.3% at 2 GPa; the Pb EOS reference is titled as covering up to 8.9 GPa and is used at 9.9 GPa (title level only).

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

- Ref. 9 (C-001, full text) supports the existence of pressure-induced superconductivity in BaFe2S3 and the ladder structure, but not Tc ≈ 24 K, and places the transition pressures about 3 GPa higher than the paper's.
- Ref. 24 (C-002, full text) confirms the TN and moment jump at 0.95 GPa; it reports an unchanged structure and Cmcm symmetry through it.
- Ref. 22 (C-003, full text) supports a reduction of the local moment without a proportional suppression of order in BaFe2Se3, via XES, not RIXS; it does not support "about 2.8 µB" under pressure.
- Ref. 16 as cited does not match its record (C-009, abstract).
- Ref. 29 (C-007, abstract) supports the spin sensitivity of Kβ IAD and the covalency caveat.
- Refs. 28 (C-011), 40 (C-010) and 11 (C-008) were reached only as records; no verdict rests on them as negative evidence.
- Works not cited by the paper but relevant: C-005 (Mössbauer to 9.9 GPa), C-006 (non-superconducting BaFe2S3 samples), C-004 (neutron to 2.6 GPa).

## 7. Methods

- Pressure (Topic 1): gap; no common scale across techniques; transport pressure read at room temperature in a medium that is solid in the range used.
- Samples (Topic 2): gap; one batch, no ambient characterization of the crystals used, no repeat.
- Neutron diffraction (Topic 3): sound for the presence and absence of the stripe peak; the moment rests on one reflection and an assumed model; no temperature scans.
- XES (Topic 4): gap; relative scale only, 300 K, no sulfide references, SI note absent; the authors state the covalency limit.
- Transport (Topic 5): gap for a superconductivity claim: no zero resistance, field, current or shielding data.
- XRD (Topic 6): largely sound refinements; transition bracketed rather than located.
- Cross-technique consistency (Topic 7) and statistics, uncertainty and availability (Topic 8): diffraction data are deposited; XES and transport data are on request.

## 8. What would settle the open questions

1. Magnetic volume fraction (muon spin rotation or NMR) and ac shielding on one sample in one cell at 7 to 9 GPa, with pressure measured at low temperature. This is the smallest set that resolves M-1.
2. Transport on a sample from the same loading as the neutron or XRD pressure marker, or a common pressure scale, to reconcile the 3 GPa offset (M-2).
3. Resistivity to zero, with magnetic-field and current dependence, at 7.5 and 8.2 GPa.
4. XES at low temperature at the neutron pressures, with an absolute spin calibration in a sulfide and a covalency analysis (M-3).
5. An orbital-resolved probe or a DFT+DMFT calculation of the Kβ' response.
6. Neutron patterns between 7.7 and 9.9 GPa with temperature scans, and a stated upper limit at 9.9 GPa (M-4).
7. A pressure series between 0.3 and 1.5 GPa with integrated forbidden-reflection intensities (B-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: stripe order "remains remarkably robust up to 7.7 GPa" | established |
| C-02: moment "nearly constant at 1.4 ± 0.2 µB until it is abruptly suppressed" | established in part |
| D-04: local moment "suppressed by nearly 80%" | established in part |
| E-01: onset near 22 K at 8.2 GPa | established in part |
| E-03: superconducting range overlaps the neutron range | established in part |
| F-01: superconductivity and order "coexist" | established in part |
| F-02: "points to an orbital-selective mechanism" | established in part |

## Appendix A: Verdict for every claim

Verdict counts: 4 Supported, 18 Partially Supported, 7 Unsupported, 1 Contradicted, 1 Cannot Evaluate (31 claims).

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All measurements reported here were performed on samples from... | 1 | Cannot Evaluate | Major | Medium |
| A-02 | The pressure uncertainty for each data point is smaller... | 1 | Partially Supported | Major | Medium |
| A-03 | Daphne 7373 was used as the pressure-transmitting medium to... | 1 | Partially Supported | Minor | Medium |
| B-01 | Our data reveal a clear structural phase transition near... | 2 | Partially Supported | Minor | Medium |
| B-02 | Crucially, our measurements confirm that the Cmcm symmetry remains... | 1 | Supported | none | Medium |
| B-03 | The transition to the Cmcm phase thus provides a... | 2 | Unsupported | Minor | High |
| C-01 | Our results show that the stripe-type AFM structure remains... | 2 | Supported | none | Medium |
| C-02 | the long-range ordered moment, µord, remains nearly constant at... | 2 | Partially Supported | Major | Medium |
| C-03 | This persistence suggests that the localized electrons responsible for... | 2 | Unsupported | Minor | Medium |
| C-04 | yielding an ordered moment of m = 1.4(±0.2) µB... | 1 | Supported | none | Medium |
| D-01 | the XES spectra reveal a dramatic and continuous suppression... | 2 | Partially Supported | Minor | Medium |
| D-02 | By 5 GPa, the local moment is already reduced... | 2 | Partially Supported | Minor | High |
| D-03 | XES is an element-selective local probe that measures the... | 2 | Partially Supported | Major | Medium |
| D-04 | the local iron magnetic moment is suppressed by nearly... | 2 | Partially Supported | Major | Medium |
| E-01 | Superconductivity emerges from this anomalous normal state with an... | 2 | Partially Supported | Major | Medium |
| E-02 | an onset Tc ≈ 10 K at 7.5 GPa | 2 | Unsupported | Major | Medium |
| E-03 | the superconducting range extends from 6.5 ± 1 GPa... | 2 | Partially Supported | Major | Medium |
| E-04 | the low-temperature resistivity follows Fermi-liquid behavior (ρ ∝ AT... | 1 | Partially Supported | Minor | Medium |
| F-01 | Superconductivity therefore sets in while long-range antiferromagnetic order is... | 3 | Partially Supported | Major | Medium |
| F-02 | This dichotomy points to an orbital-selective mechanism, where specific... | 3 | Partially Supported | Major | Medium |
| F-03 | This orbital-selective framework can reconcile the persistence of magnetism... | 2 | Unsupported | Major | Medium |
| F-04 | Once a sufficient density of itinerant states is achieved,... | 1 | Unsupported | Minor | High |
| F-05 | In the selenide, the ordered moment under pressure stabilizes... | 1 | Contradicted | Minor | High |
| F-06 | Conversely, the higher Tc of BaFe2S3 could reflect a... | 1 | Unsupported | Minor | High |
| F-07 | This makes BaFe2S3 a model system for orbital-selective physics... | 2 | Unsupported | Minor | Medium |
| G-01 | Applying pressure drives BaFe2S3 through an insulator-to-metal transition and... | 1 | Partially Supported | Minor | Medium |
| G-02 | it is a Mott insulator displaying stripe-type antiferromagnetic order... | 1 | Partially Supported | Minor | High |
| G-03 | Previous studies were limited to low pressure16, 24. | 1 | Partially Supported | Minor | Medium |
| G-04 | In the related compound BaFe2Se3, resonant inelastic x-ray scattering... | 1 | Partially Supported | Cosmetic | High |
| G-05 | the transition pressure (∼ 1 GPa) coincides remarkably well... | 1 | Partially Supported | Minor | High |
| G-06 | These materials are the first iron-based superconductors lacking a... | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi et al., Pressure-induced superconductivity in the iron-based ladder material BaFe2S3, Nature Materials 14, 1008 (2015) | full_text | confirmed |
| C-002 | Chi et al., Magnetic precursor of the pressure-induced superconductivity in Fe-ladder compounds, Physical Review Letters 117, 047003 (2016) | full_text | confirmed |
| C-003 | Zheng et al., Universal stripe order as a precursor of the superconducting phase in pressurized BaFe2Se3 spin ladder, Communications Physics 5, 183 (2022) | full_text | confirmed |
| C-004 | Zheng et al., Gradual enhancement of stripe-type antiferromagnetism in the spin-ladder material BaFe2S3 under pressure, Physical Review B 98, 180402(R) (2018) | abstract | confirmed |
| C-005 | Materne et al., Bandwidth controlled insulator-metal transition in BaFe2S3: A Mössbauer study under pressure, Physical Review B 99, 020505(R) (2019) | abstract | confirmed |
| C-006 | Sun et al., Nonsuperconducting electronic ground state in pressurized BaFe2S3 and BaFe2S2.5Se0.5, Physical Review B 101, 205129 (2020) | abstract | confirmed |
| C-007 | Lafuerza et al., Chemical sensitivity of Kβ and Kα x-ray emission from a systematic investigation of iron compounds, Inorganic Chemistry 59, 12518 (2020) | abstract | confirmed |
| C-008 | Yamauchi et al., Pressure-induced Mott transition followed by a 24-K superconducting phase in BaFe2S3, Physical Review Letters 115, 246402 (2015) | metadata | unverified |
| C-009 | Caron et al., Orbital selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3, Physical Review B 85, 180405(R) (2012) | abstract | confirmed |
| C-010 | Strässle et al., Equation of state of lead from high-pressure neutron diffraction up to 8.9 GPa and its implication for the NaCl pressure scale, Physical Review B 90, 014101 (2014) | metadata | unverified |
| C-011 | Vankó et al., Probing the 3d spin momentum with X-ray emission spectroscopy: the case of molecular-spin transitions, Journal of Physical Chemistry B 110, 11647 (2006) | metadata | unverified |

## Appendix C: Limits of this review

- No sub-agents were available; every phase, including Phase 7, was run by the same agent, so the Phase 7 check was not done in a fresh context.
- The XES experimental details promised in the main text are not in the supplementary information; no XES spectra beyond Fig. 3a were available. The sample characterization in ref. 23 and the CIF and raw data deposits were not opened.
- Full texts were read for refs. 9, 22 and 24 (C-001, C-003, C-002). Zheng 2018, Materne 2019, Sun 2020, Lafuerza 2020 and the record behind ref. 16 were read at abstract level (with parts of the introduction for some). Refs. 11, 28 and 40 were reached as records only; their publisher hosts were blocked. Refs. 1 to 8, 12 to 15, 17 to 21, 25 to 27, 30 to 39 and 41 to 44 were checked as records only and not read.
- Values read from figures (Fig. 3b, Fig. 4b, Fig. S3) are read from the plotted markers and are approximate (about ± 0.03 in S/S0).
- A literature search was limited to sources reachable through arXiv, Crossref, OpenAlex and Semantic Scholar; relevant publications could exist that were not found.
- Whether the paper has since been revised, or published in Scientific Reports (as the SI states), was not checked beyond the arXiv v1 page.
