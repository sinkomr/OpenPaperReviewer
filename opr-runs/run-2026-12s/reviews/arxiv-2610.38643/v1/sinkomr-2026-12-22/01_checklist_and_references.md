# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply): items below. Dropped: "protection against expectation" is folded into P-5.
Techniques: J-V/EQE (ad hoc P-10 to P-12), XPS (P-13), UV-Vis Tauc and PESA (P-14), TPV and light-intensity (P-15), EIS (P-16). No ad hoc items for AFM, SEM, XRD.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2-3, Tables |
| P-3 | Are there controls isolating Se and annealing? | C-CONTROLS | XPS, devices |
| P-4 | Are processing steps (fits, extrapolations) described and robust? | C-PROCESSING | Tauc, PESA, XPS fits, lifetimes |
| P-5 | Number of independent films and devices, and selection rule? | C-STATISTICS | all |
| P-6 | Do values agree between figures, tables and text? | C-CONSISTENCY | all |
| P-7 | Can quoted numbers be recomputed from plotted data? | C-CONSISTENCY | J-V, EQE, S9 |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-3, S |
| P-9 | Is evidence proportionate, with more than one line per headline claim? | C-EVIDENCE | headline claims |
| P-10 | Is PCE consistent with the plotted J-V, with statistics and protocol? | ad hoc (judgement; Zimmermann 2014 [C-014], unverified) | Fig. 3 |
| P-11 | Does the EQE integral under AM1.5G agree with Jsc? | ad hoc (ASTM G173 spectrum [C-013]) | Fig. 3e |
| P-12 | Is simulator spectral mismatch addressed for a near-infrared absorber? | ad hoc (judgement; [C-014], unverified) | SI-2 |
| P-13 | Are XPS sampling depth, quantification basis and fit quality shown? | ad hoc (Major et al. 2020 [C-011]) | Tables S1-S3 |
| P-14 | Is the Tauc transition type justified and the fit window consistent? | ad hoc (judgement; Makula 2018 [C-015], unverified) | Fig. 2b |
| P-15 | Are TPV and Voc-intensity analyses taken at comparable conditions and checked against capacitive artefacts? | ad hoc (Kiermasch 2018 [C-009]; Koster 2005 [C-012]) | Figs. 3f, S9 |
| P-16 | Are impedance data analysed with a stated bias and equivalent circuit? | ad hoc (von Hauff 2019 [C-010]) | Fig. S10 |

## Part B: Reference triage

Record check: all 32 entries have a matching Crossref record (DOIs found by bibliographic search; verify_citations.py confirmed 30, two lookups refused by rate limit: [13], [27]). [12] is cited without a volume. Notice found: [22] carries a published correction (doi:10.1038/s41586-025-09667-8: two duplicated curves in its Fig. 3f; the notice says conclusions are unaffected).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] Liu et al., Nature 629, 798 (2024) | Se alloying basis; morphology; XPS; XRD | p.4, 6, 7, 8 | matches | correction | high |
| [16] Chandra et al. (2025) | conversion to Te suboxide | p.3 | matches | none found | high |
| [21] Wan et al. (2026) | Se suppresses trap-limited transport | p.4 | matches | none found | high |
| [20] Hadar et al. (2019) | Te0 pinning; Se-Te band tuning | p.4 | matches | none found | medium |
| [31] Xu et al. (2024) | light-intensity analysis | p.12 | matches | none found | medium |
| [26]-[29] | SEM densification; Te0 in films | p.6-7 | matches (27 lookup refused) | none found | medium |
| [30] Ling et al. (2025); [32] Ling et al. (2023) | TPV and EIS method | p.11, p.13 | matches | none found | low |

Background (low): [1]-[15], [17]-[19], [23]-[25]; no record mismatch or notice apart from the missing volume in [12].

Placeholder citations: none. Uncited work: none named (no specific source verified).
