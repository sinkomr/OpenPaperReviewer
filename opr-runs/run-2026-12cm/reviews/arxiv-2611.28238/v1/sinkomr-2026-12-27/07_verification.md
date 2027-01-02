# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error that invalidated its record, and none was nonexistent or misattributed. The record lookup matched all 13 DOIs.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Mooij 1973 | abstract | error (one statement) | unsupported | The abstract does not say the coefficient turns negative. Statement reworded in the synthesis, C-03, C-04 and Topic 3; C-012 added for the sign change |
| C-013 | Fisher and Sienko 1980 | metadata | could not open (Phase 4 logged the search for an open copy) | none | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources), and C-007 for the statement it is now cited for.

Opened or re-checked in this phase: C-001, C-002 and C-003 (quotations and the points behind E-02, E-01, D-01 and D-03, in the arXiv copies); C-004, C-007, C-008 (abstracts); C-009 (full text); C-010 (abstract); C-012 (full text). C-009 and C-010 were unverified before and are now confirmed.

No text addressed to a reviewer or an AI system was acted on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-2 | means 454, 1330, 1425 | 454.2, 1330, 1425 | means of Tables S1-S3 (n = 6, 4, 4); sample s.d. 151, 99, 216 | yes |
| Summary | all resistivities recompute | all 19 to rounding | R_s × t × 1e-7 | yes |
| B-02 | 6.8 and 3.1 | 6.77, 3.14 | 1340/198; 1425/454 | yes |
| B-04 | median 451, factor 2.3 | 451, 2.28 | (446+456)/2; 451/198 | yes |
| C-03 | 6 and 3 meV | 6.4, 3.4 | k ln(R25/R100)/(1/298.15 − 1/373.15) with 0.951, 0.974 | yes |
| F-03 | 13.6°, 6.51 Å | 13.61°, 6.51 Å | pixel fit of Fig. 9a; 1.5406/(2 sin 6.8°) | yes |
| F-03 | 6.48, 6.51, 6.54 Å | same | n·λ/(2 sin θ) at 27.5, 41.6, 56.2° | yes |
| F-03 | as-grown 14.59° | drawn peak about 14.35-14.4° | pixel fit of Fig. 7b; gives about 6.17 Å, a shift of about 0.8° | partly: caveat added to F-03 and I-3 |
| F-02, I-3 | STEM spacing 0.68 and 0.67 nm | 0.69, 0.69, 0.68, 0.67 nm (panels a-d) | Fourier period of intensity profiles against the 5 nm bar, 600 dpi | yes |
| F-06 | 3.7, 3.8 | 3.67, 3.83 | 1270/346; 1270/332 | yes |
| D-01 | 1.34 to 2.00 | same | 1.67 × (1 ∓ 0.2) | yes |
| E-01, I-5 | factor 1.6 | 1.60 | 3.23/2.02 (Niazi, Table 1) | yes |

## 3. Quotations

All 32 claim texts were matched mechanically: 25 exact, 3 as words only (B-01, C-02, D-03) and 4 not found by the plain match (E-01, F-03, F-08, F-09). These seven were compared by hand with the layout text and are verbatim and correctly located.

## 4. Consistency

Before the corrections no verdict, severity or confidence differed between blocks, synthesis table and `claims.json`. After them `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | Five compositions are reported as such; the word "continuous" carries no conclusion | no | severity lowered to Minor | p. 6 ("five NbSxSe2-x compositions"), pp. 15-16 (no continuity claimed); the gap's effect on the trend stays in B-01 |
| B-01 | The paper notes the non-monotonic top end (p. 7-8) | yes | none; Conclusions still state a clear trend | — |
| B-02 (Major) | Direction holds; ranges do not overlap | no | severity lowered to Minor | abstract and pp. 15-16 state a rise with no factor; p. 7 ranges, Tables S1 and S3 |
| B-04 (Major) | All replicates are disclosed; the median gives the same direction | no | severity lowered to Minor | p. 7 ranges and Tables S1, S3; 451 against 1425 still supports the conclusion |
| C-03 | Negative TCR is the paper's stated criterion | yes | none. Critical was considered: the narrower statement (negative slope, higher resistivity) stands, so Major | — |
| C-04 | Standard semiconductor behaviour | yes (no carrier data) | none | — |
| D-01 | The 20 % uncertainty is stated (p. 12) | partly | answered: pp. 11 and 15 ignore the limitation | — |
| D-03 | Page 10 states 00l cannot distinguish polytypes | yes | none; the Conclusions ignore it | — |
| D-05 (Major) | Hedged ("appears to be"); mechanism left to future work | no | severity lowered to Minor | p. 15 wording; p. 16 ("Hall effect and ARPES measurements might be essential"); not repeated in the Conclusions |
| D-06 | Annealing shows chemistry matters | yes | none (phase role not shown) | — |
| E-01 | Niazi's abstract mentions an order of magnitude; Huang reports about two orders | partly | answered in the E-01 block: these compare different phases, or flakes with bulk | — |
| E-02 | Niazi reports carrier localisation at low temperature | yes | none: metallic-like R(T) over most of the range | — |
| F-02 | S/Nb rises and RHEED sharpens | yes | none | — |
| F-03 | Different films, broad as-grown peak, wording is hedged | no | answered: a shift of about 0.8° remains with the drawn peak | — |
| F-06 (Major) | Values are given; conductivity does improve | no | severity lowered to Minor | pp. 12-13 and Table S4; no factor in abstract or Conclusions |
| F-07 | Annealed values lie in the NbSe2 range; wording "suggest" | no | answered in the block: one temperature does not fix dR/dT | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity of five findings higher than the rubric's test allows | Major to Minor, defence added to each block; synthesis I-2 rewritten, points moved to section 4 | groups A, B, D, F; 06; claims.json | A-02, B-02, B-04, D-05, F-06 | severity only |
| 2 | D-05 listed as blocked by C-03, but it fails on its own lack of evidence | Blocked-by removed | group D; claims.json | D-05 | no |
| 3 | Negative coefficient attributed to Mooij's abstract | Reworded; Ciuchi et al. (C-012) added | group C; 05; 06; ref_Mooij; citations | C-03, C-04 | no |
| 4 | El Youbi's 0.48 electrons written ambiguously as "per Nb" | "per host Nb (about 3.7 per interstitial)" | ref_21 | none | no |
| 5 | XRD shift stated only against the quoted 14.59°, not the drawn peak | Caveat added | group F; 06 | F-03 | no |
| 6 | E-01 did not mention Niazi's "order of magnitude" wording | Added | group E | E-01 | no |
| 7 | MoS2 thickness sources unverified | Opened and confirmed | citations; 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Fisher and Sienko, ref. 19): only the note in E-01, the reference file ref_19 and section 6 of the synthesis that it could not be read. No verdict rests on it.
