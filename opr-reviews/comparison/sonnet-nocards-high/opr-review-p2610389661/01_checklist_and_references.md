# Phase 1: Checklist and reference triage

## Part A: Checklist

Cards selected: all seven core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Technique and claim cards: no technique cards installed (ablation). Dropped card items: none (P-7 is kept but is expected to be answered "not applicable" for the instrument measurements and relevant only to analysis choices).

Techniques used in the paper, all of which count as techniques with no card: (a) single-crystal synchrotron x-ray diffraction in a diamond-anvil cell at 15 K; (b) powder neutron diffraction in a Paris-Edinburgh press at 10-20 K with Rietveld magnetic refinement; (c) Fe Kbeta x-ray emission spectroscopy (IAD analysis) in a DAC at 300 K; (d) four-probe DC resistivity in a DAC; (e) pressure determination (ruby, Au, Pb markers) and pressure media. No user concerns (standard review).

### Items from the core cards

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement; XES and transport data only "on reasonable request" |
| P-2 | Is the analysis described well enough to repeat (or code available)? | C-AVAILABILITY 2 | Rietveld magnetic refinement, IAD analysis, quadratic fits |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Ordered moment, S/S0, Tc, pressures, A coefficient |
| P-4 | Are uncertainties carried into derived quantities (pressure, moment, SC range)? | C-UNCERTAINTY 2 | 6.5 +/- 1 to 9.0 +/- 0.8 GPa; moments from one peak |
| P-5 | Is the calibration of each instrument and gauge described? | C-UNCERTAINTY 3 | Ruby gauge, Pb EOS, Au EOS, XES energy scale and IAD reference |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | FeS2 reference in XES; low-pressure and high-pressure endpoints in neutron/transport |
| P-7 | Were steps taken against expectation (fixed analysis plan, blinding)? | C-CONTROLS 2 | Choice of magnetic model, fit window, "onset" definition |
| P-8 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | Orbital selectivity versus covalency, spin-state crossover, phase separation, pressure gradients |
| P-9 | Is every processing step between raw data and plotted result described? | C-PROCESSING 1 | Neutron background subtraction and rescaling; XES normalisation and IAD window; Tc definition |
| P-10 | Is unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Raw neutron (ILL DOIs), raw XES, raw resistivity |
| P-11 | Do the features survive reasonable changes to processing choices? | C-PROCESSING 3 | IAD window 7050-7060 eV, S0 choice, magnetic refinement window 2theta <= 35 deg |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Coexistence of SC and long-range order |
| P-13 | Do independent lines of evidence support each headline claim? | C-EVIDENCE 2 | Coexistence (neutron plus transport only, in separate cells); local moment (XES only) |
| P-14 | Does each conclusion in the abstract/final section match a specific result? | C-EVIDENCE 3 | Abstract sentences 5-7, Discussion conclusion |
| P-15 | Does any value lie beyond established limits or far beyond others' values? | C-EVIDENCE 4 | SC at 7.5-8.2 GPa with Tc 22 K versus refs 9, 11; absence of SC at 9.8 and 12 GPa |
| P-16 | Does each quantity have the same value everywhere? | C-CONSISTENCY 1 | Temperatures (Fig. 2 caption versus SI), ambient moment 1.3-1.5, Tc, pressure values |
| P-17 | Can quoted derived numbers be recomputed? | C-CONSISTENCY 2 | Table S1 volumes, SC range midpoints, A coefficients, percentages from Fig. 3b |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2 intensities, Fig. 3b dual axis, Fig. 4b "onset", Fig. S3 fits |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2 patterns, Fig. 3a spectra, Fig. 4 curves |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | One transport sample per pressure? one DAC? four neutron pressures |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | "Nearly constant" moment, "decoupling", SC "onset" |
| P-22 | Are choices affecting the result fixed in advance or disclosed? | C-STATISTICS 3 | Pressure points chosen, exclusions, Fermi-liquid fit range 2-40 K |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS 4 | S/S0 scatter in Fig. 3b; neutron counting noise in Fig. 2 |

### Ad hoc items (technique with no card; each names a benchmark, verified in Phase 7)

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-24 | Is superconductivity identified by the criteria used for this compound: zero resistance, field and current dependence of the transition, susceptibility? | ad hoc (resistivity under pressure) | Takahashi et al. 2015 (C-001), which used field shift, current dependence, zero resistance and ac susceptibility; Yamauchi et al. 2015 (C-002), dc resistivity plus ac susceptibility |
| P-25 | Is pressure determined with a scale valid for the temperature, range and medium, with uncertainty and gradients stated, and are pressures comparable between experiments? | ad hoc (high-pressure practice) | Shen et al. 2020 ruby scale (C-014); Strassle et al. 2014 Pb EOS (C-013); Klotz et al. 2009 hydrostatic limits (C-012) |
| P-26 | Is the XES-derived spin quantity put on an absolute scale and are covalency and spin-state alternatives addressed? | ad hoc (XES) | Vanko et al. 2006 (C-010); Lafuerza et al. 2020 (C-009) |
| P-27 | Is the ordered moment under pressure based on more than one magnetic reflection, with temperature dependence and consistency between instruments? | ad hoc (neutron diffraction under pressure) | Chi et al. 2016 (C-003) and Zheng et al. 2018 (C-004), who followed several magnetic reflections against temperature at each pressure |
| P-28 | Is coexistence shown in the same sample/volume, with the volume fractions of each phase, and is phase separation tested? | ad hoc (coexistence claims) | Materne et al. 2019 (C-006), who report a phase-separated state (about 72% paramagnetic, 28% magnetic) in one measurement near the transition; Takahashi et al. 2015 (C-001), ac shielding fraction about 64% |

All benchmarks above were opened in this run (access levels in `citations.json`); none is an unverified judgement.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on all 41 references that have a DOI (output kept in the work folder) and by hand from Crossref/OpenAlex for the others. Notices: the Crossref record of ref 11 (Yamauchi) has an erratum (PRL 116, 159901, 2016) and that of ref 10 (Ying) has a Publisher's Note (PRB 96, 159903); ref 26 (Rueff 1999) has an erratum (PRL 83, 3343). None of these notices was opened (C-025), so what they correct is unknown.

### References that a claim, number, method or argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 9 Takahashi 2015 | One of several supports (BaFe2S3 background, SC discovery); source of "Tc ~ 24 K"; basis of "metallization reported" comparison | Intro (p.1-2); Results p.2-3 | matches | none found | high |
| 11 Yamauchi 2015 | Comparison/benchmark for SC onset pressure and Tc (the paper cites it only in the "similar behaviour" sentence via ref 9/10) | Intro p.1; Results p.3 (refs 9, 10); Methods (9, 11) | matches | erratum exists (not opened) | high |
| 16 Caron 2012 | Sole support for ambient TN and "1.3-1.5 mu_B per Fe"; also for self-flux method | Intro p.1; Methods | mismatch: the cited title ("Magnetic order in the iron-based spin-ladder compound BaFe2S3") belongs to no record found; the cited volume/page PRB 85, 180405(R) resolves to "Orbital-selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3" | none found | high |
| 22 Zheng 2022 | Comparison with BaFe2Se3 (number 2.8 mu_B, "RIXS and neutron" statement) | Intro p.2; Discussion p.6 | matches | none found | high |
| 24 Chi 2016 | Basis of the "coincidence with the 1 GPa anomaly" and of "previous studies limited to low pressure"; supports reinforcement of magnetic correlations | Results p.2; Discussion p.6 | matches | none found | high |
| 20 Craco and Leoni 2018 | Theoretical basis ("Multiorbital Hubbard and DMRG calculations ... stripe magnetism coexists with partially itinerant carriers") | Intro p.2 | matches (title not in the reference text compared) | none found | medium |
| 17-19, 21 | Theoretical basis/supporting spectroscopy for proximity to OSMP | Intro p.1-2 | 17, 19, 21 match; 18 (Nambu, PRB 92, 054520) not found in Crossref or OpenAlex | none found | medium (18: not found) |
| 32 Craco and Leoni 2020 | Theoretical basis for "itinerant electrons ... in agreement with calculations on BaFe2Se3" | Discussion p.5 | matches | none found | medium |
| 28 Vanko 2006, 29 Lafuerza 2020, 26 Rueff 1999, 27 Rueff 2001, 25 Peng 1994 | Basis of the XES method (Kbeta' and IAD as local-spin measure); 29 also the authors' stated caveat on covalency | Results p.3; Methods p.7; Discussion p.6 | 26-29 match; 25 matches by Crossref query (no DOI given) | 26 erratum exists (not opened) | medium (28, 29), low (25-27) |
| 40 Strassle 2014 | Basis of the neutron pressure scale (Pb EOS) | Methods p.6 | matches | none found | medium |
| 39 Shen 2020 | Basis of the ruby pressure scale | Methods p.6 | matches | none found | low |
| 44 Klotz 2009 | Justification that Daphne 7373 "maintains a quasi-hydrostatic environment well into the GPa range" | Methods p.7 | matches the record; the abstract lists Daphne 7474, not 7373 | none found | medium |
| 33-36 | Alternatives (phase separation, magnetic quantum criticality) the paper says are not needed | Discussion p.6 | all match | none found | low |
| 23 Oubaid 2026 | Basis of sample characterisation ("composition verified ... 23") and of the Pb21m low-temperature ground state | Results p.2; Methods p.6 | matches Crossref (record lists no authors); the paper was not opened | none found | medium (cannot be opened in this run; reading list: not read) |
| 30, 31 | Analogy to organic Mott insulators | Results p.3 | match | none found | low |

### Background references (low priority, record checked)

Refs 1-8, 10, 12-15, 21, 33-38, 43: background or context. All records match as cited. Ref 10 (Ying 2017) carries a Publisher's Note (not opened). Refs 41 (Rodriguez-Carvajal 1993, matches by Crossref query) and 42 (GALAXIES beamline paper; the registry returned a rate-limit error twice, not checked) are method references with no claim leaning on them. Ref 37 and 38 match.

### Incomplete or placeholder citations in the text

- Ref 16 title/record mismatch (above) and ref 18 not found.
- The SI cites "Scientific Reports article" while the arXiv listing gives no journal reference; no placeholder such as "[ref]" was found.
- Data and "Fermi-liquid fits are shown in the Supplementary Information" are present.

### Relevant work the paper does not cite

- Materne et al., "Bandwidth controlled insulator-metal transition in BaFe2S3: A Mossbauer study under pressure", Phys. Rev. B 99, 020505 (2019) (C-006). A local-magnetic-probe study of BaFe2S3 up to 9.9 GPa that finds the ordered hyperfine field reduced by about 20% between 1.4 and 9.1 GPa and magnetic order absent at 9.9 GPa. A reader would expect it because the paper says previous magnetic studies "were limited to low pressure" and because it addresses the same pressure range and an independent measure of the ordered moment.
- Zheng et al., Phys. Rev. B 98, 180402 (2018) (C-004). It appears only in the SI reference list (ref [6]) and is not discussed in the main text, although it finds no jump in the ordered moment near 1 GPa, which bears on the paper's "coincidence" argument.
- Sun et al., Phys. Rev. B 101, 205129 (2020) (C-008). Reports that high-quality BaFe2S3 samples did not become superconducting under pressure, a finding about sample dependence that bears on a one-sample SC onset claim.
- Ying et al., Phys. Rev. B 95, 241109 (2017) (C-020), cited in the paper only for transport; it also contains Fe Kbeta XES under pressure on BaFe2Se3 (local moment decreasing continuously) and so is the closest prior use of the same XES approach in this compound family.

### Reading list for Phase 4 (high priority, plus main outside support for headline claims)

Refs 9, 11, 16, 22, 24 (high). Added because a Major verdict rests on them or they are the main outside support for a headline claim: 29 and 28 (XES method and covalency caveat, in one file each), 20 (cited for the DMRG claim), 44 and 40 (pressure media and Pb scale, one file each), 18 (record check only: not found). The uncited works C-004, C-006, C-008 are read in Phase 3/4 as literature checks (files ref_S6.md, ref_N1.md and ref_N2.md).
