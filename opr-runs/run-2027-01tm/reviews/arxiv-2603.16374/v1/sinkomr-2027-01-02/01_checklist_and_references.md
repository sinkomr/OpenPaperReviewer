# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: low-temperature dual-gated transport (Rxx, Rxy, Streda slopes, activation fits); continuum-model DOS and exact diagonalization. Ad hoc items are written for transport; the theory parts are supporting and get P-19 only.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data behind main results available? | C-AVAILABILITY | all |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | gaps, Chern numbers |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | theta, gaps, Tc, C |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | C, gaps |
| P-5 | Are calibrations (density, D) described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | D3, other devices |
| P-7 | Were ordinary alternatives tested by measurement? | C-CONTROLS | headline states |
| P-8 | Is each processing step described? | C-PROCESSING | symmetrization, fits |
| P-9 | Do features survive other processing choices? | C-PROCESSING | fit windows, +/-10 mT |
| P-10 | Is the evidence proportional to tier-3 claims? | C-EVIDENCE | -1/2 QAHC, -2/3 FCI |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Is any value beyond an established limit? | C-EVIDENCE | Rxy, |C| |
| P-13 | Same values and samples everywhere? Figures match text? | C-CONSISTENCY | all |
| P-14 | Number of devices behind each result? | C-STATISTICS | D1-D3 |
| P-15 | Is a Chern state shown with Rxy = h/(C e2) together with small Rxx? | ad hoc; benchmark Park et al. 2023 (C-001) | -1/2, -0.53, -2/3 |
| P-16 | Does the Streda slope discriminate the candidate C values within its reading uncertainty? | ad hoc; benchmark Xu et al. 2025 (C-002), which uses nM dnu/dB = C e/h | fans |
| P-17 | Are Rxx and Rxy measured on geometrically appropriate, separate probe pairs, or is the mixing quantified? | ad hoc; unverified judgement | ED 2 |
| P-18 | Are activation gaps from a stated law over a stated window with enough dynamic range? | ad hoc; unverified judgement | Fig. 2c, 3d/f, 4d |
| P-19 | Are model parameters taken correctly from their source? | ad hoc; benchmark Reddy et al. 2023 (C-003) | Methods |

The core card "protection against expectation" (randomization, blinding) is dropped as not applicable to a gate-sweep transport study. Card benchmark sources are not relied on in this review and are not cited.

## Part B: Reference triage

Records checked with `verify_citations.py`.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 4 | source of model parameters | Methods; intro | matches | high |
| 7 | benchmark for nu = -1/2 behaviour and FQAH | pp. 2, 7 | matches | high |
| 14 | comparison for nu = -0.53 and -2/3 states | pp. 8-9 | record matches; the printed identifier "arXiv.2504.069727" has one digit too many | high |
| 23 | theoretical basis for QAHC | pp. 7 | matches | high |
| 39, 40 | support for re-entrant integer quantum Hall effect | p. 8 | matches | high |
| 41, 42 | support for "CDW ... typically stabilized by magnetic fields" | p. 9 | matches | high |
| 44 | prior report of QAHC at -1/2 and -0.53 | Note | matches | high |
| 8 | FQAH/CFL background and Tc benchmark | pp. 2, 4 | matches | medium |
| 30, 31 | analogous vHS effect in WSe2 | p. 6 | match; Ref 30 pages are 861-866, printed as 864-866 | medium |
| 36, 37, 38, 43 | comparisons in graphene systems | pp. 7-9 | match | low |
| 1, 2, 5, 15 | background | | match | low |
| 3, 6, 9-13, 16-22, 24-29, 32-35, 45 | background, low priority; not individually checked (no identifier given in the reference list) | | not checked | low |

Incomplete or placeholder citations: none found beyond the Ref 14 identifier.

Relevant work not cited: Eisenstein et al., PRL 88, 076801 (2002), a primary report of re-entrant integer quantum Hall states (C-010), expected where Refs 39-40 are cited. Sun et al., arXiv:2603.16412 (C-004), a twist-angle series including 4.55-4.69 deg devices, is contemporaneous with v1; it is used here as an independent comparison, not as an omission.
