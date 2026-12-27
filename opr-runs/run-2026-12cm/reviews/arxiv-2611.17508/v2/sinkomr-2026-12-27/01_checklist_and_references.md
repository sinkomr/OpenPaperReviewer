# Checklist and reference triage

## Part A: Checklist

Techniques: blinking holographic tweezers with video microscopy; centroid tracking; Kramers-Moyal estimation of D(h) and drift; hydrodynamic-form fitting; Fokker-Planck forecasting; a small neural network (not used for any score). Ad hoc items cover tracking, pair diffusion near boundaries, and drift estimation.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code obtainable, or the analysis reproducible from the text? | C-AVAILABILITY | p. 10, Methods |
| P-2 | Do headline quantities carry uncertainties, including systematic ones? | C-UNCERTAINTY | Tables 1, 2 |
| P-3 | Are pixel scale, temperature and tracker calibrated? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where the effect should be absent (isolated or stuck sphere, synthetic data)? | C-CONTROLS | Fig. 5, S3 |
| P-5 | Are ordinary alternatives for the D deficit and the drift tested? | C-CONTROLS | Results, Discussion |
| P-6 | Is each processing step stated (exclusions, frame cut, lag, binning)? | C-PROCESSING | Methods |
| P-7 | Do results survive other processing choices (lag, centroid, form)? | C-PROCESSING | Figs. S1, S4, Table 2 |
| P-8 | Are conclusions as strong as, and no stronger than, the results? | C-EVIDENCE | Abstract |
| P-9 | Are samples, counts and values consistent across text, tables, figures? | C-CONSISTENCY | whole paper |
| P-10 | Do quoted numbers recompute? | C-CONSISTENCY | whole paper |
| P-11 | Is the unit of replication stated and uncertainty resampled over it? | C-STATISTICS | bootstrap over releases |
| P-12 | Is localisation noise measured, and its bias on drift and on binning handled? | ad hoc; benchmark Frishman & Ronceray [C-012] | Kramers-Moyal drift |
| P-13 | Is the D estimator unbiased for blur and noise at the chosen lag? | ad hoc; benchmark Vestergaard et al. [C-010] | D(h) |
| P-14 | Is wall coupling excluded or modelled, and salt used to screen charge? | ad hoc; benchmark Dufresne et al. [C-011] | pair diffusion |
| P-15 | Is the measured pair diffusion compared with two-sphere theory with no free scale? | ad hoc; benchmark Crocker [C-007] | D∥, D⊥ |
| P-16 | Is the lag chosen where estimates are lag-independent, separately for D and drift? | ad hoc; benchmark Magazzù et al. [C-005] | Δt |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] Lau & Lubensky 2007 | theoretical basis (α=1, path integral) | pp. 1, 6 | matches | none found | high |
| [3] Volpe et al. 2010 | α=1 demonstration | p. 1 | matches | none found | high |
| [4] Brettschneider et al. 2011 | support for the same | p. 1 | matches | none found | medium |
| [5] Hottovy et al. 2012 | SK limit | p. 1 | matches | none found | medium |
| [9] Crocker 1997 | background on pair hydrodynamics | p. 1 | matches | none found | medium (closest prior measurement) |
| [8] Batchelor 1976 | pair diffusivities, D⊥>D∥ | pp. 1, 2 | matches | none found | medium |
| [10] Paladugu et al. 2016 | blinking pair experiments | p. 2 | matches | none found | medium |
| [11] Magazzù et al. 2019 | blinking, plateau rule | p. 2 | matches | correction, doi:10.1039/d0sm90096f (content not readable in this run) | medium |
| [16] Vestergaard et al. 2014 | estimator | Methods | matches | none found | medium |
| [6] Clark et al. 1987 | background | p. 1 | matches | none found | low |

Background, low priority, record checked: [1], [7], [13], [14], [15], [18] match (for [14] the Crossref record 10.1038/s41598-025-19215-z gives the cited title, volume 15, article 35299). [12] (conference abstract) and [17] (1934 journal) not checked: no DOI or arXiv identifier.

Incomplete citations: none found. Uncited work a reader would expect: Dufresne, Squires, Brenner and Grier (2000), pair diffusion near a wall measured with blinking tweezers [C-011].
