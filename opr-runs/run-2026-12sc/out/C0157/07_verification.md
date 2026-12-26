# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-021 | Martin et al. 2010 | abstract | error | unsupported | statement narrowed (B-04, Methods Topic 1, checklist P-11); status corrected |
| C-014 | Finkel et al. 1971 | none | could not open | — | stays unverified |
| C-016 | Murakami et al. 2021 | metadata | could not open | — | stays unverified |
| C-018 | Shklovskii and Efros 1984 | none | could not open | — | stays unverified |
| C-023 | Publisher Correction, Nat. Phys. 2020 | metadata | could not open | — | added; cited only as a notice on Ref. [12] |

Valid: C-001 to C-013, C-015, C-017, C-019, C-022 (17 sources).

Added here: C-022 (the Crossref record behind the DOI note on Ref. [31]) and C-023. A mention of Ref. [22] in F-03, which had no entry and was not opened, was dropped. Quotations of C-007 and C-013 were replaced by passages that support the statement they are attached to. The record lookup matched all identifiers in the draft table (18 matches, 2 without identifier). Open-text sources were matched against the downloaded arXiv versions; abstract sources against OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, Table I ratios | 0.961, 1.038 | 0.961, 1.038 | 24.5/25.5; 27.5/26.5 | yes |
| Fig. 4(b), pure ratio at 100 K | 1.09 | 1.06 | pixel reading, log axis | no, corrected |
| Fig. 4(b), ratios cross | 220–230 K | about 229 K | colour-selected pixels | yes |
| Eutectic/pure at 100, 200, 300 K | 1.20, 1.05, 0.92 | 1.22–1.25, 1.05, 0.92 | 1.30–1.33 / 1.064; 1.10/1.048; 0.96/1.043 | yes (about 1.2) |
| "FEM coincides with pure" | equal | 1.097 vs 1.064 at 100 K; equal above about 200 K | Figs. 4(b), 8 | partly, corrected |
| Fig. 8, share of excess at 100 K | about 1/3 | 0.32 (4 % variant 0.58) | 0.097/0.306; 0.18/0.306 | yes |
| Fig. 1(f) at 100 K | S_x 0.68, S_y 0.87 | 0.67, 0.88 | 0.116/0.172; 0.151/0.172 | yes |
| FEM over unstrained | 0.93, 1.02 | 0.94, 1.02 | 0.0314/0.0335; 0.0343/0.0335 | yes (x restated 0.94) |
| Uniform strain, S_y | about +50 % | +52 % | 0.051/0.0335 | yes |
| D-06 two-component | 0.994 | 0.994; other order 0.986 | series/parallel rules, w = 0.0447, l = 0.447 | yes, order noted |
| Poisson ratios | 0.39, 0.21 | 0.394, 0.207 | inverse of 3x3 stiffness block | yes |
| Plane-stress moduli | 208, 82 GPa | 207.8, 81.8 | C11 − C13²/C33; C12 − C13²/C33 | yes |
| D-04 | 1.09 | 1.09 | 0.0344/0.0315 | yes |

## 3. Quotations

All 33 claim texts were compared with the raw text: 19 exact, 11 matching as words only, 3 not found (B-03, F-01, F-02). The three were checked by hand: line-break hyphenation only. E-02 to E-05 were also read against the text. None was mislocated.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for B-01, B-02, E-01 and E-04; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | The claim asserts a pronounced anisotropy, not one at all temperatures; reversal and one-specimen limit are stated | no | verdict raised to Supported (severity none) | Sec. III, p. 4 ("opposite trend ... near room temperature") and p. 3 (one specimen of each type); Figs. 1(f), 4(b) show the excess up to about 200 K |
| B-02 (Major, Contradicted) | The room-temperature reversal is disclosed, and nothing else depends on the all-range wording | partly | verdict kept; severity lowered to Minor | Sec. III, p. 4: the reversal is stated; the intrinsic-anisotropy conclusion (Appendix A) survives below about 200 K |
| E-01 (Major) | The statement is relative and qualitative; temperature dependence, room-temperature sign and the 100 K floor are stated | no | verdict raised to Supported | Sec. III, p. 5 ("not reproduced well"), p. 4; Sec. II (above 100 K). Figs. 4(b), 8 show the model closer than unstrained mixing from 100 to about 240 K |
| E-02 (Major) | Hedged as "consistent with"; other factors not excluded; S is sample dependent | partly | answered with evidence (within-crystal shortfall, 4 % variant) | — |
| E-03 (Major) | Sec. IV says more carefully that strain is not uniquely separated | yes | none: the introduction says "We show", and the component behaviour is unexplained | — |
| E-04 (Major) | The summary words it as "an important factor", not uniquely separated | partly | severity lowered to Minor | Sec. IV: the paper's conclusion carries the correct form, so only this sentence needs rewording |
| E-05 (Major) | A framing sentence, with outlook calling for microscopic experiments | yes | none: no strain was measured and no passage qualifies "establish" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 judged on a temperature range the claim does not assert | Supported, none, Medium | group_B, synthesis, claims.json | B-01 | yes |
| 2 | B-02 severity | Major to Minor | group_B, synthesis, claims.json | B-02 | no (severity) |
| 3 | E-01 faulted for limits the paper states | Supported, none, Medium | group_E, synthesis, claims.json | E-01 | yes |
| 4 | E-04 severity | Major to Minor | group_E, synthesis, claims.json | E-04 | no (severity) |
| 5 | Pure ratio at 100 K read as 1.09; FEM said to equal it | 1.06; "comparable" | 00_extraction, group_B, group_E, synthesis | B-01, E-01, E-04, E-05 | no |
| 6 | C-021 credited with geometry dependence | statement narrowed | group_B, methods, checklist, citations | B-04 | no |
| 7 | CRTA failure under La doping carried over to strain | scope stated | group_E, methods | E-05 | no |
| 8 | Pure-crystal S/T quoted at 10 K, below its data | "near 12 K, 0.24" | group_B | B-07 | no |
| 9 | "Two remounts per crystal" | two mounts per crystal | methods | — | no |
| 10 | Weak quotations for C-007, C-013; garbled author strings in Appendix B | replaced | citations, 04_references, synthesis | B-07, C-01 | no |
| 11 | Main problems rebuilt after the changes: former I-1 moved to Minor; probe claim separated | new I-1, I-2 | synthesis | B-02, E-02, E-03, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error beyond the corrected statement.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:
- C-014 (Ref. [56]): the Ru thermal expansion (D-01, Cannot Evaluate, Minor).
- C-016 (Ref. [66]): the Ru thermopower (F-06, Cannot Evaluate, Minor).
- C-018 (Ref. [60]): the percolation threshold (reference list only).
- C-023: the notice on Ref. [12] (no claim leans on it).

No Major finding or Contradicted verdict rests on an unverified source.
