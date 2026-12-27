# 01 Checklist and reference triage

## Part A: checklist
Core cards (none dropped). Ad hoc items written for two techniques: SOT switching read by anomalous Hall effect (including loop shift), and pulse-width analysis of Δ and write energy.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data available in reusable form? | C-AVAILABILITY | p. 9 |
| P-2 | Analysis (fits, loop shift, Ic) reproducible from the description? | C-AVAILABILITY | Figs. 2, 3d |
| P-3 | Are derived quantities given uncertainties that are carried through? | C-UNCERTAINTY | jc0, Δ, P |
| P-4 | Are instruments (field, current) calibrated, including remanence? | C-UNCERTAINTY | Figs. 1, 2 |
| P-5 | Is there a control where switching should be absent? | C-CONTROLS | symmetric geometry; no-Pt |
| P-6 | Are ordinary alternatives (Oersted, heating, remanent field, domains) tested? | C-CONTROLS | pp. 3-4 |
| P-7 | Every processing step described (normalization, offset removal, fits)? | C-PROCESSING | Figs. 2, 3 |
| P-8 | Are raw data shown for headline results? | C-PROCESSING | Fig. 3 |
| P-9 | Is evidence proportionate to tier-3 claims? | C-EVIDENCE | abstract |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Are values and samples consistent across sections and figures? | C-CONSISTENCY | all |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | pp. 3-4 |
| P-13 | Is the number of devices and repeats stated? | C-STATISTICS | all |
| P-14 | Does scatter support the quoted fit uncertainties? | C-STATISTICS | Fig. 3d |
| P-15 | Is the switched fraction (current ΔRH / field ΔRH) reported? Benchmark: Yun et al. 2023 report it as a switching ratio (doi:10.1126/sciadv.adj3955). | ad hoc | Figs. 1g, 3 |
| P-16 | Is Δ/Ic0 extraction made over a pulse-width range and in a regime where thermal activation applies? Benchmark: Garello et al. 2019 pulse-width data down to 300 ps (doi:10.23919/VLSIC.2019.8778100). | ad hoc | Fig. 3d |
| P-17 | Is write energy computed with the whole bilayer's current paths and stated inputs? Benchmark: parallel-resistor model of Zhu et al. 2021 (doi:10.1063/5.0059171). | ad hoc | Eq. (2) |
| P-18 | Is the loop shift larger than the field resolution and offsets? Unverified judgement (no benchmark source). | ad hoc | Fig. 2 |

## Part B: reference triage
Record check by script (Crossref/DOI lookup) on 56 of the references with a DOI (references 27 and 32 duplicate 2 and 16; 36 has no DOI). No retraction or correction notice was reported. Script flags: [13] and [53] "year" (13 is printed without a year; 53 printed 2023, record 2022 online): minor. [54] lookup was rate-limited; the source was later reached through OpenAlex.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 13 Yun | prior FGT/Pt field-free switching; Hc reduction | pp. 1, 3, 4 | mismatch (year missing) | high |
| 55 Garello | W/CoFeB benchmark, jc0, Δ, energy | pp. 4, 6 | matches | high |
| 30 Gao | prior vdW logic; description of requirements | p. 1 | matches | high |
| 26 Du | prior FGT/Pt switching | p. 1 | matches | high |
| 10 Jiang | prior FGT spin logic | p. 1 | matches | high |
| 28 Koch | Eq. (1) | p. 4 | matches | medium |
| 29 Wang | prior FGeT logic temperature | p. 1 | matches | medium |
| 56 Zhu | Pt and W conductivities | p. 4 | matches | medium |
| 57 Zhu | spin Hall conductivity, FeCoB Ms | p. 4 | matches | medium |
| 15 Guan | FGT Ms | p. 4 | matches | medium |
| 58, 59 | charge-logic energy | p. 6 | matches | medium |
| 53 Wang | Hc modulation | pp. 3, 4 | mismatch (year) | low |
| 37-40 | electric-asymmetry mechanism | pp. 2, 3 | matches | low (not read) |

Background, low priority: 1-9, 11, 12, 14, 16-25, 27, 31-36, 41-52, 54. Reference 36 has no DOI and was not checked.

Citation problems: [2]=[27] and [16]=[32] are duplicates. Fig. 4b plots comparison points, including Fe5GeTe2/Pt, with no citation; no reference in the list is for that system.

Relevant uncited work: Kajale et al., "Current-induced switching of a van der Waals ferromagnet at room temperature" (2024, doi:10.1038/s41467-024-45586-4): room-temperature SOT switching of Fe3GaTe2 with Pt.
