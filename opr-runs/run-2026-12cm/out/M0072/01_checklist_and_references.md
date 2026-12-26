# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards. Dropped: C-CONTROLS.2 (blinding and randomization; not applicable to this device study).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY.1, .2 | p. 8 |
| P-2 | Do samples and values agree everywhere? | C-CONSISTENCY.1 | whole paper |
| P-3 | Do derived numbers recompute from the inputs? | C-CONSISTENCY.2 | pp. 3, 5, 6 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY.3 | all figures |
| P-5 | Do separate panels show separate data? | C-CONSISTENCY.4 | Figs. 1–4, S |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS.1 | Fig. 2f, S9, S12 |
| P-7 | Is each ordinary alternative tested? | C-CONTROLS.3 | Ba depletion, EO response |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE.3 | abstract, conclusion |
| P-9 | Does a second method support each headline value? | C-EVIDENCE.2 | loss, Vπ |
| P-10 | Do values exceed established limits or best reports? | C-EVIDENCE.4 | Qi, reff, loss |
| P-11 | Is each processing step described (fits, extraction)? | C-PROCESSING.1, .3 | ring fits, reff |
| P-12 | Is raw data shown or available for headline results? | C-PROCESSING.2 | Figs. 3, 4 |
| P-13 | Is the number of samples and devices stated? | C-STATISTICS.1, .3 | rings, MZM, STEM |
| P-14 | Does the scatter fit the stated uncertainties? | C-STATISTICS.4 | Fig. 3b |
| P-15 | Are uncertainties stated and carried through? | C-UNCERTAINTY.1, .2 | all quantities |
| P-16 | Is instrument calibration described? | C-UNCERTAINTY.3 | Ba flux, drive voltage |

Ad hoc items. Techniques: microring loss extraction; Mach–Zehnder Vπ and reff extraction; hybrid MBE growth; STEM-EELS; ToF-SIMS. Items are written for the first two and ToF-SIMS.

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-17 | Is the group index used in α = 2π n_g/(Q_i λ) stated, or obtained from the FSR? | Kim et al., arXiv:2507.17150, which states this relation | p. 5 |
| P-18 | Are the electrode gap, overlap factor Γ and index in reff = λg/(n³ Γ VπL) all stated? | Eltes et al., arXiv:1911.02317, Eq. (1) | p. 6 |
| P-19 | Is the voltage at the electrodes established (load impedance of the drive)? | unverified judgement: a source set for 50 Ω delivers up to twice its setting into a high-impedance load | p. 6 |
| P-20 | Is the poling state during the EO measurement stated, since reff depends on it? | Chelladurai et al., arXiv:2407.03443 | p. 6 |
| P-21 | Is the SIMS statement tied to a detection limit or standard, and is each named species plotted? | unverified judgement | Fig. S7 |

## Part B: Reference triage

| Ref. | Role; where cited | Record | Notices | Priority |
|---|---|---|---|---|
| 1 | source of the TFLN VπL; p. 1 | matches | none | medium |
| 2 | TFLN background; p. 1 | matches | correction (10.1038/s42254-025-00858-w); A-02 cites refs. 1 and 2 for a value; the correction notice was not opened | low |
| 4 | r42 > 1300 pm/V; p. 2 | matches | none | medium |
| 5, 6 | "exceed bulk by an order of magnitude"; p. 2 | not looked up by verify script (no identifier in list); found in OpenAlex/Europe PMC | none seen | medium |
| 7 | reff up to 950 pm/V, strip-loaded; p. 2 | found (10.1038/s41586-026-11000-w) | none seen | medium |
| 8, 9 | 90–200 pm/V in etched waveguides; p. 2 | matches | none | medium |
| 10 | Qi comparison, etch recipe; pp. 2, 4, 5 | matches | none | high |
| 15 | MBE thickness/flux challenge; p. 2 | matches | none | low |
| 18, 19 | growth > 100 nm/h; smoothness (18); p. 2–3 | 18 matches; 19 found (10.1103/vsr2-wd6w, arXiv:2601.14551) | none seen | high (18), medium (19) |
| 23 | Qi comparison; pp. 2, 5 | matches | none | high |
| 29, 30 | cooling-rate trend; p. 3 | matches | none | medium |
| 33 | Qi comparison; p. 5 | matches | none | high |
| 34 | 45° orientation, 7 % reduction; p. 5–6 | matches | none | high |
| 35 | a-axis domain bifurcation; p. 5 | matches | none | medium |
| 36 | hysteresis precedent; p. 6 | matches | none | low |

Background, low priority, records checked and matching: 14, 16, 17, 20, 21, 22, 24, 25, 26, 27, 28, 32, 37. Refs. 3, 11, 12, 31 have no identifier given: not checked. Ref. 13 has no DOI and appears to be the same work as ref. 36.

**Incomplete or duplicate citations.** Refs. 13 and 36 are one paper listed twice. Supplementary reference 4 and main list are numbered separately (not an error).

**Uncited relevant work.** None beyond what is cited: the closest monolithic comparisons (refs. 10, 23) are cited, though their VπL and loss values are not compared.
