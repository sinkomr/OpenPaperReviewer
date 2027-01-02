# Review of "Unveiling the Semiconducting Nature in [Fe,Co,Ni,Cu]-Triphenylenehexathiol Metal-Organic Frameworks"

| | |
|---|---|
| Paper | arXiv:2612.08795v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available.

## 1. Summary

The paper measures films of four metal triphenylenehexathiolates (Fe, Co, Ni, Cu) and computes band structures, and concludes that all are semiconductors, that mixed valence explains this, and that the results reconcile conflicting literature. What stands: all four films conduct by a thermally activated process near room temperature (apparent activation energies about 0.18–0.35 eV) and all show a positive, short-lived THz photoconductivity with the spectral shape of localised carriers. What does not: the calculations give metals for the 2+ state that the paper's own XPS assigns to Co, Ni and Cu, VB-XPS and DFT disagree for Ni, and the mixed-valence explanation was computed for Fe only. The most important reason the headline fails is that mismatch between the modelled and the measured materials (I-1).

**In plain language.** The films behave in the electrical and laser experiments like weak semiconductors. The computer models meant to explain why predict metals for three of the four, as the paper describes them. So the question of why these materials behave as they do, and why other studies disagree, is still open.

## 2. What the paper establishes

- Fe films have nanometre-scale hexagonal domains (A-03); Ni and Cu films are poorly ordered (A-04).
- Conduction is thermally activated in all four (C-03, C-04, C-06, in approximate form), with room-temperature conductivities of order 0.02–2 S/m (C-01).
- All four give a sub-picosecond positive THz photoconductivity (D-01) with a localised free-carrier-like spectrum (D-08, D-11). The time traces look alike (D-07).
- Within the chosen models, the 2+ frameworks are metals through out-of-plane bands (F-01), Fe3+, Co3+ and Cu+ are gapped (F-03), Ni3+ is not (F-05), and one ordered Fe2+/3+ model has a 0.23 eV gap (F-09).
- Ni's valence-band spectrum is correctly described as ambiguous (B-02).
- Methods done well: capping and inert storage, variable-temperature transport on all four, complex THz spectra shown with fits, and open reporting of the Ni disagreement and of the chance that disorder causes the gap (p. 10).

## 3. Main problems

### 3.1 Critical

#### I-1: The four methods do not agree, and the calculations contradict the claimed semiconducting behaviour (E-04)

The abstract says THz, electrical, XPS and DFT "consistently" identify semiconducting behaviour in all samples. p. 11 and Fig. 4 give metals for every 2+ framework and for Ni3+. p. 5 assigns Co, Ni and Cu to 2+. p. 14 states that for Ni, VB-XPS and simulations contradict transport and OPTP, but the abstract does not carry this exception. The in-plane gaps of some 2+ models (p. 11) do not help Ni, which is metallic in both computed states. Resolution: a model of the measured compositions that gives a gap, or an abstract that states the disagreement.

#### I-2: The claimed reconciliation of the literature is not shown (G-01)

The proposed mechanism, mixed valence, was computed only for Fe, and the other three films are reported as single-valent. No sample was made to switch between metal and semiconductor, and no conflicting report on these materials is analysed. The two direct metallic reports for Co and Fe THT films have since been retracted [C-013; C-014, record only], which changes what there is to reconcile; the paper mentions neither. The Conclusions' narrower point, that oxidation state can open a gap in the models, is a hypothesis about one source of disagreement, not a reconciliation. Resolution: controlled valence and microstructure series for one metal, or a reanalysis of named conflicting data.

### 3.2 Major

#### I-3: A band gap is inferred, not measured (E-01, B-01, D-03)

Activation and positive Δσ are compatible with a gap but also with hopping or barriers between domains (the fits themselves show strong localisation). VB-XPS, at 0.6 eV resolution and referenced to C 1s with no Fermi edge, cannot resolve a gap of a few tenths of eV. The paper notes that disorder may cause the gap but does not test it, and measures no optical edge. Positive Δσ is typical of semiconductors, but the two cited sources that were opened [C-010; C-011, abstracts] do not show that it requires a gap; [24] and [25] were not opened [C-016; C-017]. Resolution: absorption edges, UPS with a Fermi reference, a pump photon energy series.

#### I-4: The valence assignments are weaker than used (A-06, A-07)

Cu 2p in Fig. 1c has no shake-up satellites, the usual mark of Cu(II) [C-009, abstract, for Cu(II); C-022 for their absence in Cu(I)]. The 2p3/2 position near 934.2 eV leans the other way (Cu(I) in Cu2O is at 932.7 eV [C-022]), so the state is open rather than shown to be 1+. If Cu is mainly 1+, the paper's own Cu+ model is gapped and the picture for Cu changes. The Fe(III):Fe(II) ratio of 70:30 comes from uncapped films, while p. 5 says air oxidises the Fe–S bond; "as-prepared" is not shown. Resolution: Cu LMM or K-edge; Mössbauer or air-free XPS.

#### I-5: Band-like transport is not demonstrated (E-03, F-10)

No temperature-dependent mobility or Hall data exist for these films, and the fitted c ≈ −1 means strongly localised carriers. The computed support is partial: against Fe3+, the mixed model's conduction band is wider in plane (about 0.06 eV against under 0.01) but narrower along Γ–A (about 0.02 against 0.3), and the top valence band is not wider. No effective masses are given. Resolution: T-dependent THz; effective-mass tensors.

#### I-6: The mixed-valence explanation is extended beyond Fe without support (F-11, G-02)

Only Fe was modelled as mixed, and only Fe was seen as mixed. In the measurements Fe (1.9 S/m, Ea 200 meV) is not clearly better than Co assigned 2+ (1.6 S/m, 179 meV). The cited MOF study on mixed valence [C-006] singles out iron. Resolution: an oxidation-ratio series for one metal; mixed models for the others.

## 4. Minor and cosmetic points

- Table 1 plasma frequencies are about 2500–3200 times too large for the plotted fits and Eq. 1; needed values are about 5–7×10^12 rad/s (D-10).
- Pump fluence is given as 68 mJ/cm2 (p. 8) and 274 µJ/mm2 = 27 mJ/cm2 (p. 16) (D-05).
- 2Ea = 0.36–0.70 eV is near to mid infrared, not far infrared (E-02).
- Δσ carries the ±40–60 % thickness uncertainty (D-04); σ has no uncertainty (C-01); activation-energy errors are statistical only (C-04); Arrhenius form is approximate, narrow for Cu (C-03).
- Δσ is proportional to mobility as well as absorption and yield (D-06).
- c sits at the model bound with poor fits for Cu and Fe (D-09); the long-lived component is weak (D-02).
- Ref. [31] is about quantum algorithms, not half-metals (F-08).
- "Most 2D c-MOFs are intrinsically metallic" is stronger than [15, 16] support (G-04). [12] is a computational study; [27] would document the disparity better (G-03).
- "In-plane narrow-gap semiconductors" does not hold for Ni2+ in Fig. 4 (F-02); several valence bands are dispersive despite "large effective masses" (F-04).
- Na+ is assumed, not measured (A-08); stacking is not fixed by the powder data (A-09); Co and Ni valence lack fits (A-05); Na+ and charge change together in the models (F-06).
- Not evaluable: two-year stability (A-01), IR/Raman (A-02), synthesis recipe (A-10), literature range of σ (C-02), Ea–gap link and τ in [7, 19] (C-05, D-12), half-metallic Ni3+ (F-07).

## 6. References

All 40 references resolve to records matching first author and year. [31] does not support its sentence. [15] supports its use in part, [16] supports it, [14] supports the mixed-valence hypothesis for iron-based MOFs, [19] supports a narrow gap near 0.45 eV in a related Fe material. [7], [6] and [18] could be read only as abstracts, which do not settle the specific points. Two retracted reports on metallic Co and Fe THT films [C-020; C-021] are not cited.

## 7. Methods

Sound: inert handling, temperature-dependent transport for all four, full complex THz spectra. Gaps: phase identification for Ni, Cu and the extra Fe reflections; XPS on differently exposed films without Fermi reference; no transport methods paragraph or replicate count; THz fluence, thickness and blank; DFT compositions not matched to experiment; SI and data not reachable.

## 8. What would settle the open questions

The first three form the smallest set for the Critical findings.

1. Cu LMM or K-edge and air-free valence determination for all four films.
2. DFT (or DFT+disorder) for the measured compositions, with in-plane and out-of-plane gaps and masses.
3. One metal made with controlled valence ratio and crystallinity, measured for σ(T).
4. Optical absorption edges and UPS referenced to a metal Fermi edge.
5. THz fluence, photon-energy and temperature series, with substrate and polystyrene blanks.
6. Corrected Table 1 and fluence; SI; replicate films with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: all samples are semiconductors | established in part |
| E-03: band-like charge transport in every sample | established in part |
| E-04: DFT and other methods consistently find semiconductors | contradicted |
| F-01: 2+ frameworks are metals (computed) | established |
| F-09: Fe2+/3+ model has a 0.22 eV gap | established |
| F-10: mixed valence gives more dispersive bands | established in part |
| F-11: most M-THT can be narrow-gap with mixed valence | established in part |
| G-01: reconciles the literature | not established |
| G-02: mixed valence enhances properties | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No ageing data are shown | 2 | Cannot Evaluate | Minor | High |
| A-02 | The spectra are in an SI that was not supplied | 1 | Cannot Evaluate | Minor | High |
| A-03 | Lattice fringes in domains of tens of nm are visible | 1 | Supported | none | High |
| A-04 | Ni and Cu patterns are broad humps | 1 | Supported | none | High |
| A-05 | Ni and Co spectra fit a 2+ state loosely; no fits, references or uncertainty | 2 | Partially Supported | Minor | Medium |
| A-06 | Cu 2p shows no shake-up satellites, the usual mark of Cu(II) | 2 | Unsupported | Major | Medium |
| A-07 | Mixed Fe valence is seen at the surface of uncapped films; that it is as-prepared, and 70:30, is not shown | 2 | Partially Supported | Major | High |
| A-08 | No sodium measurement is reported | 2 | Unsupported | Minor | High |
| A-09 | The stacking is a DFT result; the powder data cannot fix it | 2 | Partially Supported | Minor | Medium |
| A-10 | The cited paper is about Cu benzenehexathiolate; the recipe is in the missing SI | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Weight near EF is low, but a gap of a few tenths of eV is below what this measurement resolves | 2 | Partially Supported | Major | Medium |
| B-02 | Ni shows clear weight at EF and the wording is hedged | 1 | Supported | none | High |
| C-01 | Values agree with Fig. 2 and 1/d scaling but lack uncertainty and geometry | 1 | Partially Supported | Minor | High |
| C-02 | Only the abstract of [6] was open; it gives no values | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | Activated in all four, but the Arrhenius form is approximate and barely tested for Cu | 1 | Partially Supported | Minor | High |
| C-04 | Values reproduce from the plot; the quoted errors are fit statistics only | 2 | Partially Supported | Minor | High |
| C-05 | Abstracts confirm a semiconducting Fe MOF with gap about 0.45 eV, not the Ea link | 2 | Cannot Evaluate | Minor | Medium |
| C-06 | Stated as consistency only | 1 | Supported | none | High |
| D-01 | Visible in all four traces | 1 | Supported | none | High |
| D-02 | A small positive offset is visible in noisy traces; it is not a unique mark of a gap | 2 | Partially Supported | Minor | Medium |
| D-03 | Positive Δσ fits semiconductors but does not by itself exclude a disordered or gapless conductor | 2 | Partially Supported | Major | Medium |
| D-04 | Matches the plot; absolute scale carries the ±40–60 % thickness uncertainty and an assumed excitation depth | 2 | Partially Supported | Minor | High |
| D-05 | Methods give 260 µJ on a 1.1 mm spot, 274 µJ/mm2 (27 mJ/cm2), not 68 | 1 | Contradicted | Minor | High |
| D-06 | Carrier mobility is omitted, and the paper's own scattering times differ twofold | 1 | Contradicted | Minor | High |
| D-07 | Time traces are alike within noise; the wording is tentative | 1 | Supported | none | Medium |
| D-08 | Re Δσ rising from near zero and negative low-frequency Im Δσ indicate localised carriers | 2 | Supported | none | Medium |
| D-09 | c sits at the model boundary in fits that miss the data by several S/m | 2 | Partially Supported | Minor | High |
| D-10 | Tabulated plasma frequencies are about 2500–3200 times too large for the plotted fits | 1 | Contradicted | Minor | High |
| D-11 | Follows from c ≈ −1 for the photoexcited carriers | 2 | Supported | none | Medium |
| D-12 | The abstract of [7] gives no scattering time and the full text was not reachable | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Activated transport and positive photoconductivity are shown; a band gap in all four is not | 2 | Partially Supported | Major | Medium |
| E-02 | 2Ea is 0.36–0.70 eV (1.8–3.5 µm), in the near to mid infrared | 1 | Contradicted | Minor | High |
| E-03 | Localised photocarriers respond at THz frequencies; band-like transport is not demonstrated | 2 | Partially Supported | Major | Medium |
| E-04 | The paper's DFT finds metals for the 2+ states it measures in Co, Ni, Cu, and VB-XPS and DFT disagree for Ni | 2 | Contradicted | Critical | High |
| F-01 | Bands of all four 2+ models cross EF, strongly along Γ–A | 2 | Supported | none | Medium |
| F-02 | Ni2+ bands cross EF in plane; Fe2+, Co2+ and Cu2+ show small in-plane separations, so the description fails for Ni | 2 | Partially Supported | Minor | Medium |
| F-03 | Plotted gaps agree with the quoted values | 2 | Supported | none | High |
| F-04 | Conduction bands are flat; several valence bands disperse by about 1 eV out of plane | 1 | Partially Supported | Minor | Medium |
| F-05 | Ni3+ is metallic like Ni2+ | 1 | Supported | none | High |
| F-06 | Na+ and the electron count change together, so the structural cause is not isolated | 2 | Partially Supported | Minor | Medium |
| F-07 | Figure S10 was not supplied | 2 | Cannot Evaluate | Minor | High |
| F-08 | [31] is about quantum algorithms on qubits, not half-metals | 1 | Unsupported | Minor | High |
| F-09 | The plotted gap is about 0.23 eV | 2 | Supported | none | Medium |
| F-10 | Only the in-plane conduction band is clearly more dispersive than in Fe3+; out of plane it is less | 2 | Partially Supported | Major | Medium |
| F-11 | Only Fe was modelled in a mixed state, and XPS reports no mixed valence in the other three | 2 | Partially Supported | Major | High |
| G-01 | No reported metallic sample is reproduced or explained, and the proposed mechanism does not apply to three of the four metals as measured | 3 | Unsupported | Critical | Medium |
| G-02 | A smaller computed gap than Fe3+ is shown; measured enhancement is not | 2 | Partially Supported | Major | Medium |
| G-03 | The disparity is real in the literature, though [12] itself is a computational study | 1 | Supported | none | Medium |
| G-04 | [16] says most reported semiconducting 2D c-MOFs are gapless; [15] says computed metallicity has only circumstantial experimental support | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen, Dou, Yang et al., Continuous Electrical Conductivity Variation in M3(Hexaiminotriphenylene)2 (M = Co, Ni, Cu) MOF Alloys, J. Am. Chem. Soc. 142, 12367 (2020) | abstract | confirmed |
| C-002 | Dong, Han, Arora et al., High-mobility band-like charge transport in a semiconducting two-dimensional metal-organic framework, Nat. Mater. 17, 1027 (2018) | abstract | confirmed |
| C-003 | Arora, Dong, Venanzi et al., Demonstration of a Broadband Photodetector Based on a Two-Dimensional Metal-Organic Framework, Adv. Mater. 32, 1907063 (2020) | abstract | confirmed |
| C-004 | Chen, Dai, Zeng, Metal-organic Kagome lattices M3(2,3,6,7,10,11-hexaiminotriphenylene)2 (M = Ni and Cu): from semiconducting to metallic by metal substitution, Phys. Chem. Chem. Phys. 17, 5954 (2015) | abstract | confirmed |
| C-005 | Skorupskii, Le, Cordova et al., Porous lanthanide metal-organic frameworks with metallic conductivity, Proc. Natl. Acad. Sci. 119, e2205127119 (2022) | full_text | confirmed |
| C-006 | Sun, Hendon, Park et al., Is iron unique in promoting electrical conductivity in MOFs?, Chem. Sci. 8, 4450 (2017) | full_text | confirmed |
| C-007 | Foster, Sohlberg, Allendorf, Talin, Unraveling the Semiconducting/Metallic Discrepancy in Ni3(HITP)2, J. Phys. Chem. Lett. 9, 481 (2018) | full_text | confirmed |
| C-008 | Huang, Zhang, Liu et al., Superconductivity in a Copper(II)-Based Coordination Polymer with Perfect Kagome Structure, Angew. Chem. 130, 152 (2018) | abstract | confirmed |
| C-009 | Biesinger, Advanced analysis of copper X-ray photoelectron spectra, Surf. Interface Anal. 49, 1325 (2017) | abstract | confirmed |
| C-010 | Alberding, Kushto, Lane, Heilweil, Reduced photoconductivity observed by time-resolved terahertz spectroscopy in metal nanofilms with and without adhesion layers, Appl. Phys. Lett. 108, 223104 (2016) | abstract | confirmed |
| C-011 | Kar, Mohapatra, Sood, Tunable terahertz photoconductivity of hydrogen functionalized graphene using optical pump-terahertz probe spectroscopy, Nanoscale 10, 14321 (2018) | abstract | confirmed |
| C-012 | Siwach, Lacroix, Filtering states with total spin on a quantum computer, Phys. Rev. A 104, 062435 (2021) | full_text | confirmed |
| C-013 | Clough, Skelton, Downes et al., Retraction of 'Metallic Conductivity in a Two-Dimensional Cobalt Dithiolene Metal-Organic Framework', J. Am. Chem. Soc. 147, 13082 (2025) | abstract | corrected |
| C-014 | Clough, Orchanian, Skelton et al., Retraction of 'Room Temperature Metallic Conductivity in a Metal-Organic Framework Induced by Oxidation', J. Am. Chem. Soc. 147, 14030 (2025) | metadata | unverified |
| C-015 | Sporrer, Zhou, Wang et al., Near IR Bandgap Semiconducting 2D Conjugated Metal-Organic Framework with Rhombic Lattice and High Mobility, Angew. Chem. Int. Ed. 62, e202300186 (2023) | full_text | confirmed |
| C-016 | Cinquanta, Pogna, Gatto et al., Charge carrier dynamics in 2D materials probed by ultrafast THz spectroscopy, Adv. Phys. X 8, 2120416 (2023) | metadata | unverified |
| C-017 | Kar, Lake, Adeyemo et al., The physics of terahertz negative photoconductivity in low-dimensional materials, Mater. Today Phys. 23, 100631 (2022) | metadata | unverified |
| C-018 | Xie, Sun, Wan et al., Tunable Mixed-Valence Doping toward Record Electrical Conductivity in a Three-Dimensional Metal-Organic Framework, J. Am. Chem. Soc. 140, 7411 (2018) | metadata | unverified |
| C-019 | Skorupskii, Trump, Kasel et al., Efficient and tunable one-dimensional charge transport in layered lanthanide metal-organic frameworks, Nat. Chem. 12, 131 (2020) | metadata | unverified |
| C-020 | Clough, Skelton, Downes et al., Metallic Conductivity in a Two-Dimensional Cobalt Dithiolene Metal-Organic Framework, J. Am. Chem. Soc. 139, 10863 (2017) | abstract | confirmed |
| C-021 | Clough, Orchanian, Skelton et al., Room Temperature Metallic Conductivity in a Metal-Organic Framework Induced by Oxidation, J. Am. Chem. Soc. (2019) | abstract | confirmed |
| C-022 | Bhattacharya, Khalil, Khalid et al., Revealing Structure-Property Coupling During Thermal Conversion of Metal-Organic Frameworks, Small 22, e74631 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material: synthesis, IR/Raman, I–V curves, spin table, Figs. S3, S9, S10.
- Data deposits unreachable (network policy).
- [7], [19], [6], [12], [18] and Biesinger read as abstracts only; several repositories holding open copies of [19] were blocked. [22] and [23] were read as abstracts only. [24], [25], [28] and [33] were not opened [C-016 to C-019], and no verdict rests on them. [14], [16], [31] and [27] were read as preprints or repository manuscripts.
- The Fe retraction (C-014) was confirmed from records only.
- Plot values were read by eye from the embedded images.
- The Cu(I) reference point [C-022] is a copper oxide study, not a sulfur-coordinated MOF.
