# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply). Dropped: C-EVIDENCE item 1 (no tier-3 claim).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, with a location? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY | Figs. 4, 6 |
| P-3 | Does each quantity carry an uncertainty and its origin? | C-UNCERTAINTY | N, T, V0, trap frequencies, d, p0 |
| P-4 | Are uncertainties propagated to derived values? | C-UNCERTAINTY | d, p0 |
| P-5 | Are calibrations described? | C-UNCERTAINTY | momentum scale, lattice depth, field |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | loading, confinement, field |
| P-7 | Randomisation, blinding or a fixed analysis? | C-CONTROLS | whole paper |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | zone-edge peak, field fading |
| P-9 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE | headline claims |
| P-10 | Does each conclusion match a specific result? | C-EVIDENCE | abstract, conclusion |
| P-11 | Any value beyond established limits? | C-EVIDENCE | whole paper |
| P-12 | Is every processing step described? | C-PROCESSING | differential images, Fig. 4 rows, fits |
| P-13 | Are unprocessed data shown? | C-PROCESSING | Figs. 4, 6 |
| P-14 | Do features survive processing choices? | C-PROCESSING | zone-edge peak, Fig. 4 |
| P-15 | Are independent repeats stated? | C-STATISTICS | all images |
| P-16 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | visual comparisons |
| P-17 | Are image selection and stopping rules disclosed? | C-STATISTICS | Figs. 2, 7, 8 |
| P-18 | Does the scatter fit the measurement? | C-STATISTICS | Fig. 6 |
| P-19 | Are values and conditions the same everywhere? | C-CONSISTENCY | whole paper |
| P-20 | Do quoted numbers recompute? | C-CONSISTENCY | a_mm, size, band crossings, momentum scale |
| P-21 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 4, 7, 8 |
| P-22 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 7, 8 |
| P-23 | Is ballistic expansion ensured, or are collisions during TOF excluded, when releasing strongly interacting molecules? Benchmark: C-002 | ad hoc (TOF momentum imaging) | Figs. 7, 8 |
| P-24 | Is the TOF position-to-momentum mapping calibrated, including potentials during flight? Benchmark: standard practice for momentum calibration | ad hoc (TOF momentum imaging) | Figs. 2, 7, 8 |
| P-25 | Does a modulation-spectroscopy assignment account for resolution and transfer efficiency before quoting band fractions? Benchmark: C-007 | ad hoc (modulation spectroscopy) | Figs. 3, 4 |
| P-26 | Is a protocol called counterdiabatic an added compensating term, or a shortcut of another kind? Benchmark: C-006 | ad hoc (shortcut loading) | Secs. I, II |
| P-27 | Are scattering lengths and molecular size taken from the right parameterisation? Benchmarks: C-003, C-004, C-005 | ad hoc (Feshbach tuning) | Sec. III |

Techniques with ad hoc items: TOF momentum imaging, modulation spectroscopy, shortcut loading, Feshbach tuning. No ad hoc items for Bragg differential imaging (covered by core cards).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs looked up by the reviewer (the paper prints none). No record carries a correction or retraction flag.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [32] Wang et al. 2023 | the group's earlier experiment: lifetime baseline, IQ modulation, sample preparation | pp. 2, 3 | matches | high |
| [21] Bartenstein et al. 2005 | numbers: scattering lengths, molecular size | pp. 2, 9, 10 | matches | high |
| [17] Chin et al. 2010 | molecular size | pp. 2, 10 | matches | high |
| [35] Petrov et al. 2004 | a_mm = 0.6 a | p. 9 | matches | medium |
| [33] Heinze et al. 2011 | basis of the spectroscopy | p. 3 | matches | medium |
| [7] Parker et al. 2013 | ferromagnetic analogy, domains | pp. 1, 2, 7 | matches | low |

Background, low priority, records matching: [1]–[6], [8]–[16], [18]–[20], [22]–[31], [34].

Incomplete or placeholder citations: none found.

Relevant work not cited: J. K. Chin et al., Nature 443, 961 (2006) (C-002) reported that strongly interacting 6Li2 pairs expanding from a lattice of 532 nm spacing gave a diffuse cloud through elastic collisions, and ramped the field to prevent it. A reader would expect it beside Figs. 7 and 8.
