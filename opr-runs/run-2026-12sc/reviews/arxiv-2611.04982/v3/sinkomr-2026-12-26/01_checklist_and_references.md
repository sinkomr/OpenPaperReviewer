# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped: C-CONTROLS item 2 (randomization and blinding), which does not apply to a process demonstration of this kind.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind Figs. 5–7 and the spread values available, and is there a data statement? | C-AVAILABILITY | whole paper |
| P-2 | Is each analysis step (XRR model, gap extraction, line fits, MAD estimate) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | pp. 9–12, 18–23 |
| P-3 | Do Jc, Ic, spread, Rsg/RN, thickness and the 0.4 ratio carry uncertainties, and are they propagated? | C-UNCERTAINTY | pp. 8–12 |
| P-4 | Is there a control without the claimed cause (no seed, no re-seed)? | C-CONTROLS | Figs. 1, 2 |
| P-5 | For each headline interpretation, is every ordinary alternative tested (series resistance, area bias, edge leakage, noise suppression of Ic, proximity effect)? | C-CONTROLS | pp. 8–12 |
| P-6 | Are outlier exclusion and the choice of the reported chip disclosed with counts? | C-STATISTICS, C-PROCESSING | pp. 11–12 |
| P-7 | How many devices, wafers and films stand behind each result? | C-STATISTICS | Figs. 5–7 |
| P-8 | Does each conclusion correspond to a result, stated no more strongly? | C-EVIDENCE | abstract, p. 13 |
| P-9 | Is each headline claim supported by more than one independent measurement? | C-EVIDENCE | pp. 8–13 |
| P-10 | Do values agree across text, figures, captions, supplement and listing? | C-CONSISTENCY | whole paper |
| P-11 | Can derived numbers be recomputed (RRR, strain, ξ, Ic, Jc)? | C-CONSISTENCY | pp. 2, 11, 12, 21, 25 |
| P-12 | Is the Ambegaokar-Baratoff Ic checked against a measured supercurrent? Benchmark: Ambegaokar and Baratoff, PRL 10, 486 (1963), doi:10.1103/PhysRevLett.10.486 (the relation is a theoretical maximum for an ideal junction); Fulton and McCumber, PR 175, 585 (1968), doi:10.1103/PhysRev.175.585 (strong coupling lowers it) | ad hoc (tunnel junctions) | Figs. 5–7 |
| P-13 | Is the barrier shown to be a tunnel barrier by the temperature dependence of its resistance, with data? Benchmark: Jönsson-Åkerman et al., APL 77, 1870 (2000), doi:10.1063/1.1310633 | ad hoc (tunnel junctions) | p. 11 |
| P-14 | Is sub-gap leakage and the gap-edge width reported per junction, with the evaluation voltage? Benchmark: Face and Prober, J. Appl. Phys. 62, 3257 (1987), doi:10.1063/1.339332 | ad hoc (tunnel junctions) | pp. 8–9 |
| P-15 | Is wafer-scale spread given with yield, the number of junctions and the area over which it holds? Benchmark: Kreikebaum et al., Supercond. Sci. Technol. 33, 06LT02 (2020), doi:10.1088/1361-6668/ab8617 | ad hoc (wafer probing) | pp. 11–13 |
| P-16 | Is the α/β phase content of each electrode quantified by diffraction, not only asserted? Benchmark: unverified judgement | ad hoc (thin-film XRD) | Figs. 1, 2, Supp. Fig. 1 |
| P-17 | Is the XRR thickness calibration measured on stacks representative of the device, and how many points support a growth law? Benchmark: unverified judgement | ad hoc (XRR) | Fig. 7, Supp. Table 1 |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py`, using identifiers the reviewer looked up (the paper prints none for journal articles).

| Ref | Role | Cited | Record check | Priority |
|---|---|---|---|---|
| [41] Ding et al. | sole support for a number (2–3 nm self-limit) | p. 6 | mismatch: record title says α-Ta (110), the paper's list says (111) | high |
| [42] Townsend and Sutton | source of a number (bulk 2Δ/e = 1.40 mV) | p. 8 | matches | high |
| [19] Potluri et al. | one of several supports (Nb re-seed; plasma oxidation) | pp. 2, 5, 6 | matches | high |
| [52] Ambegaokar and Baratoff | theoretical basis of every Jc | p. 10 | matches | high |
| [53] Fulton and McCumber; [54] Lim et al. | strong-coupling caveat | p. 10 | [53] matches; [54] not checked | medium |
| [27] Face and Prober | one of several supports (Nb seeds α-Ta) | pp. 2, 3 | matches | medium |
| [21] Face and Prober; [25] Face et al. | plasma and glow-discharge oxidation gives good barriers | pp. 6, 12 | matches (DOIs 10.1063/1.339332, 10.1063/1.96610) | medium |
| [1] Bland et al. | coherence up to 1 ms with AlOx junctions | p. 1 | matches | low |
| [16]–[18] Morohashi; Verhoeve et al. | prior α-Ta junctions with re-seed layers | p. 5 | [16] matches apart from author-name form; [17], [18] not checked | medium |
| [28]–[30] | TaNx seeds α-Ta | p. 3 | [28] matches; [29], [30] not checked | medium |
| [51] Golubov et al. | proximity effect | p. 10 | matches | medium |

Background, low priority (record checked where it has an identifier, no mismatch or notice found): [2]–[8], [10], [11], [13], [14], [31], [38], [45], [55]. Not checked: [9], [12], [15], [20], [22]–[24], [26], [32]–[37], [39], [43], [44], [46]–[50]. [48] is a Physics Stack Exchange answer cited for the gap interpolation formula. [40] is the supplement.

Incomplete citations: [30] gives "arXiv" with no number; [40] is a placeholder title; [41] lists surnames only.

Relevant work not cited: Kreikebaum et al. (2020), doi:10.1088/1361-6668/ab8617, a wafer-scale junction-resistance spread study on 150 mm that a reader would expect as the comparison for a spread claim.
