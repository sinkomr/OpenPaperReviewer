# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: pulsed-high-field SdH oscillations; Lifshitz-Kosevich analysis; tilted-field dimensionality test; Hall carrier density; multiband/band-bending model. Ad hoc items cover the first, third and fifth. Core card "Controls" item on blinding (protection against expectation) is dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, carried through? | C-UNCERTAINTY | fB, m*, n, EF, le |
| P-3 | Is there a control where the effect should be absent; are alternatives tested? | C-CONTROLS | 2D and surface assignment |
| P-4 | Is processing described and are features robust to it? | C-PROCESSING | cubic background, symmetrization |
| P-5 | Does the evidence match the claim; independent lines? | C-EVIDENCE | headline claims |
| P-6 | Same samples and values everywhere; numbers recomputable? | C-CONSISTENCY | Figs. 2-4, text |
| P-7 | Number of samples and analysis choices stated? | C-STATISTICS | devices |
| P-8 | Are enough extrema seen to fix a 1/B period (index plot)? | ad hoc: Lei et al., Phys. Rev. B 105, 155402 (2022) used a Landau-index fit | Fig. 3 |
| P-9 | Is the Berry phase or another Dirac signature extracted? | ad hoc: Lei et al. 2022 (same) | surface assignment |
| P-10 | Does the tilt range separate 2D from anisotropic 3D pockets? | ad hoc: unverified judgement | Fig. 4 |
| P-11 | Does the band model apply to the magnetic state measured? | ad hoc: Xu et al., Phys. Rev. B 103, L121103 (2021), bands given for the AFM state | band model |

## Part B: Reference triage
Record checks run with verify_citations.py: 33 matches; 3 reported mismatches (5, 23, 29) are first-author parsing only (title and year agree); 12 and 30 have no identifier. Ref. [24]: the record (doi:10.1103/PhysRevMaterials.3.064202) gives article 064202, the paper prints 104409: mismatch. No retraction notice was reported.

| Ref | Role | Cited for | Record | Priority |
|---|---|---|---|---|
| 31 | basis of band model, masses | E claims, B-09 | matches | high |
| 33 | source of vF | D claims | matches | high |
| 37 | Dirac point and CB1 position | D-03, E-03 | matches | high |
| 6 | comparison value le | D-08 | matches | high |
| 22 | prior SdH in pure MnBi2Te4 | B-01, B-02, F-02 | matches | high |
| 15 | prior SdH in Sb-doped | alternatives | matches | medium |
| 32 | source of vF | D claims | matches | medium |
| 34, 35 | ARPES agreement | D-03 | matches | medium |
| 36 | CB1 position | E-03 | matches | medium |
| 38 | band bending precedent | E-03 | matches | medium |
| 13 | bulk carriers reduce quantization | F-05 | matches | medium |
| 14 | SdH in Sb-doped | B-01 | matches | low |

Background, low priority: 1-5, 7-12, 16-21, 23-30; only 24 does not match (above); 12 and 30 not checked (no identifier).

Incomplete citations: none found. Uncited work a reader would expect: none named.
