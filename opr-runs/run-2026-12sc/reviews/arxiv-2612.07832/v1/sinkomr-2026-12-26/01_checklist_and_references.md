# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: cryogenic on-wafer S-parameter metrology; kinetic-inductance TWPA gain measurement; amplifier added-noise calibration; TLS loss characterization; circuit and coupled-mode modelling. Ad hoc items written for the gain, noise, loss and probe-station items.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | III, IV, App. |
| P-3 | Are headline values given with uncertainties? | C-UNCERTAINTY | abstract, IV |
| P-4 | Are calibration and model uncertainties propagated? | C-UNCERTAINTY | IV C, App. I |
| P-5 | Are calibrations described? | C-UNCERTAINTY | App. B, I, J |
| P-6 | Is there a control in which the effect is absent? | C-CONTROLS | Sec. IV (pump off, through line, zero bias) |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | IV D, IV E |
| P-8 | Are processing steps described and raw data shown? | C-PROCESSING | Figs. 5, 6 |
| P-9 | Do headline values survive other smoothing and band choices? | C-PROCESSING | IV A, B |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, V |
| P-12 | Do values exceed established limits (quantum limit, saturation)? | C-EVIDENCE | IV C, E |
| P-13 | Same values everywhere; derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-14 | Do figures show what the text says; separate data for separate panels? | C-CONSISTENCY | Figs. 2–6 |
| P-15 | Is the number of devices stated; scatter shown? | C-STATISTICS | whole paper |
| P-16 | True gain referred to a matched through path at the same reference plane, with gain ripple reported? (benchmark: Malnou et al. 2021, PRX Quantum 2, 010302) | ad hoc | IV A |
| P-17 | Added noise: input power calibrated independently, chain noise subtracted, frequency dependence reported? (benchmark: Malnou et al. 2021) | ad hoc | IV C |
| P-18 | Saturation-power statement compared with pump-depletion estimate applied within its assumptions? (benchmark: Gaydamachenko et al., arXiv:2503.02489) | ad hoc | IV E |
| P-19 | Loss attribution: power dependence, and dielectric loss measured on comparable films? (benchmark: Paik and Osborn, arXiv:0908.2948) | ad hoc | IV D, App. K |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the 55 references with identifiers (52 match; see notes below).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Howe 2025 | prior on-chip integration; bears on novelty | I | matches | none | high |
| [29] Denney 2026 | prior integrated diplexers | I | matches | none | high |
| [32] Giachero 2024 | comparison (Lk) | V | matches | none | high |
| [33] Howe 2026 | comparison; nonlinearity form (F1) | V, App. F | matches | correction on record | high |
| [38] Paik 2010 | benchmark of SiNx loss, εr | III A, App. K | matches | none | high |
| [37] Al Moussi 2025 | εr range | III A | matches | none | medium |
| [14] Gaydamachenko 2025 | pump-depletion formula | IV E | matches | none | medium |
| [20] Malnou 2021 | ATL design, 3WM method | II, III C | matches | none | medium |
| [41] Scigliuzzo 2020 | basis of power calibration | IV C, App. I | matches | none | high |
| [49] Hähnle 2021, [50] Defrance 2024 | a-Si loss values | V | matches | none | medium |
| [46] Khalil 2011 | gradual saturation in planar resonators | IV D | matches | none | medium |
| [47] Wheeler 2020 | chip heating under pump | IV D | matches | none | medium |
| [57] Mittal 2024 | Si3N4 loss comparison | App. K | matches | none | low |

Background, low priority: [1]–[13], [15]–[19], [22]–[28], [30], [31], [34]–[36], [39], [40], [42]–[45], [48], [51]–[56], [58]. [6] carries a publisher correction (no claim leans on it). Script mismatches on [17] (first-author name split "Ho Eom") and [48] (online/print year) are formatting differences. [40] (Zenodo) has a DOI handle but no record in the registry the script queries. [34], [52], [53] have no identifier and were not checked.

**Incomplete citations:** none found.

**Uncited relevant work:** Capelle et al., "Probing a two-level system bath via the frequency shift of an off-resonantly-driven cavity", arXiv:1805.04397: off-resonant pumping saturates a TLS bath, the ordinary alternative to the heating account in IV D.
