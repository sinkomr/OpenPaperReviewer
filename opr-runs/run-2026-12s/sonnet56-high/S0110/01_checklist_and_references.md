# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: four-probe R(T) and DC I-V (switching-current) measurements in two cryostats; comparison of current-polarity asymmetry (superconducting-diode analysis); GI-XRD; Raman; SEM; finite-difference heat simulation (Energy2D). Ad hoc items are written for the diode analysis, the thermal-hysteresis argument, the phase identification and the thermal simulation. No items for SEM beyond C-CONSISTENCY.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do T_c, switching currents, η and resistances carry uncertainties, propagated to the η ratios? | C-UNCERTAINTY | Figs. 1, 4; §3.2.4 |
| P-3 | Are thermometry, current steps and contact configuration described for both cryostats? | C-UNCERTAINTY | §2, Fig. 4 |
| P-4 | Do the two cryostat runs differ only in thermalization (same sample, contacts, T, current range, sweep protocol)? | C-CONTROLS | Fig. 4 |
| P-5 | Is each alternative to the electrothermal reading tested by a measurement (rate dependence, sweep from zero, pulsed current, field reversal, temperature series)? | C-CONTROLS | §3.2 |
| P-6 | Is the processing from raw voltage to plotted I-V, and from I-V to η, described? | C-PROCESSING | Figs. 4, 2b |
| P-7 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do the conclusions match the results in scope? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do text, captions, methods and figures agree (samples, values, current ranges, traces shown, peak assignments)? | C-CONSISTENCY | whole paper |
| P-10 | Can η and the 77.5 % / 4.4-fold figures be recomputed from the plotted data with the stated definition? | C-CONSISTENCY | Eq. 1, p. 8 |
| P-11 | How many films, cooldowns and repeat sweeps stand behind each result? | C-STATISTICS | whole paper |
| P-12 | Is the diode efficiency built from the superconducting-to-resistive critical currents of the two opposite current directions, kept separate from retrapping currents? Benchmark: Hou et al., arXiv:2205.09276 (definition of η, Ic± and Ir±). | ad hoc | Eq. 1, Figs. 1, 4 |
| P-13 | Is the hysteresis analysed as self-heating (retrapping power, thermal resistance, electron temperature), and is that separated from polarity asymmetry? Benchmarks: Courtois et al., arXiv:0805.4524; Skocpol et al., doi:10.1063/1.1663912. | ad hoc | §3.2.4 |
| P-14 | Are XRD and Raman assignments checkable (wavelength, reference patterns, the other expected MoO₃ modes)? Benchmark for α-MoO₃ Raman modes: arXiv:2103.00043, Table IV. | ad hoc | Fig. 3 |
| P-15 | Does the thermal model use material properties, temperatures, timescales and heat sources of the experiment? (No external benchmark opened; unverified judgement.) | ad hoc | §3.2.5, Fig. 6 |

No core card was dropped. C-CONTROLS item on blinding/randomisation does not apply to this kind of measurement.

## Part B: Reference triage

Records checked with `scripts/verify_citations.py` (Crossref). DOIs were located by a Crossref bibliographic search. 35 of 37 matched as cited; [2] and [7] omit the year (flagged as a year mismatch only for that reason). Notices: [23] and [25] each carry a published correction (doi:10.1038/s41563-022-01340-z, doi:10.1038/s42005-023-01448-x); neither supplies a number or a headline result here.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Wu 2018 (MoO₂ SERS) | sole support for the MoO₃ Raman assignment | §3.2.2 | matches | none | high |
| [32] Gurevich & Mints 1987 | theoretical basis: electrothermal switching and hysteresis | §3.2.4 | matches | none | high |
| [33] Viña 2003 | support for the same | §3.2.4 | matches | none | medium |
| [34] Xie 2012 (Energy2D) | basis of the simulation | §3.2.5 | matches | none | medium |
| [35] Shanks 1963, [36] Zhu 1994, [37] Firoz 2011 | source of the simulation's material values | §3.2.5 | match | none | medium |
| [13] Ando 2020 | first intrinsic SDE; "fluctuation regime" | Intro | matches | none | medium |
| [15] Hu 2025 | attributed to a 2007 theoretical proposal | Intro | matches | none | medium |
| [27] Hu 2007 | zero-field / B-even SDE; Josephson diode | Intro | matches | none | low |
| [16] Carapella 2010, [17] Gutfreund 2023 | early vortex diode in Py/Nb and its mechanism | Intro | match | none | medium |
| [3] Nadeem, [4] Ma | reviews | Intro | match | none | low |
| [5], [8], [14], [18] | background examples (titles compared with the intro statements; [5] and [8] abstracts read in Phase 7) | Intro | match | none | low |

Background, low priority, records matching: [1], [2], [6], [7], [9]–[12], [19]–[26], [28]–[30].

**Incomplete or placeholder citations:** none. [2] and [7] lack a year.

**Relevant work not cited:**

- W. J. Skocpol, M. R. Beasley, M. Tinkham, J. Appl. Phys. 45, 4054 (1974), doi:10.1063/1.1663912: self-heating hotspot model of hysteretic I-V curves in thin-film microbridges, the standard starting point for the paper's mechanism.
- H. Courtois et al., Phys. Rev. Lett. 101, 067002 (2008), arXiv:0805.4524: hysteresis of a Josephson weak link shown to be thermal by direct thermometry.
- Y. Hou et al., Phys. Rev. Lett. 131, 027001 (2023), arXiv:2205.09276: polarity-dependent critical currents from edge barriers in plain superconducting films; separates I_c from retrapping current.
- S. Sharma et al., arXiv:1506.06089: T_c of nanocrystalline sputtered Mo films enhanced up to about 5.5 K.
