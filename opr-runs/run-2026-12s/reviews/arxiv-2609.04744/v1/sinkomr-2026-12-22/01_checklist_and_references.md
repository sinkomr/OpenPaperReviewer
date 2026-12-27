# Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: XRD/TEM structure, critical-field transport, grain-size analysis, proximity-effect modelling.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available in a usable form? | C-AVAILABILITY | p. 9 |
| P-2 | Are analysis steps (strain, grain size, Bc extraction, fits) reproducible? | C-AVAILABILITY / C-PROCESSING | p. 3-6, S1 |
| P-3 | Do Tc, Bc, strain, grain size carry uncertainties, propagated? | C-UNCERTAINTY | Tables 1-2, Fig. 2 |
| P-4 | Is thermometry/field calibration (including remanence) described? | C-UNCERTAINTY | Fig. 2, 4 |
| P-5 | Is there a control where the claimed magnetic effect should be absent? | C-CONTROLS | Fig. 2 |
| P-6 | Are ordinary alternatives to the headline interpretations tested by measurement? | C-CONTROLS / C-EVIDENCE | p. 5-8 |
| P-7 | Is the evidence for the tier-3 claim strong enough? | C-EVIDENCE | p. 6-8 |
| P-8 | Is each headline claim backed by independent measurements? | C-EVIDENCE | all |
| P-9 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-10 | Do recomputed numbers agree? | C-CONSISTENCY | Tables, Fig. 3d, S3 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-12 | Is the number of independent samples and repeats stated? | C-STATISTICS | p. 3 |
| P-13 | Is scatter consistent with resolution? | C-STATISTICS | Fig. 2b,c |
| P-14 | Is single-crystal / single orientation shown by phi scan, pole figure or diffraction, not only theta-2theta and local TEM? Benchmark: Wang et al. used synchrotron XRD with HRTEM (C-005). | ad hoc | Fig. 1 |
| P-15 | Is the grain-size definition and method comparable to that of the data it is set against? Benchmark: Pettit and Silcox relate Tc to average grain size measured structurally (C-004). | ad hoc | Fig. 3d |
| P-16 | Is the exchange-field thickness scaling used correctly? Benchmark: C-001, C-002. | ad hoc | p. 7-8 |
| P-17 | Is the Bc(T) fit function appropriate for thin films over the fitted range? (reviewer's judgement, unverified benchmark) | ad hoc | Fig. 2 |

Core items dropped: blinding/randomization (not meaningful for three growths); code release as a separate item (folded into P-2).

## Part B: Reference triage

Records were looked up with verify_citations.py for [6], [7], [8], [26], [28], [38], [40], [47], [48]: all match. [46], [50] lookup returned HTTP 429; their records were confirmed from the sources' abstract or full text. [27] and [39] were first looked up with guessed DOIs and were then located by title search (10.1063/5.0253245, 10.1088/0022-3719/2/10/301). No notices seen.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [50] Cottet 2007 | theoretical basis of Eq. (2) and the exchange estimate | p. 7 | matches (full text) | high |
| [46] Hao 1991 | Al/EuS exchange field | p. 7-8 | matches (abstract) | high |
| [47] Xiong 2011 | Al/EuS exchange field | p. 7-8 | matches | high |
| [26] Wang 2020 | comparison for orientation | p. 4 | matches | high |
| [40] Pettit and Silcox 1976 | data and parameters for the Tc-grain size claim | p. 6, Fig. 3d | matches | high |
| [27] Hara et al. 2025 | growth, Ms, Hc, insulating behaviour | p. 3-7 | matches (title search) | high |
| [38],[39] Garland; Watton | Eq. (1) | p. 6 | matches / located by title | medium |
| [6],[7] Nakamura | prior ex-situ Nb/(In,Fe)As | p. 2 | matches | low |
| [8] Hara et al. 2026 | background | p. 2 | matches | low |
| [28] Sarney 2018 | Al roughness on InAs | p. 5 | matches | low |

Background, record not checked: [1]-[5], [9]-[25], [29]-[37], [41]-[45], [48], [49].

Citation problems in the text: the Fig. 3 caption numbers [36] and [34,35] point to other works than those named (Pettit is [40]; Garland and Watton are [38,39]).

Uncited work: none named.
