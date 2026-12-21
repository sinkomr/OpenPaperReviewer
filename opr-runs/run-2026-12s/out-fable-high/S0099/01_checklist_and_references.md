# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: symmetry (spin-group) analysis; density-functional theory for spin spirals (FLEUR, generalized Bloch theorem, perturbative SOC); pulsed-laser deposition of a BiFeO3 film; lateral piezoresponse force microscopy (PFM); scanning nitrogen-vacancy (NV) magnetometry; polarization-resolved scanning photocurrent (CPGE) measurements; in-plane electric-field poling.

Ad hoc items were written for the three techniques the headline rests on: the CPGE measurement, the NV imaging with poling, and the spin-spiral DFT. None was written for film growth or PFM, which are routine here and carry no headline claim on their own.

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Data availability, p. 12 |
| P-2 | Is the analysis code available, or the analysis described well enough to repeat (DFT inputs; photocurrent fit)? | C-AVAILABILITY 2 | Methods pp. 11–12; Figs. 2d,e, 3c,d |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | 100 meV splitting (p. 3); I_CPGE values and error bars (Figs. 2d,e, 3d); 300 kV/cm |
| P-4 | Are uncertainties carried into derived quantities (I_CPGE and I_linear from the φ fits; peak angles)? | C-UNCERTAINTY 2 | Fig. 2e, Fig. 3d |
| P-5 | Is the calibration described (wave-plate angle and handedness, laser power at the sample, NV field scale, crystal axes of the devices)? | C-UNCERTAINTY 3 | Methods p. 12; Fig. 2b,c |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | CPGE attribution to the cycloid, pp. 4–5 |
| P-7 | Were steps taken against expectation shaping the data (analysis fixed in advance, blind assignment of domain directions)? | C-CONTROLS 2 | Direction assignments in Figs. 2b, 3a; choice of devices |
| P-8 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | CPGE origin; sign reversal on poling |
| P-9 | Is every processing step between raw data and plotted result described (φ fits, extraction of I_CPGE and I_linear, NV image processing)? | C-PROCESSING 1 | Figs. 2b,d,e, 3a,c,d |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Figs. 2d, 3c (raw φ scans shown for four cases only) |
| P-11 | Do the features survive reasonable changes of processing (fit function, definition of I_CPGE)? | C-PROCESSING 3 | Fig. 2e, 3d |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Headline claims 2, 4, 5, 6 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | p-wave polarization is probed by CPGE only |
| P-14 | Does each conclusion in the abstract and summary correspond to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract; summary p. 5 |
| P-15 | Does any value lie beyond an established limit or far beyond earlier reports without comment? | C-EVIDENCE 4 | 100 meV splitting for a spiral of 62 nm period; room temperature against < 77 K |
| P-16 | Are the same samples, directions and values given everywhere? | C-CONSISTENCY 1 | Crystal directions in text and figures; θ range; sample description |
| P-17 | Can the quoted and derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | I_CPGE from Fig. 2d against Fig. 2e, Fig. 3c against 3d; q against the cycloid period |
| P-18 | Does each figure show what the text says, with axes and units that allow a check? | C-CONSISTENCY 3 | Figs. 1e, 2b, 2e, 3a, 3d |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | NV panels of Fig. 2b and Fig. 3a; θ = 90° and 270° traces |
| P-20 | Is the number of independent samples, devices and repetitions stated? | C-STATISTICS 1 | All experimental figures |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Sign of I_CPGE against its error bars |
| P-22 | Are the choices that affect the result disclosed (which device, region and cycle are shown)? | C-STATISTICS 3 | Figs. 2 and 3 |
| P-23 | Is the scatter what the measurement should give, and are guide curves marked as such? | C-STATISTICS 4 | Fig. 2e (triangular line), Fig. 3d (smooth loop) |

Dropped: none. C-STATISTICS 2 is kept in the reduced form of P-21, since the paper uses no significance tests.

### Ad hoc items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-24 | CPGE: does the paper separate the photocurrent of the magnetic order from the helicity-dependent photocurrent that the polar, gyrotropic R3c lattice of BiFeO3 allows by itself, for the same film type, wavelength and geometry? | ad hoc; benchmark [C-001], which reports a circular bulk photovoltaic effect in stripe-domain BiFeO3/DyScO3 films at 405 nm and derives it from the crystal tensor | pp. 4–5, Figs. 2d,e, 3c,d |
| P-25 | CPGE: is there a control in which the magnetic order is absent or changed while the lattice is kept (temperature through the magnetic transition, a film without cycloid)? | ad hoc; benchmark [C-002], which follows the CPGE through the magnetic transition and works in a single spin-helix domain | pp. 4–5 |
| P-26 | CPGE: is the φ dependence decomposed with a stated function into circular (sin 2φ), linear (sin 4φ, cos 4φ) and constant parts, and is I_CPGE defined once? | ad hoc; benchmark [C-001] (circular part scales as sin 2φ; linear part obtained by subtraction) and [C-005] (I_CPGE defined as a difference of the two helicities) | Figs. 2d,e, 3c,d |
| P-27 | CPGE: does the paper derive, from the magnetic symmetry, which tensor components the claimed mechanism allows and which current direction it predicts for each domain? | ad hoc; benchmark [C-002] (states the required light and detection directions from symmetry and DFT) | pp. 3–4 |
| P-28 | NV and poling: are PFM and NV taken at the same location, before and after poling, so that P and q are both measured and not inferred? | ad hoc; benchmark [C-006] (PFM and NV at the same location; in situ switching) | Figs. 2a,b, 3a |
| P-29 | NV: is the cycloid period extracted and compared with the bulk value, and is the handedness measured by a probe that is sensitive to it? | ad hoc; benchmark [C-006] (reports a ≈ 65 nm period from NV); handedness part is unverified judgement | Figs. 2b, 3a; pp. 3–5 |
| P-30 | DFT: are the functional, Hubbard U, structure and band gap stated, and is the result checked against a collinear (q = 0) reference so that the part due to the spiral is identified? | ad hoc; benchmark ref. 41 of the paper [C-012], record confirmed only: unverified judgement | p. 3, p. 11, Fig. 1 |

## Part B: Reference triage

Records were checked with `verify_citations.py` on all 41 references that have, or could be given, a DOI or arXiv identifier (DOIs found through Crossref for those printed without one). Result: 39 match; 2 mismatch on the year only (refs. 2 and 23).

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8, Song et al., Nature 642, 64 (2025) | Sole support for the statement about earlier p-wave magnets and their ordering temperatures; the precedent for using CPGE as the probe | abstract; p. 2 | matches (doi:10.1038/s41586-025-09034-7) | none found | high |
| 10, Priessnitz et al., arXiv:2603.19107 | Theoretical basis ("ferroelectric p-wave magnets"); cited for the abstract's first and last sentences | abstract | matches | none | high |
| 39, Mitscherling et al., arXiv:2603.09736 | Sole support for Eq. (1) | p. 3 | matches | none | high |
| 2, Hellenes et al., arXiv:2309.01607 | Theoretical basis of p-wave magnetism and of the C2⊥T argument | abstract; pp. 2–3 | mismatch: year (arXiv record 2023, latest version 2024; cited as 2024) | none | medium |
| 24, Elcoro et al., arXiv:2606.19254 | Support for the spin-only-group argument | pp. 2–3 | matches | none | medium |
| 9, Yamada et al., Nature 646, 837 (2025) | One of two earlier p-wave reports | p. 2 | matches (doi:10.1038/s41586-025-09633-4) | Author Correction, Nature 648, E3 (2025), doi:10.1038/s41586-025-09861-8; its content was not opened | medium |
| 25, Bhattacharjee et al., PRL 112, 147601 (2014) | Support for the locking of cycloid chirality to P | pp. 2, 4 | matches | none found | medium |
| 26, Meisenheimer et al., Nat. Commun. 15, 2903 (2024) | Support for electric-field switching of the cycloid | pp. 2, 4 | matches | none found | medium |
| 27, Pal et al., Adv. Funct. Mater. e77954 (2026) | Same | pp. 2, 4 | matches | none found | medium |
| 30, Huang et al., Nat. Mater. 23, 898 (2024) | Sole support for "reversal of ferroelectric polarization ... can reverse the chirality of spin cycloids" | p. 2 | matches | none found | medium |
| 28, Wang et al., arXiv:2601.06738 | Background in the paper; reports CPGE on BiFeO3 with the same method | p. 2 | matches | none | medium (raised to the reading list in Phase 2: it reports the cycloid-state CPGE) |
| 29, Husain et al., arXiv:2601.04578 | Background | p. 2 | matches | none | low |
| 41, Kurz et al., PRB 69, 024415 (2004) | Basis of the spin-spiral DFT method | p. 11 | matches | none found | medium |
| 42, Heide et al., Physica B 404, 2678 (2009) | Basis of the perturbative SOC treatment | p. 11 | matches | none found | medium |
| 40, Wortmann et al., FLEUR, Zenodo (2023) | The DFT code | p. 11 | not checked (no identifier printed) | — | low |

Background, low priority: refs. 1, 3–7, 11–23, 31–38. All records match except ref. 23, cited as "From superfluid 3He to altermagnets, arXiv preprint 2411.00717 (2025)": the arXiv record 2411.00717 (first version 2024, titled "From supefluid 3He to altermagnets") now carries the title of ref. 22, "Altermagnetism: an unconventional spin-ordered phase of matter", so refs. 22 and 23 appear to be the published and preprint versions of one work. Ref. 34 is dated 2019 in print and 2018 online; ref. 35 2023 in print and 2022 online; both match.

### Incomplete or placeholder citations

- None in the list. Ref. 40 has no identifier or version.
- No reference is given for the BiFeO3 lattice constant, TN, TC and polarization values (p. 2), for the CPGE relation (p. 4), or for the statement that "the CPGE current is linearly dependent on the spin polarization orientation" (p. 5).

### Relevant work not cited

- D. S. Knoche et al., "Anomalous circular bulk photovoltaic effect in BiFeO3 thin films with stripe-domain pattern", Nat. Commun. 12, 282 (2021) [C-001]. It studies the helicity-dependent photocurrent of 71° stripe-domain BiFeO3 films on DyScO3 under 405 nm light at normal incidence, the system and geometry of this paper, and derives from the R3c crystal tensor a circular photocurrent perpendicular to the net in-plane polarization. A reader would expect it because it bears directly on the origin of the CPGE that this paper attributes to p-wave magnetism.
