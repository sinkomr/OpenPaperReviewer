# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

| Technique | Matters to a headline claim? | Ad hoc items written? |
|---|---|---|
| Photocurrent spectroscopy normalized by a separately measured power spectrum (1PA, 2PA, zero-bias) | yes | yes (P-22 to P-24) |
| Two-photon photocurrent with a tunable femtosecond laser | yes | yes (P-22 to P-24) |
| Zero-bias photocurrent in a vertical graphite/crystal/graphite device, with polarization and power dependence, read as a bulk photovoltaic effect | yes | yes (P-25 to P-28) |
| Photoluminescence, differential reflectance and multi-peak fitting, with assignment to a calculated band structure | yes | yes (P-29) |
| Raman spectroscopy, EDS, XRD, AFM, I-V curves | supporting only | no: covered by the core cards |

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Sec. VI |
| P-2 | Is the analysis code available, or the analysis described well enough to write it again (fits, normalization)? | C-AVAILABILITY 2 | Secs. II D-E, III; Table I; Fig. 2c; Fig. 3d |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | Tables I, II; band gap; PR values; Fig. 3 |
| P-4 | Are uncertainties carried into derived quantities (peak spacing, PR = current / power, assignments)? | C-UNCERTAINTY 2 | Fig. 2c; all PR spectra |
| P-5 | Is the calibration of each instrument described (wavelength, power, polarization, current)? | C-UNCERTAINTY 3 | Appendix 3; Figs. A4-A6 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent there? | C-CONTROLS 1 | 2PA peaks; zero-bias photocurrent; PL features above the gap |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | Secs. III C, III D |
| P-8 | Is each step between raw data and the plotted result described well enough to repeat (dark subtraction, normalization, fitting)? | C-PROCESSING 1 | Secs. II D-E; Figs. 1a, 2a, 3 |
| P-9 | Is unprocessed data shown or available for the headline results (photocurrent before division by power)? | C-PROCESSING 2 | Figs. 2a, 3a |
| P-10 | Do the features a claim rests on survive reasonable changes to the processing (normalization, fit model)? | C-PROCESSING 3 | Fig. 2a peaks; Table I peaks |
| P-11 | For each exceptional claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | shift-current interpretation (H9) |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H3, H5, H9 |
| P-13 | Does each conclusion in the abstract and Sec. IV match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-14 | Does any value lie beyond an established limit (here: a "phonon" energy above the lattice's highest mode)? | C-EVIDENCE 4 | Fig. 2c; Fig. A1 |
| P-15 | Are the same samples, values and units given everywhere? | C-CONSISTENCY 1 | growth method; device lists; Table I against text |
| P-16 | Can quoted derived numbers be recomputed (total transition energies, extinction ratio, slope)? | C-CONSISTENCY 2 | Table II; Appendix 3; Fig. 2c |
| P-17 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 1 to 3, A4 |
| P-18 | Where two panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | 1PA PR in Fig. 1a and Fig. 2a (stated to be the same data); Fig. 3d curves |
| P-19 | Is the number of independent samples or devices stated for each result? | C-STATISTICS 1 | all device results |
| P-20 | Are the choices that affect the result disclosed (which device, which spot, which scans, fit ranges)? | C-STATISTICS 3 | Secs. III A-D |
| P-21 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Figs. 2a, 3a, 3b, 3d |

Dropped as not applicable: C-CONTROLS 2 (randomization and blinding: no allocation or subjective scoring is involved, and the disclosure of analysis choices is covered by P-20) and C-STATISTICS 2 (no significance test is used anywhere in the paper).

### Ad hoc items

| Item | Question | Source and benchmark | Where it applies |
|---|---|---|---|
| P-22 | Is the sub-gap photocurrent shown to grow as the square of the excitation power, the defining test of a two-photon process, with the exponent reported? | ad hoc; benchmark C-008 (abstract read): a two-photon photocurrent is identified by its "nearly perfect quadratic dependence on excitation intensity", and traps change the exponent | Sec. III C; Fig. 2a |
| P-23 | Is the normalization suited to the process (division by power removes the source spectrum only for a linear response), and are the narrow features independent of structure in the laser's own power spectrum? | ad hoc; unverified judgement (logic, checked against the paper's Fig. A5; no outside source) | Sec. II E; Fig. 2a; Fig. A5 |
| P-24 | Is a linear sub-gap response from defect or tail states excluded at the level of the signal, given that defect levels are reported at 1.3 and 2.0 eV? | ad hoc; benchmark C-008 (abstract read): trap and impurity-band absorption alters multiphoton photocurrent | Sec. III C; Fig. 1a; Fig. 2a |
| P-25 | Are bulk and interface (Schottky) contributions to the zero-bias photocurrent separated by a measurement: thickness dependence, a photocurrent map, contact variation or a reversal of the polar axis? | ad hoc; benchmark C-004 (full text read): in vertical heterostructures bulk and interface effects "are comparable" and their separation needs dedicated tests | Sec. III D; Fig. 3 |
| P-26 | Is broken inversion symmetry, with a polar component along the measured current, established for the crystals used? | ad hoc; benchmark C-007 (full text read): "the breaking of inversion symmetry is necessary for the shift current response" | Sec. I; Sec. III C-D |
| P-27 | Is the polarization dependence analysed with the symmetry-allowed response tensor and known crystal axes, after allowing for anisotropic absorption and polarization-dependent optics? | ad hoc; benchmark C-004 (full text read): photocurrent is normalized by the anisotropic absorption before a bulk term is extracted | Fig. 3b-d |
| P-28 | Does the power law discriminate between a shift current and a junction photocurrent? | ad hoc; benchmarks C-007 (full text: shift current "proportional to light intensity") and C-005, C-006 (full text: the linear to square-root transition is reported for shift-current devices and said to agree with a shift-current model) | Fig. 3d |
| P-29 | Are the fitted peak energies robust (number of peaks justified, uncertainties given, spectra compared at one temperature), and is emission above the gap checked against substrate or instrument background? | ad hoc; unverified judgement (no outside source opened) | Fig. 1a; Table I |

## Part B: Reference triage

The record of every reference with a DOI (42 of 44) was looked up with `verify_citations.py` on 2026-12-20, using the DOIs embedded in the PDF's hyperlinks: all 42 match in first author, year and title, and no correction, expression of concern or retraction was returned for any of them. References [4] (a dissertation) and [12] (a product web page) have no DOI.

| Ref | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Oliveira et al., Small Methods 7, 2201358 (2023) | Source of the calculated band structure and gap (2.23 eV bulk, 2.38 eV monolayer) used for every transition assignment; comparison for Raman and PL | Sec. I; Sec. III A-B; Table I; Sec. IV; Appendix 1-2; Figs. A2, A3 | matches | none | high |
| [2] Ghosh et al., Nat. Commun. 17, 5297 (2026) | Comparison for Raman and PL; source for trap states in CuScP2S6 | Sec. I; Sec. III A; Appendix 1 | matches | none | medium (read: it also states a crystal structure) |
| [3] Siebenaller et al., CLEO 2024, JTh2A.1 | With [4], sole support for broken inversion symmetry (space group Cc), strong SHG and the two-fold SHG pattern | Sec. I; Sec. III C; Sec. III D | matches | none | high |
| [4] Siebenaller, PhD dissertation, Ohio State University (2025) | As [3]; also cited for the XRD of the crystals | Sec. I; Sec. II A; Sec. III C-D | not checked (no identifier; repository host not reachable from this run) | not checked | high |
| [5] Tan et al., npj Comput. Mater. 2, 16026 (2016) | Theoretical basis: shift vector and shift current | Sec. I | matches | none | high |
| [6]-[8] | Background on BPVE and shift current | Sec. I | match | none | low |
| [9], [10] | Shift currents arise on ultrafast time scales | Sec. I | match | none | low |
| [11] Sipe and Shkrebtii, PRB 61, 5337 (2000) | Source of a quoted definition of the shift vector | Sec. I | matches | none | medium |
| [13] Chica et al., Inorg. Chem. 60, 3502 (2021) | Basis of the growth method | Sec. II A | matches | none | medium |
| [14] Frisenda et al., J. Phys. D 50, 074002 (2017) | Basis of the micro-reflectance method | Sec. II B | matches | none | medium |
| [15]-[17] | Sulfur vacancies in related thiophosphates | Sec. III A | match | none | low |
| [18] Yan et al., Adv. Funct. Mater. 36, e28961 (2026) | Self-trapped excitons in CuInP2S6 | Sec. III B | matches | none | low |
| [19]-[27] | Exciton enhancement of non-linear susceptibility, offered to explain the 2PA peaks | Sec. III C | match | none | medium |
| [28]-[30] | Two-photon selection rules; dark excitons reachable by 2PA | Sec. III C | match | none | medium |
| [31]-[33] | Future gate-dependent tests | Sec. III C | match | none | low |
| [34]-[36] | Wavelength-dependent sign changes "in other BPVE materials" | Sec. III D | match | none | medium |
| [37]-[39] | "Similar polarization dependent BPVE responses" in other materials | Sec. III D | match | none | medium ([37] read: it addresses bulk against interface response in a vertical device) |
| [38], [40]-[43] | The linear to square-root transition "occurs in other BPVE materials": main outside support for calling the power law characteristic | Sec. III D | match | none | high |
| [44] Georgiev et al., Anal. Chem. 96, 8492 (2024) | Software used for Raman processing | Appendix 1 | matches | none | low |

Background, low priority, records match and carry no notice: [6], [7], [8], [9], [10], [15], [16], [17], [18], [31], [32], [33], [44]. Not checked: [12] (a supplier's web page for the crucible set, no identifier).

### Incomplete or placeholder citations

- None in the list. Reference [10] prints its DOI in place of a page number ("Physical Review Research 6, 10.1103/PhysRevResearch.6.013123 (2024)"); the record gives article number 013123.
- "DFT predicted band structures of Ref.[[1]]" (Table I caption) has doubled brackets.

### Relevant work the paper does not cite

- C-008, C. Wang et al., "Effects of impurity band on multiphoton photocurrent from InGaN and GaN photodetectors", arXiv:2310.17991 (abstract read). It shows the standard test for a two-photon photocurrent, the dependence on excitation intensity, and how traps and impurity bands alter it. A reader would expect a test of this kind behind a "2PA" label in a crystal with reported deep defect levels.
- No other specific omission is named. The reviewer recalls theoretical work predicting that a shift current saturates towards a square-root dependence at high intensity, but did not open a source that states it in this run, so none is cited.

## Citations opened in Phases 1 to 4

| Id | Source | Access | Used for |
|---|---|---|---|
| C-001 | Ref. [3], Siebenaller et al., CLEO 2024, doi:10.1364/CLEO_AT.2024.JTh2A.1 | abstract (Crossref record) | structure and symmetry |
| C-002 | Ref. [2], Ghosh et al., Nat. Commun. 17, 5297 (2026), doi:10.1038/s41467-026-71034-6 | full text | structure; trap states; growth |
| C-003 | Ref. [1], Oliveira et al., Small Methods 7, 2201358 (2023), doi:10.1002/smtd.202201358 | abstract (Semantic Scholar record) | calculated gap |
| C-004 | Ref. [37], Abdelsamie et al., Phys. Rev. Applied 17, 024047 (2022), arXiv:2110.13597 | full text (arXiv) | bulk against interface response |
| C-005 | Ref. [38], Liang et al., Nat. Commun. 14, 4230 (2023), doi:10.1038/s41467-023-39995-0 | full text | power law |
| C-006 | Ref. [41], Zhou et al., Nat. Commun. 15, 501 (2024), doi:10.1038/s41467-024-44792-4 | full text | power law |
| C-007 | Ref. [5], Tan et al., npj Comput. Mater. 2, 16026 (2016), doi:10.1038/npjcompumats.2016.26 | full text | shift-current theory |
| C-008 | Wang et al., arXiv:2310.17991 (2023) | abstract (arXiv) | test for two-photon photocurrent |
| C-009 | Ref. [36], Young and Rappe, PRL 109, 116601 (2012), arXiv:1202.3168 | abstract (arXiv) | sign of shift current against frequency |
| C-010 | Ref. [4], Siebenaller, PhD dissertation, Ohio State University (2025) | none | structure and symmetry (unverified) |
| C-011 | Ref. [40], Zhang et al., Appl. Phys. Lett. 120, 013103 (2022), doi:10.1063/5.0074371 | abstract (Crossref record; read in Phase 7) | power law |
| C-012 | Ref. [42], Qiao et al., Light Sci. Appl. 14, 22 (2025), doi:10.1038/s41377-024-01691-z | full text (main text; supplement not read) | power law |
| C-013 | Ref. [34], Cook et al., Nat. Commun. 8, 14176 (2017), doi:10.1038/ncomms14176 | full text | sign change |
| C-014 | Ref. [15], Mushtaq et al., J. Phys. Chem. Lett. 14, 3527 (2023), doi:10.1021/acs.jpclett.3c00348 | abstract (Semantic Scholar record) | background on the material family |
| C-015 | Ref. [18], Yan et al., Adv. Funct. Mater. 36, e28961 (2026), doi:10.1002/adfm.202528961 | abstract (Semantic Scholar record) | self-trapped excitons in CuInP2S6 |
| C-016 | Ref. [43], Zhou et al., Adv. Funct. Mater. 36, e76098 (2026), doi:10.1002/adfm.76098 | abstract (Semantic Scholar record) | power law |
