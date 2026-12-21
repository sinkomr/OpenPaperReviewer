# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. Melt growth of single crystals; Laue orientation.
2. Powder X-ray diffraction with Rietveld refinement.
3. X-ray photoelectron spectroscopy.
4. dc magnetization (VSM): M(H), χ(T), Curie–Weiss analysis.
5. Heat capacity (relaxation method), lattice subtraction with a two-Debye model, entropy integration.
6. Capacitance measurements in a magnetic field (magnetodielectric response).

Ad hoc items were written for techniques 2, 4, 5 and 6, which carry the headline claims, and for the inference of short-range order without long-range order, which rests on 4 and 5 together. XPS and Laue support only routine claims and got none.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fits, lattice subtraction, smoothing) described well enough to repeat? | C-AVAILABILITY 2 | Secs. II C, III B–D; Fig. S2 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | θCW, μeff, ΘD, Ni, ΔSmag, Δε/ε |
| P-4 | Are uncertainties carried into derived quantities (lattice model → Cmag → entropy; mass and orientation → μeff, θCW)? | C-UNCERTAINTY 2 | Sec. III B, III C |
| P-5 | Is the calibration of each measurement described (magnetometer, heat-capacity addenda, capacitance bridge, thermometry in field)? | C-UNCERTAINTY 3 | Sec. II C |
| P-6 | Is there a comparison in which the claimed effect should be absent (non-magnetic reference for Cp; empty probe or non-magnetic sample for the capacitance)? | C-CONTROLS 1 | Secs. III C, III D |
| P-7 | Is each ordinary alternative to a headline interpretation tested by a measurement (long-range order; single-ion origin of θCW; geometric or resistive capacitance changes)? | C-CONTROLS 3 | Secs. III B–E |
| P-8 | Is every processing step described (numerical derivative, lattice subtraction, normalization, smoothing)? | C-PROCESSING 1 | Figs. 2b, 3b–d, 4, S2 |
| P-9 | Are unprocessed data shown for the headline results (Cp in field, raw capacitance and loss)? | C-PROCESSING 2 | Figs. 3, 4 |
| P-10 | Do the features survive reasonable changes of the processing (Curie–Weiss window, Debye window, integration limits, smoothing window)? | C-PROCESSING 3 | Secs. III B, III C; Fig. S2 |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-12 | Does each statement in the abstract and conclusion match a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. III E |
| P-13 | Does any value lie beyond an established limit (μeff, entropy against R ln 2, height of the Cmag peak, density implied by Table S1), and is it accounted for? | C-EVIDENCE 4 | Secs. III B, III C; Table S1 |
| P-14 | Are the same values, conditions and samples given everywhere (text, captions, figures, supplement)? | C-CONSISTENCY 1 | θCW uncertainty; "4 K"; field configurations; space group; Fig. S3 |
| P-15 | Can quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | 84 % of R ln 2; N1 + N2; χ against M/H; Curie constants |
| P-16 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 2d–f, 3a inset, 3c, 4a, 4b, S2 |
| P-17 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2d–f, 4b, S2b, S2d |
| P-18 | Is the number of independent crystals behind each result stated? | C-STATISTICS 1 | all measurements |
| P-19 | Are the analysis choices disclosed (fit windows, which sweeps are shown, integration limits)? | C-STATISTICS 3 | Secs. III B–D |
| P-20 | Is the scatter in the data what the measurement should give, and are fit uncertainties credible? | C-STATISTICS 4 | Figs. 2b, 4, S2; θCW uncertainties |
| P-21 | For Co2+, is the Weiss temperature taken from a window where the effective-spin description used for the low-temperature physics holds, or shown to be stable against the fit window and a temperature-independent term? | ad hoc; benchmark C-003, C-002 | Sec. III B; Fig. 2c |
| P-22 | Is the degree of frustration judged from a Weiss temperature that measures exchange, divided by an ordering temperature (or the lowest temperature measured if nothing orders)? | ad hoc; benchmark C-004 | Abstract; Sec. III E |
| P-23 | Is short-range order without long-range order shown by a probe of static order or correlation length (neutron diffraction, μSR, NMR), or at least by thermodynamic data extending well below the anomaly? | ad hoc; benchmark C-007, C-002 | Secs. III C, III E |
| P-24 | Is the lattice heat capacity fixed by a non-magnetic reference or otherwise bounded where Cmag is extracted, and does the entropy integral run from well below the anomaly to where Cmag has vanished? | ad hoc; benchmark C-005 | Sec. III C; Fig. 3 |
| P-25 | Are dielectric loss, frequency dependence and extrinsic (resistive, geometric) contributions examined before a capacitance change is read as magnetodielectric coupling? | ad hoc; benchmark C-011 for loss, frequency and resistive effects; the geometric (magnetostriction) part is unverified judgement | Sec. III D; Figs. 4, S2 |
| P-26 | Does the reported structural table reproduce the stated composition, a physical density and the stated coordination, and are refinement agreement factors given? | ad hoc; no benchmark source opened: unverified judgement (the table check itself is arithmetic) | Sec. III A; Fig. 1d; Table S1 |

### Core-card items dropped

- C-CONTROLS 2 (randomization and blinding): not applicable to bulk measurements on a crystal with no group allocation; the related risk, undisclosed selection of which data to show, is kept as P-19.
- C-EVIDENCE 1 (evidence for tier-3 claims): the paper makes no claim that would change accepted understanding; every headline claim is tier 1 or 2.
- C-STATISTICS 2 (effect sizes against thresholds): the paper uses no significance tests.

## Part B: Reference triage

Records were looked up by identifier (Crossref for DOIs, the arXiv API for arXiv ids). The paper's printed reference list gives no DOIs; the identifiers are those embedded as hyperlinks in the PDF.

### References the argument leans on

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Avdeev et al., Inorg. Chem. 58, 16823 (2019) | Basis of the structural model and of the statement that the rose phase forms from the melt; sole source of the structure description | Secs. II A, III A | matches | none found | high |
| [30] Yao and Li, Phys. Rev. B 101, 085120 (2020) | One of two supports for reading field-reduced entropy as enhanced frustration (headline) | Sec. III E | matches | none found | high |
| [31] Xu et al., Phys. Rev. B 108, 174432 (2023) | The other support for the same reading (headline) | Sec. III E | matches | none found | high |
| [32] Murasaki et al., arXiv:2108.00715 (2021) | Comparison system for coupled Co2+ dimers; source of a statement about broad maxima above TN | Sec. III E | matches (one arXiv version; no journal reference on the listing) | none found | high |
| [29] Nair et al., Phys. Rev. B 97, 134409 (2018) | Precedent for a short-range-correlated ground state with "comparable susceptibility and heat-capacity behavior" | Sec. III E | matches | none found | medium |
| [27] Saha et al., Phys. Rev. B 107, 155105 (2023) | Precedent for magnetodielectric effects without long-range order | Sec. III D | matches | none found | medium |
| [28] Xu et al., Adv. Electron. Mater. 11, 2400308 (2025) | Same | Sec. III D | matches | none found | medium |
| [26] Gond et al., ACS Appl. Mater. Interfaces 14, 40761 (2022) | Comparison for the XPS assignment of Co2+ | Sec. III A | matches | none found | medium |
| [19], [20], [21] (dimerized Co2+ materials) | Several supports for "dimerized Co2+ materials offer promising opportunities" | Sec. I | match | none found | low |
| [24] Rodríguez-Carvajal, Physica B 192, 55 (1993); [25] Momma and Izumi, J. Appl. Crystallogr. 44, 1272 (2011) | Software | Sec. II B | match (the lookup of [24] failed once and matched on a second attempt) | none found | low |

### Background references

[1]–[17]: background, low priority; all records match and carry no notice. [18] (Xu et al., Nature Communications 14, 8034 (2023)): the printed reference matches a real record (doi:10.1038/s41467-023-43858-z, "Large off-diagonal magnetoelectricity in a triangular Co2+-based collinear antiferromagnet", article 8034), but the DOI embedded in the PDF hyperlink, 10.1038/s41467-023-43626-3, is not registered (doi.org returns 404). [23] is a pointer to the paper's own supplementary material.

### Incomplete or placeholder citations

- "Fig. S3 of the Supplemental Material" (p. 6): the supplement has Figs. S1 and S2 only.
- [25]: the journal is printed as "Applied Crystallography"; the record is Journal of Applied Crystallography.
- [32]: the entry repeats its arXiv identifier and DOI in the venue field.
- [18]: hyperlink DOI does not resolve (above).
- The XPS measurement has no methods entry and no instrument reference.

### Relevant work not cited

- N. Li et al., Nature Communications 11, 4216 (2020) [C-003]: reports, for an octahedral Co2+ triangular magnet, different effective moments and Weiss temperatures from fits at 150–300 K and at 2–20 K, and takes the low-temperature value as the exchange scale. A reader would expect the paper to address this, because its frustration argument uses Weiss temperatures fitted at 100–300 K.
- P. Barpanda et al., Inorganic Chemistry 52, 395 (2013) [C-012]: susceptibility, specific heat and neutron diffraction on the orthorhombic polymorph of the same compound, which orders antiferromagnetically below about 6.5 K. The paper cites no earlier magnetic study of Na2CoP2O7, and a reader would expect the comparison between polymorphs.
- G. Catalan, Applied Physics Letters 88, 102902 (2006) [C-011]: the standard caution that a magnetocapacitance signal needs loss and frequency data before it is read as intrinsic coupling.

### Outside sources opened in this phase

| Citation id | Source | Access |
|---|---|---|
| C-001 | [22] Avdeev et al. 2019 | abstract |
| C-002 | [32] Murasaki et al. 2021 | full text (arXiv v1) |
| C-003 | Li et al. 2020 | full text (arXiv:1911.11107) |
| C-004 | [5] Chamorro, McQueen and Tran 2021 | full text (arXiv:2006.10882) |
| C-005 | [30] Yao and Li 2020 | full text (arXiv:1908.09427) |
| C-006 | [31] Xu et al. 2023 | full text (accepted manuscript, OSTI) |
| C-007 | [29] Nair et al. 2018 | full text (arXiv:1712.06208) |
| C-008 | [27] Saha et al. 2023 | full text (arXiv:2107.00262) |
| C-009 | [28] Xu et al. 2025 | abstract |
| C-010 | [26] Gond et al. 2022 | abstract |
| C-011 | Catalan 2006 | full text (arXiv:cond-mat/0510313) |
| C-012 | Barpanda et al. 2013 | abstract |
| C-013 | [18] Xu et al. 2023 (Nature Communications) | full text (publisher PDF); used only for the record check |
