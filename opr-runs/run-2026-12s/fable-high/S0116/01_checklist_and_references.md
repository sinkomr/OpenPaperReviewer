# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: static synchrotron ARPES (25 eV and 95 eV), resonant photoemission at the Mn L3 edge, pump-probe trARPES (1.55 eV pump, 6.2 eV probe), core-level photoemission (850 eV and 95 eV), and hydrogenation by immersion in aqueous HCl. Ad hoc items were written for four of them: intensity comparisons in ARPES, trARPES, core-level photoemission, and the hydrogenation step. No ad hoc item was written for resonant photoemission, which the paper uses only qualitatively on one sample.

Core items dropped: C-CONTROLS item 2 (randomization and blinding), which is not practice in this kind of spectroscopy, with the selection of spectra covered by P-19; C-EVIDENCE item 1 (tier-3 claims), because no claim in the paper is tier 3.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (normalization, background subtraction, fits) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 1g, 3, 4, 5 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | gaps (p. 4), decay constants (Fig. 3), spectral-weight ratios (p. 4), binding-energy shifts (p. 5) |
| P-4 | Are uncertainties carried into derived quantities (gap differences, changes in decay time, intensity ratios)? | C-UNCERTAINTY 2 | p. 4 |
| P-5 | Is the calibration of each instrument described (Fermi-level reference, binding-energy scale, pump fluence)? | C-UNCERTAINTY 3 | Methods p. 2; Fig. 5 |
| P-6 | Is there a comparison in which the claimed hydrogen effect should be absent, and is it shown to be absent there (for example two cleaves or two crystals of the same as-grown material; an immersed sample after hydrogen release)? | C-CONTROLS 1 | every as-grown against hydrogenated comparison |
| P-7 | Is each ordinary alternative to the headline interpretation tested by a measurement and not only argued against? | C-CONTROLS 3 | pp. 2 to 6 |
| P-8 | Is each processing step between raw data and figure described (normalization of EDCs, Shirley subtraction, definition of I0, integration windows)? | C-PROCESSING 1 | Figs. 1g, 3, 4, 5 |
| P-9 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Figs. 1g, 4, 5 |
| P-10 | Do the features the claims rest on survive reasonable changes of processing (choice of normalization point, of I0, of delay)? | C-PROCESSING 3 | Figs. 1g, 4 |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-12 | Does each conclusion in the abstract and final section correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract; conclusions p. 6 |
| P-13 | Does any quoted or plotted value lie beyond an established limit or far beyond values reported by others, without comment? | C-EVIDENCE 4 | Sb 3d component intensities (Fig. 5c) against reported antisite concentrations |
| P-14 | Are the same samples, compositions, conditions and values given everywhere they appear? | C-CONSISTENCY 1 | Methods, captions, pp. 4 to 6 |
| P-15 | Can the derived numbers be reproduced from the values given? | C-CONSISTENCY 2 | gap difference, decay-time changes, intensity ratios |
| P-16 | Does each figure show what the text says, with labels that allow a check? | C-CONSISTENCY 3 | Figs. 1g, 3, 4, 5 and their captions |
| P-17 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3 and 4; Fig. 5 |
| P-18 | Is the number of independent samples (crystals, cleaves, positions) stated for each result? | C-STATISTICS 1 | every comparison |
| P-19 | Are the choices that affect the result disclosed: which spectra are shown, which fluence, which delay, which normalization? | C-STATISTICS 3 | Figs. 1g, 3, 4, 5 |
| P-20 | Are conclusions drawn from effect sizes with uncertainties, not from visual differences alone? | C-STATISTICS 2 | spectral-weight changes; gap and decay changes |
| P-21 | Is the scatter in the data what the measurement should give, and are fit uncertainties in keeping with the noise? | C-STATISTICS 4 | Fig. 3 traces and their quoted errors |
| P-22 | When photoemission intensities of two samples or two cleaves are compared, is the normalization stated, and are differences in matrix elements, geometry, surface quality and inelastic background excluded? Photoemission intensity is modulated by the dipole matrix element and is weighted to the layers nearest the surface. | ad hoc (ARPES); benchmark [C-005] | Figs. 1g, 4a, 4b |
| P-23 | Is hydrogen uptake in the measured crystals verified, at the depth probed, by a measurement (mass spectrometry, transport or magnetization on the same crystals)? The cited protocol papers verified it by ToF-SIMS, transport and magnetization. | ad hoc (hydrogenation); benchmark [C-001], [C-002] | Methods p. 2 |
| P-24 | In pump-probe comparisons between samples, are excitation conditions (fluence, spot, absorbed density) the same or scanned? Population decay times depend on the excited distribution [C-006]; that transient amplitudes grow with the excitation density is the reviewer's reasoning. | ad hoc (trARPES); benchmark [C-006] | Figs. 3, 4c, 4d |
| P-25 | Is the transient signal normalized by a quantity that is well defined at the energy where it is quoted (ΔI/I0 above EF, where I0 is near zero)? | ad hoc (trARPES); unverified judgement: no benchmark source for this specific point was found in this run | Figs. 3, 4c, 4d |
| P-26 | Is the quantity called the band gap measured between band edges, with an uncertainty compared with the energy resolution? | ad hoc (trARPES); unverified judgement | p. 4, Fig. 3 |
| P-27 | Are core-level components supported by a stated fit (line shapes, constraints on spin-orbit ratio and splitting, background), with the binding-energy reference given? | ad hoc (XPS); benchmark [C-007] | Fig. 5, p. 5 |
| P-28 | Are surface contamination and overlapping lines checked (survey spectrum; O 1s, which lies in the Sb 3d5/2 window; C 1s; Cl 2p after HCl treatment)? | ad hoc (XPS); benchmark [C-008] for reporting practice; the O 1s overlap itself is unverified judgement (reviewer's recollection, no source opened) | Fig. 5c |
| P-29 | Where depth sensitivity is used as an argument, is it quantified with the electron mean free path at each kinetic energy and the layer positions? | ad hoc (XPS); benchmark [C-005] (universal curve) | p. 6, Fig. 5d |

Benchmark sources for the ad hoc items (opened in this run unless stated):
- [C-001] A. N. Tamanna et al., Nature Communications 15 (2024), doi:10.1038/s41467-024-53319-w, full text.
- [C-002] H. Deng et al., Nature Communications 13 (2022), doi:10.1038/s41467-022-29957-3, full text.
- [C-005] J. A. Sobota, Y. He, Z.-X. Shen, arXiv:2008.02378 (published as Rev. Mod. Phys. 93, 025006 (2021)), full text of the arXiv version.
- [C-006] F. Boschini, M. Zonno, A. Damascelli, arXiv:2309.03935 (published as Rev. Mod. Phys. 96, 015003 (2024)), full text of the arXiv version.
- [C-007] G. H. Major et al., Practical guide for curve fitting in x-ray photoelectron spectroscopy, J. Vac. Sci. Technol. A 38, 061203 (2020), doi:10.1116/6.0000377, abstract only.
- [C-008] D. R. Baer et al., Practical guides for x-ray photoelectron spectroscopy: First steps in planning, conducting, and reporting XPS measurements, J. Vac. Sci. Technol. A 37, 031401 (2019), doi:10.1116/1.5065501, abstract only. The record carries a publisher erratum (doi:10.1116/6.0000822); its content was not opened.

## Part B: Reference triage

Record check: all 36 references were looked up by DOI with `verify_citations.py` (Crossref); all 36 records match in first author, year and title or venue. No correction, expression of concern or retraction was reported on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Tamanna et al., Nat. Commun. 15 (2024) | Sole source of the hydrogenation effect in MST (carrier density, FM to AFM), of the growth and the protocol; source of the dangling-bond site proposal | pp. 1, 2, 4, 5 | matches | none | high |
| [26] Deng et al., Nat. Commun. 13 (2022) | Basis of the hydrogenation protocol; support for H+ coordination near Te | pp. 2, 5 | matches | none | high |
| [9] Xiong et al., Materials 16 (2023) | Theoretical basis of the defect argument: acceptor defects, charged MnSb antisites, formation energies by growth condition; orbital character | pp. 1, 2, 4, 5 | matches | none | high |
| [10] Liu et al., Phys. Rev. X 11, 021033 (2021) | Source of the antisite concentrations (15 %, 40 %); link between antisites, magnetism and gap | pp. 1, 4 | matches (cited with article number "21033") | none | high |
| [35] Xi et al., J. Phys. Chem. Lett. 13 (2022) | Comparison value for the trARPES gap | p. 4 | matches | none | medium |
| [11] Hu et al., ACS Nano 18, 738 (2024) | Second source for antisite concentrations and FM/AFM by stoichiometry | p. 1 | matches | none | medium |
| [8] Li et al., Sci. China Mater. 65, 477 (2022) | Mn 2p component assignment; Mn-rich samples favour FM | pp. 1, 5 | matches | none | medium |
| [36] Iwanowski et al., J. Alloys Compd. 491, 13 (2010) | Mn 2p component assignment (MnTe) | p. 5 | matches | none | medium |
| [32] Zhao et al., Nat. Commun. 7, 10957 (2016) | Expectation that electron doping shifts the chemical potential | p. 2 | matches | none | medium |
| [30], [31] | Orbital character of valence and conduction bands (with [9]) | pp. 2, 4 | match | none | medium |
| [13], [29] | Comparison of the valence-band dispersion with related compounds | p. 2 | match | none | medium |
| [28] Faure et al., Rev. Sci. Instrum. 83 (2012) | trARPES setup and resolution | p. 2 | matches | none | medium |
| [33], [34] | Alkali-metal surface doping and band bending as the contrast case | p. 2 | match | none | low |
| [19] to [21] | Amphoteric behaviour of hydrogen in semiconductors | pp. 1, 4 | match | none | low |

Background, low priority, records match and no notices: [1] to [7], [12], [14] to [17], [22] to [25], [27].

Citation-form errors in the reference list (cosmetic): [2] and [4] are given as "Physical Review X 91" (the records are volume 9, articles 041040 and 041039); [22] is given as "New Series 323, 610" (the journal is Science); [10] and [15] omit the leading zero of the article number; several entries have no page or article number.

### Incomplete or placeholder citations

None. Every citation in the text has an entry in the list.

### Relevant work not cited

None that could be named from a source opened in this run. A search of arXiv (seven queries combining hydrogen or hydrogenation with ARPES or photoemission and magnetic topological materials) found no earlier ARPES study of a hydrogenated magnetic topological material; the search was limited to arXiv titles and abstracts.
