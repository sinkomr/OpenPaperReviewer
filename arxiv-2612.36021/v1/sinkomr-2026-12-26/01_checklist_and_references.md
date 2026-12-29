# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped as a whole). Controls item 2 (randomization, blinding) was dropped: it does not apply to these instrument measurements.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | pp. 27, 32–34, Fig. 5 |
| P-3 | Does each headline quantity have an uncertainty with a stated origin? | C-UNCERTAINTY | Table 2 |
| P-4 | Are uncertainties and model assumptions carried into derived quantities? | C-UNCERTAINTY | k_sheet, R_interface |
| P-5 | Are calibrations or reference samples described? | C-UNCERTAINTY | LIT, PA, BLS |
| P-6 | Is there a control for each claimed effect? | C-CONTROLS | HcNA, literature stacks |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretation |
| P-8 | Is each processing step described? | C-PROCESSING | LIT, PA, BLS fits |
| P-9 | Do results survive other reasonable analysis choices? | C-PROCESSING | PA route, k_Meg |
| P-10 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Is each headline claim supported by independent lines of evidence? | C-EVIDENCE | interpretation |
| P-12 | Are values beyond established limits? | C-EVIDENCE | k, v |
| P-13 | Are samples and values consistent everywhere? | C-CONSISTENCY | all |
| P-14 | Do derived numbers recompute? | C-CONSISTENCY | Tables 1, 2, S1–S4 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 5, S2, S7 |
| P-16 | Do separate panels show separate data? | C-CONSISTENCY | Figs. S4, S7, S10 |
| P-17 | Is the number of independent films or measurements stated? | C-STATISTICS | Table 2 |
| P-18 | Does the scatter fit the quoted uncertainties? | C-STATISTICS | Figs. 5, S6, S8 |
| P-19 | Are effects judged by size with uncertainty? | C-STATISTICS | comparisons |

Techniques used: XRD, TEM, TGA, EDX, SEM, SLS, SAXS, FTIR, Raman, pycnometry, DSC, lock-in thermography (LIT), photoacoustic (PA), transient plane source, Brillouin light scattering (BLS), resistor modelling. Ad hoc items were written for LIT, PA, BLS and the resistor models.

| Item | Question | Source (benchmark) | Where |
|---|---|---|---|
| P-20 | Is LIT heat loss handled and the film thermally thin? | ad hoc; unverified judgement (Mendioroz et al. 2009, not opened) | S2.3 |
| P-21 | Are the PA-fitted e and D consistent with independently measured ρc_p? | ad hoc; e = √(kρc_p), D = k/(ρc_p) (definitions) | S2.4, S2.6 |
| P-22 | Are density, c_p and both conductivities obtained on equivalent films in the same hydration state? | ad hoc; unverified judgement | S1–S3 |
| P-23 | Are BLS refractive indices and angular coverage sufficient for the five elastic constants? | ad hoc; unverified judgement | S3 |
| P-24 | Does the series/parallel model use a justified interlayer conductivity and show its sensitivity? | ad hoc; Wang et al. 2020 (ref 24), which states its component values and fits a series model | pp. 12–14 |

## Part B: Reference triage

Record check: `verify_citations.py` on all 48 main-text references: 45 match their DOI record; 3 have no identifier (12 has a DOI in the text that the parser missed because of its format; 35, 40 are books) and were not checked. No correction or retraction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 24 (Wang 2020) | source of k_sheet 5.71, R values, literature data in Figs. 5C, S6 | pp. 3, 12–16 | matches | high |
| 25 (Dörres 2022) | literature data in Figs. 5C, S6; parallel-resistor behaviour | pp. 3, 12, 15 | matches | high |
| 23 (Philipp 2020) | sole support for diameter independence; NaHc k values | pp. 3, 8 | matches | high |
| 31 (Pietsch 2026) | MegKe delamination | p. 5 | matches | high (bears on film preparation) |
| 45 (Toberer 2011) | theoretical basis of the v-scaling argument | pp. 9, 15 | matches | high |
| 8 (Jiang 2018) | hBN anisotropy | p. 2 | matches | medium |
| 39–42 | comparison values for layered silicates | p. 8 | 39, 41, 42 match; 40 not checked | medium |
| 29, 30 | delamination methods | p. 5 | match | medium |
| 6, 7, 9, 10 | intro conductivity and anisotropy values | p. 2 | match | low |
| 1–5, 11–22, 26–28, 32–38, 43, 44, 46–48 | background, structure, spectroscopy | | match or no identifier (35) | low |

No placeholder citations were found. Work a reader might expect and that is not cited: none is named here.
