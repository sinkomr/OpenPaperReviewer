# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: pulsed-field compensated-coil magnetization, fibre-Bragg-grating magnetostriction, SQUID susceptibility with sample rotation, and extrapolation of jump sizes to a critical endpoint. Ad hoc items were written for all four. All seven core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties with a stated origin, carried into derived values? | C-UNCERTAINTY | Fig. 4, Clapeyron, QCEP |
| P-3 | Is each instrument's calibration described? | C-UNCERTAINTY | methods |
| P-4 | Is there a case where the effect should be absent, and is each ordinary alternative tested? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Are background constructions and jump definitions described, and robust? | C-PROCESSING | Figs. S1–S3 |
| P-6 | Is the evidence proportionate, with independent lines, and conclusions no stronger than results? | C-EVIDENCE | abstract, p. 4 |
| P-7 | Are values the same everywhere and recomputable? | C-CONSISTENCY | whole paper |
| P-8 | How many independent samples, and is scatter consistent? | C-STATISTICS | methods, Fig. 4 |
| P-9 | Do two magnetometries on the same compound agree at low field? (benchmark: Miyake et al. 2019, doi:10.7566/JPSJ.88.063706) | ad hoc (magnetization) | Figs. 2a, 3a |
| P-10 | Is the measured magnetization component identified, and is the angle dependence separated from geometric projection? (benchmark: Czajka et al., arXiv:2603.03500) | ad hoc (magnetization) | Figs. 2a, 4 |
| P-11 | Is each magnetostriction step resolved by the sampling, and does the Clapeyron result agree with earlier work? (benchmark: Miyake et al. 2022, doi:10.7566/JPSJ.91.063703) | ad hoc (magnetostriction) | Figs. 2b, S2 |
| P-12 | Is the low-field angle dependence of χ compared with the linear-response tensor form χb cos²θ + χc sin²θ? (benchmark: derivation, unverified judgement) | ad hoc (susceptibility) | Figs. 3, 4a |
| P-13 | Is the extrapolation to the endpoint made with a functional form justified for a critical endpoint, and tested against other forms? (benchmark: Millis et al. 2002, doi:10.1103/PhysRevLett.88.217204) | ad hoc (critical endpoint) | p. 4, Fig. 4 |
| P-14 | Is the endpoint consistent with the measured Hm(θ) line and earlier determinations? (benchmark: Wu et al. 2025, doi:10.1103/PhysRevX.15.021019) | ad hoc (critical endpoint) | p. 4, Fig. 1 |

## Part B: Reference triage

Record check by `verify_citations.py` on the references with a DOI or arXiv identifier that the argument leans on; no correction or retraction notice was reported on any.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Wu 2025 | prior QCEP location; comparison | p. 1, 4 | matches | high |
| [27] Czajka 2026 | prior QCEP support; "confirm" | p. 1, 4 | matches | high |
| [22] Thebault 2026 | fluctuations versus θ; premise of SC discussion | p. 1, 5 | identifier found by title search (arXiv:2505.09351) | high |
| [28] Schönemann, [29] Helm | counter-evidence from torque | p. 1 | match ([28] year 2023 vs printed 2024) | medium |
| [14] Miyake 2022 | Clapeyron method | p. 1, 5 | matches | medium |
| [12] Miyake 2019, [15] Knafo 2019 | baseline metamagnetism, TCEP | p. 4 | match | medium |
| [35] Willa 2021 | T* scale | p. 4 | matches | medium |
| [39] Wang 2026 | moment anisotropy | p. 4 | matches | medium |
| [34] Knafo 2021 | Tχmax–Hm law | p. 4 | matches | medium |
| [41] Lévy 2007, [42] Tokunaga 2015 | URhGe analogy | p. 5 | match | medium |

Background (low), records matching: [1]–[4], [13], [16], [17], [19]. Background, not checked: [5]–[11], [20], [21], [23]–[26], [30]–[33], [36]–[38], [40].

Incomplete or placeholder citations: none found; [32] is the supplement.

Relevant work not cited: Millis et al., Phys. Rev. Lett. 88, 217204 (2002), theory of the metamagnetic quantum critical endpoint, which a reader would expect where an endpoint is extrapolated.
