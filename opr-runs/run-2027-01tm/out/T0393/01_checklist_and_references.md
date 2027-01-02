# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: Hall-bar magnetotransport, multi-carrier Drude fitting, and a Zeeman (massive-Dirac) transport model. Ad hoc items were written for the last two. No core card was dropped.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted mobilities, densities and alpha carry uncertainties and a stated calibration? | C-UNCERTAINTY | Figs. 3, 4, S6, S7 |
| P-3 | Are there controls (bulk-conducting sample, angle dependence, extra carrier) separating the mechanism from alternatives? | C-CONTROLS | abstract claims |
| P-4 | Are symmetrization, field exclusions, weighting and fit ranges stated and their effect tested? | C-PROCESSING | Eq. (2), Figs. 2-4 |
| P-5 | Is the evidence in proportion to claims of a record and of a new mechanism? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree between text, figures and appendices? | C-CONSISTENCY | whole paper |
| P-7 | How many devices, and is scatter or reproducibility assessed? | C-STATISTICS | Figs. 1-4, S5, S6 |
| P-8 | Is the multi-carrier solution unique, with parameter correlations and model comparison on equal footing? | ad hoc (multi-carrier fitting); unverified judgement | Eq. (1), Figs. 2-4 |
| P-9 | Do fitted mobilities and densities agree with quantum oscillations, and is transport mobility kept distinct from quantum mobility? | ad hoc (multi-carrier fitting); benchmark Kushwaha et al. [25] | discussion |
| P-10 | Are the fitted densities compatible with a Dirac cone inside the gap? | ad hoc (multi-carrier fitting); benchmark Kushwaha et al. [25] | Figs. 3, 4 |
| P-11 | Does the g-factor required by alpha agree with measured surface-state values? | ad hoc (Zeeman model); benchmark Fu et al., Nat. Commun. 7, 10829; Xiong et al., PRB 86, 045314 | p.5 |
| P-12 | Are the borrowed formulas used within their conditions (exchange field, short-range disorder, no orbital field)? | ad hoc (Zeeman model); benchmark Chiba et al. [49] | Eqs. (3), (4) |

## Part B: Reference triage

Records were looked up by DOI with `verify_citations.py` (identifiers taken from the PDF links or from the reference text). No correction or retraction was reported for any record that resolved.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 7 Koirala | previous surface-mobility record | intro | matches | high |
| 8 Taylor | previous surface-mobility record | intro | matches | high |
| 18 Skinner | basis of the bulk-screening argument | intro | matches | high |
| 25 Kushwaha | material, gap, traces of effects, SdH onset | intro, p.4, p.5 | matches | high |
| 49 Chiba | theoretical basis | p.4, App. C | matches | high |
| 28 Wu | traces of effects | p.4 | matches | medium |
| 47 Misawa | traces of effects | p.4 | matches | medium |
| 44 Stepina | Hall nonlinearity, WAL prefactor | intro | matches | medium |
| 41 Shrestha | linear MR, Hall nonlinearity | intro | matches | medium |
| 39, 40, 43 | other magnetoresistance mechanisms | intro | matches | medium |
| 33 Gudac | SdH onset | p.5 | not checked against a cited DOI (none given); found by title as doi:10.1063/5.0271389 | medium |
| 17 Butch | bulk mobilities | intro | matches | low |
| 50 Akzyanov | theory | p.4 | matches | low |

Other background references, low priority: 1-6, 9-16, 19-24, 26, 27, 29-31, 34-38, 42, 45, 46, 48, 51-54. Records match for those looked up; ref 37 (a duplicate of ref 23) was not looked up; ref 32 (Hattori) was looked up under a DOI guessed by this review, which the registry does not hold, and ref 5 under a guessed DOI that belongs to another work, so both are "not checked".

**Incomplete or placeholder citations.** None found. Refs 23 and 37 are the same work listed twice.

**Relevant work not cited.** Fu et al., Nat. Commun. 7, 10829 (2016) and Xiong et al., PRB 86, 045314 (2012) measure surface-state g-factors, which bear directly on the Zeeman argument.
