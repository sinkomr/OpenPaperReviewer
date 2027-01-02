# Checklist and reference triage

## Part A: Checklist

Techniques: Vickers microhardness, XRD phase analysis, EBSD/SEM/OM, Taylor impact, FEM with Johnson-Cook fit. Ad hoc items written for XRD/phase analysis, microhardness and Taylor/JC fitting. Ad hoc benchmarks could not be opened in this run, so those items are unverified judgement.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated, defined and propagated? | C-UNCERTAINTY | HV, grain size, lattice parameter, JC |
| P-3 | Are instruments calibrated (XRD broadening, magnetometer)? | C-UNCERTAINTY | XRD, MFA |
| P-4 | Is there a control for each effect (as-received, same section and zone)? | C-CONTROLS | XRD, twins, δ-ferrite |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | martensite, DRX |
| P-6 | Are processing steps and fits described and robust? | C-PROCESSING | FEM, XRD |
| P-7 | Does the evidence match the claim, by more than one technique? | C-EVIDENCE | headline claims |
| P-8 | Are values and samples the same in text, figures, abstract and conclusions? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of samples per condition stated? | C-STATISTICS | all |
| P-10 | Is α' separated from δ-ferrite (same section of as-received, magnetometry, EBSD morphology)? | ad hoc (XRD/phase); unverified judgement | A-, B-martensite |
| P-11 | Are indents per point, spacing and error-bar meaning given? | ad hoc (hardness); unverified judgement | HV claims |
| P-12 | Is the JC fit identifiable (several observables, fit metric, independent check, reference rate)? | ad hoc (Taylor/JC); unverified judgement | Appendix A |

No core card was dropped.

## Part B: Reference triage

The record check ran on 96 references with a DOI (verify_citations.py, this run): matches 90, mismatch 3, not found 4 (the script's totals over its entries).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] | onset strain; strain-rate effect numbers | pp.2, 18 | matches | none | high |
| [21] | onset strain, strain-rate and compression effects | pp.2, 3, 18 | script flags first author/year (page number read as item label); record is Sohrabi et al. 2020 | none | high |
| [23] | UFG comparison value 3960-3990 MPa | p.8 | DOI not in registry | - | high |
| [46] | triaxiality raises martensite | p.23 | matches | none | medium |
| [86] | microcracks at similar velocities | p.10 | matches | none | medium |
| [98] | comparison JC constants | p.22 | matches | none | medium |
| [22] | corrosion effect of martensite | p.2 | DOI as printed not found (missing hyphen) | none | medium |

Other background references: matches, except [59] (DOI resolves to a different paper, Mayer et al. 2013; title duplicates [62]), [73] (first author differs: Gao, cited as Si), [44], [83] (DOI not in registry). Notices: [6] correction, [7] erratum, [17] erratum; no claim leans on them. [27], [28], [51], [95] carry no DOI and were not checked.

Incomplete citations: Table A1's comparison column is headed "Ref. [91]" (Williamson-Hall) though the text attributes the values to [98].

Uncited relevant work: Tiamiyu et al., Sci. Rep. 9, 12116 (2019) is cited as [22] only for corrosion; it also reports dynamic-compression martensite measurements in AISI 321 with a feritscope.
