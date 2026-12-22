# Checklist and reference triage

## Part A: Checklist
Techniques central to the headline: powder 31P NMR spectra; Knight shift as a magnetization probe; 1/T1. Ad hoc items written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data or a route to them stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | fits, Fig. 8 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | gaps, TN, theta_CW, critical fields |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | M/Ms fractions, derivative |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY 3 | field, temperature |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | splitting, gap |
| P-7 | Are alternatives tested by measurement? | C-CONTROLS 3 | supersolid, plateaus, splitting |
| P-8 | Is every processing step described? | C-PROCESSING 1 | lineshape fits, interpolation |
| P-9 | Is unprocessed data shown for headline features? | C-PROCESSING 2 | spectra, Fig. 8 |
| P-10 | Do features survive other processing choices? | C-PROCESSING 3 | derivative extrema, peak assignment |
| P-11 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE 1 | plateaus, supersolid, transitions |
| P-12 | Are there independent lines of evidence? | C-EVIDENCE 2 | phase boundaries, magnetization |
| P-13 | Do conclusions match results? | C-EVIDENCE 3 | abstract, summary |
| P-14 | Is any value beyond established limits? | C-EVIDENCE 4 | gap slope (g factor), M/Ms |
| P-15 | Same values everywhere? | C-CONSISTENCY 1 | TN, temperatures |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | theta/TN, gaps |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3-9 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY 4 | spectra figures |
| P-19 | Number of independent samples stated? | C-STATISTICS 1 | powder |
| P-20 | Are selection and analysis choices disclosed? | C-STATISTICS 3 | shown temperatures, fit windows |
| P-21 | Is scatter consistent with stated errors? | C-STATISTICS 4 | Figs. 7, 8 |
| P-22 | Is a magnetization plateau identified by a minimum in dM/dH, with the Van Vleck term handled? | ad hoc; benchmark Rb2Co2(SeO3)3 study, arXiv:2604.03737 | Fig. 8 |
| P-23 | Are split NMR components resolved in the powder lineshape, or modelled by a powder-pattern simulation? | ad hoc; benchmark NMR supersolid study with simulated spectra, arXiv:2504.08570 (single crystal) | Figs. 4, 6 |
| P-24 | Is a gap (or gaplessness) established over a wide enough T range, with recovery exponent reported? | ad hoc; unverified judgement | Figs. 3, 5, 7 |

Dropped: C-CONTROLS 2 (blinding and randomization) and C-STATISTICS 2 (significance thresholds), which do not apply.

## Part B: Reference triage
Records checked with Crossref or arXiv where reached; the Phase 7 script checks identifiers again.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 15 | support for "2/3 plateau rarely seen" | I, VI | matches (doi:10.1038/srep16419); cited as YbMgGaO4 work | medium |
| 30 | bilayer compounds; Rb2Co2(SeO3)3 dimers; gap near plateaus | I, VI | matches (doi:10.1021/acs.chemmater.3c02980) | medium |
| 31, 32 | "Ising-like dimerized couplings" | I | matches (doi:10.1088/2515-7639/ac94f8; doi:10.1103/PhysRevB.107.054420) | medium |
| 37 | sole source of structure and synthesis | II | "to be published", not checkable | high |
| 38 | SRO from entropy release in quasi-2D systems | III.B | matches (doi:10.1126/science.adc9487) | high |
| 39 | supersolid comparison for linear-T 1/T1; Rb2Co2(SeO3)3 plateaus | III.B, VI | matches (doi:10.1103/gsk8-1k9q) | high |
| 40 | domed TN typical | IV.A | matches (doi:10.1103/PhysRevMaterials.2.044403) | medium |
| 41 | gapless behaviour consistent with supersolid | VI | matches (doi:10.1103/PhysRevB.83.100405) | high |
| 42 | 2/3 plateau rarity | I, VI | volume and page match doi:10.1103/PhysRevB.59.9491, but the authors there are Momoi, Sakamoto and Kubo | medium |
| 43 | Rb2Co2(SeO3)3 plateaus | VI | record not confirmed; no identifier | medium |

Other references (1-14, 16-29, 33-36): background, low priority; not checked (no identifiers given in the paper).

Incomplete citations: ref. 37 ("to be published").

Relevant work not cited: none that the review relies on as an omission. The review itself uses arXiv:2604.03737 and arXiv:2501.09619 as field benchmarks.
