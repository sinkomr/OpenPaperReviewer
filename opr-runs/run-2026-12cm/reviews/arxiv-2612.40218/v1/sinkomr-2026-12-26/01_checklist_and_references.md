# Checklist and reference triage

## Part A: Checklist

Ad hoc items are written for DC transistor benchmarking, RF characterization and low-voltage logic.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | all |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Are there controls isolating dual gating, encapsulation and de-embedding? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Are processing steps (SS, mobility, TLM, de-embedding) described? | C-PROCESSING | Figs. 2, 4 |
| P-5 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | abstract |
| P-6 | Do text, abstract and figures give the same values? | C-CONSISTENCY | all |
| P-7 | Are sample numbers and selection of "representative" data stated? | C-STATISTICS | Figs. 2–4 |
| P-8 | Are best values separated from typical values, with variation shown? | ad hoc; benchmark: Cheng et al. 2022 [C-006] | Figs. 2, 4 |
| P-9 | Are transfer curves given with gate leakage and both sweep directions, so SS and hysteresis can be judged? | ad hoc; benchmark: Cheng et al. 2022 [C-006] | Fig. 2B, F |
| P-10 | Is contact resistance from TLM over a length range covering the devices it is applied to? | ad hoc; benchmark: Cheng et al. 2022 [C-006] | Fig. 2E |
| P-11 | Are de-embedding structures, f_T extrapolation and f_max reported? | ad hoc; unverified judgement | Fig. 4G–I |
| P-12 | Are all supply rails, loading and power conditions stated for logic and ROs? | ad hoc; unverified judgement | Fig. 3 |
| P-13 | Is stretchability measured on the device type that carries each claim? | ad hoc; unverified judgement | Figs. 2K, 3, 4 |

No core card was dropped.

## Part B: Reference triage

Record checks were run on the references a finding leans on (DOIs looked up by the reviewer).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Zhong 2024 Nature | main comparison for current, gm, Rc, footprint, delay, yield | pp. 2–6, Figs. 2, 4 | matches | Author Correction (doi:10.1038/s41586-024-07416-x); content not read | high |
| [21] Wang 2023 Science | SS and dielectric comparison | pp. 3, Fig. 2F | matches | none found | high |
| [37–46] flexible RF transistors | benchmark for "comparable" | p. 7, Fig. 4J | not checked | not checked | medium |
| [17, 28–35], [15, 36] | RO benchmark | p. 6, Fig. 3N | not checked | not checked | medium |
| [10, 20] | earlier stretchable devices | pp. 2–6 | not checked | not checked | low |

Background, low priority, not checked (no identifier given): [1]–[9], [11]–[14], [16]–[19], [22]–[27], [47]–[70]. References [47]–[70] are not cited in the main text.

Incomplete citations: [38] has no page or article number; [44] has no title.

Relevant work not cited:

- Matsuhisa et al. 2021, stretchable diodes operating at 13.56 MHz [C-003]: bears on "prior intrinsically stretchable devices were limited to static switching or low-frequency operation".
- Xia et al., flexible aligned-CNT RF transistors with f_T 152 GHz (Nature Electronics 2026; read as arXiv:2502.02485v4) [C-004]: bears on "comparable to previously reported flexible RF transistors".
