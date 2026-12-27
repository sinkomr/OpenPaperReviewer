# Checklist and reference triage

## Part A: Checklist

Ad hoc items are written for: on-chip THz pump-probe time-of-flight; gate-derivative analysis; plasmon velocity extraction in gated 1D/2D structures.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.7 |
| P-2 | Do headline quantities carry defined uncertainties, propagated through the model and its constants? | C-UNCERTAINTY | Fig. 4, SI IV |
| P-3 | Is there a control where the signal should vanish? | C-CONTROLS | Figs. S11, S13, S14 |
| P-4 | Are ordinary alternatives to the fringe assignment tested by measurement? | C-CONTROLS | SI IV |
| P-5 | Is every processing step from I(τ) to velocity described? | C-PROCESSING | Figs. 3, 4, S16 |
| P-6 | Is the evidence proportionate to the claims? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are values the same everywhere and recomputable? | C-CONSISTENCY | throughout |
| P-8 | Are independent samples/cooldowns stated, and is scatter consistent with error bars? | C-STATISTICS | Figs. 4, S17 |
| P-9 | Is the delay zero / calibration velocity measured on the same device, with uncertainty? Benchmark: Takada et al. 2025 calibrate with 2D plasmons and quote v2D = (1.0 ± 0.2)×10^7 m/s | ad hoc | SI IV |
| P-10 | Is time of flight determined from more than one propagation length? Benchmark: Roussely et al. 2018 fit arrival time at several distances | ad hoc | SI IV |
| P-11 | Is the background handled by gate modulation or a pinched-off reference, and checked? Benchmark: Wu et al. 2015 | ad hoc | pp.2-3 |
| P-12 | Is the pulse duration measured after propagation in the 2DEG, given dispersive broadening? Benchmark: Wu et al. 2015 (1.5 ps input, ≈9 ps transmitted) | ad hoc | abstract |
| P-13 | Does the dispersion model reproduce the measured velocity magnitude with the stated parameters? Benchmark: the paper's Eqs. (2), (8), and Wu et al. 2015 Eq. (2) | ad hoc | p.4, p.22 |

No core card was dropped. Protection against expectation (blinding) does not apply to this kind of measurement.

## Part B: Reference triage

The reference list reuses numbers ([1], [11], [13], [15], [17] each name two works), so a number alone does not identify a source.

| Ref (as printed) | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Wu 2015 Sci. Rep. | source of v_p2D; derivative method; cavity comparison | p.2, SI I, III, IV | matches | none found | high |
| [14 SI] Geffroy thesis | second source of v_p2D | SI IV | not checked (not reachable) | unknown | high |
| [17] Kukushkin 2005 | 1D dispersion; 1×10^7 m/s | p.4 | matches | none found | high |
| [38] Kumada 2011 | 1×10^7 m/s ungated 1D | p.5 | matches | none found | high |
| [15] Roussely 2018 | GHz comparison; √G precedent | pp.3-5 | matches | none found | high |
| [16] Takada 2025 | GHz comparison; √G precedent | pp.3-5 | matches | none found | high |
| [11] Aizin 2012, [13] Dyer 2012, [12] Yoon 2014 | transmission-line model | p.4 | matches | none found | medium |
| [33] Grischkowsky 2000 | sliding-contact method | p.2 | matches | none found | low |

Background, low priority: Gaury 2014, Ouacel 2025, Wu 2016, Yoshioka 2024 (its record carries an author correction, doi:10.1038/s41928-025-01363-9; background only), Shaner 2004, Kumada 2013, Pomaranski 2024 match their records; the remaining background entries were not checked.

Placeholder citations: none in the text; the data accession code is a placeholder.

Relevant uncited work: none named.
