# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources cited in phases 1–6: refs. [7], [8], [26], [35], [36], [37], [38]. All seven have entries in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | [8] Hiroi et al. 1993 | metadata | could not open | — | kept as unverified; E-07 stays at Low confidence |
| C-007 | [35] Voyles et al. 2003 | metadata | could not open | — | kept as unverified; B-04 stays Cannot Evaluate |

Valid: C-001 to C-005 (5 sources). The record lookup gave 6 matches and 1 flag: a first-author mismatch for C-004, which is a false alarm (the record's first author is Shin-ichi Karimoto). The quotations for C-001, C-002 and C-003 were found in the preprint texts read in Phase 4. The abstracts behind C-004 and C-005 were fetched again from OpenAlex and contain the quoted words.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09 | δ ≈ 0.014 | 0.0142 | dots recounted on Fig. 3a by layer from the top: 8, 14, 5, 7, 5; upper four = 34 (33 without one very faint dot); 33 × 2.2 = 72.6; Cu = 25 × (200 Å / 3.9 Å ≈ 51) × 4 = 5100; 72.6 / 5100 = 0.0142 | yes |
| C-09 | about three times 0.005 | 2.85 | 0.0142 / 0.005 | yes |
| D-09, I-2 | about 31 of 38 dots below 3.65 Å | 32 of 39 | block colours re-sampled and inverted through the colour bar; 7 blocks above about 3.65 Å, 5 in the first layer and 2 marginal ones above it | yes |
| D-09, I-2 | occupancy about 0.3 near bulk, near 1 above 3.65 Å | 0.27; 1 | (39 − 7) / (125 − 7) ≈ 0.27; 7 / 7 | yes |
| B-05 | Fig. 3b plots 1.2–1.9 | confirmed | values read from Fig. 3b (6 Å and 8 Å series) | yes |
| C-07 | Fig. 2d has 5, 8, 10 Å; Fig. 3b has 4, 6, 8 Å | confirmed | figure legends | yes |
| D-08 | about 2 O at zero expansion | 2.2 | fit line about 1.9 at 3.45 Å and 4.1 at 4.04 Å, evaluated at 3.512 Å | yes |
| D-11 | 5 sites in first layer, 13 in second from top | 5 and 14 | recount, within the stated ±2 | yes |
| E-06 | cores at compressed blocks | confirmed | compressed blocks at x ≈ 1.0, 4.9, 8.6 nm; expanded blocks at ≈ 3.1 and 6.8 nm | yes |

## 3. Quotations

All 46 claim texts were matched mechanically: 32 exact, 13 as words only (symbols and subscripts), 1 not found. The one not found, C-03, is split in the extraction by the Fig. 2 caption and is verbatim on reading. No Critical or Major claim text was found to differ.

## 4. Consistency

`claims.json` was built from the registry and the blocks after the corrections. The synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01, B-02 (Major) | p.5 discusses a twin-domain alternative | yes; the abstract and summary drop the caveat | none | — |
| B-05 (Major) | clusters relied on are above two; single Oi already flagged as possibly missed | no | severity lowered to Minor | p.4 and Fig. 3e (clusters of about 3–5); p.5 "we do not rule out the presence of isolated single Oi". The cluster conclusions do not depend on the exact limit |
| C-06 (Major) | referencing to apical O is a sound, dz-aware idea | yes | none | — |
| C-07 (Major) | 8 Å is calibrated and shows the trend | no | verdict raised to Partially Supported; severity lowered to Minor | Fig. 2d (8 Å curve) and Fig. 3b (8 Å points); the trend survives on the calibrated series. Matching of thickness remains under C-06 |
| C-09 (Major) | δ is approximate and only needs to be small | no | severity lowered to Minor | p.5 comparison with annealed films, which holds at 0.015 (C-10); δ is in neither abstract nor summary |
| D-03 (Major) | rising trend in Fig. 3b for all dz | yes | none | — |
| D-05 (Major) | Fig. 3b shows counts of 1–3 near 3.5–3.6 Å with the bulk value marked | partly | severity lowered to Minor | Fig. 3b (reference line at 3.512 Å); only the word "tensile" needs correcting, and the headline effect is carried by D-09 |
| D-07 (Major) | clusters and expansion coincide in Figs. 1c, 3a,e | yes | none | — |
| D-09 (Major) | nearly all strongly expanded blocks carry Oi | yes | none; narrower form stated | — |
| D-10 (Major) | correlation plus a stated alternative on p.5 | yes; the correlation does not test the mechanism and rests on B-02 | none | — |
| D-11 (Major) | "abundant" means amount per site | noted as alternative only | verdict raised to Partially Supported; severity lowered to Minor | p.4 "The more prominent Oi are found near the interface" with Fig. 3a,b; the strain argument on p.5 rests on cluster size and position |
| D-13, D-14 (Major) | worded as indication and suggestion | yes; one film cannot speak for cuprates, no strain varied | none | — |
| E-06 (Major) | strain alternates with the dislocation array | yes | none | — |
| E-09 (Major) | dislocations act on Oi through strain (p.5, Fig. 3a) | partly | verdict raised to Partially Supported; severity stays Major (roughness part must be dropped) | p.5 "The location of dislocation cores also coincide with the compressive strained regions" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 was judged Contradicted, but Fig. 3b labels 3.512 Å "a" and 3.928 Å "b", which agrees with the [010] zone axis; only the p.4 text swaps them | Supported; labelling slip kept as a minor point; wording of B-02 and I-1 about "a = 3.928 Å" adjusted | group_A, group_B, synthesis | A-03, B-02 | yes: Contradicted (Cosmetic) → Supported |
| 2 | Defence pass | B-05 Major → Minor | group_B, synthesis | B-05 | no |
| 3 | Defence pass | C-07 Unsupported, Major → Partially Supported, Minor | group_C, synthesis | C-07 | yes |
| 4 | Defence pass | C-09 Major → Minor | group_C, synthesis | C-09 | no |
| 5 | Defence pass | D-05 Major → Minor | group_D, synthesis | D-05 | no |
| 6 | Defence pass | D-11 Contradicted, Major → Partially Supported, Minor; D-10 wording adjusted | group_D, synthesis | D-11, D-10 | yes |
| 7 | Defence pass | E-09 Unsupported → Partially Supported | group_E, synthesis | E-09 | yes |
| 8 | Main problem I-3 grouped findings that are now Minor; I-4 overstated the absence of a dislocation link | I-3 rewritten around C-06, with the others moved to minor points; I-4 reworded | synthesis | C-06, E-06, E-09 | no |

No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([8]), the existence of the Srn+1CunO2n+1+δ series (E-07, Low confidence); C-007 ([35]), the basis of the three identification criteria (B-04, which is Cannot Evaluate for missing thresholds in any case). No Critical or Major finding and no Contradicted verdict rests on either.
