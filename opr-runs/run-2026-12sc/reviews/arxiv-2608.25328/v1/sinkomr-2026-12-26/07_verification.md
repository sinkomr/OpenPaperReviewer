# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open. The statements attributed to C-001, C-002, C-003 and C-005 were compared with the downloaded preprint copies (published versions not opened). Records were looked up with `verify_citations.py`. One value read from a source figure was widened (row 4 below).

Valid: C-001, C-002, C-003, C-005 (4 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-12 | −4%, −0.57 GHz | −4%, −0.57 GHz | δf/f = −0.08/2; 0.04 × 14.2 | yes |
| A-02 | 18 mT, 4 mT, 7 mT | 18.3, 4.3, 6.7 mT | bulk H_C1 and strip formula as shown in the block | yes |
| A-03 | 23 T | 22.8 T | Φ0/(2πξ²), ξ = 3.8 nm | yes |
| E-03 | 43 mT | 43 mT | strip formula, W = 340 nm, ξ = 4.9 nm | yes |
| C-01 | 7.7% | 7.7% | 2.3/30 | yes |
| E-04 | 13 mT | 13 mT | 1.5 T × sin 0.5° | yes |
| D-03, D-08, D-10, D-11 (Fig. 5) | colour-decoded cells | same | decoding rerun and compared with the 300 dpi figure | yes, except D-10 (row 2 below) |
| D-01, D-03, D-06 (Fig. 4) | 24, 19.5, 20, 15.5, 7, 3 dB | same within reading error | figure viewed at 300 dpi | yes |
| B-05 (Fig. 2) | about 5–20 dB of loss at 20 mT | same | figure viewed | yes |

## 3. Quotations

All 33 claim texts were matched mechanically against the paper's text by `build_claims.py`: 32 exact. D-12 was not matched because the Fig. 3 caption interrupts it across pp. 4–5; checked by hand, it is verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Superconductivity survives and in-plane gain is recovered by re-tuning (Fig. 5) | yes | none (Major) | — |
| C-04 | The profile keeps its shape, for both chips (p. 4) | no | answered in the block and synthesis (Major) | — |
| C-05 | "Pure" dissipation means loss outside the pumping process; the conclusion already has loss reducing gain | partly | severity lowered, Major to Minor | p. 5, conclusion: dissipation "counteracts the amplification along the transmission line, reducing the peak gain"; the mechanism conclusion stands without the p. 4 premise |
| D-03 | Average and best cell both peak at 0.25 T, and at 14.6 GHz 0.5 T beats zero field (Fig. 5 caption) | partly | block corrected; Major kept, since 0.5 T is not shown as a peak in general | — |
| D-06 | The conclusion states 0–1.5 T, and the chip was ramped to 2.5 T | yes | none (Major): title and abstract do not carry the limit | — |
| D-07 | On/off gain stays high to 1 T with re-tuning | yes | none (Major) | — |
| D-12 | Worded "consistent with"; the operating advice rests on the measured shift | no | severity lowered, Major to Minor | p. 5, conclusion: "gain is recovered by adjusting the pump to higher frequencies" rests on Fig. 5 (D-10), not on the cause |
| E-02 | Gain is defined as on/off (p. 4) and field tolerance is higher on any measure | yes | none (Major): the gain comparison stays unlike | — |
| E-05 | Offered only as a plausible model, with its frequency dependence called incomplete | no | severity lowered, Major to Minor | p. 5, conclusion: "a plausible model is"; adding that loss was measured out of plane only leaves the hedged statement standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 described the 26 dB cell as one isolated cell and the 0 and 0.25 T best settings as about 1 dB apart | 26 against 23.4 dB stated, about 1 dB without the whole 13.9 GHz panel | group_D, synthesis | D-03 | no |
| 2 | D-10 said the best cell is at 14.6 GHz at 0.75–1.25 T; 13.9 GHz cells tie at 0.75 T and lead at 1.0 T | stated; 1.0 T best in D-07 corrected to 19.6 dB | group_D | D-10, D-07 | no |
| 3 | A-04 marked Contradicted although Ic does fall monotonically at the top of both ranges | Partially Supported | group_A, synthesis | A-04 | yes: Contradicted to Partially Supported |
| 4 | E-02 gave the earlier device's true gain at 0.5 T as about 5 dB; it depends on sweep direction | about 3–8 dB | group_E | E-02 | no |
| 5 | C-05 listed C-002 as a basis; C-002 does not state the contradiction | removed from the basis | group_C, ref_21 | C-05 | no |
| 6 | C-04 did not answer the paper's shape argument | answered | group_C, synthesis | C-04 | no |
| 7 | Severity of C-05, D-12, E-05 | Major to Minor (section 5) | groups C, D, E, synthesis | C-05, D-12, E-05 | severity only |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources in the citations table. The published versions and the registered correction to reference [21] were not opened.
