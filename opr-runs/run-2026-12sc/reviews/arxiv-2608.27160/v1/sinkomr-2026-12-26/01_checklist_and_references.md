# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: resistive cryogenic thermometry with a BDD film; wide-field CW ODMR magnetometry of superconductors; microwave delivery by a conductive thin film. Ad hoc items are written for the first two. Items without an opened benchmark are marked unverified judgement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported temperatures and fields carry uncertainties, and how were they obtained? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is the thermometer calibration described (reference, conditions, residuals)? | C-UNCERTAINTY | Fig. 1f |
| P-4 | Is there a comparison in which each effect should be absent (laser off, microwave off, above Tc)? | C-CONTROLS | Figs. 2–4 |
| P-5 | Is every ordinary alternative to the thermal reading of the BDD signal tested by a measurement? | C-CONTROLS | Figs. 2b, 3i–l |
| P-6 | Are normalization, fitting and pixel processing steps described? | C-PROCESSING | Figs. 3, 4 |
| P-7 | Does each conclusion correspond to a result, at the same strength? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do samples, values and figures agree across the paper and with its sources? | C-CONSISTENCY | whole paper |
| P-9 | Are the numbers of runs and samples stated? | C-STATISTICS | Figs. 2–4 |
| P-10 | Is the scatter of the traces what the measurement should give? | C-STATISTICS | Figs. 3i–l, 4b |
| P-11 | Is the thermometer's self-heating and excitation-current dependence checked? | ad hoc, unverified judgement | thermometry |
| P-12 | Is the thermometer's response tested for electrical pickup from the microwave drive? | ad hoc, unverified judgement | Figs. 2b, 3i–l |
| P-13 | Is the gradient between thermometer and sample position bounded? | ad hoc, unverified judgement | Figs. 2–4 |
| P-14 | Is the cooling and field history (zero-field or field cooled) stated? | ad hoc [C-002 states it for the related measurement] | Figs. 3, 4 |
| P-15 | Are the map features assigned to identified crystals? | ad hoc, unverified judgement | Fig. 3 |

Dropped: none of the core cards; the sub-items on randomization and blinding (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2) do not apply.

## Part B: Reference triage

Record checks for [1]–[39] were run with `verify_citations.py` in this run: all 39 records match. The only notice reported is an erratum on [1] (doi:10.1038/nphys1937), a background reference.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [17] | earlier BDD antenna; support for operation conditions | p. 1 | matches | none | high |
| [18] | same, high pressure and temperature | p. 1 | matches | none | medium |
| [30] | doping states and Tc of the crystals | p. 2 | matches | none | high |
| [31] | comparison for the 94.3 K Bi-2223 result | p. 3 | matches | none | high |
| [19–23] | NV thermometry loses sensitivity when cold | p. 1 | matches | none | medium |
| [32] | boron concentration controls R(T) | p. 3 | matches | none | medium |
| [33, 34] | high-temperature operation of BDD elements | p. 3 | matches | none | low |
| [25, 26] | BDD growth | p. 1 | matches | none | low |

Background, low priority (records match): [1]–[16], [24], [27]–[29], [35]–[39]; [1] carries an erratum.

Incomplete citations: none.

Uncited work a reader would expect: none named; no outside source was identified and opened for this.
