# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | [20] Lemaire et al. 1991 | abstract | error | unsupported | Cited in I-2 and E-03 for fracturing in ageing Laponite; the abstract says a viscoelastic fluid. Wording corrected; its use for 90-degree branching (D-05) holds. |
| C-005 | [14] Neumann and Sansom 1971 | abstract | could not open | — | stays unverified |
| C-009 | [10] Xu, thesis | none | could not open | — | stays unverified (repository host not reachable) |
| C-010 | [1] Deegan et al., correction notice | metadata | could not open (record only) | — | stays unverified; only the existence of the correction is stated |

Valid: C-001, C-002, C-003, C-006, C-007, C-008 (6 sources). Records looked up with `verify_citations.py`: 9 match, 1 has no identifier (C-009).

[3], [10] and [1] were cited by the review without table entries; C-008 to C-010 were added. [3] was opened (arXiv:2602.20026v2) because the B-11 finding cites it: it contains no Laponite. The other background references in the Phase 1 triage are only listed with a record check and support no statement of the review, so they have no entries.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, HCP 1.8 µm | 18861 with a 490.9 nm² disk | 18861 | 0.9096 × 1.0179e7 / 490.87 | yes |
| A-03, HCP 1.3 µm | 6832 uses 706.9 nm²; 9838 with 490.9 | 6832; 9838 | 0.9096 × 5.309e6 / 706.86; / 490.87 | yes |
| A-04 bounds | 64 %, 88 % | 63.6 %, 88.1 % | 1.0179e7/25 / 639715; 5.309e6/25 / 240990 | yes |
| A-04 disks per particle | 6.4e5 | 6.397e5 | 0.198 × 4.012e-12 / 1.2419e-18 | yes |
| B-02 | 2-4 standard deviations | 2.1 to 3.9 | (0.77 − 0.58)/0.09; (0.93 − 0.58)/0.09 | yes |
| D-05 | farther from 90° | 18° and 29° | 108 − 90; 119 − 90 | yes |
| B-04 | 8 ± 2 days in the source | 8 ± 2 | PubMed Central copy and arXiv:2502.19604v2 | yes |
| E-08 | 0.83 ± 0.12 rad | 0.83 ± 0.12 | Table 1 of arXiv:2610.16695v3 | yes |

Figures looked at again: S2, S8a, S11, S12, S14 and Fig. 6. The readings behind the findings agree.

## 3. Quotations

All 45 claim texts were matched by `build_claims.py`: 42 exact, 1 as words only (B-08), 2 not found (D-02, E-15). The two not found break across a page or a hyphenated line and are verbatim by hand check. No Critical or Major claim is mislocated. Page numbers of Figs. S11-S14 in D-02, D-04, D-06 and the extraction notes were wrong and are corrected.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` was found before the changes below; `claims.json` was rebuilt after them. The group E verdict count was updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Critical) | It is offered as a proposal; positive edges should bind to a negative surface; the SEM shows a white veil | yes: wording is acknowledged; plausibility is not a measurement, and later conclusions use the coating as given | none | — |
| E-01 (Critical) | The resemblance to salted patterns shows that interactions changed; pp. 18-19 allow free-clay gelation as well | yes, in I-1; free clay is not separated | none | — |
| E-02 (Major) | Bubble shapes, cracks, pure-clay ridges (Fig. S3) and a clay-rich ridge core (Fig. S4c) show a gel | yes, in I-2: these are shapes and end states | none | — |
| E-03 (Major) | Retracting crack tips (Video V4) show elasticity; the discussion is hedged (p. 17) | yes: no modulus or time scale; the abstract states it without hedge | none | — |
| E-04 (was Unsupported, Major) | Water loss must concentrate the clay, and material visibly accumulates at the interface | no | verdict lowered to Partially Supported; severity kept | p. 5 (darkening around bubbles), p. 7, Fig. 3(b): concentration and accumulation follow; the radial clay gradient stays unmeasured |
| E-15 (Major) | The sentence is an either/or and the influence is shown | yes; headline rule gives Major | none | — |
| A-04 (was Major) | The SI disk stands upright and rotates, so its footprint is a circle; repulsion keeps disks apart | no: the review called the circle a flat-lying footprint | severity lowered to Minor, confidence to Medium; reasoning corrected | SI S1.1 assumption 3, p. 8, p. 4: under the stated assumption the estimate holds, and only a caveat on static packing remains |
| B-09 (was Major) | Fig. S14 puts the change between 0.2 and 0.3 wt%; both sizes show the two regimes; p. 13 notes the sensitivity | partly | severity lowered to Minor, confidence to Medium | Fig. S14 (p. 40), Figs. 4-5, p. 13: "approximately 0.2 wt%" survives with a caveat on replicates and sizes |
| B-11 (was Major) | The morphology change rests on deflection angles; finer fingers are visible in Fig. 6 | partly | severity lowered to Minor | Fig. 7 and p. 16 carry the abstract's morphology statement; the conclusions (pp. 17-19) do not use widths |
| E-05 (was Major) | The conclusions are stated in Laponite concentration, not number ratio | no | severity lowered to Minor | p. 9 and pp. 17-19: the crossover and conclusions are given in wt% and gelation of free clay, so none rests on the ratio |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The SI disk footprint was described as that of a flat-lying disk, "not matching" the upright orientation | Described as an upright, freely rotating disk; summary and main problem rewritten | group_A, 05_methods, 06_synthesis | A-04 | No; Major → Minor, High → Medium |
| 2 | B-09 rated above what the finding does | Re-rated; reasoning extended | group_B, 06_synthesis | B-09 | No; Major → Minor, High → Medium |
| 3 | B-11 rated above what the finding does; [3] described without being opened | Re-rated; [3] opened | group_B, 06_synthesis, citations, 01 | B-11 | No; Major → Minor |
| 4 | E-04 judged Unsupported although part of the claim follows | Verdict narrowed | group_E, 06_synthesis | E-04 | Yes: Unsupported → Partially Supported (Major) |
| 5 | E-05 rated Major although no conclusion uses it | Re-rated | group_E, 06_synthesis | E-05 | No; Major → Minor |
| 6 | C-004 cited for ageing Laponite | Wording corrected | group_E, 06_synthesis, citations | E-03 | No |
| 7 | Wrong SI page numbers | Corrected | group_D, 00_extraction | D-02, D-04, D-06 | No |
| 8 | Zeta particle size not noted (1.3 µm, patterns use 1.8 µm) | Added | group_A | A-02 | No |

Final sweep: after corrections, a search of the phase files found no remaining use of a source for something it was marked as not supporting.

Noted, not added as a finding: SI S1.2 calls the entropy centre the point of minimal entropy, while the arXiv version of [3] takes the maximum of its entropy measure; the sign convention was not checked further.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-005 ([14], refractive index 1.54, noted in C-04 as not confirmed); C-009 ([10], gelation times in E-14, judged Cannot Evaluate); C-010 ([1] correction, triage note only). No Critical or Major finding and no Contradicted verdict rests on them.
