# Review of "Coexistence of superconductivity and magnetic order in BaFe2S3: evidence for orbital-selective delocalization"

| | |
|---|---|
| Paper | arXiv:2610.38966, v1 (submitted 28 October 2026); Oubaid et al. |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-15; no correction, withdrawal or ancillary files listed) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified: technique and claim checklist cards removed, core cards only) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines four pressure experiments on BaFe2S3: single-crystal x-ray diffraction to 16.5 GPa, powder neutron diffraction to 9.9 GPa, Fe Kbeta x-ray emission spectroscopy (XES) to 20 GPa, and resistivity to 12 GPa. It concludes that long-range stripe antiferromagnetic order persists up to 7.7 GPa while the local moment falls by about 80%, that superconductivity appears at 7.5-8.2 GPa inside the range of magnetic order, and that this coexistence shows orbital-selective delocalisation. The structural result (a Pb21m to Cmcm change below 1.5 GPa), the persistence of the magnetic peak up to 7.7 GPa and its absence at 9.9 GPa (an independent Mossbauer study sees the same), and the fall of the XES signal with pressure are reasonably supported. The headline claim, coexistence, is not: order and superconductivity were measured in different cells, media, gauges and pressure scales, no superconducting volume fraction or zero-resistance state is shown, and the superconducting window lies 2-4 GPa below earlier reports, which points to a pressure offset rather than a new regime. Phase separation, the ordinary explanation of an overlap near a first-order transition, is not tested.

**In plain language.** The authors squeezed a crystal of an iron-sulfur ladder compound and followed its structure, its magnetism, an x-ray fingerprint of the Fe spin and its electrical resistance. Magnetic order and the x-ray signal behave differently, and the resistance drops at two pressures that they interpret as superconductivity. The data do not show that the same piece of material is both magnetic and superconducting at the same pressure, because the magnetic and electrical measurements were done in separate pressure cells that may not read the same pressure. The explanation in terms of orbitals is plausible, but other explanations fit the same data.

## 2. What the paper establishes

- **Structure (A-02, A-04, A-06).** Reflections forbidden by C-centring are present at 0.3 GPa and absent at 1.5 GPa, which shows a lowering of symmetry in the ambient-pressure phase; Cmcm refinements at 1.5, 5.5, 10, 12.5 and 16.5 GPa show no further transition, and the ladder straightens smoothly (Fig. 1, Table S1, Fig. S1). The synchrotron data were collected in helium at 15 K, refinement statistics are given and the CIFs are deposited. The transition is bracketed only between 0.3 and 1.5 GPa (A-03, Partially Supported).
- **Magnetic order under pressure (B-02).** The (1/2,1/2,1) magnetic peak is visible at 2, 5.5 and 7.7 GPa and gone at 9.9 GPa (Fig. 2, Fig. S2). An independent Mossbauer study of BaFe2S3, which the paper does not cite, sees order up to 9.1 GPa and none at 9.9 GPa [C-006]. The raw neutron data have DOIs.
- **XES (C-01, C-02, C-03 in part).** The Fe Kbeta line weakens with pressure; the stated milestones (about 0.55 at 5.3 GPa and about 0.3 at 7.1 GPa) are reproduced from Fig. 3b within about 0.07. The measurement uses an FeS2 reference and 1.2 eV resolution.
- **Transport (D-01).** The insulating behaviour is lost gradually, with incomplete metallisation near 7 GPa; the SC midpoint arithmetic (6.5 and 9.0 GPa) is correct, and the paper describes the normal state at 7.5-8.2 GPa as anomalous.
- **Literature statements that hold (F-03).** BaFe2S3 was the first iron-based superconductor without a square lattice.
- **Candour about limits.** The paper states that none of its probes is orbital-resolved, that the IAD of the Kbeta line also senses covalency, and that the orbital-selective reading is an interpretation and not a measurement; this is why E-04 is judged Partially Supported and not Unsupported.

## 3. Main problems

### 3.1 Critical

**Coexistence of superconductivity and long-range order is not shown (E-02; with E-01, E-07, E-10, D-02).** The title and the abstract claim coexistence. In the paper, order is measured by powder neutron diffraction on ground crystals in a Paris-Edinburgh press (ethanol-methanol, lead gauge, 10-20 K, 2-9.9 GPa) and superconductivity by four-probe resistivity in a DAC (Daphne 7373, ruby, 7.5 and 8.2 GPa). The pressure ranges meet on paper only at 7.5-7.7 GPa; order at 8.2 GPa, the strongest superconducting point, is not measured. No superconducting volume fraction, zero resistance, susceptibility or field/current dependence is shown (Fig. 4b; D-02), and there is no test of phase separation although the loss of order at 9.9 GPa is first order and one Mossbauer measurement there found about 72% paramagnetic and 28% magnetic volume [C-006]. Further evidence: the neutron and XRD tables disagree on lattice parameters at the same nominal pressure (c about 1.6% larger in the neutron table at 5.5, 7.7 and 9.9 GPa; Tables S1 and S2), so the neutron "7.7 GPa" may be about 6 GPa on the XRD scale; the superconducting window sits 2-4 GPa below refs 9 and 11, which place it above 10 GPa [C-001, C-002]. A weak coexisting order near superconductivity has been discussed for BaFe2Se3 only as a possibility that "cannot totally" be excluded [C-005]. What would resolve it: a transport or susceptibility measurement in the same cell as the neutron data, or a probe that gives volume fractions (Mossbauer or muon), with pressure on one scale.

### 3.2 Major

**The superconducting evidence is thin (D-02, D-03).** At 8.2 GPa the resistivity falls by about 58% below 22 K but does not reach zero; at 7.5 GPa the fall is about 3% (Fig. 4b). The discovery work identified superconductivity by a field and current dependence of the transition, zero resistance in a cubic anvil press and ac susceptibility [C-001]. Only one sample and one trace per pressure are shown, and high-quality BaFe2S3 samples that do not superconduct have been reported [C-008]. The quoted range "6.5 +/- 1 to 9.0 +/- 0.8 GPa" is the centre of sampling gaps between 5.5, 7.5, 8.2 and 9.8 GPa, not a measured boundary (D-03).

**The ordered moment is constant only within large errors, and the pressure scale is not secure (B-01, B-03).** The moment is 1.4(2), 1.4(2), 1.3(2) muB, from a single reflection, with an R factor of 46% at 2 GPa and two instruments; a 15-20% change cannot be seen, and the Mossbauer hyperfine field falls by about 20% over the same range [C-006]. "Abruptly suppressed" rests on two points 2.2 GPa apart with no upper limit at 9.9 GPa. The lead gauge is used at 10-20 K and up to 9.9 GPa, outside the 80-298 K and 8.9 GPa range of the equation of state cited [C-013], and the 0.2-0.3 GPa errors are gauge-fit errors.

**"Nearly 80%" suppression of the local moment (C-04).** In Fig. 3b the XES signal is about 0.30 of S0 at 7.1 GPa and about 0.43 at 9.4 GPa (my reading, +/-0.07), so suppression is about 45-70% between 5 and 9.4 GPa and reaches 80% only at about 14 GPa and above, beyond the pressure where order vanishes. The signal is an IAD on a 0-1 scale with no stated S0 in muB; the figure's axes implicitly take about 4 muB for S0, and the 'decoupling' disappears by about 7.7 GPa when read that way (E-03).

**Overlap of ranges and decoupling (E-01, E-03).** Both rest on nominal pressures from different cells and different temperatures (XES at 300 K, neutrons at 10-20 K). Read on the figure's implicit scale, the ordered moment equals the XES moment near 7.7 GPa, so the evidence shows the non-ordering part of the moment disappearing between 2 and 7 GPa, not a constant order against a vanishing moment.

**The orbital-selective interpretation (E-04; E-05, E-06).** The data are compatible with it but do not identify which orbitals order or delocalise. Ordinary alternatives are not tested: changes in Fe-S covalency, which the IAD also reads [C-009]; a spin-state crossover [C-011]; and a distribution of pressures in a solid medium. E-05 and E-06 (shielding of localised electrons, sufficiency of itinerant states) have no data of their own.

**Phase separation excluded without a test (E-07).** The paper says its picture needs no phase separation; nothing measured tests it, and one local-probe study sees it near the transition [C-006].

## 4. Minor and cosmetic points

- A-01: sample purity and composition are asserted and cited to ref 23, which could not be opened (C-023); no composition is reported here.
- A-05, A-07: the 1 GPa anomaly of ref 24 [C-003] was not reproduced by a later neutron and muon study [C-004]; the superexchange explanation has no calculation.
- B-04: no tabulated widths or integrated intensities; D1B and D20 differ.
- C-03: the steps in S/S0 between 0 and 3 GPa are not smooth, and S/S0 rises between 7.1 and 9.4 GPa.
- D-04: Fermi-liquid fits cover 2-40 K, where rho changes by only 3-5%; no exponent or uncertainty on A.
- D-05: the transport medium Daphne 7373 is solid above about 2.2 GPa; ref 44's abstract names Daphne 7474 [C-012].
- E-08: the BaFe2Se3 ordered moment under pressure in ref 22 is 1.9-2.1 muB, not 2.8 muB (that is the ambient value) [C-005]; the direction of the comparison holds.
- E-09: the tentative link of Tc to itinerant fraction rests on two compounds and a premise that E-08 weakens.
- E-10: significance statements depend on E-02 and E-04.
- F-01: ambient moment quoted as 1.3-1.5 muB; reported values are 1.0-1.3 muB [C-001, C-003, C-004]; ref 16 resolves to a selenide paper (C-007).
- F-02: Tc about 24 K is from ref 11 [C-002]; ref 9 reports 14 K [C-001].
- F-04, F-05: ref 18 could not be found (C-022); ref 20's abstract does not mention DMRG or stripe magnetism [C-015].
- F-06: ref 22 used XES, not RIXS.
- F-07: a Mossbauer study to 9.9 GPa exists [C-006].
- The Fig. 2 caption and the SI give different temperatures for the 5.5 GPa pattern (20 K or 10 K); the SI states both.

## 5. Concerns raised at intake

Not applicable (standard review, no concerns given).

## 6. References

Fourteen references or groups were read (files in `04_references/`).
- **Support the use:** ref 24 [C-003] (for the 0.95 GPa anomaly and low-pressure scope); ref 29 [C-009] (for the method and the covalency caveat, which also limits the paper's reading).
- **Support in part:** ref 9 [C-001] (not the 24 K figure); ref 22 [C-005] (technique and moment misstated); ref 40 [C-013] (range exceeded); ref 28 [C-010].
- **Do not support, as resolved:** ref 16 (the DOI resolves to a selenide paper, C-007).
- **Could not read or verify:** ref 18 (not found, C-022); ref 11 (abstract only, C-002; erratum not opened); ref 20 (abstract only, C-015); ref 44 (abstract only, C-012); ref 23 (not opened, C-023).
- **Uncited but relevant:** Materne 2019 [C-006], Zheng 2018 [C-004] (SI only) and Sun 2020 [C-008].
- Correction notices exist for refs 10, 11 and 26; they were not opened (C-025).

## 7. Methods

Eight topics (05_methods.md).
- Pressure: four setups, four media and gauges, comparison across them without a common scale; lead gauge outside its range; 1-3 GPa offsets cannot be excluded; Table S1 volumes recompute and the helium medium is appropriate for XRD.
- Neutrons: one reflection, no temperature dependence, two instruments; raw data deposited.
- XES: reference compound used, but no absolute scale, no error bars and no test of the covalency alternative.
- Transport: no field, current or susceptibility data; no replicate.
- XRD: sound for the symmetry change, with an interpolated transition pressure.
- Samples and statistics: one batch, replication absent.
- Cross-technique consistency: no measurement shows both signatures.
- Data: XRD and neutron data public; XES and transport on request.

## 8. What would settle the open questions

1. (Smallest set for the Critical finding) Neutron diffraction, resistivity and ac susceptibility in the same cell and on one pressure scale, at 7.5-9.9 GPa, with the temperature dependence of the magnetic peak at each pressure.
2. The superconducting volume fraction (susceptibility) and zero resistance, with field and current dependence at 8.2 GPa, and a second sample.
3. A local probe that gives phase fractions across 7.5-9.9 GPa (Mossbauer or muon), and a low-temperature pressure readout in each cell.
4. The XES scale (S0 in muB), error bars, and an analysis that separates covalency from spin, plus a measurement at the same temperature as the neutron data.
5. Reference corrections (refs 16, 18, 22; Tc and moment values), a statement on the 2019 Mossbauer study, and deposition of the XES and transport data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: stripe order persists to 7.7 GPa | established |
| C-04: local moment suppressed by nearly 80% | established in part |
| D-02: superconducting onset at 7.5 and 8.2 GPa | established in part |
| E-01: superconducting range overlaps the range of detected order | established in part |
| E-02: superconductivity and long-range order coexist | not established |
| E-03: local and ordered moments decouple | established in part |
| E-04: orbital-selective delocalisation explains the data | established in part |

## Appendix A: Verdict for every claim

Verdict counts: 2 Cannot Evaluate, 8 Supported, 20 Partially Supported, 7 Unsupported.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample purity and common batch (data in ref 23) | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Forbidden reflections at 0.3 GPa, absent at 1.5 GPa | 2 | Supported | none | Medium |
| A-03 | Clear structural transition near 1 GPa | 2 | Partially Supported | Minor | Medium |
| A-04 | Cmcm stable to 16.5 GPa | 1 | Supported | none | Medium |
| A-05 | Transition coincides with the anomaly of ref 24 | 2 | Partially Supported | Minor | Medium |
| A-06 | Straighter ladder, higher symmetry of Fe-S coordination | 1 | Supported | none | Medium |
| A-07 | Structural basis for stronger magnetic correlations | 2 | Unsupported | Minor | Medium |
| B-01 | Pressure uncertainty below 0.3 GPa | 1 | Partially Supported | Major | Medium |
| B-02 | Stripe order persists to 7.7 GPa | 2 | Supported | none | Medium |
| B-03 | Ordered moment constant at 1.4(2) muB, then abrupt loss | 2 | Partially Supported | Major | Medium |
| B-04 | No broadening or gradual intensity loss | 2 | Partially Supported | Minor | Medium |
| C-01 | Kbeta XES measures the local moment | 1 | Supported | none | Medium |
| C-02 | Milestones of S/S0 with pressure | 2 | Supported | none | Medium |
| C-03 | "Dramatic and continuous" suppression of S/S0 | 1 | Partially Supported | Minor | Medium |
| C-04 | Local moment suppressed by nearly 80% | 2 | Partially Supported | Major | Medium |
| D-01 | Gradual loss of insulating state, incomplete metallisation | 1 | Supported | none | Medium |
| D-02 | Superconducting onset 10 K at 7.5 GPa, 22 K at 8.2 GPa | 2 | Partially Supported | Major | Medium |
| D-03 | Superconducting range 6.5(1) to 9.0(0.8) GPa | 2 | Partially Supported | Major | High |
| D-04 | Fermi-liquid behaviour at 9.8 and 12 GPa | 1 | Partially Supported | Minor | Medium |
| D-05 | Daphne 7373 quasi-hydrostatic | 1 | Partially Supported | Minor | Medium |
| E-01 | Superconducting and magnetic pressure ranges overlap | 2 | Partially Supported | Major | Medium |
| E-02 | Superconductivity and long-range order coexist | 3 | Unsupported | Critical | Medium |
| E-03 | Local and ordered moments decouple | 2 | Partially Supported | Major | Medium |
| E-04 | Orbital-selective delocalisation explains the data | 2 | Partially Supported | Major | Medium |
| E-05 | Localised electrons shielded from metallisation | 2 | Unsupported | Minor | Medium |
| E-06 | Itinerant states sufficient for superconductivity | 2 | Unsupported | Minor | Medium |
| E-07 | No need to invoke phase separation | 3 | Unsupported | Major | Medium |
| E-08 | BaFe2Se3 ordered moment about 2.8 muB under pressure | 1 | Partially Supported | Minor | High |
| E-09 | Higher Tc tied to larger itinerant fraction | 1 | Unsupported | Minor | Medium |
| E-10 | Model system, rare coexistence example | 2 | Unsupported | Minor | Medium |
| F-01 | Ambient TN about 120 K, 1.3-1.5 muB | 1 | Partially Supported | Minor | High |
| F-02 | Tc about 24 K attributed to ref 9 | 1 | Partially Supported | Cosmetic | High |
| F-03 | First iron superconductor without a square lattice | 1 | Supported | none | High |
| F-04 | Theory places BaFe2X3 near an orbital-selective Mott phase | 1 | Partially Supported | Minor | Medium |
| F-05 | Hubbard and DMRG study (ref 20) | 1 | Cannot Evaluate | Minor | Low |
| F-06 | BaFe2Se3 "RIXS and neutron" result (ref 22) | 1 | Partially Supported | Cosmetic | High |
| F-07 | Previous studies limited to low pressure | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi et al., Pressure-induced superconductivity in the iron-based ladder material BaFe2S3, Nature Materials 14, 1008 (2015); read as arXiv:1507.05864 v1 | full_text | confirmed |
| C-002 | Yamauchi, Hirata, Ueda, Ohgushi, Pressure-induced Mott transition followed by a 24-K superconducting phase in BaFe2S3, Phys. Rev. Lett. 115, 246402 (2015) | abstract | confirmed |
| C-003 | Chi et al., Magnetic precursor of the pressure-induced superconductivity in Fe-ladder compounds, Phys. Rev. Lett. 117, 047003 (2016); read as arXiv:1606.09223 | full_text | confirmed |
| C-004 | Zheng et al., Gradual enhancement of stripe-type antiferromagnetism in the spin-ladder material BaFe2S3 under pressure, Phys. Rev. B 98, 180402(R) (2018); read as arXiv:1807.10703 | full_text | confirmed |
| C-005 | Zheng et al., Universal stripe order as a precursor of the superconducting phase in pressurized BaFe2Se3 spin ladder, Communications Physics 5, 183 (2022) | full_text | confirmed |
| C-006 | Materne et al., Bandwidth controlled insulator-metal transition in BaFe2S3: A Mossbauer study under pressure, Phys. Rev. B 99, 020505(R) (2019); read as arXiv:1810.11269 | full_text | confirmed |
| C-007 | Caron et al., Orbital selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3, Phys. Rev. B 85, 180405(R) (2012); read as arXiv:1202.3676 | full_text | confirmed |
| C-008 | Sun et al., Nonsuperconducting electronic ground state in pressurized BaFe2S3 and BaFe2S2.5Se0.5, Phys. Rev. B 101, 205129 (2020) | abstract | confirmed |
| C-009 | Lafuerza, Carlantuono, Retegan, Glatzel, Chemical sensitivity of Kbeta and Kalpha x-ray emission from a systematic investigation of iron compounds, Inorg. Chem. 59, 12518 (2020) | abstract | confirmed |
| C-010 | Vanko et al., Probing the 3d spin momentum with X-ray emission spectroscopy: the case of molecular-spin transitions, J. Phys. Chem. B 110, 11647 (2006) | abstract | confirmed |
| C-011 | Rueff et al., Pressure-induced high-spin to low-spin transition in FeS evidenced by x-ray emission spectroscopy, Phys. Rev. Lett. 82, 3284 (1999) | abstract | confirmed |
| C-012 | Klotz, Chervin, Munsch, Le Marchand, Hydrostatic limits of 11 pressure transmitting media, J. Phys. D 42, 075413 (2009) | abstract | confirmed |
| C-013 | Strassle, Klotz, Kunc, Pomjakushin, White, Equation of state of lead from high-pressure neutron diffraction up to 8.9 GPa and its implication for the NaCl pressure scale, Phys. Rev. B 90, 014101 (2014) | abstract | confirmed |
| C-014 | Shen et al., Toward an international practical pressure scale: A proposal for an IPPS ruby gauge (IPPS-Ruby2020), High Pressure Research 40, 299 (2020) | abstract | confirmed |
| C-015 | Craco, Leoni, Microscopic description of localization-delocalization transitions in BaFe2S3, Phys. Rev. B 98, 195107 (2018) | abstract | confirmed |
| C-016 | Craco, Leoni, Pressure-induced orbital-selective metal from the Mott insulator BaFe2Se3, Phys. Rev. B 101, 245133 (2020) | abstract | confirmed |
| C-017 | Ootsuki et al., Coexistence of localized and itinerant electrons in BaFe2X3 (X = S and Se) revealed by photoemission spectroscopy, Phys. Rev. B 91, 014505 (2015) | abstract | confirmed |
| C-018 | Herbrych et al., Novel magnetic block states in low-dimensional iron-based superconductors, Phys. Rev. Lett. 123, 027203 (2019); read as arXiv:1812.00325 | full_text | confirmed |
| C-019 | Arita, Ikeda, Sakai, Suzuki, Ab initio downfolding study of the iron-based ladder superconductor BaFe2S3, Phys. Rev. B 92, 054515 (2015) | abstract | confirmed |
| C-020 | Ying, Lei, Petrovic, Xiao, Struzhkin, Interplay of magnetism and superconductivity in the compressed Fe-ladder compound BaFe2Se3, Phys. Rev. B 95, 241109 (2017) | abstract | confirmed |
| C-021 | Rueff et al., Magnetism of Invar alloys under pressure examined by inelastic x-ray scattering, Phys. Rev. B 63, 132409 (2001) | abstract | confirmed |
| C-022 | Nambu et al., Orbital-selective Mott transition in the iron-based ladder compound BaFe2S3, Phys. Rev. B 92, 054520 (2015), as cited as ref 18 of the paper | none | unverified |
| C-023 | Oubaid et al., New insight on the properties of the superconducting iron spin ladder BaFe2S3, Frontiers of Physics 21, 055201 (2026), as cited as ref 23 of the paper | metadata | unverified |
| C-025 | Correction notices on refs 10, 11 and 26: Ying et al., Publisher's Note, Phys. Rev. B 96, 159903; Yamauchi et al., Erratum, Phys. Rev. Lett. 116, 159901 (2016); Rueff et al., Erratum, Phys. Rev. Lett. 83, 3343 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- The whole method was run in one agent in one context; there was no fresh-context check (no sub-agent tool was available).
- Sources read as abstracts only: refs 11, 20, 28, 29, 40, 44 and the other abstract-level entries in Appendix B. Statements about what those papers do not contain are limited to what their abstracts show. Ref 9 was read as the arXiv preprint v1, ref 16 as the arXiv version of the paper its DOI resolves to, and refs 24 and Zheng 2018 as arXiv versions.
- Not read: ref 23 (the authors' earlier paper on the sample), ref 18 (not found), the correction notices for refs 10, 11 and 26, and the full text of ref 11. The record of ref 42 (instrument paper) could not be checked because the registry rate-limited the requests.
- The paper's figures were read from rendered pages; values read off Fig. 3b and Fig. 4b (S/S0, resistivities) carry about +/-0.07 for S/S0 and a few percent for resistivities.
- The conversion of neutron to XRD pressures (about 3.9 and 6.2 GPa) is a rough linear interpolation of Table S1 and is given only as an indication of the size of the disagreement.
- The supplementary information is appended to the arXiv PDF; no separate data files were available.
- No author contact, no data requests and no reanalysis of raw data were done.
