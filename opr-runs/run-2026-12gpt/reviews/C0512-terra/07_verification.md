# Verification log

Done in a fresh context: yes. This session did not produce Phases 0–6; the user directed the checker to work personally without subagents.
Web access: yes.

## 1. Sources

Searched Phases 1–6 for source identifiers, named reference numbers and URLs. The first attempted citation lookup preceded reading but citations.json did not yet exist. After collection the lookup was run on the complete table: ten identifier matches, two records with no identifier. C-017's title was manually checked against the arXiv record because the DOI record includes MathML. C-018's publisher record and arXiv abstract establish that the reviewed paper's reference [18] has the wrong title and refers to a KV3Sb5 study. The citation table gives the actual title. Phase 1 also lists groups of background references by number as a triage exclusion, rather than citing their individual content; these groups were not used as evidence for a finding.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001, C-012–C-016, C-045 | Background reading-list records | none | could not open in this check | — | Retain as unverified triage records; no finding rests on their content. C-012 and C-014 have no identifier lookup. |

Valid for the limited statements in citations.json: C-017, C-018, C-019, C-046, C-068 (5 sources). C-017, C-018 and C-068 were checked at abstract level; C-019 and C-046 at published full-text level. A source's title mismatch in the paper is distinguished from an error in the review's corrected citation record. Source URLs, versions and quotations are in citations.json. The specific 2×2 and 1×4 attribution in C-12 is not established by C-068's abstract; the review does not assert that it is.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, synthesis I-4 | 0.002 absolute; 1.9% relative | 0.002; 1.90476% | 0.107 − 0.105 = 0.002; 100 × 0.002 / 0.105 = 1.90476% | yes |
| B-02, fine scan | 0.110 versus 0.107 | 0.003 | 0.110 − 0.107 = 0.003; different region, not a replicate | yes |
| B-03 | 0.087 to 0.080 | −0.007 | 0.080 − 0.087 = −0.007, or −8.05% relative | yes |

These are the derived quantitative values found in the findings; the remaining numbers are paper-reported settings, not calculations by the review. Fig. 1e and Fig. 2 were visually rechecked on PDF pages 2–3. Fig. 2 explicitly states the coefficients; they were not extracted by visually estimating pixels.

## 3. Quotations

The claim builder compared all 24 registry texts with paper.txt: 22 exact, B-06 and C-11 unmatched. Visually checked PDF pp. 2–3: B-06 breaks “sur- / faces” across columns/pages, and C-11 breaks “V / 3d” across pages; both are faithful after joining line breaks and removing the line-break hyphen. The scrutiny quotations duplicate registry texts. Source quotations are in citations.json and were checked at the URLs given. No other unmatched paper quotations were identified.

## 4. Consistency

The builder regenerated claims.json after the A-03 correction. The synthesis appendix and scrutiny blocks carry the same verdict, severity and confidence. A-03 was the only changed rating. Synthesis wording distinguishes the qualitative A-03 result from the stronger bulk-equivalence interpretation.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The claim says only “roughly follows”, and Fig. 1e overlays the calculation on the observed band. | Previously no | Change to Supported; remove Major | Results p. 2 and Fig. 1e show rough agreement; absolute kz and quantitative bulk equivalence are stronger claims. |
| A-04 | K/H spectra and maps visibly differ by termination. | yes | none; intensity contrast is supported but modified dispersion is not uniquely established | — |
| B-01 | Fig. 2 spectra and maps show a reduced contrast. | yes | none; matched intensity normalization and uncertainty are not documented | — |
| B-02 | The reported coefficients increase and the fine scan also gives a larger value. | yes | none; fine scan differs in field of view and no uncertainty resolves the 0.002 difference | — |
| C-03 | The small band change and cited bulk-sensitive work are consistent with weak correlations. | yes | none; consistency is not an independent measure of correlation strength | — |
| C-04 | The Sb-terminated region is more spatially inhomogeneous, consistent with disorder at the surface. | yes | none; site-specific disorder is not registered to the spectra | — |
| C-05 | The paper presents suitability as a suggestion based on lower inhomogeneity. | yes | none; no interface or suitability metric is measured; a hypothesis is possible but the comparative outcome remains unestablished | — |
| C-06 | The K/H intensity change coincides with orbital character predicted by DFT. | yes | none; orbital assignments and intensity changes do not directly measure a hybridization change | — |
| C-08 | The paper describes an expected interface effect, not a measured one. | yes | none; the expectation is a plausible hypothesis but its effect at an actual interface is untested | — |
| C-09 | The three maps show a clear qualitative ordering. | yes | none; “negligible” lacks a quantitative noise floor and comparable normalization | — |
| C-10 | The abstract uses “would”, and the observed orbital contrast motivates the proposed link. | yes | none; defect structure and folding are not jointly measured or calculated, so the proposed link remains unestablished | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 was judged against quantitative bulk equivalence, stronger than its explicitly qualitative wording. | Supported, severity none; Fig. 1e shows the claimed rough agreement. | group_A.md, 06_synthesis.md, claims.json | A-03 | yes: Partially Supported/Major to Supported/none |
| 2 | Source table and Phase 7 outputs were pending; five references lacked supporting quotations. | Built citation table, checked source records and added source access updates. The paper's [18] title mismatch is documented. | citations.json, 04_references, 06_synthesis.md, run.json | none | no |

Final sweep: no source is marked as an error in the review's citation table. The incorrect title in the paper's own reference [18] is retained only as a documented finding, not as the citation record for that source.

## 7. Outcome

Citation verification: partial. Background sources C-001, C-012–C-016 and C-045 remain unverified; they occur in reference triage and no finding relies on their content. The question whether the paper's reference [12] supports its pressure-dome statement remains unresolved. C-068's abstract supports reduced periodic lattice distortion, but cannot settle the paper's specific 2×2 and 1×4 claim without full text. Raw maps, analysis code, independent sample count and any unprovided supplementary material remain unavailable.
