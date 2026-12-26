# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline claims: (i) side-wall video with thresholded interface extraction; (ii) frame-difference mapping of static and mobile zones; (iii) barycentre and volume reconstruction from one meridional profile; (iv) aspect-ratio scaling analysis; (v) comparison with field landslide compilations. Ad hoc items were written for all five.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and supplementary material behind the figures available? | C-AVAILABILITY | p. 27 |
| P-2 | Is the MATLAB analysis described well enough to repeat? | C-AVAILABILITY | §2, §4.1 |
| P-3 | Do values and sample lists agree between abstract, text, tables, figures and conclusion? | C-CONSISTENCY | whole paper |
| P-4 | Can quoted derived numbers be recomputed from the paper's inputs? | C-CONSISTENCY | §3.3, §4, §5 |
| P-5 | Do figures show what the text and captions say, including model curves? | C-CONSISTENCY | Figs. 3, 5–11 |
| P-6 | Is there a comparison in which the claimed effect should be absent or different (other grains, base, geometry)? | C-CONTROLS | §2–3 |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS | §2–4 |
| P-8 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | §3.2, §4.3, §4.4, §5 |
| P-9 | Is evidence in proportion to each claim, with independent lines of evidence? | C-EVIDENCE | headline claims |
| P-10 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, §6 |
| P-11 | Does any value lie beyond an established limit without comment? | C-EVIDENCE | Figs. 8, 9 |
| P-12 | Is each processing step (threshold, morphology, fit window) described with parameters? | C-PROCESSING | §2, §3.2, §4.4 |
| P-13 | Are raw data shown or available beside processed results? | C-PROCESSING | Figs. 2, 4 |
| P-14 | Do results survive reasonable processing choices? | C-PROCESSING | §3.2, §4.1 |
| P-15 | Is the number of independent runs and repeats stated? | C-STATISTICS | §2, p. 6 |
| P-16 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | §3–5 |
| P-17 | Are exclusions and representative choices disclosed? | C-STATISTICS | §3.1, §5 |
| P-18 | Is the scatter consistent with the quoted error bars? | C-STATISTICS | Figs. 7, 8 |
| P-19 | Does each quantity carry an uncertainty whose origin is stated? | C-UNCERTAINTY | Figs. 3–11 |
| P-20 | Are uncertainties and model assumptions propagated into derived quantities? | C-UNCERTAINTY | §4 |
| P-21 | Is the image scale calibration and perspective correction described? | C-UNCERTAINTY | §2 |
| P-22 | Is what one side wall shows checked to represent the interior and other azimuths? | ad hoc; benchmark: Sarlin et al. 2021, doi:10.1103/PhysRevE.104.064904 (side-wall influence checked by channel width) | §2 |
| P-23 | Is finite size (R0/d) separated from aspect ratio in the trends? | ad hoc; benchmark: Man et al. 2021, doi:10.1029/2021GL096054 | §3.1, §4 |
| P-24 | Is the static-zone boundary extracted from the motion map itself and compared with the geometric construction? | ad hoc; unverified judgement | §3.2 |
| P-25 | Are cone angle and scaling prefactors compared with earlier axisymmetric measurements? | ad hoc; benchmark: Lube et al. 2004, doi:10.1017/S0022112004009036 | §3 |
| P-26 | Are field comparisons dimensionally meaningful (not driven by shared mass or size factors)? | ad hoc; unverified judgement | §5 |

No core-card items were dropped as inapplicable. There were no user concerns.

## Part B: Reference triage

Record checks were run with `verify_citations.py` (Crossref). No correction or retraction notice was reported on any checked record.

| Reference | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| Lajeunesse et al. 2004 | data overlaid in Fig. 3; core observation; plateau; model (3.13) | pp. 2, 6, 8, 11 | matches | high |
| Lube et al. 2004 | core observation; height scaling; plateau value | pp. 2–3, 8, 11 | matches | high |
| Legros 2002 | sole source of all field data | §5 | matches | high |
| Dade & Huppert 1998 | area–energy exponent benchmark; H/L definition | pp. 23, 25 | DOI 10.1130/0091-7613(1998)026<0803:LRR>2.3.CO;2 confirmed by Crossref title search (the script truncated the DOI) | high |
| Sarlin et al. 2021a | angle of repose; gate criterion | p. 4 | matches | medium |
| Fischer et al. 2008 | explains θ1 below θr | p. 12 | matches | medium |
| Lajeunesse et al. 2006 | Mars analogy | §5 | matches | medium |
| Cerbus et al. 2024 | precedent for field comparison | §5 | matches | medium |
| Staron & Hinch 2005 | regime III; static core; dissipation; exiting mass | pp. 2, 8, 17, 20 | matches | medium |
| Man et al. 2021b | finite-size effects | p. 8 | matches | medium |
| Man et al. 2021a | core observation | pp. 3, 11 | DOI is 10.1007/s10035-021-01112-7 (first DOI tried by the review was wrong); title confirmed | low |
| Lajeunesse et al. 2005 | wall effects; planar scaling | pp. 2, 4 | matches | low |

Background, low priority. Checked and matching: Balmforth & Kerswell 2005; Cabrera 2025; Hungr et al. 2014; Iverson 2015; Lacaze & Kerswell 2009; Lagrée et al. 2011; Lube et al. 2007; Staron & Lajeunesse 2009; Thompson & Huppert 2007; Warnett et al. 2014. Not checked (no identifier in the paper and no lookup made): Andreotti 2013; Boudet 2007; Bougouin 2019; Cabrera & Estrada 2021; Chen 2026; Delannay 2017; Doyle 2007; Heim 1932; Iverson 2010; Lacaze 2008; Lai 2023; Larrieu 2006; Li 2024; Lied & Bakkehøi 1980; Lucas 2011, 2014; Man 2022; Morse 2014; Ng 2026; Polanía 2024; Rondon 2011; Sarlin 2021b, 2022; Sharma 2024; Staron & Hinch 2007; Suzuki 2008; Taylor-Noonan 2021; Topin 2012; Valette 2019.

**Placeholder or incomplete citations:** none found in the text. A stray "[!b]" typesetting token appears beside Fig. 10.

**Relevant work not cited:** none identified beyond a point about a cited work: Lube et al. 2004 report a central undisturbed cone of about 59°, which the paper does not mention (see claim C-04).
