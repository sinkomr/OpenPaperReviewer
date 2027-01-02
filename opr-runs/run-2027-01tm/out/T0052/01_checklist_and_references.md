# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: static rotational-anisotropy SHG; THz-pump SHG probe (TFISH) with Fourier analysis; coherent-phonon field-dependence analysis. Ad hoc items were written for all three. Core cards: all seven used; C-CONSISTENCY item 4 (separate panels) and C-CONTROLS item 2 (blinding) are of marginal relevance but kept.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis detail enough to repeat? | C-AVAILABILITY | FFT, fits, simulation |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY | Fig. 3 exponents, chi2 bound |
| P-4 | Are uncertainties propagated? | C-UNCERTAINTY | chi2 bound |
| P-5 | Is calibration described? | C-UNCERTAINTY | THz field, ZnTe reference |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | IR(Omega) |
| P-7 | Was expectation guarded against? | C-CONTROLS | data selection |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | surface, stray light, induced state |
| P-9 | Is every processing step described? | C-PROCESSING | FFT, peak areas, fits |
| P-10 | Is unprocessed data shown? | C-PROCESSING | time traces |
| P-11 | Do features survive processing choices? | C-PROCESSING | 300 K peak, fit window |
| P-12 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | polarity claims |
| P-13 | Are there independent lines of evidence? | C-EVIDENCE | inversion breaking |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-15 | Any value beyond established limits? | C-EVIDENCE | exponents |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | text, figures |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | exponents, bound |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1e, 3c, 3e |
| P-20 | Number of samples and unit of replication? | C-STATISTICS | all |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS | IR(Omega) at 300 K, c null |
| P-22 | Analysis choices disclosed? | C-STATISTICS | fit windows |
| P-23 | Does scatter fit the noise? | C-STATISTICS | Fig. 3a,b |
| P-24 | Is a surface static SH contribution excluded, given that it heterodynes a THz-driven phonon? | ad hoc (benchmark C-001) | Figs. 1, 3, 4 |
| P-25 | Are incidence angle and probe/analyser geometry stated so the SHG tensor selection rules can be applied? | ad hoc (unverified judgement) | p. 2, 4 |
| P-26 | Is the static SHG bound tied to a stated reference value and optical corrections? | ad hoc (unverified judgement) | p. 2 |
| P-27 | Is the field dependence of a Raman amplitude compared with the known drive channels, including anharmonic coupling to the IR mode? | ad hoc (benchmark C-002) | Fig. 3b |
| P-28 | Does a null result state its detection limit? | ad hoc (unverified judgement) | Fig. 3d |

## Part B: Reference triage
Record check by DOI lookup (scripts/verify_citations.py) on all 51 references with a DOI: all match except [2] and [7] (year differs from the registry's year field; title and authors agree, online/issue dates) and [51], whose printed DOI 10.1103/PhysRevLett.135.056901 has no registry record (the article is at 10.1103/74d5-4hsw). Notices: [15] and [44] carry corrections; neither supports a claim judged here. [27], [28] are books without a DOI check.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [46] Bowlan | background for surface response; it is also the key alternative | p. 4 | matches | high |
| [10] Vaswani | background for topology; bears on Raman drive | p. 1 | matches | high |
| [20] Wang Y. | support for inversion breaking; polar axis | pp. 1, 5 | matches | high |
| [21] Wang N. | support for inversion breaking; polar axis | pp. 1, 5 | matches | high |
| [40] Aryal | 1.38 THz IR mode along a (basis of method) | p. 3 | matches | high |
| [14], [49], [7], [17] | ac surface has no topological surface states | p. 4 | matches ([7] year field) | medium |
| [13] Manzoni | strong-TI result, cited only in the debate | p. 1 | matches | medium |
| [45] Cheng | tunneling needs stronger fields | p. 4 | matches | medium |
| [51] Yang | phonon probes pre-existing chi2 | p. 4 | printed DOI does not resolve | medium |
| [23] Wang E. | films; sliding mechanism | pp. 1, 4 | matches | medium |
| [48] Melnikov | surface-state origin possible | p. 4 | matches | medium |

Background, low priority (records checked, nothing further): [1]-[6], [8], [9], [11], [12], [15], [16], [18], [19], [22], [24]-[26], [29]-[39], [41]-[44], [47], [50], [52], [53].

No placeholder citations. Relevant work not cited: none named beyond what the paper's own list contains.
