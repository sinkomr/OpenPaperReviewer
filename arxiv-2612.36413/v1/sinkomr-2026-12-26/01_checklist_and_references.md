# Phase 1: Checklist and references

## Part A: Checklist

Techniques: scanning tunneling microscopy, scanning capacitance positioning, tunneling spectroscopy, RF shot-noise measurement. Ad hoc items are written for the noise measurement and STM imaging.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or reproducible from the description? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted quantities carry uncertainties, propagated? | C-UNCERTAINTY | Sec. VI-VII |
| P-3 | Is each instrument's calibration described and referenced? | C-UNCERTAINTY | Sec. III, VI |
| P-4 | Is there a control where the answer is known? | C-CONTROLS | Sec. VII |
| P-5 | Are ordinary alternatives to interpretations tested by measurement? | C-CONTROLS | Sec. VII |
| P-6 | Are processing steps and parameters described; raw data shown; robust to choices? | C-PROCESSING | Sec. V, Figs. 6, 7 |
| P-7 | Do conclusions correspond to results, no more strongly? | C-EVIDENCE | Abstract, Sec. VIII |
| P-8 | Do values lie beyond established limits without comment? | C-EVIDENCE | Figs. 6c, 7c |
| P-9 | Are units, values and panel references consistent and recomputable? | C-CONSISTENCY | all figures |
| P-10 | Are numbers of independent junctions and exclusions stated? | C-STATISTICS | Sec. V, VII |
| P-11 | Is the absolute noise gain checked on a junction of known Fano factor (metal-vacuum-metal, F = 1)? | ad hoc: Massee et al. 2018 [C-003], Bastiaans et al. 2018 [C-004] | Sec. VI-VII |
| P-12 | Does the calibration verify the zero-bias thermal noise or use a temperature series? | ad hoc: Massee et al. [C-003]; Shpagina et al. [C-006] | Sec. VI |
| P-13 | Is finite junction resistance and series resistance handled? | ad hoc: Massee et al. [C-003] | Sec. VI |
| P-14 | Is spatial resolution measured (edge width, known periodicity) with length calibration? | ad hoc: unverified judgement | Sec. III |

No core card was dropped. The "protection against expectation" item of C-CONTROLS does not apply to an instrument paper.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] Blanter and Buttiker 2000 | basis of the F range; theory | Intro, Sec. VII | matches | none found | high |
| [14] Tikhonov et al. 2020 | sole support that exact F does not matter; method of local spectroscopy | Intro, Sec. VII | matches | none found | high |
| [19] Gramespacher and Buttiker 1999 | basis of the instrument's goal | Intro | matches | none found | high |
| [20] Massee et al. 2018 | prior STM noise work | Intro | matches | none found | high |
| [21] Bastiaans et al. 2021 | prior STM noise work | Intro | matches | none found | medium |
| [27] Tikhonov et al. 2014 | basis of calibration method | Sec. VI | matches | none found | medium |
| [28] Shpagina et al. 2026 | basis of calibration method | Sec. VI | matches (arXiv record; no DOI given) | not checked | medium |

Background, low priority: [1], [3]-[13], [15]-[18], [22]-[26]. Records looked up for [8], [10], [22], [24], [25], [26] match; the others are not checked (no identifier printed).

Incomplete or placeholder citations: none seen.

Relevant work not cited: Bastiaans et al., Rev. Sci. Instrum. 89, 093709 (2018) [C-004], a MHz STM noise amplifier demonstrated with Poissonian noise on Au(111); a reader would expect it as the benchmark for the gold measurement.
