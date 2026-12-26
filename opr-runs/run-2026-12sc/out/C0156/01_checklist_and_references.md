# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: four-probe pulsed I–V diode measurement, flux-flow instability analysis, micromagnetic simulation (MFM, XRD and magnetometry are supporting; no ad hoc items for them).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Are statements about what was checked backed by shown data? | C-EVIDENCE | Sec. II |
| P-3 | Does the scatter fit the stated measurement, and are calculated curves marked? | C-STATISTICS | Figs. 6–9 |
| P-4 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Figs. 6–9 |
| P-5 | Are calibrations and borrowed material constants stated? | C-UNCERTAINTY | pp. 2–3, 10–11 |
| P-6 | Is each processing step (Ic criterion, VLO, velocity) defined and robust? | C-PROCESSING | Figs. 6–9 |
| P-7 | How many devices and repeats; what is the unit of replication? | C-STATISTICS | all transport |
| P-8 | Do text, figures, captions and conclusions agree in values and axes? | C-CONSISTENCY | whole paper |
| P-9 | Is the critical-current criterion stated, with the effect of changing it, and Ic± tabulated? | ad hoc (diode), benchmark C-003 | Figs. 6–7 |
| P-10 | Are controls for geometric asymmetry, trapped field and polarity reversal at zero field shown? | ad hoc (diode), benchmark C-003; C-CONTROLS | Figs. 6–8 |
| P-11 | Is self-heating at the instability tested (pulse width, duty cycle)? | ad hoc (instability), benchmark C-017 | Figs. 8–9 |
| P-12 | Are comparisons with other samples or works made at matched conditions, with alternatives tested? | C-EVIDENCE | abstract, pp. 6–14 |
| P-13 | Is an inferred vortex distribution tested by imaging or modelling? | C-CONTROLS | Sec. III B |
| P-14 | Are interpretations of magnetization loops tested? | C-CONTROLS | p. 6 |
| P-15 | Is the simulation checked for mesh convergence and against the measured magnetization? | ad hoc (micromagnetics), benchmark C-018 | Fig. 3 |

Dropped: no core card was dropped whole. The image-duplication question (C-CONSISTENCY 4) was checked by eye and found nothing.

## Part B: Reference triage

The paper's reference list gives an identifier only for [23]. The others were found by Crossref bibliographic search and checked with `verify_citations.py`: 52 of 52 identifiers looked up match the printed reference. [29] (Larkin and Ovchinnikov, JETP 1975) has no identifier and was not checked. One notice: [35] has an erratum (doi:10.1134/s1063776123110171); [35] supports background only and the erratum was not read.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [10] | benchmark (65%) | p. 14 | matches | medium |
| [14] | theoretical basis of the mechanism | pp. 7, 10 | matches | high |
| [17] | benchmark (54%) | p. 14 | matches | medium |
| [18] | benchmark (40%), earlier result | pp. 1, 14 | matches | medium |
| [23] | method of simulation, comparison, earlier result | pp. 1–9, 14 | matches | high |
| [37] | sole support with [53] for bare-NbN velocity comparison | p. 13 | matches | high |
| [38], [45] | effective thickness, AlN thickness, proximity | pp. 4, 6 | matches | medium |
| [39] | NbN Tc values | pp. 2 | matches | low |
| [40] | saturation field | pp. 1, 11, 13 | matches | medium |
| [41] | NbN parameters (ρN, ξ, D), Tc | pp. 2–11 | matches | high |
| [49] | gap ratio | p. 10 | matches | medium |
| [50], [51] | vortex nucleation in S/F hybrids | pp. 10–11 | matches | medium |
| [52] | depairing expression | p. 11 | matches | medium |
| [53] | bare-NbN velocity comparison | p. 13 | matches | high |

Background, low priority (records match): [1]–[9], [11]–[13], [15], [16], [19]–[22], [24]–[28], [30]–[36], [42]–[44], [46]–[48].

Incomplete citations in the text: none found. Uncited work a reader would expect: none named.
