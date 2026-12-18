# Review of "Thermal laser evaporation of superconducting Nb films"

| | |
|---|---|
| Paper | arXiv:2610.38070, version v1 (27 Oct 2026) |
| Notices on the paper | none found (arXiv listing opened in this run: no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two niobium films, about 22 nm thick including a 2.7 nm surface oxide, grown on unheated c-plane sapphire by thermal laser evaporation (TLE), and compares them with five published series. The measured values in the abstract reproduce from the paper's figures and text: rate 0.17-0.19 Å/s, roughness 0.23 nm, resistivity 21.6 µΩcm, RRR 5.7, Tc 9.24 K and a 29 mK transition. Against the plotted sputtered and e-beam films, the TLE films have higher Tc and RRR, and I confirmed those comparison numbers for the main source (Pinto et al.) in its full text. What does not hold as written is the generalisation: from two films, one substrate and unmatched comparison series, the paper concludes that "TLE preserves near-bulk" Tc at lower thickness and that its films "meet or exceed those deposited by other techniques". Those two headline claims stand only in a narrower form (Major, issue I-1). The remaining findings are Minor: an unexplained −2.2% lattice contraction behind the Nb(222) peak, fit-only uncertainties, a transition width and a "10 mK below bulk" comparison that sit at the resolution of the measurement, and several hedged explanations offered without a test.

**In plain language.** The authors grew two thin niobium films with a laser-heated source and measured how well they conduct and superconduct. Both films superconduct at close to the temperature of bulk niobium, and their electrical quality is better than that of the sputtered and evaporated films they compare with. The paper goes further and says the laser method itself is responsible and is as good as or better than other methods; two films, grown on one kind of substrate and compared with films grown differently, cannot show that. Several smaller points, such as an odd X-ray peak and missing error bars, should be cleaned up.

## 2. What the paper establishes

- The numbers the abstract quotes are correctly derived from the data shown: rate (A-01), thickness (B-01), roughness within the scanned area (B-03), resistivity (C-01), RRR (C-03), Tc (C-04) and the transition width (C-06). I recomputed the rate, the Bragg-law strains (B-06), the Scherrer widths (B-07), the coherence lengths (C-12) and the ratios (D-05) and read ρ(10 K), Tc and ΔTc from enlarged figure panels; all agree within the reading uncertainty.
- Both films have Tc of 9.05-9.24 K and RRR of 5.4-5.7 at about 22 nm, above the plotted sputtered and e-beam films at comparable thickness, including the sapphire film in Pinto et al. (D-01, D-04, D-06, D-07; C-001). Together with the roughness and transition width, this supports the statement that TLE can deposit good-quality superconducting Nb films (E-01).
- The methods done well: the vacuum and RGA conditions are reported, the film thickness is fitted by XRR with a visible fit and an independent fringe-period check, RRR is independent of the thickness and contact geometry because R(T) is scaled to one measurement, the authors state in the text the limits that matter (oxide counted in the thickness, uncertainty of the resistivity from thickness only, unexplained peak shift, no rotation), and sample B's weaker values are reported.
- The residual resistivity of these films is 2.4-3 times lower than that of comparable sputtered films (C-08), while the mean free path of about 10 nm still places them in the dirty limit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A general claim about TLE and "other techniques" from two films and unmatched comparators (D-02, D-03)

What is wrong. The conclusions "This demonstrates that TLE preserves near-bulk superconducting transition temperatures at lower film thickness" (p. 11) and "Among films deposited without substrate heating, the electrical and superconducting properties of the present films meet or exceed those deposited by other techniques" (abstract) attribute the result to the technique, in general. The evidence is two films from one system on sapphire (their Tc differing by 0.19 K), compared with five literature series that differ at once in substrate (Pinto's are mostly on SiO2/Si), deposition rate (0.65 nm/s there against 0.019 nm/s here), vacuum, and thickness definition (here the total including a 2.7 nm oxide) (paper: pp. 3-4, 6; C-001). Pinto's own sapphire films already show higher Tc and lower disorder than their SiO2 films, so substrate is a competing cause. No control film by another method on the same substrate is shown, and no unheated film grown by other methods is in the comparison. "Substrate not heated" means not intentionally heated; the substrate temperature was not measured (A-05).

What does stand. At 22.5 nm, both films have higher Tc and RRR than every plotted series, including the sapphire film of Pinto et al. (8.11 K, RRR 3.19), so the direction of the comparison is not a substrate artifact; the narrower statement is "among the five plotted sputtered and e-beam series, the present films meet or exceed the compared properties". Using the metallic thickness (19.8 nm) instead moves the comparison by about 0.3 K in the direction that widens the gap (the comparators fall by 0.1-0.15 K per nm near 20 nm) and does not change it. The plotted set also includes Pinto's data, which contain three sapphire films, and the Zhao series (described by Pinto et al. as on sapphire), which the authors can cite on the substrate point; that does not answer the attribution to TLE.

What would resolve it. A control film on the same sapphire lot by sputtering or e-beam, prepared and measured in the same way, and a third TLE run; or rewording to the narrower statement.

## 4. Minor and cosmetic points

- A-02 (Unsupported): rastering is said to cure flux instability, with no flux record and no raster parameters.
- A-04 (Unsupported): the lower rate than an earlier TLE report is attributed to heat loss without a thermal estimate; rastering itself, which lowers the peak temperature, is an unmentioned alternative.
- A-05 (Partially Supported): the substrate temperature was not measured; an order-of-magnitude estimate gives a rise of about 10 K (3-50 K for the assumptions) from the hot target.
- B-04 (Partially Supported): "uniformity" of the film is inferred from XRR and a single 500 nm AFM scan; no mapping.
- B-05 (Partially Supported): the Nb(222) assignment rests on position alone and implies an unexplained −2.2% lattice contraction while Nb(110) shows about 0%, as the authors say (p. 7).
- B-08 (Unsupported): the absence of substrate rotation is offered as a cause of the (222) texture; the stated geometry gives only about 5° variation of arrival angle across the substrate.
- B-09 (Cannot Evaluate): the bare-plate scan said to explain the 44.3° peak is not shown.
- B-10 (Partially Supported): "well-defined crystalline textures" overstates mixed [110] and [111] orientations with an unexplained peak.
- C-02 (Partially Supported): the ± 0.05 µΩcm on the resistivity covers thickness only (the paper says so); films A and B differ by 12.6%.
- C-05 (Partially Supported): "only 10 mK below the bulk value" equals the 0.01 K point spacing and is finer than the thermometry shown; bulk values differ by tens of mK between sources.
- C-07 (Partially Supported): a narrow resistive transition shows a narrow Tc range along the current path, not spatial uniformity.
- C-08 (Partially Supported): "low degree of normal-state disorder" is relative; l ≈ 10 nm.
- C-10 (Partially Supported): "reproducible" from two films with Tc differing by 0.19 K, ρ300 by 12.6% and Hc2(0) by 16%.
- C-11 (Partially Supported): µ0Hc2(0) is extrapolated from T/Tc ≥ 0.25 with a fit-only ± 0.2%.
- C-14 (Unsupported): the Tc fall of sample B to 8.78 K is attributed to surface oxidation without a repeat characterisation; by the McMillan expression it corresponds to a sub-nm increase of the normal layer, not a loss of metal thickness.
- D-05 (Partially Supported): "1.5-2.5 times" is right for RRR (1.7-2.6) and wrong for Tc (1.10-1.24), yet is said of both.
- E-02, E-03 (Partially Supported, Unsupported): statements about "compounds" rest on no compound grown here.
- E-05 (Partially Supported): the cited heated Nb film has Tc about 9.7 K, but another heated film in the same figure of Ref. 41 has Tc about 7.7 K.
- Tc, ΔTc and RRR carry no uncertainty; the ΔTc of 29 mK is interpolated between two interior points 9-16 mK apart (C-06). Data are "available on request" only.
- Cosmetic: Ref. 34 is cited as 2025 and Ref. 36 as 2014; the records give 2026 and 2015 (likely online-first against issue years).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- Pinto et al. (Ref. 37) was read in full text: the values the paper takes from it match its Table 1 and its definitions (Tc, RRR). It also shows that sapphire substrates raise Tc and lower disorder, which bears on D-02 [C-001].
- Morohashi et al. (Ref. 30) was read as an abstract: it supports the rate and the RRR of "more than 3" [C-002].
- Glotzer et al. (Ref. 41) supports a Tc near 9.7 K for a heated, amorphous Nb film, and also contains a heated crystalline film at 7.7 K [C-003]. Drimmer et al. (Ref. 31) supports the statement on orientation versus substrate temperature [C-004].
- Not reached: Refs. 36, 33, 35 (comparison series, read from the plots only), Ref. 26 (a thesis behind the earlier rate), Ref. 1 (the bulk Tc), Refs. 16 and 8, and the background sources named in single Minor points (Refs. 2, 21-24, 27, 29, 32, 34, 38-40; records only or books). Statements resting on them are marked as such, and the verification line above is therefore `partial`.

## 7. Methods

See `05_methods.md`. In brief: growth conditions are described in useful detail but without a flux, raster or substrate-temperature record; XRR thickness is sound with a fit-only uncertainty and oxide counted in the thickness; XRD fits and Scherrer sizes reproduce, but the (222) assignment is open; transport numbers reproduce, RRR is geometry-independent, and Tc, ΔTc and RRR lack uncertainties and calibration; Hc2 is a sound measurement with an extrapolation uncertainty understated; two films and film A shown throughout limit replication; the literature comparison lacks a control film.

## 8. What would settle the open questions

1. A control film by sputtering or e-beam on the same sapphire lot, same preparation and thickness method (smallest set resolving I-1), together with a third TLE run.
2. Thermometer calibration, cooling and warming sweeps at a slower rate, and uncertainties on Tc, ΔTc and RRR (C-04, C-05, C-06).
3. A (222) rocking curve, an off-axis scan and the bare-plate XRD scan (B-05, B-09).
4. A rate-monitor trace, raster parameters and a substrate-temperature record (A-02, A-04, A-05).
5. A repeat characterisation of sample B and an ageing record for sample A (C-14).
6. Deposition of the XRR, XRD and R(T) data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Deposition rate of 0.19 Å/s at 533 W with a ≈ 500 µm beam | established |
| B-01: Total film thickness 22.47 nm by XRR | established |
| B-03: RMS roughness 0.23 nm | established (for the scanned region) |
| C-01: Room-temperature resistivity 21.60 µΩcm | established |
| C-03: RRR 5.71 | established |
| C-04: Tc 9.24 K | established |
| C-06: Transition width 29 mK | established (at the resolution of the data) |
| D-02: TLE preserves near-bulk Tc at lower thickness than prior reports | established in part |
| D-03: Properties meet or exceed those of other techniques without substrate heating | established in part |
| E-01: TLE can deposit high-quality superconducting Nb films | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Deposition rate at 533 W | 1 | Supported | none | High |
| A-02 | Rastering cures flux instability | 1 | Unsupported | Minor | Medium |
| A-03 | Rate close to e-beam rate | 1 | Supported | none | Medium |
| A-04 | Lower rate than earlier TLE explained by heat loss | 1 | Unsupported | Minor | Medium |
| A-05 | Substrates not heated | 1 | Partially Supported | Minor | Medium |
| B-01 | Total film thickness by XRR | 1 | Supported | none | Medium |
| B-02 | Thickness uncertainty procedure | 1 | Supported | none | High |
| B-03 | AFM roughness | 1 | Supported | none | Medium |
| B-04 | AFM and XRR show uniformity | 1 | Partially Supported | Minor | Medium |
| B-05 | XRD peak assignment | 1 | Partially Supported | Minor | Medium |
| B-06 | Strains from Bragg's law | 1 | Supported | none | High |
| B-07 | Scherrer domain sizes | 1 | Supported | none | High |
| B-08 | No rotation as cause of (222) texture | 1 | Unsupported | Minor | Medium |
| B-09 | Extra XRD peak from the sample plate | 1 | Cannot Evaluate | Minor | Low |
| B-10 | Well-defined crystalline textures (conclusion) | 1 | Partially Supported | Minor | Medium |
| C-01 | Room-temperature resistivity | 1 | Supported | none | Medium |
| C-02 | Resistivity uncertainty carries thickness only | 1 | Partially Supported | Minor | High |
| C-03 | RRR = 5.71 | 2 | Supported | none | High |
| C-04 | Tc = 9.24 K by the midpoint criterion | 2 | Supported | none | Medium |
| C-05 | 10 mK below bulk | 1 | Partially Supported | Minor | Medium |
| C-06 | Transition width 29 mK | 1 | Supported | none | Medium |
| C-07 | Narrow transition means uniform Tc | 1 | Partially Supported | Minor | Medium |
| C-08 | Low normal-state disorder | 1 | Partially Supported | Minor | Medium |
| C-09 | Sample B transport values | 1 | Supported | none | Medium |
| C-10 | Reproducible properties | 1 | Partially Supported | Minor | Medium |
| C-11 | µ0Hc2(0) from the fit | 1 | Partially Supported | Minor | Medium |
| C-12 | Coherence length 13.0 nm | 1 | Supported | none | High |
| C-13 | Coherence lengths in published range | 1 | Supported | none | Medium |
| C-14 | Aging of sample B by oxidation | 1 | Unsupported | Minor | Medium |
| D-01 | Tc above reported data at comparable thickness | 2 | Supported | none | Medium |
| D-02 | TLE preserves near-bulk Tc at lower thickness | 2 | Partially Supported | Major | Medium |
| D-03 | Meet or exceed films from other techniques | 2 | Partially Supported | Major | Medium |
| D-04 | RRR exceeds Pinto and Morohashi | 2 | Supported | none | Medium |
| D-05 | 1.5-2.5 times for Tc and RRR | 2 | Partially Supported | Minor | High |
| D-06 | Resistivity comparable to conventional films | 1 | Supported | none | Medium |
| D-07 | Transition widths typical of high-quality Nb | 1 | Supported | none | Medium |
| E-01 | TLE can deposit high-quality Nb films | 2 | Supported | none | Medium |
| E-02 | Contribution to consensus on versatility | 1 | Partially Supported | Minor | Medium |
| E-03 | Promising for superconducting refractory compounds | 1 | Unsupported | Minor | Medium |
| E-04 | Novelty: no earlier TLE Nb properties | 1 | Supported | none | Low |
| E-05 | Substrate heating may raise Tc above bulk | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pinto, Rezvani, Perali, Flammia, Milosevic, Fretto, Cassiago, De Leo, Dimensional crossover and incipient quantum size effects in superconducting niob | full_text | confirmed |
| C-002 | Morohashi, Takeda, Tsujimura, Kawanishi, Harada, Maekawa, Nakayama, Noguchi, Characteristics of superconducting Nb layer fabricated using high-vacuum  | abstract | confirmed |
| C-003 | Glotzer, Kim, Falson, Thermally activated epitaxy of NbO, Phys. Rev. Materials 10, 023402 (2026); arXiv:2601.16313 | full_text | confirmed |
| C-004 | Drimmer, Telkamp, Fischer, Rodrigues, Todt, Krizek, Kriegner, Müller, Wegscheider, Chu, The effect of niobium thin film structure on losses in superco | full_text | confirmed |
| C-005 | Zhao, Jin, Li, Deng, Li, Huang, Cui, Zheng, Fabrication of Nb superconducting nanowires by nanoimprint lithography, IEEE Trans. Appl. Supercond. 25 (2 | metadata | unverified |
| C-006 | Sedai, Sapkota, Avery, Perez, Klaes, Loloee, Satchell, Optimization of polycrystalline sputtered niobium thin films: the role of substrate and growth  | metadata | unverified |
| C-007 | Gubin, Il'in, Vitusevich, Siegel, Klein, Dependence of magnetic penetration depth on the thickness of superconducting Nb thin films, Phys. Rev. B 72,  | metadata | unverified |
| C-008 | Waldram, Superconductivity of metals and cuprates, CRC Press (2017) | none | unverified |
| C-009 | Smart, Thermal Laser Epitaxy: From Fundamental Physics to the Growth of Novel Thin Films, PhD thesis, University of Stuttgart (2023) | none | unverified |
| C-010 | Kowsari, Zheng, Monroe, Thobaben, Du, Harrington, Henriksen, Wisbey, Murch, Fabrication and surface treatment of electron-beam evaporated niobium for  | metadata | unverified |
| C-011 | Smart, Mannhart, Braun, Thermal laser evaporation of elements from across the periodic table, J. Laser Appl. 33, 022008 (2021) | metadata | unverified |
| C-012 | Parratt, Surface studies of solids by total reflection of X-rays, Phys. Rev. 95, 359 (1954) | metadata | unverified |
| C-013 | Patterson, The Scherrer formula for X-ray particle size determination, Phys. Rev. 56, 978 (1939) | metadata | unverified |
| C-014 | Smits, Measurement of sheet resistivities with the four-point probe, Bell Syst. Tech. J. 37, 711 (1958) | metadata | unverified |
| C-015 | Werthamer, Helfand, Hohenberg, Temperature and purity dependence of the superconducting critical field Hc2. III. Electron spin and spin-orbit effects, | metadata | unverified |
| C-016 | Glavic, Björck, GenX 3: the latest generation of an established tool, J. Appl. Cryst. 55, 1063 (2022) | metadata | unverified |
| C-017 | Wagner, High temperature epitaxial growth and structure of Nb films on α-Al2O3 (0001), J. Mater. Res. 13, 693 (1998) | metadata | unverified |
| C-018 | Lide (ed.), CRC Handbook of Chemistry and Physics, 84th edition, CRC Press (2003) | none | unverified |
| C-019 | Dobrovolskiy, Huth, Crossover from dirty to clean superconducting limit in dc magnetron-sputtered thin Nb films, Thin Solid Films 520, 5985 (2012) | metadata | unverified |
| C-020 | Karki et al., Physical properties of the noncentrosymmetric superconductor Nb0.18Re0.82, Phys. Rev. B 83, 144525 (2011) | metadata | unverified |
| C-021 | Tinkham, Introduction to Superconductivity, 2nd ed., McGraw-Hill (1996) | none | unverified |
| C-022 | Fujioka, Pulsed laser deposition (PLD), in Handbook of Crystal Growth, Elsevier, pp. 365-397 (2015) | metadata | unverified |
| C-023 | Majer et al., α-Ta films on c-plane sapphire with enhanced microstructure, APL Mater. 12 (2024) | metadata | unverified |
| C-024 | Kim, Mannhart, Braun, Epitaxial film growth by thermal laser evaporation, J. Vac. Sci. Technol. A 39 (2021) | metadata | unverified |
| C-025 | Kim et al., Nitride thin films grown by thermal laser epitaxy, APL Mater. 13, 011125 (2025) | metadata | unverified |
| C-026 | Hyatt et al., Growth and interface engineering of superconducting TiN on sapphire by thermal-laser epitaxy, arXiv:2609.31721 (2026) | metadata | unverified |
| C-027 | Chattaraj, Nanayakkara, Anbalagan, Tong, Kisslinger, Walter, Brower-Thomas, Liu, Preventing native oxide formation in niobium thin films through plati | metadata | unverified |

## Appendix C: Limits of this review

- Not reached: the comparison series of Refs. 33, 35 and 36 (read from the paper's plots only); the thesis of Ref. 26; the bulk-Tc textbook (Ref. 1); Refs. 8 and 16 (record only); and Refs. 2, 21-24, 27, 29, 32, 34 and 38-40 (records or books, named in single Minor points). Ref. 30 was read as an abstract only, and Ref. 41 and Ref. 31 in their arXiv versions.
- The paper has no supplementary material. Raw data are available only on request, so no figure could be re-fitted; values were read off enlarged figure panels, with the reading uncertainty stated in each block.
- The estimates of substrate heating (A-05), thickness uniformity (B-04) and thermal lag (C-06) rest on assumptions stated in the blocks (the target temperature and emissivity, a point source on axis, an unmeasured thermal time constant); they are order-of-magnitude checks, not measurements.
- The check on novelty (E-04) was a limited search of arXiv, not a survey.
- The benchmark sources for the ad hoc checklist items (C-012 to C-015) were checked as records only and are unverified judgement.
- Phase 7 was done by a separate sub-agent; see `07_verification.md`.
