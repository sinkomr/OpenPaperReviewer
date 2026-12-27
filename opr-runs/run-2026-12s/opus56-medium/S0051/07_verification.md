# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Basumatary et al., Micro and Nanostructures 174, 207491 (2023) | metadata | could not open | — | stays unverified; named only as unread, no verdict rests on it |

Valid: C-001 to C-014 and C-016 (15 sources). C-014 and C-016 were unverified before this phase; their abstracts were opened here and both now support A-04.

Records: 14 of 16 matched in the lookup script. C-007 returned HTTP 429 and was then confirmed at api.crossref.org. C-009 also returned 429 on every try and was confirmed in the OpenAlex record (title, year, volume, article number) and on the opened preprint. The passages of C-001 to C-007 that carry the findings were reopened in the source texts. C-008 and C-009 were checked at abstract level, with a search of the text for how Tc was varied; C-010, C-012 and C-013 in their abstracts; C-011 for its quotation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: switching against smooth residual | about six times | 5.9 | 0.41 / 0.07 | yes |
| D-01: barrier estimate | 0.13 Ω | 0.133 Ω | (6×10⁻¹⁵ + 2×10⁻¹⁵) / 6×10⁻¹⁴ | yes |
| D-01, I-1: field-odd change (Fig. 4a, re-read) | 0.52 Ω | 0.515 Ω | mean of branches: (0.63+0.60)/2 − (0.12+0.085)/2 | yes |
| D-01: minimum resistance (Fig. 4a, re-read) | 0.02-0.03 Ω at +37 mT | 0.02 Ω at +37 mT, 0.03-0.04 Ω just below | read from the 2 K panel | yes |
| D-01, D-03, D-04, Topic 2: R(T) of rough devices (Fig. S2, re-read at 500 dpi) | falling down to 2 K | levels off near 0.4 Ω below about 2.7 K (Ni 20 nm) and 3.5 K (Ni 40 nm) | read from the panels | no, corrected |
| D-03: R(10 K) | 14.2 and 5.4 Ω | 14.196 and 5.377 Ω | axis values, Fig. 3(b), 3(d) | yes |
| D-06: loss with temperature | about fivefold | 5.1 | 0.41 / 0.08 | yes |
| C-05: enhancement | 400 | 400 | 400 mΩ / 1 mΩ | yes |
| A-01: Tc shifts | 0.17-0.39 K | 0.17-0.39 K | 8.10 − 7.93; 8.10 − 7.71 | yes |
| B-02: largest RMS in the range | 0.55 nm | 0.55 nm | 1.1 / 2 | yes, only if the scale is not clipped |
| C-07: unequal sizes | up to a factor of two | 2.0 and 1.3 | 0.26 / 0.13; 0.41 / 0.32 | yes |

## 3. Quotations

All 35 claim texts were matched mechanically: 33 exact. D-01 and D-07 were not found because the PDF text drops a line-break hyphen ("spin-valve", "singlet-triplet"); checked by hand, both are verbatim and correctly located. Quotations from the paper in all phase files, and the recorded quotations of the ten sources held as text, were also compared mechanically, ignoring spaces, case and punctuation. None that belongs to a finding was wrong.

## 4. Consistency

No difference was found before the corrections. After them, `claims.json` was rebuilt from the registry and blocks, and the synthesis table was changed to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | A rough barrier is more resistive (0.4 Ω residual, Fig. S2), so 0.41 Ω need not exceed it; the slope is a separate background | no | answered with evidence: the main device falls to 0.02-0.03 Ω; the ordering point is no longer counted as separate evidence | — |
| D-03 | Rough against smooth is the test of conversion | yes, I-2 | wording made conditional: the state of the electrodes is not shown | — |
| E-01 | The device works whatever the mechanism | yes, E-01 | none | — |
| A-02 | Refs. [35, 36] show the same drainage | yes, I-5 | confidence lowered: two sources read as abstracts | — |
| A-05, D-10 | Ref. [34] says the prediction is not restricted to a type of spin-orbit coupling, and one electrode is enough for triplets | yes: Ref. [18] itself gives zero edge separation for Rashba coupling, at zero voltage | none | — |
| B-03 | Refs. [39, 40] report the link | yes for [39]; [40] unread | confidence lowered: the alternative rests on an abstract | — |
| B-05 | Only the net effect of the current was meant | yes, B-05 | none | — |
| B-06 | Tilted facets give local E × p | yes, B-06 | none | — |
| C-06 | A fixed reference layer gives opposite steps | yes, C-06 | none | — |
| C-10 | The sign reversal with current is the control | yes, C-10 | none | — |
| D-02 | The rule was set out in Ref. [34] | yes: proposed there, not measured | none | — |
| D-07 | The sentence claims consistency only, and the smoother earlier device is reported next to it | no | severity lowered from Major to Minor | Discussion, p. 5, the two sentences after the claim (about 1 mΩ in the smoother junctions). The hedged statement stands with a caveat; the causal claim is judged in D-03 |
| D-11 | The smooth devices show no effect | yes: that is C-02, not its cause | wording made conditional | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Rough devices said to lose resistance down to 2 K | R levels off near 0.4 Ω below about 3 K; the alternative of partly resistive electrodes stated as not excluded, not as shown | 00, group_D, 05, 06 | D-01, D-03, D-04, D-07, D-11 | no |
| 2 | "Cannot" for the size argument, and no answer to a more resistive rough barrier | "Not plausible", with the reply and its answer | group_D, 05, 06 | D-01 | no |
| 3 | Ordering counted as a third independent mismatch | Stated as a result of the field-odd slope | group_D, 06 | D-01 | no |
| 4 | D-07 rated Major | Minor | group_D, 06, claims.json | D-07 | severity only |
| 5 | High confidence although part of the basis was read as abstracts (A-02, B-03) or the scale may be clipped (B-02) | Medium | group_A, group_B, 06, claims.json | A-02, B-02, B-03 | confidence only |
| 6 | Refs. [31] and [32] unread; only [33] named as misdescribed | Abstracts read; [32] is also a magneto-transport study | group_A, 06, citations.json | A-04 | no |
| 7 | B-02 said the RMS "cannot" come from the image | "Unless the scale is clipped" added | group_B, 06 | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; no source was so marked.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (Ref. [40]). Only the statement that it was not read; no verdict rests on it.
