# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so every phase, including this one, was carried out by the single agent that wrote the review (SKILL.md allows a single-agent run). To reduce the effect of remembering why each sentence was written, the checks below were done mechanically where possible: claim texts were matched by script against the paper's extracted text, verdict tables were compared by script, citation records were re-checked with `scripts/verify_citations.py`, and the key figures were re-rendered and re-read.
Web access: yes

## 1. Sources

No source cited by the review was found to be in error. Sources that could not be opened in the form cited:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 10, 3633 (2019) | full text of arXiv preprint; published version not reachable (publisher host blocked) | valid (preprint) | — | kept; limits noted in synthesis Appendix C and E-08 |
| C-002 | Wang et al., Sci. Adv. 10, eadp1402 (2024) | abstract (publisher returned 403; PMC host not reachable) | valid for what the abstract states | — | used only for abstract-level statements; SOI role in full text noted as unknown |
| C-007 to C-016 | Xing 2015 [17]; Hebard & Paalanen [14]; Qi [22]; Wang [23]; Matthias [33]; Godeke [34]; Raychaudhuri & Dutta [39]; Yadav [41]; Parab [42]; Postolova [43] | metadata only (record confirmed) | could not open (not attempted beyond the record) | — | kept as unverified context; no verdict rests on them |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources opened; records of all 16 confirmed by `verify_citations.py`, "summary: 16 matches", no corrections or retractions reported).

Each opened source was re-checked against the specific statement attached to it: C-001 (fluctuation attribution, SOI-WHH rejected, zν reversal, 60 mK, zν = 3.42 ± 0.25), C-002 (abstract wording), C-003 (Js(0) ≈ 8 K at 23 nm from Fig. 5(b), Scherrer 36–9 nm, 3D–2D crossover at larger thickness for off-stoichiometric films, orientation defined relative to the film plane, no numerical ξ in main text), C-004 (1D, ν ≈ 1.9), C-005 (ν = 1.24(2), ψ = 0.48(2)), C-006 (Ga crossing field follows WHH above 1 K; Pb mechanism "superconducting fluctuation and the effect of SOI"; finite Bc* values; direct activated scaling in later works). All agree with the review's text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, M3 | 21 kΩ ≈ 3.3 RQ | 3.26 | RQ = h/4e² = 6.626e-34 / (4 × (1.602e-19)²) = 6.45 kΩ; 21 / 6.45 = 3.26 | yes |
| B-04 | rise ≈ 4 % | 4.0 % | (15.6 − 15.0) / 15.0 | yes |
| C-05 | ≈ 15 % of normal state | 15 % | 3 kΩ / 20 kΩ | yes |
| F-03 | Δ(0) ≈ 16 K; Js ≈ half the gap | 15.9 K; 0.50 | 1.764 × 9 K = 15.9 K; 8 / 15.9 = 0.50 | yes |
| A-03 | ξ(0) of order 5–7 nm | 5.5–6.6 nm | Hc2⊥ ≈ 2.2 T at T/Tc = 0.8 → slope ≈ 11 T per unit T/Tc; linear GL Hc2(0) ≈ 11 T → ξ = √(Φ0 / 2πHc2) = √(2.068e-15 / 69.1) = 5.5 nm; WHH 0.69 × 11 = 7.6 T → 6.6 nm | yes |
| E-01 | downturn ≈ 0.4–0.5 T | 0.43, 0.53 T | 2.23 − 1.80; 2.23 − 1.70 | yes |
| D-08 | few-mT offset ≈ 100 % of 1.8 mT | ≈ 100 % for 1.8 mT offset | offset / 1.8 mT | yes (order of magnitude) |
| D-02 | maximum crossing 2.23 T < 2.46 T | — | read from Fig. 3(a) dashed line label "2.23 T" and Fig. 3(b) label | yes |
| D-06 | 0.4 K crossing ≈ 1.0 T < 1.25 T | — | re-read from Fig. 4(c) at 250 dpi | yes |
| D-08 | 0.5 K crossing ≈ 1.4 mT < 1.8 mT | — | re-read from Fig. 4(g) at 250 dpi | yes |
| Topic 1 | 13 nm normal Rsq ≈ 9, 10.5, 14.5 kΩ | — | re-read Fig. 1(a) inset at 12 K, Fig. 2(a) and 2(c) at 16 K | yes |
| Appendix A | 16 / 16 / 12 / 1 / 2 of 47 | 16 / 16 / 12 / 1 / 2 | counted by script from the Phase 3 files | yes |

## 3. Quotations

All 47 claim texts were compared by script with the paper's extracted text (case, punctuation and whitespace ignored; ellipses split). All matched; B-02 differs only by a page number that falls inside the sentence at a page break. Locations were spot-checked against the rendered pages for all headline claims. Quotations from sources were checked against the downloaded texts (C-001, C-003, C-004, C-005, C-006) and the Crossref abstract (C-002); all are verbatim and within 40 words.

## 4. Consistency

Verdict, severity and confidence for every claim were compared by script between the Phase 3 files, synthesis Appendix A and `claims.json` (which is generated from the Phase 3 files): no differences. The headline set (14 claims) agrees between the registry, the synthesis Section 9 table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-04 (Critical) | "Ref. [32] shows Js already ≈ Tc at 23 nm and falling with thickness, so the thinner films must have lower Js; the Pb work ties the same anomaly to fluctuations; 'attribute' is offered as an interpretation." | yes, in F-03 and F-04 (plausibility and the Pb precedent acknowledged in the strongest reading) | none: the abstract presents the Js decrease as the manifestation of the cause for these films, and no Js, fluctuation model or disorder value exists for them |
| F-05 (Critical) | "SOI in Nb–Sn is moderate, so whatever drives the anomaly here is not SOI." | yes, F-01 and F-05 | none: no SOI measurement; and the prior case already ascribed the anomaly to fluctuations, so "rather than SOI" is not a contrast the data establish |
| D-09, D-07 (Major) | "We followed exactly the standard procedure of Refs. [17], [28]; fixing νψ = 0.6 is common practice." | yes, D-07, D-09, Topic 5 | none: this is why D-09 is Partially Supported rather than Unsupported; D-07 remains Unsupported because a fixed exponent cannot test itself |
| D-06, D-08 (Major) | "Bc* is a T = 0 extrapolation; finite-temperature crossings scatter around it." | yes, D-06 | none: no uncertainties are given to support scatter of that size, and in the adopted framework the boundary approaches Bc* from above |
| D-08, C-06 (Major) | "The magnet was zeroed before measurement." | partly: the review states that nothing is reported | none: not stated in the paper; would settle it if documented |
| C-05, C-06 (Major) | "The abstract says 'insulator/metal'; SMT terminology does not require zero resistance at B = 0." | yes, C-05, C-06 | none: the paper calls them SIT with a "superconducting side"; the narrower statement is given |
| E-01 (Major) | "The 12 and 11 nm films show the same downturn on many points." | yes, E-02, E-03, E-04 (Supported) | none: E-01 concerns the 13 nm film's interpretive claim only |
| E-08 (Major) | "The Pb fluctuation model does include SOI (Ref. [27])." | yes, E-08 cites C-006 for exactly this | none: kept Partially Supported, not Contradicted |
| E-09, G-03 (Major) | "Bc scale falls by two orders of magnitude from 13 to 11 nm in the same orientation." | yes, E-09 strongest reading | none |
| D-01 (Major) | "The collapses are in the supplement." | yes | none: the supplement was not available; Cannot Evaluate |
| D-02 (Major) | "The fit describes the data well." | yes | none: the divergence lies beyond all data |
| F-01, F-03, G-01 (Major) | as F-04 / D-09 | yes | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry header gave 41 claims | Changed to 47 | 02_claims_registry.md | none | no |
| 2 | B-03 marked headline though title and abstract do not depend on it | Headline set to no; extraction headline list renumbered | 02_claims_registry.md, 00_extraction.md | B-03 | no (severity Minor follows from not being headline; set on the claim's merits) |
| 3 | D-05, D-08, E-09 marked headline though only D-09 is the abstract-level claim | Headline set to no | 02_claims_registry.md | D-05, D-08, E-09 | no |
| 4 | B-07 listed B-06 under blocked-by although B-07 does not fail only because of B-06 | Removed | 03_scrutiny/group_B.md | B-07 | no |
| 5 | ref_46 supporting quotation exceeded 40 words | Shortened with an ellipsis | 04_references/ref_46.md | none | no |
| 6 | Synthesis minor list lacked the [34] title discrepancy found in Phase 7 record check | Added | 06_synthesis.md | none | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Xing 2015, cited as a checklist benchmark and for E-06 context; E-06 rests on C-006), C-008 (context in C-02), C-009 and C-010 (context in G-02), C-011 and C-012 (context in G-04), C-013 (context in F-03), C-014 to C-016 (context in B-03, B-05). No verdict, Contradicted finding or Critical severity rests on an unverified source. C-002 is confirmed at abstract level only.
