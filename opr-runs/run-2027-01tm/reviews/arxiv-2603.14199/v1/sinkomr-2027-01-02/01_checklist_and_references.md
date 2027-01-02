# Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth, AFM, STEM, ARPES (6, 21.2, 40.8 eV), trARPES, STS, RMCD, DFT/tight binding, film transfer. Ad hoc items are written for ARPES/trARPES, STS and DFT. Their benchmarks are sources read in this run; where none was, the item is marked as unverified judgement. All core cards apply.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available in a usable form? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis (fits, gap extraction, dichroism scaling) described well enough to repeat? | C-AVAILABILITY | Methods, SI |
| P-3 | Do gaps, phases and amplitudes carry uncertainties and their origin? | C-UNCERTAINTY | Figs. 2, 4g, S14, S18 |
| P-4 | Are uncertainties carried into comparisons (factor of two, 2.4 Å vs 2.96 Å)? | C-UNCERTAINTY | pp. 7, 14 |
| P-5 | Are energy and instrument calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where edge states and inversion should be absent? | C-CONTROLS | S15, Figs. 2, 3 |
| P-7 | Were selection of spots, edges and spectra guarded against expectation? | C-CONTROLS | Figs. 3, 5 |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline interpretations |
| P-9 | Are processing steps described (backgrounds, scaling, fitting windows)? | C-PROCESSING | Figs. 1l, 2d, 3c, S14, S18 |
| P-10 | Are unprocessed data shown or available for headline results? | C-PROCESSING | Figs. 1l, 2d, 4i |
| P-11 | Do headline features survive other processing choices? | C-PROCESSING | dichroism scale, fit windows |
| P-12 | Is the evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE | edge states, MBT/BT, room temperature |
| P-13 | Do abstract and conclusion match the results? | C-EVIDENCE | abstract, conclusion |
| P-14 | Do any values exceed established limits or best prior values without comment? | C-EVIDENCE | gaps |
| P-15 | Are values and samples consistent across text, figures and SI? | C-CONSISTENCY | throughout |
| P-16 | Can derived numbers be recomputed; do figures show what the text says? | C-CONSISTENCY | pp. 7, 14 |
| P-17 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 3, S1-S30 |
| P-18 | Is the number of independent samples, edges and spots stated? | C-STATISTICS | throughout |
| P-19 | Does the scatter fit the stated noise? | C-STATISTICS | Figs. 2c, 3c |
| P-20 | Are matrix-element and final-state effects excluded before orbital character is read from photon-energy contrast? Benchmark: the paper's own Note 1 and Fig. S10 (unverified judgement beyond that). | ad hoc (ARPES) | Figs. 1l, 4i |
| P-21 | Is the phase comparison made between the two bands that bound the inverted gap? Benchmark: logic; ref. 27 was checked and gives no phase rule. | ad hoc (trARPES) | Fig. 2 |
| P-22 | Is edge conductance shown along several edges, in gap, distinguished from step-edge states? Benchmark: ref. 8 (edge spectroscopy of WTe2). | ad hoc (STS) | Fig. 3 |
| P-23 | Does the measured STS gap sit at the energy of the ARPES gap? Unverified judgement. | ad hoc (STS) | Fig. 3 |
| P-24 | Is a topological invariant computed, and do the calculations agree on the gap? Benchmark: ref. 2 (parity invariant for BT films). | ad hoc (DFT) | Figs. 1, 2g, 4h |

## Part B: Reference triage

All 61 references have DOIs; scripts/verify_citations.py returned "matches" for all 61; one notice, an erratum on ref. 23 (author list only; found on re-run in Phase 7).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 2 Liu 2010 | theoretical basis: 2 QL BT is a QSHI, 3 QL trivial | p. 2 | matches | none found | high |
| 15 Förster 2016 | sole support for predicted gaps > 100 meV | p. 3 | matches | none found | high |
| 24 Li 2010 | comparison with earlier BT films | pp. 5, 14 | matches | none found | high |
| 23 Zhang 2010 | comparison with Bi2Se3 study | p. 5 | matches | none found | medium |
| 27 Kim 2021 | interlayer mode; Bi2Se3 phase statement | pp. 7, 8 | matches | none found | medium |
| 7 König 2007 | source of a number (40 meV) | p. 14 | matches | none found | high |
| 8 Tang 2017 | source of a number (45 meV) | p. 14 | matches | none found | high |
| 53 Wu 2018 | source of a number (100 K) | p. 14 | matches | none found | high |
| 35 Xiao 2022 | mechanism of MBT/BT gap | pp. 10-11 | matches | none found | medium |
| 37 Ip 2024 | millimeter-scale transfer (added in Phase 7) | p. 13 | matches | none found | high |
| 26 Yeh and Lindau 1985 | basis of dichroism method | p. 5 | matches | none found | medium (not open) |
| 32 Moes 2024, 33 Zhang 2014 | edge states persist in field | p. 9 | matches | none found | low |

Background, low priority (all records match, no notices): 1, 3-6, 9-14, 16-22, 25, 28-31, 34, 36, 38-52, 54-61.

Incomplete citations: none found.

Relevant work not cited in v1's main text: Kagerer et al., Phys. Rev. Research 5, L022019 (2023), ARPES and MBE of a single MBT septuple layer on 6 QL BT (cited in the SI only). A reader would expect it beside the "first time" statement on MBT/(BT)n.
