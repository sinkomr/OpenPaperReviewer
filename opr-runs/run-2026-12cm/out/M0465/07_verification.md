# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and outputs, not the reasoning behind them)
Web access: yes (some publisher and repository hosts blocked by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Nikbakht et al. 2021 (ref. [55]) | metadata | could not open | — | kept as unverified; C-09 does not depend on its value being right (measured moduli [C-004] give the same order) |
| C-014 | Ma et al. 2018 (ref. [57]) | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-018 | Erratum on ref. [6] | metadata | could not open | — | added in this phase; background only |

Valid: C-001 to C-010, C-012, C-013, C-015 to C-017 (15 sources). Record lookup by `verify_citations.py`: 17 of 17 matched; C-018, added afterwards from the Phase 1 record check, also matches (18 of 18).

Opened again in this phase: C-001 (PubMed Central, page fetcher: Table 3 row, resistivity 110 µΩ cm, mm-size polycrystal), C-004 and C-005 (downloaded copies), C-006 (downloaded copy), C-007 (PubMed Central), C-003, C-009, C-010, C-012 (abstracts through OpenAlex). The other sources rest on the quotations recorded earlier.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-10, I-1 | κmin 2.11 as printed; 1.06 with 1/2 | 2.108; 1.054 | (π/6)^(1/3) × 1.381e-23 × (8.5e28)^(2/3) × (4500 + 2×2650), then ×1/2 | yes |
| C-10 | 1.29 from measured moduli | 1.289 | vT = √(80e9/7904) = 3181; vL = √((143+4×80/3)e9/7904) = 5620 | yes |
| C-10 | Xia limit ≈ 0.40 kB n^(2/3)(vL+2vT) | 0.39 vs 0.40 | 1.1/(3×0.94); (1/2)(π/6)^(1/3) = 0.403 | yes |
| C-11 | κp/κmin 2.5–3.0 and 5.1–6.2 | 2.50–3.05; 5.09–6.19 | 3.23 and 6.56 over 1.29 and 1.06 | yes |
| C-11 | 3.7–4.5 with CP held | 3.73–4.54 | 4.81/1.29, 4.81/1.06 | yes |
| C-01 | 3R = 445; +14.5% | 444.8; 14.5% | 3×8.314/0.05608; (506−442)/442 | yes |
| C-03 | 10.27, 14.40, 12.6; 40% and 22% | 10.27, 14.40, 12.58 | αρCP with α = 2.94, 3.60; CP = 442, 506 | yes |
| C-05 | 6.98, 7.34; 1.053 | 6.976, 7.342; 1.052 | 2.44e-8×300×σ | yes |
| C-06 | 3.23, 6.56; 2.0 ± 0.4; +49%; 1.86 | 3.22, 6.56; 2.03 ± 0.43; +49%; 1.86 | subtraction; 5.5% of κ propagated; κ(4)=13.9×437/500; L = 0.9 L0 | yes |
| C-09 | 0.64, 1.13 nm; ×1.25 | 0.635, 1.128; 1.248 | 3κp/(CPρv); 4416/3538 | yes |
| D-04 | 1.05e-6 Ω m | 1.049e-6 | 1/0.953e6 | yes |
| I-2 | density 1.2% below X-ray | 1.16% (7997 kg m-3) | 4×0.05608/(N_A a³), a = 0.3598 nm | yes |
| A-02 | factor 1.3, not 3.5 | 1.31; 3.47 | 0.54/0.41; 0.52/0.15 | yes |
| A-05 | about 4 Hv per unit strain | 4 | (480−420)/15, Fig. 2d viewed again | yes |

Figures viewed again: Fig. 7 (CP and κ values, Major) and Fig. 2 (the Contradicted readings in A-02, A-04, A-05); all agree within the stated reading errors.

## 3. Quotations

All 38 claim texts were matched mechanically against `paper_raw.txt`: 36 exact, 2 as words only (D-01, where a page number breaks the sentence; E-01, symbols and exponents), 0 not found. D-01 and E-01 were read in the page text and are verbatim. The paper quotations used for C-11, D-02 and E-02 ("about three times κmin … away from …", "do not distinguish", "possible explanation") were found at Sec. 4.1, Sec. 4.2 and Sec. 3.5.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json` before the corrections below; `claims.json` was rebuilt from the blocks after them. The D-06 basis was not in the `paper:` or citation-id form and was rewritten.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-11 (Critical) | "Near" is qualitative; Sec. 4.1 says the coarse-grained state is close to the minimum and λ ≈ 1 nm shows strong scattering, so a narrower form stands | partly | answered; Critical kept. With the corrected κmin even the homogenized state is 2.5–3 times the bound, the factor Sec. 4.1 calls "away" from it, so no narrower form of the comparison survives; the short mean free path is judged separately (C-09). This is the most judgement-dependent rating: a reader who counts "within a factor of 3 before HPT" as a surviving narrower form would rate it Major | — |
| C-01 (Major) | CP rises monotonically over six conditions with RSD below 5%, which random error would not give | yes: trend accepted, size not | none | — |
| C-03 (Major) | α errors are below 2% and the combined κ error is 5.5%, far below a 40% rise | yes (I-2: one disc, low baseline, CP accuracy) | none | — |
| C-06 (Major) | The subtraction is correct and the rise far exceeds the κ error | yes (I-3 sensitivity) | none | — |
| C-08 (Major) | Sec. 4.1 rules out boundaries and dislocations, leaving phonons less scattered by atomic-scale disorder | yes: offered in Sec. 4.1 as a hypothesis, stated as fact in Sec. 5 | none | — |
| C-10 (Major) | Another form of the minimum-conductivity formula | yes: the high-temperature Cahill–Pohl limit carries 1/2 [C-005] | none | — |
| D-01 (Major) | Added defects can only lower κ, and the sentence says "suggests" | yes: accepted for boundaries and dislocations; other conventional causes untested | none | — |
| D-03 (Major → Minor) | The statement only motivates one candidate; the data do not choose between mechanisms | no | severity lowered; verdict unchanged | Sec. 4.2, p. 22: "The current data do not distinguish this mechanism from deformation-induced short-range ordering; both remain plausible", with future work called for; Sec. 4.1, p. 21 asks for direct verification. The measured conductivity rise and the conclusions, which present ordering only as a hypothesis, stand without it |
| E-02 (Major) | Sec. 3.5, p. 17 calls these a "possible explanation" and Sec. 5 reports only the trend | partly | answered; Major kept, because the abstract states the two mechanisms as causes and the statement there must be weakened | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Major although no conclusion rests on it | Severity Minor; synthesis I-4 moved to the minor points, I-5 renumbered I-4 | group_D, 06, claims.json | D-03 | no (severity only) |
| 2 | D-06 basis not in a checkable form | Rewritten as a paper location plus recollection | group_D, claims.json | D-06 | no |
| 3 | C-11 did not say why the homogenized state is no surviving narrower form | Reason added | group_C, 06 | C-11 | no |
| 4 | Eq. 8 remark omitted its conditions | "At fixed Grüneisen parameter and bulk modulus" added; the paper's hedge noted | 06 | E-02 | no |
| 5 | Recorded quotations for C-001, C-003, C-006, C-007 did not show the statements attached to them | Replaced with quotations that do; sources themselves were correct | citations.json | B-03, C-03, A-04, E-03 | no |
| 6 | Appendix B had cut-off references; erratum notice had no citation entry | Table rebuilt; C-018 added | 06, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the sound velocity 4416 m/s used by the paper in C-09 and C-10; the review's corrected values from measured moduli do not use it), C-014 (background on short-range order in Phase 1), C-018 (erratum on background reference [6]). No Critical severity or Contradicted verdict rests on an unverified source.
