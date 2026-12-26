# Phase 1: Checklist and reference triage

Techniques that matter to the headline: (a) DC four-probe V–I and critical-current extraction for the diode effect; (b) magnetic-field history (premagnetization) and applied-field sweeps in a superconducting magnet; (c) van der Waals heterostructure transport geometry. Ad hoc items were written for all three.

## A. Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | all figures; SI |
| P-2 | Is the analysis (Ic extraction) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Fig. 2–5 |
| P-3 | Are samples, values and units consistent everywhere? | C-CONSISTENCY | whole paper |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | η values, field and period values |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Fig. 1–5 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Fig. 3d, 4, 5 |
| P-7 | Is there a control in which the effect should be absent? | C-CONTROLS | SDE, mechanism |
| P-8 | Is every ordinary alternative to a headline interpretation tested by measurement? | C-CONTROLS | mechanism, field-free |
| P-9 | Is the evidence strong enough for the tier-3 claim? | C-EVIDENCE | finite-momentum pairing |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | abstract |
| P-11 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Does any value exceed established limits or benchmarks without comment? | C-EVIDENCE | η, Ic |
| P-13 | Do features survive reasonable processing choices (threshold)? | C-PROCESSING | η |
| P-14 | Are number of devices and independent repeats stated? | C-STATISTICS | all |
| P-15 | Are effect sizes given with uncertainties and scatter consistent with them? | C-UNCERTAINTY, C-STATISTICS | ΔIc, η, Bsw |
| P-16 | Are instruments and field calibration described? | C-UNCERTAINTY | magnet, electronics |
| P-17 | Is Ic defined by a stated voltage or dV/dI criterion, and is η robust to it? | ad hoc (benchmark: Bauriedl et al. 2022, C-001) | Fig. 3–5 |
| P-18 | Is the magnet's field offset/remanence measured or removed before claiming zero-field or small-field diode behaviour? | ad hoc (benchmark: C-001 removes a −2.5 mT offset; Hou et al. 2023, C-002) | Fig. 2–4 |
| P-19 | Are vortex edge-barrier and Meissner-screening diode mechanisms (out-of-plane or stray field) excluded? | ad hoc (benchmark: C-002) | mechanism |
| P-20 | Is there a bare-superconductor control without the ferromagnet? | ad hoc (benchmark: C-001) | mechanism |
| P-21 | Is the current path through the measured superconducting segment known? | ad hoc (unverified judgement: standard four-probe practice) | Fig. 1a |

Core-card items dropped: C-CONTROLS "protection against expectation" (no subject allocation or scoring step), C-STATISTICS significance-threshold items (no hypothesis tests).

## B. Reference triage

Record checks were run with `verify_citations.py` on the references with identifiers listed below; all matched. The only notice found is a correction on [5] (doi:10.1038/s41563-022-01340-z) [C-010], a background reference.

| Ref | Role | Where cited | Record | Notice | Priority |
|---|---|---|---|---|---|
| [16] Hu, Adv. Mater. | comparison benchmark (η, temperature range, Bsw) | p. 1, 3, 4 | matches | none found | high |
| [57] Hu, Nano Research | prior work the novelty statement rests against | p. 1 | matches | none found | high |
| [17] Bauriedl, Nat. Commun. | prior junction-free NbSe2 diode | p. 1 | matches | none found | high |
| [60] Xi, Nat. Phys. | theoretical basis (Ising pairing) | p. 1 | matches | none found | high |
| [61] Zeng, ACS AMI | comparison and mechanism (MR enhancement, spin splitting) | p. 2, 4 | matches | none found | high |
| [53] Hu, Nat. Commun. | BKT interpretation | p. 2 | matches | none found | medium |
| [55] Yun, PRResearch | prior proximity SDE | p. 1 | matches | none found | medium |
| [26] Sandilands, PRB | "degradation issues" of junction-free SDE | p. 1 | matches | none found | low |

Background, records checked, all matching: [1], [2], [4], [5] (correction), [7], [8], [18], [19], [20], [24], [35], [36], [45], [49], [59], [62]. Background, not checked (no identifier in the list): [3], [6], [9]–[15], [21]–[23], [25], [27]–[34], [37]–[44], [46]–[48], [50]–[52], [54], [56].

**Placeholder citation:** [58] "See Supporting Information, available at www.yyy.com."

**Relevant work not cited:** Hou et al., "Ubiquitous superconducting diode effect in superconductor thin films", Phys. Rev. Lett. 131, 027001 (2023), arXiv:2205.09276 [C-002]: diodes from vortex edge barriers and Meissner screening in ordinary films, including field-free operation with a ferromagnetic layer. A reader would expect it as the main ordinary alternative.
