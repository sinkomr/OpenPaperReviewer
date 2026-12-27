# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: Hall/van der Pauw transport; RBS with channeling (random and aligned, two detectors); SIMS; XPS with Ar sputter depth profiling; low-temperature PL; Raman; SRIM/TRIM simulation. Ad hoc items are written for the four that carry a headline claim: Hall, RBS/channeling, XPS, PL. SIMS (one as-implanted profile, used for context), Raman (stated to be qualitative) and SRIM (illustration) carry no headline claim and have no ad hoc items.

No concerns were raised (automated standard review), so there are no `user` items.

### Core cards (all seven apply; none dropped)

| Item | Card | Question (short form) | Where it applies |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, and is the place stated? | whole paper; p. 13–14, SI |
| P-2 | C-AVAILABILITY 2 | Is the analysis described well enough to repeat (RBS fit, substitutional fraction, a-Si depth, Hall analysis)? | pp. 5, 9–11, 13–14; SI pp. 2–5 |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity carry an uncertainty, and is its origin stated? | 47 nm, 177 ± 15 nm, 91 ± 2 %, 89 ± 4 %, 60 %, 90 % |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (activation yield, substitutional density, fractions)? | Fig. 1d, 4a; Table S1 |
| P-5 | C-UNCERTAINTY 3 | Is each instrument's calibration described (RBS energy/depth/charge, SIMS, Hall, XPS, PL)? | pp. 13–14 |
| P-6 | C-CONTROLS 1 | Is there a control in which the effect should be absent? | Hall reference wafers; no control for XPS/PL/RBS features |
| P-7 | C-CONTROLS 2 | Were randomisation, blinding or fixed analysis used? | whole paper |
| P-8 | C-CONTROLS 3 | Is each ordinary alternative to each interpretation tested by a measurement? | pp. 5, 9–10, 12 |
| P-9 | C-PROCESSING 1 | Is every step from raw to plotted data described (RBS normalisation, XPS fits, PL fits, Hall subtraction)? | Figs. 2–4 |
| P-10 | C-PROCESSING 2 | Are raw data shown or available next to processed data? | Figs. 2–4 |
| P-11 | C-PROCESSING 3 | Do the weak features survive reasonable processing choices (e.g. the 220 nm RBS feature, XPS Bi 4f)? | Fig. 3c, 4b |
| P-12 | C-EVIDENCE 1 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | headline claims 9, 10 |
| P-13 | C-EVIDENCE 2 | Does more than one independent measurement support each headline claim? | whole paper |
| P-14 | C-EVIDENCE 3 | Does each abstract and conclusion statement match a result stated no more strongly? | Abstract, Conclusion |
| P-15 | C-EVIDENCE 4 | Is any value beyond an established limit (e.g. carriers vs. Bi atoms, activation vs. earlier work)? | Fig. 1d vs Fig. 4a; ref. 31 |
| P-16 | C-CONSISTENCY 1 | Are the same samples and values given everywhere? | Abstract, text, SI, listing |
| P-17 | C-CONSISTENCY 2 | Can derived numbers be recomputed from the values given? | Table S1; Fig. S1; Fig. 4a |
| P-18 | C-CONSISTENCY 3 | Do the figures show what the text says (axes, units, labels)? | Figs. 1–4, S1 |
| P-19 | C-CONSISTENCY 4 | Do separate measurements show different data? | Fig. 2 (c vs d), Fig. 4 (b vs c) |
| P-20 | C-STATISTICS 1 | Is the number of independent samples stated? | one sample per route and temperature |
| P-21 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties? | 60 % vs 90 %, 91 % vs 89 % |
| P-22 | C-STATISTICS 3 | Are analysis choices (which spectra shown, exclusions) disclosed? | Fig. 2–4, S1 |
| P-23 | C-STATISTICS 4 | Does the scatter fit the measurement? | Fig. 1d, 3e, 4a–c |

### Ad hoc items

Hall/van der Pauw on implanted layers (headline: the 60 %/90 % yields)

- P-24 (ad hoc). Is the Hall sheet density consistent with the independently measured sheet resistance and mobility, and could mixed-sign or multilayer conduction in an implanted-damage layer make the apparent density differ from the active Bi count? Is the carrier sign reported? Applies: Fig. 1d, Fig. S1, Table S1. Benchmark: C-001 (De Souza and Fichtner 1993 combine sheet resistivity, Hall and channeling for implanted Bi), C-004 (Peach et al. 2018, Hall data showing implant-damage p-type carriers); the Hall-factor/mixed-conduction standard practice is textbook material: C-008 (Schroder), unverified judgement.
- P-25 (ad hoc). Is the active carrier count compared with the independently measured Bi in the same layer (substitutional or total) as a consistency check, so that carriers cannot exceed donors? Applies: Fig. 1d vs Fig. 4a. Benchmark: C-001.
- P-26 (ad hoc). Is the activation yield normalised to a measured retained dose and not the nominal fluence, particularly for the sample with 10^16 cm^-2 of prior Si bombardment? Applies: SI S1; p. 5. Benchmark: C-001; C-005 (Holmes et al. 2019, near-surface Bi, SIMS and activation).
- P-27 (ad hoc). Are substrate type, junction isolation and contact behaviour stated, and is replication shown? Applies: p. 13. Benchmark: C-008, unverified judgement.

RBS/channeling (headline: 91 %/89 %, 47/177 nm, buried and surface features)

- P-28 (ad hoc). Are the substitutional fraction, its uncertainty and the denominator (main region vs total Bi) defined and reproducible from the spectra? Applies: p. 9; SI S2. Benchmark: C-002 (Picraux et al. 1972, lattice location of Bi in Si by 1 MeV He channeling) and C-007 (Chu, Mayer, Nicolet), unverified judgement.
- P-29 (ad hoc). For a weak feature outside the main peak: is its area, counting statistics and mass identification (kinematic factor for 1 MeV He at the detector angle) given, and is it shown absent in a spectrum where it should be absent? Applies: Fig. 4b. Benchmark: C-007, unverified judgement.
- P-30 (ad hoc). Is the depth conversion (stopping power, geometry, resolution) and the amorphous-layer depth with its ± 15 nm derivation stated? Applies: p. 5, 7, 10, 14. Benchmark: C-007, unverified judgement.
- P-31 (ad hoc). Is total retained Bi, in all regions, tracked against annealing temperature, so that redistribution can be told from loss? Applies: Fig. 4a, 4c. Benchmark: C-007, unverified judgement.

XPS and PL (headline: no Bi oxide, donor-related signature)

- P-32 (ad hoc). Is the Bi concentration seen by XPS above its detection limit and consistent with the SIMS profile, and can the sputter depth profile (ion mixing, preferential sputtering) resolve the claimed depths? Applies: p. 8; Table S2. Benchmark: none can be opened; unverified judgement from standard XPS practice.
- P-33 (ad hoc). For PL of Bi donor-bound excitons: is the line assigned against a reference, is it clear which part of the Bi profile (peak at ~10^19–10^20 cm^-3 or the diffused tail) emits, and are control spectra shown? Applies: Fig. 3d,e; Fig. S3. Benchmark: C-003 (Peach et al. 2019, D0X in the high-density region and the diffused lower-concentration tail), C-004.

## Part B: Reference triage

Records were checked against Crossref and, for refs. 4, 8, 9 and 15, with `verify_citations.py`. Dates: 2026-12-18.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 31 Holmes et al., Phys. Rev. Mater. 3, 083403 (2019) | comparison and benchmark (64 % activation after Si preamorphization); basis of the amorphous-layer geometry argument; source of "the amorphous/crystalline interface" picture | pp. 2, 5, 7, 9–10, 12 | matches (doi:10.1103/PhysRevMaterials.3.083403) | none found | high |
| 36 De Souza and Fichtner, J. Appl. Phys. 74, 119 (1993) | source of a number (95 % substitutional, 90 % active at 150 keV, 5×10^14 cm^-2) and benchmark for the 90 % here | pp. 2, 5, 10, 12 | matches (doi:10.1063/1.354142) | none found | high |
| 35 Claverie et al., Appl. Phys. A 76, 1025 (2003) | sole outside support for "end-of-range defects act as sinks for mobile impurities", behind headline claim 6 | pp. 2, 10 | matches (doi:10.1007/s00339-002-1944-0) | none found | high |
| 29 Peach et al., Appl. Phys. Lett. 115, 072102 (2019) | one of several supports for interaction of Bi with residual end-of-range defects; benchmark for high-density Bi behaviour | pp. 2, 7 | matches (doi:10.1063/1.5115835) | none found | high |
| 33 Peach et al., Adv. Quantum Technol. 1, 1800038 (2018) | basis of the PL assignment (Si:Bi D0X, implant-damage suppression) | p. 9 | matches (doi:10.1002/qute.201800038) | none found | medium |
| 42 Picraux et al., Phys. Rev. B 6, 1382 (1972) | supports that channeling does not establish electrical contribution | p. 9 | matches (doi:10.1103/PhysRevB.6.1382) | none found | medium |
| 39 Thermo Scientific XPS knowledge base, "Bismuth" web page | basis of the Bi 4f binding energies and the oxide shift | pp. 7–8 | not checked (web page, no identifier; host blocked from this session) | not checked | medium |
| 40 Zatsepin et al., J. Alloys Compd. 829 (2020) | basis of the overlap of non-oxidised Bi binding energies | pp. 7–8 | matches | none found | medium |
| 41 Dharmadhikari et al., J. Electron Spectrosc. 25, 181 (1982) | reference for Bi2O3 binding energy | p. 8 | matches | none found | medium |
| 38 Da Silva et al., J. Appl. Phys. 79, 3453 (1996) | comparison for mobilities in Bi-doped Si | p. 5 | matches | none found | low |
| 27, 28, 30, 32, 34, 37 | background or method (ref. 37 SRIM) | pp. 2, 3, 5 | 27, 29, 30, 34, 37 match; 28 (thesis) and 32 (APS Bulletin abstract) not checked | none found | low |

Background (low priority): refs. 1–3, 5–26. Records match for 1, 3, 4, 5, 6, 7, 8, 9, 10–26 (Crossref and `verify_citations.py`). Ref. 2 has garbled author initials in the list ("Tyryshkin, M., Lyon, A., Astashkin, V. & Raitsimring, M."; the record gives A. M. Tyryshkin, S. A. Lyon, A. V. Astashkin, A. M. Raitsimring), a mismatch in form only. Ref. 15 is cited as "Hu, X." for the statement that Bi's electron-nuclear Hilbert space is 20-dimensional; the record's title concerns "highly tunable ultrafast control of a spin qubit", so whether it supports that sentence was not examined (background). Refs. 28 and 32 and 39 could not be looked up. No notices were found on any record checked.

### Incomplete or placeholder citations

- Ref. 28 is a thesis with no institution; ref. 32 is an APS Bulletin abstract (2022) with no abstract number; ref. 39 has a garbled URL; ref. 4 and ref. 5 lack volume and page forms; ref. 15's author list is "Hu, X." only. No placeholder such as "[ref]" and no in-text citation without a list entry was found.

### Relevant work not cited

None named with confidence.
