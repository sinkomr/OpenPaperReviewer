# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: nonlinear resonator spectroscopy (Kerr), pumped gain measurement, time-domain phase-sensitive gain, SNR-improvement measurement. All core cards apply.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline values carry uncertainties, propagated from calibration? | C-UNCERTAINTY | Secs. III A, III B |
| P-3 | Is power calibration at the device plane described? | C-UNCERTAINTY | p. 4, App. A, C |
| P-4 | Are pump-off, probe-off and other nulls shown? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | Figs. 3b, 7, 8 |
| P-6 | Are fit parameters, fixed values and normalizations stated? | C-PROCESSING | Apps. C, D |
| P-7 | Is the evidence proportionate to each claim? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values agree across text, captions and figures, and recompute? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of devices, cooldowns and repeats stated? | C-STATISTICS | whole paper |
| P-10 | Is the added noise measured against a calibrated input source? | ad hoc (noise): review judgement, no outside source | Sec. III C |
| P-11 | Is gain referenced to a stated pump-off or off-resonance baseline? | ad hoc (gain), unverified judgement | Figs. 3a, 4 |
| P-12 | Does the phase-sensitive response follow the interference law of a degenerate amplifier? | ad hoc (PSA): the paper's Eqs. D3–D4, cross-checked with Xu et al. (C-005) | Fig. 3b |
| P-13 | Is IQ-mixer leakage at the LO frequency measured? | ad hoc (two-pump source), unverified judgement | App. A |

Gmin/Gmax and K conventions were checked by rederivation.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [6] Anferov 2020 | prior W-band conversion; model basis | pp. 1, 4, 13, 14 | matches | high |
| [7] Anferov 2024 | coupler design | p. 3 | matches (preprint year differs) | medium |
| [8] Kurilovich | motivation, ~9 GHz amplifier limit | p. 1 | matches; current arXiv title differs from the one cited | high |
| [13] Wang 2026 | cited as a JPA | p. 1 | matches | medium |
| [18] CADEx | motivation for quantum-limited amplifiers | p. 1 | matches | medium |
| [23] Sellem | Al gap 90 GHz | p. 2 | matches (preprint year differs) | medium |
| [24] Popinciuc | NbTiN gap ≈ 1 THz | p. 2 | matches | medium |
| [26] Joshi | Eq. (1) | p. 2 | matches | low |
| [29] Xu | two-pump scheme, Hamiltonian | pp. 2–3, 8 | matches (preprint year differs) | high |
| [32] Khalifa | SNR-improvement definition | pp. 4, 6, 14 | matches (preprint year differs) | medium |
| [38] Frasca | transmission-mode noise | p. 6 | matches (lookup repeated in Phase 7) | medium |

Other references ([1]–[5], [9]–[12], [14]–[17], [19]–[22], [25], [27], [28], [30], [31], [33]–[37], [39]) are background or derivation support, low priority, records not checked (no identifier given, or background). [2] prints the consortium author as "G. Q. AI et al.", a formatting error.

- **Placeholder citations:** none seen.
- **Uncited work:** none that changes a conclusion.
