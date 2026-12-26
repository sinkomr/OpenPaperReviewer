# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: microwave reflectometry of acoustic resonators (items written), circuit-QED style avoided-crossing spectroscopy (items written), finite-element and electromagnetic simulation (items written), nanofabrication by micro-transfer printing (no items).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Sec. IV–VI, App. F |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | g, Q, C, γc |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | C, projections |
| P-5 | Is each calibration described? | C-UNCERTAINTY | γc, nph |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | coupling, loss |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | loss attribution |
| P-8 | Are processing steps stated? | C-PROCESSING | background subtraction |
| P-9 | Is unprocessed data shown? | C-PROCESSING | Figs. 3–5 |
| P-10 | Do features survive processing choices? | C-PROCESSING | Figs. 4, 5 |
| P-11 | Is evidence in proportion to the claim? | C-EVIDENCE | headline claims |
| P-12 | More than one line of evidence? | C-EVIDENCE | g |
| P-13 | Do conclusions match results? | C-EVIDENCE | abstract, VII |
| P-14 | Are values beyond known limits? | C-EVIDENCE | g, Q |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY | Table II, captions |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY | C, g, Z |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–5 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 3, 4, 14 |
| P-19 | Is the number of independent samples stated? | C-STATISTICS | sweeps, cryo |
| P-20 | Are effect sizes given with spread? | C-STATISTICS | means |
| P-21 | Are selection choices disclosed? | C-STATISTICS | "best" devices |
| P-22 | Does scatter fit the noise? | C-STATISTICS | Fig. 4d,e |
| P-23 | Is internal loss separated by its dependence on power and temperature, with the power-independent channels considered? | ad hoc; benchmark: Wollack et al., Appl. Phys. Lett. 118, 123501 (2021) [27] | Sec. V, App. G |
| P-24 | Are electrode-loss effects tested by varying electrode placement or by simulation? | ad hoc; same benchmark [27] | Sec. V |
| P-25 | Is the coupled-mode model consistent with its equations of motion and able to reproduce the measured splitting? | ad hoc; benchmark: two coupled damped oscillators, derivation in claim D-06 (unverified judgement, no outside source) | Sec. VI, App. F |
| P-26 | Is the predicted g computed with inputs measured under the conditions of the experiment? | ad hoc; unverified judgement | App. F |

No core card was dropped.

## B. Reference triage

Record check for all 45 references with a DOI or arXiv identifier: `matches` (verify_citations.py). Refs. [26] (thesis) and [46] (arXiv preprint, no identifier in the list; read as arXiv:2512.04953) were not machine-checked. Notices: [8] has a published correction (doi:10.1364/optica.6.000410), background use only. The lookup also flags a "correction" on [21] that points to the article's own DOI; no separate notice was found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [17] | design basis, disorder and mode density | II, App. J | matches | high |
| [27] | loss benchmark, Table II, S11 model | IV, V, App. G | matches | high |
| [38], [39] | coupling-rate formula, model | App. F | matches | medium |
| [46] | closest prior release-free coupling | Table II | not checked | high |
| [30] | loss benchmark, frequency shift | App. G, H | matches | medium |
| [21], [29] | room-temperature Q benchmarks | App. G | matches | medium |
| [31] | TLS telegraph noise | App. G | matches | medium |
| [45], [44], [41], [47] | Table II values | App. G | matches | low |
| [18], [19], [16] | prior release-free work | I, VII | matches | medium |

Background, low priority: [1]–[15], [20], [22]–[26], [28], [32]–[37], [40], [42], [43]. No record mismatch.

Incomplete citations: none found. Relevant work not cited: Moores et al., "Cavity quantum acoustic device in the multimode strong coupling regime" (arXiv:1711.05913), a release-free SAW Bragg-mirror cavity strongly coupled to a qubit; a reader of the priority statement would expect it to be distinguished.
