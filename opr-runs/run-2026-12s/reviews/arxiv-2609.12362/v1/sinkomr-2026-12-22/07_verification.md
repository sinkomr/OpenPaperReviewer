# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Burkel 1991 | metadata | could not open | — | stays unverified; only A-02 (Supported) mentions it, and A-02 also rests on C-002 and Fig. 1d |

Valid: C-001, C-002, C-004 to C-017 (16 sources).

How checked: record lookup on all 17 entries (17 match after completing three references: C-008 given its journal DOI, C-010 its venue, C-011 its authors; none was a wrong attribution). Re-read in this phase: the abstracts of C-004, C-005, C-009 and C-006 (OpenAlex); the relevant passages of the held full texts of C-001, C-008 (Table III, experimental row), C-007, C-010 and C-011. The others were checked against their recorded quotation. The full text of C-006 (Ref. [42]) was not read; the review relies on its abstract only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1: measured (111) gap | 1029-1206 cm⁻¹ | same | Table III of C-008: LA(L) 1029, TO(L) 1206 | yes |
| I-1: average below edge | 11 cm⁻¹ | 11 | 1206 − 1195 | yes |
| E-01, I-1: no gap at Γ̄ on (100) | 0-1332 cm⁻¹ covered | same | Γ-X: LA 0→1184, LO 1184→1332, TO 1332→1072; 1120 lies in both LA and TO ranges | yes |
| C-05: Fig. 3d heights | PPP 0.058, SSP 0.072 | same from the 1400 cm⁻¹ value; 0.045 and 0.048 with a 1100-1300 baseline | 0.063−0.005; 0.125−0.053; baselines at 1190: 0.018 and 0.077 | yes; ordering holds, margin depends on baseline |
| C-09: Fig. 3i bar tops | 49 of 51 above 1227 | consistent | columns sampled on the embedded image: 30 bars, 28 tops at 1238-1275, 2 at 1211-1212; lower ends ≥ 1086 | yes |
| C-09, C-03 (added): gap in Fig. 2a | not stated | about 1025-1205 cm⁻¹ | 1.18 px per cm⁻¹ on the embedded image | new observation |
| C-04 | 30, 35, 45, 24 | same | 1190−1160, 1195−1160, 1195−1150, 1334−1310 | yes |
| E-02 | 25, 40, 55 | same | 1120, 1135, 1150 minus 1095 | yes |
| A-09 | ±0.943 Δt | 0.9428 | edge weight 1 − (1/3)² = 8/9; square root | yes |

Physics arguments tested independently. Surface tensor: a rank-3 tensor rotated about the normal carries azimuthal harmonics |m| ≤ 3, so invariance under a four-fold axis leaves only m = 0; the argument holds. Two qualifications: the ideal (001) face of diamond is only two-fold (four-fold only after terrace or domain averaging), and domains larger than the coherence area, adding in intensity, can give a four-fold pattern from surface dipoles alone. Projected gaps: (111) Γ̄ projects Γ-L and (001) Γ̄ projects Γ-X; the review's statements hold.

## 3. Quotations

All 43 claim texts were matched against the paper's text: 39 exactly; C-03, C-04, D-04 and F-01 were not matched by the program because of symbols, line breaks or an ellipsis, and were checked by hand and are verbatim and correctly located. Other quotations in the Critical and Major blocks were read against the text.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`; the synthesis table was updated to match. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-10 | Fig. 4c shows a mode localised at the surface | yes, E-01/I-5: a slab picture at Γ̄ inside the continuum does not separate it from bulk | none | — |
| B-04 | The paper states the approximation (higher-order terms neglected, p. 7); four-fold could come from large domains | partly | verdict lowered: Contradicted to Unsupported; severity stays Major because the conclusion is drawn as established | p. 7 states the condition; p. 13 leaves domain size open |
| B-05 | The CH bend may be weak or a different species | yes, extended in the block | none | — |
| C-02 | Stable, seen on both facets, thickness dependence in the SI | now answered in the block | answered with evidence | — |
| C-03 | SI calculations give only two SF resonances; position is in the calculated gap; frequency near the calculation | now answered in the block | answered with evidence; Critical kept | — |
| C-05 | Unnormalised single azimuth; PPP larger in other data | yes; baseline dependence added | none | — |
| C-06 | Agrees with the calculated out-of-plane motion of the bare surface | yes | none | — |
| C-09 | Centres are inside the gap; widths may exceed the distance to the edge | now answered in the block | answered; Major kept, since the inference drawn from the widths falls | — |
| D-03 | Random C-H disorder, supported by Ref. [42] | yes | none | — |
| E-01 | Surface branch and localised slab mode near the nexus point | now answered in the block | answered; Critical kept | — |
| E-03 | Large 2×1 domains would give four-fold intensity | now noted | verdict and severity kept; confidence High to Medium | — |
| E-04 | Equal random distribution does not fix domain size | no | verdict lowered: Contradicted to Unsupported; Major kept, as p. 13's "may be due to" hedge is followed by an unqualified confirmation | p. 13: "randomly distributed with nearly equal probability" gives no size, so the explanation is not excluded |
| F-03 | Candidate observation with matching frequencies | yes | none | — |
| F-04 | The property is stated as calculated and earlier theory is cited; it is correct as written | no | verdict lowered: Partially Supported to Supported; severity removed (was Major) | Fig. 1d; Theory citing [14]; Conclusion p. 14, "revealed by comparing our calculations with previous neutron and X-ray scatterings data". The property stands; only priority was at issue, now a note |
| F-05 | Frequencies agree within tens of cm⁻¹ | yes | none | — |
| F-06 | Treatment changes the low band | yes; that is the narrower form | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 called contradicted by a pattern that large domains could also produce | Unsupported | group_B, synthesis | B-04 | yes |
| 2 | E-04 called contradicted although the explanation holds for large domains | Unsupported; reply added | group_E, synthesis, methods | E-04 | yes |
| 3 | E-03 did not note the two-fold ideal face or the domain caveat; confidence too high | note added; Medium | group_E, synthesis | E-03 | confidence only |
| 4 | F-04 rated a Major headline finding on a priority wording | Supported; novelty kept as a note | group_F, synthesis, ref_14 | F-04 | yes |
| 5 | Fig. 2a gap edges not compared with the text's | added | group_C, synthesis | C-03, C-09 | no |
| 6 | Fig. 3d height ordering margin depends on the baseline | stated | group_C, synthesis | C-05 | no |
| 7 | Authors' replies not addressed | added to blocks | group_B, group_C, group_E | B-05, C-02, C-03, C-09, E-01, E-04 | no |
| 8 | Three incomplete citation records | completed | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Burkel 1991, the X-ray scattering points in Fig. 1d). A-02 mentions it; no Critical, Major or Contradicted finding rests on it. Ref. [42] (C-006) was read as an abstract only, and the review says no more about it than the abstract shows.
