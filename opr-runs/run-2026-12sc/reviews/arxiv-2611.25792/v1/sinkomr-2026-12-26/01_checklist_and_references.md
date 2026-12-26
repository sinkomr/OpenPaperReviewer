# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: high-current transport on FIB microstructures (ad hoc P-15 to P-17); resistive-switching / self-heating analysis (P-18, P-19); low-level voltage averaging (P-20).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data available, with a statement? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Jc*, 0.14 nΩ·cm |
| P-3 | Are uncertainties stated? | C-UNCERTAINTY | J, ρ, Jc* |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | ρSC3, Ec |
| P-5 | Are calibrations described (dimensions, angle, thermometry)? | C-UNCERTAINTY | all |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | heating |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Joule heating |
| P-8 | Are processing steps and thresholds described and robust? | C-PROCESSING | Jc*, averaging |
| P-9 | Is evidence in proportion to the tier-3 claims? | C-EVIDENCE | thermal, mechanism |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | abstract |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | S1–S6 |
| P-12 | Do quoted numbers follow from the figures? | C-CONSISTENCY | 17 kA/cm², ±30%, 0.14 nΩ·cm |
| P-13 | Is the number of samples behind each result stated? | C-STATISTICS | T dependence |
| P-14 | Is scatter consistent with the measurement? | C-STATISTICS | Supp. Fig. 3 |
| P-15 | Is the sample temperature under drive measured or bounded? | ad hoc; benchmark Gurevich & Mints, Rev. Mod. Phys. 59, 941 (1987), not openable in this run (unverified judgement) | Figs. 2–4 |
| P-16 | Is the cooling path (bath medium, pressure, boiling regime) characterised? | ad hoc; benchmark arXiv:1601.06934 (boiling crisis depends on vapour density) | Figs. 2–4 |
| P-17 | Is pulse width varied against the thermal time? | ad hoc; unverified judgement | Methods |
| P-18 | Are current up and down sweeps shown (hysteresis)? | ad hoc; unverified judgement | Figs. 3, 4 |
| P-19 | Is switching compared across geometries at equal J and equal power density? | ad hoc; unverified judgement | S2–S5 |
| P-20 | Is an averaged "zero" given with its standard error? | ad hoc; JCGM 100:2008 (unverified in this run) | Supp. Fig. 3 |

Core cards dropped: none. The randomisation/blinding item of C-CONTROLS does not apply to this kind of measurement.

## Part B: Reference triage

All 36 main and 8 supplementary references were checked with `verify_citations.py` on their DOIs/arXiv id: all match; no correction or retraction reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 15 | devices, reproducibility, SC2 jc, SdH | pp. 2–6 | matches | high |
| 25 | SC1/SC2 jc | p. 4 | matches | high |
| 33 | ripples argue against hidden order | p. 6 | matches | high |
| 16, 13 | critical end point; M(T) | pp. 3, 6 | matches | medium |
| 35 | Fermi-surface reconstruction | p. 6 | matches | medium |
| 10 | wave-vector change under pressure | p. 6 | matches | medium |
| 21, 23 | typical heavy-fermion jc | p. 4 | matches | medium |
| 4, 11, 12 | phase-diagram background | p. 1 | matches | medium |
| 19 | thermal bistability | p. 3 | matches | high; no open copy |
| 24 | cuprate jc number | p. 4 | matches | medium; paywalled |

Background, low priority (records match): 1–3, 5–9, 14, 17, 18, 20, 22, 26–32, 34, 36, S4–S8.

Incomplete or placeholder citations: none found. Uncited work a reader would expect: none named with a verified source; the paper cites no source for heat transfer to liquid ³He.
