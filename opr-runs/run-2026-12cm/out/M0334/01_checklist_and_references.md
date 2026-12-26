# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal XRD in a diamond anvil cell, high-pressure PL, high-pressure FIR reflectivity. Ad hoc items are written for all three. No core card is dropped; code-availability questions apply only to the analysis scripts.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind the main results available and located? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or described well enough? | C-AVAILABILITY 2 | fits |
| P-3 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY 1 | Figs. 1, 2, 4 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | slopes, γ, B0, σ1 |
| P-5 | Is each calibration described? | C-UNCERTAINTY 3 | pressure, reflectivity |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | reversibility, irreversibility |
| P-7 | Was expectation guarded against (manual picking, fit choices)? | C-CONTROLS 2 | XRD above 5 GPa |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | attribution |
| P-9 | Is each processing step described? | C-PROCESSING 1 | FIR fringes, PL fits |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | XRD images, PL intensity |
| P-11 | Do features survive other processing choices? | C-PROCESSING 3 | FIR, PL deconvolution |
| P-12 | Is the evidence proportionate to each claim? | C-EVIDENCE 1 | headline claims |
| P-13 | Is each headline supported by independent evidence? | C-EVIDENCE 2 | attribution |
| P-14 | Do conclusions match results? | C-EVIDENCE 3 | abstract, V |
| P-15 | Does any value exceed established limits? | C-EVIDENCE 4 | hydrostaticity, Ioffe–Regel |
| P-16 | Are the same values given everywhere? | C-CONSISTENCY 1 | percentages, pressures |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | slopes, ratios |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-20 | Is the number of independent loadings stated? | C-STATISTICS 1 | all |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | trends |
| P-22 | Are exclusions and analysis choices disclosed? | C-STATISTICS 3 | fits |
| P-23 | Does the scatter fit the quoted error bars? | C-STATISTICS 4 | Figs. 1, 2b |
| P-24 | Is the stress state within the medium's quasi-hydrostatic range, or is non-hydrostaticity assessed? (Benchmark: Angel et al. 2007, doi:10.1107/S0021889806045523) | ad hoc, XRD and PL | Sec. II |
| P-25 | Is a claim of peak broadening shown with diffraction frames or widths against pressure? | ad hoc, XRD; unverified judgement | III.A |
| P-26 | Are decompression spectra compared at the same pressure as the pristine ones? | ad hoc, PL; unverified judgement | Fig. 3 |
| P-27 | Is a PL-quenching claim backed by intensity against pressure with stated collection conditions? (Benchmark: the power-dependent intensities of Liu et al. 2019, doi:10.1126/sciadv.aav9445) | ad hoc, PL | III.B |
| P-28 | Is the sample–diamond interface treated in the reflectivity bound? | ad hoc, FIR; unverified judgement | III.C, IV |

## Part B: Reference triage

Records were checked with `verify_citations.py` using identifiers looked up for this review (the paper prints none). "Matches" means first author and year agree with the record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [11] Liu 2019 | main comparison; interpretation of red-shift | I, III, IV | matches | none found | high |
| [19] Dragomir 2018 | mode assignment; cation modes | III.C, IV | matches | none found | medium |
| [25] Thouin 2019 | polaronic coupling to low-frequency modes | IV | matches | correction (doi:10.1038/s41563-019-0316-5) | medium |
| [16] Celeste 2019 | hydrostaticity of the FIR medium | II | matches | none found | medium |
| [21], [22] Kahmann 2020, 2022 | defect origin of broad emission | IV | matches | none found | medium |
| [13] Anderson 1989 | gold pressure standard | II | matches | none found | medium |
| [12] Shen 2020 | ruby scale | II | matches | none found | low |
| [17] Faggin & Hines 2004 | fringe removal | II | not checked here (identifier tried resolved to another work); record confirmed in Phase 7 as doi:10.1063/1.1804987 | — | low |
| [26] Jayaraman 1970 | SmS analogy | IV | matches | none found | low |
| [27] Gunnarsson 2003 | Ioffe–Regel limit | IV | matches | none found | medium |
| [28] Penn 1962 | ε∞ against gap | IV | matches | none found | low |

Background, low priority: [1]–[4], [7]–[10], [14], [15], [18], [20], [23], [24] match; [5] matched by volume and page to Steger et al. (doi:10.1039/d1nr06899g); [6] not checked.

Incomplete or placeholder citations: none seen. [19] is cited as an arXiv preprint.

Relevant work not cited: R. J. Angel et al., J. Appl. Cryst. 40, 26 (2007), doi:10.1107/S0021889806045523, which reports that non-hydrostatic stress in silicone oils is detectable as diffraction-peak broadening from about 0.9 GPa; the paper uses silicone oil to 10 GPa and reads peak broadening as a property of the sample.
