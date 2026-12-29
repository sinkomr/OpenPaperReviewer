# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: four-terminal and differential-resistance transport in a moiré device under vector magnetic fields; a collective-coordinate spin-torque model. Ad hoc items were written for both.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary items available? | C-AVAILABILITY | end matter |
| P-2 | Are field zero, field offsets, temperature and read values calibrated with uncertainties? | C-UNCERTAINTY | Methods, ED 8 |
| P-3 | Are there nulls (gate settings, probes, field directions) showing the signal is absent where it should be? | C-CONTROLS | Figs. 1, 2, 3 |
| P-4 | Are symmetrization, calibration and selection of scans described? | C-PROCESSING | Figs. 1-3, ED |
| P-5 | Is the mechanism claim backed by evidence that excludes other mechanisms? | C-EVIDENCE | p. 3-6 |
| P-6 | Do numbers, equations and statements agree across text, figures and Methods? | C-CONSISTENCY | whole paper |
| P-7 | How many devices, cooldowns and probe pairs show the effect, and how often? | C-STATISTICS | Methods, ED 7 |
| P-8 | Is a claimed threshold I(B) extracted and fitted, with its intercept tested? | ad hoc (nonlinear transport): Gao et al., arXiv:2608.25263 supplement, current and temperature dependence of the same peak | Fig. 2 |
| P-9 | Is the temperature dependence of the nonlinear features measured and compared with the thermally rounded threshold? | ad hoc (spin torque): Duine, Núñez, MacDonald, PRL 98, 056605 (2007), read as arXiv:cond-mat/0607663 | p. 6, Methods |
| P-10 | Is the current-induced domain-wall alternative treated, including anisotropy-set (intrinsic) pinning? | ad hoc (spin torque): Tatara and Kohno, PRL 92, 086601 (2004) | p. 3-4 |
| P-11 | Is a phase-locking or frequency test (Josephson relation) made before the mechanism is named? | ad hoc (Josephson analogue): Berger, PRB 33, 1572 (1986), states the frequency relation | p. 6 |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` (DOI/arXiv lookup). Refs. 1, 2, 5-7, 9, 17, 20, 25-28 are background, low priority; records match where checked. Refs. 6 and 8 have no identifier in the list; their records were found by title search in Phase 7 (doi:10.1038/s41586-026-10762-7 and doi:10.1088/1361-648x/ad4431). Ref. 6 carries an Author Correction (doi:10.1038/s41586-026-11410-w, not opened); it is background only.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 3 Kuiri 2022 | first report of the peak | p. 2 | matches | none found | high |
| 4 Waters 2024 | device and ν = 3 state | p. 2, 6 | matches | none found | medium |
| 10 Tschirhart 2021, 11 Grover 2022 | domains, spatial extent | p. 4, 8 | matches | none found | medium |
| 12 Dutta 2026 | domain imaging | p. 1 | matches | none found | low |
| 13 Berger 1986 | theoretical basis | p. 1, 4, 6 | matches | none found | high |
| 14, 15 Yang 2009, 2010 | "only once reported" | p. 1 | matches | none found | high |
| 16 McMichael 1997 | wall types | p. 1 | matches | none found | low |
| 18, 19 Sichau, Banszerus; 21 McCann | spin-orbit scale | p. 4, 8 | matches | none found | medium |
| 22 Das 2026 | wall has in-plane moment | p. 4, 7 | matches | none found | high |
| 23 Gao 2026 | t2+2 comparison | p. 6 | matches | none found | high |
| 24 Kwan 2021 | wall width | p. 6 | matches | none found | medium |
| 29 Arp 2024 | ΔI ~ 50 µeV | p. 8 | matches | correction, doi:10.1038/s41567-024-02689-5 (not opened) | medium |
| 30 Auerbach 2025 | half-metal anisotropy | p. 8 | matches | none found | medium |

**Incomplete citations:** none found. **Uncited work a reader would expect:** Duine, Núñez and MacDonald 2007 (thermal noise in current-driven wall dynamics); Tatara and Kohno 2004 (anisotropy-set wall threshold); Hayashi et al., PRL 108, 147202 (2012) (spin-motive-force observation).
