# Verification log

Done in a fresh context: yes
Web access: yes (several hosts blocked by network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Kletowski et al., Physica B 281-282, 163 (2000) | metadata | could not open | — | stays unverified; B-09 changed to Cannot Evaluate |
| C-006 | Ramirez and Syzranov, review on frustrated magnets | full_text | error | other | authors and venue added; statement unchanged |
| C-007 | Johnston, PRB 91, 064427 | full_text | error | unsupported | attributions on lattice references and uncertainty practice dropped (05_methods, checklist); frustration statement stands |
| C-010 | Silva et al., Mater. Lett. 175 | metadata | could not open | — | stays unverified; C-05 also rests on C-001 and §II.A |
| C-012 | García, Sereni and Aligia, PRB 113, 054410 | full_text | error | other | authors added; journal record confirmed |

Valid: C-001, C-002, C-004, C-008, C-009, C-011 (6 sources). C-001, C-002, C-004 and the C-008 and C-011 records and abstracts were re-read; C-009 was opened in full text (arXiv 2105.05820), because the earlier abstract quote did not show the definition used in D-06. The record script reported five "mismatches": arXiv year against journal year (C-007, C-008, C-011) and missing authors (C-006, C-012).

Checklist source ids were misnumbered (P-17, P-18, P-19); corrected.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06 spin flop | 0.67 K; 21.2 T | 0.67 K; 21.2 T | 0.5 × 1.343 K/T; 28.45/1.343 | yes |
| E-06 anisotropy field | ≈6 T; 8 K per spin | 6.1 T; 29 K per spin | 21.2² / 74; gµB·S·B_A | field yes; energy corrected |
| E-06, E-07 gapless fit, 2–6.6 K | rms 0.003; γ 23, β 3.2 | rms 0.0056; γ 21, β 3.33 | own digitisation of Fig. 6c (ring detection, 37 points), least squares | same conclusion |
| E-06 28.45 K fit, 2–6.6 K | rms 0.023 | rms 0.026 | same points | yes |
| E-06 best gap by range | 22 to 28 K | 16 K (2–5 K), 22 K (2–6.6 K), 28 K (2–14.5 K) | scan of ∆ | range widened |
| E-06 gapless with T⁵, 2–14 K | rms 0.03 vs 0.024 | 0.036 vs 0.029 (2–14.5); 0.008 vs 0.027 (2–10) | same points | roughly |
| "T³ fit" at low T | ≈0.33 J/mol K | ≈0.33 at 2 K, flat | read from Fig. 6c | yes |
| E-04 lattice β | 1.19 mJ/mol K⁴ | 1.187 | 0.75 × 4 × (12π⁴/5)R / 170³ | yes |
| E-04 θD | 121 K | 121 K | (7774/0.0044)^(1/3) | yes |
| E-04 magnetic remainder | 0.31, 0.78, 1.77 at 4, 6, 8 K | plotted 0.30, 0.85, 1.77; model 0.26, 0.78, 1.75 | 14T + 3.2T³ | plotted value at 6 K corrected |
| B-05 ratio at 5 T, 2 K | 1.20 | 1.20 | 0.545 × 5585/50000 = 0.0609; /0.0507 | yes |
| B-05 ratio at 60 K | 1.19 | 1.19–1.22 | 0.720 × 5585/70000 = 0.0574; /(0.047–0.048) | yes |
| B-05 Fig. 3a vs 3b, 0.1 T, 2 K | 17 % | 16 % | 0.0369/0.0318 | yes |
| D-04 Zeeman gain | 3 mK per Gd | 2.9 mK (3.4 with Fig. 4 scale) | ½ × 0.019 × 5000² erg/mol ÷ R | yes |
| B-08 | 74 T; 65 T | 74.2; 64.8 T | 39095/0.0527; 7/0.108 | yes |
| C-02 | j3 = −0.097738 K | same | (13.143 − 10.015)/(−32) | yes |
| E-09 | 1.51 | 1.51 | 32/21.18 | yes |

## 3. Quotations

All 36 claim texts were matched by script against the plain-text extraction: 29 exact, 1 as words only (C-04), 6 not found (B-03, C-03, D-02, D-05, E-07, E-09). The six were compared by hand with the layout text and differ only by hyphenation or line breaks. C-04's symbols and numbers were checked by hand.

## 4. Consistency

claims.json was rebuilt from the blocks; no other disagreement was found between blocks, synthesis table and claims.json after the changes below. Headline rule: B-03, D-03, D-04 (narrower form stands) are Major; E-06 and E-07 (no narrower form stands) are Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | The text says "suggests"; the 0.5 T anomaly might not fix the lowest gap (domains); the gapped curve fits to 14 K | partly | answered: the paper itself reads 0.5 T as spin-flop-like (§III.C); smaller gaps not excluded by heat capacity, now stated; verdict kept | — |
| E-07 | The gapped curve visibly fits better than the T³ curve (Fig. 6c) | yes: the drawn curve is not the gapless law | none | — |
| B-03 | f > 1 shows competing exchange, and J1–J2 alone cannot give 2.29 (§III.C) | yes | none; narrower statement stands | — |
| B-05 | The quoted 0.0527 matches the Fig. 3a peak | no | verdict lowered to Partially Supported; severity kept Major because the scale conflict with Fig. 4a remains | Fig. 3a (peak ≈0.052): the number is supported by that figure, within a range set by Figs. 3b and 4a |
| D-03 | The abstract claims only "spin-flop-like"; §III.C says microscopic probes are needed | yes | none; title and p.6 still claim "compelling evidence" | — |
| D-04 | §III.C and §IV say the field-induced structure is not established | partly | kept Major: §I, the Fig. 5 caption and p.7 go on to present a C-to-E change | — |
| E-04 | The fit is only a low-temperature description of total Cp | yes: the paper labels γ electronic and β phonon and repeats γ in §IV | none | — |
| E-08 | A side remark, absent from abstract and summary | no | severity lowered to Minor | §IV summary and abstract do not use ∆/TN; no conclusion beyond the gap itself (E-06) rests on it |
| D-07 | Worded "potentially favorable"; only further study is proposed | partly | severity lowered to Minor | §III.C p.6 (E-type "possible … rather than … established"), p.7 ("warrants further investigation") and §IV (no texture claim) |
| E-09 | 21 T and 32 T are the same order; another high-field transition may be involved | yes | none | — |
| C-04 | The structure and k are right | yes (Minor) | none | — |
| C-05 | Some earlier work may be polycrystalline | yes (Minor) | basis strengthened with §II.A | — |
| B-06 | M/B is flat below TN within reading error | yes (Minor) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Anisotropy energy per spin given as 8 K | 29 K | group_E | E-06 | no |
| 2 | Fit statistics rested on one digitisation; gap range too narrow | both digitisations and the 16–28 K range stated | group_E, 05, 06 | E-06, E-07 | no |
| 3 | Plotted Cmag at 6 K read as 0.78 | 0.85 | group_E | E-04 | no |
| 4 | "8\|J3\|S²" presented as cost of changing ordering vector | rephrased; J1, J2 not fixed separately | group_D | D-04 | no |
| 5 | Quoted χ(TN) matches Fig. 3a | verdict Contradicted → Partially Supported | group_B, 06 | B-05 | yes |
| 6 | Verdict given on a source not opened | Partially Supported → Cannot Evaluate | group_B, 06 | B-09 | yes |
| 7 | Severity above what the tests give | E-08 and D-07 Major → Minor | group_D, group_E, 06 | D-07, E-08 | severity only |
| 8 | C-007 cited for practice it was not shown to support; checklist ids misnumbered | attributions removed, ids fixed | 05, 01, citations | methods | no |
| 9 | D-06 definition not shown by the recorded quote | source opened in full, quote replaced, wording aligned | group_D, citations | D-06 | no |
| 10 | Incomplete author and venue details | completed | citations, 06 | B-03, E-02 | no |
| 11 | C-05 lacked a paper location | §II.A added | group_C | C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for something it does not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (ref. 15), the 32 T and 3.5 µB values (B-09, Cannot Evaluate); C-010 (ref. 16), that its title says single crystal (part of C-05). Refs 29 and 61 were not opened and no statement of the review relies on their content.
