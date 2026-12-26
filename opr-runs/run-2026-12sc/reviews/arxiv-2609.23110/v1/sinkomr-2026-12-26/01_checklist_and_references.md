# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: NTL-assisted athermal-phonon readout with a NbSi TES (items written), NTD-Ge calorimetry with ionization/heat discrimination (items written), laser and 71Ge calibration (items written), field simulation (covered by P-20). No core card dropped. No user concerns (standard review).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | App. C, D |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Eqs. (1)-(2), eps values |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Fano factor, eps_NTL |
| P-5 | Is each calibration described? | C-UNCERTAINTY | App. C |
| P-6 | Is each effect shown absent where it should be (control)? | C-CONTROLS | background, tail |
| P-7 | Are selection and analysis choices protected against expectation? | C-CONTROLS | runs used |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | attributions |
| P-9 | Is every processing step described? | C-PROCESSING | filter, cuts |
| P-10 | Are raw data shown for headline results? | C-PROCESSING | Fig. 3b, 5d |
| P-11 | Do features survive other processing choices? | C-PROCESSING | integral vs template |
| P-12 | Is evidence proportional to tier-3 claims? | C-EVIDENCE | first, LEE rejection |
| P-13 | Is there more than one line of evidence for headline claims? | C-EVIDENCE | |
| P-14 | Do conclusions match results in scope? | C-EVIDENCE | Abstract, Sec. VI |
| P-15 | Are the same samples and values used everywhere? | C-CONSISTENCY | mass, resolution |
| P-16 | Do quoted numbers recompute? | C-CONSISTENCY | Eq. (1), gains |
| P-17 | Do figures show what the text says, and are panels distinct data? | C-CONSISTENCY | Figs. 2, 3, 6 |
| P-18 | Are sample size and unit of replication stated? | C-STATISTICS | one device, event counts |
| P-19 | Are effect sizes and exclusions given, and does scatter fit? | C-STATISTICS | Figs. 4, 6, 7 |
| P-20 | Is position dependence of the NTL response measured, not only simulated? No benchmark source opened: unverified judgement | ad hoc | Sec. II, App. D |
| P-21 | Is charge calibration verified by quantised laser peaks and Poisson statistics? Benchmark: Romani et al. 2018 [C-003] | ad hoc | Fig. 2 |
| P-22 | Is rejection of heat-only events quantified (efficiency, leakage, energy range) and compared with earlier Ge heat/ionization results? Benchmark: EDELWEISS 2020 [C-001] | ad hoc | Sec. V |
| P-23 | Is the low-energy excess claim made in the energy range where the excess is reported? Benchmark: EXCESS workshop report [C-004] | ad hoc | Abstract, Sec. V |
| P-24 | Are tail/trapping/impact-ionization contributions quantified? Benchmark: Romani et al. model trapping and impact ionization against the laser spectrum [C-003] | ad hoc | Fig. 2 |

## Part B: Reference triage

Record checks: 53 references with a DOI link in the PDF were looked up with `verify_citations.py` on 2026-12-26: 51 match; [4] and [16] were flagged "year differs" (the reference as printed gives volume and article number but no year in the extracted text: not an error). Notice found: [22] carries a correction (doi:10.1103/2tcc-bqck), a background reference. Not checked (no identifier): [23], [25], [35], [45], [46].

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] EDELWEISS 2020 | Ge NTD resolution benchmark; Fano agreement | Sec. III, V | matches | high |
| [12] Lowe 1997 | Fano factor below 1 keV | Sec. III | matches | medium |
| [30] Anthony-Petersen 2025 | LEE; 1-10 eV TES resolution | Intro, V | matches | medium |
| [43] CRESST 2024 | 1-10 eV resolution | V | matches | medium |
| [28], [29] EXCESS, Baxter review | definition of the low-energy excess | Intro | matches | high |
| [17] SuperCDMS 2018 | Si single-charge; far-IR background | Intro, IV | matches | medium |
| [41] Romani 2018 | single e-h in Si; background origin | IV | matches | medium |
| [44] Li et al. 2025 | "no data exist below 250 eV" | VI | matches | medium |
| [36] Macfarlane 1957 | 4.5 mm absorption length | III | matches | low |
| [26], [27] HVeV | suppression of LEE in such devices | Intro | matches | low |

Background, low priority (records match unless noted above): [1]-[11], [13]-[16], [19]-[25], [31]-[35], [37]-[40], [42], [45]-[58].

Incomplete citations: none as placeholders; [23] is a patent and [35] a web page.

Uncited work a reader would expect: SELENDIS (Lattaud et al., arXiv:2112.11759), a Ge NTL bolometer that reported single-pair events in laser data without resolved peaks; and the CRYOSEL NbSi-sensor Ge detector (Lattaud et al., arXiv:2311.01554), the closest precursor of a two-sensor Ge device for heat-only rejection.
