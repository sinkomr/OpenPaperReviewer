# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources of the items: the seven core cards (every question kept; none plainly fails to apply), no user concerns (standard review), and ad hoc items for the techniques the headline rests on.

**Techniques the paper uses.** Pulsed laser deposition; X-ray θ–2θ scans and pole figures; P–E and PUND measurements on W/YHO/LSMO capacitors; AFM topography under tip bias; conductive AFM; PFM spectroscopy; HAADF-STEM with lattice-parameter mapping; STEM-EELS of the Mn L2,3 edge; STEM-EDS.

**Ad hoc items were written for:** PFM spectroscopy (P-23, P-24), biased-tip scanning and c-AFM at high field (P-25), the EELS Mn L3/L2 ratio (P-26), STEM lattice-parameter mapping against XRD (P-27) and the XRD phase assignment (P-28). No ad hoc item was written for PLD growth, P–E/PUND or EDS: the headline does not turn on a technique-specific point there, and the core cards cover them.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis code available, or the analysis described in enough detail to write it again? | C-AVAILABILITY 2 | roughness and height analysis (Figs. 2–4); EELS ratio and lattice maps (Fig. 5) |
| P-3 | Does each reported quantity carry an uncertainty, and does the paper say how it was obtained? | C-UNCERTAINTY 1 | Pr, roughness, height difference, L3/L2 ratios, lattice-parameter SDs, thicknesses in Fig. S6 |
| P-4 | Are uncertainties propagated into derived quantities, including calibration and model assumptions? | C-UNCERTAINTY 2 | L3/L2 ratio to oxidation state; lattice-parameter SD to oxidation-state homogeneity |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | AFM height, c-AFM current, STEM image scale, EELS energy scale |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown to be absent there? | C-CONTROLS 1 | ferroelectric against leaky region (Figs. 2, 3); pristine against scanned (Figs. 4, 5) |
| P-7 | Were steps taken to stop expectations shaping the data: randomized order, blinding, or an analysis fixed in advance? | C-CONTROLS 2 | choice of SPM regions, EELS regions and representative images |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | mechanism claims, pp. 10–12 |
| P-9 | Is each processing step between raw data and plotted result described well enough to repeat? | C-PROCESSING 1 | AFM flattening and roughness; EELS background and fitting; lattice-parameter extraction |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | EELS spectra (none shown); c-AFM line traces |
| P-11 | Do the features a claim rests on survive reasonable changes to processing? | C-PROCESSING 3 | L3/L2 ratio against window and fit; lattice SD |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | leakage attributed to electrons released by oxygen evolution |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and final section match a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract and conclusion |
| P-15 | Does any value lie beyond an established limit or far beyond values reported by others, without comment? | C-EVIDENCE 4 | applied fields in SPM and in Fig. S5; current density at the tip; L3/L2 values |
| P-16 | Are the same samples, values and units given everywhere they appear? | C-CONSISTENCY 1 | sample lists; L3/L2 values; roughness values; lattice parameters; remedy description |
| P-17 | Can the quoted statistics and derived numbers be reproduced from the values given? | C-CONSISTENCY 2 | d-spacings from 2θ; yields; thickness change |
| P-18 | Does each figure show what the text says it shows, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 2E, 2H, 3H, 3I, 4B, 4C, 5D, S3, S5 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3H and 3I; Fig. 1G and 6F; Figs. 5C and S7A |
| P-20 | Is the number of independent samples stated for each result, with the unit of replication named? | C-STATISTICS 1 | films, capacitors, SPM regions, lamellae, EELS regions |
| P-21 | Are conclusions based on effect sizes with uncertainties, and are analysis choices (exclusions, representative examples, comparisons) disclosed? | C-STATISTICS 2 and 3 | yield comparison; choice of regions |
| P-22 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Fig. 5D and 5G error bars against region-to-region spread |

Items 2 and 3 of the statistics card are merged in P-21 because the paper applies no significance test, so the two questions meet in one place: how the comparisons were chosen and sized.

### Ad hoc items

| Item | Question | Technique | Benchmark | Where it applies |
|---|---|---|---|---|
| P-23 | Are the hysteretic PFM loops separated from charge injection, electrostatic and electrochemical-strain responses, which give phase reversal and butterfly loops on non-ferroelectric films? | PFM spectroscopy | C-007 (full text), C-008 (abstract) | Fig. 4C, 4D |
| P-24 | Where bias changes the topography, is the irreversible surface or sub-surface electrochemistry characterized before the electromechanical response is read as polarization? | PFM and biased scanning | C-007 (full text) | Figs. 4A–D |
| P-25 | Is field-driven electroforming or breakdown (vacancy creation, O2 evolution at the anode, Joule heating) separated from a sample-specific mechanism, through polarity, threshold statistics and the field relative to the breakdown field? | biased-tip scanning, c-AFM | C-009 (abstract), C-003 (full text of the preprint) | Figs. 2, 3; p. 12 |
| P-26 | Is the L3/L2 ratio converted to an oxidation state with a stated calibration and the same extraction procedure, with its precision and with beam and thickness effects considered? | STEM-EELS | C-001 (abstract), C-011 (full text), C-012 (full text) | Fig. 5D, 5G; p. 10 |
| P-27 | Do the STEM lattice parameters agree with XRD, is their precision stated, and are scan distortions excluded as the source of the spread? | STEM lattice mapping | C-010 (full text) | Fig. 5E–F, 5H–I; Fig. 1A |
| P-28 | Does the diffraction evidence separate a rhombohedral phase from an orthorhombic phase with a rhombohedral distortion? | XRD pole figures | C-004 (full text), C-006 (full text) | Fig. 1A–C, Fig. S1 |

Every benchmark source was opened in this run at the access level shown; none is an unverified judgement. C-001, C-008 and C-009 were read as abstracts only, so the items that use them lean on what those abstracts state and no further.

## Part B: Reference triage

Record checks were made with the method's record lookup (Crossref) on the 33 distinct references that have a DOI. All 33 records match on first author, year and title; no correction, expression of concern or retraction was reported on any of them.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Nukala et al., Science 2021 | Theoretical basis: oxygen exchange between LSMO and the hafnia layer during switching; one of two supports for "coupled redox system" and "reservoir of oxygen vacancies" | pp. 2 (intro), 12 (discussion, twice) | matches (doi:10.1126/science.abf3789, found by title; the paper's entry gives no journal name and no DOI) | none | high |
| [34] Shao et al., Nano Lett. 2024 | Same role as [25]; second support | pp. 2, 12 | matches | none | high |
| [37] Varela et al., Phys. Rev. B 2009 | Basis of the method for the L3/L2 ratio, from which the oxidation-state claims follow | p. 10 | matches | none | high |
| [10] Wei et al., Nat. Mater. 2018 | Basis of the rhombohedral assignment from the 3:1 multiplicity of {111} spacings; "wake-up free" | pp. 2, 4, 8 | matches | none | medium |
| [11] Nukala et al., Ferroelectrics 2020 | Second support for the rhombohedral assignment and for "wake-up free" | pp. 2, 4, 8 | matches | none | medium |
| [8] Yun et al., Nat. Mater. 2022 | The nearest prior system (Y-doped HfO2 on LSMO/STO); cited for polarization values, polar phases, PLD growth and "wake-up free" | pp. 1, 2, 8 | matches | none | medium |
| [33] Zhang et al., Adv. Electron. Mater. 2024 | One of four supports for coupling of switching to vacancy redistribution | p. 2 | matches | none | low |
| [35] Hong, Nat. Mater. 2023 | One of four supports, same sentence; a News & Views item | p. 2 | matches | none | low |
| [36] He et al., Phys. Rev. B 2021 | Volume change with phase transition, with [25] and [34] | p. 2 | matches | none | low |

### Background references

[1], [3]–[7], [9], [12]–[24], [26]–[32]: background, low priority. All with a DOI match their records and carry no notice. [2] has no DOI and no title and was not checked.

### Incomplete, duplicated or placeholder citations

- [2] gives authors and a conference only: no title, no pages.
- [25] gives authors, title, "2021; Vol. 372" and "https://www.science.org": no journal name, pages or DOI.
- [1] and [7] are the same work. [16] and [32] are the same work. [28] and [29] are the same work. The citation ranges in the text ("6–8", "14,28–32", "28,30–32") therefore count fewer distinct sources than they appear to.
- The text says the STEM-EELS sampling is "as described in the Methods section" (p. 10); the Methods hold no such description. This is a missing passage and not a citation, and is recorded here so that it is not lost.

### Relevant work the paper does not cite

- C-007: R. K. Vasudevan, N. Balke, P. Maksymovych, S. Jesse and S. V. Kalinin, "Ferroelectric or non-ferroelectric: Why so many materials exhibit 'ferroelectricity' on the nanoscale", Appl. Phys. Rev. 4, 021302 (2017), arXiv:1701.01128. A reader would expect it, or C-008, wherever off-field PFM loops on an electrochemically active oxide film are read as proof of switchable polarization: it shows such loops on amorphous HfO2.
- C-008: N. Balke et al., "Differentiating Ferroelectric and Nonferroelectric Electromechanical Effects with Scanning Probe Microscopy", ACS Nano 9, 6484 (2015). Same reason.
- C-009: J. J. Yang et al., "The mechanism of electroforming of metal oxide memristive switches", Nanotechnology 20, 215201 (2009). It describes O2 evolution at the anode with physical deformation and Joule heating during electroforming of oxide films, which is the established account of the blistering this paper reports, and it is not discussed.

### Sources opened for this phase

| Citation id | Source | Access |
|---|---|---|
| C-001 | [37] Varela et al., Phys. Rev. B 79, 085117 (2009) | abstract (the publisher page refused the request; the abstract was read from the OpenAlex record) |
| C-002 | [25] Nukala et al., Science 372, 630 (2021) | abstract (OpenAlex record) |
| C-003 | [34] Shao et al., Nano Lett. 24, 1231 (2024) | full text of the preprint arXiv:2106.10837, which carries a different title |
| C-004 | [10] Wei et al., Nat. Mater. 17, 1095 (2018) | full text of arXiv:1801.09008 |
| C-005 | [11] Nukala et al., Ferroelectrics 569, 148 (2020) | full text of arXiv:2005.01809 |
| C-006 | [8] Yun et al., Nat. Mater. 21, 903 (2022) | full text of arXiv:2109.05071 |
| C-007 | Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017) | full text of arXiv:1701.01128 |
| C-008 | Balke et al., ACS Nano 9, 6484 (2015) | abstract (OpenAlex record) |
| C-009 | Yang et al., Nanotechnology 20, 215201 (2009) | abstract (OpenAlex record) |
| C-010 | Yin et al., arXiv:2508.21023 (2025) | full text |
| C-011 | Guo et al., Sci. Rep. 7, 7693 (2017) | full text (publisher page) |
| C-012 | Schönewald et al., arXiv:2007.04217 (2020) | full text |
