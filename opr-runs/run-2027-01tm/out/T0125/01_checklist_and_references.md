# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped: C-CONTROLS.2 (blinding and randomisation have no role in these transport measurements); C-STATISTICS.2 (no significance thresholds are used).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, analysis steps and supplementary files available? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty, carried into derived values? | C-UNCERTAINTY | Figs. 2b,c, 3d, 4d,f,g |
| P-3 | Is there a control in which each effect should be absent (anneal without H2 or Pt; untreated SIMS)? | C-CONTROLS.1 | Figs. 2 to 4 |
| P-4 | Is each ordinary alternative to THE and to E_F shift tested by a measurement? | C-CONTROLS.3 | pp. 6 to 8 |
| P-5 | Are Hall processing steps (offset, antisymmetrisation, ordinary-Hall removal, fit) described and robust? | C-PROCESSING | Figs. 2, 3d, 4 |
| P-6 | Do tier-3 claims have evidence in proportion and an independent second method? | C-EVIDENCE.1-2 | THE, inversion symmetry |
| P-7 | Do abstract and conclusions match results? | C-EVIDENCE.3 | abstract, p. 9 |
| P-8 | Do values fall within established ranges (σxy, ρxx)? | C-EVIDENCE.4 | Figs. 2b, 3d, 4i |
| P-9 | Same samples and values everywhere; recomputable numbers; figures show what the text says; panels distinct | C-CONSISTENCY | whole paper |
| P-10 | Number of films and devices stated; selection of examples disclosed | C-STATISTICS.1,3 | Figs. 2, 4 |
| P-11 | Does the data scatter fit the stated measurement? | C-STATISTICS.4 | Figs. 2b, 4f,g |
| P-12 | Is a THE separated from a multi-channel AHE by magnetometry (M-H, two-step switching), minor loops or FORC, or imaging? | ad hoc (AHE/THE transport): Kimbell 2020, Kim 2020, Wang 2020 | Figs. 2a,d, 4j |
| P-13 | Is a non-collinear texture probed directly (MFM, Lorentz TEM, neutrons)? | ad hoc (THE): Kim 2020 | pp. 6 to 8 |
| P-14 | Is broken inversion symmetry measured structurally (SHG, STEM displacement)? | ad hoc (structure): Li 2020 (uses SHG) | pp. 6, 8 |
| P-15 | Are E_F or carrier-density changes measured (ordinary Hall, ARPES) or calculated? | ad hoc (AHE): Li 2020, Sohn 2021 | pp. 6, 7 |
| P-16 | Is the sign change compared against magnetisation M(T) and Tc, not temperature alone? | ad hoc (AHE): Fang 2003, Haham 2011 | Figs. 2b,c, 4f |

Techniques with ad hoc items: anomalous/topological Hall transport, structural characterisation for symmetry. No separate items for XRD, TEM, sXAS or SIMS (standard checks under the core cards).

## Part B: Reference triage

Record check by verify_citations.py (Crossref) for the DOIs found through OpenAlex; no retraction or correction was reported for any.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 36 Sohn 2021 | theoretical basis of the E_F argument | pp. 3-5 | matches | high |
| 52 Haham 2011 | basis of the scaling fit | p. 6 | matches | high |
| 45 Han 2023 (online 2022) | method; prior H-spillover result | pp. 4, 5 | matches | high |
| 46 Li 2020 | prior proton result; gradient-induced THE | pp. 4, 5, 6 | matches | high |
| 29 Kimbell 2020; 30 Kim 2020 | two-channel alternative | p. 3 | matches | high |
| 37 Wang 2020 | cited for the THE/AHE debate | p. 3 | matches | medium |
| 59 Prasetiyawati 2025 | benchmark for Mo doping | p. 8 | matches | medium |
| 58 Ko 2020 | Hc and pinning by oxygen vacancies | p. 8 | matches | medium |
| 25 Lu 2021 | THE via oxygen vacancies | p. 3 | matches | medium |
| 21 Qin 2019 | THE in single-layer SRO | p. 3 | matches | medium |
| 18, 19, 20 | cited for real-space Berry-phase THE | p. 3 | match | low |
| 48 Cui 2020 | cited for Tkink = Tc | p. 5 | matches | low |

Background, low priority, records not checked (no identifier given in the list): 1-17, 22-24, 26-28, 31-35, 38-44, 47, 49-51, 53-57. References 33 and 34 are the same work (identical authors, title, journal and volume). Reference 2 concerns graphene and is cited for the AHE in general.

**Incomplete citations:** reference 11 is given as "n/a, e73219" (an article number without volume); no placeholders found.

**Relevant work not cited:** Fang et al., Science 302, 92 (2003), which attributes the temperature-driven sign change of σxy in SrRuO3 to the magnetisation M(T) [doi:10.1126/science.1089408]; a reader would expect it next to the E_F-downshift statement.
