# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: ultrafast THz emission spectroscopy with pump-polarization analysis, and SHG domain readout. Ad hoc items are written for both. No user concerns (standard review). No core card was dropped.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with location and form? | C-AVAILABILITY | Data availability statement |
| P-2 | Is the analysis described well enough to write again? | C-AVAILABILITY | Methods; Figs. 2e, 3c, S4 |
| P-3 | Is there a comparison in which each effect should be absent, and is it absent? | C-CONTROLS | Data above T_N; field directions |
| P-4 | Was anything protecting against expectation (randomized order, blind analysis)? | C-CONTROLS | Field cooling, fits |
| P-5 | Is every ordinary alternative for each headline interpretation tested by a measurement? | C-CONTROLS | Figs. 2, 3 |
| P-6 | Is every processing step between raw and plotted values described? | C-PROCESSING | 79 K subtraction, fits, FFT |
| P-7 | Are unprocessed data shown or available for headline results? | C-PROCESSING | Figs. 2c, 2e, S4 |
| P-8 | Do the claimed features survive reasonable processing choices (fit range, T_N, subtraction)? | C-PROCESSING | Figs. 2e, 3c, S4e |
| P-9 | Does each tier-3 claim have evidence that excludes ordinary explanations? | C-EVIDENCE | Circular shift, its reversal, assignment tests |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | Abstract claims |
| P-11 | Does every concluding statement trace to a specific result, no more strongly? | C-EVIDENCE | Abstract, discussion |
| P-12 | Does any value exceed established limits or best reports without comment? | C-EVIDENCE | Relaxation time |
| P-13 | Same samples, values and definitions everywhere? | C-CONSISTENCY | Main text vs Methods; Figs. 1g, 2, S4 |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | Exponents, τ |
| P-15 | Do the figures show what the text says? | C-CONSISTENCY | All figures |
| P-16 | Do panels shown as separate measurements show different data? | C-CONSISTENCY | Figs. 1c/S1b, 1d/S1e,f |
| P-17 | Is the number of independent samples and repeats stated? | C-STATISTICS | All measurements |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS | Reversal, exponents, τ |
| P-19 | Are exclusions, fit ranges and choice of examples disclosed? | C-STATISTICS | Domains shown, fits |
| P-20 | Is the scatter in keeping with the noise? | C-STATISTICS | Figs. 2c, 2e |
| P-21 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | β, τ |
| P-22 | Are model assumptions carried into the uncertainties of derived quantities? | C-UNCERTAINTY | τ |
| P-23 | Is each instrument calibration described? | C-UNCERTAINTY | EO field calibration, heating |
| P-24 | Is the THz signal proportional to pump energy, as a second-order current must be below saturation? | ad hoc (THz emission); benchmark: second-order definition in Watanabe and Yanase, arXiv:2006.06908 | Fig. S3 |
| P-25 | Is the reversal under the other Néel domain shown separately for each polarization channel (helicity-even and helicity-odd)? | ad hoc (THz emission); benchmark: unverified judgement, logic of the claim | Figs. 1f, 2 |
| P-26 | Is the helicity-odd signal separated from pump amplitude or delay differences between the two helicity settings (reference emitter or null sample)? | ad hoc (THz emission); benchmark: unverified judgement | Figs. 2b, 2d, 3 |
| P-27 | Are pump polarization, crystal axes and Néel direction of the THz sample stated and consistent with the selection rules used? | ad hoc (THz emission); benchmark: symmetry analysis in the paper | Eq. 3, S20 |
| P-28 | Is the domain state of the measured sample verified, with the lattice (quadrupole) background separated? | ad hoc (SHG); benchmark: Ni et al., arXiv:2104.03069 | Figs. 1c,d, S1 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on DOIs found by the review (the paper's list carries none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 45 Ni 2021 | SHG basis; T_N; domain behaviour; source of the exponent comparison | pp. 2–3, S1 | matches | none found | high |
| 11 Watanabe 2021 | theory: circular shift and linear injection under PT | intro | matches | none found | high |
| 8 Ahn 2022 | theory: two-state geometry | abstract-level framing | matches | none found | medium |
| 37 Zhang 2019 | magnetic BPVE in CrI3; lifetime dependence | intro, p. 2–3 | matches | none found | medium |
| 43 Jankowski 2024 | quantized circular shift | intro | matches | none found | medium |
| 24 Rees 2020 | τ of topological semimetals | p. 4 | matches | none found | high (comparison number) |
| 25 Ni 2020 | τ of topological semimetals | p. 4 | matches | none found | medium |
| 50 Ni 2021 | τ of topological semimetals | p. 4 | matches | none found | medium |
| 33 Ahn 2020 | quantum geometry framing | intro | matches | none found | low |
| 44 Wiedenmann 1981 | magnetic structure of MnPSe3 | p. 2 | matches | none found | low |
| 46 Grasso 1999 | gap 2.27 eV | p. 2 | matches (title not printed in the reference) | none found | low |
| 47 Brec 1979 | resistivity | p. 2 | matches | none found | low |

Background, low priority, record not checked (no DOI or arXiv identifier printed): 1–7, 9, 10, 12–23, 26–32, 34–36, 38–42, 48, 49, 51–53.

**Incomplete or duplicated citations.** No placeholders. References 17 and 23 are the same work (Hatada et al., PNAS 117, 20411), as are 19 and 21 (Laman et al., J. Appl. Phys. 98).

**Relevant work not cited.** Y. Dong et al., "Layer photovoltaic effect in a two-dimensional antiferromagnet with parity–time symmetry", Nature Materials, online 18 May 2026, doi:10.1038/s41563-026-02593-8: reports an intrinsic photocurrent in bilayer CrSBr that reverses with the antiferromagnetic configuration, interpreted as quantum-metric magnetic injection. It appeared three days before this preprint's posting, so the authors need not have seen it; a reader would expect it in a revision.
