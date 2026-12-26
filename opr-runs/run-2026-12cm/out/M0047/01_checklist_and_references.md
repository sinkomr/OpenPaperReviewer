# Checklist and reference triage

Techniques: (1) colloidal-probe AFM drainage-force measurement and (2) soft-lubrication theory/scaling. Ad hoc items are written for both.

## Part A: checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind Figs. 2-5 available? | C-AVAILABILITY | p. 10 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | pp. 3-8 |
| P-3 | Does each quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY | p. 3 |
| P-4 | Are calibration uncertainties carried into F_EHA and kappa_n? | C-UNCERTAINTY | Figs. 4, 5 |
| P-5 | Is each calibration described? | C-UNCERTAINTY | p. 3 |
| P-6 | Is the effect shown to vanish on a control (mica; far field)? | C-CONTROLS | Fig. 3 |
| P-7 | Are alternatives (origin error, force-scale error, viscoelasticity, inertia of U) tested? | C-CONTROLS | §4 |
| P-8 | Is every processing step (background, origin shift, binning, differencing) described? | C-PROCESSING | pp. 4-8 |
| P-9 | Are features robust to processing choices? | C-PROCESSING | Figs. 4, 5 |
| P-10 | Is the evidence proportionate to each claim, with independent lines? | C-EVIDENCE | all |
| P-11 | Do abstract and conclusions state no more than the results? | C-EVIDENCE | pp. 1, 8 |
| P-12 | Is any value beyond a theoretical limit (F_EHA/F0 > 1)? | C-EVIDENCE | Figs. 4, 5 |
| P-13 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-14 | Do derived numbers recompute (2.2235, G, speeds)? | C-CONSISTENCY | pp. 3-8 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-5 |
| P-16 | Are the number of runs and unit of replication stated? | C-STATISTICS | p. 3 |
| P-17 | Are analysis choices (positive values only, axis limits) disclosed? | C-STATISTICS | Figs. 4, 5 |
| P-18 | Does the scatter fit the stated uncertainties? | C-STATISTICS | Fig. 5 |
| P-19 | Is k_c calibrated independently of the measured effect, with a usable uncertainty? Benchmark: Craig & Neto 2001 (C-012, abstract only) | ad hoc (AFM) | p. 3 |
| P-20 | Is the separation origin fixed with a stated uncertainty, small against d? Benchmark: unverified judgement | ad hoc (AFM) | pp. 4, 6 |
| P-21 | Is cantilever acceleration accounted for? Benchmark: Vinogradova & Yakubov 2003 (C-011, not opened; unverified judgement) | ad hoc (AFM) | pp. 4, 7 |
| P-22 | Are data beyond weak deformation compared with the nonlinear solution? Benchmark: Wang et al. 2015 (C-004) | ad hoc (theory) | Fig. 5 |
| P-23 | Is a soft gel's frequency-dependent modulus considered? Benchmark: Zhang et al. 2022 (C-002) | ad hoc (theory) | PDMS70 |

Dropped: C-CONTROLS "protection against expectation" (instrumented force curves; no allocation) and C-CONSISTENCY "separate measurements, separate data" is kept inside P-15 (no repeated panels seen).

## Part B: references

Records were checked against Crossref with DOIs found by the reviewer (the paper prints none). All 39 entries with a findable DOI or arXiv id match their records. The one notice found is a correction on Saintyves et al. 2016 (doi:10.1073/pnas.1616995113), which the paper cites itself. Israelachvili 2011 (book) was not checked.

| Reference | Role | Where | Record | Priority |
|---|---|---|---|---|
| Bertin et al. 2022 | theoretical basis (eq. 3.2) | §1, §3, §4.2 | matches | high |
| Kaveh et al. 2014 | prior measurement of the same effect | §1 | matches | high |
| Wang et al. 2015 | prior force/thickness result | §1 | matches | medium |
| Zhang et al. 2022 | method for E | §2 | matches | high |
| Zhang et al. 2020 | method for E | §2 | matches | medium |
| Craig & Neto 2001 | basis of calibration | §2 | matches | medium |
| Bertin et al. 2025 | retraction theory | §1, §4.2 | matches | medium |
| Rizzo et al. 2026 | viscoelastic retraction | §1, §4.2 | matches | medium |
| Shao et al. 2023 | retraction observations | §1, §4.2 | matches | medium |
| Liu et al. 2022 | relaxation at fixed separation | §4.2 | matches | medium |
| Wu et al. 2023 | branch-dependent film thickness | §1, §4.2 | matches | low |
| Horn et al. 2000 | source of eq. (3.1) | §3 | matches | low |
| Leroy et al. 2012 | stiffness scaling | §1, §3 | matches | medium |

Background, low priority, records match: Bertin 2021; Brau 2016; Chandler 2020; Davies-Strickleton 2018; Davis 1986; Essink 2021; Francis 2001; Guan 2017; Johnson 1971; Karan 2021; Karnal 2023; Leroy & Charlaix 2011; Pandey 2016; Rallabandi 2024; Saintyves 2016 (correction cited); Salez 2015; Sekimoto 1993; Skotheim 2004, 2005; Urzay 2007; Vinogradova & Feuillebois 2000; Vinogradova & Yakubov 2003; Wang 2017, 2018; Weekley 2006; Williams 2026; Zhang 2025.

Incomplete citations: none found. Uncited relevant work: none added; the paper already lists Davis et al. 1986, whose nonlinear half-space theory is not used for comparison.
