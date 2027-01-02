# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data and analysis detail available? | whole paper |
| P-2 | C-UNCERTAINTY | Do quantities carry propagated uncertainties and calibration? | Figs. 2-4, S1, Eq. 5 |
| P-3 | C-CONTROLS | Is there a control where the T* effect should be absent, and are ordinary alternatives tested by measurement? | noise, Seebeck |
| P-4 | C-PROCESSING | Is filtering, detrending, differentiation and fitting described, with raw data shown? | Figs. 2-4 |
| P-5 | C-EVIDENCE | Do independent lines of evidence establish a phase transition, and do conclusions match results? | abstract, conclusion |
| P-6 | C-CONSISTENCY | Do numbers and figures agree with each other and with the text? | whole paper |
| P-7 | C-STATISTICS | How many samples and sweeps, and does the scatter fit the measurement? | Figs. 2-4, S2, S5 |

Ad hoc items (techniques: resistance noise spectroscopy, thermopower, single-crystal diffraction, DFT):

| Item | Question | Benchmark |
|---|---|---|
| P-8 | Noise: is the background floor measured and S_V ∝ I² (linear response, no self-heating) shown? | C-006 |
| P-9 | Noise: is the temperature-fluctuation contribution (dlnR/dT × δT) bounded against the measured variance? | unverified judgement (standard error propagation) |
| P-10 | Noise: are the integrated variance and α consistent with the plotted spectra? | logic (Eq. 2) |
| P-11 | Thermopower: are thermal offsets, ΔT calibration and heating/cooling reproducibility shown at the temperature of the claimed anomaly? | unverified judgement |
| P-12 | Diffraction/structure: are superlattice reflections or refinements shown for the claimed low-T symmetry, with significance tests between space groups? | C-001 (what a CDW refinement of this compound reports) |
| P-13 | DFT: are the code, functional, relaxation, spin-orbit coupling and k-mesh given, and is the low-T structure determined rather than imposed? | unverified judgement |

## Part B: Reference triage

Record checks by identifier lookup (verify_citations.py); the paper prints no DOIs, so the identifiers were supplied by the reviewer.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Kim 2023 | massive phason below T* | p. 7 | matches | none | high |
| [55] van Smaalen 2001 | monoclinic distortion below 120 K; CDW gapping | pp. 5-7 | matches | none | high |
| [65] Favre-Nicolin 2001 | corroborates distinct ground state | p. 7 | matches | none | high |
| [64] Bae 2025 | massive phason below T* | p. 7 | matches | none | high |
| [35] Kalimuddin 2024 | growth, method, two-fluid argument | pp. 2, 3, 7 | matches | none | high |
| [37] Ghosh 2023 | noise identifies transitions | p. 2 | matches | none | medium |
| [11] Gooth 2019 | axion proposal, growth | pp. 2, 6-7 | matches | correction (doi:10.1038/s41586-020-2303-z) | medium |
| [40] Shi 2021 | imperfect nesting | pp. 2, 6 | matches | publisher correction (doi:10.1038/s41567-021-01169-4) | low |
| [52] Bilušić 2000 | earlier S(T) to 115 K | p. 5 | not checked (no DOI; host unreachable) | not checked | medium |
| [59] Gressier 1984 | band filling | p. 6 | not checked (no DOI printed) | not checked | low |
| [57, 58] | phonon-drag fit form | p. 5 | matches | none | medium |

Background, low priority: refs. [16], [26], [28], [29], [38], [45], [46], [47], [56] match their records; [1]-[10], [12]-[14], [17]-[25], [27], [30]-[34], [36], [41]-[44], [48]-[51], [53], [54], [60]-[63], [66]-[71] not checked.

Placeholder citations: ref. [39] contains "............". Ref. [69]-[71] appear only in the supplement.

Uncited relevant work: none named.
