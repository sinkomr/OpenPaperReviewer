# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Dropped: C-CONTROLS 2 (randomization and blinding do not apply to a single-composition materials characterization).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | fits, ANC, VRH, Tauc |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | lattice, Eg, Ea, TCR, β |
| P-4 | Are uncertainties propagated? | C-UNCERTAINTY 2 | derived quantities |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY 3 | LCR, XPS, XRD |
| P-6 | Is there a control in which the effect is absent? | C-CONTROLS 1 | every "Mn substitution" statement |
| P-7 | Are ordinary alternatives tested? | C-CONTROLS 3 | mechanisms, gaps, ANC |
| P-8 | Is each processing step described? | C-PROCESSING 1 | XRD, PDF, topography, fits |
| P-9 | Is unprocessed data shown? | C-PROCESSING 2 | impedance, XPS |
| P-10 | Do features survive processing choices? | C-PROCESSING 3 | Tauc, TCR, fit ranges |
| P-11 | Is evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | dual-gap attribution |
| P-12 | Do independent measurements support headlines? | C-EVIDENCE 2 | NTC, mechanisms |
| P-13 | Are conclusions matched to results? | C-EVIDENCE 3 | abstract, Sec. 4 |
| P-14 | Do values exceed known limits? | C-EVIDENCE 4 | PDF resolution, εr |
| P-15 | Same values and samples everywhere? | C-CONSISTENCY 1 | c, composition, εr |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | V, Eg, TCR, β, H |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4, 6c, 6.3, 7 |
| P-18 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 4a/4c |
| P-19 | Is the number of samples stated? | C-STATISTICS 1 | pellets, grains |
| P-20 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | grain size, ANC |
| P-21 | Are analysis choices disclosed? | C-STATISTICS 3 | fit ranges 473–673 K, fit lines |
| P-22 | Is the scatter in keeping with the method? | C-STATISTICS 4 | Fig. 5b, Fig. 7 |

Techniques used: powder XRD, PDF, SEM topography, XPS, diffuse reflectance, impedance spectroscopy, thermistor analysis. Ad hoc items written for powder XRD/PDF, XPS, reflectance and impedance/conductivity.

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-23 | Is the cell compared with published structures of the parent compound? | ad hoc | Zhang et al. 2013, doi:10.1038/srep01265 |
| P-24 | Is the Q range sufficient for the G(r) detail shown (Δr ≈ π/Qmax)? | ad hoc | unverified judgement (Fourier sampling) |
| P-25 | Are band gaps compared with those of the unsubstituted compound? | ad hoc | Su et al. 2026, doi:10.1038/s41427-026-00655-6; Vavilapalli et al. 2022, doi:10.1038/s41598-022-08966-8 |
| P-26 | Does the assigned conduction model predict the measured n(T)? | ad hoc | Ghanta et al., arXiv:2510.25325 (summary of the model predictions) |
| P-27 | Are equivalent-circuit element values and fit quality reported? | ad hoc | unverified judgement |
| P-28 | Are XPS energies charge-referenced and states quantified? | ad hoc | unverified judgement |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on the DOIs found for these entries (17 records, all match).

| Ref | Role; where cited | Record | Notices | Priority |
|---|---|---|---|---|
| [43] Su 2026 | dual gap of KBFO; Sec. 3.4 | matches | none found | high |
| [35] Vavilapalli 2022 | KBFO gap range, K XPS; Sec. 3.3, 3.4 | matches | none found | high |
| [50] Megdiche 2014 | OLPT model; Sec. 3.6 | matches | none found | high |
| [59] Hanen 2020 | basis of ANC; Sec. 3.7 | matches | none found | high |
| [20] Zhang 2017 | KBFO calcination; Introduction | matches | none found | medium |
| [22]–[24] Rai and Molli | monoclinic phase; Sec. 3.1 | match | none found | medium |
| [36] Hao 2018 (K2V8O21) | K 2p comparison; Sec. 3.3 | matches | none found | medium |
| [37] Vavilapalli 2021 | Bi, Fe XPS; Sec. 3.3 | matches (title not in reference text) | none found | medium |
| [38], [40] | Mn XPS; Sec. 3.3 | match | none found | medium |
| [53] Yamamoto 2022 | VRH equation; Sec. 3.6 | matches | none found | medium |
| [68] Batista 2025 | β value in Table 3 | matches | erratum doi:10.1016/j.ceramint.2025.12.253 (not opened) | medium |
| [69] | β values, Table 3 | matches | none found | medium |
| [12] Waerenborgh 2003 | brownmillerite conductivity; Introduction | matches | none found | low |
| [25] Nonato 2019 | high-temperature stability; Introduction | matches | none found | low |

Background, low priority, record not checked (no DOI given in the paper): [1]–[11], [13]–[19], [21], [26]–[34], [39], [41], [42], [44]–[49], [51], [52], [54]–[58], [60]–[67], [70].

Observations on titles only (not opened): [12] is titled for CaAl0.5Fe0.5O2.5+δ while the text attributes a result on Sr2Fe2O5+δ to it; [9]–[11] concern ZrO2, ZnO and CeO2–CuO materials cited for applications of mixed-valence oxides.

Incomplete citations: [29] has no venue; [43] no volume or article number.

Relevant work not cited: Zhang et al., Sci. Rep. 3, 1265 (2013), which reports the crystal structure and optical gap of KBiFe2O5 itself (doi:10.1038/srep01265).
