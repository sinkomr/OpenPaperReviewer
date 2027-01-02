# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: microwave-resonator kinetic inductance; power-law analysis of the penetration depth; nonlinear Meissner measurement. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SI B, Methods |
| P-3 | Do quantities carry uncertainties with their origin? | C-UNCERTAINTY | Figs. 2, 3, 7; Table II |
| P-4 | Are uncertainties (f(0), geometry, Q) carried through? | C-UNCERTAINTY | n, δλ², I |
| P-5 | Is the power and current calibration described and consistent? | C-UNCERTAINTY | Eq. 13, Figs. 3, 7 |
| P-6 | Is there a control in which the effect should be, and is, absent? | C-CONTROLS | Al, NbSe2 |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | T and I dependence |
| P-8 | Is every processing step described? | C-PROCESSING | SI B |
| P-9 | Do results survive reasonable processing changes (f(0), window, exclusion)? | C-PROCESSING | n, m |
| P-10 | Does evidence match the size of the tier-3 claim? | C-EVIDENCE | nodal claim |
| P-11 | Does an independent kind of measurement support the headline? | C-EVIDENCE | whole |
| P-12 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, end |
| P-13 | Are values within established limits and theory? | C-EVIDENCE | Doppler scale, Eq. 1 |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | Figs. 2/5/7, text |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 1, 2, 13 |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2A, 7 |
| P-17 | Are sample numbers and exclusions stated? | C-STATISTICS | devices, points |
| P-18 | Is the scatter consistent with the error bars? | C-STATISTICS | Figs. 2B, 9 |
| P-19 | Is the two-level-system frequency shift measured or bounded (reference resonator, high-T sweep)? Benchmark: McRae et al., arXiv:2006.04718; Kreidel et al., arXiv:2407.09916 | ad hoc | Figs. 2, 5, 9 |
| P-20 | Is probe self-heating excluded (electron-phonon or boundary-resistance bottleneck)? Benchmark: Giazotto et al., arXiv:cond-mat/0508093 | ad hoc | Figs. 3, 6, 7 |
| P-21 | Is the exponent fitted with f(0) free and against activated multi-gap forms? Benchmark: Prozorov and Giannetta, arXiv:cond-mat/0605612 | ad hoc | Fig. 2 |
| P-22 | Does the proposed node geometry give the observed powers for the current direction used? Benchmark: as P-21 | ad hoc | p.5 |
| P-23 | Is the Doppler energy larger than the thermal energy where linear-in-current behaviour is claimed? Benchmark: Xu, Yip and Sauls, arXiv:cond-mat/9502110 | ad hoc | Fig. 3G |

Core items on blinding and randomization (C-CONTROLS 2) were dropped: not applicable to this kind of measurement.

## Part B: Reference triage

Record check: DOIs supplied by the reviewer were looked up in one run of verify_citations.py. The paper prints no DOIs.

| Ref | Role | Record | Priority |
|---|---|---|---|
| [20] Xu, Yip, Sauls | theory basis of ANLME and crossover | matches | high |
| [19] Yip, Sauls | theory basis | matches | high |
| [23] Sauls 2022 | support for "impurity states give no \|I\|" and ANLME | matches | high |
| [25] Kreidel et al. | method and validation | matches | high |
| [45] Wilcox et al. | vortex-flow argument; disorder | matches | high |
| [38] Piva et al. | prior pairing claim | matches | medium |
| [40] Guguchia et al. | prior λ measurement | matches | medium |
| [14] Prozorov, Giannetta | λ review | matches | medium |
| [18] Vorontsov et al. | s± power laws | matches | medium |
| [17] Bang | s± power laws | matches | medium |
| [39] Luo et al. | prior pairing claim | matches | low (no open copy) |
| [11] Kim et al. | "might not be s-wave" | not checked (no identifier found) | low |

Background, low priority, records matching or not checked: [1]–[10], [12], [13], [15], [16], [21], [22], [24], [26]–[37], [41]–[44], [46]–[54]. No notices were reported by the lookup. [21] prints the author name as "Stojkovi" (a letter is missing).

**Incomplete citations:** none in the text. "(see SI)" pointers with nothing behind them are listed in the extraction.

**Relevant work not cited:** McRae et al., "Materials loss measurements using superconducting microwave resonators" (arXiv:2006.04718), which gives the two-level-system frequency shift that applies to any such resonator at these temperatures.
