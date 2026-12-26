# Phase 1: Checklist and reference triage

Techniques: non-resonant microwave absorption in a CW EPR spectrometer (derivative detection with field modulation); hydrogenation by gas-phase thermal diffusion; a flux-quantum estimate. Ad hoc items cover the first two.

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and processing steps available or described? | C-AVAILABILITY | whole paper |
| P-2 | Do values agree between text, figures and conclusions? | C-CONSISTENCY | pp. 2-7 |
| P-3 | Do figures presented as separate measurements show different data? | C-CONSISTENCY | Figs. 2, 3, 6-9 |
| P-4 | Is there a control in which the effect should be absent (empty resonator, unhydrogenated powder)? | C-CONTROLS | Sec. 2-3 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. 3 |
| P-6 | Is every processing step stated, and do features survive it? | C-PROCESSING | Figs. 3, 4, 6-9 |
| P-7 | Is the evidence strong enough for a tier-3 claim, with a second independent method? | C-EVIDENCE | abstract, conclusions |
| P-8 | Are quoted values within established limits? | C-EVIDENCE | p. 6 |
| P-9 | Number of samples and repeat sweeps? | C-STATISTICS | Sec. 2-3 |
| P-10 | Do derived values carry uncertainties and use sourced constants? | C-UNCERTAINTY | Eq. (3), T_c, Δ |
| P-11 | Is the material characterized (structure, composition, hydrogen content, secondary phases)? | ad hoc; C-018 | Sec. 2 |
| P-12 | Does the microwave signal show an onset temperature, hysteresis or sign change that separates superconductivity from other losses? | ad hoc; C-015, C-019 | Sec. 3 |
| P-13 | Is the modulation amplitude small compared with the structure interpreted? | ad hoc; unverified judgement (standard derivative-spectroscopy practice) | Figs. 6-11 |
| P-14 | Is the penetration depth used consistent with measurements on FeSe? | ad hoc; C-017 | Eq. (3) |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record lookups (verify_citations.py) on all refs with a DOI: all 13 match; no notices reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [15] authors' FeSe EPR study | comparison sample, method premise | Sec. 2, 3, Figs. 1, 5 | no DOI as cited; arXiv:2608.06602 found | high |
| [16] Kasahara 2020 | source of λ(0), λ(7 K) | p. 6 | matches | high |
| [11] Bondarenko 2021 | motivation and pressure mechanism | p. 1 | matches | high |
| [14] Saint-James et al. | vortex diameter ≈ λ | p. 6 | book; not checked | medium |
| [13] Stephen & Bardeen | dissipation in vortices | p. 2 | matches | medium |
| [8] Meng 2022, [9] Shi 2018 | 50 K benchmark | p. 1 | match | medium |
| [10] Prokhvatilov 2020 | 15% compression | p. 1 | matches | medium |
| [12] Poole | spectrometry textbook | p. 2 | book; not checked | low |
| [1]-[7] | background | p. 1 | match | low |

No placeholder citations. Uncited work a reader would expect: a measured penetration depth for FeSe (S. Kasahara et al., arXiv:1411.1232, C-017), because Eq. (3) depends on it.
