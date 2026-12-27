# Phase 1: Checklist and reference triage

Techniques that matter to the headline: current-induced SOT switching with anomalous Hall readout; pulse-width extrapolation of switching current and energy; Hall loop shift for an effective perpendicular field; logic-gate demonstration. Ad hoc items are written for all four.

## A. Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do samples, values and definitions agree everywhere? | C-CONSISTENCY | text, Figs. 1-5 |
| P-3 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | Δ, I_c0, fJ/bit |
| P-4 | Do figures show what the text says, and do panels agree with each other? | C-CONSISTENCY | Figs. 1-4 |
| P-5 | Is there a comparison where the claimed effect is absent? | C-CONTROLS | asymmetry, DMI |
| P-6 | Are ordinary alternatives tested for headline interpretations? | C-CONTROLS | p. 2 |
| P-7 | Is the evidence proportional to the claim? | C-EVIDENCE | energy, "first" claims |
| P-8 | Is every conclusion traceable to a result, no more strongly? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are uncertainties given and carried through? | C-UNCERTAINTY | Δ, I_c0, energy |
| P-10 | Are processing and fitting steps described? | C-PROCESSING | Fig. 1d, 1f |
| P-11 | Are sample number, cycle number and error rates stated? | C-STATISTICS | Figs. 2-4 |
| P-12 | Does the pulse-width range support extrapolation to 1 ns, with a model valid there? Benchmark: Garello et al. [C-004] | ad hoc | Fig. 1d |
| P-13 | Is the loop shift measured in a way that separates DMI from field misalignment or current effects? Benchmark: Pai et al. [C-011] | ad hoc | Fig. 1e,f |
| P-14 | Is every input combination tested from both starting states, over many cycles? (unverified judgement: no benchmark opened) | ad hoc | Figs. 2-4 |
| P-15 | Are cascading devices shown with a signal path from one output to the next input? Benchmark: Nikonov et al. [C-006] | ad hoc | Fig. 5 |

No core card was dropped.

## B. Reference triage

Record checks use DOI or arXiv lookups. No retraction or correction notice was reported for any record looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [31] Liu et al. 2024 | basis of mechanism; prior logic work | pp. 1, 2, Fig. 5e | matches | high |
| [30] Lin et al. 2025 | prior initialization-free 16-function gate | Fig. 5e | matches | high |
| [32] Zhu et al. 2020 | switching-current equation, τ0, in-plane MTJ currents | pp. 2, 4 | matches (Phase 7 lookup); arXiv copy opened | high |
| [35] Zhu et al. 2019 | in-plane MTJ switching current | p. 4 | matches (Phase 7 lookup); abstract read | medium |
| [13] Luo et al. 2020 | domain-wall full adder comparison | p. 5 | matches | medium |
| [28] Zhao et al. 2021 | comparison table | Fig. 5e | matches | medium |
| [29] Wang et al. 2018 | related field-free programmable logic | p. 1 (group) | matches | medium |
| [36] Jung et al. 2022 | feasibility of MTJ cascading | p. 4 | matches (Phase 7 lookup); abstract read | medium |
| [26] Zhao et al. 2025 | two-device full adder, in the list only | p. 1 (group) | DOI read from the article itself | high |

Background, low priority: [1]-[12], [14]-[25], [27], [33], [34]. Records that the script could not match exactly: [5] and [10] (first-author spelling in the text extraction). [14] is printed as "Nature 35, 565"; the record is volume 565, page 35.

Incomplete citations: none.

Relevant work not cited: Nikonov et al., "Nanomagnetic Logic and Magnetization Switching Dynamics in Spin Torque Majority Gates", arXiv:1212.4547, a simulated current-driven spin-torque full adder without spin-to-electrical conversion [C-006]. A reader would expect it beside the "first ... spin-based cascading" claim. [26] is cited but left out of the Fig. 5e comparison although it reports a two-device full adder [C-003].
