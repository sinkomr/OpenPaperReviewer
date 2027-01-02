# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; none dropped. Ad hoc items were written for: (a) topological Hall extraction, (b) anomalous Hall scaling and carrier analysis, (c) DFT magnetic energetics, Weyl points and anomalous Hall conductivity.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is code or analysis described well enough to repeat? | C-AVAILABILITY | pp. 2-3, 5-7 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | abstract, Figs. 5, 6 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | σint, ne, ρT |
| P-5 | Are instrument and geometry calibrations described? | C-UNCERTAINTY | Sec. II |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | ρT |
| P-7 | Was the analysis protected against expectation? | C-CONTROLS | µ selection |
| P-8 | Is each ordinary alternative tested? | C-CONTROLS | THE, AHC match |
| P-9 | Is every processing step described? | C-PROCESSING | Hall analysis |
| P-10 | Are unprocessed data shown? | C-PROCESSING | Figs. 4, 6 |
| P-11 | Do features survive reasonable processing choices? | C-PROCESSING | ρT, TYJ fit |
| P-12 | Is evidence in proportion to the tier-3 claims? | C-EVIDENCE | THE, mechanism |
| P-13 | Is there an independent second line for each headline? | C-EVIDENCE | headlines |
| P-14 | Do conclusions match the results? | C-EVIDENCE | abstract, Sec. V |
| P-15 | Do any values exceed established limits or benchmarks unexplained? | C-EVIDENCE | ρT, ne |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | µeff, θD, σ |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 5, 6, S3, S6 |
| P-19 | Are separate measurements separate data? | C-CONSISTENCY | all figures |
| P-20 | Is the number of samples stated? | C-STATISTICS | Sec. II |
| P-21 | Are conclusions based on effect sizes with uncertainty? | C-STATISTICS | fits |
| P-22 | Are analysis choices (fit windows, points, µ) disclosed? | C-STATISTICS | pp. 5-7, 15 |
| P-23 | Does scatter fit the measurement? | C-STATISTICS | Figs. 5, S4 |
| P-24 | Were M and ρxy brought to the same internal field (demagnetization) before subtraction? | ad hoc; benchmark: Li et al. (Fe3Sn2) and Neubauer et al. (MnSi), both of which correct for it | pp. 6-7 |
| P-25 | Is the anomalous and multi-carrier contribution modelled before a residual is called topological? | ad hoc; unverified judgement | Eq. 8 |
| P-26 | Can the scaling exponent separate intrinsic from side-jump? | ad hoc; benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 | p. 6 |
| P-27 | Do computed energies and Weyl points obey the crystal and magnetic symmetry? | ad hoc; benchmark: the space group the paper states (logic) | Tables S-I to S-III |
| P-28 | Is the chemical potential used for AHC fixed independently of the answer, and is the carrier density it rests on well defined? | ad hoc; unverified judgement | p. 15 |

## Part B: Reference triage

Record checks were made by DOI lookup (Crossref) with `verify_citations.py`. Titles and authors agree for every reference looked up; the year differences the script printed come from the query strings used, which carried no year.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15]=[59] Ritter | prior magnetic structure; listed twice | pp. 1, 3, 8, 9 | matches | none found | high |
| [16] Morozkin | prior magnetic structure | pp. 1, 2 | matches | none found | medium |
| [39] Li (Fe3Sn2) | comparison, topological Hall size | p. 7 | matches | none found | high |
| [40] Li (Fe5Sn3) | comparison, topological Hall size; carrier sign | pp. 5-7 | matches | none found | high |
| [50] Kanazawa | comparison; Eq. 8 | p. 7 | matches | none found | medium |
| [53] You | comparison, topological Hall and AHA | pp. 7, 8 | matches | none found | high |
| [54] Song | comparison | p. 7 | matches | none found | medium |
| [55] Neubauer | comparison | p. 7 | matches | none found in this lookup | high |
| [13] Han | AHC comparison | pp. 1, 8 | matches | none found | medium |
| [14] He | Ce4Sb3 background | p. 1 | matches | none found | medium |
| [32] Furukawa | basis of the half-metal inference | p. 5 | matches | none found | high |
| [38] Li (Co2MnAl) | AHA benchmark | p. 8 | matches | correction (10.1038/s41467-020-18687-z) | medium |
| [48] Wang | AHA benchmark; side-jump estimate; Berry formula | pp. 6, 8, 14 | matches | correction (10.1038/s41467-018-06643-x) | high |
| [44] Nagaosa | theoretical basis of scaling | p. 6 | matches | none found | medium |
| [45] Shahi | TYJ form | p. 6 | matches | none found | medium |
| [58] Legvold | "previously simulated" moment | p. 8 | not checked (book) | not checked | medium |

Background, low priority: [1], [2], [6], [8], [30], [31], [52], [61] records match, none with a notice; [3]-[5], [7], [9]-[12], [17]-[29], [33]-[37], [41]-[43], [46], [47], [49], [51], [56], [57], [60] not checked.

### Incomplete or placeholder citations

- None with a missing entry. [15] and [59] are the same work.
- [31] (Weyl lines in a room-temperature magnet) is cited for a residual resistivity from defects and [30] (metal nanowires) for Matthiessen's rule; neither is a natural source.

### Relevant work not cited

None named.
