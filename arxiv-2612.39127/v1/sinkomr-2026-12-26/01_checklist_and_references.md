# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: spectrum-analyzer (SA) power and linewidth measurement; IQ down-conversion on an oscilloscope; four-wave-mixing (4WM) identification. Ad hoc items were written for all three. All core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted values carry uncertainties and calibration (reference planes, losses, mixer gain)? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Are there controls (pump below threshold, field off, detuned band, equal-antenna device)? | C-CONTROLS | Secs. II-V |
| P-4 | Are processing steps (scope filtering, sampling, demodulation, FFT) stated and checked? | C-PROCESSING | Figs. 2-4 |
| P-5 | Is the evidence in proportion to the claim (conditions covered, comparisons made)? | C-EVIDENCE | abstract, Sec. VI |
| P-6 | Do values agree between text, figures and captions? | C-CONSISTENCY | whole paper |
| P-7 | How many repeats or shots stand behind timing and frequency values? | C-STATISTICS | Figs. 3, 4 |
| P-8 | Is a quoted linewidth well above the SA resolution bandwidth? Benchmark: the group's earlier work measured 23.5 kHz with RBW down to 200 Hz [C-001]. | ad hoc | Fig. 1d |
| P-9 | Is an efficiency defined, with numerator and denominator at stated reference planes? Benchmark: [14] states its ratio is to the measured pump output [C-001]. | ad hoc | abstract, Secs. II, IV |
| P-10 | Is IQ-mixer imbalance calibrated or bounded before amplitude and phase are read? Benchmark: imbalance calibration is needed for IQ down-conversion [C-002]. | ad hoc | Figs. 2, 3 |
| P-11 | Are sample rate and analog bandwidth adequate to keep the strong pump IF out of the record? | ad hoc (unverified judgement: standard sampling theory, no source opened) | Sec. III |
| P-12 | Is the 4WM assignment supported by energy balance, threshold behaviour and dispersion? Benchmark: [14] shows threshold, pump-power and pump-frequency dependence [C-001]. | ad hoc | Sec. II |
| P-13 | Is slow phase drift separated from the free phase diffusion of a self-sustained oscillator? Benchmark: [14] reports the mode is phase-independent of the pump [C-001]. | ad hoc | Fig. 2d |

## Part B: Reference triage

Record checks by DOI lookup (`verify_citations.py`); DOIs are not printed in the paper.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Li et al., Nat. Commun. 17, 5918 (2026) | theoretical basis and prior demonstration of the same effect | Secs. I, II, V | matches (doi:10.1038/s41467-026-71916-9) | none reported by the lookup | high |
| [17] Hioki et al., PRB 104, L100419 (2021) | similar technique used elsewhere | Sec. III | matches | none reported | low |
| [16] Sabah and Lorenz, EPAC 98 | IQ mixer description | Sec. III | not checked (no DOI or arXiv id) | not checked | low |

Background, low priority: [1]-[13], [15]. Records of [2]-[4], [6]-[13], [15] match. [1] matches in authors and title; the DOI record carries a 2020 (e-book) year against the cited 1996. [5] matches as doi:10.1038/s41467-024-51483-7 (found by title search). No notice was reported for any record looked up.

Incomplete citations: none found. [4], [6] and [11] are printed without titles, which affects nothing.

Relevant work not cited: none that this review can name with confidence.
