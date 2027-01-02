# Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: (1) liquid-phase TEM video imaging, (2) contour-based flicker spectroscopy, (3) power-law size scaling of fitted parameters. Ad hoc items were written for (1) and (2).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are particle-level data and videos available? | C-AVAILABILITY | p.22 |
| P-2 | Is the analysis code or enough detail given to repeat it? | C-AVAILABILITY | p.4, S1–S3 |
| P-3 | Do samples, values and units agree everywhere? | C-CONSISTENCY | throughout |
| P-4 | Do recomputed numbers agree with the quoted ones? | C-CONSISTENCY | abstract, p.3–14 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–7, S1–S5 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 4–7 |
| P-7 | Is there a comparison in which fluctuations should vanish (rigid particle, noise-only, dose series)? | C-CONTROLS | p.4–6 |
| P-8 | Was selection of particles protected against expectation? | C-CONTROLS | Figs. 4–7 |
| P-9 | Are beam, noise, confinement and processing alternatives tested by measurement? | C-CONTROLS | p.3–6 |
| P-10 | Is evidence in proportion to the tier-3 claims? | C-EVIDENCE | abstract, discussion |
| P-11 | Is there an independent second measurement? | C-EVIDENCE | p.5–6, 15 |
| P-12 | Do conclusions match results in scope? | C-EVIDENCE | abstract, discussion |
| P-13 | Do any values exceed established limits without comment? | C-EVIDENCE | Figs. 2D, 6 |
| P-14 | Is every processing step described with parameters? | C-PROCESSING | p.4, p.16, S1–S3 |
| P-15 | Are raw data shown beside processed results? | C-PROCESSING | Figs. 1–4, S1 |
| P-16 | Do results survive changes of blur, threshold and fit window? | C-PROCESSING | p.4, S1–S3 |
| P-17 | Are numbers of independent particles and preparations stated? | C-STATISTICS | Figs. 2–7 |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS | Figs. 4–7 |
| P-19 | Are exclusion and selection rules disclosed? | C-STATISTICS | p.16, Figs. 5–7 |
| P-20 | Is the scatter consistent with the quoted error bars? | C-STATISTICS | Figs. 2, 5, 6 |
| P-21 | Is an uncertainty stated for each quantity, with its origin? | C-UNCERTAINTY | Figs. 2–7 |
| P-22 | Are uncertainties propagated, including model and threshold choices? | C-UNCERTAINTY | p.11 |
| P-23 | Are pixel size, resolution and contour-detection noise calibrated? | C-UNCERTAINTY | p.16, S1 |
| P-24 | Is the fitted expression the one for a 1D contour of a closed surface (not the 2D height spectrum), with correct units? | ad hoc (flicker); benchmark: Faizi et al. 2020, doi:10.1039/d0sm00943a | p.17, S2–S3 |
| P-25 | Is the effect of imaging geometry (focal section versus projection) on the spectrum modelled? | ad hoc (flicker); benchmark: Rautu et al. 2017, doi:10.1039/c7sm00108h | p.3, p.17 |
| P-26 | Is the frame exposure short compared with mode relaxation times, or is the averaging corrected? | ad hoc (flicker); benchmark: relaxation law quoted on p.17, Eq. of Faizi et al. 2024, doi:10.1073/pnas.2413557121 | p.4, p.17 |
| P-27 | Is the spatial resolution at the stated dose per frame measured, not assumed? | ad hoc (LTEM); benchmark: Keskin and de Jonge 2018, doi:10.1021/acs.nanolett.8b02490 (abstract) | p.3, p.17, Table S1 |
| P-28 | Is the liquid thickness at the imaged places measured and consistent with the method's stated requirement? | ad hoc (LTEM); unverified judgement | p.16, Fig. S5 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Numbers are the paper's. Record check by `verify_citations.py` on a DOI supplied by this review (the reference list prints none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 29 Faizi 2020 | imaging-geometry basis | p.3, p.4 | matches | none | high |
| 19 Rautu 2017 | low-q limits; DOPC flicker range; viscosity | p.3, 5, 17, 18; Table 1 | matches | none | high |
| 16 Pécréaux 2004 | contour analysis of GUVs | p.2 | matches | none | high |
| 28 Williamson 2025 | method precedent | p.3 | matches | none | medium |
| 30 Faizi 2024 | membrane viscosity | p.3 | matches | none | medium |
| 31 Ou 2020 | LTEM capillary-wave precedent | p.3 | matches | none | medium |
| 33 Rawicz 2000 | liposome benchmark | p.5 | matches | none | high |
| 34 Pan 2009 | DOPC value; soy PC softness | p.5; Table 1 | matches | none | medium |
| 50 Nagarajan 2002 | Aβ40 aggregation behaviour; micelle rigidity | p.11, p.14 | matches | none | medium |
| 52 Goedert 2017 | tau versus Aβ kinetics | p.14 | matches | none | medium |
| 45 Knowles 2014 | entropic surface tension | p.7 | matches | erratum (doi:10.1038/nrm3826) | low |
| 26 Keskin 2018 | dose tolerance | p.3 | matches | none | medium |
| 36 Eid 2021 | Table 1 AFM values | Table 1 | matches | none | low |
| 38 Faucon 1989 | EggPC flicker 11–16 | Table 1 | not found (DOI tried by the review may be wrong) | — | low |
| 41 Gupta 2019 | soy PC NSE 8.4 | Table 1 | matches | none | low |
| 56 Stine 2003 | oligomer and fibril protocol | p.16 | abstract opened | none seen | medium |
| 58 Muñoz-López 2026 | micelle preparation | p.16 | not checked (no identifier) | — | low |
| 3, 7, 35 | σ ≈ κ/R²; confinement raises σ | p.5–7 | not checked | — | low |

Background, low priority, not checked (no identifier printed): 1, 2, 4–6, 8–15, 17, 18, 20–25, 27, 32, 37, 39, 40, 42–44, 46–49, 51, 53–55, 57, 59, 60.

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** Olbrich et al. 2000 (doi:10.1016/S0006-3495(00)76294-1) gives lysis tensions of fluid PC bilayers, which bear directly on the reported σ.
