# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; sources read from the copies fetched earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Sikivie 1983 | abstract | could not open (full text) | — | stays unverified; A-04 rests on the calculation |
| C-009 | VDI amplifier manual | none | could not open | — | stays unverified; A-07, B-07 Cannot Evaluate |
| C-013 | Keysight E8257D data sheet | none | could not open | — | stays unverified; B-03 rests on the paper's stated accuracy and its margin |

Valid: C-001 to C-004, C-006 to C-008, C-010 to C-012, C-014 to C-019 (16 sources).

Record lookup: 16 matches, 2 entries without identifier (C-009, C-013), 1 mismatch (C-016). The mismatch is the first-author name format (record "Riccardo Catena", reference "R. Catena"); the record is the right one. Titles of C-014 and C-015 contain MathML in the record and were compared by eye. Recorded quotations were matched against the text of the copies; C-011 and C-012 are abstract quotations recorded in Phase 4 and were not re-fetched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, topic 1: effective α, fixed polarization | 0.031 | 0.031 | independent code: q = eᵀ⟨aaᵀ⟩e over 52.7 min, Gauss quadrature over the sphere; solve ⟨Φ(−qR)⟩ = 0.05; α = 1.645/R | yes |
| same, zero duration (check of recipe) | 0.024 (source 0.025) | 0.0243 | same code | yes |
| same, one day | 0.20 (factor 1.3) | 0.202 (1.29) | same code | yes |
| D-01: factor on χ | 3.3 | 3.28 | √(0.333/0.031) | yes |
| D-01: fixed-polarization bound | (5–6)e-9 | 5.3–6.2e-9 | 3.28 × (1.6–1.9)e-9 | yes |
| D-02: against solar | about 3 times weaker | 2.9–3.5 | (5.3–6.2)/1.8 | yes |
| D-02: above cosmological limit | ≈4e-9 | ≈3.9e-9 | read from Fig. 6 at 1 meV | yes |
| E-04: own estimator | 6.8e-12 | 6.80e-12 | σ_P = 1.06e-20 W (cubic baseline, 50 bins, 180 K, 86,400 s); χ = 1e-9 √(1.89σ / 4.32e-16 W) | yes |
| E-04: scaled achieved noise | about 8e-12 | 7.5–9.0e-12 | χ₀ √(18.4/70686) √(180/403) (3160/86400)^¼, χ₀ = 1.6–1.9e-9 | yes |
| E-04: idealized reconstruction | 4.0e-12 | 3.98e-12 | 1.645σ, one line width 243 kHz | yes |
| E-02: present load | about 263 K | 263 K | 7.25e-17/(k × 2e4 Hz) | yes |
| A-05 | 1.12e-19 W | 1.12e-19 W | α χ² ρ c A | yes |
| C-05 | total 5.8, ρ 3.2–3.5% | 5.79; 3.2–3.5% | quadrature; δρ/2ρ | yes |
| A-07 | 865 K | 865 K | 290 (10^0.6 − 1) | yes |
| E-01 | factor 3840 | 3842 | π 150²/18.4 | yes |

## 3. Quotations

All 32 claim texts were compared with the paper by `build_claims.py`: 29 exact, 2 as words only (A-04, D-02: exponent layout and a page break; checked by eye), 1 not found (C-01: the sentence is split by the Fig. 5 caption; checked by eye, verbatim).

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | Sect. 1 states α = 1/3 assumes random polarization, a usual convention also used in the earlier search [C-014]; a stated limitation is at most Minor | partly: the condition was noted, not the convention | answered with evidence; verdict and severity kept, because the abstract, Sect. 5 and Sect. 7 go on without the condition and the solar comparison fails without it | — |
| D-02 (Major) | "Comparable" is meant under the same stated assumption | partly | answered in I-1: solar bounds do not depend on halo polarization, so the unqualified comparison holds only for one of the two cases; kept | — |
| E-04 (Major) | Sect. 6 is an outlook, worded as an expectation; abstract and conclusion claim only improved sensitivity | no | severity lowered to Minor | Abstract, last sentence, and Sect. 7, last sentence: only higher sensitivity and wider coverage are concluded, and these stand at χ ≈ 7e-12 |
| E-01 (Major) | The mirror is under construction and the aperture is stated as expected; 300 mm is an effective, not physical, diameter | no | severity lowered to Minor; wording corrected | Sect. 6 ("The mirror is currently under construction", "is expected to have") and Sect. 7, last sentence: no conclusion uses the figure |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 severity too high by the rubric's test | Major → Minor; I-2 moved from Major problems to Minor points | group_E.md, 06_synthesis.md, claims.json | E-04 | no |
| 2 | E-01 severity too high by the rubric's test | Major → Minor | group_E.md, 06_synthesis.md, claims.json | E-01 | no |
| 3 | E-01 read an equivalent aperture as implying a 300 mm mirror at full efficiency, and said it exceeded the 280 mm plate, whose area is larger than the 300 mm circle | wording corrected | group_E.md, 06_synthesis.md | E-01 | no |
| 4 | E-04 applied a 47% efficiency penalty to an aperture already stated as effective | removed | group_E.md | E-04 | no |
| 5 | I-1 did not answer the convention defence | sentence added | 06_synthesis.md | D-01, D-02 | no |
| 6 | Recorded quotations for C-003, C-006, C-018 did not state the point cited; C-014's did not match the extracted text | replaced with matching quotations from the same copies | citations.json, ref_8.md, ref_19.md | A-01, D-02, E-03, C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Sikivie; the paper's citation for the line width, A-04 judged by calculation); C-009 (VDI manual; A-07, B-07, both Cannot Evaluate); C-013 (Keysight data sheet; the reference accuracy in B-03).
