# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: on-chip photoconductive (terahertz) sampling of photocurrent; scanning photocurrent; bias-dependent transient photocurrent with two-component fitting; transient reflectance; exfoliated-flake contacts. Ad hoc items were written for the first four and for the transport interpretation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, with an identifier? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (deconvolution, FFT, fits) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 1, 3, 4 |
| P-3 | Do lifetimes and bandwidths carry uncertainties, and are they propagated? | C-UNCERTAINTY 1, 2 | Figs. 1–4 |
| P-4 | Is the time response of the readout measured and stated? | C-UNCERTAINTY 3 | Fig. 1 |
| P-5 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | Fig. 2 |
| P-6 | Are the ordinary alternatives (recombination, trapping, built-in field, lattice heating) tested by measurement? | C-CONTROLS 3 | Figs. 2–4 |
| P-7 | Is unprocessed data shown, and do results survive other processing choices? | C-PROCESSING 2, 3 | Figs. 1c, 3, 4 |
| P-8 | Is the evidence for the tier-3 claims stronger than for the routine ones, with independent lines? | C-EVIDENCE 1, 2 | mechanism |
| P-9 | Do the abstract's conclusions match specific results? | C-EVIDENCE 3 | abstract, discussion |
| P-10 | Do quoted values respect known limits and best previous values? | C-EVIDENCE 4 | bandwidths, phonon lifetimes |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | all |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Figs. 1c, 4c |
| P-13 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-14 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1b, 2b, 2c |
| P-15 | Is the number of devices stated, and is it enough? | C-STATISTICS 1 | all |
| P-16 | Are analysis choices disclosed, and does scatter fit the measurement? | C-STATISTICS 3, 4 | Figs. 3e, f, 4c |
| P-17 | Is a super-diffusion claim backed by a spatial spread measured against time? Benchmark: Block et al. 2019 [C-006] | ad hoc | C-group claims |
| P-18 | Is the ΔR/R decay shown to track phonons and not carrier recombination? Benchmark: Wang et al. 2015 [C-002] | ad hoc | Fig. 4 |
| P-19 | Is the phonon lifetime compared with direct measurements or calculations? Benchmarks: [C-003], [C-004] | ad hoc | Fig. 4 |
| P-20 | Is Ohmic behaviour shown by I–V data? (unverified judgement; common practice, no benchmark opened) | ad hoc | contacts |
| P-21 | Is prior picosecond photocurrent work on TMDCs compared? Benchmarks: [C-001], [C-007] | ad hoc | speed, novelty |

Dropped: C-CONTROLS 2 (randomization and blinding), which plainly does not apply to a device measurement of this kind; C-STATISTICS 2 (significance thresholds), since the paper uses no tests.

## Part B: Reference triage

Records were looked up in Crossref by title and by DOI; for references 14, 21 and 28 the journal's own volume was also listed by page.

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 14 | Main support for super-diffusion and Dhot ≫ Dcold | pp. 2, 4, 6, 9, 10 | **not found.** No work with this title. Pages 630–643 of Nature Nanotechnology 16 are a review of nucleic acid therapeutics, so no article starts at 631. First author, journal, volume and year match a graphene paper at pages 1195–1200 [C-014]. | – | high |
| 21 | Second support for Dhot ≫ Dcold and the non-equilibrium window | pp. 3, 6, 9, 10 | **not found.** No work with this title. Pages 170–175 of Nature Materials 19 are a spin galvanic effect paper. The first author and the pages 171–176 match a Nature Physics 16 paper on ballistic carriers in a perovskite. | – | high |
| 28 | Support for faster hot-carrier cooling in MoSe2 | p. 9 | **not found.** Page 3105 of ACS Photonics 5 falls inside a terahertz rotational spectroscopy paper (3097–3106). | – | high |
| 25 | Initial electron–phonon thermalization | p. 9 | **mismatch:** title. Found as "Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2"; few-layer, not monolayer | none | high |
| 5, 6 | Phonon bandgap in MoS2 and in MoSe2; mobility | pp. 2, 4, 9, 11 | matches | none | high |
| 7 | "Microsecond or even millisecond" response times | pp. 2, 11 | matches | none | high |
| 10 | Nanosecond tails from trap-assisted recombination | pp. 2, 6 | matches | none | medium |
| 15 | Limits of optical techniques | p. 2 | matches | none | medium |
| 23 | Klemens channel | pp. 3, 9, 10 | matches (single author; "et al." is wrong) | none | medium |
| 24 | Hot-phonon bottleneck | pp. 3, 9–11 | **mismatch:** title. Found as "Hot phonons in high-field transport"; single author | none | medium |
| 27 | Hot-phonon bottleneck | pp. 9, 10 | matches (title is part I of two) | none | medium |
| 22 | Hot-carrier response in graphene | p. 3 | **mismatch:** title. Found as "Generation of photovoltage in graphene on a femtosecond timescale through efficient carrier heating" | none | low |
| 9, 11, 16, 26 | PTE in MoS2; hot carriers in graphene; contacts; ΔR/R in MoS2 | pp. 2–6, 9 | matches | none | medium |

Background, low priority: 1, 2, 3, 4, 8, 12, 13, 17, 18, 19 (title shortened; "and applications" is missing), 20, 29, 30. All match; no notices.

No placeholder citations were found.

**Relevant work not cited:** H. Wang, C. Zhang and F. Rana, on surface-recombination-limited lifetimes in few-layer MoS2 [C-002], measures how the pump–probe lifetime depends on MoS2 thickness and assigns it to recombination at surface defects. Fig. 4 is the same kind of measurement, so a reader would expect it. Direct work on optical phonon decay in MoS2 [C-003], [C-004] is also absent.
