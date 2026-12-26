# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) current-biased I–V and dV/dI of vertical vdW junctions (Ic, IcRn); (ii) Josephson diode efficiency versus in-plane field, field angle and temperature; (iii) cross-sectional TEM for twist angle and interface quality. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 15 |
| P-2 | Is the Supporting Information that carries evidence available? | C-AVAILABILITY | TEM twist method, Junctions E, F |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | Ic, IcRn, η maxima, angles |
| P-4 | Do quoted derived numbers (β, IcRn, EJ/kBT, AB) recompute? | C-CONSISTENCY | pp. 6–7 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–6 |
| P-6 | Do separately labelled panels show different data? | C-CONSISTENCY | Figs. 2–6 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | degraded junction, flake Ic |
| P-8 | Are ordinary alternatives for headline interpretations tested by measurement? | C-CONTROLS | twist dependence, disorder origin |
| P-9 | Are processing steps (Ic criterion, η, Rn) described? | C-PROCESSING | p. 5 |
| P-10 | Evidence in proportion to the claim; independent lines? | C-EVIDENCE | headline claims |
| P-11 | Do any values lie beyond established limits? | C-EVIDENCE | IcRn |
| P-12 | Number of independent junctions per claim? | C-STATISTICS | twist and disorder trends |
| P-13 | Is η's repeatability and noise floor established? | C-STATISTICS | Figs. 2e–6 |
| P-14 | Uncertainties stated and propagated (twist angle, Ic, Rn, η)? | C-UNCERTAINTY | all |
| P-15 | Is the measured Ic shown to belong to the twisted interface (flake, contact and lead critical currents excluded)? Benchmark: Farrar et al., Nano Lett. 21, 6725 (2021), which used separate voltage configurations to show the flake Ic exceeds the junction Ic. | ad hoc | Figs. 1–5 |
| P-16 | Does Ic(B∥) show the Fraunhofer interference expected of a junction of this size? Benchmark: Zhao et al., J. Phys. Chem. Lett. 13, 10811 (2022), in-plane field on a vdW NbS2 junction. | ad hoc | Fig. 2 |
| P-17 | Is IcRn within the weak-link limits for the gap? Benchmark: Ambegaokar–Baratoff (1963); Beenakker–van Houten (1991). | ad hoc | p. 6 |
| P-18 | Is η tested for odd/even parity in field and angle, and for offsets (field reversal, sweep order, repeats)? Benchmark: Kim et al., Nat. Commun. 15, 1120 (2024), field reversal and field-angle fits. | ad hoc | Figs. 2e, 3e |
| P-19 | Is the twist angle measured from images or diffraction that show both in-plane lattices? Benchmark: unverified judgement (basal-plane fringes alone carry no in-plane azimuth). | ad hoc | Fig. 1b |

No user concerns (standard review). No core card was dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` (DOIs found by Crossref search). No retraction or correction notice was reported for any of them, apart from ref 22, for which Crossref also lists a published correction (Nano Lett. 16, 5968), whose content was not read.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 2 Farrar 2021 | one of several supports for momentum matching, twist dependence | §1, §3 | matches | high |
| 6 Ren 2026 | support for twist/diode route and "similar systems" | §1, §3 | matches | high |
| 12 "Li, Tsuei, Suenaga 1998" | theoretical basis of the Vc(θ) formula | §1, §3.5 | **not found** (PRB 58, 118 has no record; title matches Klemm et al., PRB 58, 1051) | high |
| 5 Ma 2025 | reported diode effect to be reinterpreted | §1, §4 | matches | high |
| 4 Kim 2024 | diode effect, fabrication method | §1, §2 | matches | medium |
| 3 Zhao 2022 | vdW JJ diode context | §1 | matches | medium |
| 30, 32, 33, 31 | AB benchmark, ballistic limit, NbSe2 gap | §3.1 | match | medium |
| 7 Zhao 2023, 8 Ghosh 2024 | diode effects to be reinterpreted | §1, §3, §4 | match | medium |
| 20 Villani 2026 | disorder-induced diode effect | §1, §3 | matches | medium |
| 1 Yabuki 2016 | vdW JJ background | §1 | matches | low (read as prior NbSe2 work) |

Background, low priority: 9, 10, 13, 14, 15, 16, 18, 19, 21, 22, 23, 24, 26, 27, 28, 29 match. Ref 11: record matches by title and authors but is at ACS Appl. Mater. Interfaces 12, 7701–7709, not 37062–37069 as cited. Ref 17: **mismatch**, first author is Cheng (not "Chen") and pages 5316–5324 (not 5377–5385). Ref 25 (book) not checked.

Placeholders: the Supporting Information link reads "https://pubs.acs.org/doi/XXX".

Relevant work not cited: Q. Li et al., Phys. Rev. Lett. 83, 4160 (1999), the experiment on c-axis twist junctions, which found the critical current density independent of twist angle; a reader would expect it where the c-axis twist-junction framework is invoked.
