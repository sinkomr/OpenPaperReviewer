# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: XRD (2θ-ω d-spacing, rocking curves), composition (EPMA, WD-XRF), AFM, STEM-EELS. Ad hoc items were written for the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or a repository identified? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do d-spacings, compositions, FWHM and RMS carry uncertainties? | C-UNCERTAINTY | Figs. 3-5, Table S1 |
| P-4 | Are uncertainties carried into the Al-fraction axis and anion fractions? | C-UNCERTAINTY | Fig. 3 |
| P-5 | Is instrument calibration described (XRD zero, EPMA standards)? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control in which N uptake is absent (e.g. anneal without N2)? | C-CONTROLS | Figs. 2-5 |
| P-7 | Are ordinary alternatives (strain relaxation, vacancies, secondary phases, O) tested by measurement? | C-CONTROLS | Discussion |
| P-8 | Are fitting and image-processing steps stated? | C-PROCESSING | Figs. 3, 4, 5, S3 |
| P-9 | Do headline conclusions survive other processing or reference choices? | C-PROCESSING | Figs. 2, 3, S3 |
| P-10 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | Abstract, Conclusions |
| P-11 | Is each headline claim supported by more than one independent measurement? | C-EVIDENCE | headline |
| P-12 | Are values consistent across text, figures, tables and SI? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | p. 5-10, Table S1 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-15 | Do separately labelled panels show different data? | C-CONSISTENCY | all figures |
| P-16 | How many independent anneals and pieces lie behind each point? | C-STATISTICS | Figs. 3-5 |
| P-17 | Is sample-to-sample scatter shown and compatible with the trend? | C-STATISTICS | Fig. 3 |
| P-18 | Is the in-plane lattice parameter measured (asymmetric 2θ or RSM) before lattice-matching is claimed? | ad hoc (XRD) [Roberts 2022 preprint, arXiv:2208.11769] | p. 9, p. 12 |
| P-19 | Is composition inferred from d-spacing corrected for strain, or checked against a(x) of the alloy? | ad hoc (XRD) [Glechner 2018] | Fig. 3 |
| P-20 | Do symmetric and skew/asymmetric rocking curves separate tilt from twist? | ad hoc (XRD) [Heying 1996] | Fig. 4 |
| P-21 | Is thin-film light-element EPMA described (voltage, standards, film thickness, substrate correction)? | ad hoc (composition), unverified judgement | Table S1 |
| P-22 | Is composition assigned to the rock-salt phase when other phases are present? | ad hoc (composition), unverified judgement | Table S1, Fig. 2 |

No core-card item was dropped entirely. The image-manipulation aspect of C-PROCESSING applies only to the AFM processing steps.

## Part B: Reference triage

Numbers are those of the reference list. Record checks by `verify_citations.py` (DOIs); notices: none reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 8 Roberts 2024 | theoretical/experimental basis: TaC virtual substrate, epitaxial relation, strain | pp. 2, 5, 10, 11 | matches | high |
| 12 Novick 2025 | phase stability of TaC-TaN | pp. 9, 10 | matches | high |
| 6 Xie 2011 | cited for TaC (200) observation and two-component rocking curves | pp. 2, 5, 7 | matches | medium |
| 10 Lee 2005 | two-component rocking curves | p. 7 | matches | medium |
| 9 Heying 1996 | tilt/twist sensitivity | p. 7 | matches | medium |
| 14 Dai 2024 | cited for Ta(C,N) stability window | p. 10 | matches | medium |
| 18 Bhuiyan 2003 | cited for vacancy-entropy stabilisation of TaN | p. 10 | matches | low |
| 19 Balasubramanian 2018 | same | p. 10 | matches | medium |
| 20 Frisk 1998 | cited for gas-solid exchange | p. 10 | matches | low |
| 21 Zakutayev 2024 | cited for Ta-N phase diagram | p. 10 | matches | low |
| 22 Okamoto 2008 | cited for oxyhydride nitridation | p. 11 | matches | medium |
| 23 Mikita 2016 | listed, never cited in text | - | matches | low |

Background, low priority, all records matching: 1-5, 7, 11, 13, 16. Refs 15 and 17 are web links without DOI: not checked (ref 17 is a silicon-nitride review).

**Citation anomalies.** Text numbers appear shifted against the list: p. 5 and p. 7 cite 6 (Schottky diodes) for TaC XRD; p. 4 cites 7 (UWBG roadmap) for PFIB preparation; p. 9 cites 15-17 for TiCxNy, HfCxNy, (W,Mo)(C,N) powders although those are entries 13-15; p. 10 cites 14 (HfCxNy) for a Ta(C,N) stability window; cites 18 (InN review) for TaN stabilisation; p. 11 cites 22 (Ta-N phase diagram) for oxyhydrides, which is entry 23.

**Uncited relevant work.** Roberts, Norman, Miller, Tellekamp, "Designing low-cost TaC virtual substrates for AlxGa1-xN epitaxy", arXiv:2208.11769: reports face-to-face annealing of TaC in Ar with changes in rocking-curve width and in the lattice parameter from asymmetric reflections (d(111) nearly unchanged for the 150 nm film at 1600 °C), so a reader would expect it where N-anneal effects are isolated. Glechner et al., Sci. Rep. 8, 17669 (2018), doi:10.1038/s41598-018-35870-x: tabulates reported lattice constants of TaC and δ-TaN.
