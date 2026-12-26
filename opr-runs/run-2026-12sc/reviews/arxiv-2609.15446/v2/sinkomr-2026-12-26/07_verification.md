# Verification log

Done in a fresh context: yes
Web access: yes (some repository hosts blocked by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Wickramaratne et al. 2020 | full text (preprint v3) | could not open (no statement of a K-dominant gap found in the preprint; published version not opened) | none | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003 (abstract), C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources). Record lookup: 13 of 13 records match. Recorded quotations matched against the downloaded text for all except C-003, whose abstract was re-read through OpenAlex. C-005 was valid, but the review's account of it left out the half that favors the paper (see correction 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-07 | calculated over measured about 1.4 to 3 | 1.3-1.5 (1T2H edge), about 3 (1T2H basal), 1.7-2.5 (1T1H edge), 2 (1T1H basal) | 0.86-0.96 / 0.62-0.67; 0.86 / 0.27; 0.50 / 0.2-0.3; 0.40 / 0.2 | yes, approximately |
| I-1 | Γ-to-K contrast 10-20% | 10% and 22% | 0.10/0.91; 0.10/0.45 | yes |
| I-6, C-01 | μ* factors 2.3, 0.28; 1.5, 0.57 | 2.31, 0.28; 1.53, 0.57 | exp[-1.04(1+λ)/(λ-μ*(1+0.62λ))] relative to μ*=0.15, λ=0.52, 0.74 | yes |
| C-01 | -17%, +32%; -19%, -5% | same | 1.0/1.2, 5.4/4.1, 1.0/1.23, 5.4/5.7 | yes |
| I-5, B-03 | BCS 0.18-0.20 meV; 0.23 needs 1.5 K | 0.182, 0.197; 1.51 K | 1.764 × 0.08617 meV/K × Tc | yes |
| B-06 | side over basal 1.3 | 1.28 | mean(0.31, 0.28)/0.23 | yes |
| B-01 | 0.62 meV | 0.623 | 1.764 × 0.08617 × 4.1 | yes |
| C-04 | 3 K, 6 K | 2.96, 5.99 K | Δ/(1.764 kB) | yes |
| Sec. 4, A-06 | kF·l about 0.5; mobility 0.06 cm²/Vs | 0.47; 0.063 | 25813 Ω / (49e-6 Ω m / 0.9e-9 m); 1/(4.7e27 × 1.6e-19 × 2.1e-4) | yes |
| A-06 | r about 0.84 | 0.84 | re-ran the digitized eight points | yes |

## 3. Quotations

All 33 claim texts were compared mechanically with the paper's text: 25 exact, 4 as words only (C-01, C-06, D-05, D-09), 4 not found by the matcher (A-06, B-01, C-07, D-07). The last four were checked by hand and are in the paper; the failures come from page breaks, hyphenation and symbols. Short quotations in the synthesis were spot-checked and found.

## 4. Consistency

No disagreement between blocks, synthesis table and claims.json before repair. claims.json was rebuilt from the registry and the blocks after repair.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (Critical) | Studied 1T2H samples have reduced Tc; a 5.7 K crystal would give 0.86 meV; only the ordering is claimed in the conclusion | no | answered with evidence; kept Critical (1T1H and the geometry contrast remain; ordering is a separate claim, C-08) | — |
| D-02 (Critical) | Claim is hedged; Tc drop far exceeds that of irradiated 2H-NbSe2 | partly | answered with evidence; kept | — |
| A-07 | Drop too large for gap averaging; same composition | no | answered with evidence; kept Major | — |
| B-03 | Depth of the filled gap, not peak position, is the point; half-doped layer resembles 1T2H | partly | answered with evidence; kept Major | — |
| B-04 | Se pz weight is on average larger on Γ (C-005) | no | verdict lowered in strength of objection: Unsupported to Partially Supported (Major kept) | Sec. II B (p. 4) decay argument with C-005: weighting toward Γ is established, dominance is not |
| B-05 | Paper says only "more favorable" to K | yes | none | — |
| B-06 | The gap is full, and larger than the quoted 0.2 meV | partly | answered with evidence; kept Major | — |
| B-08, D-01 | Factor 2.5 between faces with a hard edge gap | yes (I-3) | none | — |
| C-01 | Agrees to 5% with cleaner crystals; μ* stated | partly | answered with evidence; kept Major, confidence High to Medium | — |
| C-05 | Peripheral remark | no | severity lowered Major to Minor | p. 7 Conclusion: Tc agreement rests on Allen-Dynes values, ordering on Fig. 5; neither uses the factor three |
| D-03 | Same composition, large Tc spread, XRF found no magnetic traces | partly | answered with evidence; kept Major | — |
| D-04 | Side faces are layer edges; 1T2H gap is hard | no | verdict raised to Partially Supported; severity lowered Major to Minor | p. 7 Conclusion says only "suggest a non-chiral" state; Fig. 4c hard gap supports that weaker form |
| D-09 | Platform claim stands on tunable doping | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-005 reported only as putting Se pz hot spots on K; it also gives Γ the larger average weight | Both halves stated; verdict revised | group_B, ref_8, synthesis, claims.json | B-04 | yes: Unsupported to Partially Supported |
| 2 | Chiral exclusion rated as wholly unsupported, Major | Weaker form recognised | group_D, synthesis (I-7 moved to minor points), claims.json | D-04 | yes; Major to Minor |
| 3 | C-05 rated Major | Minor | group_C, synthesis, claims.json | C-05 | severity only |
| 4 | Replies from the paper not addressed (reduced Tc of studied crystals, size of Tc spread, same XRF composition, surface layer like 1T2H) | Added and answered | group_A to D, synthesis | A-07, B-03, C-01, C-07, D-02, D-03 | no (C-01 confidence to Medium) |
| 5 | La-vacancy doping change cited to C-001 for samples it does not cover | Marked as inference for 1T2H | group_D, synthesis | D-03 | no |
| 6 | Open-copy search for [19] incomplete | HAL records tried (blocked) and noted | ref_19, citations.json | B-04, B-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Ref. [9]): only the review's note that it could not confirm [9] for the theory statement in D-08, which rests on C-005. Ref. [19] (C-003) was read as an abstract only; I-3, B-04 and B-05 use it at that level.
