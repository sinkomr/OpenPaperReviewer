# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Lukashev et al., J. Alloys Compd. 895, 162625 (2022) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-014, C-016, C-017 (16 sources). Method: record lookup with verify_citations.py (15 matched on the first run; C-015 and C-016 were rate-limited and matched on retry); every recorded quotation was found verbatim in the copy of the source text in the work folder; the passages behind the Critical and Major findings (refs 38, 39, 40-43, 67, 69, 70, 28, 35, 37, 49, 63) were searched and read. These copies were downloaded by the earlier phases; the source pages were not fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-6, B-06: eIcRn | ≈1.6 meV, 1.2 Δ | 1.6-1.7 meV; Δ = 1.37 meV | 0.19 mA×9 Ω, 0.09 mA×18 Ω; 1.76 kB×9 K | yes |
| I-6, B-06: diffusive D | ≈0.9 m²/s | 0.90 m²/s | (1.6 meV/10.82)×(2 µm)²/ħ | yes |
| I-6: ballistic E_Th | 0.07-0.3 meV | 0.066-0.33 meV | ħv/L, v = 2e5-1e6 m/s | yes |
| I-2, D-02: uniform-junction period | ≈20 µT | 21 µT (10 µT for 100 µm) | Φ0/(50 µm×2 µm) | yes |
| I-2, D-02: confinement width | ≈3 nm | 2.6 nm | Φ0/(0.4 T×2 µm) | yes |
| D-06: wall separation for 0.09 T; period for 1 µm | 11 nm; ≈1 mT | 11.5 nm; 1.0 mT | Φ0/(ΔB×2 µm) | yes |
| C-08: areas | 0.83e-10, 2.3e-10 cm² | same | h/2e divided by 0.25 T, 0.09 T | yes |
| A-01: 111, 200 intensity | ≈2.5% of 220 | 2.7%, 2.3% | \|F\|²×multiplicity×Lorentz-polarisation, f = Z | yes |
| A-05: moment per formula unit | 7e-4 µB | 7.0e-4 µB | 100 µemu, 4.55 mg, M = 177.7 g/mol | yes |
| C-07: spacing ratio | ≈7 | 6.7 (normal), 7 (parallel) | largest/smallest spacing of Fig. 6 markers | yes |
| C-05: Fig. 6 minima of parallel curve | 23-28% | 28-34% | read from 300 dpi render of Fig. 6 | no, corrected |
| C-05: Fig. 4(b) against Fig. 5(b) at 1 T | disagree | consistent | 1 T breakdown peaks at about -0.035 and +0.025 mA, mean ≈30 µA | no, corrected |

## 3. Quotations

All 37 claim texts were matched with build_claims.py: 18 exact, 17 as words only (symbols and ligatures), 2 not found (B-02, D-02), which by hand are verbatim apart from line breaks. Before correction C-04 was also unmatched because of a line-break hyphen ("ﬂuctu- ations"), removed in the registry and block. Source quotations: all 16 verbatim.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` as received. B-04 was changed in all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | No single signature is decisive but the combination is; cited theory gives chiral wall states; the introduction speaks only of walls being "important" | yes, each signature in the block; abstract and V state the conclusion firmly | Chern-number argument reworded, since ref. 40 applies Chern numbers to a Weyl magnet | — |
| D-06 | The fast fluctuations are the fine structure of many wall channels | partly | answered in D-03 and I-1: no field step or repeat sweep tests it | — |
| D-05 | Refs 38, 39 motivate the idea | yes: neither contains it | none | — |
| D-04 | Ref. 40 states the sentence; ref. 43 gives chiral currents at walls | yes: narrower form kept | none | — |
| A-01 | The superlattice lines are too weak to be seen at this scale | yes: called marginal; ordering still not shown | none | — |
| A-05 | A near-zero moment is what the predicted compensated state gives | yes: paramagnet gives the same | none | — |
| A-06 | Inverted loop with angle dependence and two flakes | yes | none | — |
| B-04 | The statement concerns 30 mK-1.2 K, run in the dilution refrigerator | no | verdict lowered Contradicted → Partially Supported, confidence Medium; severity stays Major (cross-figure comparisons still need it) | III, p.3: "The temperatures below 1.2 K are obtained in a dilution refrigerator"; Fig. 3(a) curves coincide, so stability within that run holds |
| B-06 | Field and temperature dependence rule out a short, the test ref. 28 states | partly | answered with evidence: ref. 28 does state it; a local weak link remains | — |
| B-07 | ξ << L is expected for a conductive disordered bulk | yes | none | — |
| C-02 | Both orientations suppress at the same 1 T (IV, p.5) | yes | junction width now cites p.3 flake size | — |
| C-04 | Ic is stable over 10 sweeps at fixed field | yes | none | — |
| C-05 | "Fraunhofer-like" with central peak, minima and side lobes; fluctuations lift nodes | partly; one argument was wrong | 1 T argument removed; verdict and severity kept (headline claim, smoothing unstated, no fit) | — |
| C-06 | Envelope shapes differ clearly | yes: zero-field mismatch | answered with further evidence from Fig. 4(a) at 1 T | — |
| C-07 | The oscillations are shallow and the line fit gives a mean period | yes | none | — |
| C-09 | In-plane field up to 1 T limits the flux depth | yes, as the narrower reading | none | — |
| C-10 | With h/2e the spacing is about 10 nm | yes: rests on C-07; ref. 70 gives no such domain size | none | — |
| D-02 | A uniform current cannot give this pattern | yes: narrower form kept | none | — |

Severities re-rated on the rubric's tests: no change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 5(b) said to disagree with Fig. 4(b) at 1 T | Removed; they agree when read at the breakdown peaks. Phase 0 question Q-4 is answered by this | group_C.md, 06 | C-05 | no |
| 2 | Parallel-curve minima given as 23-28% of Ic(0) | 28-34% | group_C.md | C-05 | no |
| 3 | B-04 Contradicted although the claim holds within its stated range | Partially Supported, Medium | group_B.md, 06, claims.json | B-04 | yes |
| 4 | "Chern number per domain is not defined" for a Weyl semimetal, against the use in ref. 40 | Reworded to coexistence with gapless bulk states and no wall calculation | group_D.md, 06 | D-03 | no |
| 5 | Junction width taken from the inset design only | Added the ≈100 µm flake size of p.3 | group_C.md, group_D.md, 05, 06 | C-02, D-02 | no |
| 6 | Ref. 28's support for the short-circuit test not reported | Added | group_B.md, ref_28.md, citations.json, 06 | B-06 | no |
| 7 | Fig. 4(a) at 1 T against Fig. 5(a) not noted | Added as further evidence | group_C.md, 06 | C-06 | no |
| 8 | Line-break hyphen in a claim text | Removed | 02, group_C.md, claims.json | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (ref. 47), mentioned in A-01 only as not read; no verdict rests on it. Refs 17-23, 29, 68 and background references were not opened and no finding rests on their content.
