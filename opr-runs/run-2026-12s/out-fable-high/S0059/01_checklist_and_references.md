# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: reactive magnetron sputtering; X-ray reflectometry (XRR); HAADF-STEM with geometric phase analysis (GPA); STEM-EELS composition profiling; angular-dependent transverse magnetoresistance (ADMR) on Hall bars at high field; a Fuchs-Sondheimer estimate of current division in a metallic bilayer.

Ad hoc items were written for the three techniques the headline rests on: ADMR used to assign a magnetoresistance to an orbital current from a particular interface (P-17 to P-21), EELS used to decide on interfacial oxidation and bonding (P-22), and the current-division model (P-23). No ad hoc items were written for sputtering, XRR or GPA, which carry no headline claim.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (amplitude extraction, current division) described well enough to repeat? | C-AVAILABILITY 2 | p. 8, Fig. 3; SI-3 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | roughness values; Fig. 3; resistivities; current shares |
| P-4 | Are uncertainties carried into derived quantities (current shares, normalised amplitudes)? | C-UNCERTAINTY 2 | SI-3; Fig. 3 |
| P-5 | Is the calibration of thickness, resistivity and angle described? | C-UNCERTAINTY 3 | SI-1, SI-3 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | pp. 6-10 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | pp. 8-10 |
| P-8 | Is each processing step between raw Rxy(α) and Fig. 3 described well enough to repeat? | C-PROCESSING 1 | p. 8; Fig. 3 |
| P-9 | Are the unprocessed data shown alongside the processed result? | C-PROCESSING 2 | Fig. S1 against Fig. 3 |
| P-10 | Do the features the claims rest on survive reasonable changes to the processing? | C-PROCESSING 3 | Fig. 3 |
| P-11 | For the headline interpretations, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | pp. 9-10 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | pp. 9-10 |
| P-13 | Does each statement in the abstract and conclusion correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; conclusion |
| P-14 | Are the same samples and values given everywhere, with data shown for every sample named? | C-CONSISTENCY 1 | p. 4; SI-2; Figs. 2, 3, S1 |
| P-15 | Can the derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | SI-3; p. 9 |
| P-16 | Does each figure show what the text says, with axes and labels that allow a check? | C-CONSISTENCY 3 | Figs. 1-3, S1, S2 |
| P-17 | Is a reference sample without the antiferromagnet (same metals on the bare substrate) measured, so that magnetoresistance of the metal layers themselves at 11 T can be separated from the part due to CoO? | ad hoc; benchmark C-006 (MgO//Pt control used to subtract ordinary magnetoresistance at 11 T) | Figs. 2, 3, S1 |
| P-18 | Is the field dependence measured, so that a component that saturates above the spin-flop field is separated from one that keeps growing with field? | ad hoc; benchmark C-001 (field-dependent ADMR, hysteretic part saturating at 9 T, sinusoidal part growing with field) | Figs. 2, 3 |
| P-19 | Is the layer-thickness dependence analysed against what an interfacial source and a bulk source each predict (constant or shunted ratio against growth with thickness)? | ad hoc; benchmark C-010 (ratio constant, then falling with thickness, read as interfacial), C-001 (thickness series on one device) | Fig. 3; p. 9 |
| P-20 | Is the candidate source isolated by a control stack: the same Cu/CoO interface with a capping layer that has no strong spin-orbit coupling, and stacks lacking each interface in turn? | ad hoc; benchmark C-004 (SiN-capped Cu/CoO/Co with SiN/Cu/Co and SiN/CoO/Co controls), C-003 (MgO-capped Cu control) | pp. 9-10 |
| P-21 | Are number of devices, repeat scans and stability over time reported when reproducibility and stability are claimed? | ad hoc; unverified judgement (no benchmark source opened); overlaps C-STATISTICS 1 | abstract; SI-1 |
| P-22 | When interfacial oxidation or bonding is asserted or excluded, is it probed by a chemically sensitive measurement (edge fine structure, depth-resolved photoemission) with stated spatial resolution? | ad hoc; benchmark C-004 (XPS depth profiles resolving oxide species near the CoO interface) | SI-4; pp. 9-10 |
| P-23 | Is the current division taken from measured sheet resistances of the actual stacks, or is the model validated against them? | ad hoc; unverified judgement (no benchmark source opened beyond the paper's own model references) | SI-3; p. 9 |
| P-24 | Number of independent samples and devices behind each result | C-STATISTICS 1 | Figs. 2, 3, S1 |
| P-25 | Were the choices of which data to show or leave out disclosed? | C-STATISTICS 3 | Fig. 3 (5 nm absent); "representative" XRR |
| P-26 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Figs. 2, S1 |

Core-card items dropped as plainly not applicable: C-CONTROLS 2 (randomisation and blinding; no allocation or scoring step exists in this design), C-STATISTICS 2 (significance thresholds; none are used), C-EVIDENCE 4 (values beyond established limits; none is quoted), C-CONSISTENCY 4 (separate measurements, separate data) is kept inside P-16: Fig. 2(b)-(d) and Fig. S1(a), (d), (g) are the same data by design and are presented as such.

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on the 38 references that have a DOI or arXiv identifier (identifiers found through Crossref's bibliographic search, then verified by the script). All 38 records match. Notices: Ref. [29] carries a correction entry on its Crossref record (content of the correction not read; the publisher's site could not be reached). Ref. [37] (CRC Handbook) has no identifier and was not checked.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Schmitt et al., Science 393, 76 (2026) | Main outside support for the headline: the CoO/Cu* signal that the trilayer is compared with; the assignment of the signal to orbital magnetoresistance; the origin of the sinusoidal component | pp. 3-4, 6, 7-10 | matches | none found | high |
| [22] Go et al., PRB 103, L121113 (2021) | Theoretical basis: oxygen on Cu produces a large orbital Rashba effect | pp. 4, 9, 10 | matches | none found | high |
| [17] Ding et al., PRL 125, 177201 (2020) | Sole support for "no large orbital current in pure Cu"; one of several for OREE at Cu/CuOx | pp. 3, 4, 9 | matches | none found | high |
| [36] Ding et al., Nat. Commun. 16, 9239 (2025) | Cited for the absence of a CuO layer at Cu/Pt; bears directly on the Cu/CoO interface as a source | p. 10 | matches | none found | high |
| [29] Baldrati et al., PRL 125, 077201 (2020) | Basis of the CoO/Pt reference measurement: spin-flop field, hysteretic and sinusoidal components | p. 6 | matches | correction on record | high |
| [38] Gall, J. Appl. Phys. 119, 085101 (2016) | Source of a number: ℓCu = 39 nm | SI-3 | matches | none found | high |
| [39] Dushenko et al., Nat. Commun. 9, 3118 (2018) | Source of a number: ℓPt = 10 nm | SI-3 | matches | none found | high |
| [37] CRC Handbook, 85th ed. (2004) | Source of numbers: bulk resistivities of Cu and Pt | SI-3 | not checked | not checked | medium |
| [34], [35] Fuchs (1938); Sondheimer (2001 reprint) | Basis of a method: thin-film resistivity model | p. 8; SI-3 | match | none found | medium |
| [33] Grzybowski et al., PRB 107, L060403 (2023) | One of two supports for the hysteretic component in CoO/Pt | p. 6 | matches | none found | medium |
| [16] Ding et al., PRL 128, 067201 (2022) | One of several supports for OREE at interfaces; orbital Rashba-Edelstein magnetoresistance | p. 3 | matches | none found | medium |
| [30]-[32] | Basis of a method: transverse SMR probes the Néel vector | p. 6 | match | none found | medium |
| [12], [13] | Background on the orbital Hall effect; relevant to whether Pt is only a spin source | p. 3 | match | none found | medium |
| [23], [24] | Two of several supports for OREE at Cu/CuOx | p. 4 | match | none found | low |

Background, low priority: [1]-[11], [14], [15], [18]-[20], [25]-[28]. All records match; none carries a notice. Ref. [6] is cited with the year 2026 and its Crossref record gives the online publication year 2025 for the same volume and page; this is not a mismatch of substance.

Incomplete or placeholder citations: none found. Refs. [25], [26], [31] and [38] are given without article numbers (volume and year only).

Relevant work not cited: none that I can name with a source opened in this run. Note that Ref. [36], which the paper does cite, reports on the unoxidised Cu/CoO interface as a source of orbital torque; the paper cites it only in another connection (see `04_references/ref_36.md`).
