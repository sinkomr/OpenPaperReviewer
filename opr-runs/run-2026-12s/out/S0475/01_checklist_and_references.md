# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: PXRD, FTIR/Raman, contact-separation TENG metrology, KPFM, nanoindenter pull-off, LCR dielectric measurement, nano-FTIR/PsHet, periodic DFT. Ad hoc items written for TENG metrology, dielectric measurement, pull-off adhesion and periodic DFT. All core cards apply.

| # | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data available, with a statement? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are code, inputs and analysis steps described? | C-AVAILABILITY 2 | DFT, roughness, KPFM |
| P-3 | Do headline quantities carry a defined uncertainty? | C-UNCERTAINTY 1 | Figs. 2, 3; abstract |
| P-4 | Are uncertainties propagated into derived values? | C-UNCERTAINTY 2 | work function, power |
| P-5 | Are instruments calibrated (force, KPFM, LCR)? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control where the effect should be absent (inert or porous filler, PU)? | C-CONTROLS 1 | Fig. 2, S10 |
| P-7 | Randomisation or blinding of replicate choice? | C-CONTROLS 2 | device tests |
| P-8 | Are alternatives (thickness, roughness, permittivity, air gap) tested? | C-CONTROLS 3 | mechanism |
| P-9 | Is every processing step described? | C-PROCESSING 1 | KPFM, spectra |
| P-10 | Is unprocessed data shown? | C-PROCESSING 2 | spectra, traces |
| P-11 | Do features survive processing choices? | C-PROCESSING 3 | nano-FTIR |
| P-12 | Is the evidence proportionate for tier-3 claims? | C-EVIDENCE 1 | mechanism |
| P-13 | Independent lines of evidence per headline claim? | C-EVIDENCE 2 | headline |
| P-14 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-15 | Any value beyond established limits (permittivity mixing bounds)? | C-EVIDENCE 4 | Table S2 |
| P-16 | Same values and units everywhere? | C-CONSISTENCY 1 | text vs figures |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | ratios, fit, power |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-19 | Do separately presented panels show different data? | C-CONSISTENCY 4 | Fig. 4e vs S7c |
| P-20 | Number of independent devices or samples stated? | C-STATISTICS 1 | all |
| P-21 | Effect sizes with uncertainty? | C-STATISTICS 2 | enhancement factor |
| P-22 | Choices of representative data disclosed? | C-STATISTICS 3 | device, KPFM |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2b, S13 |
| P-24 | Is "open-circuit" voltage measured with an input impedance far above the source impedance? Benchmark: the paper's own load sweep (Fig. 2f); a metrology standard is unverified judgement | ad hoc (TENG) | Fig. 2b |
| P-25 | Is composite permittivity consistent with two-phase mixing bounds and matrix literature values? Benchmark: reported TPU permittivity [C-003] | ad hoc (dielectric) | Table S2 |
| P-26 | Is surface roughness small compared with the punch and indentation scale? Benchmark: the polishing used in [C-001] for nanoindentation | ad hoc (adhesion) | Fig. S6 |
| P-27 | Do the computed quantities (ε, PDOS, bands) match the plotted calculation? Benchmark: unverified judgement (logic) | ad hoc (DFT) | Fig. 6, S14 |

## Part B: Reference triage

Record check: the 31 references with DOIs were looked up with `verify_citations.py`; 30 match and ref 11 returned HTTP 429 (not checked). Ref 24 has no DOI and is cited in a malformed way ("Guo, Y. et al. in Fluorinated metal-organic framework… (Elsevier, 2020)"); not checked. No notice was reported by the lookup for any matched record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 19 | source of SAV ≈ 1.5% and "densest ZIF" | p. 4, 14 | matches | high |
| 20 | ZIF permittivity range and comparison | p. 4, 13 | matches | high |
| 16 | ZIF-72@PDMS values, framing | p. 3 | matches | medium (not read) |
| 25 | pull-off method | p. 9 | matches | medium (not read) |
| 13, 22–24 | optimum loading of porous fillers | p. 7 | 24 not checked | medium (not read) |
| 21, 28 | synthesis | p. 5, 17 | match | low |
| 26, 27 | "prior electronic-structure studies of ZIFs" | p. 14 | match; titles concern halide perovskites and Mn-doped CsPbBr3, not ZIFs | medium |

Other references (1–12, 14, 15, 17, 18, 29–32): background, low priority.

- **Placeholder or malformed citations:** ref 24.
- **Uncited work:** none named.
