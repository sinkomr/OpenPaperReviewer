# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: current-modulated polar Kerr detection at ω and 2ω (ad hoc items written); nonlinear Hall transport with scaling analysis (ad hoc items written); polarized Raman (no ad hoc items: supporting only); model calculation (covered by core cards).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 3, 4 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Are uncertainties propagated into derived values? | C-UNCERTAINTY | Fig. 4, p. 5 |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | Fig. 3 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | p. 3 |
| P-7 | Is every ordinary alternative tested by measurement? | C-CONTROLS | p. 3 |
| P-8 | Is every processing step described? | C-PROCESSING | Figs. 3e, 4 |
| P-9 | Are unprocessed data shown? | C-PROCESSING | Figs. 3e, 4 |
| P-10 | Is the evidence in proportion to tier-3 claims? | C-EVIDENCE | abstract |
| P-11 | Does more than one independent measurement support each headline? | C-EVIDENCE | abstract |
| P-12 | Do conclusions match results? | C-EVIDENCE | p. 5 |
| P-13 | Do any values exceed established limits? | C-EVIDENCE | whole paper |
| P-14 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole paper |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 5, Figs. 3, 4 |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4 |
| P-17 | Is the number of independent samples stated? | C-STATISTICS | p. 3 |
| P-18 | Are analysis choices disclosed? | C-STATISTICS | Fig. 4c,d |
| P-19 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 2e, 3, 4 |
| P-20 | Is optical birefringence/dichroism excluded by varying the probe polarization angle (or by ellipticity)? | ad hoc; benchmark C-004, C-005 | Fig. 3 |
| P-21 | Is the current-induced thermal modulation of reflectivity measured or excluded? | ad hoc; benchmark C-006 | Fig. 3 |
| P-22 | Is the Kerr angle converted to, or compared with, a magnetization? | ad hoc; benchmark C-006 | p. 5 |
| P-23 | Does the nonlinear-Hall scaling use the expected dependence of E⊥/E∥² on conductivity? | ad hoc; benchmark C-001, C-002 | Fig. 4 |
| P-24 | Is leakage from the large-signal axis excluded for a small transverse signal (angular dependence)? | ad hoc; benchmark C-001 | Fig. 2e |

No core item was dropped except the duplicate-data question of C-CONSISTENCY (folded into P-16; no panel repeats another).

## Part B: Reference triage

Record checks by `verify_citations.py` and Crossref searches. "Not checked" means no record lookup was made.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [17] Du et al. 2018 | model parameters, theoretical basis | p. 2, 4, 5 | matches | none found | high |
| [19] Du et al. 2019 | basis of scaling method | p. 5 | matches | none found | high |
| [18] Ma et al. 2019 | symmetry, nonlinear Hall | p. 1, 2, 5 | matches | none found | medium |
| [47] Son et al. 2019 | linear magnetization background | p. 1 | matches | none found | medium |
| [54] Stamm et al. 2017 | MOKE technique | p. 2 | not checked in Phase 1; opened in Phase 3 | none found | medium |
| [58] Puri et al. 2024 | support for weak Ma breaking | p. 1 | matches (doi:10.1021/acs.nanolett.4c03880) | none found | medium |
| [59] Li et al. 2024 | support for weak Ma breaking | p. 1 | matches | none found | high |
| [60] Li et al. 2025 | support for weak Ma breaking | p. 1 | matches (doi:10.1016/j.mattod.2024.11.003) | none found | medium |
| [61] Zhang et al. 2025 | support for weak Ma breaking | p. 1 | matches | none found | medium |
| [62] Xie et al. 2024 | graphene third-order susceptibility | p. 3 | matches | none found | high |
| [15], [64] | theory of polarizabilities | p. 3 | matches | none found | medium |
| [38] | quantum geometry and orbital magnetization | p. 1 | matches (doi:10.1063/5.0310234) | none found | low |
| [69–71] | band edge in WTe2 | p. 4–5 | matches | none found | medium |

Background, low priority: [1]–[3], [16], [66], [81] match their records; [72] carries a publisher correction (2023, doi:10.1103/PhysRevB.107.L161302), and only the model construction leans on it. All other references: not checked.

Incomplete citations: [57] gives "Supplemental Material at xx.xxxxxx" and a reference range containing "76? –81".

Relevant work not cited: K. Kang et al., Nat. Mater. 18, 324 (2019) (C-001): it reports the temperature-dependent scaling E⊥/(E∥)² = ξσ² + η for the nonlinear Hall effect in few-layer Td-WTe2, the material and quantity of Fig. 4d.
