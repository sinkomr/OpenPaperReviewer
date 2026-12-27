# Checklist and reference triage

## Part A: Checklist

Techniques: spectroscopic ellipsometry (SE) with critical-point/Drude/Lorentz modelling; hard X-ray ARPES; HRXRD and SQUID (results in the missing supplement, no ad hoc items). Ad hoc items were written for SE and HARPES and for the physical assignment.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and supplement available? | C-AVAILABILITY | Data statement, ref. [20] |
| P-2 | Is the SE and HARPES analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Methods |
| P-3 | Does each reported quantity carry a meaningful uncertainty? | C-UNCERTAINTY | Tables I, II; Fig. 4(c) |
| P-4 | Is the energy calibration and resolution stated and adequate for the shifts claimed? | C-UNCERTAINTY | Figs. 3, 4 |
| P-5 | Are there controls in which the effect is absent (Mn-free references at matched y)? | C-CONTROLS | Figs. 1, 3, 4 |
| P-6 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | Secs. IV, V |
| P-7 | Do processing choices (normalization, background, contrast, offsets) create the features? | C-PROCESSING | Figs. 3, 4 |
| P-8 | Is the evidence proportionate to the tier-3 claims, with independent lines? | C-EVIDENCE | dd assignment, crossover |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | Abstract, Discussion |
| P-10 | Are values beyond physical limits (N, d-d intensity) accounted for? | C-EVIDENCE | Table II, Fig. 1 |
| P-11 | Are samples and values the same everywhere (text, tables, figures)? | C-CONSISTENCY | Tables I, II; Figs. 2, 4 |
| P-12 | Do plotted axes and points match stated quantities and sources? | C-CONSISTENCY | Fig. 2 |
| P-13 | Is the number of independent samples stated? | C-STATISTICS | All |
| P-14 | Is scatter consistent with the quoted uncertainties? | C-STATISTICS | Table II, Fig. 4(c) |
| P-15 | For a thin film on a substrate, is the layer's dielectric function separated from substrate, interference and overlayers? Benchmark: Aspnes and Studna, Phys. Rev. B 27, 985 (1983), bulk GaAs dielectric function and overlayer sensitivity (not opened; unverified judgement) | ad hoc | Fig. 1, Methods |
| P-16 | Are fitted oscillator energies and widths reported with correlations and the model checked against data? Benchmark: unverified judgement (standard SE practice) | ad hoc | Table II |
| P-17 | Does HARPES-derived band-edge position account for resolution and matrix-element/phonon effects? Benchmark: Gray et al., Nat. Mater. 11, 957 (2012), abstract | ad hoc | Figs. 3, 4 |
| P-18 | Is the oscillator strength of the assigned transition consistent with the measured absorption? Benchmark: unverified judgement (spin selection rule; Laporte rule only approximate on tetrahedral sites) | ad hoc | dd assignment |

No core card was dropped. Randomization and blinding (C-CONTROLS 2) do not apply.

## Part B: Reference triage

Records checked with `verify_citations.py` on the identifiers found for [2], [4], [7], [9], [10], [11], [12], [35], [36], [38], [39], [42]: all matched author, year and title.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] | source of 0.11 eV | Intro | mismatch: cited page 822, record page 443 (DOI 10.1103/PhysRevLett.18.443) | none found | medium |
| [11] | source of 0.4 eV; basis for P weakening hybridization | Intro | matches | none found | high |
| [12], [36] | high DOS near E_F | Sec. IV | matches | none found | medium |
| [35] | source of two plotted E0 points | Fig. 2 | matches | none found | high |
| [37] | II-Mn-VI analogy for the dd assignment | Sec. IV | matches (DOI 10.1016/0038-1098(84)91088-3, found in Phase 7) | not checked | high |
| [38] | comparison for HARPES shift | Fig. 4 | matches | none found | high |
| [39] | DBH/CFR framework | Sec. V | matches | none found | high |
| [42] | T_C tuning | Sec. V | matches | none found | low |

Background (low): [1]-[9], [13]-[19], [21]-[34], [40], [41]; those with identifiers checked match; the rest not checked.

Incomplete citations: [20] "[url]" placeholder. [2] has a stray "et al." inside the title.

Relevant work not cited: P. R. Stone et al., "Metal-insulator transition by isovalent anion substitution in Ga1-xMnxAs" (arXiv:0807.3722). It studies the same quaternary, reports that P alloying localizes holes at constant Mn content, and states the expected direction of the p-d coupling; a reader would expect it in a paper on P-tuned hybridization.
