# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pump-probe differential reflectance with a signal-to-density calibration and rate-equation analysis (ad hoc items written); AFM and PL as characterization (no ad hoc items).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do γ, τ, rise times and densities carry uncertainties, including from the density scale? | C-UNCERTAINTY | pp.7–10 |
| P-3 | Is the density calibration (absorption, fluence, spot) described? | C-UNCERTAINTY | p.7 |
| P-4 | Is there a control that separates recombination from other sources of signal change? | C-CONTROLS | pp.7–10 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp.8–10 |
| P-6 | Are fit functions, windows and offsets all stated? | C-PROCESSING | Figs. 4–6 |
| P-7 | Do the results survive changes of fit window? | C-PROCESSING | Figs. 5, 6 |
| P-8 | Does each conclusion match a result? | C-EVIDENCE | abstract, Sec. IV |
| P-9 | Do the rate constants agree with established values or is the difference accounted for? | C-EVIDENCE | p.8 |
| P-10 | Do text, figures and captions agree, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-11 | Is the number of samples, spots and repeats stated? | C-STATISTICS | whole paper |
| P-12 | Do the data scatter as the fit uncertainties imply? | C-STATISTICS | Fig. 6 |
| P-13 | Do the model's solutions reproduce the measured N(t) at all densities with one τ and γ (in particular, traces from higher density never fall below those from lower density)? | ad hoc; benchmark: ordinary differential equation and comparison-principle logic, checked numerically in this review | Fig. 4c |
| P-14 | Is the signal-to-density relation valid at the delays where it is applied (carrier temperature, band-gap renormalization, loss before the peak)? | ad hoc; benchmark C-002 (Zhong et al.: early-time signal in InSe is shaped by hot carriers), C-004 | Fig. 4 |
| P-15 | Are diffusion, surface recombination and higher-order (Auger) loss considered? | ad hoc; benchmarks C-001 (ABC model with surface and Auger terms), C-002 (diffusion with surface recombination) | pp.8–10 |

No core card was dropped.

## Part B: Reference triage

Record checks by identifier lookup; identifiers were found by this review (the paper prints none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Geng et al. 2025 | source of the radiative coefficient; exciton/free-carrier and PL-peak support | pp.2, 4, 6, 8 | matches | none seen | high |
| [6] Liang et al. 2023 | exciton binding energy; PL peak | pp.2, 4, 6 | matches (10.1021/acs.nanolett.3c00932) | none seen | medium |
| [14] Wu et al. 2023 | exciton binding energy; prior transient reflectance | pp.2, 6 | matches | none seen | medium |
| [24] Kumar et al. 2014 | basis of Eq. (2) | p.8 | matches | none seen | medium |
| [2] Bandurin et al. 2017 | mobility, gap, PL | pp.2, 4 | matches | none seen | low |
| [10] Zhong et al. 2019 | background; prior InSe dynamics | p.2 | matches | none seen | medium (bears on alternatives) |
| [18] Wu et al. 2025 | anisotropic exciton screening | p.2 | matches | none seen | low |
| [1] Chen et al. 2026 | polytypes (theory paper) | p.1 | matches (10.1103/26rq-4m96) | none seen | low |
| [16] Lu et al. 2020 | background | p.2 | matches | none seen | low |

Background, low priority: [4], [5], [7], [8], [11]–[13], [15], [17], [19]–[23]. Those not listed above were not checked, except [9] and [23], whose records match.

No placeholder citations. No uncited work is proposed; the point most relevant to the conclusions comes from a paper already cited, [10].
