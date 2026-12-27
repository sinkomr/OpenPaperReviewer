# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: C-CONTROLS item 2 (blinding/randomization has no natural form here) and C-STATISTICS item 2 (no significance tests).

Ad hoc items were written for three techniques: 4D-STEM centre-of-mass field mapping, STEM-EBIC, and Schottky-diode transport/electrostatics.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, with location and form? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat, including supplementary items? | C-AVAILABILITY | Methods |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | Figs. 4-6, Table 1 |
| P-4 | Are thickness, inactive layer and angle-calibration uncertainties propagated into E and Vbi? | C-UNCERTAINTY | p.11 |
| P-5 | Are detector-angle, thickness and EBIC amplifier calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the field is absent, shown to give zero? | C-CONTROLS | reference state, far-field regions |
| P-7 | Are ordinary alternatives for each headline interpretation tested by measurement? | C-CONTROLS | LSMO tail, nonlinear decay |
| P-8 | Is every processing step described with parameters? | C-PROCESSING | reference subtraction, smoothing, fitting |
| P-9 | Is unprocessed data shown for the headline results? | C-PROCESSING | Fig. 3b |
| P-10 | Do features survive reasonable processing choices (reference, precession, fit order, bounds)? | C-PROCESSING | Figs. 5-6 |
| P-11 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | LSMO penetration |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | field profiles |
| P-13 | Is each abstract and conclusion statement matched to a result? | C-EVIDENCE | abstract, conclusion |
| P-14 | Do any values exceed established limits without comment? | C-EVIDENCE | screening length in LSMO, permittivity |
| P-15 | Are the same quantities equal everywhere (W, Rs, voltages, angles)? | C-CONSISTENCY | text, Table 1, figures |
| P-16 | Can derived numbers be recomputed from the figures? | C-CONSISTENCY | Fig. 2c, 5d, 6b |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-6 |
| P-18 | Do separately presented panels show separate data? | C-CONSISTENCY | Figs. 3b, 5a |
| P-19 | How many devices, lamellae and repeats? | C-STATISTICS | whole paper |
| P-20 | Are choices (thickness step, biases, fit range) disclosed? | C-STATISTICS | Methods |
| P-21 | Is data scatter consistent with stated noise? | C-STATISTICS | Figs. 4f, 5d, 6 |
| P-22 | Is the interface edge-on to the beam, or is projection over an inclined interface included in the broadening model? Benchmark: Chejarla 2023, off-axis alignment is used to suppress diffraction contrast [C-012] | ad hoc (4D-STEM) | p.16-17 |
| P-23 | Are mean-inner-potential and diffraction contributions removed and verified? Benchmarks: [C-011], [C-012] | ad hoc (4D-STEM) | Fig. 5a |
| P-24 | Is the electrically inactive thickness measured with a realistic uncertainty? Benchmark: thickness-series intercept [C-006] | ad hoc (EBIC) | Fig. 5d |
| P-25 | Is EBIC amplitude interpreted with the external circuit taken into account under forward bias? Unverified judgement (circuit analysis) | ad hoc (EBIC) | p.9 |
| P-26 | Are depletion edges from EBIC checked against beam size and diffusion? Benchmark: [C-009] | ad hoc (EBIC) | Fig. 4f |
| P-27 | Are diode parameters consistent with the measured J-V? Benchmark: [C-010] | ad hoc (transport) | Table 1 |
| P-28 | Is the field dependence of the STO permittivity treated quantitatively? Benchmarks: [C-001], [C-002] | ad hoc (electrostatics) | Eqs. 3-4 |

## Part B: Reference triage

DOIs were resolved through Crossref and checked with `verify_citations.py` (42 matched; 6 lookups failed for rate limits or timeouts, of which refs 39 and 43 were then opened on arXiv). Books (8, 40, 44, 53) and refs not resolved (6, 28, 30, 32, 54) were handled by hand or marked not checked. Ref 1 carries an erratum (2006, doi:10.1038/nature04773); it is background only.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 31 Minohara 2009 | comparison for barrier height | p.6 | matches (arXiv copy read) | none found | medium |
| 32 Hikita 2009 | comparison for barrier height | p.6 | opened on arXiv (0810.3084) | none found | medium |
| 33 Rana 2013 | comparison | p.6 | DOI resolves | none found | medium |
| 35 Moynihan 2026 | method basis for EBIC/4D-STEM, teff | pp.6, 8, 10 | matches | none found | medium |
| 39 Meyer 2026 | method basis for teff, diffusion length comparison | pp.7, 9 | opened on arXiv (2602.13711) | none found | high |
| 41 Ong 2006 | method for W | pp.8, 9, 17 | matches | none found | high |
| 42 Conlan 2021, 43 Schneider 2025 | comparison for short Leff | p.9 | matches / opened on arXiv | none found | medium |
| 45 Huijben 2008, 46 Li 2017, 47 Peng 2014 | dead layer in LSMO | p.12 | match or resolve | none found | high (45), medium |
| 48 Van der Berg 1995 | field-dependent permittivity | p.13 | matches | none found | high |
| 49 Hirose 2015, 50 Shimizu 1999, 51 Yamamoto 1998 | support for εr(E), anomalous C-V | p.13 | match | none found | medium |
| 30 Cheung 1986 | fitting method | p.15 | DOI 10.1063/1.97359 resolves | none found | medium |
| 25 Cooper 2024, 27 Chejarla 2023, 36 Cooper 2023 | MIP separation, probe broadening, flat-band reference | pp.3, 7 | resolve | none found | medium |
| 4 Susaki 2007 | STO junction anomalies | p.2 | matches (arXiv copy read) | none found | low for the paper; used by this review for εr(E) |

Background, low priority: 1-3, 5-24, 26, 28, 29, 34, 37, 38, 40, 44, 52-56. Ref 28's record was not checked.

Incomplete citations: none found. Ref 39 in the paper carries an arXiv identifier that resolves as cited.

Relevant work not cited: none that this review can name with confidence; two searches for prior biased 4D-STEM or holography of an LSMO/Nb:STO junction found none.
