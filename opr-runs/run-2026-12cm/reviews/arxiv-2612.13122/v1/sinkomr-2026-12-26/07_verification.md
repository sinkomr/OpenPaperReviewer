# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Najeeb et al. 2025 | none (not retried; Phase 4 logged the search) | could not open | — | stays unverified; no verdict rests on it |
| C-007 | Tohei et al. 2009 | none (not retried; Phase 4 logged the search) | could not open | — | entry added; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Script record lookup: all entries then listed (C-001 to C-006) matched. C-007 was added afterwards from the paper's reference list, which the Phase 1 script run matched. Recorded quotations for C-001, C-002 and C-005 found verbatim in the source text; those for C-003 and C-004 checked by eye across column breaks. C-005 is abstract only: the abstract names stagnation modes and says nothing about goodness of fit or phase vortices.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Appendix D | (112): 0.937/0.946 rad; (212): six phases | same | structure-factor script rerun; P63cm general positions and Xu Table 1 coordinates checked; 30 atoms per cell | yes |
| I-1 | antiphase translations invisible when h − k = 3n | same | phase 2π(h+2k)/3 for t = (1/3, 2/3, 0); (112): 2π; (212): 8π/3 | yes |
| I-1, A-06 | d = 2.804 Å; 63° to c; 2.80 Å per 2π | 2.8040 Å; 62.9°; 2π/22.45 nm⁻¹ = 2.80 Å | 2θ at 9 keV 28.44° against 28.489° in the paper | yes |
| C-02 | 185.6, 154.5, 22.6, 305.8 µm⁻³ | 185.6, 154.5, 22.6, 305.8 | 31/0.167, 19/0.123, 5/0.221, 37/0.121 | yes |
| I-2 | about 180 nm; ends about 2 nm apart | 181 nm; 2.2 nm | 387/31 × 14.5; × 0.012; a rough estimate, slice step is not core spacing | yes, as an estimate |
| D-01 | (1−d)³ = 0.51, 0.34, 0.22, "not higher than observed" | values right; B at 0.3 is about 0.22 | Fig. 6e–h | no, wording corrected |
| D-04 | zero at 0.61, 0.54, 0.71, 0.72 | same | Fig. 6 | yes |
| C-05 | DyMnO3 0.014 below B, C, D | same | 0.016, 0.019, 0.024 against 0.014 | yes |
| References | 36 "other" records match | 36 is the total over all 55 | 36 + 17 + 1 + 1 = 55 | no, corrected |

## 3. Quotations

All 36 claim texts were matched by script: 31 exact, 2 as words only (B-08, C-02: numbers and symbols), 3 not found (C-05, C-06, E-01). The five were compared by eye with the text extraction; they differ only by page breaks, hyphenation and symbol spacing. C-03 uses an ellipsis. No claim text was changed.

## 4. Consistency

Blocks, synthesis table and `claims.json` agree after the corrections; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Cores could be partial dislocations tied to the domain network; [41] imaged strings by BCDI | partly | answered in the block: that would image displacement, not the domain states, and no tie is shown; [41] unread | — |
| B-03 | Strain around real vortex cores gives phase structure at (112) | yes, Topic 1 (2π needs 2.80 Å) | none | — |
| B-04 | PRTF and S3 views show the windings are consistent | partly | answered with evidence (PRTF is shell-averaged) | — |
| A-05 | PRTF over 10 starts and Fourier comparison | partly | answered in block and I-5; unsupported "fit the data well" removed | — |
| A-06 | The same sentence says a single component is measured | no | verdict lowered to Partially Supported; severity Major to Minor | Sec. 2, p.5: the paper states the limitation; no headline conclusion quotes a c-axis value |
| B-08 | Loops also noted in B; D's sense stated | partly | block wording corrected; kept Major | — |
| C-01 | Distance distributions differ between particles | yes | none | — |
| C-02 | Counting rule and exits from the volume are stated | yes | none | — |
| C-03 | Lines are curved; raw paths may be jagged | no | answered in block; kept | — |
| D-01 | S.15, S.16 and Fig. 4 show surface-hugging lines | partly (S.16 not addressed) | answered: S.16 is not divided by layer volume; kept Major | — |
| D-03 | Fig. 6 and S.16 show features well inside | no | verdict Unsupported to Partially Supported; severity Major to Minor; confidence High to Medium | Results p.9 and Fig. S.16: some features reach depths beyond 0.5; only "robust" lacks support, and D-01 is unaffected |
| E-02 | Discussion states D's parallel strings share a sense | yes | none | — |
| E-03 | Worded as a suggestion | no | severity Major to Minor | Discussion p.14–15 ("could favour", "potentially") and Conclusion ("suggesting"): hedged, no headline claim rests on it |

B-08, C-01, C-02 and D-01 are kept at Major, not Critical, on the basis that a narrower statement about traced phase features stands; this is a judgement, and the synthesis says those features are not shown to be ferroelectric strings.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 rated beyond a limitation the paper states | Partially Supported, Minor | group_A, synthesis, claims.json | A-06 | yes |
| 2 | D-03 ignored S.16 | Partially Supported, Minor, Medium | group_D, synthesis, claims.json | D-03 | yes |
| 3 | E-03 hedged speculation rated Major | Minor | group_E, synthesis, claims.json | E-03 | severity only |
| 4 | "Stagnation modes can fit the data well" attributed to C-005 | marked as the review's judgement | group_A | A-05 | no |
| 5 | PRTF over 10 starts under-described as a reply | addressed | group_A, group_B, methods, synthesis | A-05, B-04 | no |
| 6 | Uniform-fraction comparison wrong for B | corrected | group_D | D-01 | no |
| 7 | E-01 said the central cluster conflicts with Fig. 6e, where lines reach 0.61 | "not demonstrated" | group_E, synthesis | E-01 | no |
| 8 | B-08 said only one loop is shown or mentioned | other mentions added | group_B | B-08 | no |
| 9 | Slice step used as core spacing without saying so | caveat added | group_C | C-03 | no |
| 10 | Reference-check counts mis-stated | corrected | 01 file, synthesis | — | no |
| 11 | Tohei cited but missing from the citations table | C-007 added | citations.json, ref_15, group_A, synthesis | A-07 | no |
| 12 | D-06 did not note that S.16's caption and axis differ | noted | group_D | D-06 | no |

Final sweep: no source is marked as an error; nothing to remove.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Najeeb et al.) is mentioned in C-01, C-05, E-02 and E-06, and C-007 (Tohei et al.) in A-07; no verdict rests on either.
