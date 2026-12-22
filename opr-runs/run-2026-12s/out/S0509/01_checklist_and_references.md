# Checklist and reference triage

## Part A: Checklist

Techniques: THz pump / optical birefringence probe (ad hoc items written); damped-sinusoid and FFT analysis (ad hoc); first-principles spin model (ad hoc).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, and in what form? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis and computation described well enough to repeat? | C-AVAILABILITY | pp. 2–5 |
| P-3 | Do headline quantities carry uncertainties that are propagated? | C-UNCERTAINTY | f, τ, φ, J |
| P-4 | Are time zero and field calibrations described? | C-UNCERTAINTY | p. 2, Fig. 4 |
| P-5 | Is there a measurement where the signal should vanish (above TN, pump blocked, polarity reversal)? | C-CONTROLS | Figs. 2, 4 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism, visibility |
| P-7 | Is every processing step between raw and plotted data stated? | C-PROCESSING | Figs. 2–4 |
| P-8 | Do features survive processing choices (fit range, fixed frequency)? | C-PROCESSING | Fig. 4a |
| P-9 | Is the evidence proportionate, and do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-10 | Do values, conventions and figures agree with each other? | C-CONSISTENCY | all |
| P-11 | Do separately presented panels show consistent, distinct data? | C-CONSISTENCY | Figs. 2a, 4a |
| P-12 | Are the number of scans and replication stated; does scatter match errors? | C-STATISTICS | Figs. 2, 3 |
| P-13 | Is the pump–probe velocity mismatch over the sample thickness accounted for when phase and amplitude are interpreted? Benchmark: indices from Rudolf et al. 2008 [C-003] | ad hoc (THz pump–probe) | Figs. 1–4 |
| P-14 | Is the excitation channel tested by field, polarization or polarity dependence? Benchmark: Kampfrath 2011 [C-005] tested selectivity of the drive; the specific controls are unverified judgement | ad hoc (THz pump–probe) | mechanism |
| P-15 | Can the quoted linewidths be resolved with the record length, and do they agree with τ? (unverified judgement: Fourier resolution) | ad hoc (spectral analysis) | Fig. 3c |
| P-16 | Are the calculated exchange constants compared with earlier determinations? Benchmark: Pask et al. 2001 [C-004] | ad hoc (first principles) | p. 5 |

No core card was dropped.

## Part B: Reference triage

Record check by `scripts/verify_citations.py` on 2026-12-22 (18 DOIs, 18 matches). DOIs were located through Crossref. No retraction flag was seen in the OpenAlex records looked up.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 26 Moriyasu 2013 | comparison data; source of the MF+biquadratic model | pp. 1, 3, Fig. 3 | matches (record pages 277–288, paper 277–283) | none found | high |
| 20 Sievers 1963 | benchmark frequency; two-branch structure | pp. 1, 3 | matches | none found | high |
| 9 Kampfrath 2011 | NiO benchmark; Zeeman drive | pp. 1, 3 | matches | none found | high |
| 10 Baierl 2016 | NiO benchmark; Zeeman drive | pp. 1, 3 | matches | none found | medium |
| 27 Nishitani 2013 | prior time-domain work | p. 1 | matches | none found | high |
| 22 Chou 1976 | weak one-magnon Raman in Mn2+ | pp. 1, 3 | matches | none found | medium |
| 36 Garrett 1996 | impulsive/displacive framework | p. 4 | matches | none found | medium |
| 37 Tong 2026 | computational details | p. 5 | matches | none found | medium |
| 39 Lines 1965 | spin Hamiltonian | p. 5 | matches | none found | medium |
| 33 Schrön 2012 | weak anisotropy of Mn2+ | p. 3 | matches | none found | medium |

Background, low priority (record checked where a DOI was located): 6, 14, 17, 18, 21, 32, 34, 41 match. Refs. 1–5, 7, 8, 11–13, 15, 16, 19, 23–25, 28–31, 35, 38, 40, 42 were not checked (background).

Incomplete or placeholder citations: none found.

Relevant work not cited: Pask et al., Phys. Rev. B 64, 024403 (2001) [C-004], which tabulates first-principles and semi-empirical MnO J1 for adjacent-plane and in-plane neighbours.
