# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: sealed-ampoule vapour growth; powder-geometry XRD on a plate crystal; TEM with SAED, HR-TEM and EDS; XPS with a non-monochromated source; STM topography and I-V spectroscopy. Ad hoc items were written for all five measurement techniques and for the growth pressure, because each carries a headline claim.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (lattice parameters, XPS fits, gap extraction, roughness)? | C-AVAILABILITY 2 | Sec. IV.i, IV.iv, IV.v |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | c, a, d-spacings, binding energies, roughness, gap |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | lattice parameter from peak angles; gap |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | XRD zero, SAED camera length, HR-TEM magnification, XPS energy scale, STM z and bias |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | conventional TiTe2; dry-prepared TEM sample; fresh surface |
| P-7 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | Sec. IV.ii, IV.v |
| P-8 | Is each step between raw data and the plotted result described? | C-PROCESSING 1 | XPS background and fits; SAED colour maps; I-V averaging |
| P-9 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | STM topography; dI/dV; SAED |
| P-10 | Do the features survive reasonable changes to processing? | C-PROCESSING 3 | XPS component fits (C 1s, O 1s) |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-12 | Does each conclusion in the abstract and summary match a result in the body, no more strongly stated? | C-EVIDENCE 3 | abstract; Sec. V |
| P-13 | Does any quoted value lie beyond an established limit, and does the paper account for it? | C-EVIDENCE 4 | 8.22 meV gap at 298 K; 0.02 eV XPS resolution; 27 nm roughness |
| P-14 | Are the same samples, values and units used throughout, with data for each sample named? | C-CONSISTENCY 1 | glass vs quartz ampoule; bulk vs few-layer; c vs "inter-layer" 0.35 nm |
| P-15 | Can the derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Ti:Te ratio; c from peak angles; fill pressure at temperature |
| P-16 | Does each figure show what the text says, with axes and scales that allow a check? | C-CONSISTENCY 3 | Figs. 3, 4, 5, 6, 9 |
| P-17 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 8, 9 |
| P-18 | Is the number of independent samples behind each result stated? | C-STATISTICS 1 | all results |
| P-19 | Are the choices of representative data disclosed? | C-STATISTICS 3 | single SAED series, single I-V pair |
| P-20 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | I-V curves; XPS |

Dropped as plainly not applicable: C-CONTROLS 2 (randomisation and blinding; there is no allocation or scoring step, and selection of representative data is covered by P-19), C-STATISTICS 2 (no significance tests are reported), C-EVIDENCE 1 (the registry has no tier-3 claim).

### Ad hoc items

| Item | Question | Source and benchmark | Where it applies |
|---|---|---|---|
| P-21 | STS: is the claimed gap larger than the thermal energy resolution at the stated temperature (about 3.5 kB T)? | ad hoc; benchmark [C-014] | Sec. IV.v, Fig. 9 |
| P-22 | STS: are dI/dV spectra, the set point of each curve, the number of curves and locations, and a tip check on a known surface given? | ad hoc; unverified judgement (no benchmark source opened) | Sec. III, IV.v |
| P-23 | XPS: were the spectra being compared taken with the same photon energy, and are Auger lines told apart from photoelectron lines by it? | ad hoc; benchmark [C-015] | Fig. 6 |
| P-24 | XPS: is the binding-energy scale referenced, and are the fits constrained by doublet splitting and area ratio? | ad hoc; unverified judgement | Figs. 7, 8 |
| P-25 | SAED: are patterns indexed against a calibrated camera constant, and is a new phase told apart from a change of orientation or of area? | ad hoc; unverified judgement | Fig. 3 |
| P-26 | TEM: is the electron dose or dose rate stated, and are the known beam-damage channels considered? | ad hoc; benchmark [C-004], which reports dose rate and total dose for its irradiation series | Sec. IV.ii |
| P-27 | EDS: are peaks assigned to the right lines, and is the composition quantified? | ad hoc; unverified judgement | Fig. 5 |
| P-28 | XRD: can the reflections shown determine the quantities quoted, and is a zero or displacement error considered? | ad hoc; unverified judgement | Fig. 2 |
| P-29 | Growth: is the pressure during growth measured or calculated from the fill? | ad hoc; unverified judgement | Sec. II |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on the 17 references below, after their DOIs were found through Crossref (the paper prints no identifiers). Result: 16 matches, 1 mismatch.

| Ref | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [5] Chen et al. 2017 | Source of a number (lattice parameters, with [31], [32]; band overlap of -0.8 eV); comparison | Sec. IV.i, IV.v | matches | none found | high |
| [34] Zhou et al. 2019 | One of two supports for a hexagonal-to-monoclinic transition under pressure, used as analogy for headline H3 | Sec. IV.ii | matches | none found | high |
| [35] Rajaji et al. 2018 | As [34] | Sec. IV.ii | matches | none found | high |
| [24] Park et al. 2017 | One of several supports for air stability of bulk TMDs and instability of SnSe2 | Sec. I | matches | none found | medium |
| [23] Claessen et al. 1996 | Cited for air stability (with [22], [24]) and for low-temperature behaviour (with [42]) | Sec. I, IV.v | matches | none found | medium |
| [42] Zhou et al. 2020 | Support for the charge-density-wave statement | Sec. IV.v | mismatch: first author is "Sky Zhou" in the Crossref record and "Zhou, J. S." in the paper; the same person, so the record is the cited work | none found | medium |
| [36] Teweldebrhan and Balandin 2009 | Comparison: beam damage in graphene | Sec. IV.ii | matches | none found | medium |
| [38] Joyner et al. 1978 | Comparison: extra diffraction spots from surface oxide | Sec. IV.ii | matches | none found | medium |
| [25] Randle et al. 2021 | Sole support, with [33], for "TiTe3 is predicted to crystallize in a monoclinic structure" | Sec. I, IV.ii | matches | none found | medium |
| [33] Chen et al. 2023 | As [25] | Sec. IV.ii | matches | none found | medium |
| [44] Dette et al. 2014 | Source of a number (TiO2 gap) | Sec. IV.v | matches | none found | medium |
| [45] Al-Kuhaili et al. 2002 | Source of a number (tellurium oxide gap) | Sec. IV.v | matches | none found | medium |
| [31] Feng et al. 2023 | Source of a number (lattice parameters) | Sec. IV.i | matches | none found | medium |
| [32] Tang et al. 2022 | Source of a number (lattice parameters) | Sec. IV.i | matches | none found | medium |
| [43] Rossnagel et al. 2001 | Support for "does not show any signs of electronic or structural phase transitions" | Sec. IV.v | matches | none found | medium |
| [26] Stonemeyer et al. 2021 | Support for TiTe3 only in nanotubes | Sec. I | matches | none found | low |
| [27] McTaggart and Wadsley 1958 | Background: Ti-Te phases | Sec. I | matches | none found | low |
| [41] Chastain and King 1992 | Basis of the XPS assignments (handbook) | Sec. IV.iv | not checked (book, no identifier; the entry's "40(221), 25" is not a volume or page of a handbook) | - | medium |

Background, low priority, not checked (no identifier printed): [1]-[4], [6]-[22], [28]-[30], [37], [39], [40], [46]-[48]. None was looked up, so none can be named as mismatched.

### Incomplete or missing citations

- "TiTe2 is also known to be very stable in air" (Sec. IV.i) has no reference.
- "TiTe2 crystals grown at normal pressures ... stable and non-reactive surfaces without any detectable degradation or contamination for several days" (Sec. IV.ii) has no reference.
- "TMDs like MoS2, WSe2 and TiTe2 in bulk form grown with conventional methods are inert to ambient air" (Sec. I) is followed by [22-24] one sentence later; [23] is a photoemission band-structure paper and [24] does not study TiTe2 (see `04_references/ref_24.md`).
- The atomic sensitivity factors (Sec. IV.iv) have no reference.
- Reference [41] has a garbled entry (see table).

### Relevant work not cited

- Sheraz et al., arXiv:2103.03524 [C-016]: XPS shows TaTe2 and NbTe2 oxidising within one hour in ambient. A reader would expect a paper that calls air sensitivity of a ditelluride "against convention" to discuss the air sensitivity reported for other metallic ditellurides.
- Ast et al., arXiv:1510.08449 [C-014], or any standard treatment of energy resolution in tunnelling spectroscopy: a gap of a few meV is quoted from a measurement at 298 K.

## Citations opened so far

| Id | Source | Access | Used for |
|---|---|---|---|
| C-001 | Chen et al., Nat. Commun. 8, 516 (2017), doi:10.1038/s41467-017-00641-1, read as arXiv:1805.05275 | full_text | ref. [5] |
| C-002 | Rajaji et al., Phys. Rev. B 97, 085107 (2018), doi:10.1103/PhysRevB.97.085107, read as arXiv:1709.00815 | full_text | ref. [35] |
| C-003 | Zhou et al., Phys. Rev. B 99, 125104 (2019), doi:10.1103/PhysRevB.99.125104 | abstract | ref. [34] |
| C-004 | Teweldebrhan and Balandin, Appl. Phys. Lett. 94, 013101 (2009), doi:10.1063/1.3062851, read as arXiv:0812.0571 | full_text | ref. [36]; P-26 |
| C-005 | Park et al., ACS Appl. Mater. Interfaces 9, 29255 (2017), doi:10.1021/acsami.7b08244 | abstract | ref. [24] |
| C-006 | Zhou et al., 2D Mater. 7, 045032 (2020), doi:10.1088/2053-1583/abae7a, read as arXiv:2007.06515 | full_text | ref. [42] |
| C-007 | Claessen et al., Phys. Rev. B 54, 2453 (1996), doi:10.1103/PhysRevB.54.2453 | abstract | ref. [23] |
| C-008 | Joyner, Kishi and Roberts, Proc. R. Soc. Lond. A 358, 223 (1978), doi:10.1098/rspa.1978.0006 | abstract | ref. [38] |
| C-009 | Dette et al., Nano Lett. 14, 6533 (2014), doi:10.1021/nl503131s | abstract | ref. [44] |
| C-010 | Al-Kuhaili et al., J. Phys. D: Appl. Phys. 35, 910 (2002), doi:10.1088/0022-3727/35/9/312 | abstract | ref. [45] |
| C-011 | Randle et al., Appl. Phys. Lett. 118, 210502 (2021), doi:10.1063/5.0052295 | abstract | ref. [25] |
| C-012 | Chen et al., Research 6, 0066 (2023), doi:10.34133/research.0066 | abstract | ref. [33] |
| C-013 | Stonemeyer et al., J. Am. Chem. Soc. 143, 4563 (2021), doi:10.1021/jacs.0c10175 | abstract | ref. [26] |
| C-014 | Ast et al., "The energy resolution function of a tunnel junction", arXiv:1510.08449 | full_text | P-21 |
| C-015 | Allgeyer, J. Vac. Sci. Technol. A 15, 3050 (1997), doi:10.1116/1.580846 | abstract | P-23 |
| C-016 | Sheraz et al., "High elasticity and strength of ultra-thin metallic transition metal dichalcogenides", arXiv:2103.03524 | full_text | uncited related work |
