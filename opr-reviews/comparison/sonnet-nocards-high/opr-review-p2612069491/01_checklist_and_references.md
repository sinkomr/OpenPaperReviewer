# Phase 1: Checklist and reference triage

## Part A: Checklist

Technique and claim cards: no technique cards installed (ablation). Mode is standard, so there are no user concerns. All 7 core cards were used; no item was dropped (items about randomization and blinding, and about stopping rules, are kept and answered as "not applicable" or as a note where they plainly do not fit this kind of experiment).

Techniques used in the paper (all without a card): pulsed laser deposition of YBCO films; XRD and cross-sectional STEM; four-probe resistive transport in a PPMS; illumination of the sample with visible lasers during transport (photoresponse); magnetotransport at 9 T with dR/dT analysis; I-V curves through the transition.

### Core card items

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; data statement p. 12 |
| P-2 | Is the analysis described precisely enough to redo (Tc extraction, Rn, dR/dT)? | C-AVAILABILITY 2 | Fig. 1g, 2d, 2g, 3c, 4 |
| P-3 | Does each reported quantity (Tc, Rn, c-axis length, thickness, power density) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | all quantities |
| P-4 | Are uncertainties carried into derived quantities (Tc differences, Rn trends, penetration fraction)? | C-UNCERTAINTY 2 | Fig. 2c-d, 2f-g, 3c-d |
| P-5 | Is calibration of each instrument described (laser power density, thermometry, field, current)? | C-UNCERTAINTY 3 | Fig. S2, S5 (not supplied), temperature axis |
| P-6 | Is there a control in which the claimed effect should be absent and is absent (dark runs, off-state, dark 9 T)? | C-CONTROLS 1 | Figs. 2-5 |
| P-7 | Were ordering, randomization, blinding or a pre-fixed analysis used or stated (here: sequence and direction of power steps, thermal cycling)? | C-CONTROLS 2 | power series, Figs. 2e-g, 3b-c |
| P-8 | For each headline interpretation, is each ordinary alternative (sample heating, thermometry offset, measurement history, current heating, intrinsic field-induced broadening) tested by measurement? | C-CONTROLS 3 | double-dome, Dome I and II mechanisms |
| P-9 | Is every step from raw data to plotted Tc/Rn/dR/dT described (tangent constructions, smoothing before differentiating)? | C-PROCESSING 1 | Fig. 1g, 2d, 2g, 3c, 4 |
| P-10 | Is the unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Fig. 2e, 3b raw R-T are shown; digital data not available |
| P-11 | Do the features (Dome I, Dome II, two bumps) survive reasonable changes in processing (Tc definition, differentiation window)? | C-PROCESSING 3 | Fig. 2g, 3c, 4 |
| P-12 | Is the evidence for each tier-3 claim stronger than for a routine result? | C-EVIDENCE 1 | H1, H2, H3, H5 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | double-dome; mechanism |
| P-14 | Does each conclusion in the abstract and summary trace to a result, no stronger than it? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Does any value lie beyond an established limit (Tc above 92 K; implausible Rn, penetration depth)? | C-EVIDENCE 4 | Tc values, Rn values |
| P-16 | Does each quantity have the same value wherever it appears (dark Tc, Rn, thickness, powers)? | C-CONSISTENCY 1 | Figs. 1g, 2d, 2g, 3c, 3d, 4; text |
| P-17 | Can quoted numbers be recomputed (photon energies, spot area, penetration fraction)? | C-CONSISTENCY 2 | pp. 6, 9, 10 |
| P-18 | Does each figure show what the text says (values read from plots versus quoted values; panel labels)? | C-CONSISTENCY 3 | Figs. 1e, 2g, 3c, 4, 5 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2b/2e, 3b/2e, 4a/2e |
| P-20 | Is the number of independent samples stated and what counts as one? | C-STATISTICS 1 | one film per thickness |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only on visual features? | C-STATISTICS 2 | Dome I (about 1 K), wavelength series (about 0.3 K) |
| P-22 | Are choices that affect results disclosed (which runs shown, which powers omitted, exclusions)? | C-STATISTICS 3 | omission of the 833 mW/cm2 point from Fig. 2g and Fig. 5 |
| P-23 | Is the scatter consistent with the measurement (smooth curves, no error bars, drawn curve in Fig. 5)? | C-STATISTICS 4 | Fig. 2d, 2g, 3c, 5 |

### Ad hoc items (no technique card; at most five each, only for techniques that matter to the headline)

| Id | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Laser-illuminated transport: is the film temperature under illumination established independently of the cryostat thermometer, and is the absorbed power estimated (spot 5.9 mm radius, up to 833 mW/cm2)? A resistive transition under light is also a bolometric sensor. | ad hoc | Bozbey et al., Supercond. Sci. Technol. 16, 1554 (2003), opened at abstract level (YBCO transition-edge bolometers); remaining benchmark is standard practice, unverified judgement | Figs. 2-5; H1, H3 |
| P-25 | Photoresponse of YBCO: is the effect shown to be reversible and independent of measurement history (power sequence, thermal cycling, dwell time), given persistent photoconductivity in YBCO? | ad hoc | Markowitsch et al., Supercond. Sci. Technol. 22, 034011 (2009) (ref 11), abstract | power series; Dome I and II |
| P-26 | Is dark reproducibility across cooldowns and contact configurations stated, and is the light-induced change compared with it (same contacts, same cooldown)? | ad hoc | JCGM 100:2008 (repeatability), not opened: unverified judgement | wavelength series; Dome I |
| P-27 | Magnetotransport: is a dark control at the same field and orientation shown, so the field effect can be separated from the light effect, and is the orientation stated? | ad hoc | Koch et al., Phys. Rev. Lett. 63, 1511 (1989), abstract (field-induced R(T) structure and vortex-glass transitions in dark epitaxial YBCO films) | Fig. 4; H8 |
| P-28 | Film characterization: is the doping state established from more than the linearity of R(T) (Tc, c-axis length, oxygen content), and is it consistent with the claims about oxygen optimization? | ad hoc | Hussey, J. Phys.: Condens. Matter 20, 123201 (2008) (ref 15), abstract does not address the criterion: unverified judgement | A-05; Dome I mechanism |

## Part B: Reference triage

All 23 references were looked up in Crossref with `scripts/verify_citations.py` (by DOI found by title search; the paper lists no DOIs). Result: 23 of 23 records match first author, year and venue (several "title not found" lines are caused by MathML in the record titles, checked by hand). No correction, expression of concern or retraction was reported by the script, and OpenAlex flags none of them as retracted. Reference 14 and 6 were found by their standard APS DOI and the record checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 7 Hartman, Phys. Rev. Mater. 3 (2019) | source of numbers (vacancy formation energies 1.35-1.91 eV; apical vacancies) and basis of the 900 nm argument | p. 2; p. 10 | matches | none found | high |
| 9 Markowitsch et al., Physica C 405, 173 (2004) | sole support offered for "previous work" confirming Dome I | pp. 2, 10 | matches | none found | high |
| 14 Tolpygo, Phys. Rev. B 53, 12462 (1996) | cited for phonon modes and for vacancy formation in the visible range | pp. 2, 11 | matches | none found | high |
| 20 Yang et al., Sci. Rep. 5, 11504 (2015) | sole support for "low concentration of oxygen defects" | p. 7 | matches | none found | high |
| 21 Li et al., J. Appl. Phys. 80, 2929 (1996) | source of the 70-80 nm penetration depth; basis of the Fig. 4 argument | p. 9 | matches | none found | high |
| 22 Kadin et al., Phys. Rev. Lett. 65, 3193 (1990) | theoretical basis of photon-induced vortex-antivortex pairs for the Fig. 4 argument | pp. 9, 10 | matches | none found | high |
| 23 Walko et al., Supercond. Sci. Technol. 7, 246 (1994) | experimental basis of the same | pp. 9, 10 | matches | none found | high |
| 19 Stockhausen et al., Supercond. Sci. Technol. 25, 035012 (2012) | support for hot-spot behavior in I-V curves | p. 7 | matches | none found | medium |
| 18 Il'in et al., Phys. Status Solidi C 2, 1680 (2005) | support for hot-spot behavior in I-V curves | p. 7 | matches | none found | medium |
| 11 Markowitsch et al., Supercond. Sci. Technol. 22, 034011 (2009) | one of several supports for light-activated oxygen migration | p. 2 | matches | none found | medium |
| 3 Cava et al., Physica C 156, 523 (1988) | source of the delta-Tc relationship (optimum at 0.07, no superconductivity above 0.55) | p. 2; p. 10 | matches | none found | medium |

Low priority, background, no record problems, not read beyond the record: 1, 2 (device motivation); 4, 5 (oxygen dependence of Jc and pinning); 6, 8 (vacancy sites and ordering); 10 (photoinduced superconductivity mechanism, abstract read: supports an oxygen-vacancy defect model); 12, 13 (optically induced transient coherent transport in underdoped YBCO; not the optimally doped regime); 15, 16 (T* determination); 17 (weak links).

Incomplete or placeholder citations in the text: none found. Minor form issues: the text cites "Figs. 4(a) and S6" although S6 is listed as the I-V classification figure; Fig. S7 is listed but never cited in the text.

Relevant work the paper does not cite: Bozbey et al., Supercond. Sci. Technol. 16, 1554 (2003), "Effects of the superconductivity transition on the response of YBCO edge transition bolometers" (abstract opened): a reader would expect a discussion of the bolometric (heating) response of YBCO films biased in their transition region when interpreting Tc shifts under CW light. Koch et al., Phys. Rev. Lett. 63, 1511 (1989) (abstract opened): dark epitaxial YBCO films in strong fields already show field-induced transition structure, relevant to the 9 T "two bumps". Both go through Phase 7 verification.

Reading list for Phase 4 (high priority): refs 7, 9, 14, 20, 21, 22, 23. Added for the verdicts that rest on them (medium priority, abstracts only, to be done): 11, 18, 19.
