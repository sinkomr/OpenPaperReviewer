# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply; none dropped. Items on animal-style randomization are answered under blinding and analysis choices.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or reproducible from the description? | C-AVAILABILITY | Data statement, SM Notes 4-10 |
| P-2 | Do densities, fields and effective densities carry uncertainties, carried through? | C-UNCERTAINTY | Notes 2, 3, 10 |
| P-3 | Is the gate/density/field calibration described and self-consistent? | C-UNCERTAINTY | Figs. 3i, S2, S3 |
| P-4 | Is there a control where each claimed effect should be absent? | C-CONTROLS | Device 3; pump wavelengths |
| P-5 | Is each ordinary alternative excluded by a measurement? | C-CONTROLS | p. 8 |
| P-6 | Were analysis choices and representative selections disclosed or protected from expectation? | C-CONTROLS, C-STATISTICS | thresholds, windows |
| P-7 | Is every processing step described with parameters, raw data shown, and robust? | C-PROCESSING | second derivatives, thresholds |
| P-8 | Is the evidence proportionate and from independent methods? | C-EVIDENCE | headline claims |
| P-9 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, summary |
| P-10 | Same samples and values everywhere; numbers recomputable; figures show what is said; separate panels separate data | C-CONSISTENCY | all |
| P-11 | Is the number of devices, spots and cooldowns behind each result stated? | C-STATISTICS | all |
| P-12 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 4d, S8, S10 |
| P-13 | Are both layers' densities determined independently at a claimed excitonic-insulator state? | ad hoc (dual-layer optical phase diagrams; benchmark C-001, C-002) | Fig. 3 |
| P-14 | Is the 2s sensor's sensitivity accounted for once the sensor layer is doped? | ad hoc (2s sensing; benchmark C-002, C-003) | Fig. 3 |
| P-15 | Are photodoping and optical charge transfer through the spacer tested? | ad hoc (optical doping of hBN-separated bilayers; benchmark C-004) | Fig. 4, S11 |
| P-16 | Is a pump-on signal separated from laser heating and probe-induced effects? | ad hoc (optical pumping; benchmark C-004) | Fig. 4, S12, S13 |

Ad hoc items were written for: dual-gate excitonic-insulator phase diagrams, 2s exciton sensing, optical pumping of hBN-separated bilayers. Techniques used by the paper: reflection-contrast spectroscopy, exciton/trion charge sensing, dual gating, CW optical pumping, temperature dependence.

## Part B: Reference triage

Record check: `verify_citations.py` on the 59 references with a DOI or arXiv identifier (DOIs from the Crossref record of the published paper): 58 match; [51] flagged only on year, an arXiv preprint with no year printed. [39] is the supplement, [46] and [47] are textbooks: not checked. One notice: [20] (Jin et al., Nature 567, 76) has a published correction (doi:10.1038/s41586-019-1206-3); it is background only.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [41] Zhang et al. | precedent for hybrid excitonic insulator; capacitance method [S2] | pp. 5-6, SM Note 3 | matches | high |
| [54] Gu et al. | precedent for dipolar excitonic insulator | p. 6 | matches | high |
| [44] Tüğen et al. | exclusion of direct optical injection; long lifetimes | p. 8, Note 10 | matches | high |
| [57] Rivera et al. | 230 meV offset | p. 8 | matches | high |
| [58] Torun et al. | offset | p. 8 | matches | medium |
| [48] Kistner-Morris et al. | type-I alignment | p. 5 | matches | medium |
| [6] Xu et al. | 2s sensing, intralayer states | p. 5 | matches | medium |
| [38] Ma et al. | spacer suppresses tunneling | p. 4 | matches | medium |
| [43] Mahdikhany et al. | microsecond lifetimes | Note 10 | matches | low |
| [22] Zeng et al. | fractional exciton states (background) | p. 3 | matches | low |

Background, low priority: [1-5], [7-21], [23-37], [40], [42], [45], [49-53], [55], [56], [59-62]; records match, notice only on [20].

Incomplete or placeholder citations: none.

Relevant work not cited: none named. The relevant precedent for fractional hybrid states, [41], is cited, but only for the integer state.
