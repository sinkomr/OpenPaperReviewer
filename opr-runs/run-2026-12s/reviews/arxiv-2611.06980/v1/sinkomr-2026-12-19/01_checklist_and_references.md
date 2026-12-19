# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. Energy-based vector play model (VPM) with an ellipsoidal pinning region and an explicit update rule (Secs. II–III-A, Figs. 1–5, Appendix A). Ad hoc items written (AH-1 to AH-3).
2. Angle-dependent anhysteresis function (modified Pacejka with geometric interpolation) and two-stage least-squares parameter identification (Sec. III-B, IV). Covered by AH-3 and the core cards.
3. Pulsed-field magnetometry of an NdFeB magnet at several field inclinations (Sec. IV). Ad hoc items written (AH-4, AH-5).

### Core-card items

| Id | Question (short; the full text is in the card) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available and is their location stated? | C-AVAILABILITY 1 | Sec. IV, Figs. 6–9 |
| P-2 | Is the analysis code available, or is the analysis described well enough to write it again (solver, bounds, loop range, fit settings)? | C-AVAILABILITY 2 | Eq. 18, Sec. IV, Figs. 2–5 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated (loop data, fitted parameters, RMSE)? | C-UNCERTAINTY 1 | Tables I–II, Fig. 8, Fig. 7 |
| P-4 | Are uncertainties carried into derived quantities (κhard/κeasy, RMSE, interpolated parameters)? | C-UNCERTAINTY 2 | Sec. IV, Table II |
| P-5 | Is the calibration of the magnetometer described (field and polarization)? | C-UNCERTAINTY 3 | Sec. IV |
| P-6 | Is there a comparison in which the claimed effect should be absent (for the ellipsoid: a fit with isotropic pinning on the same data)? | C-CONTROLS 1 | Sec. IV, Table II |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement or calculation, and not only argued? | C-CONTROLS 3 | Sec. III-A, IV |
| P-8 | Is each step between raw data and plotted result described (anhysteresis extraction, loop range, drift or demagnetization correction)? | C-PROCESSING 1 | Sec. IV, Figs. 6–9 |
| P-9 | Are the unprocessed data shown or available next to the processed ones? | C-PROCESSING 2 | Figs. 6–9 |
| P-10 | Do the features a claim rests on survive reasonable changes to the processing choices (loop range, fit bounds, extraction of the anhysteresis)? | C-PROCESSING 3 | Sec. IV |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Sec. IV |
| P-12 | Does each concluding statement correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-13 | Does any value lie beyond a limit set by established theory or far beyond reported values (for example Js and its dependence on direction)? | C-EVIDENCE 4 | Table I, Fig. 6 |
| P-14 | Are the same samples, values and units used everywhere (abstract, text, tables, figures)? | C-CONSISTENCY 1 | whole paper |
| P-15 | Can derived numbers be recomputed from the values given (ratio 0.9127, Table I curves against Fig. 6, Eq. 13 from Eq. 9–10)? | C-CONSISTENCY 2 | Secs. III–IV |
| P-16 | Does each figure show what the text says, with labelled axes, units and legends that allow checking (including the text on coercivity against Fig. 7)? | C-CONSISTENCY 3 | Figs. 2–9 |
| P-17 | Where figures are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 6, 7, 9 |
| P-18 | For each result, is the number of independent samples and the unit of replication stated? | C-STATISTICS 1 | Sec. IV |
| P-19 | Are conclusions based on effect sizes with uncertainties, and not on visual agreement alone? | C-STATISTICS 2 | Sec. IV, Fig. 8 |
| P-20 | Are the choices that affect the result (loop range fitted, angles fitted, which loops are shown) fixed in advance or disclosed? | C-STATISTICS 3 | Eq. 18, Figs. 7, 9 |
| P-21 | Is the scatter in the data what the measurement should give (are measured curves smooth enough to have been filtered)? | C-STATISTICS 4 | Figs. 6, 7 |

Dropped core-card items, with reasons:

- C-CONTROLS 2 (protection against expectation: randomization, blinding). A deterministic magnetometer loop recorded at fixed angles has no allocation or observer judgement to protect.
- C-EVIDENCE 1 (strength of evidence for tier-3 claims). The registry contains no tier-3 claim.

### User concerns

None (standard review; the intake question was not asked because the run is automated).

### Ad hoc items

| Id | Question | Technique | Where | Benchmark source |
|---|---|---|---|---|
| AH-1 | Is the proposed explicit update compared with the variational (energy-minimizing) update for the same ellipsoidal dissipation region, or with an analytic limit, and does it converge to it as the time step is refined? | energy-based VPM | Secs. II–III-A | Prigozhin et al., IEEE Trans. Magn. 52(12), 2016 (arXiv:1605.08748), Secs. II–III; opened in this run |
| AH-2 | Is time-step independence of the update shown for non-proportional (for example rotating) excitation, which is where an anisotropic pinning region changes the answer? | energy-based VPM | Figs. 3–5 | same as AH-1 (it reports time-step-independent results at 200–400 steps per cycle for rotating fields) |
| AH-3 | Is the fitted model tested on data not used in the fit (other angles, inner loops, rotating fields), and are the fit parameters shown to be identifiable (bounds, uncertainty)? | parameter identification | Sec. IV | Prigozhin et al. 2016 (identifies its parameters from first-order reversal curves, Sec. IV); the general practice is unverified judgement (Mörée and Leijon, Energies 16(9), 3908 (2023), metadata only) |
| AH-4 | Are the sample (grade, shape, dimensions, temperature), the pulse length and the correction of the open-circuit measurement for demagnetization, eddy currents and rate effects stated? | pulsed-field magnetometry | Sec. IV | IEC 60404-5 (measurement of magnetic properties of hard magnetic materials); not opened in this run, so unverified judgement |
| AH-5 | Is it stated how the polarization component along (and perpendicular to) the field was measured, and over which field range the loop is closed? | pulsed-field magnetometry | Sec. IV, Figs. 6–7 | IEC 60404-5; not opened, unverified judgement |

## Part B: Reference triage

Record checks come from `verify_citations.py` on 14 references with an identifier and from OpenAlex lookups, all run on 2026-12-19. Reference [3] returned HTTP 429 and was rechecked in Phase 7: the record now matches (doi:10.1109/TMAG.2023.3296966). In Phase 7 a Crossref title search also found a record for [8] (doi:10.1108/03321640610634344, COMPEL 25, 71–80, 2006), which matches. None of the records carries a correction or retraction notice in what the lookup returned.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Prigozhin, Sokolovsky, Barrett, Zirka, IEEE Trans. Magn. 52(12), 2016 | basis of a method and comparison: the direct update (8) is attributed to it | p. 2, after Eq. (7) | matches (arXiv:1605.08748) | none found | high |
| [15] Jacques, PhD thesis, Univ. Liège, 2018 | theoretical basis: requirement (ii) and "the VPM is exact" for unidirectional excitation | p. 2 (three times) | not checked (no DOI or arXiv id) | none found (not checked) | high |
| [14] Chen, Martin, Li, Yue, Belahcen, IEEE Trans. Ind. Electron. 71(6), 2024 | source of the ellipsoidal pinning geometry (Fig. 1); an anisotropic EB model | p. 2 | matches | none found | high (it bears on the novelty and ellipsoid claims) |
| [4] Westerberg, Boggavarapu, Eriksson, JMMM 611, 172597 (2024) | sole support for the comparison of recoil-line treatment, and one of two supports ([3], [4]) for the statement that anisotropic AlNiCo models are two-dimensional | pp. 1, 5 | matches | none found | medium |
| [11] Steentjes, Henrotte, Hameyer, JMMM 425, 2017; [12] Upadhaya et al., IEEE Trans. Magn. 56(4), 2020 | support for the statement that anisotropic extensions of the EB model exist and have only been developed and validated for electrical steel sheets | p. 1 | both match | none found | medium |
| [17] Sauseng, Roppert, Kaltenbacher, IEEE Trans. Magn., 2025 | basis of the anhysteresis function (Eq. 14) | p. 3 | year differs from the print record (cited 2025; Crossref issue date July 2026, record created 1 Dec 2025, so 2025 is the online-first year); no volume or pages in the paper's entry (record: vol. 62(7), 7301004) | none found | medium |
| [13] Kaltenbacher, Roppert, book chapter, Springer 2026 | "for more details" on the EB model | p. 2 | not checked (no identifier; no book title in the entry) | not checked | low |
| [1], [2], [3], [5], [6], [7], [8], [9], [10], [18] | background (existing PM models, hysteresis reviews, the EB model, FE formulation, the AlNiCo model) | pp. 1–2, 5 | [1], [2], [4], [5], [7], [9], [10], [18] match; [3] lookup failed (HTTP 429) in Phase 1 and matches in Phase 7; [8] (COMPEL 25, 2006) had no identifier and was not found by a title search in Phase 1, and a Crossref title search in Phase 7 found a matching record; [6] (book) not checked | none found | low |

Incomplete or placeholder citations in the text: [13] lacks the title of the book that contains the chapter; [17] lacks volume and page numbers, and gives 2025 (the online-first year) where the print record says 2026; [15] is a thesis with no link. No citation without a list entry.

Relevant work not cited that I can name and have opened: none beyond what the paper cites. (Prigozhin et al. [16], which the paper cites, also contains the anisotropic ellipsoidal dissipation set and the direction used in Eq. (13); this is dealt with in Phase 4.)
