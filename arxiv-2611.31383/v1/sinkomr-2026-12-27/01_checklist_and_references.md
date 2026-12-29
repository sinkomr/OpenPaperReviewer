# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MIR-driven reflection HHG spectroscopy; visible transient reflectivity; time-dependent ED; SBE and optical models. Ad hoc items were written for the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, and where? | C-AVAILABILITY 1 | data statement |
| P-2 | Is the analysis described well enough to rewrite? | C-AVAILABILITY 2 | Eq. S1, fits, simulations |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY 1 | Figs. 1d, 3, S13 |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | carrier density, internal field |
| P-5 | Are field and spectral calibrations described? | C-UNCERTAINTY 3 | setup |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Fig. S5 |
| P-7 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | blueshift origin |
| P-8 | Is every processing step described? | C-PROCESSING 1 | centroid |
| P-9 | Do features survive reasonable processing choices? | C-PROCESSING 3 | HH17, HH19 |
| P-10 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE 1 | gating → blueshift |
| P-11 | Do independent lines of evidence support each headline? | C-EVIDENCE 2 | abstract |
| P-12 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | discussion |
| P-13 | Same values and conditions everywhere? | C-CONSISTENCY 1 | text vs SI |
| P-14 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | γK, fields, scattering rates |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4, S23–S24, S33 |
| P-16 | Is the number of samples or repeats stated? | C-STATISTICS 1 | all measurements |
| P-17 | Is harmonic line position separated from phase modulation of the drive by photocarriers? | ad hoc; benchmark C-004 (plasma blueshift), C-003 (same in a semiconductor) | Sec. 12, Fig. S16 |
| P-18 | Is a nonadiabatic blueshift shown in the calculated spectra, and separated from ionization-induced phase modulation by its scaling? | ad hoc; benchmark C-005 | Secs. 15–17 |
| P-19 | Is the propagation or optical correction done with optical constants valid at the drive frequency? | ad hoc; benchmark C-001 (Drude transfer in Sr2CuO3) | Sec. 12 |
| P-20 | Are simulated field strengths matched to the field inside the sample in the experiment? | ad hoc; benchmark: the paper's own Sec. 10 (unverified judgement) | Figs. 4, S22–S27 |

Dropped core items: protection against expectation (C-CONTROLS 2), effect sizes versus thresholds and analysis preregistration (C-STATISTICS 2–3, no hypothesis tests), unprocessed data (folded into P-9), values beyond limits (C-EVIDENCE 4, none), scatter (C-STATISTICS 4, folded into P-3), duplicated panels (C-CONSISTENCY 4, checked by eye, no duplication seen).

## Part B: Reference triage

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [19] Ikeda et al., Nat. Photonics 2026 | comparison; contrary (red) shift in same compound; basis for gap-narrowing model | pp.1, 4–6, SI | matches (doi:10.1038/s41566-026-02031-w) | high |
| [14] Silva et al. 2018 | theoretical basis of gating | pp.1, 5 | matches (doi:10.1038/s41566-018-0129-0) | high |
| [41,42] Shin et al. 1999, 2001 | analogy and basis for nonadiabatic blueshift | pp.5, SI 15 | matches | medium |
| [39] Lewenstein et al. 1995 | theoretical basis | p.5, SI 15 | matches | medium |
| [77] Hatch et al. 2026 | support for short-trajectory order dependence | SI 15.2, 17.3 | matches (arXiv:2609.11858) | medium |
| [92] Guo et al. 2026 | basis for excitation-induced dephasing | SI 17.3 | matches (arXiv:2610.12136) | low |

Background, low priority, record not checked (no identifier given): [1]–[13], [15]–[18], [20]–[38], [40], [43]–[76], [78]–[91], [93], [94].

Incomplete or placeholder citations: none seen.

Relevant work not cited: M. R. Shcherbakov et al., Nat. Commun. 10, 1345 (2019) [C-003], which reports tunable blueshifted harmonics from photocarrier-induced time-dependent optical properties in a semiconductor; a reader would expect it where free-carrier origins of frequency shifts are dismissed.
