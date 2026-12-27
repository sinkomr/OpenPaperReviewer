# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: availability, uncertainty, controls, processing, evidence, consistency, statistics. No card was dropped whole; the pre-registration and stopping-rule parts of the statistics card do not apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available in a usable form? | C-AVAILABILITY | p. 5 |
| P-2 | Do reported quantities carry uncertainties with a stated origin, carried into derived values? | C-UNCERTAINTY | A, C_g, AC_g |
| P-3 | Is the RF calibration (reference plane, input lines, detector) described? | C-UNCERTAINTY | T, T_r |
| P-4 | Are there controls that separate excitation from crosstalk and from the measurement chain? | C-CONTROLS | Figs. 2, 3 |
| P-5 | Are subtractions, ratios and fit choices stated and justified? | C-PROCESSING | Eq. (2), (4) |
| P-6 | Is the evidence in proportion to each claim; are alternatives excluded? | C-EVIDENCE | all |
| P-7 | Do text, figures and captions agree? | C-CONSISTENCY | all |
| P-8 | Is the number of devices, cooldowns and repeats stated; is scatter consistent with noise? | C-STATISTICS | all |
| P-9 | Is a lumped capacitance used only where ωC/σ_xy ≪ 1, else a distributed treatment? (benchmark: Hashisaka et al., Phys. Rev. B 88, 235409) | ad hoc, RF edge-magnetoplasmon modelling | Eqs. (3), (4) |
| P-10 | Is the capacitance per length tied to the edge-channel width under the gate, with the implied velocity checked against EMP measurements? (benchmark: Kumada et al., PRB 84, 045314; Kamata et al., PRB 81, 085329) | ad hoc, gated EMP transport | p. 4 |
| P-11 | Does the normalisation removing the measurement chain account for how the gate loads the reference path? (benchmark: Hashisaka et al., as above) | ad hoc, transmission normalisation | Eq. (2) |
| P-12 | Are time traces compared with the input waveform through the same chain, or with the model's predicted pulse? | ad hoc, pulsed time-domain | Fig. 2(d) |
| P-13 | Is the drive amplitude shown to be in the linear regime near pinch-off? | ad hoc, gate excitation | −0.1 V, −0.2 V |

Techniques used: VNA transmission spectroscopy, pulsed time-domain transport, lumped or distributed circuit fitting, DC Hall measurement. Ad hoc items were written for the first three.

## Part B: Reference triage

Record check: identifiers were looked up with `verify_citations.py` for refs 1–9, 11–13 and 17–20 (all match, no notices reported). Refs 10, 14, 15 and 16 were identified through open copies or index pages (see Phase 4).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 20 Hashisaka 2013 | theoretical basis of Eqs. (3), (4) | p. 3 | matches | high |
| 8 Kamata 2010 | ohmic excitation is proportional | p. 1 | matches | medium |
| 9 Kumada 2011 | ohmic proportional; gate screening attenuation | pp. 1, 2 | matches | high |
| 11 Kumada 2020 | screening attenuation | p. 2 | matches | medium |
| 16 France 2025 | gate excitation can be proportional | p. 1 | open preprint arXiv:2502.01052 | high |
| 17 Jeong 2026 | gate excitation can be proportional | p. 1 | matches | high |
| 10 Matsuura 2018 | gate excitation can be derivative-like | p. 1 | arXiv:1710.05530; DOI 10.1063/1.5009373 | medium |
| 12 Kamata 2022 | derivative-like | p. 1 | matches | medium |
| 13 Kamiyama 2022 | derivative-like | p. 1 | matches | medium |
| 14 Kamiyama 2023 | derivative-like | p. 1 | open preprint arXiv:2212.05507 | medium |
| 18 Kumada 2013 | derivative-like | p. 1 | matches | medium |
| 15 Frigerio 2024 | exponential attenuation, charge puddles | pp. 2, 3 | arXiv:2404.18204 | medium |
| 19 Johnson 2003 | same | pp. 2, 3 | matches | medium |
| 21 Madelung | ε_r of GaAs | p. 4 | not checked (book, no identifier) | low |

Background, low priority: refs 1–7 (records match).

Incomplete or placeholder citations: none found.

Relevant work not cited: none is put forward. The point that would most need it (lumped versus distributed gate coupling) is already in ref 20.
