# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all seven sources were looked up with `verify_citations.py`: 7 match.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Salazar 2006 | abstract | error | unsupported | the abstract does not state the phase-velocity formula; citation removed from E-05, which rests on the paper itself; kept for E-01 |

Valid: C-001, C-002, C-003, C-005, C-006, C-007 (6 sources). C-001 and C-007 quotations were matched in the preprint texts read in Phase 4; C-002, C-003, C-005 and C-006 abstracts were re-read from OpenAlex. C-006 stays `unverified`: the κ value the paper takes from it is not in the abstract. No Critical finding exists, and the Major findings (E-05, E-06, F-05) rest on the paper alone.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, Topic 4 | λ = 272 µm; r/λ ≤ 0.37 | 271.6 µm; 0.37 | √(2 × 41.7 / 1131) mm; 100/272 | yes |
| E-05 | damping 0.69 (n = 1), 0.33 (n = 9) at 100 µm | 0.69, 0.33 | exp(−√n × 100/272) | yes |
| E-05, I-1 | maximum 0.006 ms after switch-off at 100 µm (line: 0.010) | 0.006 (0.010) | own time-domain solution, erfc step responses | yes |
| E-05 | fundamental alone 0.33 ms | 0.326 ms | 100 µm / 307 µm/ms, and from the computed waveform | yes |
| Topic 4 table | delays at 25, 50, 100 µm and for D = 1, 2, 5 mm²/s | same within 0.002 ms | same solution | yes |
| E-06, I-1 | "near-square waveforms" | overstated: 60% of swing at 0.25 ms, 77% at 0.5 ms (point), 36% and 55% (line); Fig. 6b curves 4 and 5 about 10% at 0.5 ms | same solution; figure read from 300 dpi pixels | no, reworded |
| E-06 | D = 41.7 mm²/s; fit error | 41.7; ±1.1 | (0.307)²/(2 × 1131); 2 × 41.7 × 4/307 | yes |
| D-14 | κ/(ρ Cv) = 41.75 mm²/s | 41.75 | 1.5/(6740 × 5.33) | yes |
| C-12 | spacing 9.3 µs | 9.26 µs | 1/(2 × 300 × 180) | yes |
| D-08 | a²/D = 0.1 to 1 µs | 0.096 to 1.0 µs | (2 µm)²/D, (6.5 µm)²/D | yes |
| C-10 | 45 mV | 45.0 mV | (2 × 100/π)/√2 | yes |
| E-03 | 4.5% | 4.5% | 0.25/5.56 | yes |

The position of curves 4 and 5 at about 100 µm from the strip is the reviewer's inference from the plateau of Fig. 6d.

## 3. Quotations

All 57 claim texts were matched against the paper's text: 49 exact, 4 as words only (C-07, D-08, E-05, E-06; symbols, checked by eye for E-05 and E-06), 4 not found by the script (B-03, D-01, E-01, E-07), caused by hyphenation or interleaved figure text and confirmed by eye in the extraction. Other quoted strings in the phase files are source quotations or the paper's wording.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks. A cross-reference in C-04 pointed to C-13 instead of C-12.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (I-1) | The delay is a fit parameter of a two-timescale fit, not the literal maximum; v is offered only "to first approximation" | partly | answered with evidence (fit of the model waveform gives 0.018 ms at 100 µm; a mid-level lag of 0.17 ms exists but is neither the paper's definition nor linear in r); Contradicted and Major stand | — |
| E-05 (I-1) | The sensitive region is extended, not a point | yes, line geometry in Topic 4 | none | — |
| E-06 (I-1) | Interfaces are neglected and the value is a first estimate | yes | none; Major stands. The waveform comparison was reworded | — |
| F-05 (I-1) | The claim says "In principle"; the Annex shows waveforms depend on κ and D | no | answered with evidence; Major kept because the Discussion reports 41.7 mm²/s without the hedge; confidence High to Medium, as experts might weigh the hedge differently | — |
| D-15 (was I-2) | Fig. 6b shows slow off-strip responses and the average must contain them; the paper says the agreement "supports the interpretation" and calls the model oversimplified | partly | severity lowered Major to Minor | Discussion, Fig. 6b and Case study p. 8: the strip curve has a slow tail of only about 0.2 of its swing, the average about 0.5 (Fig. 5a). With strip weight w and off-strip slow fraction at most 1, the off-strip share of the slow part is at least 1 − 0.2w/0.5 ≥ 0.6, taking curve 1 as typical of strip pixels. The interpretation stands with the caveat that the split is not quantified. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Salazar cited for the phase-velocity formula | citation removed from E-05; C-004 marked corrected | group_E.md, citations.json, 06_synthesis.md | E-05 | no |
| 2 | Model waveforms described as "near-square" | replaced by computed and read swing fractions | group_E.md, 06_synthesis.md | E-06 | no |
| 3 | Fit-definition and hedge objections not addressed | added | group_E.md, group_F.md, 05_methods.md | E-05, F-05 | no; F-05 confidence High to Medium |
| 4 | D-15 rated Major | Minor; I-2 moved to the minor points | group_D.md, 06_synthesis.md | D-15 | no; severity Major to Minor |
| 5 | Wrong cross-reference (C-13 for C-12) | fixed | group_C.md | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Langenberg 2016), the substrate κ = 1.5 W/mK used by the paper's model (D-14). No Contradicted verdict or Major finding rests on it.
