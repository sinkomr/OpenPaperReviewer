# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: confocal PL mapping of funnelling; strain from AFM topography; strain from PL and Raman shifts; drift-diffusion modelling. Ad hoc items are written for all four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available in a form a reader can use? | C-AVAILABILITY | Data/code statements |
| P-2 | Do headline quantities carry uncertainties that include calibration and analysis choices? | C-UNCERTAINTY | area, strain, SG |
| P-3 | Is there a control where funnelling should be absent, and is it absent? | C-CONTROLS | pit, 3/5 µm holes |
| P-4 | Are ordinary alternatives for the bright ring tested by measurement? | C-CONTROLS | Fig. 3 |
| P-5 | Are filtering, fitting and thresholds described and shown to be robust? | C-PROCESSING | AFM, PL, Fig. 3g |
| P-6 | Is the evidence strong enough for the record claim, with independent lines? | C-EVIDENCE | abstract |
| P-7 | Do samples, values and units agree across text, figures and SI? | C-CONSISTENCY | all |
| P-8 | How many independent devices support each result? | C-STATISTICS | 10 µm hole |
| P-9 | Is exciton transport measured directly (spatially offset collection or imaging of the emission profile, or time resolved), not inferred from co-scanned PL intensity? | ad hoc (funnelling); Kim et al. 2024, doi:10.1038/s41467-024-55135-8; Kulig et al. 2018, doi:10.1103/PhysRevLett.120.207401 | Fig. 3 |
| P-10 | Is the drift length estimated and compared with diffusion length and device size? | ad hoc (funnelling); Harats et al. 2020, doi:10.1038/s41566-019-0581-5; Harats and Bolotin 2021, doi:10.1088/2053-1583/abbabf | model |
| P-11 | Is strain-dependent quantum yield separated from transport? | ad hoc (PL); Aslan et al. 2018, doi:10.1103/PhysRevB.98.115308 (narrowing and shifts under strain) | Fig. 3 |
| P-12 | Are Raman and PL gauge factors those of the cited sources, for the same strain state? | ad hoc (Raman/PL strain); Dadgar et al. 2018, doi:10.1021/acs.chemmater.8b01672 | Fig. 4, S9 |
| P-13 | Does strain from topography account for in-plane relaxation? | ad hoc (AFM strain); unverified judgement (membrane mechanics), no benchmark source opened | Fig. 2 |
| P-14 | Are the model's material parameters for WSe2, and is each neglected term small? | ad hoc (modelling); Kulig et al. 2018 | Methods |

No core card was dropped.

## Part B: Reference triage

All 38 main and 6 extra SI references with a DOI were looked up with `verify_citations.py`: 43 matched and one (ref. 15) was split wrongly by my parser, with its DOI matching Lee et al. 2021 on inspection. No correction or retraction was reported by the lookup.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 9 Harats 2020 | basis of the numerical model; funnelling vs trions | pp. 1–2, 5–7 | high |
| 10 Harats & Bolotin 2021 | SG facilitates drift; "negligible funneling" | pp. 1–2 | high |
| 18 Kim 2024 | previous largest funnelling area (basis of record) | p. 2 | high |
| 36 Dadgar 2018 | Raman gauge factor | pp. 6, 10 | high |
| 38 Niehues 2018 | PL gauge factor 49 meV/% | p. 10 | medium (published text not reached; cross-checked with Aslan et al.) |
| 35 Lee 2022 | trion competition | pp. 5–6 | medium |
| 32 Grimberg 2026 | pit brightening mechanism | p. 4 | low |

Background, low priority (record matched): 1–8, 11–17, 19–31, 33, 34, 37 and the SI references.

Incomplete citations: "Fig. 4Error! Reference source not found." (p. 6) is a broken cross-reference; all numbered citations have entries.

Relevant work not cited: Aslan, Deng and Heinz, PRB 98, 115308 (2018), strain tuning of monolayer WSe2 excitons (measured shift rate and linewidth change), which a reader would expect beside the gauge factor and the strain-dependent intensity.
