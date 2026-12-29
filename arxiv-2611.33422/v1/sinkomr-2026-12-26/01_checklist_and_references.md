# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline claims: (1) soft/VUV ARPES on in-situ PLD films with MDC Lorentzian analysis; (2) tight-binding parametrization with Lindhard susceptibility; (3) phenomenological fluctuating-density-wave self-energy simulation. Ad hoc items were written for all three.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data Availability |
| P-2 | Is the analysis code available, or the analysis described well enough to redo? | C-AVAILABILITY 2 | Methods; Code Availability |
| P-3 | Does each reported quantity (widths, doping, Q) carry an uncertainty with its origin? | C-UNCERTAINTY 1, 2 | Figs. 3, Tables II–III |
| P-4 | Are momentum, energy and angle calibrations and resolutions described? | C-UNCERTAINTY 3 | Methods, ARPES |
| P-5 | Is there a comparison in which the claimed effect should be absent (no density wave; isotropic scattering)? | C-CONTROLS 1 | Figs. 3, 4 |
| P-6 | Is each ordinary alternative (matrix elements, band velocity, k⊥ broadening, zone-neighbour overlap) tested by a measurement or calculation? | C-CONTROLS 3 | p. 3–5 |
| P-7 | Is every processing step from spectra to plotted width and intensity described, with robustness to choices? | C-PROCESSING 1, 3 | Fig. 3 |
| P-8 | Is the evidence for the interpretive claims (two-component bipolaron fluid) strong enough to exclude ordinary explanations? | C-EVIDENCE 1, 2 | Abstract, Discussion |
| P-9 | Does each conclusion correspond to a result in the body, no more strongly? | C-EVIDENCE 3 | Conclusions |
| P-10 | Are values and samples consistent across abstract, text, figures, tables? | C-CONSISTENCY 1 | whole paper |
| P-11 | Can derived numbers (filling, susceptibility, widths) be recomputed from the inputs given? | C-CONSISTENCY 2 | Tables II, III; Figs. 3, 4 |
| P-12 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-13 | Is the number of films and independent measurements stated? | C-STATISTICS 1 | Methods |
| P-14 | Are analysis choices (window, fit range, neighbour weighting, parameter search) disclosed? | C-STATISTICS 3 | Methods |
| P-15 | Is the MDC width converted to a scattering rate with the momentum-dependent group velocity (FWHM = 2|Im Σ|/v)? Benchmark: Damascelli, Hussain and Shen (2003), arXiv:cond-mat/0208504 | ad hoc (ARPES) | Fig. 3; p. 3 |
| P-16 | Is k⊥ broadening of a three-dimensional band considered? Benchmark: Strocov (2003), arXiv:cond-mat/0210404 | ad hoc (ARPES) | p. 3–4 |
| P-17 | Are intensity modulations tested against photon energy and polarization on the same sample? Benchmark: Damascelli, Hussain and Shen (2003); Armitage et al. (2001) used two photon energies and polarizations | ad hoc (ARPES) | p. 3 |
| P-18 | Does the tight-binding fit reproduce measured dispersions and the Luttinger filling expected from the doping? Benchmark: Sahrakorpi et al. (2000), arXiv:cond-mat/9912125 | ad hoc (tight binding) | Table II |
| P-19 | Is the density-wave self-energy normalized and dimensionally consistent, as in the works it follows? Benchmark: Hashimoto et al. (2010), arXiv:0911.0197 | ad hoc (simulation) | Eqs. 6–8 |
| P-20 | Is the fitted wavevector shown to be preferred over other values, including zero coupling? | ad hoc (simulation); benchmark: unverified judgement | Fig. 3; Table III |

Dropped core items: C-CONTROLS 2 (blinding and randomization do not apply); C-EVIDENCE 4 (no value is claimed beyond an established limit); C-STATISTICS 2 and 4 (no significance tests; scatter is addressed under P-3 and P-7); C-CONSISTENCY 4 (the panels show visibly different data); C-PROCESSING 2 (covered by P-1).

## Part B: Reference triage

Record check: all 49 references were looked up by identifier with `verify_citations.py`; all 49 records match. One notice: [27] carries a correction (doi:10.1073/pnas.1714858114; its content was not read).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [7] | theoretical basis: nesting and susceptibility peak at Q0 | p. 4 | matches | none | high |
| [18] | sole support for x = 0.39 ARPES statement; support for no gap above Tc and coherence trend | p. 2, 5 | matches | none | high |
| [21] | overdoped ARPES comparison | p. 2, 5 | matches | none | high |
| [25] | support for persistent breathing distortions | p. 2 | matches | none | high |
| [36] | benchmark: cuprate hot spots | p. 2 | matches | none | medium |
| [39] | basis of the tight-binding parametrization | p. 4, 6 | matches | none | high |
| [41], [42] | theoretical basis: bipolaron component invisible to ARPES at EF | p. 5 | matches | none | high |
| [46]–[48] | basis of the density-wave model | p. 7 | matches | none | medium |
| [49] | closely related work | p. 7 | matches | none | medium |
| [19] | theoretical basis: two-component picture | p. 2, 5 | matches | none | high |
| [37], [38] | one of several supports: nesting | p. 3, 4 | matches | none | medium |
| [40] | ARPES intensity formalism | p. 2 | matches | none | medium |

Background, low priority (all records match; [27] carries a correction): [1]–[6], [8]–[17], [20], [22]–[24], [26]–[35], [43]–[45].

Incomplete or placeholder citations: none.

Relevant work not cited: Strocov, "Intrinsic accuracy in 3-dimensional photoemission band mapping" (2003), arXiv:cond-mat/0210404, on k⊥ broadening of three-dimensional states, which bears directly on the measured widths.
