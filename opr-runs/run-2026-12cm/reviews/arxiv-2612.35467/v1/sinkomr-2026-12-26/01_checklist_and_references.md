# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: powder XRD, dc and ac susceptibility, specific heat, ZF and LF µSR. Ad hoc items are written for µSR, ac susceptibility and Co2+ magnetometry. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | p. 6 |
| P-2 | Does each quantity carry an uncertainty and a stated origin, carried into derived values? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a comparison where the effect should be absent, and are alternatives tested? | C-CONTROLS | all |
| P-4 | Are processing steps (backgrounds, subtraction, fits, fixed parameters) described and robust? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Is the evidence proportional to the tier and do conclusions match results? | C-EVIDENCE | abstract, p. 6 |
| P-6 | Are samples and values consistent, recomputable, and shown by the figures? | C-CONSISTENCY | all |
| P-7 | Are sample size and scatter stated and plausible? | C-STATISTICS | Figs. 2-4 |
| P-8 | Is the pulsed-source time resolution compared with the internal fields in question? Benchmark: ISIS limit of about 6 MHz [C-005]. | ad hoc (µSR) | Fig. 4 |
| P-9 | Is the background asymmetry fixed independently and the same for the same setup? Unverified judgement. | ad hoc (µSR) | Fig. 4a,d |
| P-10 | Are the ac temperature points dense enough to resolve a glassy frequency shift (δ of order 0.005-0.09) [C-006]? | ad hoc (ac χ) | Fig. 2c |
| P-11 | Is the effective moment compared with the range for the claimed coordination [C-004]? | ad hoc (Co2+) | p. 2 |
| P-12 | Do dc probes of freezing reach the temperature scale of the correlations? Unverified judgement. | ad hoc (dc χ) | p. 2 |

## Part B: Reference triage

Record check by identifier lookup (`verify_citations.py`): 67 records match. Three linked identifiers have no record: the hyperlinks of [8] and [54] appear truncated or malformed, and the data DOI [74] is not in the registry queried. Books [3], [4], [53] and the SM pointer [37] have no identifier (not checked). No retraction or correction notice was reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [57] Hong 2021 | basis of λ ∝ T^-(1-2/z) | p. 4 | matches | high |
| [58] Liu 2018 | 2D random-singlet basis | p. 4 | matches | high |
| [40] Sana 2024 | χ power law and random singlet | p. 2 | matches | high |
| [41] Jena 2026 | χ power law and random singlet; short-range correlations | p. 2 | matches | high |
| [38] Keren 2000 | percolation threshold | p. 2 | matches | medium |
| [24] Haraguchi 2022 | Jeff = 1/2 Co kagome; SOC moment | pp. 1-2 | matches | medium |
| [21], [22], [23] | Co kagome doublets (with [24]) | p. 1 | matches | medium |
| [25] Decaroli 2015 | tetrahedral Co2+ S = 3/2 | p. 2 | matches | medium |
| [33] Stewart 2011 | tetrahedral Co kagome freeze | p. 2 | matches | medium |
| [61] Nguyen 1980 | 4c occupancy in variants | p. 4 | matches | medium (no open copy) |

All other references are background or method support, low priority; none shows a record mismatch beyond those named above.

Incomplete citations: none found. Uncited work a reader would expect: none named.
