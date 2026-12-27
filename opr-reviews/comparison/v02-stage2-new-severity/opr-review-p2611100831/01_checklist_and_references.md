# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: powder XRD with Rietveld refinement; SEM and EDX; Raman; geometric density; four-probe resistivity (zero field and in field); Hc2 and Hirr criteria; Arrhenius (TAFF) analysis; ZFC/FC magnetization; Bean-model Jc from M-H loops. Ad hoc items are written for XRD/Rietveld, EDX, magnetization (ZFC and Jc) and TAFF/Hc2, which the headline claims rest on. Not written for: SEM (qualitative, supports no number), Raman (the paper itself calls the shifts modest and complementary), geometric density (covered by P-3, P-20).

Core-card items dropped: P-12 (C-EVIDENCE 1) applies to tier-3 claims and none of the claims is tier 3.

### From the core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 30 |
| P-2 | Is the analysis described well enough to repeat (Rietveld, Tc criteria, TAFF fit ranges, Bean parameters)? | C-AVAILABILITY 2 | pp. 6 to 8, 18 to 23 |
| P-3 | Does each headline quantity (Tc, DeltaT, density, a, x_act, Jc, U0, eta) carry an uncertainty, and is its source stated? | C-UNCERTAINTY 1 | Figs. 1, 5, 7, 8, 9 |
| P-4 | Are uncertainties carried into derived quantities (relative density, Jc, U0, slopes)? | C-UNCERTAINTY 2 | pp. 6, 18 to 24 |
| P-5 | Is calibration described (XRD, EDX, VSM, thermometry)? | C-UNCERTAINTY 3 | pp. 6 to 8 |
| P-6 | Is there a comparison in which the effect should be absent, for example a replicate series at fixed pressure or a pressure-free reference? | C-CONTROLS 1 | whole paper |
| P-7 | Were ordering, blinding or a fixed analysis plan used? | C-CONTROLS 2 | whole paper |
| P-8 | Is each ordinary alternative to the headline interpretation (density, secondary phases, F loss, ampoule differences) tested by a measurement? | C-CONTROLS 3 | pp. 11, 15 to 17, 25 to 29 |
| P-9 | Is each processing step described (Bean formula, 60 K background subtraction, Lorentzian fits, Rietveld)? | C-PROCESSING 1 | pp. 7 to 8, 23 |
| P-10 | Is the unprocessed data shown for key results (M-H loops, raw XRD)? | C-PROCESSING 2 | Fig. 8, Z12 |
| P-11 | Do the features claimed survive reasonable changes of fit range or criterion (Tc, Hc2, TAFF window)? | C-PROCESSING 3 | pp. 16 to 20 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Is each conclusion in the abstract and conclusion stated no more strongly than its result? | C-EVIDENCE 3 | abstract, p. 29 |
| P-15 | Does any quoted value lie beyond established limits or far from the best published values, and does the paper say so? | C-EVIDENCE 4 | Tc, Hc2 slope, Jc |
| P-16 | Does each quantity have the same value in the abstract, text, figures and captions? | C-CONSISTENCY 1 | Tc, Jc, Tcmag, density |
| P-17 | Can quoted ratios and derived numbers be recomputed from plotted values? | C-CONSISTENCY 2 | "order of magnitude" Jc ratio; Hc2 slopes |
| P-18 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 2, 6, 8 vs text |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 5, 6, 7, 9 |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | S5 vs S6 comparisons |
| P-22 | Are analysis choices (which samples to show, which data to fit) disclosed? | C-STATISTICS 3 | pp. 17 to 20 (S5, S6 selected) |
| P-23 | Does the scatter fit the measurement (smooth trends, error bars)? | C-STATISTICS 4 | Figs. 2, 5, 9 |

### Ad hoc items

| Item | Question | Benchmark source | Where it applies |
|---|---|---|---|
| P-24 | Are lattice-parameter differences of about 0.002 to 0.003 Å in a resolved against zero-shift and sample-displacement errors (internal standard, error model)? | unverified judgement (no source opened) | Fig. 2c-e, p. 9 to 10 |
| P-25 | Does the F dependence of the lattice (a contracts about 0.18 % and c about 0.8 % between x = 0 and 0.15) agree with what Fig. 2c-e shows for the x_act values the paper derives? | [8], opened in this run (full text) | pp. 10 to 11, 25 to 27 |
| P-26 | Is F in a porous multiphase pellet quantified by a method suited to F (wavelength-dispersive spectroscopy or standards), and how does the real F content compare with the nominal one in the literature? | [7] (full text), [30] (abstract) | Fig. 2f, p. 10 |
| P-27 | Are the Bean-model Jc values quoted consistent with the plotted M-H derived curves, including peak values and ratios between samples? | [27] (metadata only; unverified judgement for the formula) | Fig. 8b, p. 23 to 24 |
| P-28 | Is the ZFC/FC evidence (two-step transition, "well defined" transition, Tcmag) read from the plotted curves with a stated criterion and, ideally, demagnetization correction? | [39], [40] (metadata only; unverified judgement) | Fig. 8a, pp. 21 to 22 |
| P-29 | Is the Arrhenius (TAFF) analysis done in the low-resistance thermally activated regime, with stated fit ranges and uncertainties? | [28] (abstracts of both Palstra papers, opened) | Fig. 7, pp. 19 to 20 |
| P-30 | Is the Hc2 and Hirr criterion used for the plotted points the one stated, and the same as in the work the slopes are compared with? | [36] (metadata only; unverified judgement) | Fig. 6c, pp. 18 to 19 |

## Part B: Reference triage

Record checks: all identifiers were looked up with `scripts/verify_citations.py` on a list of 41 DOIs found by a Crossref bibliographic search of each reference text (plus the DOI printed in [14]); the work files are in the work folder. 38 matched, 1 mismatched ([30], first author), 1 lookup failed on a rate limit ([28], then checked by hand through OpenAlex). [15] was checked by hand. No notice (correction, expression of concern, retraction) was seen on any record that returned one; Crossref update fields were examined only for the paper under review.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Singh et al., J. Alloys Compd. 1072, 188942 (2026) | comparison and benchmark source (Tc about 45 K at x = 0.30 to 0.35, Hc2 and Hirr slopes, a and V against x, x_act against nominal x); basis of the heat-treatment schedule | pp. 3, 5, 9, 11, 19, 25 to 27 | matches (the arXiv preprint 2602.07481 has the title "Complete electronic phase diagram...") | none seen | high |
| [7] Rotundu et al., PRB 80, 144517 (2009) | comparison for F dependence of Tc; theoretical basis of the F-incorporation reading | pp. 9, 11, 27 | matches | none seen | high |
| [8] Zhao et al., PRB 78, 132504 (2008) | basis for "F substitution produces lattice contraction" | pp. 9, 11, 25 | matches | none seen | high |
| [22] Marconi et al., J. Alloys Compd. 579, 355 (2013) | one of two supports for "a distinct approach is to apply pressure only during pelletization" (novelty framing) | p. 4 | matches (Bi,Pb)-2223, a different material | none seen | medium |
| [21] Dong, Xu, Ma, Natl. Sci. Rev. 11, nwae122 (2024) | the other support for the same sentence | p. 4, 23 | matches | none seen | medium |
| [28] Palstra et al. | basis of the Arrhenius (TAFF) method | pp. 8, 19, 27 | mismatch: the title belongs to Appl. Phys. Lett. 54, 763 (1989); Phys. Rev. Lett. 61, 1662 (1988) is "Thermally Activated Dissipation in Bi2.2Sr2Ca0.8Cu2O8+d" | none seen | medium |
| [38] Maki, Phys. Rev. 148, 362 (1966) | cited for porous-network current paths (p. 21) | p. 21 | matches | none seen | medium (use does not look right) |
| [27] Bean, RMP 36, 31 (1964) | basis of the Jc method | pp. 8, 23 | matches | none seen | medium |
| [36] WHH, Phys. Rev. 147, 295 (1966) | basis of the Hc2(0) formula (not used for a number) | p. 18 | matches | none seen | medium |
| [30] Mezzi et al., Surf. Interface Anal. 42, 692 (2010) | precedent for EDX on F-doped 1111 | p. 10 | mismatch in first author: the record lists Kaciulis first, with Mezzi second | none seen | medium |
| [29] Bhoi et al., Physica C 471, 258 (2011) | precedent for EDX, and for the hysteresis behaviour | pp. 10, 23 | matches | none seen | low |
| [41] Meena et al., J. Supercond. Nov. Magn. 27, 687 (2014) | comparison: Jc "comparable to previously reported values for PrFeAsO0.7F0.3 [6, 41]" | p. 24 | matches (the title is PrFeAsO0.8F0.2, not 0.7/0.3) | none seen | medium |
| [16] Azam et al., Ceram. Int. 51, 13734 (2025) | support for "a similar result ... for high pressure synthesis F-doped Sm1111" | p. 11 | matches | none seen | medium |
| [39], [40] Singh et al., SuST 26, 105020 (2013) and 27, 085010 (2014) | support for the reading of two-step ZFC transitions | pp. 21 to 22, 26 | match | none seen | low |
| [19] Singh et al., Physica C 650, 1354944 (2026) | high-pressure synthesis of PrFeAsO1-xFx (background) | pp. 3, 12 | matches | none seen | low |

### Background references

Low priority, one line: [1], [2], [3], [4], [5], [9], [10], [11], [12], [13], [14], [17], [18], [20], [23], [24], [25], [26], [31], [32], [33], [34], [35], [37], [42]. Records match except: [4] is given as 2020, Crossref gives 2021 (volume 12, article 20); [15] has an incomplete page ("p. 214", the article number is 214509); [26] page "680" appears as 6806 to 6820 in Crossref; [34] "p. 6701" appears as 67013. [14] has a DOI and matches; [33] and others matched on first author and year (title not compared where the record carried markup).

### Incomplete citations and uncited work

- No placeholder citations or citations without entries were found; all 42 in-text numbers have list entries.
- Self-citations carry much of the argument ([6], [16], [17], [19], [20], [23], [24], [32]); that is noted as a fact about the reading list and carries no judgement.
- Uncited work a reader would expect: none named with confidence beyond [7] and [8], which are cited; a WDS-based measurement is cited only through [6]'s comparison with [7].

## Reading list for Phase 4 (fixed here, extended after Phase 2)

[6], [7], [8] (high). Then, as the registry shows, [22] (sole outside support for the novelty sentence), [28] (record mismatch under the TAFF method), [38] (cited for a statement it does not seem to address), [30] (EDX precedent), [41] (Jc comparison). [21] is cited with [22]; its abstract was read and it is covered in the note on [22].
