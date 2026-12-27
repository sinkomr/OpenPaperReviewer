# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review). Techniques the paper uses: reactive IBAS growth; four-probe transport (R(T), Tc, Hc2 in field); theta-2theta XRD; cross-section SEM; fits (Hc2(T) models, VRH). Ad hoc items were written for four of them: Hc2(T) extraction and extrapolation, VRH analysis, microstructure-resistance link, and the role of the ion beam. XRD and SEM are descriptive supports and got no ad hoc items beyond P-27.

Dropped from the core cards: C-CONTROLS item 2 (randomization and blinding), which does not apply to a materials characterisation with no allocation or rater; C-EVIDENCE item 1 is kept because claim D-02 is tier 3.

| Item | Question | Source | Applies where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where and in what form? | C-AVAILABILITY | whole paper; no statement found |
| P-2 | Is the analysis code available, or is the analysis described well enough to write again? | C-AVAILABILITY | Hc2 fits (p3-4), VRH fits (p4-5), SEM width, XRD |
| P-3 | Does each reported quantity carry an uncertainty with its origin? | C-UNCERTAINTY | n, Hc2(0), xi, T0, Tc, grain width, R_s |
| P-4 | Are uncertainties carried into derived quantities (xi, T0 correlations, extrapolations)? | C-UNCERTAINTY | Eq. 4; Fig. 4b; Figs. 7, 8 |
| P-5 | Is calibration of each instrument described (thermometry, field, profilometer, XRD)? | C-UNCERTAINTY | Methods (p2) |
| P-6 | Is there a comparison in which the claimed effect should be absent, shown to be absent? | C-CONTROLS | IBAS role (p1-2); conclusions on IBAS |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS | VRH vs other laws (p4); Hc2 form (p3-4); columns explanation (p5) |
| P-8 | Is each step from raw data to plotted result described (Tc criterion, Hc2 criterion, smoothing, fit windows)? | C-PROCESSING | Figs. 1, 4, 5, 6, 7, 8 |
| P-9 | Is unprocessed data shown or available for headline results? | C-PROCESSING | Fig. 6 smoothing; Figs. 7, 8 |
| P-10 | Do the features claimed survive reasonable changes to processing parameters (fit window, smoothing, criterion)? | C-PROCESSING | T0 (Fig. 7), Hc2 (Fig. 4b) |
| P-11 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE | D-02 (decoupling) |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE | VRH, localization, decoupling |
| P-13 | Does each conclusion in the abstract and conclusion match a specific result, stated no more strongly than it? | C-EVIDENCE | Abstract; Conclusion (p5-6) |
| P-14 | Does any value lie beyond an established limit or far beyond others' values, and is it accounted for? | C-EVIDENCE | Tc (3 K vs about 10 K for stoichiometric ZrN), resistivity, T0, Hc2 vs Pauli limit |
| P-15 | Does each quantity have the same value and units everywhere it appears? | C-CONSISTENCY | Table I vs text (power, temperature); fit windows; T0 range; R range |
| P-16 | Can derived numbers be recomputed from given values? | C-CONSISTENCY | xi from Hc2; R^2; T0 |
| P-17 | Does each figure show what the text says it shows? | C-CONSISTENCY | Figs. 1 (3 sccm), 2, 4a-b, 5, 6, 7, 8 |
| P-18 | Where figures are presented as separate measurements, do they show different data? | C-CONSISTENCY | Fig. 1 4 vs 6 sccm; Figs. 7 vs 8 |
| P-19 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS | Figs. 3d, 7, 8 |
| P-20 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | C-STATISTICS | R^2 comparisons; Tc-T0 "no dependence" |
| P-21 | Were the analysis choices (which films shown, fit windows) fixed in advance or disclosed? | C-STATISTICS | Fig. 7 vs 8 populations; Fig. 5 sample choice |
| P-22 | Is scatter what the measurement should give? | C-STATISTICS | Fig. 7 (factor 5 at fixed R), Fig. 8, Fig. 1 4 vs 6 sccm overlap |
| P-23 | Is the Hc2 criterion (fraction of normal-state R, normal-state R used) stated and identical for the transition curves and the Hc2(T) points? Benchmark: Werthamer, Helfand, Hohenberg 1966 (ref 26), record verified in this run; content not opened, so unverified judgement | ad hoc | Fig. 4a-b |
| P-24 | Does the extrapolation to T = 0 rest on data covering T/Tc well below the lowest measured value, and is the paramagnetic (Pauli) limit mu0 H_P = 1.84 Tc checked? Benchmark: Clogston 1962 (doi:10.1103/PhysRevLett.9.266), record verified; content not opened, so unverified judgement | ad hoc | Fig. 4b; Hc2(0), xi |
| P-25 | Is the VRH analysis self-consistent: T0 much larger than the fit temperatures, hopping distance larger than the localization length, and alternatives (ES, granular T^-1/2, weak localization/interaction corrections) discriminated quantitatively over more than a decade in T? Benchmarks: Lee and Ramakrishnan 1985 (doi:10.1103/RevModPhys.57.287), record verified, content not opened, unverified judgement; Beloborodov et al. 2007 review, arXiv:cond-mat/0603522 opened in this run | ad hoc | Figs. 5, 6, 7 |
| P-26 | Is the resistance change across a set of films compatible with the microstructural change claimed to cause it (grain-boundary scattering)? Benchmark: Mayadas and Shatzkes 1970 (doi:10.1103/PhysRevB.1.1382), record verified, content not opened, unverified judgement | ad hoc | Fig. 3d |
| P-27 | Is a non-IBAS reference film shown, so that an effect or texture can be attributed to the ion beam? Benchmark: ref 4 (Draher et al. 2023), which compares IBAS with conventional sputtering; arXiv:2210.15065v3 opened in this run | ad hoc | Intro (p1); title; Conclusion |
| P-28 | Is composition (N/Zr ratio, oxygen) measured, since Tc and resistivity of ZrNx depend on it? Benchmark: ref 29 (Chen et al.), arXiv:2201.04340v2 opened in this run | ad hoc | Whole paper |

## Part B: Reference triage

Record checks come from `scripts/verify_citations.py` run once on a list of the 34 references with a DOI, plus Crossref searches done by hand. Result: 33 matches, 1 lookup failure (ref 14, HTTP 429 from Crossref; the record was found by a hand search: Ching, Xu, Ouyang, Phys. Rev. B 66, 235106, 2002). One record carries a notice: ref 23.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Potjan et al., APL 123, 172602 (2023) | comparison / benchmark for xi = 7 nm | p4 ("in agreement with the 7 nm reported for reactively sputtered ZrN") | matches | none found | high |
| 24 Bardeen, Cooper, Schrieffer 1957; 25 Gorter, Casimir 1934 | theoretical basis of Eq. 1 ("BCS/Gorter-Casimir interpolation") and of the "BCS" curve in the abstract claim | p3 | both match | none found | high |
| 26 Werthamer, Helfand, Hohenberg (III) 1966; 27 Helfand, Werthamer (II) 1966 | theoretical basis of Eq. 2 (WHH) | p3-4 | both match (title absent from reference text, so title not compared) | none found | high |
| 4 Draher et al. 2023; 18 Polakovic et al. 2018 | basis of the method (IBAS); support for "IBAS increases Tc and enhances texture" | p1, p2 | match | none found | medium |
| 19, 20 Liang and Dai 2023; 21 Patsalas, Logothetidis 2001; 22 Pilloud et al. 2003 | one of several supports for "consistent with established reports of disorder-driven transport evolution in nitride films" | p2-3 | 19 matches; 20 is the same paper as 19 (duplicate entry); 21 matches; 22 repeats ref 1 | none found | medium |
| 23 Anders, Thin Solid Films 518, 4087 | basis of the zone assignments (zones T, 2, 3) | p3 | matches (text says "2009", record is 2010; online 2009) | an erratum/corrigendum is attached to the record: doi:10.1016/j.tsf.2024.140574 (Nov 2024); its content was not read | medium |
| 28 May et al. 2024; 29 Chen et al. 2023 | support for "lower deposition temperatures lead to more insulating behavior" | p5 | both match | none found | medium |
| 1-3, 5-7, 9-17 | background (applications, IBAS history) | p1 | all match (ref 14 by hand search); ref 22 repeats ref 1 | none found | low |
| 30-36 | not cited in the text | none | all match | none found | low |

Incomplete or placeholder citations in the text:
- References 30 to 36 are in the list but are never cited in the text (checked by searching the text for citation numbers).
- Reference 20 duplicates reference 19; reference 22 duplicates reference 1 (same authors, title, journal, pages).
- Text cites "Anders, 2009" for reference 23, which is dated 2010.
- The WHH reference 26 is Phys. Rev. 147, 295 (paper III, with spin and spin-orbit effects); Eq. 2 is the orbital-only form, the WHH result for zero spin-orbit and zero Maki parameter. Whether the equation is attributable to paper II or III could not be checked because neither could be opened.

Relevant work the paper does not cite, naming a specific source and why a reader would expect it:
- Draher et al. (ref 4) and Polakovic et al. (ref 18) compare IBAS with conventional reactive sputtering for TiN and NbN; the ZrN paper shows no such comparison although it credits IBAS with its tunability. Cited already, but its comparison method is not carried over.
- Kou et al. 2026 (ref 32) and Haberkorn et al. 2022 (ref 33) concern conduction mechanisms in ZrNx films; they are in the list but not cited in the text, so the paper does not say what they found. Not opened.
- Beloborodov et al. 2007, "Granular electronic systems" (doi:10.1103/RevModPhys.79.469, arXiv:cond-mat/0603522): the paper's own picture (superconducting columns separated by resistive boundaries) is the granular-film picture, for which a stretched-exponential law with exponent 1/2 and the dependence of Tc on intergranular coupling are standard; a reader would expect the VRH conclusion to be tested against it. Opened (arXiv version) in this run.
