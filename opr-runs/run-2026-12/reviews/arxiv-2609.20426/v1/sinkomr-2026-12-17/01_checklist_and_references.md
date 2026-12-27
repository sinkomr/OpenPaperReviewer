# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: mechanical exfoliation and dry transfer; AFM and Raman characterisation; two-terminal electrical transport (I-V, transfer curves) of an FET in a closed-cycle cryostat; extraction of SS, Vth (ELR) and field-effect mobility; analytic (coplanar-strip) capacitance; finite-element electrostatic simulation with a temperature-dependent STO permittivity. Ad hoc items were written for four of these: FET parameter extraction (SS, Vth, mobility), cryogenic transport through Schottky contacts, STO dielectric behaviour, and the electrostatic simulation. No items were written for exfoliation, AFM or Raman because no headline claim depends on them beyond the flake thickness and layer number.

Dropped core-card items: C-CONTROLS item 2 (randomisation and blinding) does not apply to a device-physics measurement of this kind. C-STATISTICS item 1 is kept but read as "number of independent devices".

### Core cards

- **P-1** (C-AVAILABILITY 1). Are the data behind Figs. 2-3 and SI-1/SI-4 available in a repository, and are the sweeps raw? Applies: data availability statement, p. 12.
- **P-2** (C-AVAILABILITY 2). Is the simulation code, mesh, GDSII-derived geometry and the SS/Vth/mobility extraction detailed enough to repeat? Applies: SI-3, pp. 7, 11.
- **P-3** (C-UNCERTAINTY 1). Does each headline quantity (SS, Vth, mobility, exponents n, capacitance, simulated potentials) carry an uncertainty, and how was it obtained? Applies: Figs. 2c, 3c-e.
- **P-4** (C-UNCERTAINTY 2). Are uncertainties in Cg (geometry, eps, formula) carried into the mobility and into the comparisons with simulation? Applies: p. 7, Fig. 3c, 3e.
- **P-5** (C-UNCERTAINTY 3). Are thermometry, source-measure calibration and bias conditions described, including thermalisation of the sample on the cold stage? Applies: p. 5, Fig. 3.
- **P-6** (C-CONTROLS 1). Is there a control in which the claimed effect (strong lateral gating, temperature-dependent gating) should be absent, and is it geometry-matched? Applies: SI-2 (SiO2 control), Figs. 2-3.
- **P-7** (C-CONTROLS 3). For the Vth turnaround and the SS decrease, is each ordinary alternative tested by a measurement (carrier freeze-out, Schottky contacts, STO structural transition and domains, oxygen vacancies, traps, field-dependent permittivity, thermal scaling of SS)? Applies: Fig. 3, p. 10-11.
- **P-8** (C-PROCESSING 1). Is each step between raw transfer curves and quoted SS, Vth and mobility described (offsets, fit window, smoothing, which Cg)? Applies: Fig. 3b-e.
- **P-9** (C-PROCESSING 2). Are unprocessed curves shown for the headline results (without the 500 pA offsets)? Applies: Fig. 3b.
- **P-10** (C-PROCESSING 3). Do SS, Vth and the exponents survive reasonable changes of fit window? Applies: Fig. 2c, 3d, 3e.
- **P-11** (C-EVIDENCE 1). Is the evidence for each tier-3 claim (turnaround as fingerprint of the STO anomaly; contrast with conventional FETs; rival or exceed ultrahigh-k and ferroelectric gates; extension to quantum devices) stronger than for a routine result? Applies: Abstract 6, p. 12.
- **P-12** (C-EVIDENCE 2). Does more than one independent measurement support each headline claim (for example a measured permittivity or capacitance of the actual substrate, a second device, a second temperature run)? Applies: Fig. 3, SI-1, SI-4.
- **P-13** (C-EVIDENCE 3). Does each concluding statement correspond to a specific result stated no more strongly than that result? Applies: p. 3 and p. 12.
- **P-14** (C-EVIDENCE 4). Are quoted values beyond established limits or best values accounted for (STO permittivity at low T; mobility on SiO2; SS versus the literature)? Applies: pp. 3, 7, 10-12.
- **P-15** (C-CONSISTENCY 1). Is each quantity the same wherever it appears (Vth trend, STO permittivity values, Tc and T0, STO thickness and gate gap, lowest temperature, mobility "approaching 50")? Applies: pp. 3, 5, 10-12, SI-3.
- **P-16** (C-CONSISTENCY 2). Can the quoted derived numbers be recomputed (ratio of potentials, Barrett permittivities, mobility from Cg, SS/(kT/q ln10), 25 V vs 40 V back-gate equivalence)? Applies: pp. 7-8, SI-3.
- **P-17** (C-CONSISTENCY 3). Do the figures show what the text says (axis labels and units, Vth trend in Fig. 3d, Fig. 2a inset bias, SI-4 axes)? Applies: Figs. 2-3, SI-4.
- **P-18** (C-CONSISTENCY 4). Where panels are separate measurements (Fig. 2c vs the RT trace in Fig. 3b; Fig. 2b vs Fig. 3a at 300 K), do they show different data with the stated relation? Applies: Figs. 2, 3.
- **P-19** (C-STATISTICS 1). How many independent devices stand behind each result and which is "the" device? Applies: p. 5, SI-1.
- **P-20** (C-STATISTICS 2). Are conclusions based on effect sizes with uncertainties (0.35 V turnaround; 641 to 135 mV/dec; mobility exponents) and not only on direction of change? Applies: Fig. 3d-e.
- **P-21** (C-STATISTICS 3). Is the choice of the presented device and region disclosed, and are other cooldowns shown? Applies: p. 5, SI-1.
- **P-22** (C-STATISTICS 4). Is the scatter of the data consistent with the measurement, and are calculated curves marked as such? Applies: Fig. 3b, 3c.

### Ad hoc items

- **P-23** (ad hoc; FET parameter extraction). Is the SS compared with the thermal limit (ln10 kT/q, about 60 mV/dec at 300 K) through the ideality factor 1 + (Cs + Cit)/Cg, so that a fall of SS with temperature is distinguished from the trivial scaling of SS with T? Benchmark: C-003 (McGuire et al. 2016, "sub-60 mV/decade (below the thermal limit)"), C-010 (Huang et al. 2020, SS versus temperature in MoS2 FETs). Applies: Fig. 3d, p. 11.
- **P-24** (ad hoc; FET parameter extraction). Are SS, Vth and mobility benchmarked against what comparable devices (multilayer MoS2 on SiO2; MoS2 with high-k, STO or ferroelectric gates) give? Benchmark: C-001 (Bao et al. 2013: 30-60 cm2/Vs for multilayer MoS2 on SiO2; SS above 1 V/dec), C-003, C-004 (Yang et al. 2022: SS 66 mV/dec with a transferred STO gate dielectric). Applies: pp. 7, 12.
- **P-25** (ad hoc; FET parameter extraction). Is the gate capacitance used in the field-effect mobility known (geometry, spurious coupling), and are contact effects in a two-terminal device addressed (four-probe or transfer-length data)? Benchmark: C-008 (Fuhrer and Hone 2013), C-009 (Bennett et al. 2025: contact gating can make conventional extraction wrong by a factor above 2). Applies: p. 7, Fig. 3e.
- **P-26** (ad hoc; cryogenic transport). Is the bias used for transfer curves at low temperature inside the linear (ohmic) regime, and is the contact barrier and its gate dependence characterised, so that SS and Vth refer to the channel? Benchmark: C-009. Applies: Fig. 3a-b.
- **P-27** (ad hoc; cryogenic transport). Is the temperature dependence of mobility fitted over a stated range with uncertainty, and compared with theory for the same material, thickness and regime? Benchmark: C-006 (Kaasbjerg et al. 2012: gamma = 1.69 at room temperature for single-layer MoS2 above 100 K; 1.52 with the homopolar mode quenched). Applies: Fig. 3e, p. 11.
- **P-28** (ad hoc; STO dielectric). Is the STO permittivity at the fields and temperatures of the experiment taken from a measurement or a model that includes its field dependence and, below the 105 K structural transition, its domain state? Benchmark: C-007 (the authors' own ref 34, where the dielectric constant of STO is varied continuously by electric field), C-013 (Muller and Burkard 1979; unverified, metadata only). Applies: SI-3, p. 10-11.
- **P-29** (ad hoc; simulation). Is the simulation compared with a measurement that is not an input (transfer curve, Vth(T), measured capacitance), and are its inputs (donor density, level, effective mass for a 42 nm flake) justified for that thickness? Benchmark: none needed beyond logic (C-EVIDENCE 2). Judgement, no outside source. Applies: Fig. 3c, SI-3.
- **P-30** (ad hoc; control geometry). In the SiO2/Si control, does the doped back plane 300 nm below the channel screen the lateral gate regardless of permittivity, and is the control otherwise matched (flake thickness, gap)? Benchmark: logic of electrostatics, no source. Judgement, no outside source. Applies: SI-2.

## Part B: Reference triage

Record check: `scripts/verify_citations.py` was run once on the 67 references of the main list that carry a DOI or arXiv identifier (DOIs copied from the PDF; two printed DOIs lost a hyphen at a line break in the text extraction and were corrected from the PDF layout before lookup: refs 19 and 37). Result: 67 of 67 records match as cited (first author, year and, where the reference gives one, title). Refs 10 (a web page) and 53 (an incomplete duplicate of ref 36 with no venue details beyond the title) have no identifier. Notices: the only notice returned is a correction on the record of ref 28 (Burkard et al., Rev. Mod. Phys. 95, 025003); the paper uses ref 28 as general background for gate-defined quantum dots. The record check confirms that the references exist as cited, not that they support the sentences they are attached to.

### References that a claim, number or method leans on

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [44] Ayari 2007 | one of three supports ("superior to MoS2 FETs") for SS; also mobility context | p. 7 | matches | none | high (headline comparison) |
| [45] Huang 2020 | one of three supports for SS comparison | p. 7 | matches | none | high |
| [46] Sun 2022 (photodetector paper) | one of three supports for SS comparison | p. 7 | matches | none | high |
| [53] Novoselov 2005 (duplicate of [36], incomplete) | one of three supports for "by far enhanced compared to previous reports on SiO2" | p. 7 | not checked as a separate record (no identifier); same work as [36], which matches | none | high |
| [54] Qiu 2012; [55] Late 2012 | the other two supports for the mobility comparison | p. 7 | match | none | high |
| [61] McGuire 2016; [62] Yang 2022; [43] Salahuddin and Datta 2008 | comparison and benchmark: ultrahigh-k and negative-capacitance FETs (the conclusion claims to "rival or exceed") | pp. 11-12 | match | none | high ([61], [62]); low ([43]) |
| [32]/[59] Sakudo and Unoki 1971; [33]/[58] Muller and Burkard 1979 | source of the STO permittivity numbers and of the Barrett parameters ([S9]) | pp. 3, 10; SI-3 | match | none | high |
| [34] Muragesh et al. 2026 (arXiv); [35] Sundaresan et al. 2026 | source of the "25,000-30,000" permittivity value | p. 3 | match | none | high ([34]); medium ([35]) |
| [60] Rytz et al. 1980 | theory of eps(T) in quantum ferroelectrics | p. 10 | matches | none | medium |
| [51] Gevorgian 2003; [52] Fassler and Majidi 2013 | theoretical basis of the capacitance formula (coplanar strips, elliptic integrals) | p. 7 | match | none | high ([51]); low ([52], soft-matter capacitors) |
| [47] Ortiz-Conde 2002; [48] Leong 2015 | method (ELR threshold voltage) | p. 7 | match | none | medium |
| [49] Radisavljevic 2011; [50] Chen 2016 | basis of the mobility definition | p. 7 | match | none | medium |
| [65] Kaasbjerg 2012; [66] Jariwala 2013 | benchmark for the expected exponent 1.5 | p. 11 | match | none | medium |
| [63] Liu 2015; [64] Fivaz and Mooser 1967 | basis of the power-law fit and homopolar-phonon explanation | p. 11 | match | none | medium |
| [67] Gurusinghe 2005 (AlGaN/GaN) | basis for "impurity scattering mu ~ T^1.5" and "charged impurities due to defects in the MoS2" | p. 11 | matches | none | medium |
| [68] Shanmugam 2024; [69] Qiu 2013 | VRH interpretation; multilayer hopping | p. 11 | match | none | medium |
| [56] Park 2015; [57] Radisavljevic and Kis 2013 | "behaviour expected for a semiconductor" (Vth rise on cooling) | p. 10 | match | none | medium |
| [38] Jana 2024 (arXiv) | HMDS passivation reduces interface traps | p. 4 | matches | none | medium |
| [39] Liu 2017; [40] Suleman 2022 | layer number from thickness; Raman separation | p. 5 | match | none | low |
| [S3], [S7], [S8] (SI-3) | source of simulation inputs (permittivity of MoS2; donor density; donor level) | SI-3 | not looked up (not in the main list; no identifier in the paper beyond journal references) | not checked | medium; not read, listed in Appendix C |

Background references (all low priority, all records match): [1], [2], [4]-[8], [11]-[14], [18]-[31], [36], [37], [41], [42]. References whose record does not match, cannot be found or carry a notice: none, apart from the correction notice on [28] (background only). Content mismatches found while triaging the introduction, not record mismatches: [3] is a calculation on monolayer WSi2N4 cited for "Monolayer MOSFETs ... on MoS2"; [9] is on Bi2Se3 cited for Shubnikov-de Haas oscillations in MoS2; [15] (bilayer graphene) and [16], [17] (WSe2) are cited among "conductance quantization" demonstrations making MoS2 "a promising candidate"; [10] is a web page. These are low priority because no headline claim leans on them (they are covered by claim G-08 in the registry).

### Incomplete or placeholder citations

- Ref [53] is an incomplete duplicate of [36] (title only).
- Ref [10] is a ScienceDirect topics page with an access date "(accessed 202608-05)".
- [S3]-[S9] give journal references without DOIs.
- No "[ref]" placeholders and no citation numbers without an entry were found in the main text.

### Relevant work not cited, where a specific source can be named

- C-001 (Bao et al. 2013, doi:10.1063/1.4789365): reports mobility of 30-60 cm2/Vs for multilayer MoS2 (15-90 nm) on SiO2 and SS above 1 V/dec as typical; a reader comparing a 42 nm flake would expect it, since the paper's mobility claim is made against single-layer and bilayer reports.
- C-008 (Fuhrer and Hone 2013, doi:10.1038/nnano.2013.30) and C-009 (Bennett et al. 2025, doi:10.1038/s41699-024-00506-4): on the pitfalls of field-effect mobility extraction, where gate capacitance or contact gating is uncertain.

### Sources opened in this run (for the Phase 7 citations table)

| Id | Source | Where read | Access | Used for | Supporting quotation |
|---|---|---|---|---|---|
| C-001 | Bao, Cai, Kim, Sridhara, Fuhrer, High mobility ambipolar MoS2 field-effect transistors: Substrate and dielectric effects, Appl. Phys. Lett. 102, 042104 (2013), doi:10.1063/1.4789365 (authors per the Crossref record; given names not checked) | arXiv:1212.6292 full text (https://arxiv.org/pdf/1212.6292) | full_text | P-24; mobility and SS norms for multilayer MoS2 on SiO2 | "For multilayer MoS2 on SiO2, the mobility is 30-60 cm2/Vs" |
| C-002 | A. Ayari et al., Realization and electrical characterization of ultrathin crystals of layered transition-metal dichalcogenides, J. Appl. Phys. 101, 014507 (2007), doi:10.1063/1.2407388 [paper ref 44] | Crossref abstract (https://api.crossref.org/works/10.1063/1.2407388) | abstract | mobility on SiO2; SS claim | "The MoS2 devices showed high field-effect mobility in the tens of cm2/Vs and an on/off ratio higher than 10^5." |
| C-003 | F. A. McGuire et al., Sub-60 mV/decade switching in 2D negative capacitance field-effect transistors with integrated ferroelectric polymer, Appl. Phys. Lett. 109, 093101 (2016), doi:10.1063/1.4961108 [ref 61] | Crossref abstract (https://api.crossref.org/works/10.1063/1.4961108) | abstract | P-23, P-24; comparison with ferroelectric-gated MoS2 | "decrease in subthreshold swing from 113 mV/decade down to 11.7 mV/decade at room temperature" |
| C-004 | A. J. Yang et al., Van der Waals integration of high-k perovskite oxides and two-dimensional semiconductors, Nat. Electron. 5, 233 (2022), doi:10.1038/s41928-022-00753-7 [ref 62] | https://www.nature.com/articles/s41928-022-00753-7 (abstract page) | abstract | P-24; SS with an STO gate dielectric | "a minimum subthreshold swing of 66 mV dec-1" |
| C-005 | B. Radisavljevic et al., Single-layer MoS2 transistors, Nat. Nanotechnol. 6, 147 (2011), doi:10.1038/nnano.2010.279 [ref 49] | https://www.nature.com/articles/nnano.2010.279 (abstract page) | abstract | mobility context | "a room-temperature single-layer MoS2 mobility of at least 200 cm2 V-1 s-1" |
| C-006 | K. Kaasbjerg, K. S. Thygesen, K. W. Jacobsen, Phonon-limited mobility in n-type single-layer MoS2 from first principles, Phys. Rev. B 85, 115317 (2012), doi:10.1103/PhysRevB.85.115317 [ref 65] | arXiv:1201.5284 full text (https://arxiv.org/pdf/1201.5284) | full_text | P-27; expected exponent | "follows a mu ~ T^-gamma temperature dependence with gamma = 1.69 at room temperature" |
| C-007 | P. Muragesh, H. Sundaresan, M. Thalakulam, Cryogenic microwave frequency combs based on quantum paraelectric superconducting resonators, arXiv:2605.13571 (2026) [ref 34] | https://arxiv.org/pdf/2605.13571 (full text) | full_text | P-28; STO permittivity and its field dependence | "The ability to continuously vary the dielectric constant of SrTiO3 by the application of electric field, in its quantum paraelectric phase" |
| C-008 | M. S. Fuhrer, J. Hone, Measurement of mobility in dual-gated MoS2 transistors, Nat. Nanotechnol. 8, 146 (2013), doi:10.1038/nnano.2013.30 | arXiv:1301.4288 full text (https://arxiv.org/pdf/1301.4288) | full_text | P-25 | "the mobility may be greatly overestimated in this geometry" |
| C-009 | R. K. A. Bennett et al., Mobility and threshold voltage extraction in transistors with gate-voltage-dependent contact resistance, npj 2D Mater. Appl. 9, 13 (2025), doi:10.1038/s41699-024-00506-4 | arXiv:2404.19022 (author's manuscript, full text) | full_text | P-25, P-26 | "can lead conventional extraction techniques to estimate mobility incorrectly even by a factor >2" |
| C-010 | X. Huang et al., Effects of charge trapping at the MoS2-SiO2 interface on the stability of subthreshold swing of MoS2 field effect transistors, Materials 13, 2896 (2020), doi:10.3390/ma13132896 [ref 45] | Crossref abstract (https://api.crossref.org/works/10.3390/ma13132896) | abstract | P-23; SS and temperature | "a deviation of SS from its linear relationship with temperature is found" |
| C-011 | X. Liu et al., Low temperature carrier transport study of monolayer MoS2 field effect transistors prepared by chemical vapor deposition under an atmospheric pressure, J. Appl. Phys. 118, 124506 (2015), doi:10.1063/1.4931617 [ref 63] | Crossref abstract | abstract | mobility exponent and homopolar-phonon argument | "homopolar phonon scattering under low temperature and electron-polar optical phonon scattering at room temperature" |
| C-012 | Y. Sun et al., Multiwavelength high-detectivity MoS2 photodetectors with Schottky contacts, ACS Nano 16, 20272 (2022), doi:10.1021/acsnano.2c06062 [ref 46] | Crossref record only | metadata | SS comparison | none (abstract not reached) |
| C-013 | K. A. Muller, H. Burkard, SrTiO3: an intrinsic quantum paraelectric below 4 K, Phys. Rev. B 19, 3593 (1979), doi:10.1103/PhysRevB.19.3593 [refs 33, 58] | Crossref record only (APS page blocked) | metadata | STO permittivity | none |
| C-014 | T. Sakudo, H. Unoki, Dielectric properties of SrTiO3 at low temperatures, Phys. Rev. Lett. 26, 851 (1971), doi:10.1103/PhysRevLett.26.851 [refs 32, 59] | Crossref record only (APS page blocked) | metadata | STO permittivity | none |
| C-015 | C. Zhou et al., Low voltage and high ON/OFF ratio field-effect transistors based on CVD MoS2 and ultra high-k gate dielectric PZT, Nanoscale 7, 8695 (2015), doi:10.1039/c5nr01072a [ref 21] | Crossref record (graphical-abstract sentence only) | metadata | background | none |
| C-016 | H. Qiu et al., Electrical characterization of back-gated bi-layer MoS2 field-effect transistors and the effect of ambient on their performances, Appl. Phys. Lett. 100, 123104 (2012), doi:10.1063/1.3696045 [ref 54] | Crossref abstract | abstract | mobility comparison | "devices exhibit Ohmic contacts with titanium at room temperature, on/off ratio higher than 10^7" |
| C-017 | S. P. Jana, Shivangi, S. Gupta, A. K. Gupta, Enhanced performance of MoS2/SiO2 field-effect transistors by hexamethyldisilazane (HMDS) encapsulation, arXiv:2403.05885 (2024) [ref 38] | https://arxiv.org/pdf/2403.05885 (full text) | full_text | A-05 | "twenty-five times reduction in trap density, three times decrease in subthreshold swing" |
| C-018 | D. J. Late et al., Hysteresis in single-layer MoS2 field effect transistors, ACS Nano 6, 5635 (2012), doi:10.1021/nn301572c [ref 55] | Crossref record only | metadata | B-10 | none |
| C-019 | K. S. Novoselov et al., Two-dimensional atomic crystals, Proc. Natl. Acad. Sci. 102, 10451 (2005), doi:10.1073/pnas.0502848102 [refs 36, 53] | Crossref record only | metadata | B-10 | none |
