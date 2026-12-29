# Phase 1: Checklist and reference triage

## A. Checklist

Core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS):

- P-1 (C-AVAILABILITY): Are data and model files available? All figures.
- P-2 (C-AVAILABILITY): Is the simulation described well enough to rerun? pp. 7-10.
- P-3 (C-UNCERTAINTY): Do the four fitted values carry uncertainties, propagated from fixed inputs? pp. 8-9.
- P-4 (C-UNCERTAINTY): Is the KPFM and optical-flux calibration described? p. 7.
- P-5 (C-CONTROLS): Are there null or control measurements (centre-illumination I-V, dark current)? p. 6.
- P-6 (C-CONTROLS): Are alternative explanations tested by measurement? pp. 5, 13.
- P-7 (C-PROCESSING): Are profile extraction and smoothing described? Fig. 2.
- P-8 (C-EVIDENCE): Do conclusions match results in scope? Abstract, p. 14.
- P-9 (C-EVIDENCE): Is there a second independent line for each headline value?
- P-10 (C-EVIDENCE): Do values exceed established limits or benchmarks? pp. 10-12.
- P-11 (C-CONSISTENCY): Same values and samples everywhere; do derived numbers recompute?
- P-12 (C-CONSISTENCY): Do figures show what the text says?
- P-13 (C-CONSISTENCY): Are separate measurements separate data? Figs. 1, 2.
- P-14 (C-STATISTICS): How many devices; how chosen? p. 4.
- Dropped: C-CONTROLS blinding and randomization, C-STATISTICS significance thresholds: not applicable to single-device physics measurements.

Ad hoc items (written for KPFM and for drift-diffusion parameter fitting; I-V photoconduction is covered by the latter):

- P-15 (ad hoc, KPFM): Is tip and cantilever capacitive averaging considered when comparing with a simulated potential? Benchmark: Wagner et al., Beilstein J. Nanotechnol. 6, 2193 (2015), abstract (C-013).
- P-16 (ad hoc, KPFM): Is the simulation's electrostatic environment (substrate, back electrode) that of the measurement? Unverified judgement (electrostatics).
- P-17 (ad hoc, fitting): Are identifiability and parameter degeneracy tested (multiple starts, sensitivity, covariance)? Unverified judgement.
- P-18 (ad hoc, fitting): Is the fitted set tested against data not used in the fit, including the dark state? Unverified judgement.
- P-19 (ad hoc, transport): Are recombination channels (trap-assisted, Auger) justified at the simulated densities? Unverified judgement.

## B. Reference triage

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 6 (Dufaux 2012) | literature CdS doping level | p. 10 | matches | none found | high |
| 24 (Lengle thesis) | In ohmic contact; mobility from gate sweeps | pp. 3, 11 | not checked (no DOI) | not checked | medium |
| 25 (Schäfer 2011) | origin of charge imbalance | p. 4 | matches (first-author "mismatch" from my umlaut transliteration only) | none found | medium |
| 26 (Sze) | interface states; bulk mobility | pp. 9, 11 | matches | none found | medium |
| 27 (Zhu 2025) | literature doping level | p. 10 | matches | none found | high |
| 28 (Utterback 2020) | surface traps; hole hopping | pp. 10, 11 | matches | none found | medium |
| 29 (Hong 2000) | bulk mobility | p. 11 | matches | none found | low |
| 30 (Utterback 2019) | literature hole mobility | p. 11 | matches | none found | high |
| 31 (Zielinski 1986) | GaAs recombination coefficient | p. 11 | matches | none found | high |
| 32 (Gerlach 1972) | Si recombination coefficient | p. 11 | matches | none found | medium |

Background, low priority (records checked; all match, no notices found): 1-5, 7-23.

Incomplete or placeholder citations: none found.

Uncited relevant work: Shikler et al., Phys. Rev. B 61, 11041 (2000), KPFM surface-photovoltage measurement of minority-carrier diffusion length under illumination (C-009); a reader would expect it where the paper says KPFM under local illumination is scarce.
