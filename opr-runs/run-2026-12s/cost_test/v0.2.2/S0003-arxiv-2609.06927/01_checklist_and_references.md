# Phase 1: Checklist and reference triage

## Part A: Checklist

Standard review, so no `user` items. Core cards: all seven apply (the paper has quantitative values and processed data). No core item was dropped. Techniques the paper uses: PL and absolute PLQY on 2D stacks; IX identification (power dependence, PLE, TRPL); transient absorption; temperature-dependent PL linewidth fitted for a Huang–Rhys factor; DFT/ROKS configuration-coordinate calculation; comparison to a second stack (WSe2/MoSe2). I wrote ad hoc items for PLQY, IX identification, the FWHM(T) fit, self-trapped-exciton identification, TA hole transfer and the DFT/ROKS result (the last two sit with one item each).

### Core items

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, and where? | Data availability statement, p. 11 |
| P-2 | C-AVAILABILITY 2 | Is the analysis (PLQY, efficiency ratio, FWHM fit, ROKS) described well enough to be repeated? | Supplementary Notes 2–4, pp. 4–6, 8 |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity carry an uncertainty and a stated way of obtaining it (PLQY, ratio of 300, S, ħω, E_st, E_d)? | Figs. 2c, 2e, 2f, 3d, 3e |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (absorbed power, collection efficiency, charge-transfer branching) in PLQY and in the efficiency ratio? | Fig. 2c, 2e, 2f |
| P-5 | C-UNCERTAINTY 3 | Are the spectrometer intensity calibration, collection-efficiency calibration and power calibration described? | p. 8; Author contributions |
| P-6 | C-CONTROLS 1 | Is there a comparison where the claimed effect should be absent (bare PEA under 633 nm for TA; monolayer MoSe2; WSe2/MoSe2)? | Figs. 1f, 1g, 2 |
| P-7 | C-CONTROLS 2 | Were steps taken against expectation (selection of devices, ordering, blinding)? | Fig. 2f, Fig. 4 |
| P-8 | C-CONTROLS 3 | For each headline interpretation, is every ordinary alternative tested by measurement (defect/trap emission, interfacial disorder, other broadening mechanisms)? | Figs. 1, 3 |
| P-9 | C-PROCESSING 1 | Is each processing step described (Voigt fits, background, peak decomposition of overlapping IX bands, PLQY integration)? | Figs. 2a, 2d, 2e, S9 |
| P-10 | C-PROCESSING 2 | Is unprocessed data shown or available for the headline results? | Figs. 2, 3e |
| P-11 | C-PROCESSING 3 | Do the quantities that carry a claim survive reasonable changes to the fitting choices (peak model, fitting range in T)? | Figs. 2e, 3e |
| P-12 | C-EVIDENCE 1 | For tier-3 claims (PLQY 35%, >60%, two orders of magnitude) is the evidence stronger than for routine claims? | H2–H4 |
| P-13 | C-EVIDENCE 2 | Does more than one independent kind of measurement support each headline claim (in particular self-trapping)? | H5, H6 |
| P-14 | C-EVIDENCE 3 | Does each concluding statement of the abstract and discussion match a specific result stated no more strongly? | Abstract; p. 7 |
| P-15 | C-EVIDENCE 4 | Does any value lie beyond an established limit or far beyond the best values others report, and is it accounted for? | PLQY 35–65% vs literature; S = 18 |
| P-16 | C-CONSISTENCY 1 | Are the same samples and values given everywhere (abstract, text, figures, captions, arXiv listing)? | Whole paper |
| P-17 | C-CONSISTENCY 2 | Can derived numbers (ratios, enhancement factors, S ħω, Stokes shift) be recomputed from the values given? | pp. 5–6; Figs. 2e, 3d, 3e |
| P-18 | C-CONSISTENCY 3 | Does each figure show what the text says (axes, units, labelled features)? | Figs. 1f, 2d, 4a |
| P-19 | C-CONSISTENCY 4 | Where panels are separate measurements, do they show different data? | Figs. 1d/2a/2d, 2d/3e |
| P-20 | C-STATISTICS 1 | Is the number of independent samples per result stated, with the unit of replication? | Fig. 2f, Fig. 4b, Fig. 3e |
| P-21 | C-STATISTICS 2 | Are conclusions based on effect sizes with intervals and not only on a threshold? | PLQY comparison, S |
| P-22 | C-STATISTICS 3 | Are inclusion rules disclosed (which devices counted, how representative examples were chosen)? | Fig. 2f (9 of 27), Fig. 4 |
| P-23 | C-STATISTICS 4 | Is the scatter in the data what the measurement should give? | Fig. 3e (11 points on the fit), Fig. 2f |

### Ad hoc items

| Item | Technique | Question | Benchmark source | Source status |
|---|---|---|---|---|
| P-24 | Absolute PLQY on 2D stacks | Are absorbed power (with the substrate and PEA interference at 633 nm), collection efficiency at 850–900 nm and the geometry of the spot stated, with an uncertainty, for both the monolayer reference and the heterostructure? Is the PLQY consistent with the measured lifetime? | Amani et al., Science 350, 1065 (2015) (ref. 21 of the paper) | not opened (publisher page refused access): unverified judgement |
| P-25 | IX identification | Is the assignment of a broad low-energy band to an IX supported by tests that separate it from localized/defect emission: quenching of the intralayer exciton, PLE resonances of both layers, saturation, density-dependent blueshift, field or gate tuning? | Rivera et al., Nat. Commun. 6, 6242 (2015) | full text opened (C-001) |
| P-26 | FWHM(T) fit for S | Does the fit range allow S and ħω to be separated (data below ħω/2k_B), or is an independent measure (phonon sidebands, Raman) given? Are S and ħω compared with values measured in the same system? | Soubelet et al., Nat. Commun. 16, 8735 (2025); Luo et al., Nature 563, 541 (2018) | Soubelet full text opened (C-002); Luo abstract and extended-data captions (C-003) |
| P-27 | Self-trapped-exciton identification | Do the absorption/PLE energy, emission energy and Stokes shift of the proposed STE agree with the calculated configuration-coordinate diagram, and is the free-exciton state it relaxes from located where the band structure puts it? | Williams and Song, J. Phys. Chem. Solids 51, 679 (1990) (ref. 27 of the paper) | not opened (publisher page refused access): unverified judgement |
| P-28 | TA hole transfer | Is the PEA bleach resolved, spectrally separable from MoSe2 features, and absent in a bare-PEA control pumped at 633 nm at the same fluence? | Soni et al., ACS Appl. Mater. Interfaces 16, 35841 (2024) (ref. 20 of the paper) | not opened: unverified judgement |
| P-29 | DFT/ROKS | Is the calculated emission energy compared with the measured one, and is the model (layer number, strain, SOC, functional) stated? | Kowalczyk et al., J. Chem. Phys. 138, 164101 (2013) (ref. 32 of the paper) | not opened (publisher page refused access): unverified judgement |

The paper does not address some of these items in the main text; that is not a failure in itself. Whether a gap matters is decided claim by claim in Phase 3.

## Part B: Reference triage

Record check: all 42 references were looked up by Crossref record through `scripts/verify_citations.py` (identifiers found by Crossref bibliographic search on the reference text, then checked by the script): 42 of 42 "matches" (first author and year agree; titles agree where the script could compare them). Corrected in Phase 7: one Crossref record, that of ref. 11 (Jin et al., Nature 2019), carries a correction notice (doi:10.1038/s41586-019-1206-3; the Phase 1 statement that none did was wrong); no record carries an expression of concern or a retraction. The paper's reference list gives no DOIs; the identifiers are the ones the lookup found. In the table, "Notices: none" means none recorded in Crossref.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 Chen et al. 2020 ACS Nano | sole prior support for IX assignment in 2D perovskite/TMD stacks, twist-angle independence, annealing-free emission | pp. 2, 3 | matches | none | high |
| 29 Luo et al. 2018 Nature | basis of the FWHM(T) equation | p. 6 | matches | none | high |
| 36 Soubelet et al. 2025 Nat. Commun. | benchmark for S in WSe2/MoSe2 IX ("consistent with previously reported values") | p. 6 | matches | none | high |
| 35 Lin et al. 2024 Nat. Nanotechnol. | benchmark for S in WSe2/MoSe2 IX | p. 6 | matches | none | high |
| 37 Li et al. 2021 Chin. Opt. Lett. | identifies the 91 cm⁻¹ mode as out-of-plane Pb–I stretching | p. 6 | matches | none | high |
| 31 Holonyak et al. 1973 J. Appl. Phys. | basis for "real-space localization ... strong delocalization of the wavefunction in momentum-space" | p. 5–6 | matches | none | high (theoretical basis of the mechanism) |
| 19 Sun et al. 2022 Nature | basis for blueshift = dipole–dipole repulsion of IXs | p. 3 | matches | none | high (needed for the assignment of Fig. 2b/S3) |
| 6 Rivera et al. 2015 Nat. Commun. | "presence of resonances associated with both constituent layers is a typical feature of IX emission" | p. 3, p. 5 | matches | none | medium |
| 7 Jiang et al. 2018 Nat. Commun. | "long ... decay time ... typical for IXs" | pp. 2, 3 | matches | none | medium |
| 21 Amani et al. 2015 Science; 22 Mohamed et al. 2018 APEX | PLQY of monolayer MoSe2 "below 1%, consistent with the previous reports" | p. 4 | matches | none | medium |
| 8 Ross et al. 2017 Nano Lett.; 9 Yu et al. 2018 2D Mater. | IX oscillator strength 2–3 orders lower | pp. 2, 4 | matches | none | medium |
| 30 Stroyuk 2024; 28 Roux 2025; 34 Li 2019 | STE enhances PLQY; large S can reduce PLQY | pp. 5–6 | matches | none | medium |
| 26 Toyozawa 1981; 27 Williams and Song 1990 | STE theory | pp. 5 | matches | none | medium |
| 17 Xu 2019 Acta Phys. Sin.; 33 Huang and Rhys 1950 | definition of S | p. 3, p. 6 | matches | none | medium |
| 32 Kowalczyk 2013 | ROKS method | p. 6 | matches | none | medium |
| 20 Soni et al. 2024 | hole transfer from WS2 to RP perovskite, TA | p. 4 | matches | none | medium |
| 18 Blancon et al. 2020 | soft-lattice nature of 2D perovskites | pp. 3, 5, 6 | matches | none | medium |
| 24, 25 | WSe2/MoSe2 IX at ~1.38 eV | p. 4 | matches | none | low |
| 12 Nayak 2017; 13 Tongay 2014; 10, 11, 15, 16, 23 | stacking/twist, background | p. 2 | matches | ref. 11: correction notice; others none | low |

Background references, all with matching records and no notices: 1, 2, 3, 4, 5, 38, 39, 40, 41, 42 (low). No record mismatch or not-found record was found for any reference; the only notice is the correction on ref. 11.

### Incomplete or placeholder citations

None found. All 42 references are cited in the text. Supplementary figures and notes are cited by number (S1–S12, Notes 1–4) but are not available.

### Relevant work not cited

None named with a specific source I could open and verify; no uncited work is listed.
