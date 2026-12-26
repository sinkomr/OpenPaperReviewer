# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: every core card in `references/checklists/INDEX.md` (all seven apply; none dropped, because the paper is an empirical study with processed image data and derived quantities), plus ad hoc items for the techniques the headline rests on. There are no user concerns (standard review).

### Core cards

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, and where? | Data availability statement (p. 8); Figs. 2-3, S1-S7 |
| P-2 | C-AVAILABILITY 2 | Is the analysis code available, or described well enough to repeat? | Efficiency metric (Fig. 1c); pyGTM code (SI S2C) |
| P-3 | C-UNCERTAINTY 1 | Does each reported quantity (efficiency, λ of maximum, absorption values) carry an uncertainty, and is its origin stated? | Figs. 2a, 3; Table II |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried through into derived comparisons (shift of the maximum from the TO position; LO-TO versus efficiency)? | Sec. III; Table II |
| P-5 | C-UNCERTAINTY 3 | Is calibration described: FEL wavelength and pulse energy, polarisation state, the metric's zero level? | Sec. II |
| P-6 | C-CONTROLS 1 | Is there a comparison in which the claimed switching should be absent, and is it absent there? | Phonon attribution, Secs. III-IV |
| P-7 | C-CONTROLS 2 | Were randomisation, blinding or fixed analysis rules used? | ROI choice, extrema selection |
| P-8 | C-CONTROLS 3 | Is each ordinary alternative (heating, optical-field effects, direct interaction with GdFeCo, sample-to-sample variation) tested by a measurement rather than argued? | Sec. III; Abstract |
| P-9 | C-PROCESSING 1 | Is each processing step from image to efficiency described so that it can be repeated? | Fig. 1c; Sec. II |
| P-10 | C-PROCESSING 2 | Are raw (unprocessed) images shown for the key results? | Figs. S1-S7 |
| P-11 | C-PROCESSING 3 | Do the features survive reasonable changes in ROI, extrema choice and other processing choices? | Figs. 2a, 3 |
| P-12 | C-EVIDENCE 1 | Is the evidence for each tier-3 claim stronger than for routine ones? (No claim is tier 3; the question is answered per tier-2 headline claim.) | Headline claims |
| P-13 | C-EVIDENCE 2 | Does more than one independent kind of measurement support each headline claim? | Headline claims |
| P-14 | C-EVIDENCE 3 | Does each conclusion in the abstract and the conclusions match a result in the body at the same strength? | Abstract; Sec. IV |
| P-15 | C-EVIDENCE 4 | Does any value exceed an established limit (e.g. efficiency, absorption, reflectance)? | Figs. 2-3; Table II |
| P-16 | C-CONSISTENCY 1 | Are the same samples and values given everywhere (text, tables, figures, supplement)? | Table I, Table II, Fig. 3, text |
| P-17 | C-CONSISTENCY 2 | Can the derived numbers (shifts, ratios, Table II entries) be recomputed from the plotted data? | Table II; Fig. 3 |
| P-18 | C-CONSISTENCY 3 | Do the figures show what the text says (axes, units, scale bars, sample named)? | Figs. 1-3 |
| P-19 | C-CONSISTENCY 4 | Do separate measurements show different data? | Figs. 2-3, S1-S7 |
| P-20 | C-STATISTICS 1 | Is the number of independent samples stated, with the unit of replication? | Sec. II; Figs. 2-3 |
| P-21 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties? | Sec. III; Table II |
| P-22 | C-STATISTICS 3 | Are the choices that affect the result (which wavelengths, which tracks, which extrema) disclosed? | Sec. III; Table II |
| P-23 | C-STATISTICS 4 | Is the scatter consistent with the stated measurement? | Figs. 2a, 3 |

### Ad hoc items

Techniques used by the paper: (1) mid-IR free-electron-laser excitation with helicity-resolved Faraday-microscopy readout of GdFeCo switching; (2) transfer-matrix optical simulation of a layered stack with phonon-resonant substrates (pyGTM); (3) phonon spectroscopy parameters (TO/LO positions, LO-TO splitting) used as interpretive variables; (4) attribution of switching to circularly polarised phonons versus heating. Ad hoc items are written for techniques 1, 2 and 4.

| Item | Source | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | ad hoc | Are the pulse energy, spot size, repetition rate and sample temperature reported for each wavelength, and are the spectra compared at the same fluence (or is the fluence dependence shown)? A spectral comparison of switching efficiency is only meaningful if excitation conditions are held fixed or normalised, because heating and repetition rate change the efficiency. | Ref. 12 (Fennema et al., APL 128, 112403; arXiv:2509.01480), Figs. 3 and 4 and text: 25 versus 50 MHz and 400 K change the efficiency; opened in this run. | Sec. II; Figs. 2a, 3 |
| P-25 | ad hoc | Is the noise floor of the peak-to-valley switching metric established (what value does a non-switching or demagnetised state give), and are values near it distinguished from switching? | Ref. 12, Supplement, notes on extrema selection and underestimated error bars; opened in this run. | Fig. 1c; low-efficiency points in Figs. 2a, 3 |
| P-26 | ad hoc | Is there a control sample in which the substrate has no phonon absorption in the pumped range, measured under the same conditions? | Ref. 11 (Davies et al., Nature 628, 540; arXiv:2305.11551), where a silicon-substrate control shows no switching; opened in this run. | Phonon attribution |
| P-27 | ad hoc | Is the optical model validated against measured reflectance of the actual stacks, and is the sensitivity of the energy-deposition result to the fitted film permittivity shown? | Judgement; the pyGTM method paper (ref. 33) was not opened: unverified judgement. | SI S2, Fig. S8; Figs. 2b,c, 3 |
| P-28 | ad hoc | Is the heating explanation tested by a thermal model or a measurement (spacer-thickness or temperature dependence of the spectrum near a TO mode)? | Ref. 11 (Si3N4 thickness 5-50 nm at one wavelength) and Ref. 12 (400 K spectrum); opened in this run. | Sec. III |

## Part B: Reference triage

Identifiers were not printed in the paper's reference list. For each reference below the DOI was found by a Crossref bibliographic query in this run and passed to `verify_citations.py`; the script found a matching record for all 30 identifiers checked (first author, year, title). Only record matching was done; no source's content was read at this stage except where Phase 4 says so.

### References the argument leans on

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] Davies et al., Nature 628, 540 (2024); arXiv:2305.11551 | Basis of the mechanism; source of the "20 mT" field estimate, the Si3N4-spacer result and the heating remark; the earlier finding that efficiency follows absorption | Intro p. 1; p. 2; p. 3; p. 7-8 | matches (doi:10.1038/s41586-024-07200-x) | none found | high |
| [12] Fennema et al., Appl. Phys. Lett. 128, 112403 (2026); arXiv:2509.01480 | Basis of the transient-grating method; source of "increased sample heating was found to reduce the switching efficiency" (as quoted in the paper); the same Al2O3 sample reappears | Intro; p. 2; p. 3; p. 7 | matches (doi:10.1063/5.0300298) | none found | high |
| [2] Juraschek and Spaldin, Phys. Rev. Mater. 3, 064405 (2019) | Theoretical basis of Eq. (2) (phonon magnetic moment) | p. 6 | matches | none found | medium |
| [39] Juraschek, Phys. Rev. Mater. 1, 014401 (2017) | Theoretical basis of Eq. (2) | p. 6 | matches | none found | medium |
| [38] Yu and Cardona, Fundamentals of Semiconductors (2010), p. 294 | Basis of Eq. (1) (LO-TO splitting and Born charge) | p. 6 | not checked (book, no identifier) | not checked | medium |
| [33], [34], [35] Passler and Paarmann (2017, erratum 2019); Passler, Jeannin, Paarmann (2020) | Basis of the simulation method (pyGTM) | p. 3; SI S2 | match | [33] carries a correction, which is [34] and is cited by the paper | medium |
| [13]-[31] phonon data: Materials Project technical reports mp-2657, mp-6930, mp-3731, mp-3614, mp-2133, mp-1265, mp-1143 [13, 16, 18, 21, 24, 28, 30]; Schöche 2013 [14], Kanehara 2015 [15], Zeidler 2013 [17], Barker and Loudon 1967 [19], Nogueira 2022 [20], Glinšek 2012 [22], Miller and Spitzer 1963 [23], Bundesmann 2004 [25], Calzolari and Nardelli 2013 [26], de Peres 2019 [27], Lockwood 2020 [29], Schubert 2000 [31] | Source of the TO/LO positions in Table I and (per the SI) of the substrate permittivities in the simulation | Table I; SI S2 | [14], [15], [17], [19], [20], [22], [23], [25], [26], [27], [29], [31] match; Materials Project reports not checked (database entries; they are computed data) | none found | medium |
| [36] Yariv, Photonics (2007); [37] Damas et al., Phys. Rev. Lett. 137, 036704 (2026) | Source of the P_loss expression | p. 3 | [37] matches; [36] not checked (book) | none found | low |

### Background (low priority)

[1], [3], [4], [6], [7], [9], [10], [40], [41] and [32] (Oepts et al., FELIX facility, 1995, not checked: no identifier) support background statements and the anharmonicity discussion; all checked ones have matching records and no notices. [5] (Yang et al., Phys. Rev. Lett. 134, 196905, 2025) and [8] could not be treated alike: [5] was not found by a Crossref query (not checked). [8] (Soriano and Chudnovsky, Europhys. Lett. 153, 26002, 2026) has a matching record; its abstract (Crossref) describes dislocation-induced magnetisation reversal through the Barnett effect in a cobalt film and does not mention phonon-driven effective fields of tens of tesla, for which it is cited together with [6] and [7] (p. 1). This is recorded as an open question (Q-12); the reference is background for the introduction only and is not on the reading list.

### Incomplete or placeholder citations

None found: every citation number in the text has an entry. Reference [16], [18], [21], [24], [28], [30] are database reports (Materials Project) cited for phonon frequencies; their dates and report numbers are given but no experimental source is named for the TO/LO frequencies used.

### Relevant work not cited

None named: no specific source could be identified that a reader would expect and that is verifiable here.
