# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and supplementary material available where the paper says? | C-AVAILABILITY | data statement |
| P-2 | Is code or enough analysis detail given? | C-AVAILABILITY | tracking, simulations |
| P-3 | Does each quantity carry a defined uncertainty? | C-UNCERTAINTY | all figures |
| P-4 | Are uncertainties carried into exponents and thresholds? | C-UNCERTAINTY | Figs. 2d, 4b, S3 |
| P-5 | Is scale and field calibration described? | C-UNCERTAINTY | methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | lift, finite height, collective speed |
| P-7 | Are alternatives tested by measurement? | C-CONTROLS | lift, collective speed |
| P-8 | Are processing steps (steady state, d, speed) described? | C-PROCESSING | Figs. 2, 5, 6 |
| P-9 | Do the features survive other fitting choices? | C-PROCESSING | exponents, f* law |
| P-10 | Is evidence in proportion, with independent lines? | C-EVIDENCE | finite-height lift |
| P-11 | Do conclusions match the results? | C-EVIDENCE | abstract, conclusions |
| P-12 | Do values and definitions agree across figures, text and supplement? | C-CONSISTENCY | Figs. 2, 3, 5, 6, S1 |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | scalings, speeds |
| P-14 | Is the number of independent particles and samples stated? | C-STATISTICS | all figures |
| P-15 | Is scatter consistent with the measurement? | C-STATISTICS | Figs. 5–7 |
| P-16 | Is particle height measured directly where lift is claimed? Benchmark: the intensity-based height measurement of ref. 23 [C-002]. | ad hoc (video microscopy) | lift claims |
| P-17 | Are induced magnetic interactions between rollers estimated? Unverified judgement. | ad hoc (magnetic actuation) | Fig. 7 |
| P-18 | Is rotation synchronous (below step-out) at all f? Unverified judgement. | ad hoc (magnetic actuation) | all |
| P-19 | Does the bead model reproduce experimental geometry and a validated free-roller or wall result, with resolution stated? Benchmark [C-006]. | ad hoc (RPY multiblob) | Figs. 3, S1, S4 |
| P-20 | Does a far-field force scaling state its range of validity and fix its length scales? Benchmark: ref. 31 [C-007], unverified. | ad hoc (low-Re scaling) | Eqs. 2–5 |

Ad hoc items were written for: video microscopy and tracking, magnetic microroller actuation, RPY bead simulation, low-Reynolds-number force scaling. No core card was dropped.

## Part B: Reference triage

Records were checked with `verify_citations.py` (DOIs supplied by the reviewer where the list gives none; three corrected lookups by Crossref title search: ref. 1 abb5c4, ref. 23 10.1103/2f4p-2xy7, ref. 24 full SICI DOI). All 36 records exist and match. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 21 | Prior result on trapping; large-obstacle limit | pp. 1, 5 | matches | high |
| 23 | Sole support for "lift absent in large-obstacle limit"; prior work on the same system | pp. 1, 2, 5 | matches (DOI 10.1103/2f4p-2xy7) | high |
| 32 | Support for "lift only at short distances" | p. 5 | matches | high |
| 33 | Same | p. 5 | matches | high |
| 22 | Free-roller pressure balance; frequency-dependent behaviour | pp. 1, 3, 4 | matches | medium |
| 30 | Justifies the bead model | p. 3 | matches | medium |
| 31 | Source of shear-force scaling (Eq. 2) | p. 4 | matches | medium |
| 34 | Co-support for lift arising from obstacle pressure | p. 5 | matches | medium |

Background, low priority, records match: 1–20, 24–29, 35, 36.

- **Placeholders:** none. The list entries 1–20 and others carry no DOI, which is cosmetic.
- **Uncited work:** none that can be named and verified as necessary.
- **Noted without a verdict:** refs. 6, 9, 11 and 10 (acoustic and inertial separation, abstracts read) are cited in a sentence about obstacle geometry ("These effects have been exploited to separate particles…"), although they do not use obstacle arrays. See claim-free note in Phase 6.
