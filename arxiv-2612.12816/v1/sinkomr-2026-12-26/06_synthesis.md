# Review of "Defect-Activated Strong Reverse Saturable Absorption in Nd3+ Doped ZnO-rGO: Role of Defect States and Excited State Absorption Processes"

| | |
|---|---|
| Paper | arXiv:2612.12816v1 |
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

The paper reports continuous-wave (CW) 650 nm open-aperture Z-scans of aqueous dispersions of ZnO, ZnO-rGO and four Nd-doped ZnO-rGO composites, and attributes the response to defect-assisted excited-state absorption (ESA), supported by structural characterization and DFT. The measured curves show a real contrast: ZnO is flat, ZnO-rGO dips to about half transmission, and the composites with 0.2 and 0.4 % nominal Nd dip further. The numbers derived from those curves do not hold up: the Table 2 parameters, put into the paper's own Eq. (11), give transmission peaks or negative transmittance where Fig. 13 shows dips. The ESA and charge-transfer mechanism is not tested by any measurement that separates it from thermal lensing or scattering, and the DFT panels conflict with one another. The most important reason for caution is that neither the fitted coefficients nor the mechanism can be taken from this version.

**In plain language.** The researchers shone a red laser through liquids containing tiny particles and saw that some let much less light through when the light was concentrated. That effect is visible in their graphs, and adding a little neodymium made it stronger. The numbers they calculated from the graphs do not match the graphs, and their explanation of why it happens has not been tested.

## 2. What the paper establishes

- Pure ZnO dispersions show no measurable nonlinear transmission at these intensities (D-01), which also serves as a null for the optics.
- At matched linear transmittance, the 0.2 and 0.4 % Nd composites transmit about 0.4 to 0.65 times as much at focus as ZnO-rGO at all four intensities (D-14); the 0.4 % sample dips deepest at 20 kW/cm2 and has the lowest limiting threshold in Fig. 16 (F-01).
- The B curves are close to symmetric without side peaks (D-09); samples C and D change from a peak to a dip as intensity rises (D-12).
- Instantaneous two-photon absorption cannot produce dips of this size at kW/cm2 intensities (E-01).
- The micrographs show a change of morphology between ZnO and the composites (B-06).

Matching the linear transmittance of the dispersions and including a ZnO scan are sound design choices.

## 3. Main problems

### 3.1 Critical

#### I-1: The ESA and charge-transfer mechanism is not tested (E-02, E-03)

Only CW open-aperture scans at four intensities exist. There is no time-resolved, closed-aperture, scattering or carbon-only measurement, no excited-state lifetime or cross-section, and no temperature estimate. The dip depths of ZnO-rGO, A and B barely change while intensity rises 7.6-fold, and the half-width of B shrinks from about 4.5 mm to about 2 mm between 9.21 and 20 kW/cm2 although the Rayleigh range is fixed at 2.57 mm (read from Fig. 13c, about ±0.5 mm). Thermal and collection effects under CW illumination are a known alternative [C-002, C-003]; the data do not exclude them, and this review does not show that they are the cause. No rGO-only dispersion was scanned. Resolution: chopped-beam time traces, pulsed and closed-aperture scans, scattered-light detection, and component controls.

#### I-2: The claimed structure-defect-nonlinearity relationship and the Nd-induced DFT states are not shown (E-04, E-07)

Fig. 14e has no bands from about -1.0 to 0.05 eV, and Fig. 14f shows Nd d states near zero from -2 to 0 eV, but Fig. 14h shows Nd d states at 1-3 states/eV across that window. No Nd 4f states appear, although a GGA+U study of Nd in ZnO found the gap states to be mainly 4f [C-004]. The calculation gives no absorption cross-section or excited-state transition, and no measured defect quantity is related quantitatively to the nonlinear response. Resolution: one consistent spin-polarized calculation with stated Nd content and U, and a characterized defect series.

### 3.2 Major

#### I-3: Table 2 does not reproduce the plotted fits (D-04, D-06, D-08, D-10, D-11)

At focus, Eq. (11) with L = 0.1 cm and 70 % linear transmittance gives T = (1 - 0.357 Is/(Is+I0) - 0.1 beta I0)/0.643.

| Sample, I0 (kW/cm2) | T from Table 2 | T in Fig. 13 |
|---|---|---|
| ZnO-rGO, 20 | 1.16 | 0.50 |
| A, 20 | -1.23 | 0.245 |
| B, 20 | -1.26 | 0.19 |
| C, 2.63 | 1.56 | 1.17 |

(calculation; figure values read with about ±0.02). Table 2 also puts A above B at 2.63 and 9.21 kW/cm2 and within error of B at 20; gives a ZnO-rGO coefficient that does not rise monotonically; and implies B/ZnO-rGO ratios of 18 to 49, against the abstract's "nearly an order of magnitude". The raw dips support B being stronger than ZnO-rGO, by a factor near 2.4 in -ln T at 20 kW/cm2 (indicative only). Resolution: raw data, the coded fit function and a refit with a valid open-aperture expression [C-001].

#### I-4: Nd incorporation, defects and interfacial coupling are stated more firmly than measured (A-01, A-02, A-03, B-13, B-09, E-08)

No Nd content is measured. Lattice constants change by less than 0.4 % and the Table 1 cell volume falls. EDX cannot resolve Nd M from Zn L. One D/G ratio is quoted without a comparison set. The Raman shifts given for the interface are exchanged or mislabelled, and no defect-state distribution is measured. Resolution: ICP-OES, Rietveld refinement, peak-fit tables, and defect spectroscopy.

#### I-5: Phase identification and lattice expansion contradict the paper's own data (B-01, B-02, B-05)

Fig. 4a shows extra reflections in Nd-ZnO, and a 44.6° peak in all four Nd composites that ZnO-GO, with the same GO loading, lacks; it is assigned to graphitic carbon. The cell volume does not expand with Nd content. Resolution: index all reflections and correct the lattice statement.

#### I-6: The ZnO-rGO response is measured as transmission, not yet as absorption (D-05)

Valleys to 0.50-0.60 are clear; "strong reverse saturable absorption" needs the scattering and thermal controls of I-1.

#### I-7: The DFT and band-gap comparison is weaker than "excellent agreement" (C-01, E-05)

The Tauc plots are not supplied and samples B-D show no edge in Fig. 11. The computed Nd effect is 0.11 eV (1.21 to 1.10 eV) against several tenths of an eV reported. Resolution: show the plots and compare like compositions.

#### I-8: Limiting thresholds, benchmarks and device claims (F-02, F-03, F-04, F-05)

Table 2 gives a threshold of 4.44 ± 0.02 kW/cm2 for B; Fig. 16, whose intensity axis is neither linear nor logarithmic, crosses one half between about 5 and 9 kW/cm2. At 2.63 kW/cm2 Fig. 13 already shows about 0.30 at focus for A and B, where Fig. 16 shows more than 0.6 (B) and about 1.0 (A); the paper does not say which scans Fig. 16 was built from, so this is a conflict only if the absorption depends on local intensity alone. No benchmark limiter is named. No pulsed or time-resolved data support saturable-absorber use in Q-switched or mode-locked lasers. The "effective strategy" conclusion holds only as an observed improvement in this set of dispersions.

## 4. Minor and cosmetic points

- A-04: 0.05 g GO on 10 g Zn nitrate hexahydrate is about 1.8 % of the ZnO yield, not 0.5 %.
- A-05: Plausible from the route, but no spectrum of the starting GO shows how much oxygen was removed.
- B-03: Only B and C sit a few hundredths of a degree low; D coincides with the reference, with no uncertainty.
- B-04: Table 1 crystallite size goes 17, 16, 25, 27 nm with rising Nd content; the text says it falls. B is still the smallest.
- B-07: No size distributions are shown and TEM images are given only for B and C.
- B-08: 0.261 nm is the (002) spacing c/2; (100) from Table 1 is 0.282 nm.
- B-10: A projection image cannot place particles between layers; the caption says they are on top.
- B-11: The Nd 3d components are fitted shoulders under O KLL, not clearly separate peaks.
- B-12: In Fig. 9 the lowest-doped sample A has the weakest Zn-O features and D a strong band.
- B-14: With the text's own values E1(LO) goes from 576 to 437 cm-1, which is not a blue shift.
- B-15: The Fig. 5 databars read 10.00 kV (a) and 2.00 kV (b-d), not 15 kV.
- C-02: No data test an exchange mechanism, and no Nd nanoparticle is observed.
- D-02: The Nd-ZnO features are a few percent, comparable to the point scatter and baseline slope, with no parameters reported.
- D-03: Fixing linear transmittance does not limit or measure nonlinear scattering.
- D-07: About 19 % is the remaining transmittance at focus; the depth of B's dip is about 81 %.
- D-13: Only C and D change sign; A and B do not.
- E-06: Nd 3d core-level spectra say nothing about Nd 5d states near the Fermi level.
- Sec. 3.6.1 writes "L >> z0" where the thin-sample condition is the reverse; Sec. 3.7 cites "Table 1" for Table 2 values; ref 41 (Perdew-Zunger) is cited for VASP; "dopped" appears in several captions.

## 6. References

Opened: ref 66 supports its use in part; ref 16 (a photon-condensate experiment) does not support the general statement it is cited for, on which no registered claim rests. Read as abstracts only: ref 6 supports its use; ref 15 (Er-doped ZnO, pulsed) and refs 77 and 84 (other systems) support it in part at most; the abstracts of refs 40, 47, 48 and 87 do not settle what they are cited for. No verdict rests on any of them. DOI records of the references checked matched; no correction or retraction notices were reported.

## 7. Methods

Sound: matched linear transmittance, a ZnO null scan, thin-sample geometry (z0 = 2.57 mm against 1 mm path), and several complementary characterization techniques. Gaps: an invalid first-order fitting expression inconsistent with the plots; no thermal, scattering or component controls; no replicates; Nd content unmeasured; inconsistent DFT panels; supplement absent; data only on request. The FE-SEM databars read 10 and 2 kV while the methods give 15 kV.

## 8. What would settle the open questions

The first three would resolve the Critical findings.

1. Time-resolved (chopped) CW and pulsed Z-scans, closed-aperture and scattered-light measurements, with rGO-only and undoped controls.
2. One consistent DFT calculation (stated Nd fraction, spin, 4f and U) with optical transitions at 1.91 eV.
3. A defect series with measured Nd content (ICP-OES) and defect spectroscopy, correlated with nonlinear parameters.
4. Raw z-T data, the fit code and a corrected Table 2.
5. Replicate preparations of A, B and ZnO-rGO.
6. Tauc plots, a corrected Fig. 16 axis, and a matched-condition limiter comparison.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Nd in the ZnO lattice | established in part |
| A-02: ZnO-rGO interaction | established in part |
| A-03: Defect generation | established in part |
| C-01: Band gaps | not established |
| D-01: ZnO null | established |
| D-05: ZnO-rGO RSA | established in part |
| D-10: B is highest | established in part |
| D-11: Tenfold enhancement | established in part |
| D-14: Nd strengthens response | established |
| E-02: ESA, FCA, thermal mechanism | not established |
| E-03: Charge transfer and ESA | not established |
| E-04: Nd states near EF | not established |
| E-05: DFT agreement with gaps | established in part |
| E-07: Structure-nonlinearity link | not established |
| F-05: Effective strategy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nd in the ZnO lattice | 2 | Partially Supported | Major | Medium |
| A-02 | ZnO-rGO interaction | 2 | Partially Supported | Major | Medium |
| A-03 | Defect generation | 2 | Partially Supported | Major | Medium |
| A-04 | GO loading | 1 | Contradicted | Minor | High |
| A-05 | GO reduction | 1 | Partially Supported | Minor | Medium |
| B-01 | No secondary phases | 2 | Contradicted | Major | High |
| B-02 | 44.5° peak as carbon | 2 | Contradicted | Major | Medium |
| B-03 | Peak shift | 1 | Partially Supported | Minor | Medium |
| B-04 | Size and doping | 2 | Contradicted | Minor | High |
| B-05 | Lattice expansion | 2 | Contradicted | Major | High |
| B-06 | Morphology | 1 | Supported |  | Medium |
| B-07 | TEM sizes | 1 | Unsupported | Minor | High |
| B-08 | (100) spacing | 1 | Contradicted | Minor | High |
| B-09 | EDX Nd ratio | 1 | Unsupported | Major | High |
| B-10 | Particles between layers | 1 | Unsupported | Minor | Medium |
| B-11 | Nd 3d peaks | 1 | Partially Supported | Minor | Medium |
| B-12 | FTIR trend | 1 | Contradicted | Minor | High |
| B-13 | D/G ratio | 2 | Unsupported | Major | High |
| B-14 | Raman shifts | 1 | Contradicted | Minor | High |
| B-15 | SEM settings | 1 | Contradicted | Minor | High |
| C-01 | Band gaps | 2 | Cannot Evaluate | Major | High |
| C-02 | Exchange mechanism | 2 | Unsupported | Minor | Medium |
| D-01 | ZnO null | 2 | Supported |  | High |
| D-02 | Nd-ZnO SA and RSA | 2 | Unsupported | Minor | Medium |
| D-03 | Scattering control | 1 | Unsupported | Minor | High |
| D-04 | Table 2 fit parameters | 2 | Contradicted | Major | High |
| D-05 | ZnO-rGO RSA | 2 | Partially Supported | Major | Medium |
| D-06 | ZnO-rGO intensity trend | 2 | Contradicted | Major | High |
| D-07 | Modulation depth | 1 | Contradicted | Minor | High |
| D-08 | Sample A response | 2 | Partially Supported | Major | Medium |
| D-09 | Sample B shape | 1 | Supported |  | High |
| D-10 | B is highest | 2 | Partially Supported | Major | High |
| D-11 | Tenfold enhancement | 2 | Partially Supported | Major | High |
| D-12 | SA to RSA in C, D | 2 | Supported |  | Medium |
| D-13 | Transitions across the series | 2 | Partially Supported | Minor | High |
| D-14 | Nd strengthens response | 2 | Supported |  | Medium |
| E-01 | Not instantaneous TPA | 2 | Supported |  | High |
| E-02 | ESA, FCA, thermal mechanism | 2 | Unsupported | Critical | High |
| E-03 | Charge transfer and ESA | 2 | Unsupported | Critical | High |
| E-04 | Nd states near EF | 2 | Unsupported | Critical | Medium |
| E-05 | DFT agreement with gaps | 2 | Partially Supported | Major | High |
| E-06 | XPS supports Nd 5d | 1 | Unsupported | Minor | High |
| E-07 | Structure-nonlinearity link | 2 | Unsupported | Critical | High |
| E-08 | Why B is best | 2 | Unsupported | Major | Medium |
| F-01 | B lowest thresholds | 2 | Supported |  | Medium |
| F-02 | Threshold values | 2 | Contradicted | Major | Medium |
| F-03 | Beats benchmarks | 2 | Unsupported | Major | High |
| F-04 | Device applications | 2 | Unsupported | Major | High |
| F-05 | Effective strategy | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He, Qu, Li, Mi, Ji, Three photon absorption in ZnO and ZnS crystals, arXiv (2005) | full_text | confirmed |
| C-002 | Palpant, Guillet, Rashidi-Huyeh, Prot, Gold nanoparticle assemblies: Interplay between thermal effects and optical response, arXiv (2008) | full_text | confirmed |
| C-003 | Balbuena Ortega et al., Light control through a nonlinear lensing effect in a colloid of biosynthesized Gold Nanoparticles, arXiv (2018) | full_text | confirmed |
| C-004 | Wu et al., Impact of Nd Doping on Electronic, Optical, and Magnetic Properties of ZnO: A GGA + U Study, Molecules 28, 7416 (2023) | full_text | confirmed |
| C-005 | Sazhin et al., Observation of nonlinear response and Onsager regression in a photon Bose-Einstein condensate, Nat. Commun. 15, 4730 (2024) | full_text | confirmed |
| C-006 | Das Gupta et al., Tuning the nonlinear optical properties of SnO2-RGO nanocomposites, Mater. Adv. (2025) | abstract | unverified |
| C-007 | Li et al., Hierarchical porous Co9S8/nitrogen-doped carbon@MoS2 polyhedrons, ACS Appl. Mater. Interfaces 9, 28394 (2017) | abstract | unverified |
| C-008 | Shi et al., Novel three-dimensional carbon nanotube-graphene architecture, J. Phys. Chem. C 120, 13807 (2016) | abstract | unverified |
| C-009 | Li et al., Nonlinear absorption properties and excited-state charge-transfer dynamics of Er doped ZnO films, Opt. Mater. Express 8, 3262 (2018) | abstract | confirmed |
| C-010 | K et al., Sign reversal of optical nonlinearity by Pauli blocking in Sm-doped ZnO, ACS Appl. Nano Mater. 8, 17470 (2025) | abstract | unverified |
| C-011 | Vivas et al., Nonlinear spectra of ZnO, Opt. Express 18, 9628 (2010) | abstract | confirmed |
| C-012 | Sharma et al., Strong interlayer coupling mediated giant two-photon absorption in MoSe2/graphene oxide, Phys. Rev. B 93, 155433 (2016) | abstract | unverified |
| C-013 | Sikdar et al., Correlation between nonlinear optical properties and electronic band modification in cobalt-doped ZnO nanorods, Phys. Rev. Appl. 14, 014050 (2020) | abstract | unverified |

## Appendix C: Limits of this review

- The supplementary file with the Tauc plots was not supplied and no ancillary files exist, so the band-gap values (C-01) could not be evaluated.
- Raw Z-scan data and fit code were not available; transmittance values were read from figures (about ±0.02).
- Only the abstracts of refs 6, 15, 40, 47, 48, 77, 84 and 87 were read. Most other references were checked only as records, or not at all where they lack an identifier.
- The benchmark sources for thermal effects concern metal nanoparticles, not ZnO-rGO; the ZnO two-photon values are at 720-770 nm.
- The DFT inputs were not available. No authors were researched.
