# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: R(T) transport (Tc), upper-critical-field analysis, ARPES, DFT, STEM. Ad hoc items were written for the first four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | p. 18 |
| P-2 | Is the analysis described well enough to redo (fits, Tc, Dirac point)? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 3, 5 |
| P-3 | Do samples and values agree everywhere? | C-CONSISTENCY 1, 3 | whole paper |
| P-4 | Do derived numbers recompute (xi, Pauli limit, Eq. 2)? | C-CONSISTENCY 2 | p. 11-12 |
| P-5 | Is there a control where the effect should be absent, matched in everything else? | C-CONTROLS 1 | Fig. 2c, e, f |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | p. 12-13 |
| P-7 | Is the evidence proportionate for the exceptional claims, with independent lines? | C-EVIDENCE 1, 2, 3 | abstract, p. 14 |
| P-8 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | Fig. 5c |
| P-9 | Are sample numbers and selection stated? | C-STATISTICS 1, 3 | p. 6-7 |
| P-10 | Are uncertainties stated and carried into comparisons? | C-UNCERTAINTY 1, 2; C-STATISTICS 2 | Figs. 2, 5 |
| P-11 | Is calibration described (thickness, field angle, thermometry, E_F)? | C-UNCERTAINTY 3 | p. 15-16 |
| P-12 | Tc: are reference films matched in thermal history and surface condition? Benchmark: TiN oxidizes or is affected by surface condition, so a bare and a capped film differ; the authors' earlier recycling test (ref. 37, arXiv:2406.06112) was on films of about 70 nm. | ad hoc (transport) | p. 6-7 |
| P-13 | Parallel Hc2: is the fitted form consistent with thin-film GL orbital and tilt behaviour for d = 4 nm? Benchmark: textbook Ginzburg-Landau thin-film result, unverified judgement (no textbook opened); checked here by direct calculation. | ad hoc (critical fields) | p. 11-12 |
| P-14 | ARPES: is the Dirac-point shift separated from defect doping, photon-induced drift and time after growth? Benchmark: arXiv:0912.5054 reports photon-exposure shift of about 50 meV in Bi2Te3 films. | ad hoc (ARPES) | p. 7-9 |
| P-15 | DFT: are spin-orbit coupling, vdW treatment, commensurability and normalization stated, and is the with/without comparison made for the feature claimed critical? Unverified judgement. | ad hoc (DFT) | p. 9-10, 16 |

No core card was dropped. Core-card items on blinding and randomization do not apply.

## Part B: Reference triage

Records checked with verify_citations.py: 50 records match; ref. 21 has no clean parse (the script split "(001)" in its title and reported a first-author mismatch for the fragment; the DOI record is Chang et al., EPL 109, 28003, as cited). Ref. 10 carries a published correction (doi:10.1002/adma.202003054); it is cited as background.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 37 | Prior work on TI on ex-situ TiN; growth protocol; surface stability; substrate match | p. 3, 6, 15 | matches | none | high |
| 45 | Benchmark for small Dirac shift in Bi2Te3/Si and for 3 nm crossover | p. 8 | matches | none | high |
| 12 | BiSe bilayer precedent; proximity increases xi; Hc2 analysis | p. 6, 11 | matches | none | high |
| 39 | TiN Coulomb interaction U | p. 14 | matches | none | high |
| 48 | 3D-to-2D crossover and its fit forms | p. 12 | matches | none | high |
| 38 | TiN chemical stability | p. 3, 4, 15 | matches | none | medium |
| 41, 42 | Proximity effect lowers Tc | p. 4, 13 | matches | none | medium |
| 46, 47 | Orbital and Pauli limits | p. 11 | matches | none | low |

Background, low priority: refs 1-9, 11, 13-20, 22-36, 40, 43, 44, 49-51 (records match).

**Incomplete citations:** none. Refs 24 and 27 are the same paper.

**Relevant work not cited:** Koren and co-workers, "Proximity effects at the interface of a superconductor and a topological insulator in NbN-Bi2Se3 thin film bilayers" (arXiv:1409.2975), a nitride film capped with a TI that reports a lower mid-transition Tc and a higher zero-resistance Tc.
